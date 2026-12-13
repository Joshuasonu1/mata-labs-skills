---
name: code-to-video-cpp
description: Render 3D looks made purely in C++ (no Blender/AE) as short reel openers, transitions or backgrounds, using the petergpt/cpp-3d-styles library. Use when the user asks for a "C++ style", "code-rendered 3D", "cpp-3d-styles", or a procedural 3D insert for a reel.
---

# C++ 3D styles for reels (Windows)

Tested 2026-12-13: `examples/wet-enamel` rendered 1280x720, 6 s, in 96 s. Silent.

## Setup on this PC
- Repo (sparse: `skills tools examples`): `%USERPROFILE%\Downloads\cpp-3d-styles`
- Compiler: winget `BrechtSanders.WinLibs.POSIX.UCRT`; `g++.exe` is under `%LOCALAPPDATA%\Microsoft\WinGet\Packages\BrechtSanders*\mingw64\bin`
- Python 3.12 and ffmpeg already installed.

## Find a look
In `skills/code-to-video-cpp`: `python scripts/styles.py find "<material, light, movement>"`, `show <id>`, `code <id>`, `extract <id> <new folder>`.
This is third-party code: read any source and build script before running it.

## Build and render
Add the `bin` folder to PATH, compile with `-std=c++20 -O3 -static -pthread`, run the repo's test if there is one.
Pipe frames to ffmpeg from **Bash** (Windows PowerShell 5.1 corrupts binary pipes):

```sh
./out/lamp.exe all 1280 | ffmpeg -y -f image2pipe -framerate 24 -i - -an -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart lamp.mp4
```

## Limits
- Examples are 16:9. For 9:16, don't crop: copy `main.cpp`, set `height=width*16/9`, multiply both screen coordinates passed to `picture()` by a zoom factor (lamp: 2.0), relax the width-multiple-of-16 check so 1080 passes. Check stills at a few frames first. A working copy is `examples/wet-enamel/vertical.cpp` (`ZOOM=2.0 ./out/vert.exe all 1080`), 1080x1920.
- Library builds (`print_study.py`) call `clang++` and `bash build.sh`; only the standalone example has been tested on Windows.
- No sound: add it in the normal SFX pass.
- Real people, footage, captions and Telugu text stay in Remotion; use these clips as inserts.
- MIT licence; Apple-related material in the repo is excluded.
