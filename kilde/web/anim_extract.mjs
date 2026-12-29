// Samples the walk + idle clips of the three.js sample "Xbot" (Mixamo skeleton) as WORLD-space bone rotations,
// so they can be retargeted onto any character whose bones carry Mixamo names, whatever its rest pose.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import fs from 'fs';
globalThis.self = globalThis;
const buf = fs.readFileSync(process.argv[2] || 'Xbot.glb')   // three.js r170: examples/models/gltf/Xbot.glb;
const ab = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
const key = n => n.replace(/mixamorig/i, '').replace(/[^a-z0-9]/gi, '').toLowerCase();
const CHILD = { leftupleg: 'leftleg', leftleg: 'leftfoot', leftfoot: 'lefttoebase', rightupleg: 'rightleg', rightleg: 'rightfoot', rightfoot: 'righttoebase', spine: 'spine1', spine1: 'spine2', spine2: 'neck', neck: 'head',
  leftshoulder: 'leftarm', leftarm: 'leftforearm', leftforearm: 'lefthand', rightshoulder: 'rightarm', rightarm: 'rightforearm', rightforearm: 'righthand' };
new GLTFLoader().parse(ab, '', g => {
  const bones = {}; g.scene.traverse(o => { if (o.isBone) bones[key(o.name)] = o; });
  const KEEP = ['hips', 'spine', 'spine1', 'spine2', 'neck', 'head', 'leftshoulder', 'leftarm', 'leftforearm', 'lefthand', 'rightshoulder', 'rightarm', 'rightforearm', 'righthand', 'leftupleg', 'leftleg', 'leftfoot', 'lefttoebase', 'rightupleg', 'rightleg', 'rightfoot', 'righttoebase'];
  const q = new THREE.Quaternion(), a = new THREE.Vector3(), b = new THREE.Vector3(), r5 = v => +v.toFixed(5);
  g.scene.updateMatrixWorld(true);
  const rest = {}; for (const k of KEEP) { const o = bones[k]; o.getWorldQuaternion(q); let dir = null; if (CHILD[k]) { o.getWorldPosition(a); bones[CHILD[k]].getWorldPosition(b); dir = b.sub(a).normalize().toArray().map(r5); } rest[k] = { q: q.toArray().map(r5), dir }; }
  bones.hips.getWorldPosition(a); const hipsRestY = a.y;
  const out = { fps: 30, keep: KEEP, child: CHILD, rest, hipsRestY, clips: {} }, mixer = new THREE.AnimationMixer(g.scene);
  for (const c of g.animations) {
    if (!['walk', 'idle'].includes(c.name)) continue;
    const act = mixer.clipAction(c); mixer.stopAllAction(); act.play(); const n = Math.max(2, Math.round(c.duration * 30)), quats = {}, hy = [];
    for (const k of KEEP) quats[k] = [];
    for (let i = 0; i < n; i++) { mixer.setTime(c.duration * i / n); g.scene.updateMatrixWorld(true);
      for (const k of KEEP) { bones[k].getWorldQuaternion(q); quats[k].push(...q.toArray().map(r5)); }
      bones.hips.getWorldPosition(a); hy.push(r5(a.y / hipsRestY)); }
    out.clips[c.name] = { duration: c.duration, n, quats, hipsY: hy }; console.log(c.name, c.duration.toFixed(2), n, 'hipsY', Math.min(...hy), Math.max(...hy));
  }
  fs.writeFileSync('../xbot_anims.json', JSON.stringify(out)); console.log('rest arm dir', rest.leftarm.dir, 'size', fs.statSync('../xbot_anims.json').size);
}, e => console.error('ERR', e));
