import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/google-fonts/Montserrat';
import {getLength} from '@remotion/paths';
import meta from './meta.json';
import cfg from '../config.json';

const {fontFamily} = loadFont('normal', {weights: ['700', '800'], subsets: ['latin']});
const out = Easing.bezier(0.16, 1, 0.3, 1);
const inOut = Easing.bezier(0.65, 0, 0.35, 1);
const CL = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ramp = (f: number, a: number, b: number, e = out) => interpolate(f, [a, b], [0, 1], {...CL, easing: e});

// World space = zoom-14 Web Mercator pixels, relative to the lake centre.
const merc = (lon: number, lat: number) => {
  const n = 256 * 2 ** 14;
  const s = Math.sin((lat * Math.PI) / 180);
  return [((lon + 180) / 360) * n, (0.5 - Math.log((1 + s) / (1 - s)) / (4 * Math.PI)) * n];
};
const [CX, CY] = merc(meta.center[0], meta.center[1]);
const local = (lon: number, lat: number): [number, number] => {
  const [x, y] = merc(lon, lat);
  return [x - CX, y - CY];
};

const ring = meta.ring.map(([lo, la]) => local(lo, la));
const PATH = 'M' + ring.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join(' L') + ' Z';
const LEN = getLength(PATH);

// Area (sq km) and straight-line distance, computed from the real coordinates.
const MPP = (156543.03392 * Math.cos((meta.center[1] * Math.PI) / 180)) / 2 ** 14;
const AREA =
  (Math.abs(ring.reduce((s, [x, y], i) => {
    const [nx, ny] = ring[(i + 1) % ring.length];
    return s + x * ny - nx * y;
  }, 0)) / 2) * MPP * MPP / 1e6;
const TARGET = local(cfg.to.lon, cfg.to.lat);
const KM = (Math.hypot(TARGET[0], TARGET[1]) * MPP) / 1000;
const ROUTE = `M0 0 C 120 180, ${TARGET[0] - 340} ${TARGET[1] - 10}, ${TARGET[0]} ${TARGET[1]}`;
const ROUTE_LEN = getLength(ROUTE);

// Camera was tuned on a lake ~330 world px wide and a landmark ~750 px away; these rescale it.
const span = (i: number) => Math.max(...ring.map((p) => p[i])) - Math.min(...ring.map((p) => p[i]));
const FIT = 330 / Math.max(span(0), span(1));
const FAR = Math.min(FIT, 750 / Math.hypot(TARGET[0], TARGET[1]));
const PERSP = 2200;
type Cam = {x: number; y: number; s: number; tilt: number; rot: number};
const camera = (f: number): Cam => {
  const keys = [0, 75, 190, 250, 330];
  const k = (v: number[]) => interpolate(f, keys, v, {...CL, easing: inOut});
  return {
    x: k([0, 0, 0, TARGET[0] * 0.5, TARGET[0] * 0.55]),
    y: k([0, 60 / FIT, 30 / FIT, TARGET[1] * 0.8, TARGET[1] * 0.85]),
    s: Math.exp(k([0.2, 2.5 * FIT, 2.8 * FIT, 1.45 * FAR, 1.55 * FAR].map(Math.log))),
    tilt: k([0, 46, 52, 44, 48]),
    rot: k([-18, 0, 9, -4, -8]),
  };
};

// Same maths as the CSS transform, so upright labels stick to ground points.
const project = (c: Cam, [px, py]: [number, number]) => {
  const t = (c.tilt * Math.PI) / 180;
  const r = (c.rot * Math.PI) / 180;
  const x = (px - c.x) * c.s;
  const y = (py - c.y) * c.s;
  const rx = x * Math.cos(r) - y * Math.sin(r);
  const ry = x * Math.sin(r) + y * Math.cos(r);
  const k = PERSP / (PERSP - ry * Math.sin(t));
  return [540 + rx * k, 960 + ry * Math.cos(t) * k];
};

const Plate: React.FC<{name: 'near' | 'far'; feather?: boolean}> = ({name, feather}) => {
  const p = meta.plates[name];
  const unit = 2 ** (14 - p.z);
  const size = p.n * 256 * unit;
  const mask = feather ? 'radial-gradient(closest-side, #000 72%, transparent 99%)' : undefined;
  return (
    <div style={{position: 'absolute', left: p.ox * unit - CX, top: p.oy * unit - CY, width: size, height: size, WebkitMaskImage: mask, maskImage: mask}}>
      {Array.from({length: p.n * p.n}, (_, q) => {
        const i = q % p.n;
        const j = Math.floor(q / p.n);
        const t = 256 * unit;
        return <Img key={q} src={staticFile(`${name}/${i}_${j}.jpg`)} style={{position: 'absolute', left: i * t, top: j * t, width: t + unit, height: t + unit}} />;
      })}
    </div>
  );
};

