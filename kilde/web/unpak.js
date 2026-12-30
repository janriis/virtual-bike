// Unpacks the data written by pak.py into window.DATA. Imported first in main.js, so the rest of the code sees the data as if it had never been packed.
import { unzlibSync } from 'three/addons/libs/fflate.module.js';

const QUADS = [['w', 1], ['r', 1], ['b', 1], ['s', 5]];          // as in pak.py
const bytes = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return unzlibSync(u); };
const text = u => JSON.parse(new TextDecoder().decode(u));
const base64 = u => { const p = []; for (let i = 0; i < u.length; i += 0x8000) p.push(String.fromCharCode.apply(null, u.subarray(i, i + 0x8000))); return btoa(p.join('')); };

function houses(piece) {
  const u = bytes(piece), n = u[0] | u[1] << 8 | u[2] << 16 | u[3] << 24, list = text(u.subarray(4, 4 + n)); let at = 4 + n;
  for (const [key, k0] of QUADS) {
    const own = list.filter(h => typeof h[key] === 'number'), N = own.reduce((s, h) => s + h[key], 0), W = k0 + 12, a = new Int32Array(N * W);
    for (let c = 0; c < W; c++) for (let i = 0; i < N; i++) { let z = 0, s = 0, b; do { b = u[at++]; z |= (b & 127) << s; s += 7; } while (b & 128); a[i * W + c] = z & 1 ? -(z + 1 >> 1) : z >> 1; }
    let i = 0;
    for (const h of own) { const l = new Array(h[key] * W); let o = 0;
      for (let q = 0; q < h[key]; q++, i++) { for (let k = 0; k < k0; k++) l[o + k] = a[i * W + k];
        for (let k = 0; k < 3; k++) { const s = i * W + k0 + k, p = o + k0 + k, p0 = a[s] + (q ? l[p - W] : 0), p1 = p0 + a[s + 3], p2 = p1 + a[s + 6]; l[p] = p0; l[p + 3] = p1; l[p + 6] = p2; l[p + 9] = p2 + p0 - p1 + a[s + 9]; }
        o += W; }
      h[key] = l; }
  }
  return list;
}

export function unpak(P) {
  const D = {}; for (const k in P.rest) D[k] = text(bytes(P.rest[k]));
  const { masks, ...pictures } = P.plain; Object.assign(D, pictures);
  D.people.concat(D.rider || []).forEach((p, i) => { p.glb = 'data:model/gltf-binary;base64,' + base64(bytes(P.glb[p.glb])); p.mask = masks[i]; });
  D.town.hand = P.hand.flatMap(houses);
  return D;
}

if (typeof window !== 'undefined' && window.PAK) { window.DATA = unpak(window.PAK); delete window.PAK; }
