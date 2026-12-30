// The camera side of the picture: soft contact shadows (ambient occlusion from depth), glow around bright lights, and a light colour grade.
// The scene is drawn in linear light to a multisampled target first; tone mapping happens once, at the very end.
import * as THREE from 'three';

const VS = 'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
export function makePost(renderer, scene, camera, { samples = 4 } = {}) {
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), qs = new THREE.Scene(), qc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); quad.frustumCulled = false; qs.add(quad);
  const HF = { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
  const main = new THREE.WebGLRenderTarget(4, 4, { ...HF, depthBuffer: true, samples }); main.depthTexture = new THREE.DepthTexture(4, 4, THREE.UnsignedIntType);
  const ao = new THREE.WebGLRenderTarget(4, 4, { ...HF, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }), N = 5, mips = Array.from({ length: N }, () => new THREE.WebGLRenderTarget(4, 4, HF));
  const mat = (fs, u, o) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms: u, depthTest: false, depthWrite: false, toneMapped: false, ...o });
  const U = { bloom: { value: .05 }, ao: { value: 1 }, sat: { value: 1.06 }, con: { value: .16 }, vig: { value: .22 }, sha: { value: new THREE.Vector3(1., 1., 1.005) }, hig: { value: new THREE.Vector3(1.02, 1., .975) } };
  const res = new THREE.Vector2(), ares = new THREE.Vector2(), pi = { value: new THREE.Matrix4() }, pr = { value: new THREE.Vector4() };
  // pr: projection scale x, y and the two depth terms
  const VIEWZ = 'uniform vec4 pr;float vz(float d){return pr.w/((d*2.-1.)+pr.z);} vec3 vp(vec2 uv,float z){return vec3((uv*2.-1.)/pr.xy*z,-z);}';
  const aoM = mat(`varying vec2 vUv;uniform sampler2D tD;uniform vec2 res;${VIEWZ}
    void main(){ vec2 px=1./res; float d=texture2D(tD,vUv).r; if(d>.99999){gl_FragColor=vec4(1.,1e4,0.,1.);return;} float z=vz(d); vec3 P=vp(vUv,z);
      vec2 ex=vec2(px.x,0.),ey=vec2(0.,px.y); vec3 r=vp(vUv+ex,vz(texture2D(tD,vUv+ex).r))-P,l=P-vp(vUv-ex,vz(texture2D(tD,vUv-ex).r)),u=vp(vUv+ey,vz(texture2D(tD,vUv+ey).r))-P,b=P-vp(vUv-ey,vz(texture2D(tD,vUv-ey).r));
      vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(u.z)<abs(b.z)?u:b));
      float fade=smoothstep(90.,45.,z); if(fade<=0.){gl_FragColor=vec4(1.,z,0.,1.);return;}
      float R=mix(.55,1.6,smoothstep(4.,30.,z)),sr=clamp(R*pr.y*.5/z,4.*px.y,.16); vec2 asp=vec2(res.y/res.x,1.);
      float a0=6.2832*fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),s=0.; const int K=12;
      for(int i=0;i<K;i++){ float f=(float(i)+.5)/float(K),a=a0+float(i)*2.39996; vec2 q=vUv+vec2(cos(a),sin(a))*asp*sr*sqrt(f); vec3 v=vp(q,vz(texture2D(tD,q).r))-P; float L2=dot(v,v),c=max(0.,dot(v,n)-.012*z*.3-.01)/sqrt(L2+1e-4); s+=c*max(0.,1.-L2/(R*R)); }
      gl_FragColor=vec4(mix(1.,pow(max(0.,1.-2.1*s/float(K)),1.25),fade),z,0.,1.); }`, { tD: { value: main.depthTexture }, res: { value: ares }, pr });
  const downM = mat(`varying vec2 vUv;uniform sampler2D t;uniform vec2 px;uniform float first; vec3 g(vec2 o){vec3 c=min(texture2D(t,vUv+o*px).rgb,vec3(24.)); if(first>.5){float l=max(c.r,max(c.g,c.b)); c*=smoothstep(.9,2.6,l)/(1.+l*.08);} return c;}
    void main(){ gl_FragColor=vec4(g(vec2(0.))*.25+(g(vec2(-1.,-1.))+g(vec2(1.,-1.))+g(vec2(-1.,1.))+g(vec2(1.,1.)))*.125+(g(vec2(-2.,0.))+g(vec2(2.,0.))+g(vec2(0.,-2.))+g(vec2(0.,2.)))*.0625,1.); }`, { t: { value: null }, px: { value: new THREE.Vector2() }, first: { value: 0 } });
  const upM = mat(`varying vec2 vUv;uniform sampler2D t;uniform vec2 px; void main(){ vec3 c=texture2D(t,vUv).rgb*4.; c+=(texture2D(t,vUv+px*vec2(1.,0.)).rgb+texture2D(t,vUv-px*vec2(1.,0.)).rgb+texture2D(t,vUv+px*vec2(0.,1.)).rgb+texture2D(t,vUv-px*vec2(0.,1.)).rgb)*2.; c+=texture2D(t,vUv+px).rgb+texture2D(t,vUv-px).rgb+texture2D(t,vUv+px*vec2(1.,-1.)).rgb+texture2D(t,vUv+px*vec2(-1.,1.)).rgb; gl_FragColor=vec4(c/16.,1.); }`, { t: { value: null }, px: { value: new THREE.Vector2() } }, { blending: THREE.AdditiveBlending, transparent: true });
  const outM = mat(`varying vec2 vUv;uniform sampler2D t,tA,tB,tD;uniform vec2 ares;uniform float bloom,aoK,sat,con,vig;uniform vec3 sha,hig;${VIEWZ}
    void main(){ vec3 c=texture2D(t,vUv).rgb; float z=vz(texture2D(tD,vUv).r),s=0.,w=0.; vec2 b=floor(vUv*ares-.5);                       // 4 x 4 blur that stops at edges
      for(int j=-1;j<3;j++)for(int i=-1;i<3;i++){ vec2 a=texture2D(tA,(b+vec2(float(i),float(j))+.5)/ares).rg; float k=exp(-abs(a.y-z)*12./(1.+z*.25)); s+=a.x*k; w+=k; }
      float A=w>1e-3?s/w:1.; A=mix(1.,A,aoK); float lu=dot(c,vec3(.3,.59,.11)); c*=mix(A,1.,smoothstep(.8,2.5,lu));                                // what shines by itself is not darkened
      c+=texture2D(tB,vUv).rgb*bloom; vec2 q=vUv-.5; c*=1.-vig*smoothstep(.12,.62,dot(q,q)*1.25);
      gl_FragColor=vec4(c,1.);
      #include <tonemapping_fragment>
      c=clamp(gl_FragColor.rgb,0.,1.); lu=dot(c,vec3(.3,.59,.11)); c=mix(vec3(lu),c,sat); c*=mix(sha,hig,smoothstep(.02,.55,lu));
      gl_FragColor.rgb=clamp(c,0.,1.);
      #include <colorspace_fragment>
      vec3 e=gl_FragColor.rgb; gl_FragColor.rgb=mix(e,e*e*(3.-2.*e),con); }`, { t: { value: main.texture }, tA: { value: ao.texture }, tB: { value: mips[0].texture }, tD: { value: main.depthTexture }, ares: { value: ares }, bloom: U.bloom, aoK: U.ao, sat: U.sat, con: U.con, vig: U.vig, sha: U.sha, hig: U.hig, pr }, { toneMapped: true });
  const pass = (m, to) => { quad.material = m; renderer.setRenderTarget(to); renderer.render(qs, qc); };
  let W = 0, H = 0;
  const fit = () => { renderer.getDrawingBufferSize(res); if (res.x === W && res.y === H) return; W = res.x; H = res.y; main.setSize(W, H); ares.set(Math.ceil(W / 2), Math.ceil(H / 2)); ao.setSize(ares.x, ares.y); mips.forEach((m, i) => m.setSize(Math.max(2, W >> (i + 1)), Math.max(2, H >> (i + 1)))); };
  function render() { fit(); const p = camera.projectionMatrix.elements, ac = renderer.autoClear;
    renderer.setRenderTarget(main); renderer.render(scene, camera); const sa = renderer.shadowMap.autoUpdate; renderer.shadowMap.autoUpdate = false;
    pr.value.set(p[0], p[5], p[10], p[14]); pass(aoM, ao);
    let src = main; mips.forEach((m, i) => { downM.uniforms.t.value = src.texture; downM.uniforms.px.value.set(1 / src.width, 1 / src.height); downM.uniforms.first.value = i ? 0 : 1; pass(downM, m); src = m; });
    renderer.autoClear = false; for (let i = N - 1; i > 0; i--) { upM.uniforms.t.value = mips[i].texture; upM.uniforms.px.value.set(1 / mips[i].width, 1 / mips[i].height); pass(upM, mips[i - 1]); }
    pass(outM, null); renderer.autoClear = ac; renderer.shadowMap.autoUpdate = sa; }
  return { render, U };
}
