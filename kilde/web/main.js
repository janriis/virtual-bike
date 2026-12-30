// Virtuel rundtur i Nykøbing F. – ladcykel omkring Torvet
// Model: bygget i Blender ud fra OpenStreetMap-data. Spejlinger i vandpytter: plan spejling i realtid.
import './unpak.js';          // first: fills window.DATA
import * as THREE from 'three';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import { makePost } from './post.js';
import { joinUnder, groundGeometry } from './underpass.js';
import { makeBud } from './bud.js';

const D = window.DATA, S = D.scene;
const TEST = location.hash.includes('test');
const $ = id => document.getElementById(id);

// ---------------------------------------------------------------- renderer / scene
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: TEST });
// draw up to twice as finely as the window and let the browser smooth it down (about 5 million points at most; edges get four samples each on top); pace() turns it down on a slow computer
const TOUCH = matchMedia('(pointer:coarse)').matches, sharp = () => TOUCH ? Math.min(devicePixelRatio || 1, 1.5) : Math.max(1, Math.min(2, Math.sqrt(4.8e6 / (innerWidth * innerHeight))));
let pixMax = 2, pixR = sharp(); renderer.setPixelRatio(TEST ? devicePixelRatio : pixR);
renderer.setSize(innerWidth, innerHeight);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 0.95;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap;
document.body.prepend(renderer.domElement);

const scene = new THREE.Scene();
const HORIZON = new THREE.Color().setRGB(0.62, 0.68, 0.74);
scene.fog = new THREE.Fog(HORIZON, 120, 800);
const camera = new THREE.PerspectiveCamera(62, innerWidth / innerHeight, 0.15, 4000), post = makePost(renderer, scene, camera, { samples: TOUCH ? 2 : 4 });

const SUN_AZ = 228 * Math.PI / 180, SUN_EL = 23 * Math.PI / 180;
const sunDir = new THREE.Vector3(Math.sin(SUN_AZ) * Math.cos(SUN_EL), Math.sin(SUN_EL), -Math.cos(SUN_AZ) * Math.cos(SUN_EL));
const hemi = new THREE.HemisphereLight(0xc4d6f2, 0x4a443e, 1.25); scene.add(hemi);
const WX = { pud: { value: 0.525 }, wet: { value: 1 }, snow: { value: 0 }, rain: { value: 0 }, emit: { value: 1.25 }, bare: { value: 0 }, lit: { value: 0 } };
const SKY = { zen: { value: new THREE.Color().setRGB(0.16, 0.30, 0.58) }, cloudT: { value: 0.46 }, cloudDark: { value: new THREE.Color().setRGB(0.30, 0.32, 0.37) }, cloudLit: { value: new THREE.Color().setRGB(1.15, 1.05, 0.95) }, sunGlow: { value: 1 } };
const sun = new THREE.DirectionalLight(new THREE.Color().setRGB(1.0, 0.88, 0.72), 3.2);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096);
Object.assign(sun.shadow.camera, { left: -95, right: 95, top: 95, bottom: -95, near: 10, far: 500 });
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.06;
scene.add(sun, sun.target);

// ---------------------------------------------------------------- shared GLSL noise
const NOISE = `
float hash21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vnoise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
  return mix(mix(hash21(i),hash21(i+vec2(1,0)),f.x),mix(hash21(i+vec2(0,1)),hash21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vnoise(p);p=p*2.03+17.1;a*=.5;}return s/.96875;}
`;

// ---------------------------------------------------------------- surfaces modelled and baked in Blender (kilde/materialer.py): one texture array for colour, one for normal + occlusion
const LAYER = { flis: 0, chausse: 1, torv: 2, fortov: 3, asfalt: 4, graes: 5, mursten: 6, puds: 7, tegl: 8, skifer: 9, skaerver: 10 }, LSIZE = [3, 2.6, 3.2, 2.4, 2, 1.6, 2, 3, 2.2, 2.4, 2];
const PBR = (() => { const N = 1024, n = LSIZE.length, mk = (srgb, fill) => { const d = new Uint8Array(N * N * 4 * n); d.fill(fill); const t = new THREE.DataArrayTexture(d, N, N, n); t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 16; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true; return t; };
  const C = mk(true, 188), M = mk(false, 128), img = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = u; }), px = i => { const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0); return x.getImageData(0, 0, i.width, i.height).data; };
  const ready = Promise.all(D.mat.map(async ([c, m], k) => { const [a, b] = await Promise.all([img(c), img(m)]), A = px(a), B = px(b), S1 = N * N * 4, o = k * S1, cd = C.image.data, md = M.image.data;
    for (let y = 0; y < N; y++) { const src = (N - 1 - y) * N * 4, dst = o + y * N * 4; cd.set(A.subarray(src, src + N * 4), dst); for (let x = 0; x < N * 4; x += 4) { md[dst + x] = B[src + x]; md[dst + x + 1] = B[src + x + S1]; md[dst + x + 2] = B[src + x + 2 * S1]; md[dst + x + 3] = 255; } } })).then(() => { C.needsUpdate = M.needsUpdate = true; });
  return { C, M, ready, u: { tPC: { value: C }, tPN: { value: M } } }; })();
// pbC: colour relative to the surface's mean; pbN: slope x, slope y, occlusion. Gradients are passed in, so branches give no seams or sparkle.
const PBGL = `uniform sampler2DArray tPC,tPN;const float LS[11]=float[11](${LSIZE.map(v => v.toFixed(2)).join(',')});
vec3 pbC(int l,vec2 p,vec2 dx,vec2 dy){float k=1./LS[l];return textureGrad(tPC,vec3(p*k,float(l)),dx*k,dy*k).rgb*(l==5?2.78:2.)*(l==4?.36:1.)+(l==4?.64:0.);}
vec3 pbN(int l,vec2 p,vec2 dx,vec2 dy){float k=1./LS[l];vec3 t=textureGrad(tPN,vec3(p*k,float(l)),dx*k,dy*k).rgb;if(l==4) t=mix(vec3(.5,.5,1.),t,.45); return vec3(t.xy*2.-1.,t.z);}
`;
const WPOS = sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;varying vec3 vWn;').replace('#include <project_vertex>', '#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;vWn=mat3(modelMatrix)*objectNormal;'); };
// occlusion darkens the sky light fully and the sun a little (deep joints)
const PBAO = `{ float gl0=dot((viewMatrix*vec4(PBW,0.)).xyz,directionalLights[0].direction); reflectedLight.directDiffuse*=smoothstep(-.02,.16,gl0); reflectedLight.directSpecular*=smoothstep(0.,.16,gl0); }          // walls the sun only grazes must not sparkle
reflectedLight.indirectDiffuse*=pAO;reflectedLight.indirectSpecular*=pAO;reflectedLight.directDiffuse*=.55+.45*pAO;`;

// ---------------------------------------------------------------- sky dome (also seen in the puddles)
const sky = new THREE.Mesh(new THREE.SphereGeometry(3000, 48, 24), new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: Object.assign({ sunDir: { value: sunDir }, horizon: { value: HORIZON } }, SKY),
  vertexShader: `varying vec3 vd;void main(){vd=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader: `varying vec3 vd;uniform vec3 sunDir,horizon,zen,cloudDark,cloudLit;uniform float cloudT,sunGlow;${NOISE}
  void main(){vec3 d=normalize(vd);float h=max(d.y,0.);
    vec3 col=mix(horizon,zen,pow(h,0.55));
    float sd=max(dot(d,sunDir),0.);
    col+=sunGlow*(vec3(1.0,0.72,0.42)*(pow(sd,8.)*0.35+pow(sd,90.)*0.9)+vec3(1.,.95,.85)*smoothstep(0.9993,0.9997,sd)*20.);
    vec2 p=d.xz/(h+0.13)*0.85;float c=smoothstep(cloudT,cloudT+0.26,fbm(p+3.7));
    float lit=fbm(p*1.7+sunDir.xz*0.25);
    vec3 cc=mix(cloudDark,cloudLit,lit*lit+pow(sd,6.)*0.5*sunGlow);
    col=mix(col,cc,c*0.92*smoothstep(0.0,0.12,h));
    if(d.y<0.)col=mix(horizon,vec3(0.10,0.10,0.11),smoothstep(0.,-0.1,d.y));
    gl_FragColor=vec4(col,1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
  }` }));
sky.frustumCulled = false; scene.add(sky);

// ---------------------------------------------------------------- helpers
const b64f = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new Float32Array(u.buffer); };
const texLoader = new THREE.TextureLoader();
function tex(name, srgb, repeat = true) {
  const t = texLoader.load(D.tex[name]); t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 16; return t;
}
function geom(m) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(b64f(m.pos), 3));
  g.setAttribute('normal', new THREE.BufferAttribute(b64f(m.nor), 3));
  if (m.uv) g.setAttribute('uv', new THREE.BufferAttribute(b64f(m.uv), 2));
  if (m.col) g.setAttribute('color', new THREE.BufferAttribute(b64f(m.col), 4));
  let s = 0; m.groups.forEach((c, i) => { if (c) g.addGroup(s, c, i); s += c; });
  return g;
}
const lin = (r, g, b) => new THREE.Color().setRGB(r, g, b);

// ---------------------------------------------------------------- buildings (mesh from Blender)
const GLASS = `vec3 glassSky(vec3 wp,vec3 N,float seed,float base){ vec3 V=normalize(cameraPosition-wp); vec2 q=vec2(dot(wp.xz,vec2(N.z,-N.x)),wp.y); vec3 T=vec3(N.z,0.,-N.x),Ng=normalize(N+T*((seed-.5)*.03+.02*(vnoise(q*2.1)-.5))+vec3(0.,1.,0.)*((fract(seed*7.)-.5)*.02+.02*(vnoise(q*1.7+9.)-.5))),Rr=reflect(-V,Ng);
  float Fr=pow(1.-clamp(dot(V,Ng),0.,1.),5.),up=smoothstep(.0,.62,Rr.y+.10*vnoise(Rr.xz*9.)); vec3 opp=mix(uHor*.20,uHor*.34,vnoise(Rr.xz*6.+3.)); return mix(opp,mix(uHor,uZen,clamp(Rr.y*1.3,0.,1.)),up)*(base+.80*Fr); }
`;
const glassU = { uHor: { value: HORIZON }, uZen: SKY.zen };
const shared = { tShop: { value: tex('shop_atlas', true) }, tShopN: { value: tex('ground_shop_n', false) } };
function facadeMat(st) {
  const m = new THREE.MeshStandardMaterial({ map: tex('upper_' + st, true), vertexColors: true, roughness: 0.8, metalness: 0 });
  const u = Object.assign({ tRes: { value: tex('ground_res_' + st, true) }, uEmit: WX.emit, uLit: WX.lit, tUpN: { value: tex('upper_' + st + '_n', false) }, tResN: { value: tex('ground_res_' + st + '_n', false) } }, shared, PBR.u, glassU);
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, u); WPOS(sh);
    sh.fragmentShader = sh.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vWp,vWn;uniform vec3 uHor,uZen;uniform sampler2D tRes,tShop,tShopN,tUpN,tResN;uniform float uEmit,uLit;\n' + NOISE + PBGL + GLASS + '#define NKINDS ' + S.disp.length.toFixed(1) + '\n')
      .replace('#include <map_fragment>', `
        vec2 fuv=vMapUv,fdx=dFdx(fuv),fdy=dFdy(fuv); bool isG=fuv.y<1.0; bool isS=vColor.a>0.06; float sk=floor(vColor.a*32.+.5)-1.; vec2 guv=vec2(fuv.x*0.25,fuv.y),gdx=fdx*vec2(.25,1.),gdy=fdy*vec2(.25,1.); vec2 uuv=vec2(fuv.x,fuv.y-1.0);
        vec4 det,dn;
        if(isG&&isS){ vec2 ks=vec2(1.,1./NKINDS); det=vec4(textureGrad(tShop,vec2(guv.x,(sk+clamp(guv.y,.012,.988))/NKINDS),gdx*ks,gdy*ks).rgb,1.); dn=textureGrad(tShopN,guv,gdx,gdy); }
        else if(isG){ det=textureGrad(tRes,guv,gdx,gdy); dn=textureGrad(tResN,guv,gdx,gdy); }
        else { det=textureGrad(map,uuv,fdx,fdy); dn=textureGrad(tUpN,uuv,fdx,fdy); }
        float glassM=clamp(dn.a*2.-1.,0.,1.); glassM=smoothstep(.15,.85,glassM); float shopE=(isG&&isS)?glassM:0.0;
        vec3 wN=normalize(vWn),wT=normalize(vec3(wN.z,1e-5,-wN.x)); vec2 wuv=vec2(dot(vWp,wT),vWp.y),wdx=dFdx(wuv),wdy=dFdy(wuv);
        vec3 pc=pbC(${st === 1 ? 6 : 7},wuv,wdx,wdy),pn=pbN(${st === 1 ? 6 : 7},wuv,wdx,wdy);
        float grime=fbm(wuv*vec2(.45,.22)+wN.xz*7.);
        ${st === 1 ? 'float mort=clamp((pc.b-pc.r)*.75,0.,1.); vec3 wallC=mix(vColor.rgb*pc.g,vec3(.36,.34,.30)*(.75+.25*pn.z),mort*.8);' : 'vec3 wallC=vColor.rgb*pc;'}
        wallC*=(.86+.28*grime)*mix(.80,1.,smoothstep(0.,1.1,vWp.y+.5*grime-.2));
        float win=hash21(floor(isG?vec2(fuv.x,0.):fuv)+floor(wN.xz*9.)); if(shopE<.01) det.rgb*=mix(1.,.7+.8*win,glassM);
        diffuseColor.rgb=mix(wallC,det.rgb,det.a);
        float pAO=mix(1.,pn.z,(1.-det.a)*.8)*mix(dn.b,1.,shopE*.6)*mix(.62,1.,smoothstep(-.1,1.7,vWp.y));
        vec2 wn2=(dn.xy*2.-1.)*(1.-glassM)+pn.xy*(1.-det.a)*${st === 1 ? '.9' : '.4'};`)
      .replace('#include <color_fragment>', '')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(mix(0.88,0.62,det.a),0.08,glassM);')
      .replace('#include <normal_fragment_maps>', 'normal=normalize((viewMatrix*vec4(wN+wT*wn2.x+vec3(0.,1.,0.)*wn2.y,0.)).xyz);')
      .replace('#include <aomap_fragment>', PBAO.replace('PBW', 'wN'))
      .replace('#include <emissivemap_fragment>', `totalEmissiveRadiance=det.rgb*shopE*uEmit;
        if(shopE<.01&&glassM>.01&&hash21(vec2(floor(win*997.),7.))<uLit) totalEmissiveRadiance+=(det.rgb*2.2+.16)*mix(vec3(1.,.50,.20),vec3(1.,.74,.46),fract(win*13.))*(.55+.9*fract(win*37.))*glassM*mix(.65,1.15,smoothstep(.75,.25,fract(fuv.y)));             // somebody is home`)
      .replace('#include <tonemapping_fragment>', `if(glassM>.01) gl_FragColor.rgb+=glassSky(vWp,wN,win,mix(.16,.06,shopE))*glassM;
        #include <tonemapping_fragment>`);
  };
  m.customProgramCacheKey = () => 'facade' + st;
  return m;
}
// roofs: tiles, slate or felt laid along the slope
function roofSkin(m, pick, extra = '') { m.onBeforeCompile = sh => { Object.assign(sh.uniforms, PBR.u, { uRoofSnow: uRoof }); WPOS(sh);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp,vWn;uniform float uRoofSnow;' + NOISE + PBGL)
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 wN=normalize(vWn); if(wN.y<0.) wN=-wN; float steep=1.-wN.y; vec3 wT=steep<.004?vec3(1.,0.,0.):normalize(vec3(wN.z,0.,-wN.x)),wS=cross(wN,wT); vec2 q=vec2(dot(vWp,wT),dot(vWp,wS)),qx=dFdx(q),qy=dFdy(q);
        int L=${pick}; vec3 pn=pbN(L,q,qx,qy); float mac=fbm(q*.35+wN.xz*5.);
        diffuseColor.rgb*=pbC(L,q,qx,qy)*(.78+.44*mac)*mix(.35,1.,pn.z); ${extra}
        float sn=uRoofSnow*smoothstep(.25,.5,mac+.35*pn.z); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.80,.83,.88),sn); float pAO=mix(pn.z,1.,sn*.7); vec2 wn2=pn.xy*(1.-.7*sn);`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(roughness,.95,sn);')
      .replace('#include <normal_fragment_maps>', 'normal=normalize((viewMatrix*vec4(wN+wT*wn2.x+wS*wn2.y,0.)).xyz)*(dot(wN,vWn)<0.?-1.:1.);').replace('#include <aomap_fragment>', PBAO.replace('PBW', 'wN')); };
  m.customProgramCacheKey = () => 'roof' + pick; return m; }
const uRoof = { value: 0 };
// hand-built houses: painted or rendered surfaces, with a little life in the colour and dirt at the foot
function plainSkin(m) { m.onBeforeCompile = sh => { Object.assign(sh.uniforms, PBR.u, glassU); WPOS(sh);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp,vWn;uniform vec3 uHor,uZen;' + NOISE + PBGL + GLASS)
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 wN=normalize(vWn); bool fl=abs(wN.y)>.8; vec3 wT=fl?vec3(1.,0.,0.):normalize(vec3(wN.z,1e-5,-wN.x)),wS=fl?vec3(0.,0.,-1.):vec3(0.,1.,0.); vec2 q=vec2(dot(vWp,wT),dot(vWp,wS)),qx=dFdx(q),qy=dFdy(q); vec3 pn=pbN(7,q,qx,qy); float gm=fbm(q*vec2(.45,.25)+wN.xz*7.);
        float gls=fl?0.:step(max(vColor.r,vColor.b),.075)*step(vColor.r*1.18,vColor.b); diffuseColor.rgb*=mix(pbC(7,q,qx,qy)*(.86+.28*gm),vec3(1.),gls); float pAO=pn.z*(fl?1.:mix(.68,1.,smoothstep(-.1,1.5,vWp.y)));`)
      .replace('#include <normal_fragment_maps>', 'normal=normalize(normal+(viewMatrix*vec4(wT*pn.x+wS*pn.y,0.)).xyz*.3);').replace('#include <aomap_fragment>', PBAO.replace('PBW', 'wN')); };
  { const f = m.onBeforeCompile; m.onBeforeCompile = sh => { f(sh); sh.fragmentShader = sh.fragmentShader.replace('#include <tonemapping_fragment>', 'if(gls>.5) gl_FragColor.rgb+=glassSky(vWp,wN,hash21(floor(q/vec2(1.6,2.9))),.14);\n#include <tonemapping_fragment>').replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(roughness,.12,gls);'); }; }
  m.customProgramCacheKey = () => 'plain'; return m; }
const roofRed = roofSkin(new THREE.MeshStandardMaterial({ color: lin(0.36, 0.085, 0.045), roughness: 0.72 }), '8');
const roofDark = roofSkin(new THREE.MeshStandardMaterial({ color: lin(0.07, 0.075, 0.085), roughness: 0.6 }), 'steep<.03?4:9');
const buildings = new THREE.Mesh(geom(D.mesh.buildings), [facadeMat(0), facadeMat(1), facadeMat(2), facadeMat(3), roofRed, roofDark]);
buildings.castShadow = buildings.receiveShadow = true; scene.add(buildings);

// ---------------------------------------------------------------- trees (instanced), fountain
const glowU = { value: new THREE.Color() };
// Modelled in Blender (kilde/trae.py). Trees nearby are real geometry; those further away are pictures of the same model that turn towards the camera.
const TREES = (() => {
  const T = D.tree, b64 = (s, A) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new A(u.buffer); }, NEAR = 62, CAP = 110, list = [], KS = [1, 1.18, 1.12], uWind = { value: 0 };     // slags: 0 løn, 1 lind, 2 birk
  const G = m => { const g = new THREE.BufferGeometry(), at = (n, v, A, N, k) => g.setAttribute(n, new THREE.BufferAttribute(Float32Array.from(b64(v, A), x => x / k), N)); at('position', m.pos, Int16Array, 3, 3000); at('normal', m.nor, Int8Array, 3, 127); if (m.uv) at('uv', m.uv, Uint8Array, 2, 255); if (m.ao) { const a = b64(m.ao, Uint8Array), c = new Float32Array(a.length * 3); a.forEach((v, i) => c.fill(v / 255, i * 3, i * 3 + 3)); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); } g.setIndex(new THREE.BufferAttribute(b64(m.idx, Uint16Array), 1)); return g; };
  const lt = tex('blade', true, false), leafM = new THREE.MeshStandardMaterial({ map: lt, vertexColors: true, roughness: .75, side: THREE.DoubleSide, alphaTest: .42, alphaToCoverage: true });
  const keepAlpha = `{ vec2 tz=vMapUv*vec2(textureSize(map,0)); float mip=max(0.,.5*log2(max(dot(dFdx(tz),dFdx(tz)),dot(dFdy(tz),dFdy(tz))))); diffuseColor.a*=1.+mip*.22; }`;                     // small mip levels lose alpha; without this distant leaves flicker away
  leafM.onBeforeCompile = sh => { sh.uniforms.uSun = glowU; sh.uniforms.uSunD = { value: sunDir }; sh.uniforms.uWind = uWind;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform float uWind;').replace('#include <begin_vertex>', '#include <begin_vertex>\n{ float w0=instanceMatrix[3].x*.7+instanceMatrix[3].z; transformed+=vec3(sin(uWind*1.3+w0+position.y*1.7),.5*sin(uWind*2.1+position.x*3.),cos(uWind*1.7+w0+position.x*2.1))*.022*(position.y-1.5)*.35; }');          // bladene rører sig lidt
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uSun,uSunD;').replace('#include <map_fragment>', '#include <map_fragment>\n' + keepAlpha)
      .replace('#include <normal_fragment_begin>', 'float faceDirection=1.; vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;')
      .replace('#include <emissivemap_fragment>', '{ float back=pow(clamp(dot(normalize(-vViewPosition),(viewMatrix*vec4(uSunD,0.)).xyz)*.5+.5,0.,1.),3.); totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.1,1.2,.45)*uSun*(.03+.13*back); }'); };           // sun shining through the leaves
  const barkMat = K => { const barkM = new THREE.MeshStandardMaterial({ color: lin(...K.bark), roughness: .95 });
  barkM.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOb;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvOb=position;'); sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vOb;' + NOISE).replace('#include <color_fragment>', 'float an=atan(vOb.z,vOb.x); float rk=vnoise(vec2(an*7.,vOb.y*2.6)+vnoise(vOb.xy*5.)); ' + (K.birk ? 'float bd=smoothstep(.60,.72,vnoise(vec2(an*1.6,vOb.y*17.))*.75+.3*vnoise(vec2(an*3.,vOb.y*2.))); float ft=smoothstep(1.1,.1,vOb.y+.5*rk); diffuseColor.rgb*=mix(.8+.3*rk,.10,max(bd,ft*.8)); diffuseColor.rgb*=mix(1.,.45,smoothstep(3.2,5.,vOb.y));' : 'diffuseColor.rgb*=.55+.9*rk*(.7+.6*vnoise(vec2(an*22.,vOb.y*9.)));')); }; barkM.customProgramCacheKey = () => 'bark' + K.birk; return barkM; };
  const KIND = T.map(K => { const wood = new THREE.InstancedMesh(G(K.wood), barkMat(K), CAP), leaf = new THREE.InstancedMesh(G(K.leaf), leafM, CAP); for (const o of [wood, leaf]) { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; o.count = 0; scene.add(o); }
    leaf.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(CAP * 3).fill(1), 3); return { wood, leaf }; });
  const uBare = { value: 0 }, farT = tex('trae_fjern', true, false), farM = new THREE.MeshStandardMaterial({ map: farT, roughness: .9, alphaTest: .4, alphaToCoverage: true }), farU = { tFarN: { value: tex('trae_fjern_n', false, false) }, uBare };
  farM.onBeforeCompile = sh => { Object.assign(sh.uniforms, farU); sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform float uBare;attribute float aKind;varying float vRow;varying vec3 vRg;varying vec3 vTw;')
      .replace('#include <begin_vertex>', 'vec3 tw=normalize(vec3(viewMatrix[0][2],1e-4,viewMatrix[2][2])*vec3(1.,0.,1.)); vec3 rg=vec3(tw.z,0.,-tw.x); float fl=instanceColor.x>1.?-1.:1.; vRg=rg*fl; vTw=tw; vec3 transformed=rg*position.x*fl+vec3(0.,position.y,0.);')
      .replace('#include <uv_vertex>', '#include <uv_vertex>\nvRow=uv.y; vMapUv=vec2(uv.x*.5+uBare*.5,(uv.y+aKind)/3.);');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tFarN;uniform float uBare;varying float vRow;varying vec3 vRg,vTw;').replace('#include <map_fragment>', 'if(vRow>.985||vRow<.006)discard;\n#include <map_fragment>\n' + keepAlpha + `\nif(uBare>.5||vRow<.30) diffuseColor.rgb=sampledDiffuseColor.rgb;`)
      .replace('#include <normal_fragment_maps>', '{ vec3 t=texture2D(tFarN,vMapUv).xyz*2.-1.; normal=normalize((viewMatrix*vec4(vRg*t.x+vec3(0.,1.,0.)*t.y+vTw*t.z,0.)).xyz); }'); };
  let far = null, last = null, bare = false; const m = new THREE.Matrix4(), q = new THREE.Quaternion(), UPV = new THREE.Vector3(0, 1, 0), p = new THREE.Vector3(), sc = new THREE.Vector3(), rnd = n => { const v = Math.sin(n * 12.9898 + 4.1) * 43758.5453; return v - Math.floor(v); };
  return { list, leafM, farM,
    add(x, y, z, s) { const i = list.length; list.push({ x, y, z, s, sy: s * (.92 + .2 * rnd(i + 7)), r: rnd(i) * 6.283, h: rnd(i * 3 + 1), k: S.trees.length > i ? 0 : [0, 1, 2, 1, 0, 1, 2, 0][Math.floor(rnd(Math.round(x / 48) * 7.3 + Math.round(y / 48) * 31.7) * 8)] }); },
    build() { const g = new THREE.PlaneGeometry(8.4, 8.4); g.translate(0, 4.1, 0); far = new THREE.InstancedMesh(g, farM, list.length); far.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(list.length * 3), 3); far.frustumCulled = false; g.setAttribute('aKind', new THREE.InstancedBufferAttribute(new Float32Array(list.length), 1)); scene.add(far); },
    season(b) { bare = !!b; uBare.value = b ? 1 : 0; for (const o of KIND) o.leaf.visible = !b; last = null; },
    update(x, y, range) { uWind.value = performance.now() / 1000 % 6283; if (last && Math.hypot(x - last[0], y - last[1]) < 5 && last[2] === range) return; last = [x, y, range]; const near = []; let nf = 0;
      const put = (o, i, t) => { p.set(t.x, t.z, -t.y); m.compose(p, o === far ? q.identity() : q.setFromAxisAngle(UPV, t.r), sc.set(t.s * KS[t.k], t.sy * KS[t.k], t.s * KS[t.k])); o.setMatrixAt(i, m); };
      for (const t of list) { t.d = Math.hypot(t.x - x, t.y - y); if (t.d < NEAR) near.push(t); } near.sort((a, b) => a.d - b.d); const cut = near.length > CAP ? near[CAP].d : NEAR; near.length = Math.min(near.length, CAP);
      for (const o of KIND) o.wood.count = 0; near.forEach(t => { const { wood, leaf } = KIND[t.k], i = wood.count++; put(wood, i, t); put(leaf, i, t); leaf.instanceColor.setXYZ(i, .82 + .42 * t.h, .88 + .22 * rnd(t.h * 99), .75 + .3 * t.h); });
      for (const t of list) if (t.d >= cut && t.d < range + 60) { put(far, nf, t); far.geometry.attributes.aKind.setX(nf, t.k); far.instanceColor.setXYZ(nf++, t.h > .5 ? 1.0001 + .2 * (t.h - .5) : .82 + .3 * t.h, .92 + .16 * t.h, .85 + .2 * t.h); }
      for (const o of KIND) o.leaf.count = o.wood.count; far.count = nf; far.geometry.attributes.aKind.needsUpdate = true; for (const o of [...KIND.flatMap(o => [o.wood, o.leaf]), far]) { o.instanceMatrix.needsUpdate = true; if (o.instanceColor) o.instanceColor.needsUpdate = true; } } };
})();
S.trees.forEach(t => TREES.add(t.xy[0], t.xy[1], 0, t.s));
{
  const stone = new THREE.MeshStandardMaterial({ color: lin(0.40, 0.38, 0.35), roughness: 0.5 });
  S.fountain.forEach(r => {
    const cx = r.reduce((a, p) => a + p[0], 0) / r.length, cy = r.reduce((a, p) => a + p[1], 0) / r.length;
    const rad = Math.max(...r.map(p => Math.hypot(p[0] - cx, p[1] - cy)));
    const g = new THREE.Group(); g.position.set(cx, 0, -cy);
    const a = new THREE.Mesh(new THREE.CylinderGeometry(rad, rad, 0.7, 28), stone); a.position.y = 0.35;
    const b = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.5, 3.2, 14), stone); b.position.y = 1.6;
    const c = new THREE.Group(); c.position.y = 3.2;                       // stylised bear on the column (stand-in for the granite bear)
    const sp = (r, x, y, z, sx = 1, sy = 1, sz = 1) => { const o = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), stone); o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.castShadow = true; c.add(o); };
    sp(0.5, 0, 0.62, 0, 0.85, 0.85, 1.25); sp(0.3, 0, 0.98, -0.62); sp(0.16, 0, 0.9, -0.88, 1, 0.8, 1.2); sp(0.09, -0.2, 1.24, -0.58); sp(0.09, 0.2, 1.24, -0.58);
    for (const [lx, lz] of [[-0.25, -0.38], [0.25, -0.38], [-0.25, 0.38], [0.25, 0.38]]) { const l = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.15, 0.5, 10), stone); l.position.set(lx, 0.25, lz); l.castShadow = true; c.add(l); }
    const woodB = new THREE.MeshStandardMaterial({ color: lin(0.22, 0.13, 0.07), roughness: 0.6 });
    for (let k = 0; k < 6; k++) { const an = k * Math.PI / 3 + 0.3, bn = new THREE.Group(); bn.position.set(Math.sin(an) * (rad + 1.7), 0, Math.cos(an) * (rad + 1.7)); bn.rotation.y = an;
      const seat = new THREE.Mesh(new THREE.BoxGeometry(1.7, 0.07, 0.45), woodB); seat.position.y = 0.46; const back = new THREE.Mesh(new THREE.BoxGeometry(1.7, 0.4, 0.06), woodB); back.position.set(0, 0.78, 0.24);
      for (const lx of [-0.7, 0.7]) { const lg = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.46, 0.42), stone); lg.position.set(lx, 0.23, 0); bn.add(lg); }
      seat.castShadow = back.castShadow = true; bn.add(seat, back); g.add(bn); }
    const w = new THREE.Mesh(new THREE.CircleGeometry(rad - 0.25, 28), new THREE.MeshStandardMaterial({ color: lin(0.03, 0.05, 0.06), roughness: 0.05 })); w.rotation.x = -Math.PI / 2; w.position.y = 0.72;
    [a, b, c].forEach(o => { o.castShadow = o.receiveShadow = true; }); g.add(a, b, c, w); scene.add(g);
    S.fountainC = [cx, cy, rad + 2.2];
  });
}

// ---------------------------------------------------------------- shop signs (names from OpenStreetMap) and lamp posts
{
  const AW = 4096, CW = 512, CH = 80, NCOL = 8, cv = document.createElement('canvas'); cv.width = cv.height = AW; const x = cv.getContext('2d');
  const COL = { bank: ['#12305a', '#fff'], apotek: ['#0f5a3a', '#fff'], mad: ['#6d1616', '#fbe9c8'], genbrug: ['#0e5560', '#fff'], kultur: ['#3d2b57', '#f3e7c4'], butik: ['#1d1f22', '#f4f1ea'] };
  const pos = [], nor = [], uv = [], idx = [];
  S.signs.forEach((sg, i) => {
    const hpx = Math.round(Math.min(CH, CW * 0.6 / sg.w)), wpx = Math.round(hpx * sg.w / 0.6), px = (i % NCOL) * CW, py = Math.floor(i / NCOL) * CH;
    const [bg, fg] = COL[sg.kind] || COL.butik;
    x.fillStyle = bg; x.fillRect(px, py, wpx, hpx); x.strokeStyle = fg; x.globalAlpha = 0.5; x.lineWidth = 2; x.strokeRect(px + 3, py + 3, wpx - 6, hpx - 6); x.globalAlpha = 1;
    let fs = Math.round(hpx * 0.56); x.font = `600 ${fs}px "Helvetica Neue",Helvetica,Arial,sans-serif`;
    while (x.measureText(sg.name).width > wpx - 18 && fs > 9) { fs -= 1; x.font = `600 ${fs}px "Helvetica Neue",Helvetica,Arial,sans-serif`; }
    x.fillStyle = fg; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(sg.name, px + wpx / 2, py + hpx / 2 + 1);
    const rx = -sg.ny, ry = sg.nx, cx = sg.x + sg.nx * 0.07, cy = sg.y + sg.ny * 0.07, hw = sg.w / 2, y0 = 2.68, y1 = 3.28, b = pos.length / 3;
    pos.push(cx - rx * hw, y0, -(cy - ry * hw), cx + rx * hw, y0, -(cy + ry * hw), cx + rx * hw, y1, -(cy + ry * hw), cx - rx * hw, y1, -(cy - ry * hw));
    for (let k = 0; k < 4; k++) nor.push(sg.nx, 0, -sg.ny);
    const u0 = px / AW, u1 = (px + wpx) / AW, v1 = 1 - py / AW, v0 = 1 - (py + hpx) / AW; uv.push(u0, v0, u1, v0, u1, v1, u0, v1);
    idx.push(b, b + 1, b + 2, b, b + 2, b + 3);
  });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16;
  const signs = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: 0.35, roughness: 0.5, side: THREE.DoubleSide })); signs.receiveShadow = true; scene.add(signs);
  // lamp posts
  const n = S.lamps.length, pole = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.045, 0.07, 4.4, 8), new THREE.MeshStandardMaterial({ color: lin(0.16, 0.06, 0.03), roughness: 0.8, metalness: 0.2 }), n);
  const head = new THREE.InstancedMesh(new THREE.SphereGeometry(0.27, 14, 10), new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: new THREE.Color().setRGB(1, 0.93, 0.80), emissiveIntensity: 1.6 }), n); window.__lamp = head.material;
  const m = new THREE.Matrix4(); S.lamps.forEach((l, i) => { m.makeTranslation(l[0], 2.2, -l[1]); pole.setMatrixAt(i, m); m.makeTranslation(l[0], 4.5, -l[1]); head.setMatrixAt(i, m); });
  pole.castShadow = true; scene.add(pole, head);
}

// ---------------------------------------------------------------- wet ground with puddles (live planar reflection)
const RT = () => [Math.round(innerWidth * 0.75), Math.round(innerHeight * 0.75)];
const ground = new Reflector(groundGeometry(16000, 128, D.town.under.ground), { textureWidth: RT()[0], textureHeight: RT()[1], multisample: 0, clipBias: 0.003 });
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true;
const rt = ground.getRenderTarget(); rt.texture.generateMipmaps = true; rt.texture.minFilter = THREE.LinearMipmapLinearFilter;
const gu = { uPud: WX.pud, uWet: WX.wet, uSnow: WX.snow, uRain: WX.rain, tRefl: { value: rt.texture }, texMatrix: ground.material.uniforms.textureMatrix, tMask: { value: tex('mask', false, false) }, uSize: { value: S.size }, uTime: { value: 0 }, tLand: { value: tex('land', true, false) }, uRect: { value: new THREE.Vector4(D.town.rect[0], D.town.rect[1], D.town.rect[2] - D.town.rect[0], D.town.rect[3] - D.town.rect[1]) }, uRC: { value: D.town.rc } };
const gmat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.6, metalness: 0 });
gmat.onBeforeCompile = sh => {
  Object.assign(sh.uniforms, gu, PBR.u);
  sh.vertexShader = sh.vertexShader
    .replace('#include <common>', '#include <common>\nuniform mat4 texMatrix;varying vec3 vWp;varying vec4 vRefl;')
    .replace('#include <project_vertex>', '#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;vRefl=texMatrix*vec4(transformed,1.);');
  sh.fragmentShader = sh.fragmentShader
    .replace('#include <common>', `#include <common>
      uniform sampler2D tRefl,tMask,tLand;uniform vec4 uRect;uniform float uRC,uSize,uTime,uPud,uWet,uSnow,uRain;varying vec3 vWp;varying vec4 vRefl;${NOISE}
      ${PBGL}`)
    .replace('#include <map_fragment>', `
      vec2 g=vec2(vWp.x,-vWp.z);
      float inC=1.-smoothstep(uRC-14.,uRC+2.,length(g)+6.*(vnoise(g*0.12)-.5)); vec3 mk=texture2D(tMask,clamp(g/uSize+.5,0.,1.)).rgb*inC; float lawn=smoothstep(.25,.75,min(mk.r,mk.g)+.3*(vnoise(g*2.3)-.5)*step(.05,min(mk.r,mk.g))); mk.rg*=1.-lawn; float asph=mk.r,sett=mk.g,torv=mk.b;
      vec2 gx=dFdx(g),gy=dFdy(g); vec3 gcol=vec3(0.),pn3=vec3(0.);
      if(inC>.003){ mat2 rt2=mat2(.94,.34,-.34,.94); vec2 tg=g*rt2; vec3 wt=vec3((1.-sett)*(1.-torv),sett*(1.-torv),torv)*(1.-asph);
        if(wt.x>.004){ gcol+=wt.x*vec3(.185,.172,.158)*pbC(0,g,gx,gy); pn3+=wt.x*pbN(0,g,gx,gy); }
        if(wt.y>.004){ gcol+=wt.y*vec3(.165,.153,.142)*pbC(1,g,gx,gy); pn3+=wt.y*pbN(1,g,gx,gy); }
        if(wt.z>.004){ vec3 ct=vec3(.215,.208,.20)*pbC(2,tg,gx*rt2,gy*rt2); vec2 gl=abs(fract(tg/vec2(14.,9.))-.5)*vec2(14.,9.); ct=mix(ct,ct*vec3(.85,.42,.26),smoothstep(.105+length(gx+gy),.105-length(gx+gy),min(gl.x,gl.y))); gcol+=wt.z*ct; pn3+=wt.z*pbN(2,tg,gx*rt2,gy*rt2); }
        if(asph>.004){ gcol+=asph*vec3(.070,.069,.067)*pbC(4,g,gx,gy); pn3+=asph*pbN(4,g,gx,gy); }
        if(lawn>.004){ mat2 rl=mat2(.8,.6,-.6,.8)*.37; vec2 r3=g*rl; float ml=fbm(g*.11+4.),md=fbm(g*.7); gcol=mix(gcol,vec3(.080,.125,.035)*mix(vec3(1.22,1.06,.72),vec3(.80,.95,.88),ml)*(.72+.56*md)*pbC(5,g,gx,gy)*mix(vec3(1.),pbC(5,r3,gx*rl,gy*rl),.6),lawn); pn3=mix(pn3,pbN(5,g,gx,gy),lawn); }
        gcol*=.86+.28*fbm(g*.22+2.); }
      if(inC<.997){ vec2 luv=clamp((g-uRect.xy)/uRect.zw,0.002,0.998),lt=vec2(1.5)/uRect.zw; vec3 lc=.25*(texture2D(tLand,luv+lt).rgb+texture2D(tLand,luv-lt).rgb+texture2D(tLand,luv+vec2(lt.x,-lt.y)).rgb+texture2D(tLand,luv+vec2(-lt.x,lt.y)).rgb); float lum=dot(lc,vec3(.33)); float gr=smoothstep(.02,.24,(lc.g-max(lc.r,lc.b))/max(lc.g,.01)); gr=smoothstep(.40,.58,gr+.34*(fbm(g*.9)-.5)+.12*(vnoise(g*9.)-.5));   // the land map is coarse; break its soft edges into a natural border
        vec3 lcol=vec3(0.),ln=vec3(0.); float mac=fbm(g*.11+4.),mid=fbm(g*.7);
        if(gr>.004){ vec2 r2=g*mat2(.8,.6,-.6,.8)*.37; mat2 rm=mat2(.8,.6,-.6,.8)*.37; vec3 a=pbC(5,g,gx,gy)*mix(vec3(1.),pbC(5,r2,gx*rm,gy*rm),.6); lcol+=gr*mix(lc,vec3(.085,.135,.035)*(lum/.13),.45)*mix(vec3(1.22,1.06,.72),vec3(.80,.95,.88),mac)*(.72+.56*mid)*a; ln+=gr*pbN(5,g,gx,gy); }
        if(gr<.996){ lcol+=(1.-gr)*mix(lc,vec3(lum)*vec3(1.03,1.,.96),.7)*(.72+.36*mid+.24*mac)*pbC(4,g,gx,gy); ln+=(1.-gr)*pbN(4,g,gx,gy); }
        gcol=mix(lcol,gcol,step(.003,inC)*inC); pn3=mix(ln,pn3,step(.003,inC)*inC); }
      gcol*=mix(.75,1.,pn3.z);
      float pn=fbm(g*0.085+11.); float pud=smoothstep(uPud,uPud+0.03,pn+0.03*asph)*inC*(1.-lawn);
      float damp=fbm(g*0.6+3.);
      gcol*=mix(1.55,0.75+0.5*damp,uWet);
      float sn=uSnow*smoothstep(0.30,0.55,fbm(g*0.3+5.)+0.42-0.30*asph+0.2*(1.-inC))*(1.-pud);
      gcol=mix(gcol,vec3(.80,.83,.88)*(0.9+0.1*vnoise(g*6.)),sn);
      diffuseColor.rgb=mix(gcol,mix(vec3(.012,.013,.016),vec3(.42,.48,.54),uSnow*0.7),pud); float pAO=mix(mix(pn3.z,1.,sn*.7),1.,pud); vec2 wn2=pn3.xy*(1.-pud)*(1.-.75*sn);`)
    .replace('#include <normal_fragment_maps>', 'normal=normalize((viewMatrix*vec4(wn2.x,1.,-wn2.y,0.)).xyz);').replace('#include <aomap_fragment>', PBAO.replace('PBW', 'vec3(0.,1.,0.)'))
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(mix(mix(0.92,mix(0.8,0.30+0.45*damp,inC),uWet),0.95,sn),mix(0.04,0.25,uSnow),pud);')
    .replace('#include <tonemapping_fragment>', `
      { vec3 V=normalize(cameraPosition-vWp); float cv=max(V.y,0.); float F=0.02+0.98*pow(1.-cv,5.);
        vec2 ruv=vRefl.xy/vRefl.w;
        vec2 rip=(vec2(vnoise(g*2.3+uTime*.35),vnoise(g*2.3+9.1-uTime*.3))-.5)*0.006*(1.-uSnow);
        if(uRain>0.){ for(int k=0;k<2;k++){ vec2 q=g*(1.7+float(k)*0.9)+float(k)*13.7; vec2 id=floor(q); vec2 f=fract(q)-.5-(vec2(hash21(id+3.),hash21(id+8.))-.5)*.5;
          float t=fract(uTime*(0.8+0.4*hash21(id+21.))+hash21(id)); float d=length(f); float ring=sin((d-t*0.42)*42.)*smoothstep(0.07,0.,abs(d-t*0.42))*(1.-t);
          rip+=normalize(f+1e-4)*ring*0.016*uRain; } }
        vec3 rb=textureLod(tRefl,ruv,4.0+2.*damp).rgb;
        gl_FragColor.rgb=mix(gl_FragColor.rgb,rb,F*0.45*(1.-pud)*(1.-0.5*damp)*uWet*(1.-sn)*(0.12+0.88*inC));
        vec3 rs=texture2D(tRefl,ruv+rip).rgb;
        gl_FragColor.rgb=mix(gl_FragColor.rgb,rs,pud*clamp(0.10+F*1.5,0.,0.96)*mix(1.,0.5,uSnow)); }
      #include <tonemapping_fragment>`);
};
ground.material = gmat; scene.add(ground);
let ROADS = null;
{ const mirror = ground.onBeforeRender; let odd = 0; ground.onBeforeRender = function (...a) { if ((WX.wet.value > 0.01 || WX.rain.value > 0) && (TEST || (odd ^= 1))) { if (ROADS) ROADS.visible = false; mirror.apply(this, a); if (ROADS) ROADS.visible = true; } }; }   // the mirror image is drawn every other frame: it costs as much as the picture itself

// ---------------------------------------------------------------- the rest of Nykøbing F. (everything outside the detailed centre): built here from OpenStreetMap footprints
const TOWN = (() => {
  const T = D.town, [RX0, RY0, RX1, RY1] = T.rect, RC = T.rc, TS = 500;
  const dec = (a, i) => { const n = a[i++], p = new Array(n); let x = 0, y = 0; for (let k = 0; k < n; k++) { x += a[i++]; y += a[i++]; p[k] = [x / 10, y / 10]; } return [p, i]; };
  const rnd = n => { const v = Math.sin(n * 12.9898 + 4.1) * 43758.5453; return v - Math.floor(v); };
  // ---- collision grid for the whole town, 1 m cells: 1 = building or tree, 2 = water
  const GW = Math.ceil(RX1 - RX0), GH = Math.ceil(RY1 - RY0), grid = new Uint8Array(GW * GH), road = new Uint8Array((GW * GH >> 3) + 1);
  const fillPoly = (rings, val) => { let y0 = 1e9, y1 = -1e9; for (const r of rings) for (const p of r) { if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
    const j0 = Math.max(0, Math.floor(y0 - RY0)), j1 = Math.min(GH - 1, Math.floor(y1 - RY0)), xs = [];
    for (let j = j0; j <= j1; j++) { const y = RY0 + j + 0.5; xs.length = 0;
      for (const r of rings) for (let a = 0, b = r.length - 1; a < r.length; b = a++) { const ya = r[a][1], yb = r[b][1]; if ((ya > y) !== (yb > y)) xs.push(r[a][0] + (y - ya) / (yb - ya) * (r[b][0] - r[a][0])); }
      xs.sort((p, q) => p - q);
      for (let k = 0; k + 1 < xs.length; k += 2) { const i0 = Math.max(0, Math.ceil(xs[k] - RX0 - 0.5)), i1 = Math.min(GW - 1, Math.floor(xs[k + 1] - RX0 - 0.5)); for (let i = i0; i <= i1; i++) grid[j * GW + i] = val; } } };
  const stamp = (x, y, val) => { const i = Math.floor(x - RX0), j = Math.floor(y - RY0); if (i >= 0 && j >= 0 && i < GW && j < GH) grid[j * GW + i] = val; };
  const blocked = (x, y) => { const i = Math.floor(x - RX0), j = Math.floor(y - RY0); return i < 0 || j < 0 || i >= GW || j >= GH || grid[j * GW + i] !== 0; };
  const inside = (x, y, m = 25) => x > RX0 + m && x < RX1 - m && y > RY0 + m && y < RY1 - m;

  // ---- geometry accumulators, one set per 500 m tile and material
  const tiles = new Map();
  const tileOf = (x, y) => { const k = Math.floor((x - RX0) / TS) + 64 * Math.floor((y - RY0) / TS); let t = tiles.get(k); if (!t) { t = { acc: [], cx: RX0 + (k % 64 + 0.5) * TS, cy: RY0 + (Math.floor(k / 64) + 0.5) * TS, objs: [], trees: [] }; tiles.set(k, t); } return t; };
  const accOf = (t, m) => t.acc[m] || (t.acc[m] = { pos: [], nor: [], uv: [], col: [], idx: [] });
  const vtx = (A, x, y, z, nx, ny, nz, u, v, c, a) => { A.pos.push(x, z, -y); A.nor.push(nx, nz, -ny); A.uv.push(u, v); A.col.push(c[0], c[1], c[2], a); };
  const quad = (A, p0, p1, p2, p3, uvs, c, a) => {       // points [x,y,z] in map coordinates, counter-clockwise seen from outside
    const ux = p1[0] - p0[0], uy = p1[1] - p0[1], uz = p1[2] - p0[2], vx = p3[0] - p0[0], vy = p3[1] - p0[1], vz = p3[2] - p0[2];
    let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    const b = A.pos.length / 3; [p0, p1, p2, p3].forEach((p, k) => vtx(A, p[0], p[1], p[2], nx, ny, nz, uvs ? uvs[k][0] : 0, uvs ? uvs[k][1] : 0, c, a)); A.idx.push(b, b + 1, b + 2, b, b + 2, b + 3); };
  const cap = (A, ring, z, c) => { const b = A.pos.length / 3, tri = THREE.ShapeUtils.triangulateShape(ring.map(p => new THREE.Vector2(p[0], p[1])), []);
    ring.forEach(p => vtx(A, p[0], p[1], z, 0, 0, 1, 0, 0, c, 1)); for (const f of tri) A.idx.push(b + f[0], b + f[1], b + f[2]); };
  const ROOFC = [[0.36, 0.085, 0.045], [0.07, 0.075, 0.085], [0.15, 0.15, 0.16], [0.29, 0.29, 0.30]];
  const BAY = 2.6, F = 2.9;
  const allRings = [];
  // surveyed facades: window frames in their own colour, string courses, corner strips, awnings, a curved gable and a wall sign
  function trim(A, ring, d, fl, H, shop, col, R, rcol) { const N = ring.length, GL = [.022, .03, .036];
    for (let i = 0; i < N; i++) { const p = ring[i], q = ring[(i + 1) % N], L = Math.hypot(q[0] - p[0], q[1] - p[1]); if (L < 1.6) continue; const tx = (q[0] - p[0]) / L, ty = (q[1] - p[1]) / L, nx = ty, ny = -tx, P = (s, o, z) => [p[0] + tx * s + nx * o, p[1] + ty * s + ny * o, z], box = (s0, s1, z0, z1, o, c) => quad(A, P(s0, o, z0), P(s1, o, z0), P(s1, o, z1), P(s0, o, z1), null, c, 1);
      const nb = Math.max(1, Math.round(L / 2.9)), w = L / nb; for (let f = 1; f < fl; f++) for (let b = 0; b < nb; b++) { const c = (b + .5) * w, z = 3.4 + F * (f - 1) + .78, ww = Math.min(1.3, w - .5), hh = f === 1 ? 1.62 : 1.35; box(c - ww / 2, c + ww / 2, z, z + hh, .05, d.win); for (const [a, e] of [[-1, 0], [0, 1]]) for (const [u, v] of [[0, .62], [.62, 1]]) box(c + a * ww / 2 + .06, c + e * ww / 2 - .06, z + u * hh + .06, z + v * hh - .05, .075, GL); }
      box(0, L, 3.25, 3.72, .06, d.band); if (fl > 2) box(0, L, 3.4 + F - .02, 3.4 + F + .30, .06, d.band); box(0, L, H - .26, H, .08, d.band); for (const s of L > 13 ? [.2, L / 2, L - .2] : L > 5 ? [.2, L - .2] : []) box(s - .2, s + .2, 3.7, H - .2, .045, d.band);
      if (d.awn && shop && shop.has(i)) { const a = P(.05, .06, 3.42), b2 = P(L - .05, .06, 3.42), c = P(L - .05, 1.42, 2.98), e = P(.05, 1.42, 2.98), v0 = P(.05, 1.42, 2.72), v1 = P(L - .05, 1.42, 2.72); quad(A, e, c, b2, a, null, d.awn, 1); quad(A, a, b2, c, e, null, d.awn, 1); quad(A, v0, v1, c, e, null, d.awn, 1); quad(A, v1, v0, e, c, null, d.awn, 1); }
      if (d.gable === i) { const W = Math.min(6.6, L), pr = [[-.5, 0], [.5, 0], [.5, .5], [.40, .75], [.33, 1.5], [.30, 1.9], [.17, 2.5], [.13, 3.1], [.07, 3.5], [0, 3.62], [-.07, 3.5], [-.13, 3.1], [-.17, 2.5], [-.30, 1.9], [-.33, 1.5], [-.40, .75], [-.5, .5]], put = (o, s, c, g, rev) => { const b0 = A.pos.length / 3, tri = THREE.ShapeUtils.triangulateShape(pr.map(a => new THREE.Vector2(a[0] * W * g, a[1] * g)), []); pr.forEach(a => { const v = P(L / 2 + a[0] * W * g, o, H + a[1] * g - .02); vtx(A, v[0], v[1], v[2], nx * s, ny * s, 0, 0, 0, c, 1); }); for (const f of tri) rev ? A.idx.push(b0 + f[0], b0 + f[2], b0 + f[1]) : A.idx.push(b0 + f[0], b0 + f[1], b0 + f[2]); };
        put(.02, 1, d.band, 1.04, false); put(.05, 1, col, 1, false); put(-.30, -1, col, 1, true); for (let k = 1; k < pr.length; k++) { const a = pr[k], b = pr[(k + 1) % pr.length]; quad(A, P(L / 2 + a[0] * W, .05, H + a[1]), P(L / 2 + a[0] * W, -.3, H + a[1]), P(L / 2 + b[0] * W, -.3, H + b[1]), P(L / 2 + b[0] * W, .05, H + b[1]), null, d.band, 1); }
        if (d.sign) { const c = document.createElement('canvas'); c.width = 512; c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#0f6b56'; g.fillRect(0, 0, 512, 128); g.fillStyle = '#fff'; g.font = '700 62px "Helvetica Neue",Helvetica,Arial,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(d.sign, 256, 68, 480); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; const s = new THREE.Mesh(new THREE.BoxGeometry(3.6, .9, .12), new THREE.MeshStandardMaterial({ map: t, roughness: .5 })), v = P(L / 2, .16, 3.4 + F * 2 - .05); s.position.set(v[0], v[2] - 0.0, -v[1]); s.rotation.y = Math.atan2(nx, -ny); scene.add(s); } } } }
  { let ri = 0; const at = T.attr, n = at.length / 8, blankS = new Set(T.blank), shopOf = new Map(); for (let i = 0; i < T.shops.length;) { const b = T.shops[i], k = T.shops[i + 1], c = T.shops[i + 2]; const M = shopOf.get(b) || shopOf.set(b, new Map()).get(b); for (let q = 0; q < c; q++) M.set(T.shops[i + 3 + q], k); i += 3 + c; }
    for (let b = 0; b < n; b++) {
      let ring; [ring, ri] = dec(T.rings, ri);
      const kind = at[b * 8], fl = at[b * 8 + 1], H = at[b * 8 + 2] / 10, style = at[b * 8 + 3], tint = T.pal[at[b * 8 + 4]], roof = at[b * 8 + 5], axis = at[b * 8 + 7], N = ring.length, shop = shopOf.get(b);
      const sh = 0.86 + 0.28 * rnd(b), col = [tint[0] * sh, tint[1] * sh, tint[2] * sh], rc0 = ROOFC[at[b * 8 + 6]], rs = 0.8 + 0.4 * rnd(b + 0.5), rcol = [rc0[0] * rs, rc0[1] * rs, rc0[2] * rs];
      let cx = 0, cy = 0, area = 0, per = 0; for (let i = 0; i < N; i++) { const p = ring[i], q = ring[(i + 1) % N]; cx += p[0]; cy += p[1]; area += p[0] * q[1] - q[0] * p[1]; per += Math.hypot(q[0] - p[0], q[1] - p[1]); } cx /= N; cy /= N; area /= 2;
      const t = tileOf(cx, cy), W = accOf(t, kind ? 4 : style), R = accOf(t, 5), PL = accOf(t, 4), off = Math.floor(rnd(b + 0.2) * 4);
      allRings.push(ring); if (kind === 3) { fillPoly([ring], 1); for (let i = 0; i < N; i++) { const p = ring[i], q = ring[(i + 1) % N], L = Math.hypot(q[0] - p[0], q[1] - p[1]); for (let s = 0; s < L; s += 0.5) stamp(p[0] + (q[0] - p[0]) * s / L, p[1] + (q[1] - p[1]) * s / L, 1); } continue; } const open = kind === 2; if (!open) fillPoly([ring], 1);
      for (let i = 0; i < N; i++) { const p = ring[i], q = ring[(i + 1) % N], L = Math.hypot(q[0] - p[0], q[1] - p[1]); if (open) { quad(PL, [p[0], p[1], H - .3], [q[0], q[1], H - .3], [q[0], q[1], H], [p[0], p[1], H], null, col, 1); const w = area > 60 ? .16 : .07, mx = p[0] + (cx - p[0]) * .08, my = p[1] + (cy - p[1]) * .08, c4 = [[-w, -w], [w, -w], [w, w], [-w, w]].map(o => [mx + o[0], my + o[1]]); for (let k = 0; k < 4; k++) { const a = c4[k], b2 = c4[(k + 1) % 4]; quad(PL, [a[0], a[1], 0], [b2[0], b2[1], 0], [b2[0], b2[1], H], [a[0], a[1], H], null, [.35, .35, .35], 1); } stamp(mx, my, 1); continue; }
        for (let s = 0; s < L; s += 0.5) stamp(p[0] + (q[0] - p[0]) * s / L, p[1] + (q[1] - p[1]) * s / L, 1);
        if (kind) { quad(W, [p[0], p[1], 0], [q[0], q[1], 0], [q[0], q[1], H], [p[0], p[1], H], null, col, 1); continue; }
        const isShop0 = shop && shop.has(i), nb = L < 1.7 || (!isShop0 && blankS.has(b)) ? 0 : Math.max(1, Math.round(L / BAY)), isShop = isShop0 && nb > 0, u0 = isShop ? 0 : nb ? off : 0.03, u1 = isShop ? nb : nb ? off + nb : 0.03, G0 = fl === 1 ? H : 3.4;
        quad(W, [p[0], p[1], 0], [q[0], q[1], 0], [q[0], q[1], G0], [p[0], p[1], G0], [[u0, 0], [u1, 0], [u1, 0.999], [u0, 0.999]], col, isShop ? (shop.get(i) + 1) / 32 : 0);
        if (H > G0 + 0.1) { const v1 = 1 + (H - G0) / F; quad(W, [p[0], p[1], G0], [q[0], q[1], G0], [q[0], q[1], H], [p[0], p[1], H], [[u0, 1], [u1, 1], [u1, v1], [u0, v1]], col, 0); } }
      if (T.deco[b]) trim(PL, ring, T.deco[b], fl, H, shop, col, R, rcol);
      // roof
      let done = false;
      if (roof === 2 || roof === 3) {                                                          // gabled roof on the bounding rectangle along the longest wall
        let bl = 0, ax = 1, ay = 0; if (roof === 3) { ax = Math.cos(axis * Math.PI / 180); ay = Math.sin(axis * Math.PI / 180); } else for (let i = 0; i < N; i++) { const p = ring[i], q = ring[(i + 1) % N], L = Math.hypot(q[0] - p[0], q[1] - p[1]); if (L > bl) { bl = L; ax = (q[0] - p[0]) / L; ay = (q[1] - p[1]) / L; } }
        let a0 = 1e9, a1 = -1e9, b0 = 1e9, b1 = -1e9; for (const p of ring) { const u = p[0] * ax + p[1] * ay, v = -p[0] * ay + p[1] * ax; a0 = Math.min(a0, u); a1 = Math.max(a1, u); b0 = Math.min(b0, v); b1 = Math.max(b1, v); }
        if (roof === 2 && a1 - a0 < b1 - b0) { [ax, ay] = [-ay, ax]; [a0, a1, b0, b1] = [b0, b1, -a1, -a0]; }           // make the ridge follow the long side
        const o = 0.3, half = (b1 - b0) / 2, rise = Math.min(4.6, half * (kind ? 0.45 : 0.78)), bm = (b0 + b1) / 2, P = (u, v, z) => [u * ax - v * ay, u * ay + v * ax, z];
        const e = H - o * rise / half;
        quad(R, P(a0 - o, b0 - o, e), P(a1 + o, b0 - o, e), P(a1 + o, bm, H + rise), P(a0 - o, bm, H + rise), null, rcol, 1);
        quad(R, P(a1 + o, b1 + o, e), P(a0 - o, b1 + o, e), P(a0 - o, bm, H + rise), P(a1 + o, bm, H + rise), null, rcol, 1);
        for (const [u, s] of [[a0, -1], [a1, 1]]) { const A = PL, bI = A.pos.length / 3, pts = s < 0 ? [P(u, b1, H), P(u, b0, H), P(u, bm, H + rise)] : [P(u, b0, H), P(u, b1, H), P(u, bm, H + rise)];
          pts.forEach(p => vtx(A, p[0], p[1], p[2], s * ax, s * ay, 0, 0, 0, col, 1)); A.idx.push(bI, bI + 1, bI + 2); }
        done = true;
      } else if (roof === 1) {                                                   // hipped roof: walls inset and lifted, flat ridge cap
        const inr = 2 * area / per; let d = Math.min(0.75 * inr, 3.2);
        for (let tries = 0; tries < 3 && !done; tries++, d *= 0.5) { const ins = []; let ok = true;
          for (let i = 0; i < N && ok; i++) { const p = ring[i], a = ring[(i + N - 1) % N], q = ring[(i + 1) % N]; let e1x = p[0] - a[0], e1y = p[1] - a[1], e2x = q[0] - p[0], e2y = q[1] - p[1]; const l1 = Math.hypot(e1x, e1y) || 1, l2 = Math.hypot(e2x, e2y) || 1; e1x /= l1; e1y /= l1; e2x /= l2; e2y /= l2;
            const k = 1 + (e1x * e2x + e1y * e2y); if (k < 0.25) { ok = false; break; } ins.push([p[0] + (-e1y - e2y) * d / k, p[1] + (e1x + e2x) * d / k]); }
          let ia = 0; for (let i = 0; i < N && ok; i++) { const p = ring[i], q = ring[(i + 1) % N], a = ins[i], c2 = ins[(i + 1) % N]; if ((c2[0] - a[0]) * (q[0] - p[0]) + (c2[1] - a[1]) * (q[1] - p[1]) <= 0.01) ok = false; ia += a[0] * c2[1] - c2[0] * a[1]; }
          if (!ok || ia < 6) continue;
          const rise = Math.min(2.9, d * (kind ? 0.5 : 0.9));
          for (let i = 0; i < N; i++) { const p = ring[i], q = ring[(i + 1) % N], a = ins[i], c2 = ins[(i + 1) % N]; quad(R, [p[0], p[1], H], [q[0], q[1], H], [c2[0], c2[1], H + rise], [a[0], a[1], H + rise], null, rcol, 1); }
          cap(R, ins, H + rise, rcol); done = true; }
      }
      if (!done) cap(R, ring, H, rcol);
    } }

  // ---- houses modelled by hand (kilde/huse.py): flat coloured quads in centimetres from the house's own corner, and round name discs
  for (const h of T.hand) { const t = tileOf(h.o[0], h.o[1]);
    for (const [l, m] of [[h.w, 4], [h.r, 5]]) { const A = accOf(t, m); for (let i = 0; i < l.length; i += 13) { const p = k => [h.o[0] + l[i + 1 + k * 3] / 100, h.o[1] + l[i + 2 + k * 3] / 100, l[i + 3 + k * 3] / 100]; quad(A, p(0), p(1), p(2), p(3), null, h.pal[l[i]], 1); } }
    { const p = (l, i) => k => [h.o[0] + l[i + k * 3] / 100, h.o[1] + l[i + 1 + k * 3] / 100, l[i + 2 + k * 3] / 100];          // brick walls, and shop windows with the goods from the shop atlas
      if (h.b) { const A = accOf(t, 1), u = [[.03, 1.5], [.03, 1.5], [.03, 1.5], [.03, 1.5]]; for (let i = 0; i < h.b.length; i += 13) { const q = p(h.b, i + 1); quad(A, q(0), q(1), q(2), q(3), u, h.pal[h.b[i]], 0); } }
      if (h.s) { const A = accOf(t, 0); for (let i = 0; i < h.s.length; i += 17) { const q = p(h.s, i + 5), [u0, v0, u1, v1] = h.s.slice(i + 1, i + 5).map(v => v / 100); quad(A, q(0), q(1), q(2), q(3), [[u0, v0], [u1, v0], [u1, v1], [u0, v1]], [.1, .1, .1], (h.s[i] + 1) / 32); } } }
    for (const [x, y, z, r, nx, ny, txt] of h.disc) { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#d9d4c8'; g.fillRect(0, 0, 256, 256); g.strokeStyle = '#3a3f49'; g.lineWidth = 7; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.stroke(); g.fillStyle = '#3a3f49'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '700 52px Georgia,serif'; g.fillText(txt, 128, 122, 196); g.font = '400 21px Georgia,serif'; g.fillText('RISTORANTE', 128, 164, 150);
      const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 16; const o = new THREE.Mesh(new THREE.CircleGeometry(r, 40), new THREE.MeshStandardMaterial({ map: tx, roughness: .6 })); o.position.set(x, z, -y); o.rotation.y = Math.atan2(nx, -ny); scene.add(o); } }
  for (const h of T.hand) for (const [x, y, z, w, hh, nx, ny, txt, fg, bg, turn] of h.text) { const lw = turn ? hh : w, lh = turn ? w : hh, c = document.createElement('canvas'); c.width = 768; c.height = Math.max(64, Math.round(768 * lh / lw)); const g = c.getContext('2d'); if (bg) { g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height); }
    g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 ${Math.round(c.height * .8)}px "Helvetica Neue",Helvetica,Arial,sans-serif`; g.fillText(txt, 384, c.height * .52, 740); const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 16;
    const o = new THREE.Mesh(new THREE.PlaneGeometry(lw, lh), new THREE.MeshStandardMaterial({ map: tx, transparent: !bg, alphaTest: bg ? 0 : .35, roughness: .6 })); o.rotation.order = 'YXZ'; o.position.set(x, z, -y); o.rotation.y = Math.atan2(nx, -ny); if (turn) o.rotation.z = -Math.PI / 2; scene.add(o); }
  for (const a of T.hblock) fillPoly([dec(a, 0)[0]], 1);

  // ---- free-standing shop pylons (plain lettering, no logos)
  for (const [x, y, deg, lines] of T.pylons) { const c = document.createElement('canvas'); c.width = 256; c.height = 512; const g = c.getContext('2d'); g.fillStyle = '#4a4d50'; g.fillRect(0, 0, 256, 512); g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
    lines.forEach((l, i) => { g.font = `700 ${[74, 78, 30][i] || 30}px "Helvetica Neue",Helvetica,Arial,sans-serif`; g.fillText(l, 128, [110, 215, 285][i], 236); }); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16;
    const side = new THREE.MeshStandardMaterial({ color: lin(.07, .075, .08), roughness: .6 }), face = new THREE.MeshStandardMaterial({ map: t, roughness: .55 }), b = new THREE.Mesh(new THREE.BoxGeometry(1.7, 4.2, .35), [side, side, side, side, face, face]); b.position.set(x, 2.1, -y); b.rotation.y = Math.PI - deg * Math.PI / 180; b.castShadow = true; scene.add(b);
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 0; j++) stamp(x + i * .7, y + j * .5, 1); }

  // ---- water
  const waterPolys = T.water.map(w => w.map(r => dec(r, 0)[0]));
  { const pos = [], idx = [];
    for (const w of waterPolys) { fillPoly(w, 2); const b = pos.length / 3, c = w[0].map(p => new THREE.Vector2(p[0], p[1])), hs = w.slice(1).map(r => r.map(p => new THREE.Vector2(p[0], p[1])));
      const tri = THREE.ShapeUtils.triangulateShape(c, hs); for (const r of w) for (const p of r) pos.push(p[0], 0.012, -p[1]); for (const f of tri) idx.push(b + f[0], b + f[1], b + f[2]); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
    const m = new THREE.MeshStandardMaterial({ color: lin(0.02, 0.045, 0.06), roughness: 0.12, side: THREE.DoubleSide, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -2 });
    m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uHor: { value: HORIZON }, uZen: SKY.zen, uSnow: WX.snow, uTime: gu.uTime });
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <project_vertex>', '#include <project_vertex>\nvWp=(modelMatrix*vec4(transformed,1.)).xyz;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\nuniform vec3 uHor,uZen;uniform float uSnow,uTime;varying vec3 vWp;${NOISE}`)
        .replace('#include <tonemapping_fragment>', `{ vec3 V=normalize(cameraPosition-vWp); float w=vnoise(vWp.xz*0.35+uTime*0.25)+0.5*vnoise(vWp.xz*1.3-uTime*0.4);
          float Fr=pow(1.-clamp(V.y+0.04*(w-.75),0.,1.),4.); vec3 skyc=mix(uZen,uHor,0.55+0.3*(w-.75));
          gl_FragColor.rgb=mix(gl_FragColor.rgb,skyc,clamp(0.12+0.8*Fr,0.,0.95)); gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.62,.68,.74),uSnow*0.55*smoothstep(0.5,0.9,vnoise(vWp.xz*0.05))); }
          #include <tonemapping_fragment>`); };
    const mesh = new THREE.Mesh(g, m); mesh.renderOrder = 1; mesh.receiveShadow = true; mesh.frustumCulled = false; scene.add(mesh); }

  // ---- raised roads: embankments and bridges. surf() gives the height of the ground/embankment and of a bridge deck at a point
  // LEVEL.decks are extra cycling surfaces (Kvickly's ramp and roof car park): polygon + tilted plane; LEVEL.walls only stop a rider who is at their height
  const UP3 = T.elev.map(a => { const w = { hw: a[0], cls: a[1] % 100, side: a[1] >= 100, P: [], b: [1e9, 1e9, -1e9, -1e9], top: 0 }; for (let i = 2; i < a.length; i += 4) { const p = [a[i] / 10, a[i + 1] / 10, a[i + 2] / 100, a[i + 3]]; w.P.push(p); w.top = Math.max(w.top, p[2]); w.b = [Math.min(w.b[0], p[0]), Math.min(w.b[1], p[1]), Math.max(w.b[2], p[0]), Math.max(w.b[3], p[1])]; } w.r = w.hw + 1 + w.top * 1.6; return w; });
  const flat = l => l.map(d => ({ ...d, b: [Math.min(...d.p.map(q => q[0])), Math.min(...d.p.map(q => q[1])), Math.max(...d.p.map(q => q[0])), Math.max(...d.p.map(q => q[1]))] })), decks = flat(T.deck), walls = flat(T.dwall);
  const has = (d, x, y) => { if (x < d.b[0] || y < d.b[1] || x > d.b[2] || y > d.b[3]) return false; let c = false; const r = d.p; for (let i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > y) !== (r[j][1] > y) && x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; return c; };
  const plane = (d, x, y) => Math.min(d.z[7], Math.max(d.z[6], d.z[4] + d.z[5] * ((x - d.z[0]) * d.z[2] + (y - d.z[1]) * d.z[3])));
  const UND = joinUnder(T.under.sites);          // the underpass on Vesterskovvej and the cuttings under the railway: the only places where the ground lies below 0
  const LEVEL = { UND, surf(x, y) { const u = UND.surf(x, y); if (u) return u; let fill = 0, top = -1;
      for (const w of UP3) { if (x < w.b[0] - w.r || y < w.b[1] - w.r || x > w.b[2] + w.r || y > w.b[3] + w.r) continue; let bd = 1e9, bz = 0, bb = 0; const P = w.P; for (let i = 0; i + 1 < P.length; i++) { const a = P[i], b = P[i + 1], dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1))), d = Math.hypot(x - a[0] - t * dx, y - a[1] - t * dy); if (d < bd) { bd = d; bz = a[2] + (b[2] - a[2]) * t; bb = a[3]; } }
        if (bd > w.r) continue; if (bb) { if (bd <= w.hw + 1) top = Math.max(top, bz); } else fill = Math.max(fill, bd <= w.hw + 1 ? bz : bz - (bd - w.hw - 1) / 1.6); } return [fill, top]; },
    near(x, y, z) { const [f, t] = this.surf(x, y); let b = f; if (t >= 0 && Math.abs(t - z) < Math.abs(b - z)) b = t; for (const d of decks) if (has(d, x, y)) { const h = plane(d, x, y); if (Math.abs(h - z) < Math.abs(b - z)) b = h; } return b; },
    step(x, y, z) { const [f, t] = this.surf(x, y); let b = null; const c = h => { if (Math.abs(h - z) < .9 && (b === null || h > b)) b = h; }; c(f); if (t >= 0) c(t); for (const d of decks) if (has(d, x, y)) c(plane(d, x, y)); return b; },      // the highest surface within reach, so a ramp lifts the wheels off the ground
    start(x, y, up) { return up ? this.near(x, y, 99) : Math.min(0, this.surf(x, y)[0]); },
    deck(x, y, z) { for (const d of decks) if (has(d, x, y) && Math.abs(plane(d, x, y) - z) < 1) return true; return false; },
    tall(x, y) { return walls.some(d => d.tall && has(d, x, y)); },
    // is the way barred at (x, y) for someone at height z? undefined = nothing special here, ask the ordinary map of the ground
    bar(x, y, z, on) { const u = UND.bar(x, y, z); if (u !== undefined) return u; for (const d of walls) if (has(d, x, y) && Math.abs(plane(d, x, y) - z) < 1.6) return true; if (this.deck(x, y, z)) return false; if (on && z > 1) { const [f, t] = this.surf(x, y); if (Math.abs(f - z) > .9 && Math.abs(t - z) > .9) return true; } return undefined; },
    place(x, y, z) { if (z > 3 && this.deck(x, y, z)) return 'roof'; if (z > 3) { const w = UP3.find(w => w.side && x > w.b[0] - 6 && y > w.b[1] - 6 && x < w.b[2] + 6 && y < w.b[3] + 6); if (w && Math.abs(this.surf(x, y)[1] - z) < .5) return 'bridge'; } return ''; } };
  { const A = { pos: [], nor: [], uv: [], col: [], idx: [] }, C = { pos: [], nor: [], uv: [], col: [], idx: [] }, G = [.075, .115, .045], CO = [.36, .355, .34], RA = [.20, .21, .22], up = (Q, a, b, c, d, col) => { quad(Q, a, b, c, d, null, col, 1); };
    for (const w of UP3) { const P = w.P, W2 = w.hw + 1, nrm = P.map((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[1] - a[1]) / L, -(b[0] - a[0]) / L]; }), pt = (i, o, z) => [P[i][0] + nrm[i][0] * o, P[i][1] + nrm[i][1] * o, z];
      for (let i = 0; i + 1 < P.length; i++) { const za = P[i][2], zb = P[i + 1][2], j = i + 1;
        if (P[i][3]) { up(C, pt(i, -W2, za), pt(i, W2, za), pt(j, W2, zb), pt(j, -W2, zb), CO); up(C, pt(i, W2, za - .85), pt(i, -W2, za - .85), pt(j, -W2, zb - .85), pt(j, W2, zb - .85), CO);
          for (const s of [-1, 1]) { const q = [pt(i, s * W2, za - .85), pt(j, s * W2, zb - .85), pt(j, s * W2, zb + .12), pt(i, s * W2, za + .12)]; up(C, ...(s > 0 ? q : [q[1], q[0], q[3], q[2]]), CO); for (const h of [.45, .75, 1.05]) { const r = [pt(i, s * W2, za + h), pt(j, s * W2, zb + h), pt(j, s * W2, zb + h + .05), pt(i, s * W2, za + h + .05)]; up(C, ...r, RA); up(C, r[1], r[0], r[3], r[2], RA); } const p0 = pt(i, s * W2, za), e = [(P[j][0] - P[i][0]) * .02, (P[j][1] - P[i][1]) * .02], r = [p0, [p0[0] + e[0], p0[1] + e[1], za], [p0[0] + e[0], p0[1] + e[1], za + 1.1], [p0[0], p0[1], za + 1.1]]; up(C, ...r, RA); up(C, r[1], r[0], r[3], r[2], RA); } }
        else { up(A, pt(i, -W2, za), pt(i, W2, za), pt(j, W2, zb), pt(j, -W2, zb), w.cls === 8 ? [.15, .14, .13] : G); for (const s of [-1, 1]) { const q = [pt(i, s * (W2 + za * 1.6), 0), pt(j, s * (W2 + zb * 1.6), 0), pt(j, s * W2, zb), pt(i, s * W2, za)]; up(A, ...(s > 0 ? q : [q[1], q[0], q[3], q[2]]), G); } }
        for (const [k, dir] of [[i, P[i][3] && !(P[i - 1] || [0, 0, 0, 0])[3]], [j, !P[j][3] && P[i][3]]]) if (dir) { const z = P[k][2], r = [pt(k, -W2 - z * 1.6, 0), pt(k, W2 + z * 1.6, 0), pt(k, W2, z), pt(k, -W2, z)]; up(C, ...r, CO); up(C, r[1], r[0], r[3], r[2], CO); }          // abutments
        if (P[i][3] && P[i - 1] && P[i - 1][3]) { const dist = q => { let m = 1e9; for (const [ax, ay, bx, by] of [[108, -844, 132, -871]]) { const L = Math.hypot(bx - ax, by - ay); m = Math.abs((q[0] - ax) * (by - ay) - (q[1] - ay) * (bx - ax)) / L; } return m; }, a = dist(P[i]), b = dist(P[i - 1]); if ((a > 6.6) !== (b > 6.6)) for (const o of w.hw > 3 ? [-W2 + .8, 0, W2 - .8] : [0]) { const c = pt(a > 6.6 ? i : i - 1, o, 0), h = .35; [[-h, -h, h, -h], [h, -h, h, h], [h, h, -h, h], [-h, h, -h, -h]].forEach(k => up(C, [c[0] + k[0], c[1] + k[1], 0], [c[0] + k[2], c[1] + k[3], 0], [c[0] + k[2], c[1] + k[3], za - .8], [c[0] + k[0], c[1] + k[1], za - .8], CO)); stamp(c[0], c[1], 1); } } } }
    LEVEL.geo = [A, C]; }
  // ---- factory: silos, chimneys and boxes that are not in the map data, and lettering on the round tank
  for (const [x, y, r, h, rt, cr, cg, cb] of T.cyl) { const g = new THREE.CylinderGeometry(rt, r, h, 28), o = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: lin(cr, cg, cb), roughness: .85 })); o.position.set(x, h / 2, -y); o.castShadow = o.receiveShadow = true; scene.add(o); fillPoly([Array.from({ length: 12 }, (_, i) => [x + r * Math.cos(i * .5236), y + r * Math.sin(i * .5236)])], 1); }
  for (const [x, y, w, d, deg, z0, z1, cr, cg, cb] of T.box3) { const o = new THREE.Mesh(new THREE.BoxGeometry(w, z1 - z0, d), new THREE.MeshStandardMaterial({ color: lin(cr, cg, cb), roughness: .8 })), a = deg * Math.PI / 180; o.position.set(x, (z0 + z1) / 2, -y); o.rotation.y = a; o.castShadow = o.receiveShadow = true; scene.add(o); const ring = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => [x + i * w / 2 * Math.cos(a) - j * d / 2 * Math.sin(a), y + i * w / 2 * Math.sin(a) + j * d / 2 * Math.cos(a)]); fillPoly([ring], 1); if (!z0) allRings.push(ring); }
  for (const [x, y, r, dir, z, txt] of T.label) { const c = document.createElement('canvas'); c.width = 1024; c.height = 200; const g = c.getContext('2d'); g.fillStyle = '#1f6b63'; g.font = '700 150px "Helvetica Neue",Helvetica,Arial,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 512, 104, 1000); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; const span = 13 / r, th = Math.PI - dir * Math.PI / 180 - span / 2, o = new THREE.Mesh(new THREE.CylinderGeometry(r + .12, r + .12, 2.6, 24, 1, true, th, span), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .7 })); o.position.set(x, z, -y); scene.add(o); }

  // ---- roads, paths, railway: flat ribbons drawn in layers on top of the ground
  const WID = [9, 7.5, 6, 3.4, 3, 2.6, 1.8, 6, 3.2, 13, 2.6], RCOL = [[0.05, 0.05, 0.055], [0.055, 0.055, 0.06], [0.062, 0.062, 0.067], [0.08, 0.08, 0.084], [0.21, 0.185, 0.15], [0.085, 0.07, 0.066], [0.20, 0.19, 0.17], [0.22, 0.21, 0.19], [0.15, 0.14, 0.13], [0.22, 0.21, 0.19], [0.20, 0.19, 0.17]];
  const RKIND = [1, 1, 0, 0, 3, 0, 3, 2, 5, 2, 2], ORDER = [-1, 10, 6, 4, 3, 5, 9, 7, 2, 1, 0, 8], roads = [], segGrid = new Map(), SG = 200;
  { let i = 0; const a = T.roads; while (i < a.length) { const c0 = a[i++], cls = c0 % 20, up = c0 >= 20, name = T.names[a[i++]]; let pts; [pts, i] = dec(a, i); roads.push({ cls, name, pts, up }); } }
  { const pos = [], col = [], rd = [], idx = [];
    const ribbon = (pts, w, c, kind, wk = w / 2) => { const n = pts.length, b = pos.length / 3; let len = 0;
      for (let k = 0; k < n; k++) { const p = pts[k], a = pts[Math.max(0, k - 1)], q = pts[Math.min(n - 1, k + 1)]; let d1x = p[0] - a[0], d1y = p[1] - a[1], d2x = q[0] - p[0], d2y = q[1] - p[1]; const l1 = Math.hypot(d1x, d1y), l2 = Math.hypot(d2x, d2y);
        if (l1 > 1e-6) { d1x /= l1; d1y /= l1; } if (l2 > 1e-6) { d2x /= l2; d2y /= l2; } if (l1 <= 1e-6) { d1x = d2x; d1y = d2y; } if (l2 <= 1e-6) { d2x = d1x; d2y = d1y; }
        let nx = -(d1y + d2y), ny = d1x + d2x; const nl = Math.hypot(nx, ny) || 1; nx /= nl; ny /= nl; const m = Math.min(1.8, 1 / Math.max(0.3, nx * -d1y + ny * d1x)), h = w / 2 * m; len += k ? l1 : 0;
        const z = (p[2] || 0) + 0.02; dk = p[3] ?? 1; pos.push(p[0] + nx * h, z, -(p[1] + ny * h), p[0] - nx * h, z, -(p[1] - ny * h)); col.push(c[0] * dk, c[1] * dk, c[2] * dk, c[0] * dk, c[1] * dk, c[2] * dk); rd.push(w / 2, len, kind, wk, -w / 2, len, kind, wk);
        if (k) idx.push(b + 2 * k - 2, b + 2 * k - 1, b + 2 * k + 1, b + 2 * k - 2, b + 2 * k + 1, b + 2 * k); } };
    // cycle tracks and lanes (cykel.py): 0 raised track, 1 solid line, 2 broken line, 3 kerb, 4 the pavement moved out past a track
    const lanes = []; { let i = 0; const a = T.lanes || []; while (i < a.length) { const t = a[i++], w = a[i++] / 10; let pts; [pts, i] = dec(a, i); lanes.push({ t, w, pts }); } }
    for (const l of lanes) if (l.t === 4) ribbon(l.pts, l.w + 7, [0.17, 0.165, 0.16], 2);
    for (const o of ORDER) for (const r of roads.filter(r => !r.up).concat(UP3.map(w => ({ cls: w.cls, side: w.side ? 2 * w.hw + 1.8 : 0, pts: w.P.map(p => [p[0], p[1], p[2] + .02]) })))) { if (o < 0) { if (r.side) ribbon(r.pts, r.side, [0.24, 0.225, 0.20], 2); else if (r.cls <= 2 && !(r.pts[0].length > 2)) ribbon(r.pts, WID[r.cls] + 3.6, [0.17, 0.165, 0.16], 2); } else if (r.cls === o) ribbon(r.pts, WID[o], RCOL[o], RKIND[o], o === 9 ? 4 : WID[o] / 2); }
    for (const q of T.under.strips) ribbon(q.p.map(p => { const [z] = LEVEL.surf(p[0], p[1]), k = UND.deckOf(p[0], p[1]); return [p[0], p[1], z, k === 0 ? .5 : k === 1 ? .75 : 1]; }), q.w, q.c, q.k);
    for (const l of lanes) if (l.t === 0) ribbon(l.pts, 1.7, [0.105, 0.072, 0.064], 0);
    for (const l of lanes) if (l.t > 0 && l.t < 4) ribbon(l.pts, [0, 0.2, 0.16, 0.16][l.t], l.t === 3 ? [0.27, 0.265, 0.255] : [0.55, 0.55, 0.53], l.t === 2 ? 7 : 6);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('rd', new THREE.Float32BufferAttribute(rd, 4)); g.setIndex(idx); g.computeVertexNormals();
    const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, side: THREE.DoubleSide, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 });
    m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uWet: WX.wet, uSnow: WX.snow, uRain: WX.rain, uTime: gu.uTime, tRefl: gu.tRefl, texMatrix: gu.texMatrix, uDk: PU.uDk, uDs: PU.uDs }, PBR.u);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform mat4 texMatrix;attribute vec4 rd;varying vec4 vRd,vRefl;varying vec3 vWp;').replace('#include <project_vertex>', '#include <project_vertex>\nvRd=rd;vWp=(modelMatrix*vec4(transformed,1.)).xyz;vRefl=texMatrix*vec4(vWp.x,-vWp.z,0.,1.);');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\nuniform float uWet,uSnow,uRain,uTime;uniform vec4 uDk,uDs;uniform sampler2D tRefl;varying vec4 vRd,vRefl;varying vec3 vWp;${NOISE}${PBGL}`)
        .replace('#include <color_fragment>', `#include <color_fragment>
          float kd=vRd.z; vec2 g2=vec2(vWp.x,-vWp.z); float dst=length(cameraPosition-vWp);
          vec2 gx=dFdx(g2),gy=dFdy(g2),sx=dFdx(vRd.xy),sy=dFdy(vRd.xy); vec3 pn3; float mac=fbm(g2*.16),mid=fbm(g2*1.1+7.);
          if(kd>1.5&&kd<2.5){ float ed=vRd.w-1.8-abs(vRd.x);                                                       // pavement: slabs along the street, granite kerb towards the road
            diffuseColor.rgb*=pbC(3,vRd.yx,sx.yx,sy.yx)*1.15; pn3=pbN(3,vRd.yx,sx.yx,sy.yx); pn3.xy=vec2(0.);
            float ka=vRd.w>4.5?smoothstep(-.14-fwidth(ed),-.14+fwidth(ed),ed)*smoothstep(90.,40.,dst):0.; if(ka>.003){ vec3 sl=diffuseColor.rgb; float jt=smoothstep(.012,.02,abs(fract(vRd.y)-.5)); diffuseColor.rgb=vec3(.30,.295,.285)*(.8+.4*vnoise(g2*24.))*mix(1.,mix(.45,1.,jt),smoothstep(60.,15.,dst))*mix(.5,1.,smoothstep(0.,-.03,ed)); diffuseColor.rgb=mix(sl,diffuseColor.rgb,ka); pn3.z=mix(pn3.z,1.,ka); } }
          else { int L=kd>2.5?10:4; float gv=kd>2.5&&kd<3.5?.5:1.; vec3 a=pbC(L,g2/gv,gx/gv,gy/gv); if(L==4) a*=mix(vec3(1.),pbC(4,g2*.31+3.,gx*.31,gy*.31),.5); diffuseColor.rgb*=a; pn3=pbN(L,g2/gv,gx/gv,gy/gv);
            if(kd<1.5){ float wh=smoothstep(.55,.0,abs(abs(vRd.x)-vRd.w*.42)); diffuseColor.rgb*=(1.+.10*wh)*mix(.72,1.,smoothstep(0.,.35,vRd.w-abs(vRd.x))); float cr=abs(vnoise(g2*.55+vnoise(g2*2.)*1.2)-.5); diffuseColor.rgb*=mix(1.,.62,smoothstep(.012,.0,cr)*smoothstep(.55,.7,mac)*smoothstep(45.,10.,dst)); } }
          diffuseColor.rgb*=(.80+.24*mac+.16*mid)*mix(.6,1.,pn3.z);
          if(kd>0.5&&kd<1.5){ float aa=fwidth(vRd.x); float ln=smoothstep(0.07+aa,0.07-aa,abs(vRd.x))*min(1.,.16/(aa*2.+.001))*step(fract(vRd.y/15.),0.34); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.60)*(.75+.35*mid),ln*(.55+.45*pn3.z)*smoothstep(260.,120.,dst)); }
          if(kd>4.5&&kd<5.5){ float sl=step(fract(vRd.y/0.65),0.32)*step(abs(vRd.x),1.25); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.07,.05,.04),sl*smoothstep(90.,40.,dst)); float rl=smoothstep(0.06,0.03,abs(abs(vRd.x)-0.72)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.30,.29,.28),rl*smoothstep(200.,80.,dst)); }
          if(kd>5.5){ if(kd>6.5&&fract(vRd.y/1.8)>.55) discard; diffuseColor.rgb=vColor.rgb*(.8+.3*mid); }
          float damp=fbm(g2*0.6+3.); diffuseColor.rgb*=mix(1.35,0.7+0.4*damp,uWet);
          float sn=uSnow*smoothstep(0.30,0.55,fbm(g2*0.3+5.)+(kd<1.5?-0.10:0.24)); if(vWp.y<-1.){ float us=dot(g2-uDk.xy,uDk.zw)+1.5*(vnoise(g2)-.5); sn*=1.-max(smoothstep(uDs.x,uDs.x+3.,us)*smoothstep(uDs.y,uDs.y-3.,us),smoothstep(uDs.z,uDs.z+1.5,us)*smoothstep(uDs.w,uDs.w-1.5,us)); } if(kd>4.5&&kd<5.5) sn*=1.-0.9*smoothstep(0.10,0.05,abs(abs(vRd.x)-0.72))-0.35*step(fract(vRd.y/0.65),0.32)*step(abs(vRd.x),1.25); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.80,.83,.88),sn); float pAO=mix(pn3.z,1.,sn*.7); vec2 wn2=pn3.xy*(1.-.75*sn);`)
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(mix(0.92,0.32+0.4*damp,uWet),0.95,sn);')
        .replace('#include <normal_fragment_maps>', 'normal=normalize(normal+(viewMatrix*vec4(wn2.x,0.,-wn2.y,0.)).xyz);').replace('#include <aomap_fragment>', PBAO.replace('PBW', 'vec3(0.,1.,0.)'))
        .replace('#include <tonemapping_fragment>', `if(uWet>.01&&vWp.y<.6&&vWp.y>-.2){                      // wet asphalt mirrors the street: long soft streaks, sharper where water stands in the low spots
            vec3 V=normalize(cameraPosition-vWp); float F=.035+.965*pow(1.-max(V.y,0.),5.),film=smoothstep(.50,.63,fbm(g2*vec2(.21,.21)+31.)+.10*(1.-pn3.z)); film=max(film,.6*smoothstep(.54,.72,fbm(g2*.9+3.))); vec2 ruv=vRefl.xy/vRefl.w; float ho=ruv.y;
            vec2 rp=wn2*.012*(1.-film); if(uRain>0.){ vec2 q=g2*2.1,id=floor(q),f=fract(q)-.5-(vec2(hash21(id+3.),hash21(id+8.))-.5)*.5; float t=fract(uTime*(.8+.4*hash21(id+21.))+hash21(id)),d=length(f); rp+=normalize(f+1e-4)*sin((d-t*.42)*42.)*smoothstep(.07,0.,abs(d-t*.42))*(1.-t)*.010*uRain*smoothstep(30.,8.,dst); }
            float lod=mix(3.2,1.2,film),st=mix(.050,.010,film),w=0.; vec3 rc=vec3(0.); for(int i=0;i<7;i++){ float k=(float(i)-3.)/3.,wt=1.-.75*k*k; rc+=wt*textureLod(tRefl,ruv+rp+vec2(k*.0035*(fract(float(i)*.618)-.5)*4.,k*st),lod).rgb; w+=wt; } rc/=w;
            float k=clamp(mix(.10,.16,film)+F*mix(.62,1.55,film)*mix(.8,1.,pn3.z),0.,.93)*(kd>1.5&&kd<2.5?.55:kd<1.5?1.:.3)*uWet*(1.-sn); gl_FragColor.rgb=mix(gl_FragColor.rgb*mix(1.,.72,film*uWet),rc,k*smoothstep(260.,120.,dst)); }
          #include <tonemapping_fragment>`); };
    const mesh = new THREE.Mesh(g, m); mesh.renderOrder = 2; ROADS = mesh; mesh.receiveShadow = true; mesh.frustumCulled = false; scene.add(mesh);
    // bridges: roads win over water in the collision grid; named roads go in a lookup grid for the street-name display
    for (const r of roads) { const hw = WID[r.cls] / 2 + 0.5;
      for (let k = 0; k + 1 < r.pts.length; k++) { const a = r.pts[k], b = r.pts[k + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]);
        if (r.name) { const key = Math.floor(((a[0] + b[0]) / 2 - RX0) / SG) + 1000 * Math.floor(((a[1] + b[1]) / 2 - RY0) / SG); (segGrid.get(key) || segGrid.set(key, []).get(key)).push([a, b, r.name]); }
        if (r.cls === 8) continue;
        for (let s = 0; s <= L; s += 0.7) { const x = a[0] + (b[0] - a[0]) * s / (L || 1), y = a[1] + (b[1] - a[1]) * s / (L || 1), i0 = Math.floor(x - hw - RX0), i1 = Math.floor(x + hw - RX0), j0 = Math.floor(y - hw - RY0), j1 = Math.floor(y + hw - RY0);
          for (let j = Math.max(0, j0); j <= Math.min(GH - 1, j1); j++) for (let i = Math.max(0, i0); i <= Math.min(GW - 1, i1); i++) { if (grid[j * GW + i] === 2 || (grid[j * GW + i] === 1 && (r.cls <= 3 || r.cls === 10) && Math.hypot(RX0 + i + 0.5 - x, RY0 + j + 0.5 - y) < (r.cls === 10 ? 1.8 : 1.5))) grid[j * GW + i] = 0; if (r.cls <= 5) road[(j * GW + i) >> 3] |= 1 << ((j * GW + i) & 7); } } } } }
  for (const q of T.under.strips) for (const [x, y] of q.p) for (let dy = -1.5; dy <= 1.5; dy += .5) for (let dx = -1.5; dx <= 1.5; dx += .5) if (Math.hypot(dx, dy) < 1.55 && blocked(x + dx, y + dy)) stamp(x + dx, y + dy, 0); for (let i = 0; i < T.under.clear.length; i += 2) stamp(T.under.clear[i], T.under.clear[i + 1], 0);      // the paths through the underpass pass close to a few houses
  const roadCell = (x, y) => { const i = Math.floor(x - RX0), j = Math.floor(y - RY0); return i >= 0 && j >= 0 && i < GW && j < GH && (road[(j * GW + i) >> 3] >> ((j * GW + i) & 7)) & 1; };
  const nameAt = (x, y) => { let best = 14, name = ''; const ci = Math.floor((x - RX0) / SG), cj = Math.floor((y - RY0) / SG);
    for (let dj = -1; dj <= 1; dj++) for (let di = -1; di <= 1; di++) for (const [a, b, n] of segGrid.get(ci + di + 1000 * (cj + dj)) || []) { const dx = b[0] - a[0], dy = b[1] - a[1]; let t = ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1); t = Math.max(0, Math.min(1, t)); const d = Math.hypot(x - a[0] - t * dx, y - a[1] - t * dy); if (d < best) { best = d; name = n; } }
    return name; };

  // ---- building meshes per tile
  const plain = plainSkin(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 }));
  const roofM = roofSkin(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.75, side: THREE.DoubleSide }), 'vColor.g>max(vColor.r,vColor.b)*1.15?5:steep<.03?4:(vColor.r>vColor.b*2.2?8:9)', 'if(L==4) diffuseColor.rgb*=.9;');
  const mats = [buildings.material[0], buildings.material[1], buildings.material[2], buildings.material[3], plain, roofM];
  let tris = 0; UND.build(scene, quad, roofM, plain);
  for (const A of LEVEL.geo) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(A.pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(A.nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(A.col, 4)); g.setIndex(A.idx); const o = new THREE.Mesh(g, A === LEVEL.geo[0] ? roofM : plain); o.castShadow = o.receiveShadow = true; scene.add(o); }
  for (const t of tiles.values()) { t.acc.forEach((A, m) => { if (!A || !A.idx.length) return; const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.Float32BufferAttribute(A.pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(A.nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(A.col, m === 4 || m === 5 ? 4 : 4));
      if (m < 4) g.setAttribute('uv', new THREE.Float32BufferAttribute(A.uv, 2)); g.setIndex(A.idx); tris += A.idx.length / 3;
      const mesh = new THREE.Mesh(g, mats[m]); mesh.castShadow = mesh.receiveShadow = true; scene.add(mesh); t.objs.push(mesh); }); t.acc = null; }

  // ---- trees (light-weight crowns), per tile
  const treeXY = [];
  { const a = T.trees; for (let i = 0; i < a.length; i += 3) { const x = a[i] / 10, y = a[i + 1] / 10; TREES.add(x, y, LEVEL.surf(x, y)[0], a[i + 2] / 100); treeXY.push([x, y]); if (!roadCell(x, y)) stamp(x, y, 3); } TREES.build(); }
  { const a = T.bars || []; for (let i = 0; i < a.length; i += 4) { const dx = a[i + 2] - a[i], dy = a[i + 3] - a[i + 1], n = Math.ceil(Math.hypot(dx, dy) * 3), l = Math.hypot(dx, dy); for (let k = 0; k <= n; k++) for (const o of [-.4, 0, .4]) stamp(a[i] + dx * k / n - dy / l * o, a[i + 1] + dy * k / n + dx / l * o, 1); } }      // fences across a closed road
  // ---- soft contact shadow where walls meet the ground
  { const pos = [], al = [], idx = [], W = 1.15; for (const r of allRings.concat(S.rings)) { let A = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) A += r[j][0] * r[i][1] - r[i][0] * r[j][1]; const sg = A > 0 ? 1 : -1, n = r.length;
      const nr = r.map((p, i) => { const a = r[(i + n - 1) % n], b = r[(i + 1) % n], l1 = Math.hypot(p[0] - a[0], p[1] - a[1]) || 1, l2 = Math.hypot(b[0] - p[0], b[1] - p[1]) || 1, x = (p[1] - a[1]) / l1 + (b[1] - p[1]) / l2, y = -(p[0] - a[0]) / l1 - (b[0] - p[0]) / l2, l = Math.hypot(x, y) || 1, k = Math.min(1.8, 2 / l) * W * sg; return [x / l * k, y / l * k]; }), b = pos.length / 3;
      r.forEach((p, i) => { pos.push(p[0], .035, -p[1], p[0] + nr[i][0], .035, -(p[1] + nr[i][1])); al.push(1, 0); const c = (i + 1) % n; idx.push(b + 2 * i, b + 2 * i + 1, b + 2 * c + 1, b + 2 * i, b + 2 * c + 1, b + 2 * c); }); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('al', new THREE.Float32BufferAttribute(al, 1)); g.setIndex(idx);
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -6, vertexShader: 'attribute float al;varying float vA;varying float vD;void main(){vA=al;vec4 p=modelViewMatrix*vec4(position,1.);vD=-p.z;gl_Position=projectionMatrix*p;}', fragmentShader: 'varying float vA,vD;void main(){gl_FragColor=vec4(0.,0.,0.,.5*vA*vA*smoothstep(260.,120.,vD));}' });
    const o = new THREE.Mesh(g, m); o.renderOrder = 3; o.frustumCulled = false; scene.add(o); }

  const tl = [...tiles.values()];
  return { LEVEL, T, RC, rect: T.rect, blocked, inside, nameAt, roads, WID, allRings, waterPolys, treeXY, tris,
    update(cx, cy, range) { TREES.update(cx, cy, range); for (const t of tl) { const v = Math.hypot(t.cx - cx, t.cy - cy) < range + TS * 0.75; for (const o of t.objs) o.visible = v; } } };
})();


// ---------------------------------------------------------------- precipitation
const PU = { uTime: gu.uTime, uCam: { value: new THREE.Vector3() }, uDk: { value: new THREE.Vector4() }, uDs: { value: new THREE.Vector4() } };
const DRY = () => TOWN.LEVEL.UND.dry(st.x, st.y, PU.uDk.value, PU.uDs.value);
function precip(n, isRain) {
  const base = new Float32Array(n * (isRain ? 6 : 3)), end = new Float32Array(n * (isRain ? 2 : 1));
  for (let i = 0; i < n; i++) { const x = Math.random() * 50, y = Math.random() * 30, z = Math.random() * 50; if (isRain) { base.set([x, y, z, x, y, z], i * 6); end.set([0, 1], i * 2); } else base.set([x, y, z], i * 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(base, 3)); g.setAttribute('aEnd', new THREE.BufferAttribute(end, 1));
  const m = new THREE.ShaderMaterial({ uniforms: PU, transparent: true, depthWrite: false, fog: false,
    vertexShader: `attribute float aEnd;uniform float uTime;uniform vec3 uCam;uniform vec4 uDk,uDs;varying float vA;
      void main(){vec3 p=position;float r=fract(sin(dot(position.xz,vec2(12.9,78.2)))*43758.5);
        ${isRain ? 'p.y=mod(p.y-uTime*(15.+6.*r),30.)+aEnd*0.55;p.x+=aEnd*0.06;' : 'p.y=mod(p.y-uTime*(1.1+0.8*r),30.);p.x+=sin(uTime*0.7+r*40.)*0.5;p.z+=cos(uTime*0.5+r*30.)*0.5;'}
        p.xz=mod(p.xz-uCam.xz,50.)-25.+uCam.xz; p.y+=uCam.y-8.;
        vec2 uq=vec2(p.x,-p.z)-uDk.xy; float us=dot(uq,uDk.zw),uo=dot(uq,vec2(-uDk.w,uDk.z)); bool dry=p.y<0.&&abs(uo)<32.&&((us>uDs.x&&us<uDs.y)||(us>uDs.z&&us<uDs.w));      // no rain or snow under the railway
        vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;vA=dry?0.:smoothstep(26.,12.,length(mv.xyz));
        ${isRain ? '' : 'gl_PointSize=clamp(90./-mv.z,1.5,9.);'}}`,
    fragmentShader: `varying float vA;void main(){${isRain ? 'gl_FragColor=vec4(.72,.78,.85,.30*vA);' : 'vec2 c=gl_PointCoord-.5;float a=smoothstep(.5,.2,length(c));gl_FragColor=vec4(.95,.97,1.,.85*a*vA);'}
      #include <colorspace_fragment>
    }` });
  const o = isRain ? new THREE.LineSegments(g, m) : new THREE.Points(g, m); o.frustumCulled = false; o.visible = false; scene.add(o); return o;
}
const rainFx = precip(7000, true), snowFx = precip(5000, false);

// ---------------------------------------------------------------- weather / season presets
// ---------------------------------------------------------------- language (Danish / English) for menus, help and messages; street and shop names stay as they are
const I18N = {
  da: { html: 'da', wx: 'Vejr', regn: 'Regn', sol: 'Solskin', sommer: 'Sommer', vinter: 'Vinter', sndOn: '🔊 Lyd til', sndOff: '🔇 Lyd fra', sndTitle: 'Slå lyd til eller fra (L)', tOn: 'Lyd til', tOff: 'Lyd fra',
    compass: ['N', 'Ø', 'S', 'V'], compassTitle: 'Kompas: N viser, hvor nord er', langBtn: 'English', langTitle: 'Change language to English', langCode: 'en', unit: 'km/t', near: 'Lige her: ', copyBtn: 'Kopiér', copied: 'Kopieret – sæt det ind i din besked', posT: 'Position', aimT: 'Udpeget', coHelp: 'Shift+klik: udpeg et sted · K: skjul/vis', roof: 'Kvickly, parkering på taget', bridge: 'Højbroen', edge: 'Her slutter kortet – vend om.', back: 'Tilbage på vejen', stuck: 'Sidder du fast? Tryk R for at komme til nærmeste vej.', stuckT: 'Sidder du fast? Tryk på ↺ for at komme til nærmeste vej.', padR: 'Til nærmeste vej', demoOn: '▶ Demo', demoOff: '■ Stop demo', demoTitle: 'Demo: cyklen kører selv rundt i byen (P)', demoGo: 'Demo: cyklen kører selv. Tryk P eller »Stop demo« for at stoppe.', demoEnd: 'Demoen er stoppet – nu styrer du selv.', demoI: '▶ Se demo – cyklen kører selv', spd: 'Fart', spdTitle: k => `Cyklen kører selv med ${k} gange normal fart (+ og −)`, navBtn: '⚑ Rute', navTitle: 'Rute: kør til en adresse eller et sted (G)', navI: '⚑ Kør til en adresse eller et sted', navH: 'Hvor vil du hen?', navFrom: 'Fra', navTo: 'Til', navHere: 'Her, hvor jeg er nu', navEx: 'fx Tunøvej 5, stationen eller Netto', navSwap: 'Byt om på fra og til', navGo: 'Jeg kører selv', navAuto: '▶ Lad cyklen køre', navClose: 'Luk', navNone: 'Adressen eller stedet findes ikke på kortet.', navNo: 'Der er ingen vej dertil for cyklen.', navPick: 'Vælg på listen.', navNeed: 'Skriv, hvor du vil hen.', navSame: 'Fra og til er samme sted.', navNear: 'nærmeste nummer', navOwn: 'Nu styrer du selv – følg den blå linje.', navRide: 'Cyklen kører selv. En styretast giver dig styret tilbage.', navSteer: '■ Styr selv', navEnd: 'Afslut rute', navClosest: a => `Cyklen kan ikke selv komme tættere på ${a}. Følg linjen det sidste stykke.`,
    navAt: (a, s) => `Du er fremme: ${a} ligger ${s > 0 ? 'på højre side' : s < 0 ? 'på venstre side' : 'her'}.`, navFar: (a, d) => `Vejen på kortet slutter her. ${a} ligger ca. ${d} herfra.`, navLeft: (d, m) => `${d} · ca. ${m} min`, navIn: d => `Om ${d}`, navGoal: 'er du fremme', navBack: 'Vend om', navTurn: (t, n) => (t.rb ? 'i rundkørslen ' : '') + ({ L: 'til venstre', R: 'til højre', l: 'skråt til venstre', r: 'skråt til højre', s: 'ligeud' })[t.d] + (n ? ' ad ' + n : ''), mapTitle: 'M: stort/lille kort',
    pad: ['Træd', 'Venstre', 'Brems', 'Højre'],
    keys: '<kbd>↑</kbd> træd · <kbd>↓</kbd> brems/bak · <kbd>←</kbd><kbd>→</kbd> styr · <kbd>C</kbd> kamera · <kbd>M</kbd> kort · <kbd>R</kbd> til nærmeste vej · <kbd>P</kbd> demo · <kbd>G</kbd> rute · <kbd>B</kbd> budservice · musehjul zoom · træk med musen for at se dig omkring',
    h: 'Rundt i Nykøbing F. på ladcykel',
    p: 'Start på Torvet og cykl ud i hele Nykøbing F. – villavejene, havnen, broen over Guldborgsund og ud til bygrænsen. Tryk M for et større kort. Vælg vejr øverst: regn, solskin, sommer eller vinter. I regnvejr spejler husene og himlen sig i vandpytterne. Butikkernes navne står på skilte over vinduerne og øverst til venstre, når du er tæt på.',
    rows: [['<kbd>↑</kbd> / <kbd>W</kbd>', 'træd i pedalerne'], ['<kbd>↓</kbd> / <kbd>S</kbd>', 'brems og bak'], ['<kbd>←</kbd> <kbd>→</kbd> / <kbd>A</kbd> <kbd>D</kbd>', 'styr'], ['musehjul', 'zoom ind og ud – helt ud til fugleperspektiv'], ['træk med musen', 'se dig omkring (dobbeltklik nulstiller)'],
      ['<kbd>C</kbd>', 'skift mellem at se cyklen udefra og fra sadlen'], ['<kbd>1</kbd>–<kbd>4</kbd>', 'vejr: regn, solskin, sommer, vinter'], ['<kbd>M</kbd>', 'stort eller lille kort'], ['<kbd>R</kbd>', 'sidder du fast: flyt til nærmeste vej'], ['<kbd>P</kbd>', 'demo: cyklen kører selv rundt i byen'], ['<kbd>G</kbd>', 'rute: kør til en adresse eller et sted, fx stationen'], ['<kbd>B</kbd>', 'budservice: spil, hvor du henter og bringer varer'], ['<kbd>+</kbd> / <kbd>−</kbd>', 'hurtigere eller langsommere, når cyklen kører selv'], ['<kbd>K</kbd>', 'vis eller skjul koordinater til fejlmelding (Shift+klik udpeger et sted)'], ['<kbd>mellemrum</kbd>', 'fodgængerne går til side']],
    go: 'Tryk på en piletast for at køre.' },
  en: { html: 'en', wx: 'Weather', regn: 'Rain', sol: 'Sunshine', sommer: 'Summer', vinter: 'Winter', sndOn: '🔊 Sound on', sndOff: '🔇 Sound off', sndTitle: 'Turn sound on or off (L)', tOn: 'Sound on', tOff: 'Sound off',
    compass: ['N', 'E', 'S', 'W'], compassTitle: 'Compass: N shows where north is', langBtn: 'Dansk', langTitle: 'Skift sprog til dansk', langCode: 'da', unit: 'km/h', near: 'Right here: ', copyBtn: 'Copy', copied: 'Copied – paste it into your message', posT: 'Position', aimT: 'Marked', coHelp: 'Shift+click: mark a spot · K: hide/show', roof: 'Kvickly rooftop car park', bridge: 'Højbroen', edge: 'The map ends here – turn around.', back: 'Back on the road', stuck: 'Stuck? Press R to go to the nearest road.', stuckT: 'Stuck? Tap ↺ to go to the nearest road.', padR: 'To the nearest road', demoOn: '▶ Demo', demoOff: '■ Stop demo', demoTitle: 'Demo: the bike rides around town by itself (P)', demoGo: 'Demo: the bike rides by itself. Press P or “Stop demo” to stop.', demoEnd: 'The demo has stopped – you are in control.', demoI: '▶ Watch the demo – the bike rides by itself', spd: 'Speed', spdTitle: k => `The bike rides by itself at ${k} times normal speed (+ and −)`, navBtn: '⚑ Route', navTitle: 'Route: ride to an address or a place (G)', navI: '⚑ Ride to an address or a place', navH: 'Where do you want to go?', navFrom: 'From', navTo: 'To', navHere: 'Where I am now', navEx: 'e.g. Tunøvej 5, station or Netto', navSwap: 'Swap from and to', navGo: 'I ride myself', navAuto: '▶ Let the bike ride', navClose: 'Close', navNone: 'That address or place is not on the map.', navNo: 'There is no way there for the bike.', navPick: 'Choose from the list.', navNeed: 'Type where you want to go.', navSame: 'From and to are the same place.', navNear: 'nearest number', navOwn: 'You are in control – follow the blue line.', navRide: 'The bike rides by itself. Any steering key gives you control.', navSteer: '■ Steer myself', navEnd: 'End route', navClosest: a => `The bike cannot get closer to ${a} by itself. Follow the line for the last bit.`,
    navAt: (a, s) => `You have arrived: ${a} is ${s > 0 ? 'on the right' : s < 0 ? 'on the left' : 'here'}.`, navFar: (a, d) => `The road on the map ends here. ${a} is about ${d} away.`, navLeft: (d, m) => `${d} · about ${m} min`, navIn: d => `In ${d}`, navGoal: 'you are there', navBack: 'Turn around', navTurn: (t, n) => (t.rb ? 'at the roundabout ' : '') + ({ L: 'turn left', R: 'turn right', l: 'bear left', r: 'bear right', s: 'straight on' })[t.d] + (n ? (t.d === 's' ? ' along ' : ' into ') + n : ''), mapTitle: 'M: large/small map',
    pad: ['Pedal', 'Left', 'Brake', 'Right'],
    keys: '<kbd>↑</kbd> pedal · <kbd>↓</kbd> brake/reverse · <kbd>←</kbd><kbd>→</kbd> steer · <kbd>C</kbd> camera · <kbd>M</kbd> map · <kbd>R</kbd> to nearest road · <kbd>P</kbd> demo · <kbd>G</kbd> route · <kbd>B</kbd> courier · mouse wheel zoom · drag with the mouse to look around',
    h: 'Around Nykøbing F. on a cargo bike',
    p: 'Start at Torvet, the town square, and ride out into all of Nykøbing F. – the residential streets, the harbour, the bridge across Guldborgsund and out to the edge of town. Press M for a larger map. Choose the weather at the top: rain, sunshine, summer or winter. In the rain the houses and the sky are mirrored in the puddles. Shop names are on the signs above the windows, and at the top left when you are close.',
    rows: [['<kbd>↑</kbd> / <kbd>W</kbd>', 'pedal'], ['<kbd>↓</kbd> / <kbd>S</kbd>', 'brake and reverse'], ['<kbd>←</kbd> <kbd>→</kbd> / <kbd>A</kbd> <kbd>D</kbd>', 'steer'], ['mouse wheel', 'zoom in and out – all the way to a bird\'s-eye view'], ['drag with the mouse', 'look around (double-click resets)'],
      ['<kbd>C</kbd>', 'switch between seeing the bike from outside and from the saddle'], ['<kbd>1</kbd>–<kbd>4</kbd>', 'weather: rain, sunshine, summer, winter'], ['<kbd>M</kbd>', 'large or small map'], ['<kbd>R</kbd>', 'stuck? move to the nearest road'], ['<kbd>P</kbd>', 'demo: the bike rides around by itself'], ['<kbd>G</kbd>', 'route: ride to an address or a place, such as the station'], ['<kbd>B</kbd>', 'courier: a game where you fetch and deliver goods'], ['<kbd>+</kbd> / <kbd>−</kbd>', 'faster or slower when the bike rides by itself'], ['<kbd>K</kbd>', 'show or hide coordinates for reporting errors (Shift+click marks a spot)'], ['<kbd>space</kbd>', 'pedestrians step aside']],
    go: 'Press an arrow key to ride.' } };
let LANG = 'da', curW = 'sol'; try { if (localStorage.getItem('rundtur-sprog') === 'en') LANG = 'en'; } catch (e) { }
const tr = k => I18N[LANG][k];
function applyLang() {
  const L = I18N[LANG]; document.documentElement.lang = L.html; $('wxl').textContent = L.wx; $('wx').setAttribute('aria-label', L.wx);
  document.querySelectorAll('#wx button[data-w]').forEach(b => { b.textContent = L[b.dataset.w]; }); $('wlabel').textContent = L[curW];
  const lb = $('lang'); lb.textContent = L.langBtn; lb.title = L.langTitle; lb.lang = L.langCode; $('snd').title = L.sndTitle; SND.label();
  $('unit').textContent = L.unit; $('co_c').textContent = L.copyBtn; $('co_h').textContent = L.coHelp; $('keys').innerHTML = L.keys; $('map').title = L.mapTitle; document.querySelectorAll('#pad button[data-k]').forEach((b, i) => b.setAttribute('aria-label', L.pad[i])); $('back').setAttribute('aria-label', L.padR);
  $('i_h').textContent = L.h; $('i_p').textContent = L.p; $('i_t').innerHTML = L.rows.map(r => `<tr><td>${r[0]}</td><td>${r[1]}</td></tr>`).join(''); $('i_go').textContent = L.go; $('i_demo').textContent = L.demoI; $('i_demo').hidden = false; $('demo').textContent = st.demo ? L.demoOff : L.demoOn; $('demo').title = L.demoTitle;
  $('nav').textContent = L.navBtn; $('nav').title = L.navTitle; $('i_nav').textContent = L.navI; $('i_nav').hidden = false; document.querySelectorAll('[data-t]').forEach(e => { e.textContent = L[e.dataset.t]; }); $('n_from').placeholder = L.navHere; $('n_to').placeholder = L.navEx; for (const [i, k] of [['n_swap', 'navSwap'], ['n_x', 'navClose'], ['v_x', 'navEnd']]) { $(i).title = L[k]; $(i).setAttribute('aria-label', L[k]); }
}
$('lang').addEventListener('click', e => { LANG = LANG === 'da' ? 'en' : 'da'; try { localStorage.setItem('rundtur-sprog', LANG); } catch (err) { } applyLang(); DEMO.label(); NAV.show(); e.currentTarget.blur(); });
const WEATHER = {
  regn:    { label: 'Regn', el: 38, az: 200, sunI: 0.16, sunC: [.8, .88, 1], hemi: 1.25, hemiSky: [.56, .65, .78], zen: [.115, .145, .19], hor: [.27, .315, .37], cloudT: 0.02, cDark: [.09, .11, .14], cLit: [.34, .38, .44], glow: 0, fog: [25, 420], pud: 0.515, wet: 1, snow: 0, rain: 1, emit: 2.0, exp: 1.65, env: .95, leaf: [.035, .08, .022], bare: 0, lamp: 9, roof: 0, lit: .42, bloom: .10, con: .22 },
  sol:     { label: 'Solskin', el: 31, az: 228, sunI: 5.4, sunC: [1, .87, .69], hemi: 1.15, hemiSky: [.95, .93, .94], zen: [.065, .18, .46], hor: [.50, .62, .77], cloudT: 0.55, cDark: [.42, .45, .52], cLit: [1.25, 1.12, .98], glow: 1, fog: [160, 1300], pud: 9, wet: 0, snow: 0, rain: 0, emit: 0.7, exp: 1.12, env: .7, leaf: [.045, .10, .025], bare: 0, lamp: 1.6, roof: 0, lit: .05, bloom: .04, con: .20 },
  sommer:  { label: 'Sommer', el: 52, az: 190, sunI: 4.8, sunC: [1, .96, .88], hemi: 1.35, hemiSky: [.90, .94, 1], zen: [.10, .27, .66], hor: [.60, .74, .88], cloudT: 0.60, cDark: [.55, .58, .64], cLit: [1.2, 1.2, 1.18], glow: 1, fog: [250, 1600], pud: 9, wet: 0, snow: 0, rain: 0, emit: 0.35, exp: 1.02, env: .75, leaf: [.07, .17, .03], bare: 0, lamp: 0.2, roof: 0, lit: 0, bloom: .03, con: .18 },
  vinter:  { label: 'Vinter', el: 11, az: 205, sunI: 2.0, sunC: [1, .80, .62], hemi: 1.3, hemiSky: [.80, .86, .96], zen: [.30, .42, .60], hor: [.80, .78, .76], cloudT: 0.44, cDark: [.45, .47, .52], cLit: [1.1, 1.0, .92], glow: 0.8, fog: [60, 550], pud: 9, wet: 0, snow: 1, rain: 0, emit: 2.0, exp: 0.9, leaf: [.05, .04, .035], bare: 1, lamp: 5, roof: 0.88, lit: .35, bloom: .07, con: .16 },
};
// light from the whole sky: also what paint, glass and metal reflect. Computed once each time the weather changes
const pmrem = new THREE.PMREMGenerator(renderer), envScene = new THREE.Scene(); let envRT = null; envScene.add(new THREE.Mesh(new THREE.SphereGeometry(50, 48, 24), sky.material));
function skyLight(w) { const g = SKY.sunGlow.value; SKY.sunGlow.value = g * .25; const z = SKY.zen.value.clone(), l = z.r * .3 + z.g * .5 + z.b * .2; SKY.zen.value.lerp(new THREE.Color().setRGB(l, l, l), .5); const n = pmrem.fromScene(envScene, .01, .1, 100); SKY.sunGlow.value = g; SKY.zen.value.copy(z); if (envRT) envRT.dispose(); envRT = n; scene.environment = n.texture; scene.environmentIntensity = w.env || 1; }
let weather = 'sol';
function setWeather(k) {
  const w = WEATHER[k]; if (!w) return; if (!TEST && weather !== k) { pixMax = 2; pixR = sharp(); renderer.setPixelRatio(pixR); }   // rain is slower to draw; let pace() judge each weather afresh
  weather = k;
  const el = w.el * Math.PI / 180, az = w.az * Math.PI / 180; sunDir.set(Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el));
  sun.intensity = w.sunI; sun.color.setRGB(...w.sunC); hemi.intensity = w.hemi * .45; hemi.color.setRGB(...w.hemiSky);
  SKY.zen.value.setRGB(...w.zen); HORIZON.setRGB(...w.hor); SKY.cloudT.value = w.cloudT; SKY.cloudDark.value.setRGB(...w.cDark); SKY.cloudLit.value.setRGB(...w.cLit); SKY.sunGlow.value = w.glow;
  scene.fog.color.copy(HORIZON); scene.fog.near = w.fog[0]; scene.fog.far = w.fog[1];
  WX.pud.value = w.pud; WX.wet.value = w.wet; WX.snow.value = w.snow; WX.rain.value = w.rain; WX.emit.value = w.emit; WX.lit.value = w.lit; post.U.bloom.value = w.bloom; post.U.con.value = w.con;
  renderer.toneMappingExposure = w.exp; TREES.leafM.color.setRGB(...w.leaf).multiplyScalar(1.75); TREES.farM.color.copy(TREES.leafM.color); TREES.season(w.bare); glowU.value.copy(sun.color).multiplyScalar(w.sunI); window.__lamp.emissiveIntensity = w.lamp; uRoof.value = w.roof; skyLight(w);
  rainFx.visible = k === 'regn'; snowFx.visible = k === 'vinter'; if (typeof PED !== 'undefined') { PED.umb.visible = k === 'regn'; PED.dress(k); }
  document.querySelectorAll('#wx button[data-w]').forEach(b => b.classList.toggle('on', b.dataset.w === k)); curW = k; $('wlabel').textContent = tr(k);
}
document.querySelectorAll('#wx button[data-w]').forEach(b => b.addEventListener('click', () => { setWeather(b.dataset.w); b.blur(); }));

// ---------------------------------------------------------------- collision map (0.5 m cells)
const CELL = 0.5, CN = Math.round(S.size / CELL);
const occ = (() => {
  const c = document.createElement('canvas'); c.width = c.height = CN; const x = c.getContext('2d', { willReadFrequently: true });
  x.fillStyle = '#000'; x.fillRect(0, 0, CN, CN); x.fillStyle = '#fff';
  const P = (p) => [(p[0] + S.size / 2) / CELL, (S.size / 2 - p[1]) / CELL];
  S.rings.forEach(r => { x.beginPath(); r.forEach((p, i) => { const q = P(p); i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1]); }); x.closePath(); x.fill(); });
  S.trees.forEach(t => { const q = P(t.xy); x.beginPath(); x.arc(q[0], q[1], 0.9, 0, 7); x.fill(); });
  if (S.fountainC) { const q = P(S.fountainC); x.beginPath(); x.arc(q[0], q[1], S.fountainC[2] / CELL + 0.6, 0, 7); x.fill(); }
  const d = x.getImageData(0, 0, CN, CN).data, o = new Uint8Array(CN * CN); for (let i = 0; i < o.length; i++) o[i] = d[i * 4] > 100 ? 1 : 0; return o;
})();
const blocked = (x, y) => { const i = Math.floor((x + S.size / 2) / CELL), j = Math.floor((S.size / 2 - y) / CELL); return (i >= 0 && j >= 0 && i < CN && j < CN && occ[j * CN + i] === 1) || TOWN.blocked(x, y); };
const LIMIT = 222;

// ---------------------------------------------------------------- human figure parts (shared by the cyclist and the pedestrians)
const HG = (() => { const sc = (g, x, y, z) => { g.scale(x, y, z); return g; };
  const foot = new THREE.BoxGeometry(0.09, 0.07, 0.25); foot.translate(0, 0, -0.05);
  const hair = sc(new THREE.SphereGeometry(0.113, 14, 8, 0, Math.PI * 2, 0, 1.85), 0.93, 1.1, 1.03); hair.rotateX(0.35);
  return { torso: sc(new THREE.CapsuleGeometry(0.15, 0.30, 4, 12), 1.2, 1, 0.76), pelvis: sc(new THREE.SphereGeometry(0.15, 12, 8), 1.12, 0.78, 0.82), neck: new THREE.CylinderGeometry(0.045, 0.052, 0.11, 8),
    head: sc(new THREE.SphereGeometry(0.105, 16, 12), 0.9, 1.1, 0.98), hair, nose: sc(new THREE.SphereGeometry(0.018, 6, 5), 1, 1.3, 1.2),
    thigh: new THREE.CapsuleGeometry(0.07, 0.30, 3, 8), shin: new THREE.CapsuleGeometry(0.052, 0.31, 3, 8), foot,
    uarm: new THREE.CapsuleGeometry(0.048, 0.20, 3, 8), farm: new THREE.CapsuleGeometry(0.038, 0.19, 3, 8), hand: sc(new THREE.SphereGeometry(0.043, 8, 6), 0.8, 1.2, 1),
    skirt: new THREE.CylinderGeometry(0.175, 0.26, 0.50, 12, 1, true), pack: new THREE.BoxGeometry(0.27, 0.34, 0.13) }; })();
const UP = new THREE.Vector3(0, 1, 0);
function ik2(R, T, l1, l2, hint, out) {                     // two-bone IK: returns the middle joint
  const dir = T.clone().sub(R), dist = dir.length(); dir.normalize(); const d = Math.min(dist, l1 + l2 - 0.002);
  const a = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))), perp = hint.clone().addScaledVector(dir, -hint.dot(dir)).normalize();
  return out.copy(R).addScaledVector(dir, l1 * Math.cos(a)).addScaledVector(perp, l1 * Math.sin(a));
}

// ---------------------------------------------------------------- the cargo bike (ladcykel) – forward is local -Z
const bike = new THREE.Group(); scene.add(bike);
const wheels = [], rider = new THREE.Group(), front = new THREE.Group();
{
  const M = (c, r = 0.6, m = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
  const wood = M(lin(0.42, 0.24, 0.10), 0.7), steel = M(lin(0.02, 0.10, 0.09), 0.35, 0.3), black = M(lin(0.015, 0.015, 0.015), 0.7), chrome = M(lin(0.6, 0.6, 0.62), 0.25, 0.9);
  const add = (parent, geo, mat, x, y, z, rx = 0, ry = 0, rz = 0) => { const o = new THREE.Mesh(geo, mat); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.castShadow = true; parent.add(o); return o; };
  const box = (w, h, d) => new THREE.BoxGeometry(w, h, d), cyl = (r, l, n = 10) => new THREE.CylinderGeometry(r, r, l, n);
  function wheel(parent, r, x, z) {
    const g = new THREE.Group(); g.position.set(x, r, z); parent.add(g);
    add(g, new THREE.TorusGeometry(r - 0.025, 0.028, 8, 28), black, 0, 0, 0, 0, Math.PI / 2, 0);
    for (let i = 0; i < 6; i++) add(g, cyl(0.006, 2 * r - 0.06, 4), chrome, 0, 0, 0, i * Math.PI / 6, 0, 0);
    add(g, cyl(0.03, 0.08), chrome, 0, 0, 0, 0, 0, Math.PI / 2);
    wheels.push({ g, r }); return g;
  }
  // front assembly: box + two wheels (pivots a little when steering)
  front.position.set(0, 0, -0.55); bike.add(front);
  const BZ = -0.42;
  add(front, box(0.66, 0.03, 0.92), wood, 0, 0.36, BZ);
  add(front, box(0.03, 0.42, 0.92), wood, -0.33, 0.57, BZ); add(front, box(0.03, 0.42, 0.92), wood, 0.33, 0.57, BZ);
  add(front, box(0.66, 0.42, 0.03), wood, 0, 0.57, BZ - 0.46); add(front, box(0.66, 0.42, 0.03), wood, 0, 0.57, BZ + 0.46);
  add(front, box(0.5, 0.05, 0.22), M(lin(0.5, 0.06, 0.05), 0.8), 0, 0.48, BZ + 0.28);
  // "Neuphlo.com" on both sides of the cargo box and on the rider's back
  { const label = (panel) => { const c = document.createElement('canvas'); c.width = 1024; c.height = 256; const x = c.getContext('2d');
      if (panel) { x.fillStyle = '#10222e'; x.beginPath(); x.roundRect(8, 8, 1008, 240, 36); x.fill(); }
      x.fillStyle = '#ffffff'; x.font = '700 150px "Helvetica Neue",Helvetica,Arial,sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('Neuphlo.com', 512, 134, 940);
      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; return new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.7, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }); };
    const side = label(true); for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(0.84, 0.21), side); p.position.set(s * 0.347, 0.585, BZ); p.rotation.y = s * Math.PI / 2; front.add(p); }
    const back = new THREE.Mesh(new THREE.PlaneGeometry(0.38, 0.095), label(false)); back.position.set(0, 1.235 + 0.125, 0.085 + 0.125); back.rotation.x = -Math.PI / 4; bike.add(back); bike.userData.backLabel = back; }       // little bench in the box
  add(front, cyl(0.016, 0.98), steel, 0, 0.26, BZ, 0, 0, Math.PI / 2);                       // axle
  wheel(front, 0.25, -0.46, BZ); wheel(front, 0.25, 0.46, BZ);
  add(front, cyl(0.014, 0.62), chrome, 0, 0.98, BZ + 0.52, 0, 0, Math.PI / 2);                // handlebar across the box
  add(front, cyl(0.014, 0.24), steel, -0.2, 0.88, BZ + 0.5); add(front, cyl(0.014, 0.24), steel, 0.2, 0.88, BZ + 0.5);
  add(front, cyl(0.02, 0.1), black, -0.31, 0.98, BZ + 0.52, 0, 0, Math.PI / 2); add(front, cyl(0.02, 0.1), black, 0.31, 0.98, BZ + 0.52, 0, 0, Math.PI / 2);
  // rear frame
  wheel(bike, 0.33, 0, 0.72);
  const tube = (ax, ay, az, bx, by, bz, r = 0.02, mat = steel) => { const a = new THREE.Vector3(ax, ay, az), b = new THREE.Vector3(bx, by, bz), o = add(bike, cyl(r, a.distanceTo(b)), mat, 0, 0, 0); o.position.copy(a).add(b).multiplyScalar(0.5); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); return o; };
  tube(0, 0.34, -0.5, 0, 0.30, 0.18, 0.026); tube(0, 0.30, 0.18, 0, 0.33, 0.72); tube(0, 0.30, 0.18, 0, 0.93, 0.30, 0.022); tube(0, 0.86, 0.29, 0, 0.33, 0.72, 0.014); tube(0, 0.75, 0.27, 0, 0.42, -0.5, 0.018);
  add(bike, box(0.17, 0.05, 0.26), black, 0, 0.96, 0.32);                                    // saddle
  add(bike, cyl(0.09, 0.012, 16), chrome, 0.05, 0.30, 0.18, 0, 0, Math.PI / 2);                // chainring
  // pedals + cranks (animated in RIDER.update)
  bike.userData.pedals = [-1, 1].map(s => ({ s, ped: add(bike, box(0.10, 0.025, 0.07), black, 0, 0, 0), crank: add(bike, cyl(0.012, 0.17, 6), chrome, 0, 0, 0) }));
  bike.add(rider);
}

// ---------------------------------------------------------------- the cyclist: articulated figure that actually pedals and holds the handlebar
const RIDER = (() => {
  const M = (r, g, b, ro = 0.85) => new THREE.MeshStandardMaterial({ color: lin(r, g, b), roughness: ro });
  const jacket = M(0.62, 0.36, 0.05), jeans = M(0.05, 0.08, 0.17), skin = M(0.56, 0.38, 0.28, 0.7), shoe = M(0.03, 0.03, 0.03, 0.6), helm = M(0.55, 0.07, 0.05, 0.4), hairM = M(0.10, 0.06, 0.03);
  const mk = (g, mat) => { const o = new THREE.Mesh(g, mat); o.castShadow = true; rider.add(o); return o; };
  const P = { torso: mk(HG.torso, jacket), pelvis: mk(HG.pelvis, jeans), neck: mk(HG.neck, skin), head: mk(HG.head, skin), hair: mk(HG.hair, hairM), nose: mk(HG.nose, skin),
    helmet: mk(new THREE.SphereGeometry(0.128, 18, 10, 0, Math.PI * 2, 0, 1.5), helm), pack: mk(HG.pack, M(0.08, 0.10, 0.14)) }; P.hair.visible = false; P.pack.scale.set(0.85, 0.85, 0.85); P.helmet.scale.set(0.98, 1.0, 1.12);
  for (const s of ['L', 'R']) { P['thigh' + s] = mk(HG.thigh, jeans); P['shin' + s] = mk(HG.shin, jeans); P['foot' + s] = mk(HG.foot, shoe); P['uarm' + s] = mk(HG.uarm, jacket); P['farm' + s] = mk(HG.farm, jacket); P['hand' + s] = mk(HG.hand, skin); }
  const seg = (o, A, B) => { o.position.copy(A).add(B).multiplyScalar(0.5); o.quaternion.setFromUnitVectors(UP, V.copy(B).sub(A).normalize()); };
  const V = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3(), J = new THREE.Vector3(), T = new THREE.Vector3(), kneeHint = new THREE.Vector3(0, 0.45, -1), elbHint = new THREE.Vector3();
  // realistic rigged cyclist (generated 3D person): bones are aimed at the same saddle / pedal / handlebar targets
  const SKR = { ready: false };
  (async () => {
    const src = D.rider || (D.people && D.people[0]); if (!src) return;
    const key = n => n.replace(/mixamorig/i, '').replace(/[^a-z0-9]/gi, '').toLowerCase();
    const g = await new Promise(async (res, rej) => new GLTFLoader().parse(await (await fetch(src.glb)).arrayBuffer(), '', res, rej));
    g.scene.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(g.scene), k = 1.76 / (bb.max.y - bb.min.y), bones = {};
    g.scene.traverse(o => { if (o.isBone) bones[key(o.name)] = o; if (o.isMesh) { o.castShadow = true; o.frustumCulled = false; if (o.material) { o.material.metalness = 0; o.material.roughness = Math.max(0.6, o.material.roughness || 0.8); } } });
    const holder = new THREE.Group(); g.scene.scale.setScalar(k); g.scene.rotation.y = Math.PI; holder.add(g.scene); bike.add(holder); bike.updateMatrixWorld(true);
    const hw = bones.hips.getWorldPosition(new THREE.Vector3()); bike.worldToLocal(hw); holder.position.set(-hw.x, 1.02 - hw.y, 0.30 - hw.z);   // sit the hips on the saddle
    bike.updateMatrixWorld(true);
    const rest = new Map(Object.values(bones).map(b => [b, b.quaternion.clone()])), len = (a, b) => bones[a].getWorldPosition(new THREE.Vector3()).distanceTo(bones[b].getWorldPosition(new THREE.Vector3()));
    Object.assign(SKR, { ready: true, holder, bones, rest, lu: len('leftarm', 'leftforearm'), lf: len('leftforearm', 'lefthand'), l1: len('leftupleg', 'leftleg'), l2: len('leftleg', 'leftfoot') });
    for (const o of Object.values(P)) o.visible = false;
  })().catch(e => console.error('rider', e));
  const qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), va = new THREE.Vector3(), vb = new THREE.Vector3(), vj = new THREE.Vector3();
  function aim(bone, child, dirW) {                      // turn `bone` so that it points along dirW (world), starting from its rest orientation
    const pw = bone.parent.getWorldQuaternion(qa).clone(), wb = pw.clone().multiply(SKR.rest.get(bone)), cur = va.copy(child.position).normalize().applyQuaternion(wb);
    qb.setFromUnitVectors(cur, dirW); bone.quaternion.copy(pw.invert()).multiply(qb.multiply(wb));
  }
  function poseSkinned(lean, pedals, hands) {
    const b = SKR.bones, toW = v => v.clone().applyMatrix4(bike.matrixWorld), dW = (x, y, z) => new THREE.Vector3(x, y, z).transformDirection(bike.matrixWorld);
    bike.updateMatrixWorld(true); for (const [bn, q0] of SKR.rest) bn.quaternion.copy(q0);
    const sp = dW(0, 0.37, -0.37 - lean); aim(b.spine, b.spine1, sp); aim(b.spine1, b.spine2, sp); aim(b.spine2, b.neck, dW(0, 0.6, -0.3)); aim(b.neck, b.head, dW(0, 1, -0.3)); if (b.headtopend) aim(b.head, b.headtopend, dW(0, 1, -0.12));
    for (const [s, n] of [[-1, 'left'], [1, 'right']]) {
      const i = s < 0 ? 0 : 1, S = b[n + 'arm'].getWorldPosition(new THREE.Vector3()), hw = toW(hands[i]);
      ik2(S, hw, SKR.lu, SKR.lf, dW(s * 0.6, -1, 0.4), vj); aim(b[n + 'arm'], b[n + 'forearm'], vb.copy(vj).sub(S).normalize()); aim(b[n + 'forearm'], b[n + 'hand'], vb.copy(hw).sub(vj).normalize());
      const Hj = b[n + 'upleg'].getWorldPosition(new THREE.Vector3()), aw = toW(pedals[i]);
      ik2(Hj, aw, SKR.l1, SKR.l2, dW(s * 0.12, 0.45, -1), vj); aim(b[n + 'upleg'], b[n + 'leg'], vb.copy(vj).sub(Hj).normalize()); aim(b[n + 'leg'], b[n + 'foot'], vb.copy(aw).sub(vj).normalize());
      if (b[n + 'toebase']) aim(b[n + 'foot'], b[n + 'toebase'], dW(0, -0.42, -1));
    }
  }
  let psi = 0;
  function update(dt) {
    const pedT = [], handT = [];
    if ((keys.f || st.pedal) && st.v > 0.05) psi += dt * st.v * 1.35; else if (st.v < -0.05) psi -= dt * 0.8;
    const lean = Math.min(1, Math.max(0, st.v) / 7) * 0.05, hip = A.set(0, 1.0, 0.30).clone(), chest = B.set(0, 1.37, -0.07 - lean).clone();
    seg(P.torso, hip.clone().setY(1.03), chest.clone().setY(1.40)); P.pelvis.position.copy(hip);
    const nk = chest.clone().add(V.set(0, 0.11, -0.03)); P.neck.position.copy(nk); P.neck.quaternion.setFromUnitVectors(UP, V.set(0, 1, -0.25).normalize());
    const hd = nk.clone().add(V.set(0, 0.13, -0.035)); P.head.position.copy(hd); P.hair.position.copy(hd).add(V.set(0, 0.012, 0.012)); P.nose.position.copy(hd).add(V.set(0, -0.01, -0.105));
    P.helmet.position.copy(hd).add(V.set(0, 0.022, 0.005)); P.helmet.rotation.x = -0.12; P.pack.position.copy(hip).lerp(chest, 0.62).add(V.set(0, 0.03, 0.17)); P.pack.rotation.x = -0.28;
    const fa = -st.steer * 0.6, cf = Math.cos(fa), sf = Math.sin(fa);
    for (const [s, n] of [[-1, 'L'], [1, 'R']]) {
      // legs follow the pedals
      const ang = psi + (s > 0 ? Math.PI : 0), ped = new THREE.Vector3(s * 0.13, 0.30 + 0.165 * Math.sin(ang), 0.18 + 0.165 * Math.cos(ang));
      const pd = bike.userData.pedals[s < 0 ? 0 : 1]; pd.ped.position.copy(ped); seg(pd.crank, V.set(s * 0.07, 0.30, 0.18).clone(), ped.clone().setX(s * 0.07));
      const H = new THREE.Vector3(s * 0.09, 0.97, 0.30), ank = ped.clone().add(V.set(-s * 0.02, 0.10, 0.03)); pedT.push(ank.clone());
      ik2(H, ank, 0.44, 0.41, kneeHint, J); seg(P['thigh' + n], H, J); seg(P['shin' + n], J, ank); P['foot' + n].position.copy(ped).add(V.set(0, 0.045, 0.0));
      // hands on the handlebar (which turns with the front box)
      const hx = s * 0.29, hz = 0.10, hand = new THREE.Vector3(hx * cf + hz * sf, 1.0, -hx * sf + hz * cf - 0.55), S = chest.clone().add(V.set(s * 0.2, 0.0, 0.02));
      ik2(S, hand, 0.29, 0.26, elbHint.set(s * 0.5, -1, 0.5), J); seg(P['uarm' + n], S, J); seg(P['farm' + n], J, hand); P['hand' + n].position.copy(hand); handT.push(hand.clone().add(V.set(0, 0.03, 0.02)));
    }
    if (SKR.ready) poseSkinned(lean, pedT, handT);
  }
  return { update, SKR };
})();

// ---------------------------------------------------------------- state & controls
const st = { z: 0, pit: 0, x: 12, y: -14, th: -0.6, v: 0, steer: 0, cam: 0, camTh: -0.6, t: 0, dist: 0 };
(function findFree() { for (let r = 0; r < 30; r += 1) for (let a = 0; a < 6.3; a += 0.4) { const x = st.x + r * Math.cos(a), y = st.y + r * Math.sin(a); if (!blocked(x, y) && !blocked(x + 1, y) && !blocked(x - 1, y) && !blocked(x, y + 1) && !blocked(x, y - 1)) { st.x = x; st.y = y; return; } } })();
const orb = { yaw: 0, pitch: 0.34, dist: 5.0, idle: 9, fpPitch: -0.06 };
const keys = {};
const KM = { ArrowUp: 'f', KeyW: 'f', ArrowDown: 'b', KeyS: 'b', ArrowLeft: 'l', KeyA: 'l', ArrowRight: 'r', KeyD: 'r' };
addEventListener('keydown', e => { if (KM[e.code]) { DEMO.set(false); keys[KM[e.code]] = 1; e.preventDefault(); hideIntro(); } if ((e.code === 'KeyP' && !e.metaKey && !e.ctrlKey && !e.altKey && !e.repeat)) { DEMO.toggle(); } if (e.code === 'Escape') DEMO.set(false); if (DEMO.on && !e.metaKey && !e.ctrlKey && !e.altKey && (e.key === '+' || e.key === '-')) DEMO.faster(e.key === '+' ? 1 : -1); if (e.code === 'KeyG' && !e.metaKey && !e.ctrlKey && !e.altKey && !e.repeat) { e.preventDefault(); NAV.open(); } SND.init(); if (SOUND && e.code === 'KeyL') SND.toggle(); if (e.code === 'KeyC') { orb.dist = orb.dist < 1.3 ? 5.0 : 0.8; orb.yaw = 0; } const wk = { Digit1: 'regn', Digit2: 'sol', Digit3: 'sommer', Digit4: 'vinter' }[e.code]; if (wk) setWeather(wk); if (e.code === 'Space') { bell(); PED.ring(); e.preventDefault(); } if (e.code === 'KeyR' && !e.metaKey && !e.ctrlKey && !e.altKey && !e.repeat) { hideIntro(); if (toRoad() && DEMO.on) DEMO.again(); } if (e.code === 'KeyM') $('map').classList.toggle('big'); });
addEventListener('keyup', e => { if (KM[e.code]) keys[KM[e.code]] = 0; });
addEventListener('blur', () => { for (const k in keys) keys[k] = 0; });
$('back').addEventListener('click', () => { hideIntro(); if (toRoad() && DEMO.on) DEMO.again(); });
document.querySelectorAll('#pad button[data-k]').forEach(b => { const k = b.dataset.k; const on = e => { e.preventDefault(); DEMO.set(false); keys[k] = 1; hideIntro(); }, off = e => { e.preventDefault(); keys[k] = 0; };
  b.addEventListener('pointerdown', on); b.addEventListener('pointerup', off); b.addEventListener('pointerleave', off); b.addEventListener('pointercancel', off); });
{ const el = renderer.domElement; let drag = null; el.style.touchAction = 'none'; el.style.cursor = 'grab';
  el.addEventListener('pointerdown', e => { drag = { x: e.clientX, y: e.clientY }; el.setPointerCapture(e.pointerId); el.style.cursor = 'grabbing'; });
  el.addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.x = e.clientX; drag.y = e.clientY; orb.idle = 0;
    orb.yaw += dx * 0.006; if (orb.dist < 1.3) orb.fpPitch = Math.max(-1.2, Math.min(1.2, orb.fpPitch - dy * 0.004)); else orb.pitch = Math.max(0.03, Math.min(1.52, orb.pitch + dy * 0.005)); });
  const up = () => { drag = null; el.style.cursor = 'grab'; }; el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
  el.addEventListener('dblclick', () => { orb.yaw = 0; });
  addEventListener('wheel', e => { e.preventDefault(); orb.dist = Math.max(0.8, Math.min(140, orb.dist * Math.exp(e.deltaY * 0.0014))); orb.idle = 0; hideIntro(); }, { passive: false }); }
function hideIntro() { $('intro').classList.add('gone'); }
$('intro').addEventListener('click', hideIntro);
// Bicycle bell ("dring-dring"): a thumb-lever bell is a small hammer striking a steel dome many times a second.
// Each strike = a short metallic click + the dome's inharmonic partials ringing out; two bursts of strikes, the last one left to ring.
let actx;
function bell() {
  if (!SOUND || !SND.on) return;
  try {
    actx = actx || new (window.AudioContext || window.webkitAudioContext)(); if (actx.state === 'suspended') actx.resume();
    const t0 = actx.currentTime + 0.02, out = actx.createGain(); out.gain.value = 0.5;
    const hp = actx.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = 900; out.connect(hp).connect(actx.destination);
    // dome partials: [frequency Hz, level, decay s] – slightly detuned pairs give the shimmering beat of a real bell
    const PART = [[2140, 1.0, 1.5], [2153, 0.7, 1.4], [3480, 0.45, 0.9], [4720, 0.55, 0.75], [4741, 0.35, 0.7], [6260, 0.30, 0.45], [8150, 0.22, 0.3], [10400, 0.12, 0.2]];
    const strikes = []; for (const start of [0, 0.42]) for (let k = 0; k < 7; k++) strikes.push(start + k * 0.036 + (Math.random() - 0.5) * 0.004);
    const end = strikes[strikes.length - 1];
    for (const [f, lvl, dec] of PART) {
      const o = actx.createOscillator(), g = actx.createGain(); o.type = 'sine'; o.frequency.value = f * (1 + (Math.random() - 0.5) * 0.002); g.gain.setValueAtTime(0.0001, t0);
      strikes.forEach((s, i) => { const hit = lvl * (0.75 + Math.random() * 0.25) * 0.16, ts = t0 + s;
        g.gain.setValueAtTime(Math.max(0.0001, hit * 0.35), ts); g.gain.linearRampToValueAtTime(hit, ts + 0.002);
        const next = strikes[i + 1]; if (next !== undefined) g.gain.exponentialRampToValueAtTime(Math.max(0.0001, hit * Math.exp(-(next - s) / (dec * 0.22))), t0 + next - 0.001); });
      g.gain.exponentialRampToValueAtTime(0.0001, t0 + end + dec * 1.6); o.connect(g).connect(out); o.start(t0); o.stop(t0 + end + dec * 1.6 + 0.05);
    }
    // hammer clicks
    const len = Math.floor(actx.sampleRate * 0.012), nb = actx.createBuffer(1, len, actx.sampleRate), d = nb.getChannelData(0); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3);
    for (const s of strikes) { const n = actx.createBufferSource(), bp = actx.createBiquadFilter(), g = actx.createGain(); n.buffer = nb; bp.type = 'bandpass'; bp.frequency.value = 5200; bp.Q.value = 1.2; g.gain.value = 0.22; n.connect(bp).connect(g).connect(out); n.start(t0 + s); }
  } catch (e) { }
}
// Bike sound: tyres on the paving, the cargo box rattling, the chain while pedalling, the freewheel ticking while coasting,
// brake rub, wind at speed and tyre hiss on a wet road. Starts on the first key press (browsers require a user gesture).
const SOUND = false;      // sound is switched off entirely; set to true to bring back the bike sounds, the bell and the sound button
const SND = {
  // Bike sound built from the bike's own mechanical noises instead of hiss:
  // freewheel ticking while coasting, the chain purring and the pedal strokes while pedalling, knocks from the cargo box, a soft brake rub.
  on: true, ready: false, fw: 0, rat: 0, cad: 0, VOL: 1.0,
  init() {
    if (this.ready || !SOUND) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)(); if (actx.state === 'suspended') actx.resume();
      const sr = actx.sampleRate, nb = actx.createBuffer(1, sr, sr), d = nb.getChannelData(0); let br = 0; for (let i = 0; i < d.length; i++) { br = (br + 0.02 * (Math.random() * 2 - 1)) / 1.02; d[i] = br * 3.5; }   // deep rumble only, no hiss
      this.nb = nb; this.master = actx.createGain(); this.master.gain.value = this.VOL; this.master.connect(actx.destination);
      // tyres on the paving: a low rumble
      { const s = actx.createBufferSource(), fl = actx.createBiquadFilter(), g = actx.createGain(); s.buffer = nb; s.loop = true; fl.type = 'lowpass'; fl.frequency.value = 140; g.gain.value = 0; s.connect(fl).connect(g).connect(this.master); s.start(); this.rumble = { g, fl }; }
      // chain running over the sprockets: a soft purr whose pitch follows the pedalling
      { const o = actx.createOscillator(), fl = actx.createBiquadFilter(), g = actx.createGain(); o.type = 'sawtooth'; o.frequency.value = 30; fl.type = 'bandpass'; fl.frequency.value = 620; fl.Q.value = 0.9; g.gain.value = 0; o.connect(fl).connect(g).connect(this.master); o.start(); this.chain = { g, o }; }
      // brake blocks rubbing on the rim: a narrow, pitched scrape
      { const s = actx.createBufferSource(), fl = actx.createBiquadFilter(), g = actx.createGain(); s.buffer = nb; s.loop = true; s.playbackRate.value = 6; fl.type = 'bandpass'; fl.frequency.value = 1250; fl.Q.value = 9; g.gain.value = 0; s.connect(fl).connect(g).connect(this.master); s.start(); this.brake = { g }; }
      this.ready = true;
    } catch (e) { }
  },
  // a short ringing tone: f in Hz, decay in seconds
  ping(f, dec, vol, when, type) { const o = actx.createOscillator(), g = actx.createGain(), t = actx.currentTime + (when || 0); o.type = type || 'sine'; o.frequency.setValueAtTime(f, t); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(vol, t + 0.0015); g.gain.exponentialRampToValueAtTime(0.0001, t + dec); o.connect(g).connect(this.master); o.start(t); o.stop(t + dec + 0.02); },
  label() { const b = $('snd'); b.textContent = tr(this.on ? 'sndOn' : 'sndOff'); b.setAttribute('aria-pressed', this.on); b.classList.toggle('off', !this.on); },
  toggle() { this.init(); this.on = !this.on; this.label(); if (this.ready) this.master.gain.setTargetAtTime(this.on ? this.VOL : 0, actx.currentTime, 0.05); toast(tr(this.on ? 'tOn' : 'tOff')); },
  update(dt, pedalling, braking) {
    if (!this.ready || !this.on) return;
    const v = Math.abs(st.v), k = Math.min(1, v / 7.5), t = actx.currentTime, snow = WX.snow.value > 0.3 ? 0.4 : 1, fwd = st.v > 0.3;
    this.rumble.g.gain.setTargetAtTime(0.09 * k * snow, t, 0.1); this.rumble.fl.frequency.setTargetAtTime(90 + 110 * k, t, 0.1);
    const ped = pedalling && st.v > 0.1, cadHz = v * 1.35 / 6.283;                                   // crank revolutions per second
    this.chain.o.frequency.setTargetAtTime(Math.max(8, cadHz * 38), t, 0.05);                         // 38 chainring teeth
    this.chain.g.gain.setTargetAtTime(ped ? 0.07 + 0.06 * k : 0, t, 0.05);
    this.brake.g.gain.setTargetAtTime(braking && st.v > 0.4 ? 0.10 + 0.12 * k : 0, t, 0.04);
    // pedal strokes: a soft push twice per crank revolution
    const c0 = this.cad; this.cad += dt * v * 1.35;
    if (ped && Math.floor(this.cad / Math.PI) !== Math.floor(c0 / Math.PI)) { this.ping(88 + Math.random() * 10, 0.13, 0.20); this.ping(1250 + Math.random() * 300, 0.02, 0.018, 0.012); }
    // freewheel: tick-tick-tick while rolling without pedalling, faster with speed (about 8 ticks per metre)
    if (!pedalling && fwd) { this.fw += st.v * dt * 8; let n = 0; while (this.fw >= 1 && n < 6) { this.fw -= 1; const w = n * dt / Math.max(1, st.v * dt * 8), j = 1 + (Math.random() - 0.5) * 0.04; this.ping(2950 * j, 0.022, 0.075, w); this.ping(5300 * j, 0.012, 0.045, w); this.ping(1480 * j, 0.03, 0.03, w); n++; } if (this.fw > 1) this.fw = 0; } else this.fw = 0.6;
    // the cargo box and mudguards knocking over the setts
    this.rat += v * dt * (0.5 + Math.random() * 0.9);
    if (this.rat >= 1) { this.rat = 0; if (v > 0.8) { const f = 150 + Math.random() * 90; this.ping(f, 0.07, 0.10 * snow * (0.4 + k)); this.ping(f * 2.7, 0.03, 0.03 * snow * (0.4 + k)); if (Math.random() < 0.3) this.ping(2300 + Math.random() * 1200, 0.045, 0.012 + 0.012 * k, 0.015); } }
  }
};
addEventListener('pointerdown', () => SND.init());
$('snd').addEventListener('click', e => { SND.toggle(); e.currentTarget.blur(); }); SND.label(); applyLang(); if (!SOUND) { $('snd').style.display = 'none'; $('snd').previousElementSibling.style.display = 'none'; }
document.addEventListener('visibilitychange', () => { if (SND.ready) SND.master.gain.setTargetAtTime(document.hidden || !SND.on ? 0 : SND.VOL, actx.currentTime, 0.05); });

const hitPts = [[0, 1.45], [0.38, 1.3], [-0.38, 1.3], [0, 0.4], [0, -0.9]];   // [lateral, forward] in metres
const barred = (x, y, z, on) => { const b = TOWN.LEVEL.bar(x, y, z, on); return b === undefined ? blocked(x, y) : b; };
function collides(x, y, th, z = st.z) { const s = Math.sin(th), c = Math.cos(th), on = TOWN.LEVEL.deck(x, y, z); for (const [l, f] of hitPts) { if (barred(x + s * f + c * l, y + c * f - s * l, z, on)) return true; } return !TOWN.inside(x, y); }
let toastT = 0; function toast(msg) { const el = $('toast'); el.textContent = msg; el.classList.add('on'); toastT = 2.5; }

// move the shadow map in whole texels, so shadow edges stand still while cycling
const snapSun = (() => { const r = new THREE.Vector3(), u = new THREE.Vector3(), p = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0); return (x, y, z) => { const t = (sun.shadow.camera.right - sun.shadow.camera.left) / sun.shadow.mapSize.x; p.set(x, y, z); r.crossVectors(Y, sunDir).normalize(); u.crossVectors(sunDir, r); const a = p.dot(r), b = p.dot(u); return p.addScaledVector(r, Math.round(a / t) * t - a).addScaledVector(u, Math.round(b / t) * t - b); }; })();
// R: out of any corner and onto the nearest street, on its right-hand side and with room to ride on
function toRoad(quiet) {
  for (const [e, s0] of TRAFFIC.streets(st.x, st.y)) for (let k = 0; k < 9; k++) {
    const s = s0 + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 5; if (s < 0 || s > e.L) continue;
    const p = TRAFFIC.at(e, s), a = TRAFFIC.at(e, s - 1), b = TRAFFIC.at(e, s + 1); let th = Math.atan2(b[0] - a[0], b[1] - a[1]); if (Math.cos(th - st.th) < 0) th += Math.PI; th = Math.atan2(Math.sin(th), Math.cos(th));
    for (const o of e.c <= 2 ? [1.6, .8, 0, -1.6] : [0, 1, -1]) { const x = p[0] + Math.cos(th) * o, y = p[1] - Math.sin(th) * o, z = TOWN.LEVEL.start(x, y, e.f & 128);
      if ([0, 1.5, 3].some(d => { const u = x + Math.sin(th) * d, v = y + Math.cos(th) * d; return collides(u, v, th, d ? TOWN.LEVEL.near(u, v, z) : z) || TRAFFIC.hit(u, v, th); })) continue;
      Object.assign(st, { x, y, z, th, v: 0, steer: 0, pit: 0, camTh: th }); orb.yaw = 0; STUCK.t = 0; if (!quiet) toast(tr('back')); return true; } }
  return false;
}
const STUCK = { x: 0, y: 0, t: 0, touch: matchMedia('(pointer:coarse)').matches };      // pedalling without getting anywhere: tell about the way out
function ride(dt) {
  const auto = DEMO.on ? DEMO.drive(dt) : null; st.pedal = !!auto && auto.v > st.v - .3;
  if (keys.f || keys.b) st.halt = false;
  const acc = keys.f ? 3.2 : 0, brake = keys.b ? 1 : 0, MAXV = 7.5;
  if (acc) st.v += acc * (1 - Math.max(st.v, 0) / MAXV) * dt;
  if (brake) st.v = st.v > 0.05 ? Math.max(0, st.v - 7 * dt) : Math.max(-1.6, st.v - 2 * dt);
  if (auto) st.v += Math.max(-4.5 * dt, Math.min(DEMO.pull(st.v) * dt, auto.v - st.v));
  else if (st.halt && !acc && !brake) { st.v -= Math.sign(st.v) * Math.min(Math.abs(st.v), 3 * dt); if (!st.v) st.halt = false; }      // a stopped demo brakes gently
  else if (!acc && !brake) st.v -= Math.sign(st.v) * Math.min(Math.abs(st.v), (0.5 + 0.06 * st.v * st.v * 0.3) * dt);
  const want = auto ? auto.want : ((keys.r ? 1 : 0) - (keys.l ? 1 : 0)) * 0.55 / (1 + Math.abs(st.v) * 0.22);
  st.steer += (want - st.steer) * Math.min(1, dt * 7);
  let dth = st.v * Math.tan(st.steer) / 1.45 * dt;
  if (Math.abs(st.v) < 0.4 && want && (!auto || auto.v > .2 && Math.abs(want) > .2)) dth += (st.v < -0.02 || keys.b && !keys.f ? -1 : 1) * Math.sign(want) * 0.9 * dt;          // let the rider shuffle round when standing still, the same way as when rolling (mirrored in reverse)
  const nth = st.th + dth, nx = st.x + Math.sin(nth) * st.v * dt, ny = st.y + Math.cos(nth) * st.v * dt;
  const nz = TOWN.LEVEL.step(nx, ny, st.z);
  let bump = nz === null || TRAFFIC.hit(nx, ny, nth) && !TRAFFIC.hit(st.x, st.y, st.th);
  if (auto && bump && nz !== null && !TRAFFIC.still(nx, ny, nth, st.z)) { bump = false; if (DEMO.wait < 3) st.v = 0; }      // a car brushing past: the demo stops for it instead of bouncing off
  if (!bump && !collides(nx, ny, nth)) { const go = st.v * dt; if (Math.abs(go) > .004) st.pit += (Math.atan((nz - st.z) / go) - st.pit) * Math.min(1, dt * 6); st.z = nz; st.x = nx; st.y = ny; st.th = nth; st.dist += go; }
  else if (!bump && !collides(st.x, st.y, nth) && Math.abs(st.v) < 1.5) { st.th = nth; st.v *= 0.5; }
  else { if (!TOWN.inside(nx, ny)) toast(tr('edge')); st.v = -st.v * 0.25; }
}
function step(dt) {
  if (!(keys.f || keys.b) || Math.hypot(st.x - STUCK.x, st.y - STUCK.y) > .5) { STUCK.x = st.x; STUCK.y = st.y; STUCK.t = 0; } else if ((STUCK.t += dt) > 2) { STUCK.t = -4; if (TOWN.inside(st.x, st.y, 30)) toast(tr(STUCK.touch ? 'stuckT' : 'stuck')); }
  st.t += dt;
  st.rate = DEMO.on ? DEMO.rate : 1; const n = Math.ceil(st.rate), T = dt * st.rate;      // riding by itself at 1.5, 2 or 3 times the speed: time goes faster for the bike, but not for the town around it
  for (let i = 0; i < n; i++) ride(T / n);
  SND.update(dt, !!keys.f, !!keys.b);
  // place bike
  bike.rotation.order = 'YXZ'; bike.position.set(st.x, st.z, -st.y); bike.rotation.y = -st.th; bike.rotation.x = st.pit;
  front.rotation.y = -st.steer * 0.6; bike.rotation.z = -st.steer * Math.min(st.v, 6) * 0.02;
  for (const w of wheels) w.g.rotation.x = -st.dist / w.r;
  RIDER.update(T);
  // camera
  let d = st.th - st.camTh; d = Math.atan2(Math.sin(d), Math.cos(d)); st.camTh += d * Math.min(1, T * 3.5);
  orb.idle += dt; if (orb.idle > 3 && Math.abs(st.v) > 1) { orb.yaw = Math.atan2(Math.sin(orb.yaw), Math.cos(orb.yaw)); orb.yaw *= Math.max(0, 1 - dt * 1.6); }
  st.cam = orb.dist < 1.3 ? 1 : 0;
  if (st.cam === 0) {
    const a = st.camTh + orb.yaw, s = Math.sin(a), c = Math.cos(a);
    const pmin = 0.03 + 0.85 * Math.min(1, Math.max(0, (orb.dist - 7) / 40)), p = Math.max(orb.pitch, pmin);
    let d = orb.dist; const h0 = 1.1;
    let pp = p; if (d * Math.sin(p) + h0 < 9) { for (; d > 2.4; d -= 0.3) if (!(st.z > 2.5 ? TOWN.LEVEL.tall(st.x - s * d * Math.cos(p), st.y - c * d * Math.cos(p)) : blocked(st.x - s * d * Math.cos(p), st.y - c * d * Math.cos(p)))) break;   // keep the camera out of walls
      if (d < Math.min(orb.dist, 3.3)) { d = Math.min(orb.dist, 3.6); pp = Math.max(p, 0.95); } }
    const la = Math.min(1.5, 6 / orb.dist), fs = Math.sin(st.camTh), fc = Math.cos(st.camTh), tx = st.x + fs * la, ty = st.y + fc * la;
    // down in the underpass: stay clear of the walls and below the deck, and glide between the two ways of looking
    let low = false; if (st.z < -.3) { const U = TOWN.LEVEL.UND, ok = (q, a) => { for (let k = 1; k <= 8; k++) { const l = q * k / 8; if (!U.air(tx - s * l * Math.cos(a), ty - c * l * Math.cos(a), st.z + h0 + l * Math.sin(a))) return false; } return true; };
      let best = [0, pp]; for (const a of [pp, .3, .2, .1, .03]) { if (a > pp) continue; let q = d; while (q > 1.2 && !ok(q, a)) q -= .3; if (q > best[0] + .4) best = [q, a]; if (q > d - .1) break; } if (best[0] !== d || best[1] !== pp) low = true; if (best[0] > 0) { d = best[0]; pp = best[1]; } }
    if (low || st.camD !== undefined) { if (st.camD === undefined) { st.camD = orb.dist; st.camP = p; } const f = Math.min(1, T * 5); st.camD += (d - st.camD) * f; st.camP += (pp - st.camP) * f; if (!low && Math.abs(st.camD - d) < .03 && Math.abs(st.camP - pp) < .01) st.camD = undefined; else { d = low ? Math.min(st.camD, d + .6) : st.camD; pp = st.camP; } }
    camera.position.set(tx - s * d * Math.cos(pp), st.z + h0 + d * Math.sin(pp), -(ty - c * d * Math.cos(pp))); camera.lookAt(tx, st.z + h0, -ty); rider.visible = true;
  } else {
    const a = st.th + orb.yaw, s2 = Math.sin(a), c2 = Math.cos(a), s0 = Math.sin(st.th), c0 = Math.cos(st.th), cp = Math.cos(orb.fpPitch);
    camera.position.set(st.x - s0 * 0.1, st.z + 1.72, -(st.y - c0 * 0.1)); camera.lookAt(st.x - s0 * 0.1 + s2 * cp * 6, st.z + 1.72 + Math.sin(orb.fpPitch) * 6, -(st.y - c0 * 0.1 + c2 * cp * 6)); rider.visible = false;
  }
  if (RIDER.SKR.ready) RIDER.SKR.holder.visible = st.cam === 0;
  bike.userData.backLabel.visible = st.cam === 0;
  if (RIDER.SKR.ready && !bike.userData.backFit) {                    // lay the name flat on the jacket: find the back surface of the posed rider
    bike.userData.backFit = true; const inv = bike.matrixWorld.clone().invert(), v = new THREE.Vector3(); let out = -9;
    RIDER.SKR.holder.traverse(o => { if (!o.isSkinnedMesh) return; const pos = o.geometry.attributes.position;
      for (let i = 0; i < pos.count; i++) { o.getVertexPosition(i, v); v.applyMatrix4(o.matrixWorld).applyMatrix4(inv); const along = (v.y - v.z) * 0.7071, w = (v.y + v.z) * 0.7071; if (Math.abs(v.x) < 0.13 && along > 0.66 && along < 0.80 && w > out) out = w; } });
    if (out > 0) { const al = 0.72, w = out + 0.014; bike.userData.backLabel.position.set(0, (al + w) * 0.7071, (w - al) * 0.7071); } }
  TOWN.update(st.x, st.y, scene.fog.far);
  sky.position.copy(camera.position);
  sun.target.position.copy(snapSun(st.x, 0, -st.y)); sun.position.copy(sun.target.position).addScaledVector(sunDir, 250);
  DRY(); gu.uTime.value = st.t; PU.uCam.value.copy(camera.position); PED.update(dt); TRAFFIC.update(dt);
  if (toastT > 0 && (toastT -= dt) <= 0) $('toast').classList.remove('on');
}

// ---------------------------------------------------------------- pedestrians
const PED = (() => {
  const N = 110, roads = S.walk.map(r => { const cum = [0]; for (let i = 1; i < r.pts.length; i++) cum.push(cum[i - 1] + Math.hypot(r.pts[i][0] - r.pts[i - 1][0], r.pts[i][1] - r.pts[i - 1][1])); return { pts: r.pts, cum, len: cum[cum.length - 1], t: r.t }; });
  const total = roads.reduce((a, r) => a + r.len, 0);
  const at = (r, s) => { let i = 1; while (i < r.cum.length - 1 && r.cum[i] < s) i++; const a = r.pts[i - 1], b = r.pts[i], L = (r.cum[i] - r.cum[i - 1]) || 1, f = (s - r.cum[i - 1]) / L, tx = (b[0] - a[0]) / L, ty = (b[1] - a[1]) / L; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, tx, ty]; };
  let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  const sqs = S.squares.map(q => { const xs = q.ring.map(p => p[0]), ys = q.ring.map(p => p[1]); return { ring: q.ring, x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys) }; }).filter(q => Math.hypot((q.x0 + q.x1) / 2, (q.y0 + q.y1) / 2) < 190);
  const sqPoint = q => { for (let k = 0; k < 40; k++) { const x = q.x0 + rnd() * (q.x1 - q.x0), y = q.y0 + rnd() * (q.y1 - q.y0); if (inPoly(x, y, q.ring) && !blocked(x, y) && !blocked(x + .6, y) && !blocked(x - .6, y) && !blocked(x, y + .6) && !blocked(x, y - .6)) return [x, y]; } return null; };
  const W = [];
  for (let i = 0; i < N; i++) {
    const w = { speed: 1.05 + rnd() * 0.5, phase: rnd() * 6, th: 0, sc: 0.92 + rnd() * 0.16, x: 0, y: 0, dx: 0, dy: 0, moving: 1, pause: 0, umb: rnd() < 0.6 };
    if (rnd() < 0.12) { w.sc = 0.62 + rnd() * 0.1; w.umb = false; }                   // a few children
    if (i < 32 && sqs.length) { w.sq = sqs[i % 3 === 0 ? Math.floor(rnd() * sqs.length) : 0]; const p = sqPoint(w.sq) || [0, 0]; w.x = p[0]; w.y = p[1]; w.tgt = sqPoint(w.sq) || p; }
    else { let t = rnd() * total, ri = 0; while (ri < roads.length - 1 && t > roads[ri].len) t -= roads[ri++].len; const r = roads[ri]; w.r = r; w.s = rnd() * r.len; w.dir = rnd() < 0.5 ? 1 : -1;
      const side = rnd() < 0.5 ? 1 : -1; w.off = w.offT = r.t === 'r' ? side * (3.3 + rnd() * 0.5) : r.t === 'p' ? (rnd() - 0.5) * 5 : (rnd() - 0.5) * 1.2; w.cross = 15 + rnd() * 50; }
    W.push(w);
  }
  // ---- roles: people chatting on Torvet, window shoppers, dog walkers
  const torv = sqs.find(q => inPoly(5, 5, q.ring)) || sqs[0];
  const wanderers = W.filter(w => w.sq), roadies = W.filter(w => w.r);
  let gi = 0; for (const size of [3, 2, 3, 2, 3, 2, 2]) { const cpt = torv && sqPoint(torv); if (!cpt) break; const a0 = rnd() * 6.28;
    for (let k = 0; k < size && gi < wanderers.length - 12; k++, gi++) { const w = wanderers[gi], an = a0 + k * 6.283 / size, r = 0.5 + 0.12 * size; w.x = cpt[0] + Math.sin(an) * r; w.y = cpt[1] + Math.cos(an) * r; w.th = an + Math.PI; w.fixed = true; w.gest = true; w.gph = rnd() * 20; w.sq = null; if (w.sc < 0.8) w.sc = 0.95; } }
  const spots = S.signs.filter(sg => Math.hypot(sg.x, sg.y) < 175).map(sg => ({ sg, r: rnd() })).sort((a, b) => a.r - b.r).map(o => o.sg); let si = 0;
  for (let k = 0; k < 18 && k < roadies.length && si < spots.length; k++) { const w = roadies[k], sg = spots[si], pair = k % 3 === 1; if (!pair) si++; else si += 0;
    const along = pair ? 0.55 : (k % 3 === 2 ? -0.5 : 0), px = sg.x + sg.nx * 1.25 - sg.ny * along, py = sg.y + sg.ny * 1.25 + sg.nx * along; if (blocked(px, py)) continue;
    w.x = px; w.y = py; w.th = Math.atan2(-sg.nx, -sg.ny) + (rnd() - 0.5) * 0.5; w.fixed = true; w.r = null; w.chin = rnd() < 0.4; w.gest = pair; w.gph = rnd() * 20; if (k % 3 === 1) si++; }
  const dogOwners = [...roadies.filter(w => w.r).slice(0, 7), ...wanderers.filter(w => w.sq).slice(0, 4)];
  const DOGC = [[.10, .07, .04], [.45, .33, .18], [.03, .03, .03], [.55, .52, .46], [.30, .16, .07], [.60, .55, .40]];
  dogOwners.forEach(w => { w.umb = false; if (w.sc < 0.8) w.sc = 0.95; w.dog = { x: w.x, y: w.y, th: 0, ph: 0, size: 0.7 + rnd() * 0.75, side: rnd() < 0.5 ? 1 : -1, col: DOGC[Math.floor(rnd() * DOGC.length)], sniff: 0 }; });
  const ND = dogOwners.length;

  // instanced body parts (forward is local -Z)
  const mk = (g, ro = 0.85, side) => { const o = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: ro, side: side || THREE.FrontSide }), N); o.castShadow = true; o.frustumCulled = false; scene.add(o); return o; };
  const I = { torso: mk(HG.torso), pelvis: mk(HG.pelvis), neck: mk(HG.neck, 0.7), head: mk(HG.head, 0.7), hair: mk(HG.hair), nose: mk(HG.nose, 0.7), skirt: mk(HG.skirt, 0.85, THREE.DoubleSide), pack: mk(HG.pack) };
  for (const s of ['L', 'R']) { I['thigh' + s] = mk(HG.thigh); I['shin' + s] = mk(HG.shin); I['foot' + s] = mk(HG.foot, 0.6); I['uarm' + s] = mk(HG.uarm); I['farm' + s] = mk(HG.farm); I['hand' + s] = mk(HG.hand, 0.7); }
  // paraply: otte buede felter, stok og håndtag
  const UMBG = (() => { const P = [], C = [], I = [], n = 32, m = 6, R = .54, tri = (g, c) => { const b = P.length / 3, a = g.attributes.position; for (let i = 0; i < a.count; i++) { P.push(a.getX(i), a.getY(i), a.getZ(i)); C.push(c, c, c); } for (const k of g.index.array) I.push(b + k); };
    for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2, t = j / m, s = Math.abs(Math.sin(a * 4)), rr = R * Math.sin(t * 1.15) / Math.sin(1.15) * (1 - .07 * s * t * t); P.push(Math.cos(a) * rr, .13 - .30 * (1 - Math.cos(t * 1.15)) / (1 - Math.cos(1.15)) + .035 * s * t * t, Math.sin(a) * rr); const c = .80 + .20 * Math.min(1, s * 4); C.push(c, c, c); if (j < m && i < n) { const k = j * (n + 1) + i; I.push(k, k + 1, k + n + 1, k + 1, k + n + 2, k + n + 1); } }
    tri(new THREE.CylinderGeometry(.007, .007, 1.0, 5).translate(0, -.33, 0), .10); tri(new THREE.CylinderGeometry(.016, .016, .14, 6).translate(0, -.86, 0), .04); tri(new THREE.CylinderGeometry(.002, .008, .07, 5).translate(0, .16, 0), .06);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeVertexNormals(); return g; })();
  const umb = mk(UMBG, 0.6, THREE.DoubleSide); umb.material.vertexColors = true; umb.visible = false;
  const dmk = (g, n = ND, ro = 0.9) => { const o = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: ro }), n); o.castShadow = true; o.frustumCulled = false; scene.add(o); return o; };
  const dbg = new THREE.CapsuleGeometry(0.11, 0.34, 4, 8); dbg.rotateX(Math.PI / 2); const dlg = new THREE.CylinderGeometry(0.03, 0.024, 0.27, 6); dlg.translate(0, -0.135, 0); const dtg = new THREE.CapsuleGeometry(0.022, 0.2, 2, 5); dtg.translate(0, 0.12, 0);
  const DG = { body: dmk(dbg), head: dmk(new THREE.SphereGeometry(0.095, 10, 8)), snout: dmk(new THREE.SphereGeometry(0.05, 8, 6)), ears: dmk(new THREE.SphereGeometry(0.04, 6, 5), ND * 2), legs: dmk(dlg, ND * 4), tail: dmk(dtg), leash: dmk(new THREE.CylinderGeometry(0.006, 0.006, 1, 4), ND, 0.6) };
  const ALL = [...Object.values(I), umb, ...Object.values(DG)];
  const COATS = [[.05, .07, .12], [.30, .05, .05], [.08, .16, .10], [.35, .28, .18], [.10, .10, .10], [.40, .32, .05], [.14, .22, .34], [.45, .43, .40], [.32, .12, .22], [.55, .20, .06], [.60, .58, .52], [.20, .30, .36]],
    SKIN = [[.58, .40, .30], [.50, .33, .24], [.30, .19, .13], [.62, .46, .36], [.42, .28, .19]], LEGS = [[.04, .06, .12], [.05, .05, .05], [.20, .17, .13], [.10, .12, .16], [.30, .30, .32]], HAIR = [[.05, .03, .02], [.20, .12, .05], [.45, .35, .15], [.35, .35, .36], [.02, .02, .02], [.30, .10, .04]];
  const pick = a => a[Math.floor(rnd() * a.length)];
  W.forEach(w => { w.coat = pick(COATS); w.legs = pick(LEGS); w.skin = pick(SKIN); w.hairC = pick(HAIR); w.shoe = rnd() < 0.3 ? [.5, .5, .5] : [.03, .03, .03]; w.hasSkirt = rnd() < 0.3; w.hasPack = rnd() < 0.28; w.packC = pick(COATS); w.tee = rnd() < 0.7; w.umbC = pick(COATS).map(v => v * 1.6); w.build = 0.9 + rnd() * 0.25; });
  const c = new THREE.Color(), col = (mesh, i, rgb) => { c.setRGB(rgb[0], rgb[1], rgb[2]); mesh.setColorAt(i, c); };
  function dress(k) {                                              // short sleeves and bare legs in summer
    const summer = k === 'sommer';
    W.forEach((w, i) => { col(I.torso, i, w.coat); col(I.pelvis, i, w.hasSkirt ? w.coat : w.legs); col(I.neck, i, w.skin); col(I.head, i, w.skin); col(I.nose, i, w.skin); col(I.hair, i, w.hairC); col(I.skirt, i, w.coat); col(I.pack, i, w.packC); col(umb, i, w.umbC);
      for (const s of ['L', 'R']) { col(I['thigh' + s], i, w.legs); col(I['shin' + s], i, (summer && w.hasSkirt) || (w.hasSkirt && !summer && false) ? w.skin : w.legs); col(I['foot' + s], i, w.shoe); col(I['uarm' + s], i, w.coat); col(I['farm' + s], i, summer && w.tee ? w.skin : w.coat); col(I['hand' + s], i, w.skin); } });
    for (const o of ALL) if (o.instanceColor) o.instanceColor.needsUpdate = true;
  }
  dogOwners.forEach((w, j) => { const d = w.dog; for (const k of ['body', 'head', 'snout', 'tail']) col(DG[k], j, d.col); for (let e = 0; e < 2; e++) col(DG.ears, j * 2 + e, d.col.map(v => v * 0.6)); for (let l = 0; l < 4; l++) col(DG.legs, j * 4 + l, d.col); col(DG.leash, j, [.25, .05, .04]); });
  dress('sol');
  const B = new THREE.Matrix4(), P = new THREE.Matrix4(), R = new THREE.Matrix4(), q = new THREE.Quaternion(), V = new THREE.Vector3(), V2 = new THREE.Vector3(), SC = new THREE.Vector3(), ONE = new THREE.Vector3(1, 1, 1), ZERO = new THREE.Matrix4().makeScale(0, 0, 0), E = new THREE.Euler();
  const pA = new THREE.Vector3(), pB = new THREE.Vector3(), pC = new THREE.Vector3();
  const put = (mesh, i, x, y, z, rx = 0) => { q.setFromEuler(E.set(rx, 0, 0)); P.compose(V.set(x, y, z), q, ONE); R.multiplyMatrices(B, P); mesh.setMatrixAt(i, R); };
  const seg = (mesh, i, A, Bp) => { V.copy(A).add(Bp).multiplyScalar(0.5); q.setFromUnitVectors(UP, V2.copy(Bp).sub(A).normalize()); P.compose(V, q, ONE); R.multiplyMatrices(B, P); mesh.setMatrixAt(i, R); };
  function draw(w, i) {
    const mv = w.mv, ph = w.phase, bob = 0.022 * Math.cos(2 * ph) * mv;
    q.setFromEuler(E.set(0, -w.th, 0)); B.compose(V.set(w.x + w.dx, bob * w.sc, -(w.y + w.dy)), q, SC.set(w.sc * w.build, w.sc, w.sc * w.build));
    put(I.torso, i, 0, 1.21, 0, 0.05 * mv); put(I.pelvis, i, 0, 0.95, 0); put(I.neck, i, 0, 1.495, -0.005); put(I.head, i, 0, 1.625, -0.015); put(I.hair, i, 0, 1.64, 0.0); put(I.nose, i, 0, 1.615, -0.118);
    if (w.hasSkirt) put(I.skirt, i, 0, 0.74, 0); else I.skirt.setMatrixAt(i, ZERO);
    if (w.hasPack) put(I.pack, i, 0, 1.25, 0.165); else I.pack.setMatrixAt(i, ZERO);
    for (const [s, n, o] of [[-1, 'L', 0], [1, 'R', Math.PI]]) {
      const a = 0.50 * Math.sin(ph + o) * mv, k = -(0.10 + 0.85 * Math.max(0, Math.cos(ph + o))) * mv;
      pA.set(s * 0.09, 0.92, 0); pB.set(s * 0.09, 0.92 - 0.44 * Math.cos(a), -0.44 * Math.sin(a)); pC.set(s * 0.09, pB.y - 0.41 * Math.cos(a + k), pB.z - 0.41 * Math.sin(a + k));
      seg(I['thigh' + n], i, pA, pB); seg(I['shin' + n], i, pB, pC); put(I['foot' + n], i, pC.x, pC.y - 0.03, pC.z - 0.01, (a + k) * 0.6);
      let sa = -0.42 * Math.sin(ph + o) * mv, el = 0.12 + 0.32 * mv;
      if (w.fixed && mv < 0.3) { if (w.gest && s > 0) { const g = Math.max(0, Math.sin(st.t * 0.45 + w.gph)); sa = (0.55 + 0.3 * Math.sin(st.t * 2.3 + w.gph)) * g; el = 0.12 + (1.25 + 0.3 * Math.sin(st.t * 3.1 + w.gph)) * g; } else if (w.chin && s < 0) { sa = 0.35; el = 2.15; } }
      if (w.dog && s === w.dog.side) { sa = 0.25; el = 0.35; }
      pA.set(s * 0.205, 1.42, 0); pB.set(s * 0.225, 1.42 - 0.29 * Math.cos(sa), -0.29 * Math.sin(sa)); pC.set(s * 0.225, pB.y - 0.26 * Math.cos(sa + el), pB.z - 0.26 * Math.sin(sa + el));
      seg(I['uarm' + n], i, pA, pB); seg(I['farm' + n], i, pB, pC); put(I['hand' + n], i, pC.x, pC.y - 0.03, pC.z - 0.005);
    }
    if (umb.visible) { if (w.umb) put(umb, i, .21, 2.1, -.27); else umb.setMatrixAt(i, ZERO); }
  }
  // ---- realistic rigged characters (generated 3D people with a Mixamo skeleton) replace the simple figures once loaded
  const SK = { ready: false, list: [] };
  // eget tøj til hver person: masken siger, hvad der er jakke, bukser og hud; folder og skygger i billedet beholdes
  const JACK = ['#16181c', '#1d2740', '#4a4f3a', '#7b7f85', '#b08a5a', '#5e1f2a', '#5f7d96', '#d9d2c0', '#c08a24', '#24453a', '#a63a32', '#38598c', '#4d3a52', '#2d2f33', '#c9c4ba'].map(c => new THREE.Color(c)), TROU = ['#15171c', '#1b2436', '#2e4766', '#5d7796', '#3b3d42', '#a08a6c', '#4a3b30', '#22252b'].map(c => new THREE.Color(c));
  const loadMask = u => { const t = new THREE.TextureLoader().load(u); t.flipY = false; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t; };
  function clothe(mesh, mask, i) { const h = n => { const v = Math.sin(i * 91.7 + n * 37.3 + 1.3) * 43758.5453; return v - Math.floor(v); }, m = mesh.material = mesh.material.clone(), lum = c => .2126 * c.r + .7152 * c.g + .0722 * c.b;
    m.roughness = .82;
    mesh.geometry.boundingBox || mesh.geometry.computeBoundingBox(); const bx = mesh.geometry.boundingBox, own = h(1) < .22, U = { tMask: { value: mask.t }, uJ: { value: JACK[Math.floor(h(2) * JACK.length)] }, uT: { value: TROU[Math.floor(h(3) * TROU.length)] }, uOwn: { value: own ? 0 : 1 }, uL0: { value: new THREE.Vector2(...mask.lum) }, uSkin: { value: .80 + .24 * h(4) }, uSun: glowU, uBx: { value: new THREE.Vector2(bx.min.y, bx.max.y - bx.min.y) } };
    m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform vec2 uBx;varying float vHi;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvHi=(position.y-uBx.x)/uBx.y;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tMask;uniform vec3 uJ,uT,uSun;uniform vec2 uL0;uniform float uOwn,uSkin;varying float vHi;vec3 fm=vec3(0.);')
        .replace('#include <map_fragment>', `#include <map_fragment>
fm=texture2D(tMask,vMapUv).rgb; fm.r*=step(vHi,.875); fm.g*=step(vHi,.60); { vec3 c0=diffuseColor.rgb; float L=dot(c0,vec3(.2126,.7152,.0722)); vec2 k=clamp(pow(vec2(L)/uL0,vec2(.8)),.25,2.); diffuseColor.rgb=mix(c0,uJ*k.x,fm.r*uOwn); diffuseColor.rgb=mix(diffuseColor.rgb,uT*k.y,fm.g*uOwn); diffuseColor.rgb*=mix(1.,uSkin,fm.b); }`)
        .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.52,fm.b);')
        .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n{ float rim=pow(1.-abs(dot(normal,normalize(vViewPosition))),3.); diffuseColor.rgb*=1.+.7*rim*(fm.r+fm.g); }')          // stof lyser lidt op i kanten
        .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*fm.b*uSun*vec3(.075,.030,.018);'); };          // lys, der trænger lidt ind i huden
    m.customProgramCacheKey = () => 'folk'; }
  const maskOf = (p, lum) => ({ t: loadMask(p.mask), lum });
  (async () => {
    if (!D.people || !D.people.length) return;
    const key = n => n.replace(/mixamorig/i, '').replace(/[^a-z0-9]/gi, '').toLowerCase(), loader = new GLTFLoader(), models = [];
    const LUM = [[0.0159, 0.0686], [0.4576, 0.0063], [0.1259, 0.0135], [0.0047, 0.4617], [0.3215, 0.0363]];          // lyshed af tøjet i billederne (folk.py)
    for (const p of D.people) {
      const ab = await (await fetch(p.glb)).arrayBuffer();
      const g = await new Promise((res, rej) => loader.parse(ab, '', res, rej));
      g.scene.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(g.scene), bones = {}; let hips = null;
      g.scene.traverse(o => { if (o.isBone) { bones[key(o.name)] = o; if (key(o.name) === 'hips') hips = o; } if (o.isMesh) { o.castShadow = true; o.frustumCulled = false; if (o.material) { o.material.metalness = 0; o.material.roughness = Math.max(0.6, o.material.roughness || 0.8); } } });
      // retarget in world space: rotation of the source bone relative to its rest pose, applied to this model's rest pose,
      // after aligning each limb's rest direction (the source rests in T-pose, generated models in A-pose)
      const FWD = new THREE.Vector3(0, 0, 1), STAND = .13, A = D.anims, order = []; g.scene.traverse(o => { if (o.isBone) order.push(o); });
      const restL = new Map(order.map(o => [o, o.quaternion.clone()])), restW = new Map(), tmpA = new THREE.Vector3(), tmpB = new THREE.Vector3();
      for (const o of order) restW.set(o, o.getWorldQuaternion(new THREE.Quaternion()));
      const fix = {}; for (const k of A.keep) { const o = bones[k]; if (!o) continue; const srcRestInv = new THREE.Quaternion().fromArray(A.rest[k].q).invert(); let C = new THREE.Quaternion();
        const ck = A.child[k]; if (ck && bones[ck] && A.rest[k].dir) { o.getWorldPosition(tmpA); bones[ck].getWorldPosition(tmpB); const dT = tmpB.sub(tmpA).normalize(); C.setFromUnitVectors(dT, new THREE.Vector3().fromArray(A.rest[k].dir)); }
        fix[k] = { srcRestInv, post: C.multiply(restW.get(o)) }; }
      const keyOf = new Map(order.map(o => [o, key(o.name)])), rootW = hips.parent.getWorldQuaternion(new THREE.Quaternion()), rootS = hips.parent.getWorldScale(new THREE.Vector3()).y;
      hips.getWorldPosition(tmpA); const hipsWorldY = tmpA.y, clips = {};
      for (const cn of ['walk', 'idle']) { const src = A.clips[cn], times = Array.from({ length: src.n + 1 }, (_, i) => src.duration * i / src.n), vals = new Map(order.map(o => [o, []])), hp = [];
        const W = new Map(), qs = new THREE.Quaternion(), ql = new THREE.Quaternion(), pinv = new THREE.Quaternion();
        for (let fi = 0; fi <= src.n; fi++) { const f = fi % src.n;
          for (const o of order) { const k = keyOf.get(o), pw = o.parent && o.parent.isBone ? W.get(o.parent) : rootW; let w;
            if (fix[k] && src.quats[k]) { qs.fromArray(src.quats[k], f * 4); w = qs.clone().multiply(fix[k].srcRestInv).multiply(fix[k].post); }
            if (cn === 'idle' && (k === 'leftupleg' || k === 'rightupleg' || k === 'leftleg' || k === 'rightleg')) w.premultiply(ql.setFromAxisAngle(FWD, k[0] === 'l' ? -STAND : STAND));          // benene lidt tættere sammen, når de står
            else if (!(fix[k] && src.quats[k])) w = pw.clone().multiply(restL.get(o));
            W.set(o, w); ql.copy(pinv.copy(pw).invert()).multiply(w); vals.get(o).push(ql.x, ql.y, ql.z, ql.w); }
          const dy = (src.hipsY[f] - 1) * hipsWorldY, dv = new THREE.Vector3(0, dy, 0).applyQuaternion(pinv.copy(rootW).invert()).divideScalar(rootS); hp.push(hips.position.x + dv.x, hips.position.y + dv.y, hips.position.z + dv.z); }
        const tracks = order.filter(o => fix[keyOf.get(o)]).map(o => new THREE.QuaternionKeyframeTrack(o.name + '.quaternion', times, vals.get(o))); tracks.push(new THREE.VectorKeyframeTrack(hips.name + '.position', times, hp));
        clips[cn] = new THREE.AnimationClip(cn, src.duration, tracks); }
      models.push({ scene: g.scene, h: bb.max.y - bb.min.y, y0: bb.min.y, clips, turn: p.turn || 0, mask: maskOf(p, LUM[models.length]) });
      console.log('person model', Object.keys(bones).length, 'bones', 'height', (bb.max.y - bb.min.y).toFixed(2), 'tracks', clips.walk.tracks.length);
    }
    SK.models = models;
    W.forEach((w, i) => { if (w.sc < 0.9) w.sc = 0.93 + (i % 5) * 0.02; const mdl = models[(i * 7 + (i >> 2)) % models.length], o = SkeletonUtils.clone(mdl.scene), k = 1.72 * w.sc / mdl.h;
      const holder = new THREE.Group(); o.scale.setScalar(k); o.position.y = -mdl.y0 * k; o.rotation.y = Math.PI + mdl.turn; holder.add(o); scene.add(holder);
      o.traverse(c => { if (c.isMesh) clothe(c, mdl.mask, i); }); { const b = .95 + .11 * ((i * 5) % 7) / 6; o.scale.x *= b; o.scale.z *= b; }
      const mixer = new THREE.AnimationMixer(o), walk = mixer.clipAction(mdl.clips.walk), idle = mixer.clipAction(mdl.clips.idle); walk.play(); idle.play(); walk.time = (i * 0.37) % mdl.clips.walk.duration; idle.time = (i * 0.61) % mdl.clips.idle.duration;
      const meshes = []; o.traverse(c => { if (c.isMesh) meshes.push(c); }); SK.list.push({ arm: armOf(o), holder, mixer, walk, idle, acc: 0, meshes, sh: true }); });
    for (const o of Object.values(I)) o.visible = false; SK.ready = true;
  })().catch(e => console.error('people', e));
  // højre arm løftet om paraplyens håndtag
  const armOf = o => { const g = {}; o.traverse(b => { if (b.isBone) g[b.name.replace(/mixamorig/i, '').replace(/[^a-z0-9]/gi, '').toLowerCase()] = b; }); return { l: [[g.rightarm, g.rightforearm, [.10, -1, .12]], [g.rightforearm, g.righthand, [-.02, .55, -.85]]].map(([b, c, d]) => ({ b, c, r: b.quaternion.clone(), d: new THREE.Vector3(...d).normalize() })), hand: g.righthand, um: [.2, 2.05, -.25] }; };
  const raise = (() => { const pw = new THREE.Quaternion(), wb = new THREE.Quaternion(), t = new THREE.Quaternion(), v = new THREE.Vector3(), w = new THREE.Vector3(); return (A, H) => { H.updateMatrixWorld(true);
    for (const { b, c, r, d } of A.l) { b.parent.getWorldQuaternion(pw); wb.copy(pw).multiply(r); t.setFromUnitVectors(v.copy(c.position).normalize().applyQuaternion(wb), w.copy(d).applyQuaternion(H.quaternion)); b.quaternion.copy(pw.invert()).multiply(t.multiply(wb)); b.updateMatrixWorld(true); }
    A.hand.getWorldPosition(v).sub(H.position).applyQuaternion(t.copy(H.quaternion).invert()); A.um[0] = v.x; A.um[1] = Math.max(1.95, v.y + .84); A.um[2] = v.z - .07; }; })();          // stokken går gennem hånden
  function drawSkinned(w, i, dt) {
    const s = SK.list[i]; s.holder.position.set(w.x + w.dx, 0, -(w.y + w.dy)); s.holder.rotation.y = -w.th;
    const dist = Math.hypot(w.x - st.x, w.y - st.y); s.holder.visible = dist < 170 && (dist < 14 || VIEW.sees(w.x, w.y)); if (!s.holder.visible) return; const sh = dist < 55; if (sh !== s.sh) { s.sh = sh; for (const c of s.meshes) c.castShadow = sh; }
    s.walk.setEffectiveWeight(w.mv); s.idle.setEffectiveWeight(1 - w.mv); s.walk.timeScale = w.speed / 1.3;
    s.acc += dt; const every = dist < 45 ? 0 : dist < 100 ? 0.07 : 0.2; if (s.acc >= every) { s.mixer.update(s.acc); s.acc = 0; if (w.umb && umb.visible) raise(s.arm, s.holder); }
  }
  let bellT = 0;
  let away = false;
  function update(dt) {
    const far = Math.hypot(st.x, st.y) > 400; if (far !== away) { away = far; for (const s of SK.list) s.holder.visible = false; for (const o of Object.values(DG)) o.visible = !far; } if (far) return;
    bellT = Math.max(0, bellT - dt);
    const bs = Math.sin(st.th), bc = Math.cos(st.th), avoid = (bellT > 0 ? 4.8 : 2.3) + Math.abs(st.v) * 0.25;
    W.forEach((w, i) => {
      const ox = w.x, oy = w.y; let nx = w.x, ny = w.y; w.moving = 1;
      const bd = Math.hypot(w.x + w.dx - st.x, w.y + w.dy - st.y);
      if (w.fixed) { w.moving = 0; }
      else if (w.sq) {
        if (w.pause > 0) { w.pause -= dt; w.moving = 0; }
        else { const ex = w.tgt[0] - w.x, ey = w.tgt[1] - w.y, d = Math.hypot(ex, ey);
          if (d < 0.6) { w.pause = rnd() < 0.45 ? 2 + rnd() * 9 : 0; w.tgt = sqPoint(w.sq) || w.tgt; }
          else { nx = w.x + ex / d * w.speed * dt; ny = w.y + ey / d * w.speed * dt; if (blocked(nx, ny)) { nx = w.x; ny = w.y; w.tgt = sqPoint(w.sq) || w.tgt; } } }
      } else {
        const r = w.r; if (bd < 1.3) w.moving = 0; else w.s += w.dir * w.speed * dt;
        if (w.s < 0 || w.s > r.len) {                                   // end of this stretch: continue onto a connecting one, or turn round
          const e = w.s < 0 ? r.pts[0] : r.pts[r.pts.length - 1], c2 = [];
          roads.forEach(o => { if (o === r) return; const a = o.pts[0], b = o.pts[o.pts.length - 1]; if (Math.hypot(a[0] - e[0], a[1] - e[1]) < 9) c2.push([o, 0, 1]); if (Math.hypot(b[0] - e[0], b[1] - e[1]) < 9) c2.push([o, o.len, -1]); });
          if (c2.length && rnd() < 0.8) { const k = c2[Math.floor(rnd() * c2.length)]; w.r = k[0]; w.s = k[1]; w.dir = k[2]; const sd = Math.sign(w.offT) || 1; w.offT = w.r.t === 'r' ? sd * (3.3 + rnd() * 0.5) : w.r.t === 'p' ? (rnd() - 0.5) * 5 : (rnd() - 0.5) * 1.2; }
          else { w.dir = -w.dir; w.s = Math.max(0, Math.min(r.len, w.s)); }
        }
        if (w.r.t === 'r' && (w.cross -= dt) < 0) { w.offT = -w.offT; w.cross = 25 + rnd() * 60; }          // cross the street now and then
        w.off += Math.sign(w.offT - w.off) * Math.min(Math.abs(w.offT - w.off), 1.15 * dt);
        const p = at(w.r, w.s); let o = w.off; nx = p[0] - p[3] * o; ny = p[1] + p[2] * o;
        if (blocked(nx, ny)) { for (const f of [0.88, 0.76, 0.62, 0.4]) { o = w.off * f; nx = p[0] - p[3] * o; ny = p[1] + p[2] * o; if (!blocked(nx, ny)) break; } if (blocked(nx, ny)) { nx = p[0]; ny = p[1]; if (blocked(nx, ny)) { w.dir = -w.dir; w.s += w.dir * w.speed * dt * 2; nx = w.x; ny = w.y; } } }
        if (Math.hypot(nx, ny) > 211) w.dir = -w.dir;
      }
      w.x = nx; w.y = ny;
      // step aside for the bike (more when the bell rings)
      let tx = 0, ty = 0; if (bd < avoid && bd > 0.01) { const side = ((w.x - st.x) * bc - (w.y - st.y) * bs) >= 0 ? 1 : -1, k = (avoid - bd) / avoid * 1.5; tx = bc * side * k; ty = -bs * side * k; if (blocked(w.x + tx, w.y + ty)) { tx = ty = 0; } }
      w.dx += (tx - w.dx) * Math.min(1, dt * 4); w.dy += (ty - w.dy) * Math.min(1, dt * 4);
      const vx = w.x - ox, vy = w.y - oy, sp = Math.hypot(vx, vy);
      if (sp > 1e-4) { let d = Math.atan2(vx, vy) - w.th; d = Math.atan2(Math.sin(d), Math.cos(d)); w.th += d * Math.min(1, dt * 6); w.phase += sp / (0.40 * w.sc); } else w.moving = 0;
      w.mv = (w.mv || 0) + ((w.moving ? 1 : 0) - (w.mv || 0)) * Math.min(1, dt * 6); if (SK.ready) { drawSkinned(w, i, dt); if (umb.visible) { q.setFromEuler(E.set(0, -w.th, 0)); B.compose(V.set(w.x + w.dx, 0, -(w.y + w.dy)), q, SC.set(w.sc, w.sc, w.sc)); if (w.umb) { B.compose(V, q, ONE); put(umb, i, ...SK.list[i].arm.um); } else umb.setMatrixAt(i, ZERO); } } else draw(w, i);
    });
    dogOwners.forEach((w, j) => {                                  // dogs trot beside their owner on a leash and stop to sniff
      const d = w.dog, s = Math.sin(w.th), c2 = Math.cos(w.th), wx = w.x + w.dx, wy = w.y + w.dy;
      if ((d.sniff -= dt) < -9 - j) d.sniff = 1.5 + (j % 3);
      const lead = d.sniff > 0 ? -0.5 : 0.75, tx0 = wx + s * lead + c2 * 0.6 * d.side, ty0 = wy + c2 * lead - s * 0.6 * d.side, tx = blocked(tx0, ty0) ? wx : tx0, ty = blocked(tx0, ty0) ? wy : ty0;
      const ox = d.x, oy = d.y; d.x += (tx - d.x) * Math.min(1, dt * 3.2); d.y += (ty - d.y) * Math.min(1, dt * 3.2);
      const sp = Math.hypot(d.x - ox, d.y - oy), go = sp > 0.004 ? 1 : 0; if (sp > 0.002) { let dd = Math.atan2(d.x - ox, d.y - oy) - d.th; dd = Math.atan2(Math.sin(dd), Math.cos(dd)); d.th += dd * Math.min(1, dt * 5); d.ph += sp / (0.11 * d.size); }
      q.setFromEuler(E.set(0, -d.th, 0)); B.compose(V.set(d.x, 0, -d.y), q, SC.set(d.size, d.size, d.size));
      const hy = d.sniff > 0 && !go ? 0.2 : 0.47;
      put(DG.body, j, 0, 0.36, 0); put(DG.head, j, 0, hy, -0.30); put(DG.snout, j, 0, hy - 0.03, -0.39); put(DG.ears, j * 2, -0.07, hy + 0.07, -0.27); put(DG.ears, j * 2 + 1, 0.07, hy + 0.07, -0.27);
      put(DG.tail, j, 0, 0.42, 0.24, -0.7 + 0.35 * Math.sin(st.t * 9 + j));
      [[-0.07, -0.17, 0], [0.07, -0.17, Math.PI], [-0.07, 0.17, Math.PI], [0.07, 0.17, 0]].forEach((l, k) => put(DG.legs, j * 4 + k, l[0], 0.29, l[1], 0.55 * Math.sin(d.ph + l[2]) * go));
      // leash: owner's hand -> collar (world space)
      pA.set(wx + c2 * 0.24 * d.side - s * -0.1, 0.86 * w.sc, -(wy - s * 0.24 * d.side + c2 * 0.1)); pB.set(d.x + Math.sin(d.th) * 0.2 * d.size, 0.45 * d.size, -(d.y + Math.cos(d.th) * 0.2 * d.size));
      V.copy(pA).add(pB).multiplyScalar(0.5); q.setFromUnitVectors(UP, V2.copy(pB).sub(pA).normalize()); R.compose(V, q, SC.set(1, pA.distanceTo(pB), 1)); DG.leash.setMatrixAt(j, R);
    });
    for (const o of ALL) o.instanceMatrix.needsUpdate = true;
  }
  return { SK, UMBG, armOf, raise, clothe, maskOf, update, W, umb, dress, ring: () => { bellT = 3; }, rung: () => bellT > 0 };
})();

// ---------------------------------------------------------------- traffic in the whole town: driving and parked cars, cyclists and pedestrians.
// A fixed number of road users lives around the player; those left behind are moved to a street further ahead.
const VIEW = { f: new THREE.Frustum(), m: new THREE.Matrix4(), s: new THREE.Sphere(new THREE.Vector3(), 1.6), update() { camera.updateMatrixWorld(); this.f.setFromProjectionMatrix(this.m.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse)); }, sees(x, y, r = 1.6) { this.s.center.set(x, 1, -y); this.s.radius = r; return this.f.intersectsSphere(this.s); } };
const TRAFFIC = (() => {
  const NC = 34, NBUS = 4, NB = 14, NP = 44, NPARK = 230, R_CAR = 330, R_BIKE = 260, R_PED = 150, PARK_R = 210, CEN = 205;
  const rnd = Math.random, WID = [9, 7.5, 6, 3.4, 3, 2.6, 1.8, 6, 3.2, 6, 1.8];
  // ---- network
  const E = [], out = Array.from({ length: D.net.nn }, () => []);
  { const a = D.net.edges; let i = 0; while (i < a.length) { const e = { c: a[i], f: a[i + 1], sp: a[i + 2] / 3.6, a: a[i + 3], b: a[i + 4], pts: [], cum: [0] }, n = a[i + 5]; i += 6; let x = 0, y = 0;
      for (let k = 0; k < n; k++) { x += a[i++]; y += a[i++]; e.pts.push([x / 10, y / 10]); if (k) e.cum.push(e.cum[k - 1] + Math.hypot(e.pts[k][0] - e.pts[k - 1][0], e.pts[k][1] - e.pts[k - 1][1])); }
      e.L = e.cum[n - 1]; e.ow = e.f & 1; e.name = D.net.names[D.net.en[E.length]]; const id = E.push(e) - 1; out[e.a].push([id, 0]); out[e.b].push([id, 1]); } }
  const ok = { car: (e, d) => e.f & (d ? 4 : 2), bike: (e, d) => e.f & (d ? 16 : 8), bus: (e, d) => busOK.has(e.id * 2 + d), ped: e => (e.f & 32) && e.c !== 3 && e.c !== 4 && !(e.f & 64) };
  // buses keep to the main streets: directed edges of class 0-1 from which one can drive on for ever without a dead end or a U-turn
  const busOK = new Set(); E.forEach((e, i) => { e.id = i; for (const d of [0, 1]) if (e.c <= 1 && ok.car(e, d)) busOK.add(i * 2 + d); });
  for (let n = -1; n !== busOK.size;) { n = busOK.size; for (const k of [...busOK]) { const i = k >> 1, e = E[i]; if (!out[k & 1 ? e.a : e.b].some(([j, d]) => j !== i && busOK.has(j * 2 + d))) busOK.delete(k); } }
  const may = (g, e, d) => ok[g.bus ? 'bus' : g.kind](e, d);
  // the streets nearest to a point (not paths and tracks), each with the place along it
  const streets = (x, y) => { const l = []; for (const e of E) { if (e.c > 2 && e.c !== 7) continue; let b = 1e9, s = 0; for (let i = 1; i < e.pts.length; i++) { const p = e.pts[i - 1], q = e.pts[i], dx = q[0] - p[0], dy = q[1] - p[1], t = Math.max(0, Math.min(1, ((x - p[0]) * dx + (y - p[1]) * dy) / (dx * dx + dy * dy || 1))), d = Math.hypot(x - p[0] - t * dx, y - p[1] - t * dy); if (d < b) { b = d; s = e.cum[i - 1] + t * (e.cum[i] - e.cum[i - 1]); } } l.push([e, s, b]); } return l.sort((p, q) => p[2] - q[2]).slice(0, 60); };
  const deg = out.map(l => l.filter(([i]) => E[i].f & 6).length);
  const GC = 150, cells = new Map(), ck = (x, y) => Math.floor(x / GC) * 4096 + Math.floor(y / GC);
  E.forEach((e, i) => { const p = at(e, e.L / 2), k = ck(p[0], p[1]); (cells.get(k) || cells.set(k, []).get(k)).push(i); e.mx = p[0]; e.my = p[1]; });
  function at(e, s) { s = Math.max(0, Math.min(e.L, s)); let i = 1; while (i < e.cum.length - 1 && e.cum[i] < s) i++; const a = e.pts[i - 1], b = e.pts[i], f = (s - e.cum[i - 1]) / ((e.cum[i] - e.cum[i - 1]) || 1); return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f]; }
  const offset = (kind, e, g) => kind === 'car' ? (e.ow ? 0 : [2.2, 1.65, 1.1][e.c]) : kind === 'bike' ? [3.9, 3.2, 1.55, 0, 0, 0.6, 0, 0][e.c] : g.side * ([5.4, 4.7, 4.25, 0, 0, 0.95, 0.4, 1.8][e.c] + g.jit);

  // ---- traffic lights: two phases per junction (0 = main road, 1 = side road), Danish order: red, red + yellow, green, yellow. D.net.sig comes from kilde/prep_net.py
  const SIG = D.net.sig, GREEN = [18, 12], YEL = 4, ALLRED = 3, CYC = GREEN[0] + GREEN[1] + 2 * (YEL + ALLRED), lights = new Map(); let sigT = Math.random() * CYC;
  SIG.forEach(J => { for (let i = 0; i < J.st.length; i += 5) { const k = J.st[i] * 2 + J.st[i + 1]; (lights.get(k) || lights.set(k, []).get(k)).push({ s: J.st[i + 2] / 10, J, g: J.st[i + 3], who: J.st[i + 4] }); } });      // who: 1 car, 2 bicycle, 4 and 8 pedestrian on the right and left side
  const since = (J, g) => (((sigT + J.off - (g ? GREEN[0] + YEL + ALLRED : 0)) % CYC) + CYC) % CYC;                          // seconds since this phase last turned green
  const lampOf = (J, g) => { const t = since(J, g); return t < GREEN[g] ? 'g' : t < GREEN[g] + YEL ? 'y' : t > CYC - 1.5 ? 'ry' : 'r'; }, walkOf = (J, g) => since(J, g) < GREEN[g] - 6;      // pedestrians get red early, so that they are across in time
  const maskOf = g => g.kind === 'car' ? 1 : g.kind === 'bike' ? 2 : g.side > 0 ? 4 : 8;
  function redGap(g) { const fr = g.bus ? 6.2 : g.kind === 'car' ? 2.3 : 1; for (const l of g.L) { const d = l.i - g.s - fr; if (d < -.7) continue; const c = lampOf(l.J, l.g); if (c === 'g' || (c === 'y' && (d < g.v * g.v / 15 || d < Math.min(g.v * g.v / 6, g.v * (GREEN[l.g] + YEL - since(l.J, l.g)))))) continue; return [Math.max(0, d), l.i]; } return [1e9, 1e9]; }      // metres to the stop line of the first light that says stop

  // ---- a path is a row of points 1 m apart: along the lane of one edge, then a smooth curve through the junction into the next
  const TRIM = { car: [8, 7, 6.5], bike: [4, 4, 4, 3, 3, 2.5, 1, 2], ped: [2.2, 2.2, 2.2, 1, 1, 1, .8, 1] };
  function lane(g, e, d) { const t = Math.min(e.L * 0.38, TRIM[g.kind][e.c]), o = offset(g.kind, e, g), P = [], n = Math.max(1, Math.round(e.L - 2 * t));
    for (let k = 0; k <= n; k++) { let s = t + (e.L - 2 * t) * k / n; if (d) s = e.L - s; const p = at(e, s), a = at(e, s - 1.5), b = at(e, s + 1.5), L = (Math.hypot(b[0] - a[0], b[1] - a[1]) || 1) * (d ? -1 : 1), tx = (b[0] - a[0]) / L, ty = (b[1] - a[1]) / L;
      let q = [p[0] + ty * o, p[1] - tx * o]; if (g.kind !== 'car') for (const f of [0.85, 0.7, 0.5, 0.25, 0]) { if (!blocked(q[0], q[1])) break; q = [p[0] + ty * o * f, p[1] - tx * o * f]; }
      if (g.kind === 'ped') q = TOWN.LEVEL.UND.walk(q[0], q[1]);
      P.push([q[0], q[1], tx, ty]); } return P; }
  function add(g, x, y, v) { g.X.push(x); g.Y.push(y); g.V.push(v); }
  function append(g, id, d) { const e = E[id], P = lane(g, e, d), v = Math.min(e.sp || 9, Math.hypot(e.mx, e.my) < 230 ? 8.4 : 99), n0 = g.X.length;
    if (n0) { const lx = g.X[n0 - 1], ly = g.Y[n0 - 1], [qx, qy, qtx, qty] = P[0], D2 = Math.hypot(qx - lx, qy - ly), h = D2 * 0.42, n = Math.max(1, Math.round(D2 * 1.05));
      for (let k = 1; k < n; k++) { const t = k / n, u = 1 - t, b0 = u * u * u, b1 = 3 * u * u * t, b2 = 3 * u * t * t, b3 = t * t * t; let x = b0 * lx + b1 * (lx + g.tx * h) + b2 * (qx - qtx * h) + b3 * qx, y = b0 * ly + b1 * (ly + g.ty * h) + b2 * (qy - qty * h) + b3 * qy; if (g.kind !== 'car' && blocked(x, y)) { const c = e.pts[d ? e.pts.length - 1 : 0]; for (const f of [.2, .4, .6, .8, 1]) { const u2 = x + (c[0] - x) * f, w2 = y + (c[1] - y) * f; if (!blocked(u2, w2)) { x = u2; y = w2; break; } } } add(g, x, y, v); }
      const nd = d ? e.b : e.a; g.J.push({ n: nd, i0: n0 - 1, i1: g.X.length, ein: g.last[0], eout: id, big: deg[nd] > 2 }); if (g.kind === 'car') { const j = g.J[g.J.length - 1]; j.q = []; j.bus = g.bus; for (let k = j.i0; k < j.i1; k++) j.q.push([g.X[k], g.Y[k]]); } }
    for (const l of lights.get(id * 2 + d) || []) if (l.who & maskOf(g)) { const t = Math.min(e.L * 0.38, TRIM[g.kind][e.c]); g.L.push({ i: g.X.length + Math.max(0, Math.min(P.length - 1, (l.s - t) / (e.L - 2 * t) * (P.length - 1))), J: l.J, g: l.g, e: id }); }
    for (const p of P) add(g, p[0], p[1], v); g.tx = P[P.length - 1][2]; g.ty = P[P.length - 1][3]; g.last = [id, d];
    if (g.kind !== 'ped') { const acc = g.bus ? 1.3 : g.kind === 'car' ? 2.3 : 2.6, X = g.X, Y = g.Y; for (let i = Math.max(2, n0 - 3); i < X.length - 2; i++) { let a = Math.atan2(X[i + 2] - X[i], Y[i + 2] - Y[i]) - Math.atan2(X[i] - X[i - 2], Y[i] - Y[i - 2]); a = Math.abs(Math.atan2(Math.sin(a), Math.cos(a))) / 2; g.V[i] = Math.min(g.V[i], Math.sqrt(acc / Math.max(a, 1e-3))); }
      for (let i = X.length - 2; i >= Math.max(0, n0 - 40); i--) g.V[i] = Math.min(g.V[i], Math.sqrt(g.V[i + 1] ** 2 + 3.2)); } }
  function extend(g) { while (g.X.length - g.s < 55) { const e = E[g.last[0]], nd = g.last[1] ? e.a : e.b, c = out[nd].filter(([i, d]) => i !== g.last[0] && may(g, E[i], d) && (g.kind !== 'ped' || Math.hypot(E[i].mx, E[i].my) > CEN));
      if (!c.length) { if (g.kind !== 'ped') return false; append(g, g.last[0], 1 - g.last[1]); continue; }
      const w = c.map(([i, d]) => { const o = E[i], p = at(o, d ? o.L - 4 : 4), q = o.pts[d ? o.pts.length - 1 : 0], L = Math.hypot(p[0] - q[0], p[1] - q[1]) || 1; return (0.35 + Math.max(0, (p[0] - q[0]) / L * g.tx + (p[1] - q[1]) / L * g.ty)) * (g.kind === 'car' ? [2.5, 1.8, 1][o.c] : 1); });
      let r = rnd() * w.reduce((a, b) => a + b, 0), k = 0; while (k < w.length - 1 && (r -= w[k]) > 0) k++; append(g, c[k][0], c[k][1]); }
    if (g.s > 160) { const n = 120; g.X.splice(0, n); g.Y.splice(0, n); g.V.splice(0, n); g.s -= n; g.J = g.J.filter(j => (j.i0 -= n, j.i1 -= n, j.i1 > -20)); g.L = g.L.filter(l => (l.i -= n) > -5); } return true; }
  const pos = (g, s, k = 0) => { s = Math.max(0, Math.min(g.X.length - 1.001, s)); const i = Math.floor(s), f = s - i; return k ? g.Y[i] + (g.Y[i + 1] - g.Y[i]) * f : g.X[i] + (g.X[i + 1] - g.X[i]) * f; };
  function place(g) { const L = g.bus ? 2.95 : g.kind === 'car' ? 1.35 : g.kind === 'bike' ? 0.6 : 0.5, ax = pos(g, g.s - L), ay = pos(g, g.s - L, 1), bx = pos(g, g.s + L), by = pos(g, g.s + L, 1), th = Math.atan2(bx - ax, by - ay);
    if (g.fresh) g.th = th; else { const d = th - g.th; g.th += Math.atan2(Math.sin(d), Math.cos(d)) * (g.kind === 'ped' ? 0.2 : 0.6); } g.fresh = false; g.x = (ax + bx) / 2 - Math.cos(g.th) * g.lat; g.y = (ay + by) / 2 + Math.sin(g.th) * g.lat; const z0 = g.z; if (g.lift !== null) { g.z = TOWN.LEVEL.start(g.x, g.y, g.lift); g.lift = null; g.pit = 0; } else { const z = TOWN.LEVEL.step(g.x, g.y, g.z); if (z !== null) g.z = z; else if (TOWN.LEVEL.UND.find(g.x, g.y)) g.z = TOWN.LEVEL.near(g.x, g.y, g.z); const ds = g.s - g.s0; if (ds > .003) g.pit += (Math.atan2(g.z - z0, ds) - g.pit) * .15; } g.s0 = g.s; }
  function spawn(g, first) { const R = g.kind === 'car' ? R_CAR : g.kind === 'bike' ? R_BIKE : R_PED, c = []; let tot = 0; unlock(g); g.on = false;
    for (let i = Math.floor((st.x - R) / GC); i <= Math.floor((st.x + R) / GC); i++) for (let j = Math.floor((st.y - R) / GC); j <= Math.floor((st.y + R) / GC); j++) for (const id of cells.get(i * 4096 + j) || []) { const e = E[id];
      if (!(may(g, e, 0) || may(g, e, 1)) || (g.kind === 'ped' && Math.hypot(e.mx, e.my) < CEN + 5)) continue; if (Math.hypot(e.mx - st.x, e.my - st.y) > R) continue; tot += e.L * (g.kind === 'car' ? [2.6, 2, 1][e.c] : g.kind === 'ped' ? [1, 1.2, 1.2, 0, 0, .6, .5, 2][e.c] : 1); c.push([tot, id]); }
    if (!c.length) return false; const near = first ? 14 : R * 0.45;
    for (let t = 0; t < 14; t++) { const r = rnd() * tot, id = c.find(q => q[0] >= r)[1], e = E[id], d = may(g, e, 0) && (rnd() < .5 || !may(g, e, 1)) ? 0 : 1; if (!may(g, e, d)) continue;
      Object.assign(g, { X: [], Y: [], V: [], J: [], L: [], s: 0, queue: false, last: null, lat: 0, latT: 0, stuck: 0, ghost: 0, jam: 0, hx: 0, hy: 0, retreat: 0, hold: 0, jb: null, me: false, fresh: true, lift: !!(e.f & 128), s0: 0, z: 0, pit: 0, wait: 0, dx: 0, dy: 0 }); if (g.kind === 'ped') { g.side = rnd() < .5 ? 1 : -1; g.jit = rnd() * 0.35; } append(g, id, d); g.s = g.bus ? 7 + rnd() * Math.max(0, g.X.length - 9) : 1.5 + rnd() * Math.max(0, g.X.length - 4); if (!extend(g)) continue; place(g); if (g.kind !== 'ped' && g.L.some(l => l.i > g.s - 1 && l.i < g.s + 32 && lampOf(l.J, l.g) !== 'g')) continue;
      const dist = Math.hypot(g.x - st.x, g.y - st.y); if (dist < near || dist > R) continue; if (!first && t < 11 && VIEW.sees(g.x, g.y, g.bus ? 7 : 3)) continue;
      if (g.kind === 'ped' ? blocked(g.x, g.y) : CARS.concat(BIKES).some(o => o !== g && o.on && Math.hypot(o.x - g.x, o.y - g.y) < (g.bus || o.bus ? 20 : 12))) continue;
      if (g.kind === 'car' && PED.W.some(w => Math.hypot(w.x - g.x, w.y - g.y) < (g.bus ? 8 : 3))) continue; g.v = g.kind === 'ped' ? g.pace : g.V[Math.floor(g.s)] * 0.8; g.on = true; return true; }
    return false; }

  // ---- junctions: one stream at a time (same approach, or straight against each other)
  const locks = new Map(), fits = (a, b) => { const near = a.bus || b.bus ? 9 : 4.2; if (a.ein === b.ein && a.eout === b.eout) return true; for (const p of a.q) for (const r of b.q) if ((p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2 < near) return a.ein === b.ein; return true; };
  function unlock(g) { for (const [n, l] of locks) { const k = l.findIndex(q => q.g === g); if (k >= 0) l.splice(k, 1); if (!l.length) locks.delete(n); } }
  // is there room for the whole car on the other side? If not it waits at the line, so that nobody comes to a stand in the middle of the junction
  function full(g, j) { const l = locks.get(j.n) || [], me = l.findIndex(q => q.g === g), first = l.filter((q, k) => q.g !== g && q.j.eout === j.eout && (me < 0 || k < me)).length, a = j.i1, b = Math.min(g.X.length - 1, a + (g.bus ? 13 : 6) + 6 * Math.min(2, first));
    for (const c of CARS) { if (c === g || !c.on || c.v > 1.5 || Math.abs(c.x - g.x) > 70 || Math.abs(c.y - g.y) > 70 || Math.abs(c.z - g.z) > 2) continue; const r = c.bus ? 5.1 : 1.35, sn = Math.sin(c.th), cs = Math.cos(c.th);
      for (let i = a; i <= b; i++) { const dx = g.X[i] - c.x, dy = g.Y[i] - c.y, al = Math.max(-r, Math.min(r, dx * sn + dy * cs)); if ((dx - sn * al) ** 2 + (dy - cs * al) ** 2 < 2.7) return c; } } return null; }
  const free1 = (n, f) => { const l = locks.get(n); if (!l) return; const k = l.filter(q => !f(q)); if (k.length) locks.set(n, k); else locks.delete(n); };
  function junction(g, dt, stop) { g.jb = null; let gap = 1e9; const big = g.J.filter(j => j.big); for (let k = 0; k < big.length; k++) { const j = big[k], has = () => (locks.get(j.n) || []).some(q => q.j === j), drop = o => free1(o.n, q => q.j === o);
      if (g.s - (g.bus ? 6.5 : 2.4) > j.i1) { drop(j); continue; } if (j.i0 >= stop - 1.5 && g.s < j.i0) { drop(j); break; }      // a red light comes first, and whoever waits there reserves nothing
      const d = j.i0 - g.s - (g.bus ? 5.6 : 1.6), mine = has(); if (mine && (d < .2 || d < g.v * g.v / 8)) continue; if (d > g.v * g.v / 5 + 5) break;
      const set = [j]; while (big[k + 1] && big[k + 1].i0 < stop - 1.5 && big[k + 1].i0 - set[set.length - 1].i1 < 8 && set.length < 4) set.push(big[++k]);
      const others = o => (locks.get(o.n) || []).filter(q => q.g !== g && !fits(q.j, o)), exit = d < -3 ? null : full(g, set[set.length - 1]), room = !exit;
      if (room && (mine || d < -3 || set.every(o => others(o).every(q => g.wait > 9 && q.g.s < q.j.i0 - 1.6)))) { for (const o of set) { const L = locks.get(o.n) || []; if (!L.some(q => q.j === o)) L.push({ g, j: o }); locks.set(o.n, L); } g.wait = 0; if (mine) continue; }
      else { g.jb = exit; for (const o of set) { if (!g.jb) { const q = others(o)[0]; g.jb = q ? q.g : null; } drop(o); } gap = Math.min(gap, Math.max(0, d)); if (g.v < 0.3) g.wait += dt; } break; }
    return gap; }

  // ---- who is in the way? obstacles are circles; the lane ahead is walked metre by metre
  let OB = [];
  function obstacles() { OB = []; const push = (x, y, r, th, v, k, g) => OB.push({ z: g ? g.z || 0 : k === 'me' ? st.z : 0, x, y, r, vx: Math.sin(th) * v, vy: Math.cos(th) * v, v, k, g });
    for (const c of CARS) if (c.on) for (const o of c.bus ? [-5.1, -3.4, -1.7, 0, 1.7, 3.4, 5.1] : [-1.35, 0, 1.35]) push(c.x + Math.sin(c.th) * o, c.y + Math.cos(c.th) * o, c.bus ? 1.1 : 0.85, c.th, c.v, 'car', c);
    for (const b of BIKES) if (b.on) push(b.x, b.y, 0.42, b.th, b.v, 'bike', b); push(st.x, st.y, 0.6, st.th, st.v * (st.rate || 1), 'me', null); push(st.x + Math.sin(st.th) * .8, st.y + Math.cos(st.th) * .8, 0.6, st.th, st.v, 'me', null);
    for (const p of PEDS) if (p.on) push(p.x + p.dx, p.y + p.dy, 0.3, p.th, p.v, 'ped', p); for (const w of PED.W) if (Math.hypot(w.x - st.x, w.y - st.y) < R_CAR) push(w.x + w.dx, w.y + w.dy, 0.28, w.th, w.mv ? 1.2 : 0, 'ped', null); }
  function ahead(g) { const car = g.kind === 'car', big = g.bus ? 4 : 0, hw = g.bus ? 1.3 : car ? 0.95 : 0.35, fr = big + (car ? 1.2 : 0.55), look = big + Math.min(30, g.v * g.v / 5 + 7), sn = Math.sin(g.th), cs = Math.cos(g.th); const slope = Math.min(.55, 1.4 / Math.max(1, g.v)); let best = 1e9, bv = 0; g.by = null; g.me = false; g.close = false; g.slow = false; g.oncoming = false; g.oL = 1e9;
    for (const o of OB) { if (o.g === g || Math.abs(o.z - g.z) > 2) continue; const dx = o.x - g.x, dy = o.y - g.y, d2 = dx * dx + dy * dy; if (d2 > 2600) continue; const al = dx * sn + dy * cs, la = dx * cs - dy * sn, dir = (o.vx * sn + o.vy * cs);
      if (car) { if ((o.k === 'me' || (o.k === 'bike' && dir > -0.6)) && al > -4.5 - big && al < (big ? 14 : 0) + (dir < -.6 ? 32 : 18) && Math.abs(la - g.lat) < (big ? 2.7 : 2.2) && la - g.lat < g.oL) { g.slow = true; g.oL = la - g.lat; g.oD = dir; } if (o.k === 'car' && dir < -1 && al > -3 && al < 50 && la < 0.5 && la > -5) g.oncoming = true; }
      if (car && o.k === 'me' && al > 1.2 + big && al < 4.6 + big && Math.abs(la) < (big ? 2 : 1.6)) g.close = al < 3.1 + big ? 2 : g.close || 1;
      if (d2 > (look + 3) ** 2 || al < -1) continue; if (g.ghost > 0 && o.k !== 'me' && o.k !== 'car') continue;
      const rr = (o.r + hw) ** 2; for (let j = fr + 0.4; j < look; j += 1) { const i = Math.min(g.X.length - 2, Math.floor(g.s + j)); let tx = g.X[i + 1] - g.X[i], ty = g.Y[i + 1] - g.Y[i]; const L = Math.hypot(tx, ty) || 1, lt = g.lat + Math.max(-j * slope, Math.min(j * slope, g.latT - g.lat)), px = g.X[i] - ty / L * lt, py = g.Y[i] + tx / L * lt; if ((px - o.x) ** 2 + (py - o.y) ** 2 < rr) { const gap = j - fr - 0.4; const gp = o.k === 'me' && car ? gap - (g.stuck > 3 ? g.bus ? .4 : 2 : 3.2) : gap; if (gp < best) { best = gp; g.by = o.g; g.me = o.k === 'me'; bv = Math.max(0, dir); } break; } } }
    return [best, bv]; }
  // a cyclist pulls out to the left of a slower one (or of you) when there is room, and back in again afterwards
  function passing(g, dt, vt) { const sn = Math.sin(g.th), cs = Math.cos(g.th), fast = Math.min(g.V[Math.floor(g.s)] * g.pace, g.top); let T = 0, slow = null;
    for (const o of OB) { if ((o.k !== 'bike' && o.k !== 'me') || o.g === g || Math.abs(o.z - g.z) > 2) continue; const dx = o.x - g.x, dy = o.y - g.y, al = dx * sn + dy * cs, oL = dx * cs - dy * sn - g.lat, dir = o.vx * sn + o.vy * cs;
      if (al < -2.5 || al > (g.lat > .2 ? 7 : 11) || Math.abs(oL) > (o.k === 'me' ? 1.3 : .9) || dir < -.3 || dir > fast - (g.lat > .2 ? .2 : .6) || (al < 0 && g.lat < .2)) continue; const t = Math.min(1.9, 1.3 - oL); if (t > T) { T = t; slow = o; } }
    if (slow && g.lat < .3) {      // only start where it is safe: no junction or red light just ahead, nothing coming, and nothing in the way out there
      if (g.J.some(j => j.big && j.i1 > g.s && j.i0 - g.s < 12) || redGap(g)[0] < 18) T = 0;
      for (const o of OB) { if (!T) break; if (o.g === g || o.g === slow.g || o.k === 'ped' || Math.abs(o.z - g.z) > 2) continue; const dx = o.x - g.x, dy = o.y - g.y, al = dx * sn + dy * cs, la = dx * cs - dy * sn + T - g.lat, dir = o.vx * sn + o.vy * cs;
        if (Math.abs(la) < (o.k === 'car' ? 1.7 : 1) && al > (o.k === 'car' ? -9 : -3) && al < (dir < -.5 ? 35 : 9)) T = 0; }
      for (let j = 2; T && j < 14; j += 2) { const i = Math.min(g.X.length - 2, Math.floor(g.s + j)), tx = g.X[i + 1] - g.X[i], ty = g.Y[i + 1] - g.Y[i], L = Math.hypot(tx, ty) || 1; if (blocked(g.X[i] - ty / L * T, g.Y[i] + tx / L * T)) T = 0; } }
    g.latT = T; g.lat += Math.max(-.9 * dt, Math.min(1.1 * dt, T - g.lat)) * Math.min(1, g.v * .7); return T ? Math.min(g.V[Math.floor(g.s)] * g.pace * 1.1, g.top * 1.15) : vt; }
  // ---- deadlocks: whoever stands still points at the one it waits for. Goes the chain in a ring, nobody will ever move by themselves, so one of them has to back out
  const ME = { me: true }, idleFar = g => Math.hypot(g.x - st.x, g.y - st.y), unseen = g => idleFar(g) > 12 && !VIEW.sees(g.x, g.y, g.bus ? 7 : 3);
  const waitsFor = g => { if (g === ME) { const b = st.demo && Math.abs(st.v) < .3 && DEMO.why.by; return b ? b.c || b : null; } if (g.kind === 'ped' || g.queue || g.v > .15) return null; return g.me ? ME : g.by || g.jb; };
  function behind(g) { const f = g.bus ? 7.6 : g.kind === 'car' ? 3.6 : 1.3, x = g.x - Math.sin(g.th) * f, y = g.y - Math.cos(g.th) * f, r = g.kind === 'bike' ? .4 : 1; return !OB.some(o => o.g !== g && Math.abs(o.z - g.z) < 2 && (o.x - x) ** 2 + (o.y - y) ** 2 < (o.r + r) ** 2); }
  let knotT = 0;
  function knots(dt) { if ((knotT += dt) < .5) return; const step = knotT; knotT = 0;
    for (const g of CARS.concat(BIKES)) { if (!g.on) continue; if (g.queue || Math.hypot(g.x - g.hx, g.y - g.hy) > 6) { g.jam = 0; g.hx = g.x; g.hy = g.y; } else g.jam += step; }
    const seen = new Set(); for (const g0 of CARS.concat(BIKES)) { if (!g0.on || g0.v > .15 || g0.stuck < 3 || seen.has(g0)) continue; const way = []; let g = g0; while (g && !way.includes(g) && !seen.has(g)) { way.push(g); g = waitsFor(g); } for (const q of way) seen.add(q); if (!g || !way.includes(g)) continue;
      const ring = way.slice(way.indexOf(g)).filter(q => q !== ME); if (!ring.length || ring.some(q => q.retreat > 0 || q.hold > 0)) continue;
      const inside = q => q.J.some(j => j.big && j.i0 < q.s && j.i1 > q.s), c = ring.filter(q => q.s > 6 && behind(q)).sort((a, b) => Math.abs(b.lat) - Math.abs(a.lat) > .4 ? 1 : Math.abs(a.lat) - Math.abs(b.lat) > .4 ? -1 : inside(a) - inside(b))[0];
      if (c && ring.every(q => q.jam < 24)) c.retreat = c.kind === 'car' ? 7 : 2.5; else { const l = ring.filter(q => q.jam > 12).sort((a, b) => unseen(b) - unseen(a) || idleFar(b) - idleFar(a))[0]; if (l && (unseen(l) || l.jam > 18)) spawn(l); } }
    for (const g of CARS.concat(BIKES)) if (g.on && !g.me && g.jam > (unseen(g) ? 25 : 60)) { spawn(g); break; } }
  function drive(g, dt) { const car = g.kind === 'car'; if (!extend(g) || Math.hypot(g.x - st.x, g.y - st.y) > (car ? R_CAR : R_BIKE) * 1.15) { spawn(g); return; }
    const [gap, ov] = ahead(g), A = car ? 2.6 : 1.8; let vt = Math.min(g.V[Math.floor(g.s)] * g.pace, car ? 99 : g.top);
    if (g.retreat > 0) { if (g.s > 4 && behind(g)) { const d = 1.4 * dt; g.retreat -= d; g.s -= d; g.roll -= d; g.v = 0; g.brake = false; g.latT = 0; g.lat -= Math.sign(g.lat) * Math.min(Math.abs(g.lat), .5 * dt); for (const j of g.J) if (g.s < j.i0) free1(j.n, q => q.j === j); if (g.retreat <= 0) { g.hold = 4; g.stuck = 0; } place(g); return; } g.retreat = 0; g.hold = 4; g.stuck = 0; }
    if (g.hold > 0) { g.hold -= dt; vt = 0; }
    if (g.ghost > 0) { g.ghost -= dt; vt = Math.min(vt, 2.2); }
    if (g.tight) vt = Math.min(vt, 5);      // close past a cyclist: take it easy
    if (!car) vt = passing(g, dt, vt);
    const keep = car ? 1.3 : 0.6; if (gap < 1e8) vt = Math.min(vt, Math.sqrt(Math.max(0, ov * ov * 0.9 + 2 * A * (gap - keep)))); const [rg, stop] = redGap(g); if (rg < 1e8) vt = rg < .5 ? 0 : Math.min(vt, Math.sqrt(2 * A * (rg - .4))); const inJ = g.J.some(j => j.big && j.i0 < g.s && j.i1 > g.s);      // nobody queues for a light from inside a junction, and a queue is one behind the other
    g.qd = inJ ? 99 : rg < 3 ? 0 : gap < 6 && !!g.by && g.by.queue && Math.cos(g.by.th - g.th) > .5 ? g.by.qd + 1 : 99; g.queue = g.v < 1.5 && g.qd < 12;      // counted from the light, so that two cars cannot queue behind each other for ever
    if (car) { const jg = junction(g, dt, stop); if (jg < 1e8) vt = Math.min(vt, Math.sqrt(2 * A * Math.max(0, jg - 0.4))); }
    if (car) { if (g.close === 2) vt = 0; if (g.close && g.stuck > 2.5) g.back = 1; if (!g.close) g.back = 0; if (g.back && g.s > 4 && !CARS.some(q => q !== g && q.on && (q.bus || g.bus ? inBox(q, g.x - Math.sin(g.th) * (g.bus ? 8 : 4.6), g.y - Math.cos(g.th) * (g.bus ? 8 : 4.6), 2) : Math.hypot(q.x - (g.x - Math.sin(g.th) * 4.6), q.y - (g.y - Math.cos(g.th) * 4.6)) < 2.3))) { g.v = 0; g.s -= .9 * dt; g.roll -= .9 * dt; g.brake = false; place(g); return; } }
    g.brake = vt < g.v - 0.25 || (g.v < 0.2 && vt < 0.4); g.v += Math.max(-7.5 * dt, Math.min((g.bus ? 1.2 : car ? 2.2 : 1.1) * dt, vt - g.v)); if (g.v < 0.02) g.v = 0;
    if (car && g.v < 1) { const o = CARS.find(q => q !== g && q.on && (q.bus ? inBox(q, g.x, g.y, .5) : !g.bus && Math.hypot(q.x - g.x, q.y - g.y) < 2.4)); if (o && Math.abs(o.z - g.z) < 2 && Math.hypot(g.x - st.x, g.y - st.y) > (VIEW.sees(g.x, g.y, 3) ? 60 : 12)) { spawn(g); return; } }
    if (g.queue) g.stuck = 0; if (g.v < 0.15) { g.stuck += dt; if (g.stuck > 9 && Math.hypot(g.x - st.x, g.y - st.y) > 40 && !VIEW.sees(g.x, g.y, 3)) { spawn(g); return; } if (g.stuck > 22 && g.ghost <= 0) { g.ghost = 5; g.stuck = 10; } } else if (g.v > 1.5) g.stuck = 0;
    if (car) { const e = E[g.last[0]]; const nj = g.J.find(j => j.big && j.i1 > g.s), mouth = nj && nj.i0 > g.s && nj.i0 - g.s < 12 && g.lat < 1 && (locks.get(nj.n) || []).some(q => q.g !== g && !fits(q.j, nj));      // never pull out in front of a junction that is taken
      const room = e.ow ? 1.4 : [1.5, 1.3, 0.55][e.c], need = (g.bus ? 2.1 : 1.7) + (g.stuck > 5 ? .5 : 0); let T = 0, tight = false; if (g.slow) { if (g.oL + need <= room) T = -Math.max(0, g.oL + need); else if (mouth) T = 0; else if (((!g.oncoming || (g.stuck > 8 && need - g.oL < 1.6)) && g.oD > -.6 && !(nj && nj.i0 - g.s < 12 && g.v > 1)) || g.lat > 1) T = Math.max(0, Math.min(3.3, need - g.oL)); else if (g.oncoming && g.oD > -.6 && !g.bus && !(nj && nj.i0 - g.s < 12 && g.v > 1)) { const stay = e.ow ? 0 : 2 * [2.2, 1.65, 1.1][e.c] - 2; if (1.6 - g.oL <= stay) { T = Math.max(0, Math.min(stay, need - g.oL)); tight = T < need - g.oL; } } } if (g.oncoming && g.stuck > 4 && g.lat > .5) T = 0;      // nose to nose with the traffic the other way: give up and pull back in
      g.latT = T; g.tight = tight; g.lat += Math.max(-1.3 * dt, Math.min(1.6 * dt, g.latT - g.lat)) * Math.max(Math.min(1, g.v * .8), g.stuck > 3 && g.slow ? .2 : 0); }
    g.s += g.v * dt; g.roll += g.v * dt; place(g); }

  // ---- car bodies: a smooth lofted body, a glass cabin with pillars and roof, lamps, plates and wheels (no real makes)
  const mergeG = (list, colored) => { const pos = [], nor = [], col = [], idx = []; for (const [g, c] of list) { const b = pos.length / 3, p = g.attributes.position, n = g.attributes.normal; for (let i = 0; i < p.count; i++) { pos.push(p.getX(i), p.getY(i), p.getZ(i)); nor.push(n.getX(i), n.getY(i), n.getZ(i)); if (colored) col.push(...c); }
      if (g.index) for (let i = 0; i < g.index.count; i++) idx.push(b + g.index.getX(i)); else for (let i = 0; i < p.count; i++) idx.push(b + i); }
    const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); o.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); if (colored) o.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); o.setIndex(idx); return o; };
  const BX = (w, h, d, x, y, z, rx = 0, rz = 0) => { const g = new THREE.BoxGeometry(w, h, d); g.rotateX(rx); g.rotateZ(rz); g.translate(x, y, z); return g; };
  const loft = (rows, close) => { const pos = [], idx = [], n = rows[0].length; rows.forEach(r => r.forEach(p => pos.push(...p))); for (let i = 0; i + 1 < rows.length; i++) for (let k = 0; k + 1 < n; k++) { const a = i * n + k, b = a + 1, c = a + n, d = c + 1; idx.push(a, c, b, b, c, d); }
    if (close) for (const [r, s] of [[0, 1], [rows.length - 1, 0]]) { const o = pos.length / 3; rows[r].forEach(p => pos.push(...p)); for (let k = 1; k + 1 < n; k++) s ? idx.push(o, o + k, o + k + 1) : idx.push(o, o + k + 1, o + k); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; };
  const BLK = [.012, .012, .014], GLS = [.018, .026, .032], GRY = [.10, .10, .11];
  // L length, W half width, H height, bh bonnet height, belt, cabin: base front/rear, roof front/rear (z, forward is negative), wb wheel positions, van
  const TYPES = [{ n: 'hatch', L: 4.05, W: .87, H: 1.46, bh: .88, belt: .96, c: [-.98, 1.86, -.18, 1.42], wb: [-1.25, 1.3] }, { n: 'estate', L: 4.62, W: .90, H: 1.46, bh: .86, belt: .95, c: [-1.08, 2.16, -.22, 1.76], wb: [-1.42, 1.38] },
    { n: 'suv', L: 4.45, W: .92, H: 1.66, bh: 1.02, belt: 1.10, c: [-1.08, 2.05, -.30, 1.66], wb: [-1.36, 1.34] }, { n: 'van', L: 5.2, W: .97, H: 2.02, bh: 1.12, belt: 1.22, c: [-1.75, 2.52, -1.02, 2.46], wb: [-1.62, 1.62], van: 1 }];
  function carGeo(t) { const h = t.L / 2, paint = [], rest = [], [z0, z3, z1, z2] = t.c, W = t.W;
    const top = z => z < -h + .12 ? t.bh - .26 : z < -h + .4 ? t.bh - .09 : z < z0 ? t.bh + (t.belt - t.bh) * (z + h - .4) / (z0 + h - .4) : z > h - .1 ? t.belt - .10 : t.belt, wid = z => W * (z < -h + .05 ? .80 : z < -h + .2 ? .91 : z < -h + .5 ? .975 : z > h - .05 ? .86 : z > h - .2 ? .95 : 1), bot = z => Math.abs(z) > h - .15 ? .33 : .24;
    const zs = [-h, -h + .1, -h + .2, -h + .45, -h + .7, (z0 - h + .7) / 2, z0, -.4, .4, 1.1, h - .45, h - .2, h - .08, h].sort((a, b) => a - b);
    const sec = z => { const w = wid(z), y = top(z), b = bot(z); const half = [[w * .90, b], [w * .985, b + .10], [w, .52], [w * .985, y - .16], [w * .945, y - .05], [w * .84, y], [w * .4, y + .025]]; return [...half.map(p => [p[0], p[1], z]), ...half.slice().reverse().map(p => [-p[0], p[1], z])]; };
    paint.push([loft(zs.map(sec).map(r => r.slice().reverse()), true)]); rest.push([BX(W * 1.7, .12, t.L - .5, 0, .24, 0), BLK]);
    const bw = W * .885, tw = W * (t.van ? .84 : .70), yb = t.belt - .03, yt = t.H - .05, q = (a, b, c, d) => loft([[a, b], [d, c]], false), g8 = [[-bw, yb, z0], [bw, yb, z0], [tw, yt, z1], [-tw, yt, z1], [-bw, yb, z3], [bw, yb, z3], [tw, yt, z2], [-tw, yt, z2]], glass = [q(g8[0], g8[1], g8[2], g8[3]), q(g8[5], g8[4], g8[7], g8[6]), q(g8[1], g8[5], g8[6], g8[2]), q(g8[4], g8[0], g8[3], g8[7])];
    const face = (g, x, z) => { const n = g.attributes.normal; if (n.getX(0) * x + n.getZ(0) * z < 0) { g.index.array.reverse(); g.computeVertexNormals(); } return g; }; face(glass[0], 0, -1); face(glass[1], 0, 1); face(glass[2], 1, 0); face(glass[3], -1, 0); if (t.van) { rest.push([glass[0], GLS]); paint.push([glass[1]], [glass[2]], [glass[3]]); } else glass.forEach(g => rest.push([g, GLS]));
    const roof = [0, .25, .5, .75, 1].map(f => { const z = z1 - .05 + (z2 - z1 + .12) * f, y = yt + .055 * Math.sin(Math.PI * (.12 + .76 * f)); return [[tw + .02, yt - .015, z], [tw - .02, y, z], [tw * .5, y + .02, z], [0, y + .025, z], [-tw * .5, y + .02, z], [-tw + .02, y, z], [-tw - .02, yt - .015, z]].reverse(); }); paint.push([loft(roof, true)]);
    const bar = (a, b, w) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), g = new THREE.BoxGeometry(.035, A.distanceTo(B), w); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(UP, B.clone().sub(A).normalize())); g.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2); return g; };
    for (const s of [-1, 1]) { const B = z => [s * bw, yb, z], P = z => [s * tw, yt, z]; paint.push([bar(B(z0 + .02), P(z1 + .02), .07)], [bar(B(z3 - .06), P(z2 - .05), t.van ? .1 : .13)]);
      if (t.van) { const g = q([s * (bw + .012), yb + .05, z0 + .35], [s * (bw + .012), yb + .05, z0 + 1.35], [s * (tw + .02), yt - .16, z0 + 1.35], [s * (tw + .02), yt - .16, z0 + .86]); rest.push([face(g, s, 0), GLS]); }
      else { const m = (z0 + z3) / 2 - .02; rest.push([bar(B(m), P(m + (z1 + z2 - z0 - z3) / 4), .07), BLK]); if (t.n !== 'hatch') paint.push([bar(B(z3 - .72), P(z2 - .52), .07)]); }
      for (const z of t.wb) { const d = new THREE.CircleGeometry(.385, 22, 0, Math.PI); d.rotateY(s * Math.PI / 2); d.translate(s * (W + .004), .32, z); rest.push([d, BLK]); rest.push([BX(.004, .1, .77, s * (W + .003), .28, z), BLK]); }
      rest.push([BX(.008, .008, .16, s * (W + .004), t.belt - .17, .1), GRY], [BX(.004, .5, .012, s * (W + .001), .55, .42), BLK]); paint.push([BX(.17, .12, .08, s * (W + .07), t.belt + .06, z0 + .42)]);
      rest.push([BX(.32, .13, .10, s * W * .66, t.bh - .20, -h + .115, 0, s * -.05), [.55, .58, .60]], [BX(.16, t.van ? .42 : .22, .08, s * W * .80, t.belt - .20, h - .06), [.30, .010, .010]]); }
    rest.push([BX(W * .9, .13, .05, 0, .60, -h + .015), BLK], [BX(W * 1.35, .12, .05, 0, .38, -h + .025), BLK], [BX(.50, .11, .02, 0, .44, -h - .01), [.72, .72, .70]], [BX(.50, .11, .02, 0, t.van ? .62 : .66, h + .006), [.72, .72, .70]], [BX(W * 1.5, .16, .04, 0, .36, h - .01), BLK]);
    return [mergeG(paint.map(p => [p[0], 0])), mergeG(rest, true)]; }
  const skyShine = (m, k) => { m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uHor: { value: HORIZON }, uZen: SKY.zen }); sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;varying vec3 vWn;').replace('#include <project_vertex>', '#include <project_vertex>\n{ mat4 im=modelMatrix;\n#ifdef USE_INSTANCING\n im=modelMatrix*instanceMatrix;\n#endif\n vWp=(im*vec4(transformed,1.)).xyz; vWn=mat3(im)*objectNormal; }');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uHor,uZen;varying vec3 vWp;varying vec3 vWn;').replace('#include <tonemapping_fragment>', `{ vec3 V=normalize(cameraPosition-vWp),Nw=normalize(vWn),Rr=reflect(-V,Nw); float F=${k[0]}+${k[1]}*pow(1.-clamp(dot(V,Nw),0.,1.),4.); vec3 sk=Rr.y>0.?mix(uHor,uZen,clamp(Rr.y*1.4,0.,1.)):mix(uHor*.35,vec3(.07),clamp(-Rr.y*3.,0.,1.)); gl_FragColor.rgb+=sk*F; }\n#include <tonemapping_fragment>`); }; return m; };
  const paintM = skyShine(new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.38, metalness: 0.1 }), ['.05', '.5']), restM = skyShine(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.35, side: THREE.DoubleSide }), ['.03', '.34']);
  const inst = (g, m, n, cast = true) => { const o = new THREE.InstancedMesh(g, m, n); o.frustumCulled = false; o.castShadow = cast; o.receiveShadow = true; o.count = 0; scene.add(o); return o; };
  const wheelG = (() => { const l = [], tyre = new THREE.CylinderGeometry(.32, .32, .20, 24); tyre.rotateZ(Math.PI / 2); l.push([tyre, [.018, .018, .02]]); for (const s of [-1, 1]) { const r = new THREE.CylinderGeometry(.215, .215, .012, 20); r.rotateZ(Math.PI / 2); r.translate(s * .100, 0, 0); l.push([r, [.05, .05, .055]]); for (let k = 0; k < 5; k++) { const b = new THREE.BoxGeometry(.014, .20, .055); b.translate(0, .105, 0); b.rotateX(k * Math.PI * .4); b.translate(s * .104, 0, 0); l.push([b, [.42, .43, .45]]); } } return mergeG(l, true); })();
  const TY = TYPES.map(t => { const [a, b] = carGeo(t); return { t, paint: inst(a, paintM, NC + NPARK), rest: inst(b, restM, NC + NPARK, false) }; }), wheels = inst(wheelG, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .7 }), (NC + NPARK + NBUS) * 4);
  // ---- the same four cars close up, from kilde/biler.py: sculpted body, everything on it painted in one picture (share of paint, glass, lamps in a second one)
  const FINE = (() => { const bin = (b, A) => { const s = atob(b), u = new Uint8Array(s.length); for (let i = 0; i < u.length; i++) u[i] = s.charCodeAt(i); return new A(u.buffer); }, P = D.cars.parts;
    const raw = o => ({ pos: Array.from(bin(o.pos, Int16Array), v => v / 1e4), nor: Array.from(bin(o.nor, Int8Array), v => v / 127), idx: Array.from(bin(o.idx, Uint16Array)), col: o.col && Array.from(bin(o.col, Uint8Array), v => (v / 255) ** 2), uv: o.uv && Array.from(bin(o.uv, Uint16Array), v => v / 65535) });
    const wheel = raw(P.wheel), mirror = raw(P.mirror), handle = raw(P.handle), NEAR = 60;
    const list = TYPES.map((t, k) => { const c = D.cars.types[k], b = raw(c), pos = b.pos, nor = b.nor, uv = b.uv, idx = b.idx, vk = new Array(pos.length / 3 * 4).fill(0);
      const add = (g, x, y, z, sx, white) => { const o = pos.length / 3, n = g.pos.length / 3; for (let i = 0; i < n; i++) { pos.push(g.pos[i * 3] * sx + x, g.pos[i * 3 + 1] + y, g.pos[i * 3 + 2] + z); nor.push(g.nor[i * 3] * sx, g.nor[i * 3 + 1], g.nor[i * 3 + 2]); uv.push(0, 0); const cl = g.col.slice(i * 3, i * 3 + 3), pt = white && cl[0] > .9; vk.push(...cl, pt ? 1 : 2); } for (let i = 0; i < g.idx.length; i += 3) idx.push(o + g.idx[i], o + g.idx[i + (sx < 0 ? 2 : 1)], o + g.idx[i + (sx < 0 ? 1 : 2)]); };
      const [z0, z3] = t.c, dz = t.van ? [z0 + 1.42] : [(z0 + z3) / 2 - .10, z3 - .62], hy = t.belt - .115;
      for (const s of [-1, 1]) { add(mirror, s * (t.W + .085), t.belt + .085, z0 + .52, s, 1); for (const d of dz) add(handle, s * (t.W * .985 - .006), hy, d - .17, s, 1);
        for (const wz of t.wb) { const R = c.arch - .004, l = { pos: [], nor: [], col: [], idx: [] }, n = 18; for (let i = 0; i <= n; i++) { const a = -.35 + (Math.PI + .7) * i / n, cz = Math.cos(a), sy = Math.sin(a); for (const x of [.50, t.W + .012 - .03 * Math.max(0, .5 - Math.abs(Math.abs(wz) - 1.3))]) { l.pos.push(x, .33 + R * sy, wz + R * cz); l.nor.push(0, -sy, -cz); l.col.push(.010, .010, .011); } if (i) { const q = i * 2; l.idx.push(q - 2, q - 1, q, q, q - 1, q + 1); } } const m = l.pos.length / 3; l.pos.push(.50, .33, wz); l.nor.push(1, 0, 0); l.col.push(.006, .006, .007); for (let i = 0; i < n; i++) l.idx.push(m, i * 2, i * 2 + 2); add(l, 0, 0, 0, s, 0); } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('vk', new THREE.Float32BufferAttribute(vk, 4)); g.setIndex(idx);
      const on = new THREE.InstancedBufferAttribute(new Float32Array(NEAR), 1); on.setUsage(THREE.DynamicDrawUsage); g.setAttribute('aOn', on);
      const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .4, side: THREE.DoubleSide }), u = { tCar: { value: tex('biler_farve', true) }, tKind: { value: tex('biler_slags', false) }, uArch: { value: new THREE.Vector3(t.wb[0], t.wb[1], c.arch) }, uHor: glassU.uHor, uZen: glassU.uZen, uLit: WX.lit };
      m.onBeforeCompile = sh => { Object.assign(sh.uniforms, u);
        sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 vk;attribute float aOn;varying vec4 vK;varying vec3 vL,vWp,vWn;varying vec2 vU;varying float vOn;').replace('#include <project_vertex>', '#include <project_vertex>\nvK=vk;vL=position;vU=uv;vOn=aOn;{ mat4 im=modelMatrix;\n#ifdef USE_INSTANCING\n im=modelMatrix*instanceMatrix;\n#endif\n vWp=(im*vec4(position,1.)).xyz;vWn=mat3(im)*normal; }');
        sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\nuniform sampler2D tCar,tKind;uniform vec3 uArch,uHor,uZen;uniform float uLit;varying vec4 vK;varying vec3 vL,vWp,vWn;varying vec2 vU;varying float vOn;${NOISE}`)
          .replace('#include <color_fragment>', `float pt=1.,gls=0.,lampF=0.,lampR=0.;
            if(vK.w<.5){ float ad=min(length(vL.yz-vec2(.33,uArch.x)),length(vL.yz-vec2(.33,uArch.y))); if(ad<uArch.z&&abs(vL.x)>.5) discard;
              vec3 c=texture2D(tCar,vU).rgb,k=texture2D(tKind,vU).rgb; pt=k.r; gls=k.g; lampF=max(0.,(k.b-.56)/.44); lampR=max(0.,(.44-k.b)/.44); diffuseColor.rgb=c+pt*vColor.rgb; }
            else if(vK.w<1.5) diffuseColor.rgb=vColor.rgb; else { diffuseColor.rgb=vK.rgb; pt=0.; }
            float und=smoothstep(.05,.55,vL.y); diffuseColor.rgb*=.45+.55*und;`)
          .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(mix(.62,.40,pt),.10,gls);')
          .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance=vec3(1.,.95,.86)*lampF*step(.5,vOn)*mix(5.,14.,uLit)+vec3(1.,.035,.015)*lampR*(step(.5,vOn)*mix(.12,2.2,uLit)+step(1.5,vOn)*5.);')
          .replace('#include <tonemapping_fragment>', `{ vec3 V=normalize(cameraPosition-vWp),N=normalize(vWn)*(gl_FrontFacing?1.:-1.),R=reflect(-V,N); float az=atan(R.x,R.z)*3.,sk=.10+.30*vnoise(vec2(az,3.))*vnoise(vec2(az*2.7,9.)); float F=.045+.75*pow(1.-clamp(dot(V,N),0.,1.),4.5);      // clear coat and glass: sky above, the dark line of houses, wet or dry road below
              vec3 e=mix(uHor*mix(.10,.30,vnoise(vec2(az*4.,R.y*22.))),mix(uHor*1.15,uZen*1.2,clamp(R.y*1.3,0.,1.)),smoothstep(sk-.05,sk+.05,R.y)); e=mix(e,uHor*.16,smoothstep(.03,-.06,R.y)); gl_FragColor.rgb+=e*F*max(pt,gls*1.25)*(.35+.65*und); }
            #include <tonemapping_fragment>`); }; m.customProgramCacheKey = () => 'car';
      const o = inst(g, m, NEAR); o.setColorAt(0, new THREE.Color()); o.on = on; return o; });
    const gw = new THREE.BufferGeometry(); gw.setAttribute('position', new THREE.Float32BufferAttribute(wheel.pos, 3)); gw.setAttribute('normal', new THREE.Float32BufferAttribute(wheel.nor, 3)); gw.setAttribute('color', new THREE.Float32BufferAttribute(wheel.col, 3)); gw.setIndex(wheel.idx);
    const wm = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .5, metalness: .25, side: THREE.DoubleSide });
    // light on a wet road in front of a driving car
    const bg = new THREE.PlaneGeometry(5, 13); bg.rotateX(-Math.PI / 2); bg.translate(0, .06, -6.7); const bm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uLit: WX.lit }, vertexShader: 'varying vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 vU;uniform float uLit;void main(){vec2 p=vec2(vU.x*2.-1.,vU.y);float s=0.;for(int i=-1;i<2;i+=2){float x=(p.x-float(i)*(.24+.10*p.y))/(.13+.42*p.y);s+=exp(-x*x*1.6);}s*=smoothstep(0.,.10,p.y)*pow(1.-p.y,1.6);gl_FragColor=vec4(vec3(1.,.90,.72)*s*uLit*.26,1.);}' });
    const beam = new THREE.InstancedMesh(bg, bm, NC); beam.frustumCulled = false; beam.renderOrder = 3; scene.add(beam);
    // the dark patch every car leaves under itself, also when the sky is grey
    const sg = new THREE.PlaneGeometry(2, 2); sg.rotateX(-Math.PI / 2); const sm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8, vertexShader: 'varying vec2 vU;void main(){vU=position.xz;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 vU;void main(){vec2 q=abs(vU);float a=smoothstep(1.,.62,q.x)*smoothstep(1.,.80,q.y);gl_FragColor=vec4(0.,0.,0.,.72*a);}' });
    const dark = new THREE.InstancedMesh(sg, sm, NEAR * 4); dark.frustumCulled = false; dark.renderOrder = 2.8; scene.add(dark);
    return { list, NEAR, wheels: inst(gw, wm, NEAR * 16), beam, dark, R2: 46 * 46 }; })();
  // ---- city bus, 12 m, wrapped in Neuphlo's night sky and Phlos. The livery (kilde/bus/folie.jpg, drawn by folie.mjs) has 256 px per metre: right side, left side, front, back
  const BUS = (() => { const L = 12, H = L / 2, W = 1.275, wb = [-3.3, 2.6], R = .24, PX = 3072, PY = 1920, y0 = .30, y1 = 2.80, pos = [], uv = [], idx = [];
    const arc = [0, .25, .5].map(f => f * Math.PI / 2);      // one face = a flat strip and half of each corner; [x, z, metres along the picture]
    const run = (len, half) => [...arc.slice().reverse().map(a => [-(half - R) - R * Math.sin(a), R * (1 - Math.cos(a))]), ...Array.from({ length: len - 1 }, (_, i) => [-(half - R) + (2 * half - 2 * R) * (i + 1) / len, 0]), ...arc.map(a => [half - R + R * Math.sin(a), R * (1 - Math.cos(a))])];
    const bow = x => .10 * Math.max(0, 1 - (x / (W - R)) ** 2);
    const faces = [[run(2, H).map(([t, d]) => [W - d, -t, t + H]), 0, 0], [run(2, H).map(([t, d]) => [-W + d, t, t + H]), 0, 640], [run(8, W).map(([t, d]) => [-t, -H + d - bow(t), t + W]), 0, 1280], [run(8, W).map(([t, d]) => [t, H - d, t + W]), 700, 1280]];
    const rows = [[y0, 0, 0], [y1, 0, 1], [y1, 0, 2], [2.92, .05, 2], [3.0, .16, 2], [3.04, .36, 2]];
    for (const [c, u0, v0] of faces) { const b = pos.length / 3, n = c.length; for (const [y, k, pic] of rows) for (const [x, z, u] of c) { pos.push(x * (1 - k / W), y, z * (1 - k / H)); uv.push(pic === 2 ? 2200 / PX : (u0 + Math.max(.01, Math.min(u0 || v0 === 1280 ? 2.54 : 11.99, u)) * 256) / PX, 1 - (pic === 2 ? 1700 : v0 + (pic ? 1 : 639)) / PY); }
      for (let r = 0; r + 1 < rows.length; r++) for (let i = 0; i + 1 < n; i++) { const a = b + r * n + i, d = a + n; idx.push(a, a + 1, d + 1, a, d + 1, d); } }
    { const b = pos.length / 3; for (const [x, z] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { pos.push(x * (W - .36), 3.04, z * (H - .36 + .1)); uv.push(2200 / PX, 1 - 1700 / PY); } idx.push(b, b + 2, b + 1, b, b + 3, b + 2); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    const map = texLoader.load(D.tex.bus); map.colorSpace = THREE.SRGBColorSpace; map.anisotropy = 8;
    const body = inst(g, skyShine(new THREE.MeshStandardMaterial({ map, roughness: .42, metalness: 0 }), ['.03', '.4']), NBUS);
    const rest = [[BX(W * 1.9, .14, L - .8, 0, .27, 0), BLK], [BX(1.7, .20, 2.6, 0, 3.10, 1.2), [.30, .31, .32]], [BX(1.5, .14, 1.5, 0, 3.08, -3.2), [.30, .31, .32]]];
    for (const s of [-1, 1]) { rest.push([BX(.08, .28, .17, s * (W + .16), 2.18, -H - .16), BLK], [BX(.24, .04, .04, s * (W + .05), 2.33, -H - .08), BLK], [BX(.06, .23, .01, s * (W + .16), 2.18, -H - .072), [.35, .40, .45]]); }
    const bl = [-1, 1].map(s => [BX(.12, .18, .02, s * (W - .144), 1.80 - .97, H + .012), 0]);
    const o = { L, W, wb, body, rest: inst(mergeG(rest, true), restM, NBUS), brk: new THREE.InstancedMesh(mergeG(bl), new THREE.MeshBasicMaterial({ color: 0xff1a0a, toneMapped: false }), NBUS) }; o.brk.frustumCulled = false; scene.add(o.brk); return o; })();
  const lamp = (c, w) => { const l = []; for (const s of [-1, 1]) l.push([BX(w, .055, .02, s * .60, 0, 0), 0]); return new THREE.InstancedMesh(mergeG(l), new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(...c), toneMapped: false }), NC); }, drl = lamp([5, 4.7, 4.2], .24), brk = lamp([5, .2, .08], .17); for (const o of [drl, brk]) { o.frustumCulled = false; scene.add(o); }
  const PAINT = [[.55, .56, .57], [.55, .56, .57], [.018, .019, .022], [.018, .019, .022], [.72, .73, .73], [.72, .73, .73], [.13, .14, .15], [.13, .14, .15], [.30, .31, .32], [.02, .05, .16], [.03, .10, .26], [.30, .015, .015], [.22, .02, .03], [.04, .09, .06], [.33, .28, .21]].map(c => new THREE.Color(...c));
  const pickType = h => h % 100 < 42 ? 0 : h % 100 < 68 ? 1 : h % 100 < 92 ? 2 : 3;

  // ---- parked cars: the nearest ones are drawn; all of them can be bumped into
  const PK = [], pcell = new Map(), pk = (x, y) => Math.floor(x / 40) * 8192 + Math.floor(y / 40); { const a = D.net.parked; for (let i = 0; i < a.length; i += 4) { const h = a[i + 3], c = { x: a[i] / 10, y: a[i + 1] / 10, th: a[i + 2] / 100, mt: pickType(h), col: PAINT[(h >> 7) % PAINT.length] }; c.z = TOWN.LEVEL.near(c.x, c.y, 99); PK.push(c); const k = pk(c.x, c.y); (pcell.get(k) || pcell.set(k, []).get(k)).push(c); } }
  const nearParked = (x, y, R) => { const o = []; for (let i = Math.floor((x - R) / 40); i <= Math.floor((x + R) / 40); i++) for (let j = Math.floor((y - R) / 40); j <= Math.floor((y + R) / 40); j++) { const l = pcell.get(i * 8192 + j); if (l) for (const c of l) { const d = Math.hypot(c.x - x, c.y - y); if (d < R) o.push([d, c]); } } return o; };
  let shown = [], px = 1e9, py = 1e9;
  const inBox = (c, x, y, m = 0) => { const dx = x - c.x, dy = y - c.y, s = Math.sin(c.th), k = Math.cos(c.th), t = c.bus ? BUS : TYPES[c.mt]; return Math.abs(dx * s + dy * k) < t.L / 2 + m && Math.abs(dx * k - dy * s) < t.W + m; };
  const hit = (x, y, th) => { const s = Math.sin(th), c = Math.cos(th), l = nearParked(x, y, 7).map(o => o[1]).filter(q => Math.abs(q.z - st.z) < 2).concat(CARS.filter(q => q.on && Math.abs(q.z - st.z) < 2 && Math.hypot(q.x - x, q.y - y) < 9)); if (POSTS.some(p => Math.abs(p[0] - x) < 3 && Math.abs(p[1] - y) < 3 && hitPts.some(([a, f]) => Math.hypot(x + s * f + c * a - p[0], y + c * f - s * a - p[1]) < .2))) return true; return l.length > 0 && hitPts.some(([a, f]) => l.some(q => inBox(q, x + s * f + c * a, y + c * f - s * a, .05))); };

  const still = (x, y, th, z) => { const s = Math.sin(th), c = Math.cos(th); if (POSTS.some(p => Math.abs(p[0] - x) < 3 && Math.abs(p[1] - y) < 3 && hitPts.some(([a, f]) => Math.hypot(x + s * f + c * a - p[0], y + c * f - s * a - p[1]) < .22))) return true; const l = nearParked(x, y, 5); return l.length > 0 && hitPts.some(([a, f]) => l.some(q => Math.abs(q[1].z - z) < 2 && inBox(q[1], x + s * f + c * a, y + c * f - s * a, .08))); };      // only what never moves

  // ---- the lights themselves: posts, heads with visors, lamps, red and green man, zebra crossings and stop lines
  const POSTS = []; SIG.forEach(J => { for (let i = 0; i < J.poles.length; i += 3) POSTS.push([J.poles[i], J.poles[i + 1], J.poles[i + 2], J.green, TOWN.LEVEL.near(J.poles[i], J.poles[i + 1], 0)]); });
  const drawLights = (() => { const F = .27, cyl = (r, h, y) => { const g = new THREE.CylinderGeometry(r, r, h, 10); g.translate(0, y, 0); return g; };
    const visor = y => { const g = new THREE.CylinderGeometry(.125, .125, .11, 14, 1, true, Math.PI * .5, Math.PI); g.rotateX(Math.PI / 2); g.translate(0, y, -F - .15); return g; }, arm = y => [BX(.04, .04, F - .05, 0, y, -(F - .05) / 2), BLK];
    const carG = mergeG([[BX(.33, .98, .19, 0, 0, -F), BLK], arm(.36), arm(-.36), ...[.31, 0, -.31].map(y => [visor(y), BLK])], true), pedG = mergeG([[BX(.29, .60, .17, 0, 0, -F), BLK], arm(.2), arm(-.2)], true);
    const disc = new THREE.CircleGeometry(.105, 18); disc.rotateY(Math.PI); disc.translate(0, 0, -F - .099);
    const man = legs => { const l = [], head = new THREE.CircleGeometry(.026, 12); head.translate(0, .085, 0); l.push([head, 0]); const limb = (x0, y0, x1, y1, w) => { const L = Math.hypot(x1 - x0, y1 - y0), g = new THREE.PlaneGeometry(w, L); g.rotateZ(Math.atan2(x0 - x1, y1 - y0)); g.translate((x0 + x1) / 2, (y0 + y1) / 2, 0); l.push([g, 0]); }; limb(0, -.02, 0, .055, .05); if (legs) { limb(.01, -.02, .045, -.105, .024); limb(-.01, -.02, -.045, -.105, .024); limb(0, .045, .05, -.01, .018); limb(0, .045, -.05, .0, .018); } else { limb(.013, -.02, .013, -.11, .022); limb(-.013, -.02, -.013, -.11, .022); limb(.035, .05, .035, -.03, .016); limb(-.035, .05, -.035, -.03, .016); } const g = mergeG(l); g.scale(1.15, 1.15, 1); g.rotateY(Math.PI); g.translate(0, 0, -F - .089); return g; };
    const H = { car: [], ped: [] }, L = { disc: [], stand: [], walk: [] }; SIG.forEach((J, n) => { const z = (x, y) => TOWN.LEVEL.near(x, y, 0);
      for (let i = 0; i < J.heads.length; i += 5) { const [x, y, th, kind, g] = J.heads.slice(i, i + 5), z0 = z(x, y); if (kind === 1) { H.ped.push([x, y, th, z0 + 2.45]); L.stand.push([x, y, th, z0 + 2.45 + .14, n, g, 0]); L.walk.push([x, y, th, z0 + 2.45 - .14, n, g, 1]); }
        else for (const h of kind === 2 ? [2.75, 4.9] : [2.75]) { H.car.push([x, y, th, z0 + h]); [.31, 0, -.31].forEach((dy, k) => L.disc.push([x, y, th, z0 + h + dy, n, g, k])); } } });
    const put = (o, l) => { l.forEach((h, i) => o.setMatrixAt(i, M0.compose(new THREE.Vector3(h[0], h[3], -h[1]), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, -h[2], 0)), new THREE.Vector3(1, 1, 1)))); o.count = l.length; o.instanceMatrix.needsUpdate = true; return o; }, M0 = new THREE.Matrix4();
    const post = inst(mergeG([[cyl(.055, 1, .5), 0]]), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .45, metalness: .3 }), POSTS.length); post.count = POSTS.length;
    POSTS.forEach(([x, y, tall, green, z], i) => { post.setMatrixAt(i, M0.makeScale(1, tall ? 5.45 : 3.3, 1).setPosition(x, z, -y)); post.setColorAt(i, green ? new THREE.Color(.02, .10, .065) : new THREE.Color(.42, .44, .45)); });
    const headM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .55, side: THREE.DoubleSide }); put(inst(carG, headM, H.car.length), H.car); put(inst(pedG, headM, H.ped.length), H.ped);
    const lampM = () => new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), LM = { disc: put(inst(disc, lampM(), L.disc.length, false), L.disc), stand: put(inst(man(false), lampM(), L.stand.length, false), L.stand), walk: put(inst(man(true), lampM(), L.walk.length, false), L.walk) };
    const ON = [new THREE.Color(1, .035, .02), new THREE.Color(1, .50, .02), new THREE.Color(.02, .85, .32)], OFF = [new THREE.Color(.045, .008, .007), new THREE.Color(.04, .024, .006), new THREE.Color(.005, .03, .018)];
    // paint on the road
    const pos = [], idx = [], patch = (x, y, th, w, l) => { const b = pos.length / 3, s = Math.sin(th), c = Math.cos(th); for (const [a, f] of [[-w, -l], [w, -l], [w, l], [-w, l]]) { const u = x + (c * a + s * f) / 2, v = y + (-s * a + c * f) / 2; pos.push(u, TOWN.LEVEL.near(u, v, 0) + .032, -v); } idx.push(b, b + 1, b + 2, b, b + 2, b + 3); };
    for (const J of SIG) { for (let i = 0; i < J.bars.length; i += 3) patch(J.bars[i], J.bars[i + 1], J.bars[i + 2], .5, 3); for (let i = 0; i < J.lines.length; i += 4) patch(J.lines[i], J.lines[i + 1], J.lines[i + 2], J.lines[i + 3], .4); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); const paint = new THREE.MeshStandardMaterial({ color: lin(.56, .56, .55), roughness: .8, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -6 }), pm = new THREE.Mesh(g, paint); pm.renderOrder = 2.5; pm.receiveShadow = true; pm.frustumCulled = false; scene.add(pm);
    const seen = SIG.map(() => '');
    return () => { paint.opacity = .88 - .68 * WX.snow.value; const now = SIG.map(J => [0, 1].map(g => lampOf(J, g) + (walkOf(J, g) ? 'w' : '')).join()); const ch = now.map((v, i) => v !== seen[i]); if (!ch.some(Boolean)) return;
      for (const k in L) { L[k].forEach(([, , , , n, g, c], i) => { if (!ch[n]) return; const J = SIG[n], a = lampOf(J, g), on = k === 'stand' ? !walkOf(J, g) : k === 'walk' ? walkOf(J, g) : c === 0 ? a === 'r' || a === 'ry' : c === 1 ? a === 'y' || a === 'ry' : a === 'g', q = k === 'walk' ? 2 : c; LM[k].setColorAt(i, on ? ON[q] : OFF[q]); }); LM[k].instanceColor.needsUpdate = true; } now.forEach((v, i) => { seen[i] = v; }); }; })();

  // ---- road users
  const CARS = Array.from({ length: NC }, (_, i) => { const mt = pickType((i * 37 + 11) % 100); return { kind: 'car', on: false, z: 0, mt, col: PAINT[(i * 7 + 3) % PAINT.length], pace: .82 + rnd() * .2, roll: rnd() * 9, v: 0, x: 1e6, y: 1e6 }; });
  for (let i = 0; i < NBUS; i++) CARS.push({ kind: 'car', bus: true, on: false, z: 0, pace: .86, roll: 0, v: 0, x: 1e6, y: 1e6 });
  const BIKES = Array.from({ length: NB }, (_, i) => ({ kind: 'bike', on: false, z: 0, pace: 1, top: 3.8 + rnd() * 2, roll: rnd() * 9, v: 0, x: 1e6, y: 1e6 }));
  const PEDS = Array.from({ length: NP }, (_, i) => ({ kind: 'ped', on: false, z: 0, pace: 1.1 + rnd() * .45, roll: 0, v: 0, x: 1e6, y: 1e6, dx: 0, dy: 0, mv: 1, role: i % 11 === 0 ? 'talk' : i % 11 === 1 ? 'talk2' : i % 11 === 5 ? 'lead' : i % 11 === 6 ? 'beside' : '', umb: rnd() < .55 }));
  const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), Q = new THREE.Quaternion(), EU = new THREE.Euler(), VV = new THREE.Vector3(), S1 = new THREE.Vector3(1, 1, 1), Z = new THREE.Matrix4().makeScale(0, 0, 0), MX = new THREE.Matrix4().makeRotationY(Math.PI);
  const base = (g, y = 0) => M.compose(VV.set(g.x, y + (g.z || 0), -g.y), Q.setFromEuler(EU.set(g.pit || 0, -g.th, 0, 'YXZ')), S1);
  function drawCars() { const n = TY.map(() => 0); let w = 0; const nf = TY.map(() => 0); let wf = 0, nbm = 0, nd = 0; const one = (c, roll) => { base(c); const dx = c.x - camera.position.x, dy = -c.y - camera.position.z, F = FINE.list[c.mt]; if (dx * dx + dy * dy < FINE.R2 && nf[c.mt] < FINE.NEAR) { const i = nf[c.mt]++, t = TYPES[c.mt]; F.setMatrixAt(i, M); F.setColorAt(i, c.col); F.on.array[i] = c.on ? c.brake ? 2 : 1 : 0; for (const s of [-1, 1]) for (const z of t.wb) { M2.makeRotationX(-roll / .32); if (s < 0) M2.premultiply(MX); M2.setPosition(s * (t.W - .105), .32, z).premultiply(M); FINE.wheels.setMatrixAt(wf++, M2); } FINE.dark.setMatrixAt(nd++, M2.makeScale(t.W * 1.22, 1, t.L * .56).setPosition(0, .045, 0).premultiply(M)); return true; } const T = TY[c.mt], i = n[c.mt]++; T.paint.setMatrixAt(i, M); T.rest.setMatrixAt(i, M); T.paint.setColorAt(i, c.col); for (const s of [-1, 1]) for (const z of T.t.wb) { M2.makeRotationX(-roll / .32).setPosition(s * (T.t.W - .09), .32, z); M2.premultiply(M); wheels.setMatrixAt(w++, M2); } return false; };
    let nb = 0; for (const c of CARS) if (c.bus && c.on) { base(c); BUS.body.setMatrixAt(nb, M); BUS.rest.setMatrixAt(nb, M); if (c.brake) BUS.brk.setMatrixAt(nb, M); else BUS.brk.setMatrixAt(nb, Z); nb++; for (const s of [-1, 1]) for (const z of BUS.wb) { M2.makeRotationX(-c.roll / .48).scale(VV.set(1.45, 1.5, 1.5)).setPosition(s * (BUS.W - .16), .48, z).premultiply(M); wheels.setMatrixAt(w++, M2); } } for (const o of [BUS.body, BUS.rest, BUS.brk]) { o.count = nb; o.instanceMatrix.needsUpdate = true; }
    CARS.forEach((c, i) => { if (c.bus) return; if (!c.on) { drl.setMatrixAt(i, Z); brk.setMatrixAt(i, Z); return; } const fine = one(c, c.roll), t = TYPES[c.mt]; if (WX.lit.value > .1 && Math.hypot(c.x - st.x, c.y - st.y) < 120) FINE.beam.setMatrixAt(nbm++, M2.makeTranslation(0, 0, -t.L / 2).premultiply(M)); if (fine) { drl.setMatrixAt(i, Z); brk.setMatrixAt(i, Z); return; } M2.makeTranslation(0, t.bh - .20, -t.L / 2 + .058).premultiply(M); drl.setMatrixAt(i, M2); if (c.brake) { M2.makeTranslation(0, t.belt - .15, t.L / 2 - .008).premultiply(M); brk.setMatrixAt(i, M2); } else brk.setMatrixAt(i, Z); });
    for (const c of shown) one(c, 1); TY.forEach((T, k) => { for (const o of [T.paint, T.rest]) { o.count = n[k]; o.instanceMatrix.needsUpdate = true; } if (T.paint.instanceColor) T.paint.instanceColor.needsUpdate = true; }); FINE.list.forEach((o, k) => { o.count = nf[k]; o.instanceMatrix.needsUpdate = true; o.instanceColor.needsUpdate = true; o.on.needsUpdate = true; }); FINE.wheels.count = wf; FINE.dark.count = nd; FINE.dark.instanceMatrix.needsUpdate = true; FINE.wheels.instanceMatrix.needsUpdate = true; FINE.beam.count = nbm; FINE.beam.instanceMatrix.needsUpdate = true; wheels.count = w; for (const o of [wheels, drl, brk]) o.instanceMatrix.needsUpdate = true; }

  // ---- ordinary town bicycle, and riders: the pedalling pose is worked out once per person and then played as an animation
  const BG = (() => { const tube = (a, b, r = .016) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), g = new THREE.CylinderGeometry(r, r, A.distanceTo(B), 7); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(UP, B.clone().sub(A).normalize())); g.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2); return g; };
    const bb = [0, .29, .08], sd = [0, .80, .27], hd = [0, .82, -.36], h2 = [0, .60, -.42], rw = [0, .345, .55], fw = [0, .345, -.55], fr = [[tube(bb, sd), 0], [tube(bb, h2, .019), 0], [tube([0, .52, .17], [0, .72, -.39]), 0], [tube(hd, h2, .02), 0]], dk = [];
    for (const s of [-1, 1]) { const o = s * .055; fr.push([tube([o, .345, .55], [o * .3, .74, .25], .010), 0], [tube([o, .345, .55], [o * .6, .29, .08], .010), 0], [tube([o, .345, -.55], [o * .7, .62, -.425], .012), 0]); dk.push([tube([0, 1.02, -.36], [s * .28, 1.04, -.24], .012), [.30, .30, .31]], [tube([s * .28, 1.04, -.24], [s * .30, 1.03, -.12], .017), BLK]); }
    const fender = z => { const g = new THREE.TorusGeometry(.375, .022, 5, 16, Math.PI * .85); g.rotateY(Math.PI / 2); g.rotateX(z > 0 ? -.35 : .15); g.translate(0, .345, z); return g; };
    dk.push([tube([0, .82, -.36], [0, 1.02, -.36], .013), [.30, .30, .31]], [tube(sd, [0, .92, .30], .013), [.30, .30, .31]], [BX(.17, .055, .26, 0, .945, .31), [.03, .02, .015]], [BX(.13, .012, .36, 0, .76, .58), BLK], [BX(.33, .22, .25, 0, .92, -.545), [.16, .11, .06]], [BX(.05, .05, .03, 0, .70, .77), [.35, .01, .01]], [BX(.06, .06, .05, 0, .80, -.47), [.6, .6, .58]]);
    fr.push([fender(.55), 0], [fender(-.55), 0]); const wl = [], ty = new THREE.TorusGeometry(.325, .020, 6, 28); ty.rotateY(Math.PI / 2); wl.push([ty, BLK]); const rm = new THREE.TorusGeometry(.303, .009, 4, 28); rm.rotateY(Math.PI / 2); wl.push([rm, [.45, .45, .46]]); for (let k = 0; k < 9; k++) { const b = new THREE.BoxGeometry(.003, .61, .003); b.rotateX(k * Math.PI / 9); wl.push([b, [.4, .4, .4]]); }
    const cr = []; for (const s of [-1, 1]) cr.push([BX(.012, .17, .025, s * .075, s * .085, 0), [.35, .35, .36]], [BX(.09, .02, .07, s * .125, s * .17, 0), BLK]); const ring = new THREE.CylinderGeometry(.085, .085, .01, 18); ring.rotateZ(Math.PI / 2); ring.translate(.05, 0, 0); cr.push([ring, [.25, .25, .26]]);
    return { frame: mergeG(fr), dark: mergeG(dk, true), wheel: mergeG(wl, true), crank: mergeG(cr, true) }; })();
  const vcM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .6 }), bF = inst(BG.frame, new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .4 }), NB), bD = inst(BG.dark, vcM, NB), bW = inst(BG.wheel, vcM, NB * 2), bC = inst(BG.crank, vcM, NB); for (const o of [bF, bD, bC]) o.count = NB; bW.count = NB * 2;
  [[.02, .02, .025], [.10, .02, .03], [.03, .10, .20], [.35, .36, .36], [.05, .16, .12], [.42, .40, .33], [.02, .02, .025], [.30, .05, .02]].forEach((c, i, a) => { for (let k = i; k < NB; k += a.length) bF.setColorAt(k, new THREE.Color(...c)); });
  function drawBikes() { BIKES.forEach((b, i) => { if (!b.on) { for (const o of [bF, bD, bC]) o.setMatrixAt(i, Z); bW.setMatrixAt(2 * i, Z); bW.setMatrixAt(2 * i + 1, Z); return; } base(b); bF.setMatrixAt(i, M); bD.setMatrixAt(i, M); [-.55, .55].forEach((z, k) => { M2.makeRotationX(-b.roll / .345).setPosition(0, .345, z).premultiply(M); bW.setMatrixAt(2 * i + k, M2); });
      M2.makeRotationX(-b.crank).setPosition(0, .29, .08).premultiply(M); bC.setMatrixAt(i, M2); }); for (const o of [bF, bD, bW, bC]) o.instanceMatrix.needsUpdate = true; }

  // ---- 3D people for the new pedestrians and cyclists (clones of the same generated persons as in the centre)
  const key = n => n.replace(/mixamorig/i, '').replace(/[^a-z0-9]/gi, '').toLowerCase(); let ready = false;
  const dress = (o, i, mask) => { const meshes = []; o.traverse(c => { if (c.isMesh) { PED.clothe(c, mask, i * 3 + 200); c.castShadow = true; c.frustumCulled = false; meshes.push(c); } }); return meshes; };
  function rideClip(mdl) {                                           // sample one turn of the pedals with two-bone IK
    const o = SkeletonUtils.clone(mdl.scene), k = 1.72 / mdl.h, H = new THREE.Group(), b = {}; o.scale.setScalar(k); o.position.set(0, 0, 0); o.rotation.set(0, Math.PI + (mdl.turn || 0), 0); H.add(o); o.traverse(c => { if (c.isBone) b[key(c.name)] = c; });
    H.updateMatrixWorld(true); const rest = new Map(Object.values(b).map(q => [q, q.quaternion.clone()])), w = n => b[n].getWorldPosition(new THREE.Vector3()), len = (p, q) => w(p).distanceTo(w(q)), hp = w('hips'), off = new THREE.Vector3(-hp.x, 1.03 - hp.y, .30 - hp.z); H.position.copy(off); H.updateMatrixWorld(true);
    const lu = len('leftarm', 'leftforearm'), lf = len('leftforearm', 'lefthand'), l1 = len('leftupleg', 'leftleg'), l2 = len('leftleg', 'leftfoot'), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), va = new THREE.Vector3(), J = new THREE.Vector3(), d = (x, y, z) => new THREE.Vector3(x, y, z).normalize();
    const aim = (bn, ch, dir) => { if (!b[bn] || !b[ch]) return; const B = b[bn], pw = B.parent.getWorldQuaternion(qa).clone(), wb = pw.clone().multiply(rest.get(B)); qb.setFromUnitVectors(va.copy(b[ch].position).normalize().applyQuaternion(wb), dir); B.quaternion.copy(pw.invert()).multiply(qb.multiply(wb)); B.updateMatrixWorld(true); };
    const N = 16, times = [], vals = new Map(Object.values(b).map(q => [q, []]));
    for (let f = 0; f <= N; f++) { times.push(f / N); for (const [q, r] of rest) q.quaternion.copy(r); H.updateMatrixWorld(true); const sp = d(0, .50, -.20); aim('spine', 'spine1', sp); aim('spine1', 'spine2', sp); aim('spine2', 'neck', d(0, .6, -.2)); aim('neck', 'head', d(0, 1, -.22)); aim('head', 'headtopend', d(0, 1, -.05));
      const psi = f / N * Math.PI * 2; for (const [s, n] of [[-1, 'left'], [1, 'right']]) { const S = w(n + 'arm'), hw = new THREE.Vector3(s * .30, 1.06, -.16); ik2(S, hw, lu, lf, d(s * .6, -1, .4), J); aim(n + 'arm', n + 'forearm', J.clone().sub(S).normalize()); aim(n + 'forearm', n + 'hand', hw.clone().sub(J).normalize());
        const A = w(n + 'upleg'), ph = -psi, py = s * .17, pd = new THREE.Vector3(s * .115, .29 + py * Math.cos(ph) + .10, .08 + py * Math.sin(ph) + .04); ik2(A, pd, l1, l2, d(s * .1, .45, -1), J); aim(n + 'upleg', n + 'leg', J.clone().sub(A).normalize()); aim(n + 'leg', n + 'foot', pd.clone().sub(J).normalize()); aim(n + 'foot', n + 'toebase', d(0, -.35, -1)); }
      for (const [q, v] of vals) v.push(q.quaternion.x, q.quaternion.y, q.quaternion.z, q.quaternion.w); }
    return { clip: new THREE.AnimationClip('ride', 1, [...vals].map(([q, v]) => new THREE.QuaternionKeyframeTrack(q.name + '.quaternion', times, v))), off, k }; }
  async function people() { if (!PED.SK.models) return; const mdl = PED.SK.models;
    PEDS.forEach((p, i) => { const m = mdl[(i * 3 + (i >> 1)) % mdl.length], o = SkeletonUtils.clone(m.scene), k = 1.72 * (.94 + rnd() * .1) / m.h, H = new THREE.Group(); o.scale.setScalar(k); o.position.y = -m.y0 * k; o.rotation.y = Math.PI + m.turn; H.add(o); H.visible = false; scene.add(H); const meshes = dress(o, i + 3, m.mask), mixer = new THREE.AnimationMixer(o), walk = mixer.clipAction(m.clips.walk), idle = mixer.clipAction(m.clips.idle); walk.play(); idle.play(); walk.time = rnd() * m.clips.walk.duration; idle.time = rnd() * m.clips.idle.duration; p.sk = { arm: PED.armOf(o), H, mixer, walk, idle, meshes, acc: 0, sh: true }; });
    let rid = mdl; if (D.rider) { const g = await new Promise(async (res, rej) => new GLTFLoader().parse(await (await fetch(D.rider.glb)).arrayBuffer(), '', res, rej)); g.scene.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(g.scene); g.scene.traverse(o => { if (o.isMesh && o.material) { o.material.metalness = 0; o.material.roughness = Math.max(.6, o.material.roughness || .8); } }); rid = [{ scene: g.scene, h: bb.max.y - bb.min.y, y0: bb.min.y, turn: 0, mask: PED.maskOf(D.rider, [0.3319, 0.0284]) }, ...mdl]; }
    const rides = rid.map(rideClip); BIKES.forEach((b, i) => { const j = i % rid.length, m = rid[j], r = rides[j], o = SkeletonUtils.clone(m.scene), H = new THREE.Group(), G = new THREE.Group(); o.scale.setScalar(r.k); o.position.copy(r.off); o.rotation.y = Math.PI + (m.turn || 0); H.add(o); H.visible = false; scene.add(H); const meshes = dress(o, i * 2 + 1, m.mask), mixer = new THREE.AnimationMixer(o), act = mixer.clipAction(r.clip); act.play(); b.crank = rnd() * 6; b.sk = { H, mixer, act, meshes, sh: true }; });
    ready = true; }
  const wait = setInterval(() => { if (PED.SK.ready) { clearInterval(wait); people().catch(e => console.error('traffic people', e)); } }, 200);
  const shade = (s, dist) => { const sh = dist < 45; if (sh !== s.sh) { s.sh = sh; for (const m of s.meshes) m.castShadow = sh; } };
  const umbs = inst(PED.UMBG, new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, roughness: .6, side: THREE.DoubleSide }), NP); PEDS.forEach((p, i) => umbs.setColorAt(i, new THREE.Color(...[[.05, .06, .1], [.4, .05, .05], [.06, .2, .3], [.03, .03, .03], [.35, .3, .1]][i % 5])));

  function walkPeds(dt) { const rain = WX.rain.value > 0; umbs.count = rain ? NP : 0;
    PEDS.forEach((p, i) => { const L = PEDS[i - 1], foll = p.role === 'talk2' || p.role === 'beside'; 
      if (foll) { p.on = L.on; if (!L.on) { if (p.sk) p.sk.H.visible = false; umbs.setMatrixAt(i, Z); return; } const s = Math.sin(L.th), c = Math.cos(L.th), a = p.role === 'talk2' ? [.95, 0] : [0, -.62 * L.side]; let x = L.x + s * a[0] + c * a[1], y = L.y + c * a[0] - s * a[1]; if (blocked(x, y)) { x = L.x - s * .7; y = L.y - c * .7; if (blocked(x, y)) { x = L.x + s * .5; y = L.y + c * .5; } } p.x = x; p.y = y; p.th = p.role === 'talk2' ? L.th + Math.PI : L.th; p.v = L.v; p.z = L.z; p.dx = L.dx; p.dy = L.dy; }
      else { if (p.on && Math.hypot(p.x - st.x, p.y - st.y) > R_PED * 1.2) p.on = false; if (!p.on) { p.cool = (p.cool || 0) - dt; if (p.cool <= 0 && !spawn(p, p.cool0 !== 1)) p.cool = 1; p.cool0 = 1; if (!p.on) { if (p.sk) p.sk.H.visible = false; umbs.setMatrixAt(i, Z); return; } }
        let v = p.role === 'talk' ? 0 : p.pace; const bd = Math.hypot(p.x - st.x, p.y - st.y); if (bd < 1.3) v = 0;
        if (v) { extend(p); const w = p.L.find(l => l.i - p.s > -.3 && l.i - p.s < .8);
          if (w && !walkOf(w.J, w.g)) { const j = p.J.find(q => q.ein === w.e && q.i1 > w.i); let own = false; if (j && p.X[j.i1 + 1] !== undefined && j.i0 > 0) { const ax = p.X[j.i0] - p.X[j.i0 - 1], ay = p.Y[j.i0] - p.Y[j.i0 - 1], bx = p.X[j.i1 + 1] - p.X[j.i1], by = p.Y[j.i1 + 1] - p.Y[j.i1], cr = (ax * by - ay * bx) / ((Math.hypot(ax, ay) * Math.hypot(bx, by)) || 1); own = cr * p.side < -.6; } if (!own) v = 0; w.own = own; } }      // round one's own corner there is nothing to wait for
        if (v) { const j = p.J.find(q => q.i0 > p.s - .5); if (j && j.i0 - p.s < 1 && j.i1 - j.i0 > 5 && !(p.wait > 6)) { const jx = p.X[Math.min(p.X.length - 1, Math.round((j.i0 + j.i1) / 2))], jy = p.Y[Math.min(p.Y.length - 1, Math.round((j.i0 + j.i1) / 2))]; if (CARS.some(c => c.on && c.v > 1 && Math.hypot(c.x - jx, c.y - jy) < (c.bus ? 19 : 15) && (jx - c.x) * Math.sin(c.th) + (jy - c.y) * Math.cos(c.th) > (c.bus ? -7 : -2))) { v = 0; p.wait = (p.wait || 0) + dt; } } else if (!j || j.i0 - p.s > 1) p.wait = 0; }
        p.v += (v - p.v) * Math.min(1, dt * 5); p.s += p.v * dt; place(p);
        const s = Math.sin(st.th), c = Math.cos(st.th), av = (PED.rung() ? 4.8 : 2.3) + Math.abs(st.v) * .25; let tx = 0, ty = 0; if (bd < av && bd > .01) { const sd = (p.x - st.x) * c - (p.y - st.y) * s >= 0 ? 1 : -1, k = (av - bd) / av * 1.5; tx = c * sd * k; ty = -s * sd * k; if (blocked(p.x + tx, p.y + ty)) tx = ty = 0; } p.dx += (tx - p.dx) * Math.min(1, dt * 4); p.dy += (ty - p.dy) * Math.min(1, dt * 4); }
      p.mv += ((p.v > .2 ? 1 : 0) - p.mv) * Math.min(1, dt * 6); const wx = p.x + p.dx, wy = p.y + p.dy, dist = Math.hypot(wx - st.x, wy - st.y);
      if (p.sk) { const k = p.sk; k.H.position.set(wx, p.z || 0, -wy); k.H.rotation.y = -p.th; k.H.visible = dist < 14 || VIEW.sees(wx, wy); shade(k, dist); if (k.H.visible) { k.walk.setEffectiveWeight(p.mv); k.idle.setEffectiveWeight(1 - p.mv); k.walk.timeScale = p.pace / 1.3; k.acc += dt; if (k.acc >= (dist < 45 ? 0 : .07)) { k.mixer.update(k.acc); k.acc = 0; if (rain && p.umb) PED.raise(k.arm, k.H); } } }
      if (rain && p.umb && p.sk) { const u = p.sk.arm.um; M.makeRotationY(-p.th).setPosition(wx + Math.cos(p.th) * u[0] - Math.sin(p.th) * u[2], u[1] + (p.z || 0), -wy + Math.sin(p.th) * u[0] + Math.cos(p.th) * u[2]); umbs.setMatrixAt(i, M); } else umbs.setMatrixAt(i, Z); }); umbs.instanceMatrix.needsUpdate = true; }
  function rideBikes(dt) { BIKES.forEach(b => { if (!b.on) { b.cool = (b.cool || 0) - dt; if (b.cool <= 0 && !spawn(b, b.cool0 !== 1)) b.cool = 1; b.cool0 = 1; } else drive(b, dt); const k = b.sk; if (!b.on) { if (k) k.H.visible = false; return; }
      if (!(b.brake || b.v < .3)) b.crank = (b.crank || 0) + b.v * dt / .345 / 2.6; if (k) { const dist = Math.hypot(b.x - st.x, b.y - st.y); k.H.position.set(b.x, b.z, -b.y); k.H.rotation.y = -b.th; k.H.visible = dist < 190 && (dist < 14 || VIEW.sees(b.x, b.y)); shade(k, dist); if (k.H.visible) { k.act.time = (((b.crank / (Math.PI * 2)) % 1) + 1) % 1; k.mixer.update(0); } } }); }
  function update(dt) { sigT += dt; drawLights(); if (Math.hypot(st.x - px, st.y - py) > 12) { px = st.x; py = st.y; shown = nearParked(px, py, PARK_R).sort((a, b) => a[0] - b[0]).slice(0, NPARK).map(o => o[1]); }
    VIEW.update(); obstacles(); knots(dt); for (const c of CARS) { if (!c.on) { c.cool = (c.cool || 0) - dt; if (c.cool <= 0 && !spawn(c, c.cool0 !== 1)) c.cool = 1; c.cool0 = 1; } else drive(c, dt); } rideBikes(dt); walkPeds(dt); drawCars(); drawBikes(); }
  const reset = () => { for (const g of [...CARS, ...BIKES, ...PEDS]) { unlock(g); g.on = false; g.cool = 0; g.cool0 = 0; } };
  const send = g => { unlock(g); g.on = false; g.cool = 0; g.cool0 = 1; };      // somewhere else, out of sight
  return { update, send, hit, still, out, follow: append, SIG, lampOf, walkOf, redGap, streets, at, BUS, busOK, CARS, BIKES, PEDS, PK, E, reset, inBox, isReady: () => ready, drawCars };
})();

// ---------------------------------------------------------------- demo: the bike rides by itself from one random place in town to the next, without end, until it is stopped
// It steers and pedals like a person would (step() moves the bike in the usual way), on the bicycle lines of the road network, and minds red lights, traffic and parked cars.
const DEMO = (() => {
  const { E, out } = TRAFFIC, CALM = [5.6, 5.3, 5, 3.6, 3, 5, 0, 3], QUICK = [7.4, 7.4, 7.2, 6.5, 6, 7.4, 0, 6], COST = [1.35, 1.1, 1, 0, 0, 1, 0, .9], rnd = Math.random, wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
  // in the courier game the bike rides as fast as a rider at the keys does, and brakes later: cruising speed, pull, grip in a turn and braking all depend on it
  const cruise = i => (st.bud ? QUICK : CALM)[E[P.of(i) >> 1].c], pull = v => st.bud ? Math.max(.3, 3.2 * (1 - v / 7.5)) : 1.5, pace = () => st.bud ? 1 : rate;
  const usable = k => { const e = E[k >> 1]; return COST[e.c] > 0 && (e.c === 7 || !!(e.f & (k & 1 ? 16 : 8)) || !(k & 1 && e.ow)); }, bad = new Set(), end = k => k & 1 ? E[k >> 1].a : E[k >> 1].b;
  // a state is edge * 2 + direction. Only those one can ride to and away from for ever, without a U-turn, are used
  const OK = (() => { const fw = new Map(), bw = new Map(), all = []; E.forEach((e, i) => { for (const d of [0, 1]) if (usable(i * 2 + d)) all.push(i * 2 + d); });
    for (const k of all) for (const [j, d] of out[end(k)]) { const q = j * 2 + d; if (j !== k >> 1 && usable(q)) { (fw.get(k) || fw.set(k, []).get(k)).push(q); (bw.get(q) || bw.set(q, []).get(q)).push(k); } }
    const flood = (m, a) => { const s = new Set([a]), l = [a]; while (l.length) for (const q of m.get(l.pop()) || []) if (!s.has(q)) { s.add(q); l.push(q); } return s; };
    let best = new Set(); for (const a of all.filter(k => E[k >> 1].c <= 1).filter((k, i) => i % 97 === 0)) { if (best.has(a)) continue; const f = flood(fw, a), b = flood(bw, a), s = new Set([...f].filter(k => b.has(k))); if (s.size > best.size) best = s; } return best; })();
  const next = k => out[end(k)].map(([j, d]) => j * 2 + d).filter(q => q >> 1 !== k >> 1 && OK.has(q) && !bad.has(q >> 1));
  const seen = new Map();      // how often each street has been ridden: fresh streets are preferred

  function search(k0) {        // cheapest way from the end of k0 to everywhere else
    const dist = new Map([[k0, 0]]), prev = new Map(), H = [[0, k0]], noise = new Map();
    const push = v => { let i = H.push(v) - 1; while (i) { const p = (i - 1) >> 1; if (H[p][0] <= H[i][0]) break; [H[p], H[i]] = [H[i], H[p]]; i = p; } }, pop = () => { const t = H[0], l = H.pop(); if (H.length) { H[0] = l; for (let i = 0; ;) { let c = 2 * i + 1; if (c >= H.length) break; if (c + 1 < H.length && H[c + 1][0] < H[c][0]) c++; if (H[i][0] <= H[c][0]) break; [H[c], H[i]] = [H[i], H[c]]; i = c; } } return t; };
    while (H.length) { const [d, k] = pop(); if (d > dist.get(k)) continue; for (const q of next(k)) { const i = q >> 1, e = E[i]; let w = noise.get(i); if (!w) noise.set(i, w = .8 + rnd() * .5); const n = d + e.L * COST[e.c] * w * (1 + .35 * Math.min(4, seen.get(i) || 0)); if (n < (dist.has(q) ? dist.get(q) : 1e18)) { dist.set(q, n); prev.set(q, k); push([n, q]); } } }
    return { dist, prev }; }
  function choose(k0) { const { dist, prev } = search(k0), l = [...dist.keys()].filter(k => k !== k0), e0 = E[k0 >> 1]; if (!l.length) return null; const far = Math.hypot(e0.mx, e0.my);
    const centre = rnd() < (far > 900 ? .75 : .4); let best = null, bs = -1;      // half of the trips go to the middle of town, the others anywhere
    for (let t = 0; t < 400; t++) { const k = l[Math.floor(rnd() * l.length)], e = E[k >> 1], D = Math.hypot(e.mx - e0.mx, e.my - e0.my), r = Math.hypot(e.mx, e.my); const s = rnd() + (D > 250 ? 1 : 0) + (D < 1500 || centre && far > 1300 ? 1 : 0) + (centre ? r < 420 ? 1 : 0 : r < 2300 ? 1 : 0); if (s > bs) { bs = s; best = k; } if (bs > 3) break; }
    const way = []; for (let k = best; k !== undefined && k !== k0; k = prev.get(k)) way.push(k); return way.reverse(); }

  // ---- the path: points about 1 m apart, moved sideways where a parked car, a post or a wall is in the way
  let P = null;
  const free = (x, y, th, z, m) => { const s = Math.sin(th), c = Math.cos(th); return clear(x, y, th, z, m) && clear(x + s * .35, y + c * .35, th, z, m) && clear(x + s * .7, y + c * .7, th, z, m); };      // posts and thin walls also count when they are between two points
  const clear = (x, y, th, z, m) => { const c = Math.cos(th) * m, s = Math.sin(th) * m; return !collides(x, y, th, z) && !TRAFFIC.still(x, y, th, z) && (!m || !collides(x + c, y - s, th, z) && !collides(x - c, y + s, th, z) && !TRAFFIC.still(x + c, y - s, th, z) && !TRAFFIC.still(x - c, y + s, th, z)); };
  const OFF = Array.from({ length: 25 }, (_, i) => (i - 12) * .2);
  function tidy(new0) {        // the new points from new0 on, and a little before them to have room to move aside: returns the edge that cannot be ridden, or -1
    const n0 = new0 && Math.min(new0, Math.max(P.lead, Math.ceil(P.s) + 4, new0 - 14));
    const X = P.X, Y = P.Y, n = X.length, T = [], Z = P.Z, bx = X.slice(n0), by = Y.slice(n0); let z = n0 ? Z[n0 - 1] : st.z;
    for (let i = n0; i < n; i++) { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1); T.push(Math.atan2(X[b] - X[a], Y[b] - Y[a])); const h = TOWN.LEVEL.step(X[i], Y[i], z); z = h === null ? TOWN.LEVEL.near(X[i], Y[i], z) : h; Z[i] = z; }
    const tight = T.map((t, i) => !free(X[n0 + i], Y[n0 + i], t, Z[n0 + i], .35)), N = n - n0;
    for (let a = 0; a < N; a++) { if (!tight[a]) continue; let b = a, l = a; while (b < N && b - l < 26) { if (tight[b]) l = b; b++; } const i0 = Math.max(0, a - 12), i1 = Math.min(N - 1, l + 12), K = OFF.length, C = [], B = [];
      for (let i = i0; i <= i1; i++) { const c = [], w = []; for (let k = 0; k < K; k++) { const o = OFF[k], x = X[n0 + i] + Math.cos(T[i]) * o, y = Y[n0 + i] - Math.sin(T[i]) * o, own = .08 * o * o + (free(x, y, T[i], Z[n0 + i], .35) ? 0 : free(x, y, T[i], Z[n0 + i], .2) ? 3 : 1000);
          if (i === i0) { c.push(k === 12 ? own : own + 1e5); w.push(0); continue; } let m = 1e9, q = 0; for (let j = Math.max(0, k - 1); j <= Math.min(K - 1, k + 1); j++) { const v = C[C.length - 1][j] + (j === k ? 0 : .06); if (v < m) { m = v; q = j; } } c.push(m + own); w.push(q); } C.push(c); B.push(w); }
      const F = C[C.length - 1]; let k = 12; if (F[12] > 900 && i1 === N - 1 || F[12] - Math.min(...F) > 900) k = F.indexOf(Math.min(...F)); const os = []; for (let i = C.length - 1; i >= 0; i--) { os[i] = OFF[k]; k = B[i][k]; }
      for (let i = 0; i < os.length; i++) { let s = 0, w = 0; for (let j = -1; j <= 1; j++) if (os[i + j] !== undefined) { s += os[i + j]; w++; } const o = s / w, q = i0 + i; X[n0 + q] = bx[q] + Math.cos(T[q]) * o; Y[n0 + q] = by[q] - Math.sin(T[q]) * o; }
      for (let i = i0; i <= i1; i++) if (i + n0 > P.lead && !free(X[n0 + i], Y[n0 + i], T[i], Z[n0 + i], .13)) return P.of(Math.max(new0, n0 + i)) >> 1;
      a = i1; }
    const V = P.V; if (!n0) for (let i = 0; i < Math.min(2, n); i++) V[i] = Math.min(V[i], cruise(i)); for (let i = Math.max(2, n0 - 3); i < n; i++) { let v = cruise(i); if (i < n - 2) { const d = Math.abs(wrap(Math.atan2(X[i + 2] - X[i], Y[i + 2] - Y[i]) - Math.atan2(X[i] - X[i - 2], Y[i] - Y[i - 2]))) / Math.max(1, Math.hypot(X[i + 2] - X[i - 2], Y[i + 2] - Y[i - 2]) / 2); v = Math.min(v, Math.max(st.bud ? 2.2 : 1.5, Math.sqrt((st.bud ? 3 : 1.5) / Math.max(d, 1e-3)))); } if (i >= n0 && [0, 1, 2, 3].some(j => tight[i - n0 + j])) v = Math.min(v, st.bud ? 4 : 2.8); V[i] = v; }
    for (let i = n - 2; i >= Math.max(0, n0 - 40); i--) V[i] = Math.min(V[i], Math.sqrt(V[i + 1] ** 2 + (st.bud ? 5 : 2.4)));
    return -1; }
  const fresh = () => ({ kind: 'bike', X: [], Y: [], V: [], Z: [], J: [], L: [], seg: [], s: 0, last: null, lead: 0, of(i) { let l = 0, h = this.seg.length - 1; while (l < h) { const m = (l + h + 1) >> 1; if (this.seg[m][0] <= i) l = m; else h = m - 1; } return this.seg[l][1]; } });
  const put = k => { P.seg.push([P.X.length, k]); TRAFFIC.follow(P, k >> 1, k & 1); };
  const at = s => { const { X, Y } = P, j = Math.min(X.length - 2, Math.floor(s)), f = Math.min(1, s - j); return [X[j] + (X[j + 1] - X[j]) * f, Y[j] + (Y[j + 1] - Y[j]) * f, Math.atan2(X[j + 1] - X[j], Y[j + 1] - Y[j])]; };
  // where on the path is the bike (looking on from s), and how must it steer to follow it: [place on the path, distance to it, angle to the aim, speed, steering]
  function aim(s, x, y, th, v, side) { const { X, Y } = P, n = X.length; let i = Math.max(0, Math.floor(s) - 2), b = 1e9, bi = i; for (const m = Math.min(n - 2, i + 8); i <= m; i++) { const dx = X[i + 1] - X[i], dy = Y[i + 1] - Y[i], t = Math.max(0, Math.min(1, ((x - X[i]) * dx + (y - Y[i]) * dy) / (dx * dx + dy * dy || 1))), d = Math.hypot(x - X[i] - t * dx, y - Y[i] - t * dy); if (d < b - 1e-6) { b = d; bi = i + t; } }
    const q = at(bi + 1.4 + .42 * v), gx = q[0] + Math.cos(q[2]) * side - x, gy = q[1] - Math.sin(q[2]) * side - y, al = wrap(Math.atan2(gx, gy) - th), far = Math.abs(al) > 1.1; return [bi, b, al, far ? .3 : P.V[Math.floor(bi)], far ? Math.sign(al) * .5 : Math.max(-.5, Math.min(.5, Math.atan(2.9 * Math.sin(al) / Math.max(1, Math.hypot(gx, gy)))))]; }
  function rehearse(n0) {      // ride the new stretch in thought: does the bike get through, also where it cuts a corner? Returns the edge where it does not, or -1
    const n = P.X.length; let s = Math.max(P.lead, n0 - 12); if (s > n - 8) return -1; let [x, y, th] = at(s), v = P.V[Math.floor(s)], steer = 0; const dt = .06;
    for (let t = 400 + 14 * (n - s); t > 0 && s < n - 6; t--) { const [s1, , , want, turn] = aim(s, x, y, th, v, 0); s = s1; v += Math.max(-4.5 * dt, Math.min(pull(v) * dt, want - v)); steer += (turn - steer) * Math.min(1, dt * 7); th += v * Math.tan(steer) / 1.45 * dt; x += Math.sin(th) * v * dt; y += Math.cos(th) * v * dt;
      if (!clear(x, y, th, P.Z[Math.floor(s)], 0)) return P.of(Math.max(n0, Math.floor(s))) >> 1; }
    return s < n - 6 ? P.of(Math.max(n0, Math.floor(s))) >> 1 : -1; }
  function fits(n0) {         // too fast for a narrow spot in the game? Then more slowly before the street is given up
    let e = rehearse(n0); for (const m of st.bud ? [4.5, 2.8] : []) { if (e < 0) break; const V = P.V; for (let i = Math.max(0, n0 - 6); i < V.length; i++) V[i] = Math.min(V[i], m); for (let i = Math.min(V.length - 2, n0); i >= Math.max(0, n0 - 40); i--) V[i] = Math.min(V[i], Math.sqrt(V[i + 1] ** 2 + 5)); e = rehearse(n0); }
    return e; }
  let todo = [], detour = 0;      // detour: how often the way ahead was barred and another one had to be found
  // riding to an address (NAV): the path ends beside the house, with a few metres more to steer by
  const goal = () => NAV.goal;
  function finish() { const g = goal(), a = P.seg[P.seg.length - 1][0], [x, y] = TRAFFIC.at(E[g.e], g.s); let b = 1e9, m = a; for (let i = a; i < P.X.length; i++) { const d = Math.hypot(P.X[i] - x, P.Y[i] - y); if (d < b) { b = d; m = i; } } P.end = m; for (const q of ['X', 'Y', 'V']) P[q].length = Math.min(P[q].length, m + 8); }
  function onward() {          // one more stretch of about 80 m of the trip, so that no single picture takes long to work out. At the end of a trip a new destination is picked
    const k0 = P.last[0] * 2 + P.last[1]; if (P.end !== undefined) return; if (!todo.length && goal()) { todo = NAV.onward(k0); if (!todo) { todo = []; P.short = true; P.end = Math.max(0, P.X.length - 8); return; } } if (!todo.length) { todo = choose(k0) || []; if (!todo.length) bad.add(k0 >> 1); return; }
    const n = P.X.length, m = Math.max(0, n - 60), tail = ['X', 'Y', 'V', 'Z'].map(a => P[a].slice(m)), keep = { L: P.L.length, J: P.J.length, seg: P.seg.length, last: P.last, tx: P.tx, ty: P.ty }, now = []; while (todo.length && P.X.length - n < 80) { put(todo[0]); now.push(todo.shift()); } if (goal() && !todo.length) finish();
    let e = tidy(n); if (e < 0) e = fits(n); if (e < 0) { for (const k of now) seen.set(k >> 1, (seen.get(k >> 1) || 0) + 1); return; }
    bad.add(e); todo = []; ['X', 'Y', 'V', 'Z'].forEach((a, i) => { P[a].length = m; P[a].push(...tail[i]); }); for (const a of ['L', 'J', 'seg']) P[a].length = keep[a]; P.last = keep.last; P.tx = keep.tx; P.ty = keep.ty; if (goal()) { P.end = undefined; NAV.along(P.of(Math.floor(P.s))); } }
  function begin() {           // from the bike straight to the nearest line it can follow
    todo = []; const c = [], G = goal(), all = G ? NAV.solve() : OK; for (const k of all) { const e = E[k >> 1]; if (bad.has(k >> 1) || Math.hypot(e.mx - st.x, e.my - st.y) > 70 + e.L / 2) continue; for (let s = 1; s < e.L - 1; s += 2) { const p = TRAFFIC.at(e, s), d = Math.hypot(p[0] - st.x, p[1] - st.y); if (d < 60) { const a = TRAFFIC.at(e, s - 1), b = TRAFFIC.at(e, s + 1), g = k & 1 ? -1 : 1; c.push([(G ? NAV.cost(k, s) + 2 * d : 0) + d + (G ? 9 : 5) * (1 - Math.cos(Math.atan2((b[0] - a[0]) * g, (b[1] - a[1]) * g) - st.th)), k, p, s]); } } }
    c.sort((a, b) => a[0] - b[0]); const tried = new Set();
    for (const [cost, k, p, s0] of c) { if (cost > 1e8) break; if (tried.has(k)) continue; tried.add(k); if (tried.size > 24) break; P = fresh(); P.lead = 0; put(k); let i = 0, b = 1e9; P.X.forEach((x, j) => { const d = Math.hypot(x - p[0], P.Y[j] - p[1]); if (d < b) { b = d; i = j; } }); i = Math.min(P.X.length - 1, i + 2); const last = G && NAV.direct(k, s0); if (last) { finish(); if (P.end < i) i = P.end; }
      const D = Math.hypot(P.X[i] - st.x, P.Y[i] - st.y), th = Math.atan2(P.X[i] - st.x, P.Y[i] - st.y), n = Math.max(1, Math.round(D)); let ok = true, z = st.z; for (let j = 1; ok && j <= n; j++) { const x = st.x + (P.X[i] - st.x) * j / n, y = st.y + (P.Y[i] - st.y) * j / n, h = TOWN.LEVEL.step(x, y, z); if (h === null) ok = false; else { z = h; ok = free(x, y, th, z, 0); } }
      if (!ok) continue; const lx = [], ly = [], lv = []; for (let j = 0; j < n; j++) { lx.push(st.x + (P.X[i] - st.x) * j / n); ly.push(st.y + (P.Y[i] - st.y) * j / n); lv.push(st.bud ? 4.5 : 3); }
      for (const [a, l] of [['X', lx], ['Y', ly], ['V', lv]]) P[a].splice(0, i, ...l); for (const l of P.L) l.i += n - i; P.L = P.L.filter(l => l.i > n); P.J = []; P.lead = n; if (last) P.end += n - i; for (const q of P.seg) if (q[0]) q[0] += n - i; if (tidy(0) < 0 && fits(0) < 0) { for (let t = 0; t < 12 && P.X.length - n < 50 && P.end === undefined; t++) onward(); if (P.X.length - n >= 50 || P.end !== undefined && !P.short) { if (G) NAV.along(k); return true; } } }
    P = null; return false; }
  // out of a courtyard or another corner without a way on: first the nearest road, then the nearest line that can be ridden from
  function elsewhere() { if (toRoad(true) && begin()) return true; const { x, y, z, th } = st, l = [...(goal() ? NAV.solve() : OK)].filter(k => !bad.has(k >> 1) && E[k >> 1].L > 25).map(k => [Math.hypot(E[k >> 1].mx - x, E[k >> 1].my - y), k]).sort((a, b) => a[0] - b[0]).slice(0, 80);
    for (const [, k] of l) { const e = E[k >> 1]; P = fresh(); put(k); const i = P.X.length >> 1, a = Math.max(0, i - 1), t = Math.atan2(P.X[i + 1] - P.X[a], P.Y[i + 1] - P.Y[a]), h = TOWN.LEVEL.start(P.X[i], P.Y[i], e.f & 128); if (!free(P.X[i], P.Y[i], t, h, .1)) continue; Object.assign(st, { x: P.X[i], y: P.Y[i], z: h, th: t, v: 0, steer: 0, pit: 0, camTh: t }); if (begin()) return true; }
    Object.assign(st, { x, y, z, th }); P = null; return false; }
  const start = () => begin() || elsewhere();

  // ---- riding
  let wait = 0, still = 0, idle = 0, hx = 0, hy = 0, side = 0, sideT = 0, backT = 0, on = false, lock = null, tries = 0;
  const SPEED = [1, 1.5, 2, 3]; let rate = 1; try { const k = +localStorage.getItem('rundtur-fart'); if (SPEED.includes(k)) rate = k; } catch (e) { }
  const label = () => { const b = $('demo'); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.textContent = tr(on ? 'demoOff' : 'demoOn'); b.title = tr('demoTitle'); $('fart').hidden = !on; $('f_l').textContent = tr('spd'); SPEED.forEach((k, i) => { const q = $('fart').querySelectorAll('button')[i], t = String(k).replace('.', LANG === 'da' ? ',' : '.'); q.textContent = t + '×'; q.title = tr('spdTitle')(t); q.setAttribute('aria-label', q.title); q.setAttribute('aria-pressed', k === rate); q.classList.toggle('on', k === rate); }); };
  function speed(k) { if (!SPEED.includes(k) || st.bud) return; rate = k; try { localStorage.setItem('rundtur-fart', k); } catch (e) { } label(); NAV.show(); }
  const awake = async () => { try { if (on && !lock && !document.hidden && navigator.wakeLock) { const l = await navigator.wakeLock.request('screen'); if (!on) { l.release(); return; } lock = l; l.addEventListener('release', () => { if (lock === l) lock = null; }); } } catch (e) { } };      // the screen must not go to sleep in the middle of it
  function set(v, msg) { if (v === on) return; if (v && st.bud && !BUD.may()) { BUD.auto(); return; } if (v) { detour = 0; st.v = Math.max(0, st.v); st.halt = false; reset(); if (!start()) { bad.clear(); if (!start()) return; } } else st.halt = true; on = st.demo = v; if (!on) { P = null; if (lock) { lock.release(); lock = null; } } else { hideIntro(); orb.yaw = 0; awake(); } if (msg !== false) toast(tr(NAV.goal ? on ? 'navRide' : 'navOwn' : on ? 'demoGo' : 'demoEnd')); label(); NAV.show(); }
  function reset() { wait = still = idle = side = sideT = backT = 0; hx = st.x; hy = st.y; }
  function again() { reset(); if (goal()) NAV.solve(); tries++; if ((tries > 1 || !begin()) && !elsewhere()) { bad.clear(); if (!elsewhere()) set(false); } }
  function trim() { const n = Math.floor(P.s) - 60; if (n < 200) return; for (const a of ['X', 'Y', 'V', 'Z']) P[a].splice(0, n); P.s -= n; if (P.end !== undefined) P.end -= n; P.lead = Math.max(0, P.lead - n); P.L = P.L.filter(l => (l.i -= n) > -5); P.J = []; const k = P.seg.findIndex((q, i) => i === P.seg.length - 1 || P.seg[i + 1][0] > n); P.seg.splice(0, k); for (const q of P.seg) q[0] = Math.max(0, q[0] - n); }
  const V2 = { v: 0, want: 0 }; let why = [];
  const PASS = -1.35;      // metres to the left of the line while passing
  function overtake(v) {
    const sn = Math.sin(st.th), cs = Math.cos(st.th);
    if (side === PASS) {      // out there already: stay out until the other one is well behind
      if (TRAFFIC.BIKES.some(o => { if (!o.on || Math.abs(o.z - st.z) > 2) return false; const dx = o.x - st.x, dy = o.y - st.y, al = dx * sn + dy * cs; return al > -3 && al < 9 && Math.abs(dx * cs - dy * sn) < 3 && Math.cos(o.th - st.th) > .5 && o.v / pace() < v - .3; })) sideT = Math.max(sideT, .8);
      return; }
    if (side || st.v < 1.5 || v < 2) return;
    let slow = null, far = 0;
    for (const o of TRAFFIC.BIKES) { if (!o.on || Math.abs(o.z - st.z) > 2 || Math.cos(o.th - st.th) < .7 || o.v / pace() > v - .7 || Math.hypot(o.x - st.x, o.y - st.y) > 16) continue; for (let j = 2; j < 14; j++) { const p = at(P.s + j); if (Math.hypot(o.x - p[0], o.y - p[1]) < .9) { slow = o; far = j; break; } } if (slow) break; }
    if (!slow) return;
    for (const c of TRAFFIC.CARS.concat(TRAFFIC.BIKES)) { if (!c.on || c === slow || Math.abs(c.z - st.z) > 2) continue; const dx = c.x - st.x, dy = c.y - st.y, al = dx * sn + dy * cs, la = dx * cs - dy * sn - PASS, on = Math.cos(c.th - st.th) < -.5; if (al > (c.kind === 'car' ? -8 : -3) && al < (on ? 40 : far + 6) && Math.abs(la) < (c.kind === 'car' ? 1.8 : 1)) return; }
    for (let j = 1; j < far + 10; j++) { const p = at(P.s + j), o = PASS * Math.min(1, j / 3), x = p[0] + Math.cos(p[2]) * o, y = p[1] - Math.sin(p[2]) * o; if (!free(x, y, p[2], st.z, 0) || TRAFFIC.hit(x, y, p[2])) return; }
    side = PASS; sideT = 2.5; }
  function drive(dt) {         // the speed and the turn of the front box that the rider wants now
    if (P.X.length - P.s < 150) { trim(); onward(); if (P.end === undefined && P.X.length - P.s < 12) { again(); return null; } }
    sideT -= dt; if (sideT <= 0) side = 0; const [s1, b, al, v0, want0] = aim(P.s, st.x, st.y, st.th, st.v, side); let v = v0, want = want0; P.s = s1;
    if (b > 7) { again(); return null; }
    if (P.end !== undefined) { const m = P.end - P.s; v = Math.min(v, Math.sqrt((st.bud ? 5 : 2.2) * Math.max(0, m - .4))); if (m < .8 || m < 2 && st.v < .3) { const a = P.short; if (a && detour++ < 3 && begin()) return null; set(false, false); if (a) toast(tr('navClosest')(NAV.goal.label)); else NAV.arrived(); return null; } }
    // red lights
    const g = { kind: 'bike', L: P.L, s: P.s + .8, v: st.v }, [rg] = TRAFFIC.redGap(g); let red = false; if (rg < 1e8) { v = Math.min(v, rg < .4 ? 0 : Math.sqrt((st.bud ? 5 : 3) * (rg - .3))); red = rg < 4; }
    // a slower cyclist ahead: go past on the left when the way out there is clear
    overtake(v);
    // others: where will they be when the bike gets there?
    let by = null, gap = 1e9; const s0 = Math.sin(st.th), c0 = Math.cos(st.th), reach = Math.min(st.bud ? 24 : 18, 5 + st.v * 2.4);
    const near = (o, r, soft) => { const dx = o.x + (o.dx || 0) - st.x, dy = o.y + (o.dy || 0) - st.y; if (dx * dx + dy * dy > 900 || Math.abs((o.z || 0) - st.z) > 2) return; const ov = soft ? 0 : o.v / pace(), ux = Math.sin(o.th) * ov, uy = Math.cos(o.th) * ov;
      for (let j = 1.4; j < reach; j += .8) { const p = at(P.s + j), t = Math.min(2.5, Math.max(0, j - 1.5) / Math.max(1.5, st.v)), px = p[0] + Math.cos(p[2]) * side - st.x, py = p[1] - Math.sin(p[2]) * side - st.y; if ((dx + ux * t - px) ** 2 + (dy + uy * t - py) ** 2 < r * r) { const G = Math.max(0, j - 1.9); if (soft) { PED.ring(); v = Math.min(v, 1.5 + (st.bud ? .8 : .5) * G); } else if (G < gap) { gap = G; by = o; } break; } } };
    for (const c of TRAFFIC.CARS) if (c.on && Math.abs(c.x - st.x) < 32 && Math.abs(c.y - st.y) < 32) for (const o of c.bus ? [-5.1, -3.4, -1.7, 0, 1.7, 3.4, 5.1] : [-1.35, 0, 1.35]) near({ x: c.x + Math.sin(c.th) * o, y: c.y + Math.cos(c.th) * o, z: c.z, th: c.th, v: c.v, c }, c.bus ? 1.8 : 1.45);
    for (const o of TRAFFIC.BIKES) if (o.on) near(o, .85); for (const o of TRAFFIC.PEDS) if (o.on) near(o, .7, true); if (Math.hypot(st.x, st.y) < 400) for (const o of PED.W) near(o, .7, true);
    if (by) { const ov = Math.max(0, by.v / pace() * Math.cos(by.th - st.th)); v = Math.min(v, wait > 4 && gap > .6 ? .8 : gap < .3 ? 0 : Math.sqrt(ov * ov + (st.bud ? 5 : 3) * (gap - .2))); }
    const queue = by && (by.c || by).queue; if (red || queue) wait = still = 0; else if (st.v < .3) wait += dt / pace(); else if (st.v > 1.5) wait = 0;
    if (by && wait > 18 && by.v < .3) { TRAFFIC.send(by.c || by); wait = 0; return V2.v = V2.want = 0, V2; }      // the bike and a car wait for each other: the car gives in
    if (by && !red && !queue && wait > 5 && !side) for (const o of [-1.8, 1.4, -2.8, 2.2, -3.6]) { let ok = true; for (let j = 0; ok && j < 12; j += 1) { const p = at(P.s + j), f = Math.min(1, j / 3), x = p[0] + Math.cos(p[2]) * o * f, y = p[1] - Math.sin(p[2]) * o * f; ok = free(x, y, p[2], st.z, 0) && !TRAFFIC.hit(x, y, p[2]); } if (ok) { side = o; sideT = 7; break; } }
    if (Math.hypot(st.x - hx, st.y - hy) > 2) { hx = st.x; hy = st.y; still = idle = 0; if (P.s > 40) tries = 0; }
    else if ((idle += dt / pace()) > 75) { bad.add(P.of(Math.floor(P.s)) >> 1); tries = 2; again(); return null; }      // longer than any red light: the traffic here has locked up
    else if ((still += dt) > 18) { if (!by) { if (bad.size > 60) bad.clear(); bad.add(P.of(Math.floor(P.s)) >> 1); } again(); return null; }
    if (backT <= 0 && !red && !queue && (!by || gap > 1) && wait > 1.2 && st.v < .15) { backT = 1.7; wait = 0; }      // up against something: back out and have another go
    if (backT > 0) { backT -= dt; wait = 0; v = -1.1; want = Math.abs(al) > .08 ? -Math.sign(al) * .45 : 0; }
    why = [by, gap, red, queue, v]; V2.v = v; V2.want = want; return V2; }

  $('demo').addEventListener('click', e => { set(!on); e.currentTarget.blur(); }); $('i_demo').addEventListener('click', e => { e.stopPropagation(); hideIntro(); set(true); e.currentTarget.blur(); });
  $('fart').querySelectorAll('button').forEach((b, i) => b.addEventListener('click', () => { b.blur(); speed(SPEED[i]); }));
  document.addEventListener('visibilitychange', awake); label();
  return { set, toggle: () => set(!on), drive, pull, label, speed, faster: d => speed(SPEED[Math.max(0, Math.min(SPEED.length - 1, SPEED.indexOf(rate) + d))]), get rate() { return st.bud ? 1 : rate; }, again, reset, start, OK, bad, free, get on() { return on; }, get path() { return P; }, get why() { return { by: why[0], gap: why[1], red: why[2], queue: why[3], v: why[4], wait, still, side, backT, tries }; }, get wait() { return wait; }, get still() { return still; } };
})();

// ---------------------------------------------------------------- route to an address: search, shortest way, blue line on the road, directions. DEMO can ride it
const NAV = (() => {
  const { E, out, at } = TRAFFIC, COST = [1.15, 1.05, 1, 1.5, 1.6, 1, 0, 1.1], wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), end = k => k & 1 ? E[k >> 1].a : E[k >> 1].b;
  // a state is edge * 2 + direction, as in DEMO. Also dead ends, service roads and tracks can be used here, but not footpaths
  const may = k => { const e = E[k >> 1]; return COST[e.c] > 0 && (e.c === 7 || !!(e.f & (k & 1 ? 16 : 8)) || !(k & 1 && e.ow)); }, next = k => out[end(k)].map(([j, d]) => j * 2 + d).filter(q => q >> 1 !== k >> 1 && may(q));
  const prev = (() => { const m = new Map(); E.forEach((e, i) => { for (const k of [i * 2, i * 2 + 1]) if (may(k)) for (const q of next(k)) (m.get(q) || m.set(q, []).get(q)).push(k); }); return k => m.get(k) || []; })();
  const reach = (() => { const s = new Set(DEMO.OK), l = [...s]; while (l.length) for (const q of next(l.pop())) if (!s.has(q)) { s.add(q); l.push(q); } return s; })();      // where one can get to from the streets of the town
  let G = null, C = null, NX = null, solved = '', R = null, off = 0, offT = 0, top = 0;

  function project(e, x, y) { let b = 1e9, s = 0; for (let i = 1; i < e.pts.length; i++) { const p = e.pts[i - 1], q = e.pts[i], dx = q[0] - p[0], dy = q[1] - p[1], t = Math.max(0, Math.min(1, ((x - p[0]) * dx + (y - p[1]) * dy) / (dx * dx + dy * dy || 1))), d = Math.hypot(x - p[0] - t * dx, y - p[1] - t * dy); if (d < b) { b = d; s = e.cum[i - 1] + t * (e.cum[i] - e.cum[i - 1]); } } return [b, s]; }
  const plain = n => n.toLowerCase().replace(/[^a-zæøåé]/g, '');      // "H.C. Andersens Gade" and "H.C.Andersensgade" are the same street
  // the place on the road that belongs to an address: preferably on the street it is named after, otherwise the nearest way in
  function snap(a, ok) { let b = 1e9, r = null; const street = plain(!a.cat && a.street || (a.label || '').replace(/\s+\d+\s*\S?$/, '')); E.forEach((e, i) => { if (!ok(i * 2) && !ok(i * 2 + 1)) return; const [d, s] = project(e, a.x, a.y), v = d + (plain(e.name) === street ? 0 : 40) + (e.c === 3 || e.c === 4 ? 5 : 0); if (v < b) { b = v; r = { e: i, s: Math.max(Math.min(1, e.L / 2), Math.min(e.L - Math.min(1, e.L / 2), s)) }; } }); return r; }
  const direct = (k, s) => k >> 1 === G.e && (k & 1 ? s >= G.s : s <= G.s), w = k => E[k >> 1].L * COST[E[k >> 1].c];
  // cheapest way from the end of every state to the goal, worked out backwards from the goal once
  function solve() { const bad = DEMO.bad, key = G.e + '/' + G.s + '/' + bad.size; if (key === solved) return C.keys(); solved = key; C = new Map(); NX = new Map(); const H = [];
    const push = v => { let i = H.push(v) - 1; while (i) { const p = (i - 1) >> 1; if (H[p][0] <= H[i][0]) break; [H[p], H[i]] = [H[i], H[p]]; i = p; } }, pop = () => { const t = H[0], l = H.pop(); if (H.length) { H[0] = l; for (let i = 0; ;) { let c = 2 * i + 1; if (c >= H.length) break; if (c + 1 < H.length && H[c + 1][0] < H[c][0]) c++; if (H[i][0] <= H[c][0]) break; [H[c], H[i]] = [H[i], H[c]]; i = c; } } return t; };
    const relax = (q, n) => { for (const k of prev(q)) if (!bad.has(k >> 1) && n < (C.has(k) ? C.get(k) : 1e18)) { C.set(k, n); NX.set(k, q); push([n, k]); } };
    const ge = E[G.e]; if (!bad.has(G.e)) for (const k of [G.e * 2, G.e * 2 + 1]) if (may(k)) relax(k, (k & 1 ? ge.L - G.s : G.s) * COST[ge.c]);
    while (H.length) { const [n, k] = pop(); if (n > C.get(k) || k >> 1 === G.e) continue; relax(k, n + w(k)); }
    if (!bad.has(G.e)) for (const k of [G.e * 2, G.e * 2 + 1]) if (may(k) && !C.has(k)) C.set(k, 1e9);      // on the goal's own street the way may go straight there
    return C.keys(); }
  const cost = (k, s) => direct(k, s) ? Math.abs(G.s - s) * COST[E[k >> 1].c] : C.has(k) ? C.get(k) + (k & 1 ? s : E[k >> 1].L - s) * COST[E[k >> 1].c] : 1e9;
  function onward(k) { solve(); if (!NX.has(k)) return null; const l = []; do { k = NX.get(k); l.push(k); } while (k >> 1 !== G.e && NX.has(k)); return l[l.length - 1] >> 1 === G.e ? l : null; }

  // ---- the line to follow: the same lane, about 1 m between the points, as the cyclists use
  const head = (k, s) => { const e = E[k >> 1], a = at(e, s - 1), b = at(e, s + 1); return Math.atan2(b[0] - a[0], b[1] - a[1]) + (k & 1 ? Math.PI : 0); };
  const nearest = (P, a, x, y) => { let b = 1e9, m = a; for (let i = a; i < P.X.length; i++) { const d = Math.hypot(P.X[i] - x, P.Y[i] - y); if (d < b) { b = d; m = i; } } return m; };
  function build(k0, s0) { const way = direct(k0, s0) ? [k0] : [k0, ...(onward(k0) || [])]; if (way[way.length - 1] >> 1 !== G.e || way.length < 2 && !direct(k0, s0)) return null; const P = { kind: 'bike', X: [], Y: [], V: [], J: [], L: [], last: null }, seg = [];
    for (const k of way) { seg.push(P.X.length); TRAFFIC.follow(P, k >> 1, k & 1); }
    const z = at(E[G.e], G.s), m = nearest(P, seg[seg.length - 1], z[0], z[1]), p0 = at(E[k0 >> 1], s0), n0 = way.length > 1 ? seg[1] : m; let i0 = 0, b = 1e9; for (let i = 0; i <= n0; i++) { const d = Math.hypot(P.X[i] - p0[0], P.Y[i] - p0[1]); if (d < b) { b = d; i0 = i; } }
    const X = P.X.slice(i0, m + 1), Y = P.Y.slice(i0, m + 1); if (X.length < 2) { const h = head(way[way.length - 1], G.s), x = X[0] ?? z[0], y = Y[0] ?? z[1]; X.length = Y.length = 0; X.push(x - Math.sin(h), x); Y.push(y - Math.cos(h), y); }
    aside(X, Y, E[k0 >> 1].f & 128); const h1 = head(way[way.length - 1], G.s), side = Math.cos(h1) * (G.x - z[0]) - Math.sin(h1) * (G.y - z[1]), dist = Math.hypot(G.x - z[0], G.y - z[1]);
    return { X, Y, way, turns: turns(way, seg.map(i => i - i0)), up: !!(E[k0 >> 1].f & 128), side: Math.abs(side) < 2 || Math.abs(side) < dist * .4 ? 0 : Math.sign(side) }; }
  // round parked cars, posts and corners: every point that is in the way is moved sideways, and the points before and after it follow softly
  function aside(X, Y, up) { const n = X.length, O = new Float32Array(n), T = []; let z = TOWN.LEVEL.start(X[0], Y[0], up), any = false;
    for (let i = 0; i < n; i++) { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), t = Math.atan2(X[b] - X[a], Y[b] - Y[a]), h = TOWN.LEVEL.step(X[i], Y[i], z); T.push(t); z = h === null ? TOWN.LEVEL.near(X[i], Y[i], z) : h; for (const o of [0, -.4, .4, -.8, .8, -1.2, 1.2, -1.6, 1.6, -2, 2, -2.5, 2.5, -3]) if (DEMO.free(X[i] + Math.cos(t) * o, Y[i] - Math.sin(t) * o, t, z, .3)) { O[i] = o; any = any || !!o; break; } }
    if (!any) return; const W = O.map((_, i) => { let m = 0; for (let j = Math.max(0, i - 4); j <= Math.min(n - 1, i + 4); j++) if (Math.abs(O[j]) > Math.abs(m)) m = O[j]; return m; });
    for (let i = 0; i < n; i++) { let q = 0, c = 0; for (let j = Math.max(0, i - 4); j <= Math.min(n - 1, i + 4); j++) { q += W[j]; c++; } X[i] += Math.cos(T[i]) * q / c; Y[i] -= Math.sin(T[i]) * q / c; } }
  function turns(way, seg) { const T = [], rb = k => !!(E[k >> 1].f & 64), hin = k => { const e = E[k >> 1], s = Math.max(0, e.L - Math.max(3, Math.min(10, e.L / 2))); return head(k, k & 1 ? e.L - s : s); }, hout = k => { const e = E[k >> 1], s = Math.min(e.L, Math.max(3, Math.min(10, e.L / 2))); return head(k, k & 1 ? e.L - s : s); };
    for (let i = 0; i + 1 < way.length; i++) { const a = way[i]; let j = i + 1; if (rb(a)) continue; const round = rb(way[j]); while (round && j < way.length - 1 && rb(way[j])) j++; const b = way[j], ang = wrap(hout(b) - hin(a)), n0 = E[a >> 1].name, n1 = E[b >> 1].name;
      const t = { i: seg[i + 1], ang, name: n1, from: n0, rb: round, big: out[end(a)].length > 2 }, l = T[T.length - 1]; if (l && !l.rb && !round && t.i - l.i < 15) { l.ang = wrap(l.ang + ang); l.name = n1; l.big = l.big || t.big; } else T.push(t); }
    return T.filter(t => t.i > 0 && (t.rb || Math.abs(t.ang) > .6 && t.big || t.name !== t.from && t.name && (t.from || Math.abs(t.ang) > .35))).map(t => { const a = Math.abs(t.ang); return { i: t.i, rb: t.rb, name: t.name, d: a < .35 ? 's' : t.ang > 0 ? a < .8 ? 'r' : 'R' : a < .8 ? 'l' : 'L' }; }); }

  // ---- drawn on the road, with a marker at the end
  const line = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.ShaderMaterial({ uniforms: { uS: { value: 0 }, uE: { value: 0 } }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -5, polygonOffsetUnits: -10, side: THREE.DoubleSide,
    vertexShader: 'varying vec2 q;void main(){q=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `varying vec2 q;uniform float uS,uE;void main(){float u=abs(q.x-.5)*2.,c=smoothstep(.0,.06,fract(q.y/3.+u*.17))*smoothstep(.34,.28,fract(q.y/3.+u*.17));
      vec3 col=mix(vec3(.01,.20,.75),vec3(.55,.85,1.),c);gl_FragColor=vec4(col,(.55+.35*c)*smoothstep(1.,.86,u)*smoothstep(uS-1.,uS+3.,q.y));
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }` })); line.frustumCulled = false; line.renderOrder = 2.6; line.visible = false; scene.add(line);
  const pin = new THREE.Group(); { const m = new THREE.MeshBasicMaterial({ color: new THREE.Color(.02, .32, .95), toneMapped: false }), a = new THREE.Mesh(new THREE.SphereGeometry(.42, 24, 16), m), b = new THREE.Mesh(new THREE.ConeGeometry(.37, .95, 24), m), c = new THREE.Mesh(new THREE.SphereGeometry(.18, 16, 12), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false })), d = c.clone(); a.position.y = 3.4; b.rotation.x = Math.PI; b.position.y = 2.75; c.position.set(0, 3.4, .3); d.position.set(0, 3.4, -.3); pin.add(a, b, c, d); } pin.visible = false; scene.add(pin);
  function paint() { const n = R.X.length, p = [], uv = [], ix = []; let z = TOWN.LEVEL.start(R.X[0], R.Y[0], R.up); if (Math.hypot(R.X[0] - st.x, R.Y[0] - st.y) < 25) z = TOWN.LEVEL.near(R.X[0], R.Y[0], st.z); R.Z = [];
    for (let i = 0; i < n; i++) { const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1), L = Math.hypot(R.X[b] - R.X[a], R.Y[b] - R.Y[a]) || 1, nx = (R.Y[b] - R.Y[a]) / L * .32, ny = -(R.X[b] - R.X[a]) / L * .32, h = TOWN.LEVEL.step(R.X[i], R.Y[i], z); z = h === null ? TOWN.LEVEL.near(R.X[i], R.Y[i], z) : h; R.Z.push(z); p.push(R.X[i] - nx, z + .05, -(R.Y[i] - ny), R.X[i] + nx, z + .05, -(R.Y[i] + ny)); uv.push(0, i, 1, i); if (i) { const v = 2 * i; ix.push(v - 2, v - 1, v, v - 1, v + 1, v); } }
    line.geometry.dispose(); const g = line.geometry = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); line.visible = true;
    const h = Math.atan2(R.X[n - 1] - R.X[n - 2], R.Y[n - 1] - R.Y[n - 2]), o = 1.3 * (R.side || 1); pin.position.set(R.X[n - 1] + Math.cos(h) * o, z, -(R.Y[n - 1] - Math.sin(h) * o)); pin.visible = true; }
  function use(r) { if (!r) return false; R = r; R.s = top = 0; off = offT = 0; paint(); progress(); show(); return true; }
  const along = k => use(build(k, project(E[k >> 1], st.x, st.y)[1]));
  function plan() {            // from where the bike is
    solve(); const l = []; for (const k of C.keys()) { const e = E[k >> 1]; if (Math.hypot(e.mx - st.x, e.my - st.y) > 400 + e.L) continue; const [d, s] = project(e, st.x, st.y), c = cost(k, s); if (c < 1e8) l.push([(d > 60 ? 1e5 + 100 * d : 3 * d) + 9 * (1 - Math.cos(head(k, s) - st.th)) + c, k, s]); }
    l.sort((a, b) => a[0] - b[0]); for (const [, k, s] of l.slice(0, 5)) if (use(build(k, s))) return true; return false; }
  function progress() { const n = R.X.length; let b = 1e9, m = R.s; for (let i = Math.max(0, Math.floor(R.s) - 30); i < Math.min(n - 1, R.s + 45); i++) { const dx = R.X[i + 1] - R.X[i], dy = R.Y[i + 1] - R.Y[i], t = Math.max(0, Math.min(1, ((st.x - R.X[i]) * dx + (st.y - R.Y[i]) * dy) / (dx * dx + dy * dy || 1))), d = Math.hypot(st.x - R.X[i] - t * dx, st.y - R.Y[i] - t * dy) + Math.abs(i + t - R.s) * .02; if (d < b) { b = d; m = i + t; } } R.s = m; off = b; top = Math.max(top, m); line.material.uniforms.uS.value = m; }

  function clear() { G = R = null; solved = ''; line.visible = pin.visible = false; show(); }
  function say(m) { toast(m); toastT = 7; }
  function arrived() { const g = G, r = R, n = r.X.length - 1, d = Math.hypot(g.x - r.X[n], g.y - r.Y[n]); clear(); say(d > 60 ? tr('navFar')(g.label, metres(d)) : tr('navAt')(g.label, r.side)); }
  // a and from: { street, label, x, y }. Without from, the ride starts where the bike is
  function go(a, from, auto) { DEMO.set(false, false); DEMO.bad.clear(); if (![a.x, a.y].every(Number.isFinite)) return false; const g = snap(a.snapAs ? { ...a, label: a.snapAs } : a, k => reach.has(k)); if (!g) return false; const old = G; G = { ...g, x: a.x, y: a.y, label: a.label, cat: a.cat || '', id: a.id || '' }; solved = ''; solve();
    if (from) { const q = snap(from, k => cost(k, k >> 1 === G.e ? G.s : 0) < 1e8), k = q && [q.e * 2, q.e * 2 + 1].filter(k => may(k)).sort((x, y) => cost(x, q.s) - cost(y, q.s))[0], r = q && cost(k, q.s) < 1e8 && build(k, q.s); if (!r) { G = old; solved = ''; return false; }
      let ok = false; for (let i = 0; !ok && i < Math.min(60, r.X.length - 1); i++) { const x = r.X[i], y = r.Y[i], th = Math.atan2(r.X[i + 1] - x, r.Y[i + 1] - y), z = TOWN.LEVEL.start(x, y, r.up); for (const o of [0, -.6, .6, -1.3, 1.3]) { const u = x + Math.cos(th) * o, v = y - Math.sin(th) * o; if (DEMO.free(u, v, th, z, .1) && !TRAFFIC.hit(u, v, th)) { Object.assign(st, { x: u, y: v, z, th, v: 0, steer: 0, pit: 0, camTh: th, halt: false }); ok = true; break; } } }
      if (!ok) { const x = r.X[0], y = r.Y[0]; PLACE.put(x, y, Math.atan2(r.X[1] - x, r.Y[1] - y), TOWN.LEVEL.start(x, y, r.up)); st.v = 0; st.camTh = st.th; } orb.yaw = 0; TRAFFIC.reset && TRAFFIC.reset(); use(r); }
    else if (!plan()) { G = old; solved = ''; if (!old) clear(); return false; }
    hideIntro(); if (auto) DEMO.set(true); show(); return true; }

  // ---- the panel with the next turn
  const ICON = { s: 'M12 20V4M6 10l6-6 6 6', R: 'M7 20v-8a3 3 0 0 1 3-3h9M14 4l5 5-5 5', r: 'M8 20v-6l9-9M10 5h7v7', b: 'M6 20V9a5 5 0 0 1 10 0v7M12 12l4 4 4-4', g: 'M6 21V4h12l-3 4 3 4H6' };
  const metres = d => d >= 950 ? (d / 1000).toFixed(1).replace('.', LANG === 'da' ? ',' : '.') + ' km' : Math.max(10, Math.round(d / 10) * 10) + ' m', put = (id, t) => { if ($(id).textContent !== t) $(id).textContent = t; };
  function show() { $('vej').hidden = !G || !R; if (!G || !R) return; const left = R.X.length - 1 - R.s, t = R.turns.find(t => t.i > R.s - 1), i = Math.min(R.X.length - 2, Math.floor(R.s)), away = Math.cos(st.th - Math.atan2(R.X[i + 1] - R.X[i], R.Y[i + 1] - R.Y[i])) < -.5, back = !DEMO.on && away && left > 8;
    const d = back ? 'b' : t ? t.d : 'g', near = t && t.i - R.s < 12, w = back ? tr('navBack') : t ? tr('navTurn')(t, t.name) : tr('navGoal'), m = t ? t.i - R.s : left; let s = back || near ? w[0].toUpperCase() + w.slice(1) : tr('navIn')(metres(m)) + (LANG === 'en' ? ', ' : ' ') + w; put('v_s', s);
    const f = d === 'L' || d === 'l'; $('v_i').setAttribute('d', ICON[f ? d === 'L' ? 'R' : 'r' : d]); $('v_i').setAttribute('transform', f ? 'matrix(-1 0 0 1 24 0)' : ''); put('v_g', G.label + ' · ' + tr('navLeft')(metres(left), Math.max(1, Math.round(left / 4.4 / 60 / (DEMO.on ? DEMO.rate : 1))))); put('v_a', tr(DEMO.on ? 'navSteer' : 'navAuto')); }
  let lastT = 0;
  function update() { if (!G || !R) return; const dt = Math.max(0, Math.min(1, st.t - lastT)); lastT = st.t; progress(); const left = R.X.length - 1 - R.s; pin.rotation.y = Math.atan2(camera.position.x - pin.position.x, camera.position.z - pin.position.z);
    if (!DEMO.on && !st.bud && off < 14 && left < 5) { arrived(); return; }
    offT = off > 16 || top - R.s > 25 ? offT + dt : 0; if (offT > (DEMO.on ? 4 : 1)) { offT = 0; if (DEMO.on && DEMO.path) along(DEMO.path.of(Math.floor(DEMO.path.s))) || plan(); else plan(); } show(); }
  function draw(x, k, n, big, rad) { if (!G || !R) return; const s = Math.floor(R.s); x.strokeStyle = '#4db5ff'; x.lineWidth = 5 / k; x.beginPath(); x.moveTo(R.X[s], R.Y[s]); for (let i = s + 1; i < R.X.length; i += i < R.X.length - 4 ? 3 : 1) x.lineTo(R.X[i], R.Y[i]); x.stroke();
    const e = R.X.length - 1; let dx = R.X[e] - st.x, dy = R.Y[e] - st.y; const m = Math.max(Math.abs(dx), Math.abs(dy)) / (rad - 9 / k); if (m > 1) { dx /= m; dy /= m; } x.fillStyle = '#fff'; x.strokeStyle = '#1673c9'; x.lineWidth = 5 / k; x.beginPath(); x.arc(st.x + dx, st.y + dy, 7 / k, 0, 7); x.fill(); x.stroke(); }

  // metres to ride between two places, without disturbing the route being shown. 0 when there is no way
  function between(a, b) { const ok = k => reach.has(k), q = snap(a, ok), g = snap(b, ok); if (!q || !g) return 0; const was = [G, C, NX, solved]; let m = 1e9; G = { ...g, x: b.x, y: b.y }; solved = '';
    try { for (const k of [q.e * 2, q.e * 2 + 1]) { if (!may(k)) continue; solve(); const e = E[q.e]; if (direct(k, q.s)) { m = Math.min(m, Math.abs(G.s - q.s)); continue; } const w = onward(k); if (w) m = Math.min(m, (k & 1 ? q.s : e.L - q.s) + w.reduce((n, j) => n + (j >> 1 !== G.e ? E[j >> 1].L : j & 1 ? E[G.e].L - G.s : G.s), 0)); } } finally { [G, C, NX, solved] = was; } return m < 1e8 ? m : 0; }

  // ---- looking up addresses. "Tunoevej 5" and "Tunovej 5" find Tunøvej 5 too
  const fold = s => s.toLowerCase().normalize('NFC').replace(/[.,'’-]/g, ' ').replace(/é/g, 'e').replace(/\s+/g, ' ').trim(), long = s => fold(s).replace(/æ/g, 'ae').replace(/ø/g, 'oe').replace(/å/g, 'aa'), short = s => fold(s).replace(/æ/g, 'ae').replace(/ø/g, 'o').replace(/å/g, 'a');
  const STREETS = Object.keys(D.adr).map(n => ({ n, l: long(n), s: short(n), c: long(n).replace(/ /g, '') })), house = (n, i) => ({ street: n, nr: D.adr[n][i], label: n + ' ' + D.adr[n][i], x: D.adr[n][i + 1] / 10, y: D.adr[n][i + 2] / 10 });
  function streets(q) { q = q.replace(/,?\s*4800.*$|,\s*nyk[øo]bing.*$/i, '').replace(/(\d\s*[a-zæøå]?)\s+nyk[øo]bing.*$/i, '$1'); const m = q.match(/^(.*\D)(\d+)\s*([a-zæøå]?)\s*$/i), a = m ? m[1] : q, l = long(a), s = short(a), c0 = l.replace(/ /g, ''), nr = m ? m[2] + m[3].toUpperCase() : ''; if (!l) return [];
    const S = STREETS.map(t => [t.c === c0 || t.s === s ? 0 : t.c.startsWith(c0) || t.s.startsWith(s) ? 1 : (' ' + t.l).includes(' ' + l) || (' ' + t.s).includes(' ' + s) ? 2 : t.l.includes(l) ? 3 : 9, t.n]).filter(t => t[0] < 9).sort((a, b) => a[0] - b[0] || a[1].localeCompare(b[1], 'da'));
    if (!nr && !(S.length && !S[0][0] && /\s$/.test(q)) && !(S.length === 1 && !S[0][0])) return S.slice(0, 8).map(t => ({ street: t[1], label: t[1], rank: t[0] }));
    const r = []; for (const [rank, n] of S.slice(0, nr ? 5 : 1)) { const A = D.adr[n], c = []; for (let i = 0; i < A.length; i += 3) if (!nr || A[i] === nr || A[i].startsWith(nr) && !/^\d/.test(A[i].slice(nr.length))) c.push({ ...house(n, i), exact: A[i] === nr && rank < 2, top: !rank }); if (!c.length) { let b = 1e9, j = 0; for (let i = 0; i < A.length; i += 3) { const d = Math.abs(parseInt(A[i]) - parseInt(nr)) + (parseInt(A[i]) % 2 !== parseInt(nr) % 2 ? .5 : 0); if (d < b) { b = d; j = i; } } c.push({ ...house(n, j), near: true }); } r.push(...c); }
    return r.sort((a, b) => !!b.exact - !!a.exact || !!a.near - !!b.near).slice(0, 80); }
  // addresses and places together, the best match first
  function find(q) { const a = streets(q), p = places(q); if (a.length && a[0].nr && (!a[0].near && a[0].top || !p.length)) return a; const l = [...p.map(([r, , x], i) => [r, 0, i, x]), ...(a.length && a[0].nr ? a.map((x, i) => [5, 1, i, x]) : a.map((x, i) => [x.rank, 1, i, x]))]; return l.sort((x, y) => x[0] - y[0] || x[1] - y[1] || x[2] - y[2]).slice(0, 80).map(x => x[3]); }

  // ---- places: shops, hospital, station ... kilde/prep_sted.py makes the list. For other code too: NAV.PLACES, NAV.place(id), and a place can be given straight to NAV.go as from and to.
  // key: [Danish, Danish plural, English, English plural, other words to find it by, 1 = a shop]
  const CATS = { hospital: ['Hospital', 'Hospital', 'Hospital', 'Hospital', 'sygehus skadestue akutmodtagelse emergency'], station: ['Station', 'Stationer', 'Station', 'Stations', 'banegård tog bus train railway'], laege: ['Klinik', 'Klinikker', 'Clinic', 'Clinics', 'læge sundhed doctor'], tandlaege: ['Tandlæge', 'Tandlæger', 'Dentist', 'Dentists', ''], dyrlaege: ['Dyrlæge', 'Dyrlæger', 'Vet', 'Vets', ''], apotek: ['Apotek', 'Apoteker', 'Pharmacy', 'Pharmacies', 'medicin', 1],
    supermarked: ['Supermarked', 'Supermarkeder', 'Supermarket', 'Supermarkets', 'dagligvarer kiosk indkøb grocery', 1], bager: ['Bager', 'Bagere', 'Bakery', 'Bakeries', 'brød kage', 1], mad: ['Madbutik', 'Madbutikker', 'Food shop', 'Food shops', 'slagter fisk smørrebrød slik vin butcher', 1], spisested: ['Spisested', 'Spisesteder', 'Restaurant', 'Restaurants', 'restaurant pizza grill burger mad food'], cafe: ['Café', 'Caféer', 'Café', 'Cafés', 'kaffe coffee'], bar: ['Bar', 'Barer', 'Bar', 'Bars', 'værtshus pub'], is: ['Ishus', 'Ishuse', 'Ice cream', 'Ice cream', 'isbar vaffel'], bank: ['Bank', 'Banker', 'Bank', 'Banks', ''],
    skole: ['Skole', 'Skoler', 'School', 'Schools', 'gymnasium uddannelse'], boernehave: ['Børnehave', 'Børnehaver', 'Kindergarten', 'Kindergartens', 'børnehus vuggestue'], kirke: ['Kirke', 'Kirker', 'Church', 'Churches', ''], museum: ['Museum', 'Museer', 'Museum', 'Museums', ''], galleri: ['Galleri', 'Gallerier', 'Gallery', 'Galleries', 'kunst art'], teater: ['Teater', 'Teatre', 'Theatre', 'Theatres', 'revy'], biograf: ['Biograf', 'Biografer', 'Cinema', 'Cinemas', 'film'], bibliotek: ['Bibliotek', 'Biblioteker', 'Library', 'Libraries', ''], kultur: ['Kultur og samvær', 'Kultur og samvær', 'Community', 'Community', ''],
    politi: ['Politi', 'Politi', 'Police', 'Police', 'politistation'], kommune: ['Offentlig myndighed', 'Offentlige myndigheder', 'Public office', 'Public offices', 'rådhus kommune borgerservice jobcenter ret town hall'], brand: ['Brandstation', 'Brandstationer', 'Fire station', 'Fire stations', 'falck'], tank: ['Tankstation', 'Tankstationer', 'Petrol station', 'Petrol stations', 'benzin gas fuel'], hotel: ['Overnatning', 'Overnatning', 'Place to stay', 'Places to stay', 'hotel vandrerhjem camping'], sport: ['Sport', 'Sport', 'Sport', 'Sport', 'svømmehal stadion fitness hal pool'], havn: ['Lystbådehavn', 'Lystbådehavne', 'Marina', 'Marinas', 'havn harbour'], park: ['Park', 'Parker', 'Park', 'Parks', 'skov hundeskov'], sevaerdighed: ['Seværdighed', 'Seværdigheder', 'Sight', 'Sights', 'attraktion'], torv: ['Plads', 'Pladser', 'Square', 'Squares', 'torv'],
    toej: ['Tøj og sko', 'Tøj og sko', 'Clothes and shoes', 'Clothes and shoes', 'tøjbutik skobutik fashion', 1], frisoer: ['Frisør og skønhed', 'Frisører og skønhed', 'Hair and beauty', 'Hair and beauty', 'salon tattoo'], genbrug: ['Genbrugsbutik', 'Genbrugsbutikker', 'Charity shop', 'Charity shops', 'loppemarked second hand', 1], byggemarked: ['Byggemarked', 'Byggemarkeder', 'DIY store', 'DIY stores', 'trælast blomster', 1], elektronik: ['Elektronik', 'Elektronik', 'Electronics', 'Electronics', 'telefon mobil', 1], optiker: ['Optiker', 'Optikere', 'Optician', 'Opticians', 'briller', 1], smykker: ['Ure og smykker', 'Ure og smykker', 'Jewellery', 'Jewellery', 'guldsmed urmager', 1], butik: ['Butik', 'Butikker', 'Shop', 'Shops', 'forretning', 1],
    bil: ['Bil', 'Biler', 'Cars', 'Cars', 'køreskole forhandler'], kirkegaard: ['Kirkegård', 'Kirkegårde', 'Cemetery', 'Cemeteries', ''], genbrugsplads: ['Genbrugsplads', 'Genbrugspladser', 'Recycling site', 'Recycling sites', 'affald'], kontor: ['Kontor', 'Kontorer', 'Office', 'Offices', 'firma ejendomsmægler revisor'] };
  const PLACES = D.sted.map(([id, name, cat, x, y, street, nr]) => ({ id, name, label: name, cat, shop: !!CATS[cat][5], x: x / 10, y: y / 10, street, nr, address: street + ' ' + nr }));      // street and nr: the nearest address, which can be the house next door
  { const n = new Map(); PLACES.forEach(p => n.set(p.name, (n.get(p.name) || []).concat(p))); for (const l of n.values()) if (l.length > 1) for (const p of l) p.label = `${p.name} (${p.street}${l.filter(q => q.street === p.street).length > 1 ? ' ' + p.nr : ''})`; }
  const byId = new Map(PLACES.map(p => [p.id, p])), place = id => byId.get(id) || null;
  for (const p of PLACES) { const s = p.name + ' ' + p.address; p.fl = [long(p.name), long(s), long(p.label)]; p.fs = [short(p.name), short(s), short(p.label)]; }
  const WORDS = Object.entries(CATS).map(([k, c]) => [k, c.slice(0, 4).map(long), c[4].split(' ').filter(Boolean).map(long)]), OFTEN = ['hospital', 'station'];
  const hits = (l, w) => w.startsWith(l) && l.length > 2 || w.length > 3 && l.startsWith(w) && l.length - w.length < 4;      // "stationen" finds Station
  function places(q) { const l = long(q), s = short(q), out = []; if (!l) return out; const cat = new Map(); for (const [k, a, b] of WORDS) { const r = a.includes(l) ? 0 : a.some(w => hits(l, w)) || b.some(w => hits(l, w)) ? 1.5 : 9; if (r < 9) cat.set(k, r); }
    PLACES.forEach((p, i) => { let r = p.fl.includes(l) || p.fs.includes(s) ? 0 : p.fl[0].startsWith(l) || p.fs[0].startsWith(s) ? 1 : (' ' + p.fl[1]).includes(' ' + l) || (' ' + p.fs[1]).includes(' ' + s) ? 2 : l.length > 2 && p.fl[0].includes(l) ? 3 : 9; const c = Math.min(cat.has(p.cat) ? cat.get(p.cat) : 9, p.shop && cat.has('butik') ? cat.get('butik') + .1 : 9), always = OFTEN.includes(p.cat); const exact = r === 0; r = Math.min(r, always && c < 9 ? .5 : c); if (r < 9) out.push([r, always ? i / 1e4 : 1 + Math.hypot(p.x - st.x, p.y - st.y), { ...p, exact: exact || always && c < 9 }]); });
    out.sort((a, b) => a[0] - b[0] || a[1] - b[1]); return out; }
  const small = p => p.cat ? CATS[p.cat][LANG === 'da' ? 0 : 2] + (p.label === p.name && p.cat !== 'torv' ? ' · ' + p.street : '') : '';
  const quick = () => [...PLACES.filter(p => p.id === 'torvet'), ...OFTEN.map(c => PLACES.find(p => p.cat === c)), ...['butik', 'supermarked', 'spisested', 'cafe', 'apotek', 'skole', 'museum', 'kirke', 'sport', 'sevaerdighed'].map(c => ({ group: c, label: CATS[c][LANG === 'da' ? 1 : 3] + ' …' }))].filter(Boolean);

  // ---- the box where the addresses are typed
  const box = $('rute'), F = $('n_from'), T = $('n_to'), list = $('n_l'), picked = new Map(); let cur = null, items = [], sel = -1;
  const msg = k => { $('n_m').textContent = k ? tr(k) : ''; }, close = () => { box.hidden = true; if (document.activeElement) document.activeElement.blur(); fill([]); };
  function fill(l) { items = l; sel = l.length && !l[0].quick ? 0 : -1; list.replaceChildren(...l.map((a, i) => { const li = document.createElement('li'); li.id = 'n_o' + i; li.setAttribute('role', 'option'); li.textContent = a.label; const t = a.near ? tr('navNear') : small(a); if (t) { const s = document.createElement('small'); s.textContent = t; li.append(s); } li.addEventListener('pointerdown', e => { e.preventDefault(); }); li.addEventListener('click', () => choose(i)); return li; })); for (const i of [F, T]) { i.setAttribute('aria-expanded', i === cur && l.length > 0); i.removeAttribute('aria-activedescendant'); } mark(); }
  function mark() { [...list.children].forEach((li, i) => li.setAttribute('aria-selected', i === sel)); if (sel >= 0) { list.children[sel].scrollIntoView({ block: 'nearest' }); cur && cur.setAttribute('aria-activedescendant', 'n_o' + sel); } }
  function choose(i) { const a = items[i], c = cur; if (!a || !c) return; msg(); if (a.group) { c.value = CATS[a.group][LANG === 'da' ? 1 : 3]; picked.delete(c); c.focus(); fill(find(c.value)); } else if (a.nr) { c.value = a.label; picked.set(c, a); fill([]); if (c === F && !T.value) T.focus(); } else { c.value = a.label + ' '; picked.delete(c); c.focus(); fill(find(c.value)); } }
  for (const i of [F, T]) { i.addEventListener('focus', () => { cur = i; i.select(); fill(i.value ? [] : offer()); }); i.addEventListener('input', () => { cur = i; picked.delete(i); msg(); fill(i.value.trim() ? find(i.value) : offer()); });
    i.addEventListener('keydown', e => { if (!items.length) return; if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { sel = sel < 0 ? e.key === 'ArrowDown' ? 0 : items.length - 1 : (sel + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length; mark(); e.preventDefault(); } else if (e.key === 'Enter' && sel >= 0) { e.preventDefault(); choose(sel); } }); }
  const offer = () => { const l = quick(); if (l[0]) l[0] = { ...l[0], quick: true }; return l; };
  const get = i => { if (picked.has(i)) return picked.get(i); const l = find(i.value), e = l.filter(a => a.exact), a = e.length === 1 || e[0] && (!e[0].cat || OFTEN.includes(e[0].cat)) ? e[0] : l.length === 1 && l[0].cat ? l[0] : null; return a || l[0] && l[0].nr && !l[0].near && l[0].top && /\d\s*$/.test(i.value) && l[0] || (l.length ? 'navPick' : 'navNone'); };
  function submit(auto) { if (!T.value.trim()) { msg('navNeed'); T.focus(); return; } const a = get(T), f = F.value.trim() ? get(F) : null; for (const [v, i] of [[f, F], [a, T]]) if (typeof v === 'string') { i.focus(); cur = i; msg(v); fill(find(i.value)); return; } if (f && f.label === a.label) { msg('navSame'); return; } if (!go(a, f, auto)) { msg('navNo'); return; } close(); }
  function open() { if (st.bud) { BUD.says('busy'); return; } if (!box.hidden) { close(); return; } hideIntro(); for (const k in keys) keys[k] = 0; msg(); box.hidden = false; T.focus(); }
  for (const t of ['keydown', 'keyup', 'wheel', 'pointerdown']) box.addEventListener(t, e => { e.stopPropagation(); if (t === 'keydown' && e.key === 'Escape') close(); }, { passive: true });
  box.addEventListener('submit', e => { e.preventDefault(); submit(false); }); $('n_auto').addEventListener('click', () => submit(true)); $('n_x').addEventListener('click', close);
  $('n_swap').addEventListener('click', () => { const v = F.value, p = picked.get(F), q = picked.get(T); F.value = T.value; T.value = v; picked.clear(); if (q) picked.set(F, q); if (p) picked.set(T, p); msg(); fill([]); });
  $('nav').addEventListener('click', e => { e.currentTarget.blur(); open(); }); $('i_nav').addEventListener('click', e => { e.stopPropagation(); open(); });
  $('v_x').addEventListener('click', e => { e.currentTarget.blur(); DEMO.set(false, false); clear(); }); $('v_a').addEventListener('click', e => { e.currentTarget.blur(); DEMO.toggle(); });
  return { get goal() { return G; }, get route() { return R; }, get off() { return off; }, solve, cost, direct, onward, along, plan, go, clear, arrived, update, draw, show, open, find, snap, reach, PLACES, CATS, place, between };
})();

// ---------------------------------------------------------------- HUD: street name, speed, minimap
const segs = []; S.roads.forEach(r => { for (let i = 0; i < r.pts.length - 1; i++) segs.push([r.pts[i], r.pts[i + 1], r.name]); });
S.squares.forEach(q => { q.poly = q.ring; });
function inPoly(x, y, r) { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) { if ((r[i][1] > y) !== (r[j][1] > y) && x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; } return c; }
function whereAmI() {
  const up = TOWN.LEVEL.place(st.x, st.y, st.z); if (up) return tr(up);
  for (const q of S.squares) if (inPoly(st.x, st.y, q.ring)) return q.name;
  let best = 14, name = '';
  for (const [a, b, n] of segs) { const dx = b[0] - a[0], dy = b[1] - a[1]; let t = ((st.x - a[0]) * dx + (st.y - a[1]) * dy) / (dx * dx + dy * dy || 1); t = Math.max(0, Math.min(1, t)); const d = Math.hypot(st.x - a[0] - t * dx, st.y - a[1] - t * dy); if (d < best) { best = d; name = n; } }
  return name || TOWN.nameAt(st.x, st.y);
}
const mapC = $('mapc'), mx = mapC.getContext('2d');
// live map around the cyclist: 150 m radius normally, 700 m when enlarged with M
const MAPI = (() => { const MG = 200, [RX0, RY0] = TOWN.rect, cells = new Map(), key = (x, y) => Math.floor((x - RX0) / MG) + 1000 * Math.floor((y - RY0) / MG), cell = k => cells.get(k) || cells.set(k, { rings: [], roads: [], trees: [] }).get(k);
  S.rings.concat(TOWN.allRings).forEach(r => cell(key(r[0][0], r[0][1])).rings.push(r));
  const roads = S.roads.map(r => ({ pts: r.pts, w: 6 })).concat(TOWN.roads.map(r => ({ pts: r.pts, w: TOWN.WID[r.cls], rail: r.cls === 8 })));
  roads.forEach(r => { const seen = new Set(); r.pts.forEach(p => { const k = key(p[0], p[1]); if (!seen.has(k)) { seen.add(k); cell(k).roads.push(r); } }); });
  S.trees.map(t => t.xy).concat(TOWN.treeXY).forEach(p => cell(key(p[0], p[1])).trees.push(p));
  return { near(x, y, R) { const out = []; for (let j = Math.floor((y - R - RY0) / MG) - 1; j <= Math.floor((y + R - RY0) / MG) + 1; j++) for (let i = Math.floor((x - R - RX0) / MG) - 1; i <= Math.floor((x + R - RX0) / MG) + 1; i++) { const c = cells.get(i + 1000 * j); if (c) out.push(c); } return out; } }; })();
function drawMap() {
  const n = mapC.width, big = $('map').classList.contains('big'), R = big ? 700 : 150, k = n / (2 * R), x = mx, path = r => { x.moveTo(r[0][0], r[0][1]); for (let i = 1; i < r.length; i++) x.lineTo(r[i][0], r[i][1]); };
  x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = '#1b2228'; x.fillRect(0, 0, n, n);
  x.setTransform(k, 0, 0, -k, n / 2 - st.x * k, n / 2 + st.y * k); x.lineCap = 'round'; x.lineJoin = 'round';
  x.fillStyle = '#213a52'; x.beginPath(); for (const w of TOWN.waterPolys) for (const r of w) { path(r); x.closePath(); } x.fill('evenodd');
  const cs = MAPI.near(st.x, st.y, R), drawn = new Set(), minW = 1.6 / k;
  for (const rail of [false, true]) { x.strokeStyle = rail ? '#6b5f58' : '#3a4650'; for (const w of [1.8, 2.6, 3, 3.2, 3.4, 6, 7.5, 9]) { x.lineWidth = Math.max(w, minW); x.beginPath(); let any = false; for (const c of cs) for (const r of c.roads) if (r.w === w && !!r.rail === rail && !(big && w < 3.3)) { if (!rail && drawn.has(r)) continue; drawn.add(r); path(r.pts); any = true; } if (any) x.stroke(); } }
  x.fillStyle = '#3a4650'; x.beginPath(); S.squares.forEach(s => { path(s.ring); x.closePath(); }); x.fill();
  x.fillStyle = '#7d8a94'; x.beginPath(); for (const c of cs) for (const r of c.rings) { path(r); x.closePath(); } x.fill();
  if (!big) { x.fillStyle = '#5d9a57'; x.beginPath(); for (const c of cs) for (const p of c.trees) { x.moveTo(p[0] + 1.1, p[1]); x.arc(p[0], p[1], 1.1, 0, 7); } x.fill();
    const PC = { bank: '#6fa8ff', apotek: '#58d39b', mad: '#ff8f7a', genbrug: '#5fd0dc', kultur: '#c7a6ff', butik: '#f2e3b3' };
    S.pois.forEach(p => { x.fillStyle = PC[p.kind] || PC.butik; x.beginPath(); x.arc(p.x, p.y, 1.3, 0, 7); x.fill(); }); }
  NAV.draw(x, k, n, big, R); BUD.draw(x, k, R);
  x.setTransform(1, 0, 0, 1, 0, 0); x.translate(n / 2, n / 2); x.rotate(st.th);
  x.fillStyle = '#ffb23e'; x.strokeStyle = '#1b2228'; x.lineWidth = 2; x.beginPath(); x.moveTo(0, -11); x.lineTo(7, 8); x.lineTo(0, 4); x.lineTo(-7, 8); x.closePath(); x.fill(); x.stroke(); x.setTransform(1, 0, 0, 1, 0, 0);
}
// compass rose beside the map: it turns with the camera, so N points to where north is in the picture
const COMPASS = (() => {
  const box = $('compass'), rose = $('cp_r'), letters = [...$('cp_l').children], v = new THREE.Vector3(); let was = '';
  function draw() { camera.getWorldDirection(v); const d = Math.round(Math.atan2(v.x, -v.z) * 180 / Math.PI), key = [d, LANG, innerWidth, $('map').classList.contains('big'), $('wx').offsetWidth].join(); if (key === was) return; was = key;
    // in a narrow window or beside the large map it would meet the weather bar: then it goes just below it
    box.style.top = ''; const a = box.getBoundingClientRect(), w = $('wx').getBoundingClientRect(); if (a.left < w.right + 8 && a.right > w.left && a.top < w.bottom && a.bottom > w.top) box.style.top = Math.round(w.bottom + 8) + 'px';
    rose.setAttribute('transform', `rotate(${-d} 32 32)`);
    const names = tr('compass'); letters.forEach((t, i) => { const a = (i * 90 - d) * Math.PI / 180; t.textContent = names[i]; t.setAttribute('x', (32 + 23.5 * Math.sin(a)).toFixed(1)); t.setAttribute('y', (32 - 23.5 * Math.cos(a)).toFixed(1)); });
    box.title = tr('compassTitle'); box.setAttribute('aria-label', tr('compassTitle')); }
  return { draw };
})();
// ---------------------------------------------------------------- coordinates for reporting errors: x/y are metres east/north of Torvet, plus real latitude/longitude
const COORD = (() => {
  const G = D.geo, box = $('coord'), geo = (x, y) => (G.lat0 + y / G.my).toFixed(6) + ', ' + (G.lon0 + x / G.mx).toFixed(6), f1 = v => (Math.round(v * 10) / 10).toFixed(1); let mark = null, on = true;
  const deg = () => { const v = new THREE.Vector3(); camera.getWorldDirection(v); return (Math.round(Math.atan2(v.x, -v.z) * 180 / Math.PI) + 360) % 360; };
  const pin = new THREE.Group(); { const M2 = new THREE.MeshBasicMaterial({ color: 0xff2bd6, toneMapped: false }), a = new THREE.Mesh(new THREE.SphereGeometry(.16, 14, 10), M2), b = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 1.5, 6), M2), c = new THREE.Mesh(new THREE.ConeGeometry(.17, .4, 12), M2); b.position.y = 1.1; c.rotation.x = Math.PI; c.position.y = .3; pin.add(a, b, c); } pin.visible = false; scene.add(pin);
  const text = () => `x ${f1(st.x)}, y ${f1(st.y)} | retning ${deg()}° | ${$('street').textContent} | GPS ${geo(st.x, st.y)}` + (mark ? ` | udpeget x ${f1(mark.x)}, y ${f1(mark.y)}, højde ${f1(mark.h)} m, GPS ${geo(mark.x, mark.y)}` : '') + ` | zoom ${f1(orb.dist)}, vejr ${curW}`;
  function draw() { if (!on) return; $('co_t').textContent = `${tr('posT')}  x ${f1(st.x)}  y ${f1(st.y)}  ${deg()}°\nGPS  ${geo(st.x, st.y)}` + (mark ? `\n${tr('aimT')}  x ${f1(mark.x)}  y ${f1(mark.y)}  h ${f1(mark.h)}` : ''); }
  async function copy() { const s = text(); let ok = false; try { await navigator.clipboard.writeText(s); ok = true; } catch (e) { const t = document.createElement('textarea'); t.value = s; document.body.appendChild(t); t.select(); try { ok = document.execCommand('copy'); } catch (e2) { } t.remove(); } toast(ok ? tr('copied') : s); }
  function pick(cx, cy) { const r = new THREE.Raycaster(); r.setFromCamera(new THREE.Vector2(cx / innerWidth * 2 - 1, 1 - cy / innerHeight * 2), camera); r.far = 900; const l = []; scene.traverseVisible(o => { if (o.isMesh && !o.isSkinnedMesh && !o.isInstancedMesh && o !== sky && o !== ground) l.push(o); }); const no = o => { while (o) { if (o === bike || o === pin) return true; o = o.parent; } return false; };
    let h = r.intersectObjects(l.filter(o => !no(o)), false)[0]; const p = h ? h.point : r.ray.intersectPlane(new THREE.Plane(UP, 0), new THREE.Vector3()); if (!p) return; mark = { x: p.x, y: -p.z, h: p.y > -.1 ? Math.max(0, p.y) : p.y }; pin.position.copy(p); pin.visible = true; draw(); }
  $('co_c').addEventListener('click', e => { copy(); e.currentTarget.blur(); });
  renderer.domElement.addEventListener('click', e => { if (e.shiftKey) pick(e.clientX, e.clientY); });
  addEventListener('keydown', e => { if (e.code === 'KeyK' && !e.metaKey && !e.ctrlKey) { on = !on; box.style.display = on ? '' : 'none'; if (!on) { mark = null; pin.visible = false; } draw(); } });
  return { draw, pick, text, get mark() { return mark; } };
})();
let hudT = 0;
function hud(dt) {
  if ((hudT -= dt) > 0) return; hudT = 0.12;
  $('street').textContent = whereAmI() || '…';
  const near = S.pois.map(p => [Math.hypot(p.x - st.x, p.y - st.y), p.name]).filter(a => a[0] < 17).sort((a, b) => a[0] - b[0]).slice(0, 4).map(a => a[1]);
  $('near').textContent = near.length ? tr('near') + near.join(' · ') : ''; $('speed').textContent = Math.round(Math.abs(st.v) * (st.rate || 1) * 3.6);
  NAV.update(); BUD.tick(); drawMap(); COMPASS.draw(); COORD.draw();
}

// ---------------------------------------------------------------- loop
function resize() { if (!TEST) { pixR = Math.min(pixMax, sharp()); renderer.setPixelRatio(pixR); } renderer.setSize(innerWidth, innerHeight); camera.aspect = innerWidth / innerHeight; camera.fov = innerWidth < innerHeight ? 78 : 62; camera.updateProjectionMatrix(); const [w, h] = RT(); rt.setSize(w, h); }
addEventListener('resize', resize); resize();
let last = performance.now();
// full screen sharpness if the computer can keep up, otherwise a little less
let fT = 0, fN = 0; function pace(ms) { if (ms > 250 || document.hidden) { fT = fN = 0; return; } fT += ms; if (++fN < 45) return; const a = fT / fN; fT = fN = 0; if (a > 24 && pixR > 1) { pixMax = pixR = Math.max(1, pixR - (a > 40 ? .5 : .25)); renderer.setPixelRatio(pixR); } }
function frame(now) { pace(now - last);  const dt = Math.min(0.05, (now - last) / 1000); last = now; step(dt); hud(dt); COMPASS.draw(); post.render(); if (!TEST) requestAnimationFrame(frame); }
// where to start: a reload carries on where the rider was (kept per browser tab); otherwise a link with coordinates, otherwise Torvet
const PLACE = { key: 'rundtur-sted',
  free(x, y, th, z) { const at = (u, v) => { const h = TOWN.LEVEL.near(u, v, z); return collides(u, v, th, h) ? null : [u, v, h]; }; let p = at(x, y); if (p) return p; for (let r = .5; r < 12; r += .5) for (let a = 0; a < 16; a++) if (p = at(x + r * Math.cos(a * Math.PI / 8), y + r * Math.sin(a * Math.PI / 8))) return p; return null; },   // houses may have changed since
  put(x, y, th, z) { const p = this.free(x, y, th, z); if (!p) return false; [st.x, st.y, st.z] = p; st.th = th; return true; },
  read() { try { const o = JSON.parse(sessionStorage.getItem(this.key)); return o && [o.x, o.y, o.th, o.dist, o.yaw, o.pitch].every(Number.isFinite) ? o : null; } catch (e) { return null; } },
  save() { try { sessionStorage.setItem(this.key, JSON.stringify({ x: +st.x.toFixed(2), y: +st.y.toFixed(2), th: +st.th.toFixed(4), z: +st.z.toFixed(2), w: weather, dist: orb.dist, yaw: orb.yaw, pitch: orb.pitch, demo: DEMO.on, nav: NAV.goal && [NAV.goal.x, NAV.goal.y, NAV.goal.label, NAV.goal.cat, NAV.goal.id] })); } catch (e) { } },
  start() { const g = k => { const r = location.hash.match(new RegExp('[#&]' + k + '=(-?[\\d.]+)')); return r ? +r[1] : null; }, o = this.read(), nav = performance.getEntriesByType('navigation')[0], link = g('x') !== null && g('y') !== null;
    if (o && (!link || nav && nav.type === 'reload') && this.put(o.x, o.y, o.th, Number.isFinite(o.z) ? o.z : o.up ? 99 : 0)) { orb.dist = o.dist; orb.yaw = o.yaw; orb.pitch = o.pitch; hideIntro(); this.demo = o.demo; this.nav = o.nav; return WEATHER[o.w] ? o.w : 'sol'; }
    if (link) this.put(g('x'), g('y'), g('r') !== null ? g('r') * Math.PI / 180 : st.th, g('z') || (TOWN.LEVEL.deck(g('x'), g('y'), TOWN.LEVEL.near(g('x'), g('y'), 99)) ? 99 : 0)); return 'sol'; } };
setWeather(PLACE.start()); step(0); st.camTh = st.th; step(0); if (Array.isArray(PLACE.nav)) NAV.go({ x: +PLACE.nav[0], y: +PLACE.nav[1], label: String(PLACE.nav[2]), cat: PLACE.nav[3] || '', id: PLACE.nav[4] || '' }); if (PLACE.demo) DEMO.set(true, false);
// ---------------------------------------------------------------- the courier game (bud.js)
const BUD = makeBud({ st, D, NAV, DEMO, TRAFFIC, TOWN, scene, front, toast: (m, s = 2.5) => { toast(m); toastT = s; }, hideIntro, keys, lang: () => LANG, $ });
// ---------------------------------------------------------------- street name signs (places from kilde/prep_net.py). Blue enamel as seen on Enighedsvej, dark plates in the old town as on Vestergade (Street View, autumn 2025); where each one hangs is guessed
const SIGNS = (() => {
  const a = D.net.signs, list = []; for (let i = 0; i < a.length; i += 5) { const x = a[i], y = a[i + 1]; list.push({ x, y, th: a[i + 2], name: D.net.names[a[i + 3]], wall: a[i + 4], old: Math.hypot(x, y) < 260 }); }
  const k = renderer.capabilities.maxTextureSize >= 4096 ? 1 : .5, CW = 512, CH = 64, COLS = 8, cells = new Map(), font = '600 40px "Helvetica Neue",Helvetica,Arial,sans-serif';
  for (const s of list) { const key = (s.old ? 'o' : 'b') + s.name; if (!cells.has(key)) cells.set(key, { i: cells.size, name: s.name, old: s.old }); s.c = cells.get(key); }
  const cv = document.createElement('canvas'); cv.width = CW * COLS * k; cv.height = 2 ** Math.ceil(Math.log2(Math.ceil(cells.size / COLS) * CH)) * k; const H = cv.height / k, g = cv.getContext('2d'); g.scale(k, k); g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const c of cells.values()) { const x = (c.i % COLS) * CW, y = Math.floor(c.i / COLS) * CH; c.w = Math.min(CW, Math.ceil(g.measureText(c.name).width) + 44); c.x = x; c.y = y; g.fillStyle = c.old ? '#2c2d30' : '#12479c'; g.fillRect(x, y, c.w, CH); g.strokeStyle = '#eef0f2'; g.lineWidth = 3; g.strokeRect(x + 4.5, y + 4.5, c.w - 9, CH - 9); g.fillStyle = '#fff'; g.fillText(c.name, x + c.w / 2, y + CH / 2 + 2, c.w - 26); }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 16;
  const mat = new THREE.MeshStandardMaterial({ map: tex, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: .16, roughness: .45 });
  const HH = .32, tiles = new Map(), posts = [];
  for (const s of list) { const z = TOWN.LEVEL.near(s.x, s.y, 0) + (s.wall ? 2.85 : 2.62), len = s.c.w / CH * HH, ux = Math.sin(s.th), uy = Math.cos(s.th), key = Math.floor(s.x / 250) + ',' + Math.floor(s.y / 250), t = tiles.get(key) || tiles.set(key, { p: [], n: [], uv: [], ix: [] }).get(key);
    if (!s.wall) posts.push([s.x, s.y, z - HH / 2]);
    const u0 = s.c.x / (CW * COLS), u1 = (s.c.x + s.c.w) / (CW * COLS), v1 = 1 - s.c.y / H, v0 = 1 - (s.c.y + CH) / H;
    for (const f of [1, -1]) { const nx = uy * f, ny = -ux * f, b = t.p.length / 3, rx = ux * f * len / 2, ry = uy * f * len / 2;      // two faces, each read from the left; (nx, ny) points out of the face
      for (const [r, up, u, v] of [[-1, -1, u0, v0], [1, -1, u1, v0], [1, 1, u1, v1], [-1, 1, u0, v1]]) { t.p.push(s.x + rx * r + nx * .025, z + up * HH / 2, -(s.y + ry * r + ny * .025)); t.n.push(nx, 0, -ny); t.uv.push(u, v); }
      t.ix.push(b, b + 1, b + 2, b, b + 2, b + 3); } }
  for (const t of tiles.values()) { const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(t.p, 3)); geo.setAttribute('normal', new THREE.Float32BufferAttribute(t.n, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(t.uv, 2)); geo.setIndex(t.ix); geo.computeBoundingSphere(); const m = new THREE.Mesh(geo, mat); m.receiveShadow = true; scene.add(m); }
  const pg = new THREE.CylinderGeometry(.032, .032, 1, 8); pg.translate(0, .5, 0); const pm = new THREE.InstancedMesh(pg, new THREE.MeshStandardMaterial({ color: 0x8d9194, roughness: .45, metalness: .3 }), posts.length), M = new THREE.Matrix4();
  posts.forEach(([x, y, top], i) => { const z = TOWN.LEVEL.near(x, y, 0); pm.setMatrixAt(i, M.makeScale(1, top - z, 1).setPosition(x, z, -y)); }); pm.frustumCulled = false; scene.add(pm);
  return list;
})();

window.TOUR = { SIGNS, NAV, BUD, DEMO, TREES, toRoad, collides, COORD, TRAFFIC, bell, TOWN, SND, PED, orb, setWeather, sun, camera, scene, st, keys, step, hud, render: post.render, post, blocked, renderer };
addEventListener('pagehide', () => PLACE.save()); document.addEventListener('visibilitychange', () => { if (document.hidden) { PLACE.save(); BUD.save(); } }); setInterval(() => { PLACE.save(); BUD.save(); }, 1000);
if (!TEST) requestAnimationFrame(frame); else { hud(1); post.render(); }
