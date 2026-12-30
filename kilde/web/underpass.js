// The underpass on Vesterskovvej: the road dives under the railway and Søvej, while the tracks stay at street level.
// The cross-sections come from kilde/underfoering.py. Row: 0 s, 1 x, 2 y, 3 nx, 4 ny, 5 z road, 6 z walkway,
// offsets: 7 south bank top, 8 south wall, 9 south railing, 10 north railing, 11 north wall, 12 north bank top; 13 z of the northern walkway (6 is then the southern one).
// Roads in an open cutting under an ordinary railway bridge (kilde/grave.py) use the same rows; they are marked open and bring their own pillars and signs.
import * as THREE from 'three';
const DECK0 = [[-.6, 1.0], [-.5, .3]];                     // underside and parapet of the railway deck and of Søvej
const PIL = 3.05, PR = .36;                               // round pillars between the two carriageways
export function makeUnder(U) {
  const OP = !!U.open, DECK = OP ? U.decks.map(() => [U.lo, .3]) : DECK0, FT = U.foot ?? .5; for (const r of U.rows) { if (r.length < 14) r.push(r[6]); if (r.length < 16) r.push(r[9], r[10]); }
  const R = U.rows, n = R.length, at = (r, o) => [r[1] + r[3] * o, r[2] + r[4] * o], decks = U.decks, b = [1e9, 1e9, -1e9, -1e9];
  for (const r of R) for (const o of [r[7], r[12]]) { const p = at(r, o); b[0] = Math.min(b[0], p[0]); b[1] = Math.min(b[1], p[1]); b[2] = Math.max(b[2], p[0]); b[3] = Math.max(b[3], p[1]); }
  const side = (r, x, y) => (x - r[1]) * r[4] - (y - r[2]) * r[3];        // metres ahead of a cross-section
  // where in the cutting is (x, y)? The values of the row there, with the offset in o; null outside
  const find = (x, y) => { if (x < b[0] || y < b[1] || x > b[2] || y > b[3] || side(R[0], x, y) < 0 || side(R[n - 1], x, y) > 0) return null;
    let lo = 0, hi = n - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (side(R[m], x, y) >= 0) lo = m; else hi = m; }
    const p = R[lo], q = R[hi], d0 = side(p, x, y), d1 = -side(q, x, y), t = d0 + d1 > 1e-6 ? d0 / (d0 + d1) : 0, v = p.map((a, i) => a + (q[i] - a) * t); v.o = (x - v[1]) * v[3] + (y - v[2]) * v[4];
    return v.o < v[7] || v.o > v[12] ? null : v; };
  const under = s => decks.findIndex(d => s >= d[0] && s <= d[1]);
  const gate = v => U.gates && U.gates.some(([s, w, k]) => Math.abs(v[0] - s) < w && (k < 0 ? v.o < v[9] : v.o > v[10]));      // a side path comes down the bank
  const stair = v => gate(v) || U.stair.some(([s, w, k]) => Math.abs(v[0] - s) < w && (k < 0 ? v.o < v[9] : v.o > v[10]));
  const height = v => { const o = v.o; if (o >= v[14] && o <= v[15]) return v[5]; if (o >= v[9] && o < v[14]) return v[5] + (v[6] - v[5]) * (v[14] - o) / (v[14] - v[9]); if (o <= v[10] && o > v[15]) return v[5] + (v[13] - v[5]) * (o - v[15]) / (v[10] - v[15]); if (o >= v[8] && o <= v[11]) return o < 0 ? v[6] : v[13]; const [a, e, z] = o < v[8] ? [v[8], v[7], v[6]] : [v[11], v[12], v[13]], t = Math.min(1, Math.abs(o - a) / (Math.abs(e - a) || 1)); return z - t * z; };
  // [height of the ground, height of a deck above it or -1]; null outside the cutting
  const surf = (x, y) => { const v = find(x, y); return v && [height(v), under(v[0]) >= 0 ? 0 : -1]; };
  const posts = U.posts || []; if (!OP) { const [a, e] = U.rail; for (let s = a + 3; s < e - 1; s += 6) posts.push([s, PIL, PR]); const m = (decks[1][0] + decks[1][1]) / 2; for (const s of [m - 2.6, m + 2.6]) posts.push([s, PIL, .3]); }
  // may somebody at height z be here? undefined = nothing special
  const bar = (x, y, z) => { const v = find(x, y); if (!v) return undefined; if (z > -.7 && under(v[0]) >= 0) return undefined; const o = v.o, zw = o < 0 ? v[6] : v[13];
    if (!U.verge && zw - v[5] > .2 && Math.min(Math.abs(o - v[9]), Math.abs(o - v[10])) < .18) return true; if ((o < v[8] + .15 || o > v[11] - .15) && zw < -.12 && !stair(v)) return true;
    return posts.some(p => Math.hypot(v[0] - p[0], o - p[1]) < p[2] + .12) ? true : undefined; };
  // people on foot keep to the raised walkways: on the south side beside the cycle track, on the north side along the path
  const walk = (x, y) => { const v = find(x, y); if (!v) return [x, y]; const k = Math.min(1, -v[6] / .4), o = v.o; let t = o; if (OP) { const [a, e] = o < 0 ? [v[8], v[9]] : [v[10], v[11]]; if (e - a > 1.2 && o > a - 1 && o < e + 1) t = o + (Math.max(a + .4, Math.min(e - .4, o)) - o) * k; } else if (o < -2.5 && o > v[8]) t = o + (Math.min(-7.2, o - 2.3 + Math.max(0, -7.9 - (o - 2.3))) - o) * k; else if (o > v[10] - 1.5 && o < v[11] + .3) t = o + (Math.max(v[10] + .4, Math.min(v[11] - .4, o)) - o) * k; return [v[1] + v[3] * t, v[2] + v[4] * t]; };
  // is there air at this point? (keeps the camera out of earth and concrete)
  const air = (x, y, z) => { const v = find(x, y); if (!v) return z > .25; const k = under(v[0]); if (k >= 0) return z < DECK[k][0] - .12 && z > height(v) + .2 || z > 1.1; return z > height(v) + .25; };

  // ---- the shapes. quad(A, p0..p3, uvs, colour, 1) wants the corners counter-clockwise seen from outside
  function build(scene, quad, grassMat, wallMat) {
    const acc = () => ({ pos: [], nor: [], uv: [], col: [], idx: [] }), G = acc(), C = acc(), M = acc();
    const GR = [.075, .115, .045], CO = [.36, .355, .33], CD = [.27, .265, .25], PV = [.20, .195, .185], ME = [.42, .44, .45], dim = (c, k) => c.map(v => v * k);
    const P = (r, o, z) => [...at(r, o), z], both = (A, a, e, c, d, col) => { quad(A, a, e, c, d, null, col, 1); quad(A, e, a, d, c, null, col, 1); };
    const lerpRow = s => { let i = 0; while (i < n - 2 && R[i + 1][0] <= s) i++; const p = R[i], q = R[i + 1], t = (s - p[0]) / (q[0] - p[0] || 1); return p.map((a, k) => a + (q[k] - a) * t); };
    const box = (A, s0, s1, o0, o1, z0, z1, col) => { const a = lerpRow(s0), e = lerpRow(s1), c = [[a, o0], [e, o0], [e, o1], [a, o1]]; for (let i = 0; i < 4; i++) { const [p, u] = c[i], [q, w] = c[(i + 1) % 4]; quad(A, P(p, u, z0), P(q, w, z0), P(q, w, z1), P(p, u, z1), null, col, 1); } quad(A, ...c.map(([r, o]) => P(r, o, z1)), null, col, 1); quad(A, ...c.map(([r, o]) => P(r, o, z0)).reverse(), null, col, 1); };
    for (let i = 0; i + 1 < n; i++) { const a = R[i], e = R[i + 1], L = e[0] - a[0];
      if (L < .01) {                                        // portal of the railway tunnel: concrete across the end of the banks
        const w = Math.abs(a[7]) + a[12] > Math.abs(e[7]) + e[12] ? a : e, t = w === a ? e : a; both(C, P(w, w[7], w[6]), P(w, t[8], w[6]), P(w, t[8], 0), P(w, w[7], 0), CO); both(C, P(w, t[11], w[6]), P(w, w[12], w[6]), P(w, w[12], 0), P(w, t[11], 0), CO); continue; }
      const k = under((a[0] + e[0]) / 2), f = k >= 0 && OP ? .62 : k === 0 ? .42 : k === 1 ? .7 : 1, tun = k === 0 && !OP, S = (A, o0, z0, o1, z1, col) => quad(A, P(a, a[o0], a[z0] ?? 0), P(e, e[o0], e[z0] ?? 0), P(e, e[o1], e[z1] ?? 0), P(a, a[o1], a[z1] ?? 0), null, col, 1);
      S(tun || U.path && k >= 0 ? C : G, 14, 5, 15, 5, tun || U.path && k >= 0 ? dim(PV, .5) : GR); if (U.verge) { S(G, 9, 6, 14, 5, dim(GR, f)); S(G, 15, 5, 10, 13, dim(GR, f)); }                                        // floor, seen as median and verges between the lanes
      S(U.verge || U.grass ? G : C, 8, 6, 9, 6, dim(U.verge || U.grass ? GR : PV, f)); S(U.verge || U.grass ? G : C, 10, 13, 11, 13, dim(U.verge || U.grass ? GR : PV, f));                                // raised walkways
      if (!U.verge) quad(C, P(e, e[9], e[5]), P(a, a[9], a[5]), P(a, a[9], a[6]), P(e, e[9], e[6]), null, dim(CD, f), 1); if (!U.verge) quad(C, P(a, a[10], a[5]), P(e, e[10], e[5]), P(e, e[10], e[13]), P(a, a[10], a[13]), null, dim(CD, f), 1);
      for (const [w, t, sg, y] of [[8, 7, -1, 6], [11, 12, 1, 13]]) {                                       // outer walls: up to street level, or half a metre with a grass bank behind
        const steep = Math.abs(a[t] - a[w]) < .3 && Math.abs(e[t] - e[w]) < .3, top = r => steep ? U.path && k >= 0 ? -.03 : .02 : Math.min(0, r[y] + FT), st = U.stair.some(([s, q, d]) => d === sg && e[0] > s - q && a[0] < s + q);
        if (!st && (steep || FT > .1)) { const q = [P(a, a[w], a[y]), P(e, e[w], e[y]), P(e, e[w], top(e)), P(a, a[w], top(a))]; sg > 0 ? quad(C, ...q, null, dim(CO, f), 1) : quad(C, q[1], q[0], q[3], q[2], null, dim(CO, f), 1);
          if (!tun && !(U.path && k >= 0) && a[y] < -.05) { const c = [P(a, a[w], top(a)), P(e, e[w], top(e)), P(e, e[w] + sg * .28, top(e)), P(a, a[w] + sg * .28, top(a))]; sg > 0 ? quad(C, ...c, null, CO, 1) : quad(C, ...c.reverse(), null, CO, 1); } }
        if (U.path && steep && k < 0 && a[y] < -.3) { const o = r => r[w] + sg * .14; for (const h of [.5, 1.0]) both(M, P(a, o(a), h), P(e, o(e), h), P(e, o(e), h + .05), P(a, o(a), h + .05), ME); both(M, P(a, o(a), 0), [P(a, o(a), 0)[0] + (e[1] - a[1]) / L * .05, P(a, o(a), 0)[1] + (e[2] - a[2]) / L * .05, 0], [P(a, o(a), 0)[0] + (e[1] - a[1]) / L * .05, P(a, o(a), 0)[1] + (e[2] - a[2]) / L * .05, 1.05], P(a, o(a), 1.05), ME); }      // a railing along the top where the sides are walls
        if (!steep) { const q = [P(a, a[w], a[y]), P(e, e[w], e[y]), P(e, e[t] + sg * .05, .004), P(a, a[t] + sg * .05, .004)]; sg > 0 ? quad(G, ...q, null, dim(GR, f), 1) : quad(G, ...q.reverse(), null, dim(GR, f * 1.6), 1); } }
      for (const [o, y] of [[9, 6], [10, 13]]) { if (U.verge || a[y] - a[5] < .2) continue; const c = dim(ME, f), sg = o === 9 ? -.1 : .1;                       // railings along the raised walkways
        for (const h of [.12, 1.0]) both(M, P(a, a[o] + sg, a[y] + h), P(e, e[o] + sg, e[y] + h), P(e, e[o] + sg, e[y] + h + .05), P(a, a[o] + sg, a[y] + h + .05), c);
        const m = Math.max(1, Math.round(L / (OP ? 2 : .2))); for (let q = 0; q < m; q++) { const t = q / m, w = q % 10 ? .022 : .06, r = a.map((v, j) => v + (e[j] - v) * t), u = a.map((v, j) => v + (e[j] - v) * (t + w / L)); both(M, P(r, r[o] + sg, r[y]), P(u, u[o] + sg, u[y]), P(u, u[o] + sg, u[y] + 1.03), P(r, r[o] + sg, r[y] + 1.03), c); } } }
    decks.forEach(([s0, s1], k) => { const [lo, par] = DECK[k], rows = R.filter((r, i) => r[0] >= s0 && r[0] <= s1 && !(i && (k === 0 || U.path) && r[0] === s1 && R[i - 1][0] === s1) && !((k === 0 || U.path) && r[0] === s0 && R[i + 1][0] === s0)), A = r => r[7] - .3, B = r => r[12] + .3;
      for (let i = 0; i + 1 < rows.length; i++) { const a = rows[i], e = rows[i + 1]; quad(U.path && !U.bare ? G : C, P(a, A(a), -.012), P(e, A(e), -.012), P(e, B(e), -.012), P(a, B(a), -.012), null, U.path ? U.bare ? [.17, .16, .15] : GR : k ? OP ? [.085, .082, .08] : PV : [.17, .16, .15], 1); quad(C, P(a, B(a), lo), P(e, B(e), lo), P(e, A(e), lo), P(a, A(a), lo), null, dim(CD, .4), 1); }
      for (const [r, d] of [[rows[0], -1], [rows[rows.length - 1], 1]]) { const g = U.path ? R.filter(q => q[0] === r[0]).reduce((p, q) => q[12] - q[7] > p[12] - p[7] ? q : p) : r, a = U.path ? g[7] - .3 : OP ? r[7] - 1 : Math.min(r[7], -12) - (k ? .5 : 5), e = U.path ? g[12] + .3 : OP ? r[12] + 1 : Math.max(r[12], 15) + (k ? 1 : 6); both(C, P(r, a, lo), P(r, e, lo), P(r, e, .14), P(r, a, .14), CO);
        const s = r[0] + d * .16; if (!k && !OP) { const u = lerpRow(Math.max(U.rows[0][0], s)); u[3] = r[3]; u[4] = r[4];      // corrugated steel guard along the tracks, held by brackets on the edge of the deck
          for (let q = 0; q < 6; q++) { const z = .05 + q * .16, z1 = z + .16, out = q % 2 ? .07 : 0, v = r.slice(), w = r.slice(); for (const [t, x] of [[v, out], [w, .07 - out]]) { t[1] = u[1] + r[4] * d * x; t[2] = u[2] - r[3] * d * x; } both(M, P(v, a, z), P(v, e, z), P(w, e, z1), P(w, a, z1), ME); }
          for (let o = a + 1; o < e; o += 2.1) both(M, P(u, o, -.5), P(u, o + .16, -.5), P(u, o + .16, .3), P(u, o, .3), dim(ME, .8)); }
        else { for (const h of [.35, .65, 1.0]) both(M, P(r, a, h), P(r, e, h), P(r, e, h + .06), P(r, a, h + .06), ME); for (let o = a; o < e; o += OP ? 1.6 : .16) both(M, P(r, o, .14), P(r, o + .025, .14), P(r, o + .025, 1.02), P(r, o, 1.02), ME); } }
      // piers along both sides with openings to the walkways, and a low wall under the railing
      if (!OP) for (const o of [9, 10]) { const step = k ? (s1 - s0 - 1.4) / 2 : 5.04; for (let s = s0 + .1; s < s1 - .6; s += step) { const r = lerpRow(s + .4), c = r[o] + (o === 9 ? -.35 : .35); box(C, s, s + (k ? .9 : 1.5), c - .28, c + .28, r[5] - .2, lo, dim(CO, k ? .75 : .5)); } } });
    // round pillars in the median
    const pg = new THREE.CylinderGeometry(1, 1, 1, 18), pm = new THREE.InstancedMesh(pg, wallMat.clone(), posts.length), m4 = new THREE.Matrix4(); pm.material = new THREE.MeshStandardMaterial({ color: new THREE.Color().setRGB(.20, .20, .185), roughness: .9 });
    if (OP) { posts.forEach(([s, o, r]) => { const q = lerpRow(s); box(C, s - .3, s + .3, o - r, o + r, q[5] - .3, DECK[0][0] + .02, dim(CO, .85)); }); pm.count = 0; }
    else posts.forEach(([s, o, r], i) => { const q = lerpRow(s), lo = DECK[under(s)][0], [x, y] = at(q, o); m4.makeScale(r, lo - q[5] + .2, r).setPosition(x, (lo + q[5] - .2) / 2, -y); pm.setMatrixAt(i, m4); }); pm.castShadow = pm.receiveShadow = true; pm.frustumCulled = false; scene.add(pm);
    // lamps on the outer walls inside
    const L = []; if (!OP) for (let s = U.rail[0] + 4; s < U.rail[1] - 2; s += 7.5) { const r = lerpRow(s); L.push([...at(r, r[8] + .2), r[6] + 2.35], [...at(r, r[11] - .2), r[6] + 2.35]); }
    const lm = new THREE.InstancedMesh(new THREE.SphereGeometry(.16, 12, 8), new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(1.6, 1.15, .5) }), L.length); L.forEach((p, i) => { m4.makeScale(1, .8, 1).setPosition(p[0], p[2], -p[1]); lm.setMatrixAt(i, m4); }); lm.frustumCulled = false; scene.add(lm);
    // stairs down from Søvej
    for (const [s, w, k] of U.stair) { const r = lerpRow(s), o0 = k < 0 ? r[8] : r[11], o1 = k < 0 ? r[7] : r[12], N = Math.round(-r[6] / .17); for (let i = 0; i < N; i++) { const a = o0 + (o1 - o0) * i / N, e = o0 + (o1 - o0) * (i + 1) / N; box(C, s - w, s + w, Math.min(a, e), Math.max(a, e), r[6] - .3, r[6] - r[6] * (i + 1) / N, [.33, .325, .31]); }
      for (const q of [s - w, s + w]) { const v = lerpRow(q); both(M, P(v, o0, v[6] + .9), P(v, o1, .9), P(v, o1, .96), P(v, o0, v[6] + .96), ME); for (const t of [0, .33, .66, 1]) { const o = o0 + (o1 - o0) * t, z = v[6] * (1 - t); both(M, P(v, o, z), P(v, o + .05, z), P(v, o + .05, z + .95), P(v, o, z + .95), ME); } } }
    // headroom signs over the way in from both sides
    for (const T of [...new Set(OP ? U.signs.map(q => q[2]) : ['4,0 m'])]) { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#c4161c'; g.beginPath(); g.arc(128, 128, 126, 0, 7); g.fill(); g.fillStyle = '#f4f4f0'; g.beginPath(); g.arc(128, 128, 98, 0, 7); g.fill(); g.fillStyle = '#111'; g.font = '700 74px "Helvetica Neue",Helvetica,Arial,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(T, 128, 130); for (const s of [-1, 1]) { g.beginPath(); g.moveTo(108, 128 + s * 88); g.lineTo(148, 128 + s * 88); g.lineTo(128, 128 + s * 58); g.fill(); }
      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const mt = new THREE.MeshStandardMaterial({ map: t, roughness: .5 });
      for (const [s, o, d] of OP ? U.signs.filter(q => q[2] === T).map(([d, o]) => [d < 0 ? U.rail[0] : U.rail[1], o, d]) : [[U.rail[0], .2, -1], [U.rail[1], 7.6, 1]]) { const r = lerpRow(s + d * .01), p = at(r, o), o3 = new THREE.Mesh(new THREE.CircleGeometry(.42, 28), mt), fx = r[4] * d, fy = -r[3] * d; if (OP) o3.scale.setScalar(.85); o3.position.set(p[0] + fx * (OP ? .06 : .3), OP ? U.lo / 2 + .06 : -.15, -(p[1] + fy * (OP ? .06 : .3))); o3.rotation.y = Math.atan2(fx, -fy); scene.add(o3); } }
    for (const [A, m] of [[G, grassMat], [C, wallMat], [M, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .5, metalness: .3 })]]) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(A.pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(A.nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(A.col, 4)); g.setIndex(A.idx); const o = new THREE.Mesh(g, m); o.castShadow = A !== G; o.receiveShadow = true; scene.add(o); }
  }
  return { U, open: OP, surf, bar, air, walk, find, under, build, bounds: b, deckOf: (x, y) => { const v = find(x, y); return v ? under(v[0]) : -1; } };
}
// all the places where a road lies below the ground, as one
export function joinUnder(sites) {
  const L = sites.map(makeUnder), at = (x, y) => { for (const u of L) if (x >= u.bounds[0] && y >= u.bounds[1] && x <= u.bounds[2] && y <= u.bounds[3] && u.find(x, y)) return u; return null; };
  return { sites: L, surf: (x, y) => at(x, y)?.surf(x, y) ?? null, bar: (x, y, z) => at(x, y)?.bar(x, y, z), air: (x, y, z) => { const u = at(x, y); return u ? u.air(x, y, z) : z > .25; }, walk: (x, y) => at(x, y)?.walk(x, y) ?? [x, y],
    find: (x, y) => at(x, y)?.find(x, y) ?? null, build: (...a) => L.forEach(u => u.build(...a)), deckOf: (x, y) => { const u = at(x, y); return u ? u.deckOf(x, y) < 0 ? -1 : u.open ? 1 : u.deckOf(x, y) : -1; },
    // the decks of the nearest place, for the shaders that keep rain and snow out from under them
    dry(x, y, k, s) { let b = null, d = 1e9; for (const u of L) { const c = Math.hypot((u.bounds[0] + u.bounds[2]) / 2 - x, (u.bounds[1] + u.bounds[3]) / 2 - y); if (c < d) { d = c; b = u; } } if (b === this.last) return; this.last = b; const U = b.U, r = U.rows.find(r => r[0] >= U.rail[0]), s0 = r[0], e = U.decks[1] || [-1e4, -1e4]; k.set(r[1], r[2], r[4], -r[3]); s.set(U.rail[0] - s0, U.rail[1] - s0, e[0] - s0, e[1] - s0); } };
}
// the ground plane with the cutting taken out: the squares it goes through are replaced by what is left of them
export function groundGeometry(size, n, hole) {
  const c = size / n, cut = new Set(hole.cells.map(([i, j]) => i * 1000 + j)), pos = [], idx = [];
  for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) pos.push(-size / 2 + i * c, -size / 2 + j * c, 0);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) if (!cut.has(i * 1000 + j)) { const a = j * (n + 1) + i; idx.push(a, a + 1, a + n + 2, a, a + n + 2, a + n + 1); }
  for (const rings of hole.polys) { const v = rings.map(r => r.map(p => new THREE.Vector2(p[0], p[1]))); v.forEach((r, k) => { if (THREE.ShapeUtils.isClockWise(r) !== k > 0) r.reverse(); }); const b = pos.length / 3; for (const r of v) for (const p of r) pos.push(p.x, p.y, 0); for (const f of THREE.ShapeUtils.triangulateShape(v[0], v.slice(1))) idx.push(b + f[0], b + f[1], b + f[2]); }
  const g = new THREE.BufferGeometry(), k = pos.length / 3; g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(Array.from({ length: k * 3 }, (_, i) => i % 3 === 2 ? 1 : 0), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(k * 2), 2)); g.setIndex(idx); return g;
}