const Pin: React.FC<{at: number[]; title: string; sub?: string; show: number; rise?: number}> = ({at, title, sub, show, rise = 150}) => (
  <div style={{position: 'absolute', left: at[0], top: at[1], opacity: show, fontFamily, color: '#fff', textShadow: '0 3px 14px rgba(0,0,0,.85)'}}>
    <div style={{position: 'absolute', left: -9, top: -9, width: 18, height: 18, borderRadius: 9, background: '#fff', boxShadow: '0 0 16px rgba(0,0,0,.6)'}} />
    <div style={{position: 'absolute', left: -1.5, bottom: 0, width: 3, height: rise * show, background: '#fff'}} />
    <div style={{position: 'absolute', bottom: rise * show + 10, left: -300, width: 600, textAlign: 'center', lineHeight: 1.05}}>
      <div style={{fontSize: 38, fontWeight: 800, letterSpacing: 2}}>{title}</div>
      {sub ? <div style={{fontSize: 54, fontWeight: 800}}>{sub}</div> : null}
    </div>
  </div>
);

const BigNumber: React.FC<{value: string; caption: string; show: number}> = ({value, caption, show}) => (
  <div style={{position: 'absolute', left: 0, width: '100%', top: 1330, textAlign: 'center', fontFamily, color: '#fff', opacity: show, transform: `translateY(${(1 - show) * 60}px)`, textShadow: '0 6px 30px rgba(0,0,0,.9)'}}>
    <div style={{fontSize: 210, fontWeight: 800, lineHeight: 1, fontVariantNumeric: 'tabular-nums'}}>{value}</div>
    <div style={{fontSize: 46, fontWeight: 700, letterSpacing: 10, marginTop: 8}}>{caption}</div>
  </div>
);

export const GlowMap: React.FC = () => {
  const f = useCurrentFrame();
  const c = camera(f);
  const draw = ramp(f, 62, 108, inOut);
  const fill = ramp(f, 92, 122);
  const red = ramp(f, 190, 215);
  const route = ramp(f, 200, 250, inOut);
  const pulse = 0.85 + 0.15 * Math.sin(f / 6);
  const neon = `rgb(${Math.round(70 + 185 * red)}, ${Math.round(255 - 205 * red)}, ${Math.round(60 - 20 * red)})`;
  const sharp = {fill: 'none', strokeLinejoin: 'round', strokeLinecap: 'round'} as const;
  const layer = (child: React.ReactNode, style?: React.CSSProperties) => (
    <svg width={1} height={1} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', ...style}}>{child}</svg>
  );
  const dash = {strokeDasharray: LEN, strokeDashoffset: LEN * (1 - draw)};

  return (
    <AbsoluteFill style={{background: '#8a7a5c', overflow: 'hidden'}}>
      <AbsoluteFill style={{perspective: PERSP, perspectiveOrigin: '540px 960px', filter: 'saturate(1.25) contrast(1.12)'}}>
        <div style={{position: 'absolute', left: 540, top: 960, transformOrigin: '0 0', transform: `rotateX(${c.tilt}deg) rotateZ(${c.rot}deg) scale(${c.s}) translate(${-c.x}px, ${-c.y}px)`}}>
          <Plate name="far" />
          <Plate name="near" feather />
          {layer(<path d={PATH} fill={neon} opacity={0.42 * fill * pulse} />, {mixBlendMode: 'screen'})}
          {layer(<path d={PATH} {...sharp} {...dash} stroke={neon} strokeWidth={22 / c.s} opacity={draw > 0 ? 0.9 : 0} />, {filter: `blur(${14}px)`})}
          {layer(<path d={PATH} {...sharp} {...dash} stroke={neon} strokeWidth={9 / c.s} opacity={draw > 0 ? 1 : 0} />)}
          {layer(<path d={PATH} {...sharp} {...dash} stroke="#fff" strokeWidth={2.5 / c.s} opacity={draw > 0 ? 0.9 : 0} />)}
          {layer(<path d={ROUTE} {...sharp} stroke="#ff3b30" strokeWidth={10 / c.s} strokeDasharray={ROUTE_LEN} strokeDashoffset={ROUTE_LEN * (1 - route)} opacity={route > 0 ? 1 : 0} />)}
        </div>
      </AbsoluteFill>
      {/* horizon haze and lower shade for legibility */}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(190,215,240,.85) 0%, rgba(190,215,240,0) 24%, rgba(0,0,0,0) 62%, rgba(0,0,0,.55) 100%)', opacity: ramp(f, 20, 75)}} />
      <Pin at={project(c, [0, 0])} title={cfg.title} show={ramp(f, 100, 118) * (1 - ramp(f, 205, 225))} rise={250} />
      <Pin at={project(c, TARGET)} title={cfg.to.name} sub={`${KM.toFixed(1)} KM`} show={ramp(f, 244, 262)} />
      <Pin at={project(c, [0, 0])} title={cfg.title} show={ramp(f, 244, 262)} />
      <BigNumber value={(AREA * ramp(f, 112, 160)).toFixed(2)} caption={cfg.areaCaption} show={ramp(f, 110, 126) * (1 - ramp(f, 188, 200))} />
      <BigNumber value={(KM * ramp(f, 252, 290)).toFixed(1)} caption="KM · STRAIGHT LINE" show={ramp(f, 250, 266)} />
      {/* cloud flash on the dive */}
      <AbsoluteFill style={{background: '#fff', opacity: interpolate(f, [18, 34, 55], [0, 0.4, 0], CL), filter: 'blur(2px)'}} />
    </AbsoluteFill>
  );
};
