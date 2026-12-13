import fs from 'node:fs';
const UA = {headers: {'User-Agent': 'animation-study/1.0'}};
const get = async (u) => { const r = await fetch(u, UA); if (!r.ok) throw new Error(r.status + ' ' + u); return r; };
const cfg = JSON.parse(fs.readFileSync('config.json', 'utf8'));
const q = await (await get('https://nominatim.openstreetmap.org/search?format=json&polygon_geojson=1&limit=3&q=' + encodeURIComponent(cfg.query))).json();
const hit = q.find((h) => /Polygon/.test(h.geojson.type));
if (!hit) throw new Error('No outline (polygon) found for: ' + cfg.query);
const ring = hit.geojson.type === 'Polygon' ? hit.geojson.coordinates[0] : hit.geojson.coordinates.map((p) => p[0]).sort((a, b) => b.length - a.length)[0];
const lon = +hit.lon, lat = +hit.lat;
const px = (lo, la, z) => { const n = 256 * 2 ** z, s = Math.sin(la * Math.PI / 180); return [(lo + 180) / 360 * n, (0.5 - Math.log((1 + s) / (1 - s)) / (4 * Math.PI)) * n]; };
const meta = {ring, center: [lon, lat], plates: {}};
for (const [name, z, half] of [['near', 14, 7], ['far', 11, 7]]) {
  const [cx, cy] = px(lon, lat, z); const tx = Math.floor(cx / 256) - half, ty = Math.floor(cy / 256) - half, n = half * 2 + 1;
  fs.mkdirSync(`public/${name}`, {recursive: true});
  for (let i = 0; i < n; i++) await Promise.all(Array.from({length: n}, async (_, j) => {
    const r = await get(`https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/${z}/${ty + j}/${tx + i}.jpg`);
    fs.writeFileSync(`public/${name}/${i}_${j}.jpg`, Buffer.from(await r.arrayBuffer()));
  }));
  meta.plates[name] = {z, n, ox: tx * 256, oy: ty * 256};
}
fs.writeFileSync('src/meta.json', JSON.stringify(meta));
console.log(hit.display_name, ring.length, lat, lon);
