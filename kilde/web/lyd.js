// Ambient sound of the town: real recordings (see lyd/LICENS.md) looped and mixed after weather, place, speed and the cars nearby.
// The files are put in window.LYD (base64 mp3) by build_web.py, so the page still is one file that opens from disk.
// Browsers only let sound start after a click or a key press, so init() is called on those.
const LOOPS = { by: 22, fugle: 28, regn: 16, vind: 12 };      // loop length in seconds, as cut when the files were made
const KEY = 'rundtur-lyd';

export function createSound({ st, weather, cars }) {
  let ctx = null, master = null, on = true, next = 0;
  try { on = localStorage.getItem(KEY) !== 'fra'; } catch (e) { }
  const layers = {}, voices = [];

  const glide = (p, v, tc) => p.setTargetAtTime(v, ctx.currentTime, tc || 0.6);
  // a looping source through a low-pass filter, a gain and a panner
  function chain(rate) {
    const f = ctx.createBiquadFilter(), g = ctx.createGain(), p = ctx.createStereoPanner ? ctx.createStereoPanner() : null;
    f.type = 'lowpass'; f.frequency.value = 18000; g.gain.value = 0; f.connect(g); if (p) g.connect(p).connect(master); else g.connect(master);
    return { f, g, p, rate: rate || 1, src: null };
  }
  function start(c, buf, len, offset) {
    const s = ctx.createBufferSource(); s.buffer = buf; s.loop = true; s.loopStart = 0.25; s.loopEnd = 0.25 + len; s.playbackRate.value = c.rate; s.connect(c.f); s.start(0, 0.25 + offset * len); c.src = s;
  }
  function load(name) {
    const b = atob(window.LYD[name]), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
    return new Promise((ok, fail) => ctx.decodeAudioData(u.buffer, ok, fail));
  }

  function init() {
    if (!on) return;
    if (ctx) { if (ctx.state !== 'running' && !document.hidden) ctx.resume(); return; }
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC || !window.LYD) return;
    ctx = new AC(); master = ctx.createGain(); master.gain.value = 0; master.connect(ctx.destination); glide(master.gain, 1, 0.8);
    for (const name in LOOPS) { const c = layers[name] = chain(); load(name).then(buf => start(c, buf, LOOPS[name], 0)).catch(e => console.error('lyd', name, e)); }
    // passing cars: the noise of the wind recording, played faster and filtered, sounds like tyres on the road
    load('vind').then(buf => { for (let i = 0; i < 3; i++) { const c = chain(1.7 + i * 0.23); start(c, buf, LOOPS.vind, i / 3); voices.push(c); } }).catch(() => { });
  }

  // called every frame; the mix is only worked out ten times a second
  function update(dt) {
    if (!ctx || !on || (next -= dt) > 0) return; next = 0.1;
    const w = weather(), rain = w === 'regn', winter = w === 'vinter', v = Math.abs(st.v) * (st.rate || 1);
    const out = Math.min(1, Math.max(0, (Math.hypot(st.x, st.y) - 300) / 1200));      // 0 at Torvet, 1 from 1.5 km out
    const set = (n, gain, cut) => { const c = layers[n]; glide(c.g.gain, gain); if (cut) glide(c.f.frequency, cut); };
    set('by', (0.95 - 0.55 * out) * (winter ? 0.7 : 1), winter ? 1800 : rain ? 3500 : 18000);
    set('fugle', rain || winter ? 0 : (w === 'sommer' ? 0.7 : 0.45) * (0.55 + 0.45 * out));
    set('regn', rain ? 0.9 : 0);
    set('vind', (winter ? 0.55 : rain ? 0.2 : 0.06) + 0.45 * Math.min(1, v / 7.5) ** 2, 500 + 250 * v);      // and the air past the ears

    // the three loudest cars near the bike get a voice each; a car keeps its voice while it is among them
    const near = [];
    for (const c of cars()) { if (!c.on) continue; const d = Math.hypot(c.x - st.x, c.y - st.y); if (!(d <= 45 && Number.isFinite(c.v))) continue; const sp = Math.abs(c.v); near.push({ c, d, l: (c.bus ? 1.5 : 1) * (0.12 + Math.min(1, sp / 14)) / (1 + (d / 8) ** 2) }); }
    near.sort((a, b) => b.l - a.l); near.length = Math.min(near.length, voices.length);
    for (const q of voices) if (q.car && !near.some(n => n.c === q.car)) q.car = null;
    for (const n of near) if (!voices.some(q => q.car === n.c)) { const q = voices.find(x => !x.car); if (q) q.car = n.c; }
    for (const q of voices) {
      const n = q.car && near.find(x => x.c === q.car); if (!n) { glide(q.g.gain, 0, 0.25); continue; }
      const sp = Math.abs(n.c.v);
      glide(q.g.gain, Math.min(1, n.l * 1.3), 0.12); glide(q.f.frequency, (n.c.bus ? 260 : 450) + sp * (rain ? 260 : 90), 0.15);      // wet roads hiss
      if (q.p) glide(q.p.pan, 0.8 * ((n.c.x - st.x) * Math.cos(st.th) - (n.c.y - st.y) * Math.sin(st.th)) / Math.max(4, n.d), 0.12);
    }
  }

  function toggle() {
    on = !on; try { localStorage.setItem(KEY, on ? 'til' : 'fra'); } catch (e) { }
    if (on) { init(); if (ctx) glide(master.gain, 1, 0.1); } else if (ctx) { glide(master.gain, 0, 0.05); setTimeout(() => { if (!on) ctx.suspend(); }, 300); }
  }
  document.addEventListener('visibilitychange', () => { if (!ctx) return; if (document.hidden) ctx.suspend(); else if (on) ctx.resume(); });

  return { init, update, toggle, get on() { return on; }, get ctx() { return ctx; }, layers, voices };
}
