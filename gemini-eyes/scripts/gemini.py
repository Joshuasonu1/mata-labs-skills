import argparse, base64, json, mimetypes, os, re, subprocess, sys, tempfile, time
import urllib.error, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
BASE = "https://generativelanguage.googleapis.com"
ASK = """You are briefing a video editor who must rebuild this style. Watch and listen to all of it. Report:
1. Overview: format, length, structure, pacing, mood.
2. Shot table: start-end seconds | what is on screen | framing/camera move | transition out.
3. On-screen text: exact words, position, typeface feel, size, colour, in/out animation, timing.
4. Motion graphics: elements, how each moves, easing, duration, layering.
5. Colour, light, texture, effects.
6. Audio: voice (language, transcript), music genre/BPM/changes, every SFX with time and the action it hits.
7. The 5 things that make it work, and how to rebuild each.
Say "unsure" rather than guess."""


def key():
    k = os.environ.get("GEMINI_API_KEY")
    if not k and os.name == "nt":  # saved after this app started
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as h:
                k = winreg.QueryValueEx(h, "GEMINI_API_KEY")[0]
        except OSError:
            pass
    if not k:
        sys.exit("GEMINI_API_KEY is not set. Create one at https://aistudio.google.com/apikey")
    return k.strip()


def http(method, url, body=None, headers=None, auth=True, full=False):
    h = dict(headers or {})
    if auth:
        h["x-goog-api-key"] = key()
    if isinstance(body, (dict, list)):
        body = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    try:
        req = urllib.request.Request(url, data=body, headers=h, method=method)
        with urllib.request.urlopen(req, timeout=900) as r:
            raw = r.read()
            return r.headers if full else (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        sys.exit(f"Gemini error {e.code}: {e.read().decode('utf-8', 'replace')[:1200]}")
    except urllib.error.URLError as e:
        sys.exit(f"Network error: {e.reason}")


def prep(src, start, end, out):
    cut = (["-ss", str(start)] if start else []) + (["-to", str(end)] if end else [])
    subprocess.run(["ffmpeg", "-y", "-v", "error", *cut, "-i", src, "-map", "0:v:0", "-map", "0:a:0?",
        "-vf", "scale='if(gt(iw,ih),min(1280,iw),min(720,iw))':-2", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "24", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], check=True)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out],
        capture_output=True, text=True, check=True).stdout
    p = subprocess.run(["ffmpeg", "-i", out, "-an", "-vf", "select='gt(scene,0.3)',showinfo", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    return float(d), [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", p)]


def upload(path):
    n = os.path.getsize(path)
    h = http("POST", BASE + "/upload/v1beta/files", {"file": {"display_name": "reference"}}, {
        "X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
        "X-Goog-Upload-Header-Content-Length": str(n), "X-Goog-Upload-Header-Content-Type": "video/mp4"}, full=True)
    with open(path, "rb") as f:
        return http("POST", h["x-goog-upload-url"], f.read(), {"X-Goog-Upload-Offset": "0",
            "X-Goog-Upload-Command": "upload, finalize", "Content-Type": "video/mp4"}, auth=False)["file"]


def wait_active(f):
    for _ in range(150):
        f = http("GET", f"{BASE}/v1beta/{f['name']}")
        if f.get("state") == "ACTIVE":
            return
        if f.get("state") == "FAILED":
            sys.exit("Gemini could not process the video.")
        time.sleep(4)
    sys.exit("Timed out waiting for Gemini to process the video.")


def blocks(r):
    for s in r.get("steps") or r.get("outputs") or []:
        if s.get("type") in ("text", "image"):
            yield s
        elif s.get("type") == "model_output":
            yield from s.get("content") or []


def interact(body):
    r = http("POST", BASE + "/v1beta/interactions", body, {"Api-Revision": "2026-05-20"})
    if r.get("status") in ("failed", "cancelled", "incomplete"):
        print(f"WARNING: status {r['status']}: {json.dumps(r.get('error'))}", file=sys.stderr)
    return r


def watch(a):
    if a.fps is not None and not 0 < a.fps <= 24:
        sys.exit("--fps must be above 0 and at most 24")
    yt = re.match(r"https?://(www\.|m\.)?(youtube\.com|youtu\.be)/", a.video)
    if not yt and not os.path.isfile(a.video):
        sys.exit("Give a local video file or a public YouTube link.")
    ask, f, head = a.ask or ASK, None, ""
    key()
    try:
        if yt:
            part = {"type": "video", "uri": a.video}
            proc = {"type": "static"}
            if a.start:
                proc["start_offset"] = f"{a.start:g}s"
            if a.end:
                proc["end_offset"] = f"{a.end:g}s"
            if a.fps:
                proc["fps"] = a.fps
        else:
            with tempfile.TemporaryDirectory() as t:
                out = os.path.join(t, "ref.mp4")
                dur, cuts = prep(a.video, a.start, a.end, out)
                f = upload(out)
            wait_active(f)
            fps = a.fps or (4 if dur <= 90 else 1)
            part = {"type": "video", "uri": f["uri"], "mime_type": "video/mp4"}
            proc = {"type": "static", "fps": fps}
            head = f"Measured: {dur:.2f}s, sampled {fps:g} fps, cuts at {cuts}"
            if a.start:
                head += f" (times count from {a.start:g}s of the original)"
            ask += f"\n\nffmpeg measurements of this clip, use for shot timing (may miss dissolves): {head}"
        if len(proc) > 1:
            part["processing"] = proc
        r = interact({"model": a.model, "input": [part, {"type": "text", "text": ask}]})
    finally:
        if f:
            http("DELETE", f"{BASE}/v1beta/{f['name']}")
    text = "\n".join(b["text"] for b in blocks(r) if b.get("type") == "text")
    if not text:
        sys.exit("No text returned: " + json.dumps(r)[:1200])
    text = (head + "\n\n" + text).strip()
    if a.out:
        with open(a.out, "w", encoding="utf-8") as o:
            o.write(text)
    print(text)


def image(a):
    inp = [{"type": "text", "text": a.prompt}]
    for p in a.ref or []:
        with open(p, "rb") as o:
            inp.append({"type": "image", "mime_type": mimetypes.guess_type(p)[0] or "image/png",
                        "data": base64.b64encode(o.read()).decode()})
    fmt = {"type": "image", "image_size": a.size}
    if a.aspect:
        fmt["aspect_ratio"] = a.aspect
    r = interact({"model": a.model, "input": inp, "response_format": fmt})
    for b in blocks(r):
        if b.get("type") == "image" and b.get("data"):
            raw = base64.b64decode(b["data"])
            ext = ".png" if raw[:4] == b"\x89PNG" else ".jpg" if raw[:2] == b"\xff\xd8" else ".webp"
            out = os.path.splitext(a.out)[0] + ext
            with open(out, "wb") as o:
                o.write(raw)
            print("saved", out)
            return
    sys.exit("No image returned: " + json.dumps(r)[:1200])


def main():
    P = argparse.ArgumentParser()
    S = P.add_subparsers(dest="c", required=True)
    S.add_parser("models")
    k = S.add_parser("check")
    k.add_argument("video")
    w = S.add_parser("watch")
    w.add_argument("video")
    w.add_argument("--ask")
    w.add_argument("--out")
    w.add_argument("--start", type=float, default=0)
    w.add_argument("--end", type=float)
    w.add_argument("--fps", type=float)
    w.add_argument("--model", default="gemini-4-hydrogen")
    i = S.add_parser("image")
    i.add_argument("prompt")
    i.add_argument("--out", required=True)
    i.add_argument("--ref", action="append")
    i.add_argument("--aspect")
    i.add_argument("--size", default="2K")
    i.add_argument("--model", default="gemini-nano-banana-2.1")
    a = P.parse_args()
    if a.c == "models":
        for m in http("GET", BASE + "/v1beta/models?pageSize=1000").get("models", []):
            print(m["name"])
    elif a.c == "check":
        with tempfile.TemporaryDirectory() as t:
            out = os.path.join(t, "ref.mp4")
            d, cuts = prep(a.video, 0, None, out)
            print(f"{d:.2f}s, {os.path.getsize(out)/1e6:.1f} MB, cuts {cuts}")
    else:
        {"watch": watch, "image": image}[a.c](a)


main()
