/*
  ADON Mevix particle stage (WebGL2, no libraries).

  Seven point clouds share one buffer of particles; the vertex shader morphs
  between them as the visitor scrolls:
    0 knight logo in a ring   1 light tunnel   2 torus   3 DNA double helix
    4 honeycomb wall          5 spiral galaxy  6 ember forest

  AMStage.create(canvas, {logo, small, dnaSide}) returns
  {draw(scene, time, intro, mx, my, spin)} or null when WebGL2 is unavailable.
  `spin` turns the DNA in step with the service cards orbiting it; `dnaSide`
  moves the DNA beside the text on pages without orbiting cards.
*/
window.AMStage = (function () {
  const TAU = 6.2832;

  // Colours per scene: three particle colours, then background top / bottom / glow.
  const PARTICLES = [
    '#5b2bd6', '#ece4ff', '#8f6bff',
    '#ffffff', '#e0d4ff', '#9b7bff',
    '#f1ebff', '#a585ff', '#5f3fd6',
    '#c58bff', '#7a5cff', '#f3ecff',
    '#9d7bff', '#f3eeff', '#5b3fd0',
    '#f4eeff', '#a178ff', '#d05cff',
    '#b98cff', '#6c3fe0', '#f5efff',
  ];
  const BACKDROP = [
    '#050309', '#0b0614', '#3b1f7a',
    '#040208', '#0f0720', '#5b33b8',
    '#040207', '#0c0818', '#2f1b68',
    '#08040f', '#180a2c', '#5e2aa8',
    '#040208', '#0d0819', '#3a2380',
    '#050209', '#0e0618', '#4a2496',
    '#030106', '#130a22', '#50279a',
  ];
  const SIZE = [1.9, 2.2, 1.8, 2.2, 2.3, 2.1, 2.9];
  const GAIN = [.52, .5, .5, .62, 1, .62, .95];
  const IRIDESCENCE = [0, 0, .2, .45, .08, .25, .15];
  const CAM_Z = [6.6, 5.4, 6.6, 7.2, 7.6, 7.2, 6.2], CAM_Y = [0, 0, .1, 0, 0, .4, .3], LOOK_Y = [0, 0, 0, 0, 0, 0, .6];

  const VS = `#version 300 es
precision highp float;
layout(location=0) in vec4 a0;layout(location=1) in vec3 a1;layout(location=2) in vec3 a2;
layout(location=3) in vec3 a3;layout(location=4) in vec3 a4;layout(location=5) in vec3 a5;layout(location=6) in vec3 a6;layout(location=7) in vec4 sd;
uniform mat4 uP,uV;uniform vec2 uO,uDna;uniform float uT,uS,uPx,uIn,uSpin;uniform vec3 uC[21];uniform float uZ[7],uI[7],uK[7];
out vec3 vC;out float vA;
mat3 rY(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}
mat3 rX(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);}
vec3 shp(int i){
  if(i==0)return rY(sin(uT*.35)*.28)*a0.xyz;
  if(i==1){vec3 p=a1;if(length(p.xy)>1.)p.z=mod(p.z+22.+uT*4.5,26.)-22.;return p;}
  if(i==2)return rY(uT*.22)*rX(1.05+sin(uT*.3)*.15)*a2+vec3(uO,0.);
  if(i==3)return rY(uSpin-uT*.12)*a3+vec3(uDna.x,0.,0.);
  if(i==4){vec3 p=a4;p.z+=sin(p.x*.8+uT*.9)*.2+cos(p.y*1.1-uT*.7)*.14;return p;}
  if(i==5)return rX(1.)*(rY(uT*.05)*a5)+vec3(0.,-.4,-2.2);
  vec3 p=a6;p.x+=sin(uT*.5+p.y*.4+p.z)*.04;return p;
}
vec3 pal(int i,vec3 p){
  if(i==0){float w=a0.w;return mix(uC[0]*.9,uC[1],w*w*.9+w*.1)+step(.99,w)*vec3(.45);}
  float t=sd.x;
  vec3 c=t<.55?mix(uC[i*3],uC[i*3+1],t/.55):mix(uC[i*3+1],uC[i*3+2],(t-.55)/.45);
  vec3 ir=mix(vec3(.38,.3,1.),vec3(.9,.45,1.),.5+.5*sin(6.2832*(p.y*.18+p.x*.05+uT*.05+sd.x*.6)));
  return mix(c,ir,uI[i]);
}
void main(){
  int i0=int(floor(uS));int i1=min(i0+1,6);float f=uS-float(i0);
  float g=clamp(f*1.6-sd.y*.6,0.,1.);g=g*g*(3.-2.*g);
  vec3 A=shp(i0),B=shp(i1),p=mix(A,B,g);
  float m=sin(g*3.14159),ph=sd.w*6.2832;
  p+=vec3(sin(uT*.6+ph+p.y*1.3),cos(uT*.5+ph*1.7+p.x),sin(uT*.45+ph*.6+p.z))*(.016+m*.55*sd.z);
  vec3 sc=(sd.xyz-.5)*vec3(26.,16.,14.)+vec3(0.,0.,-4.);
  float ii=clamp(uIn*1.5-sd.y*.5,0.,1.);ii=ii*ii*(3.-2.*ii);p=mix(sc,p,ii);
  vec4 mv=uV*vec4(p,1.);gl_Position=uP*mv;float z=-mv.z;
  gl_PointSize=clamp(mix(uZ[i0],uZ[i1],g)*(.45+sd.z*1.3)*uPx/max(z,.1),1.,64.);
  float rr=length(a0.xy),ring=step(2.15,rr)*step(rr,2.6);
  float head=pow(.5+.5*cos(atan(a0.y,a0.x)+1.6+uT*1.1),10.)*ring;
  float w0=i0==0?1.-g:0.,w4=(i0==4?1.-g:0.)+(i1==4?g:0.),w3=(i0==3?1.-g:0.)+(i1==3?g:0.);
  float wave=.25+1.5*pow(.5+.5*sin(a4.x*.45-uT*1.1+a4.y*.3),4.);
  float logoA=mix(1.,.6+.7*a0.w,w0);
  vC=mix(pal(i0,A),pal(i1,B),g)+head*w0*vec3(.55,.4,1.);
  vA=(.62+.38*sin(uT*1.6+ph*7.))*smoothstep(.2,1.6,z)*(.35+.65*ii)*mix(uK[i0],uK[i1],g)*(1.+head*w0*1.8)*mix(1.,wave,w4)*logoA*mix(1.,uDna.y,w3);
}`;
  const FS = `#version 300 es
precision mediump float;in vec3 vC;in float vA;out vec4 o;
void main(){vec2 q=gl_PointCoord-.5;float d=length(q);if(d>.5)discard;float a=smoothstep(.5,.05,d);a=a*a+smoothstep(.14,0.,d)*.5;o=vec4(vC*a*vA,1.);}`;
  const BV = `#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0.,1.);}`;
  const BF = `#version 300 es
precision highp float;uniform vec2 uR,uM,uRay;uniform float uT,uS,uRayK;uniform vec3 uB[21];out vec4 o;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){
  vec2 uv=gl_FragCoord.xy/uR,p=(gl_FragCoord.xy-.5*uR)/uR.y;
  int i0=int(floor(uS));int i1=min(i0+1,6);float f=smoothstep(0.,1.,uS-float(i0));
  vec3 tp=mix(uB[i0*3],uB[i1*3],f),bt=mix(uB[i0*3+1],uB[i1*3+1],f),gw=mix(uB[i0*3+2],uB[i1*3+2],f);
  vec3 c=mix(bt,tp,smoothstep(0.,1.,uv.y));
  float n=sin(p.x*2.7+uT*.11+sin(p.y*3.1-uT*.07))*sin(p.y*2.3-uT*.09+sin(p.x*1.7));
  c+=gw*(.05+.045*n);
  vec2 q=p-vec2(uM.x*.03,uM.y*.03);float r=length(q);
  c+=gw*exp(-r*2.3)*.45;
  float rw=max(0.,1.-abs(uS-1.)*1.4)*uRayK;vec2 qc=q-uRay;float rc=length(qc),a=atan(qc.y,qc.x);
  float ry=pow(.5+.5*sin(a*13.+sin(a*4.+uT*.5)*2.5+uT*.2),5.)*exp(-rc*1.6);
  c+=(ry*.55+exp(-rc*rc*30.)*.8)*rw*vec3(.93,.88,1.);
  c*=1.-.62*dot(p*.85,p*.85);
  c+=(h(gl_FragCoord.xy+fract(uT)*100.)-.5)*.022;
  o=vec4(max(c,0.),1.);
}`;

  function buildShapes(N, logo) {
    let seed = 1337;
    const R = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    const G = () => Math.sqrt(-2 * Math.log(R() || 1e-6)) * Math.cos(TAU * R());
    const A0 = new Float32Array(N * 4), SD = new Float32Array(N * 4);
    const A = [1, 2, 3, 4, 5, 6].map(() => new Float32Array(N * 3));
    const put = (a, i, x, y, z) => { a[i * 3] = x; a[i * 3 + 1] = y; a[i * 3 + 2] = z; };
    const KH = 3.1; // knight height in world units
    const TR = [...Array(36)].map(() => { let x, z; do { x = (R() * 2 - 1) * 9; z = -1 - R() * 14; } while (Math.abs(x) < 1.4 && z > -6); return [x, z, .06 + R() * .16, (R() - .5) * .1]; });
    const S3 = Math.sqrt(3), HS = .52;
    const hasLogo = Array.isArray(logo) && logo.length > 50;

    for (let i = 0; i < N; i++) {
      const r = R();
      SD[i * 4] = R(); SD[i * 4 + 1] = R(); SD[i * 4 + 2] = R(); SD[i * 4 + 3] = R();
      // 0: knight logo, framed by a ring, in a field of dust
      let x, y, z, w;
      if (r < .56 && hasLogo) {
        const p = logo[(R() * logo.length) | 0];
        x = p[0] * KH + G() * .008; y = p[1] * KH + .05 + G() * .008; z = (p[2] - .5) * .16 + G() * .02; w = p[2];
      } else if (r < .77) {
        const a = R() * TAU, rr = (R() < .82 ? 2.3 : 2.46) + G() * .02;
        x = Math.cos(a) * rr; y = Math.sin(a) * rr; z = G() * .035; w = .62;
      } else {
        const a = R() * TAU, b = Math.acos(2 * R() - 1), rr = 3.1 + R() * 7.5;
        x = Math.sin(b) * Math.cos(a) * rr; y = Math.sin(b) * Math.sin(a) * rr * .7; z = Math.cos(b) * rr - 3.5; w = .42;
      }
      A0[i * 4] = x; A0[i * 4 + 1] = y; A0[i * 4 + 2] = z; A0[i * 4 + 3] = w;
      // 1: light tunnel with a bright core
      if (r < .1) { const a = R() * TAU, b = Math.acos(2 * R() - 1), rr = Math.pow(R(), 2) * .6; put(A[0], i, Math.sin(b) * Math.cos(a) * rr, Math.sin(b) * Math.sin(a) * rr + 2.3, Math.cos(b) * rr - 7); }
      else { const a = R() * TAU, rr = 1.15 + Math.pow(R(), .6) * 5.6; put(A[0], i, Math.cos(a) * rr, Math.sin(a) * rr, -22 + R() * 26); }
      // 2: torus
      { const u = R() * TAU, v = R() * TAU;
        if (r < .86) { const rr = .58 * (.93 + R() * .07), q = 1.62 + rr * Math.cos(v); put(A[1], i, q * Math.cos(u), q * Math.sin(u), rr * Math.sin(v)); }
        else { const rr = 2.5 + R() * 4.5; put(A[1], i, Math.cos(u) * rr, Math.sin(u) * rr * .8, (R() - .5) * 5); } }
      // 3: DNA double helix: two strands, base-pair rungs, glowing bases
      { const TW = 1.5, RD = .9;
        if (r < .4) { const yy = -7 + R() * 14, a = yy * TW + (R() < .5 ? 0 : Math.PI), rr = RD + G() * .035; put(A[2], i, Math.sin(a) * rr, yy, Math.cos(a) * rr); }
        else if (r < .72) { const j = Math.floor(R() * 46), yy = -6.9 + j * .3, a = yy * TW, t = .08 + R() * .84, x0 = Math.sin(a) * RD, z0 = Math.cos(a) * RD;
          put(A[2], i, x0 * (1 - 2 * t) + G() * .014, yy + G() * .014, z0 * (1 - 2 * t) + G() * .014); }
        else if (r < .86) { const j = Math.floor(R() * 46), yy = -6.9 + j * .3, a = yy * TW + (R() < .5 ? 0 : Math.PI);
          put(A[2], i, Math.sin(a) * RD + G() * .05, yy + G() * .05, Math.cos(a) * RD + G() * .05); }
        else { const a = R() * TAU, b = Math.acos(2 * R() - 1), rr = 2.6 + R() * 7; put(A[2], i, Math.sin(b) * Math.cos(a) * rr, Math.cos(b) * rr * .8, Math.sin(b) * Math.sin(a) * rr - 2); } }
      // 4: curved honeycomb wall
      if (r < .9) {
        const c = (R() * 30 | 0) - 15, ww = (R() * 18 | 0) - 9, hx = c * 1.5 * HS, hy = (ww + (c & 1) * .5) * S3 * HS, e = R() * 6 | 0, t = R(), a0 = e * 1.0472, a1 = a0 + 1.0472, m = HS * .84;
        const px = hx + m * (Math.cos(a0) + (Math.cos(a1) - Math.cos(a0)) * t), py = hy + m * (Math.sin(a0) + (Math.sin(a1) - Math.sin(a0)) * t);
        put(A[3], i, px + G() * .006, py + G() * .006, -2.6 - px * px * .04 - py * py * .035);
      } else put(A[3], i, (R() * 2 - 1) * 6, (R() * 2 - 1) * 3.6, -R() * 3 + 1.2);
      // 5: spiral galaxy, built flat and tilted in the shader
      if (r < .16) { const rr = Math.abs(G()) * .45; const a = R() * TAU, b = Math.acos(2 * R() - 1); put(A[4], i, Math.sin(b) * Math.cos(a) * rr, Math.cos(b) * rr * .55, Math.sin(b) * Math.sin(a) * rr); }
      else if (r < .9) { const rr = .3 + Math.pow(R(), .75) * 5.6, arm = R() * 3 | 0, a = arm * 2.094 + rr * 1.15 + G() * .32 / (.5 + rr * .25), th = G() * .07 * (1 + 2 / (rr + 1));
        put(A[4], i, Math.cos(a) * rr, th, Math.sin(a) * rr); }
      else { const a = R() * TAU, b = Math.acos(2 * R() - 1), rr = 3 + R() * 8; put(A[4], i, Math.sin(b) * Math.cos(a) * rr, Math.cos(b) * rr * .7, Math.sin(b) * Math.sin(a) * rr - 3); }
      // 6: ember forest
      if (r < .6) { const t = TR[R() * TR.length | 0], a = R() * TAU, yy = -3 + R() * 9.5; put(A[5], i, t[0] + Math.cos(a) * t[2] + t[3] * yy, yy, t[1] + Math.sin(a) * t[2]); }
      else if (r < .76) { const t = TR[R() * TR.length | 0], a = R() * TAU, b = Math.acos(2 * R() - 1), rd = .4 + R() * 1.3; put(A[5], i, t[0] + t[3] * 4.5 + Math.sin(b) * Math.cos(a) * rd, 3.6 + R() * 2.8 + Math.cos(b) * rd * .6, t[1] + Math.sin(b) * Math.sin(a) * rd); }
      else if (r < .9) put(A[5], i, (R() * 2 - 1) * 11, -3 + G() * .07, 1.5 - R() * 17);
      else put(A[5], i, (R() * 2 - 1) * 8, -3 + R() * 8, -R() * 12 + 1);
    }
    return { A0, A, SD };
  }

  function create(canvas, opts) {
    const gl = canvas.getContext('webgl2', { antialias: false, alpha: false, depth: false, powerPreference: 'high-performance' });
    if (!gl) return null;
    const small = !!opts.small, N = small ? 46000 : 100000, dnaSide = !!opts.dnaSide;
    const { A0, A, SD } = buildShapes(N, opts.logo);

    const compile = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    const program = (v, f) => {
      const p = gl.createProgram(); gl.attachShader(p, compile(gl.VERTEX_SHADER, v)); gl.attachShader(p, compile(gl.FRAGMENT_SHADER, f)); gl.linkProgram(p);
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
      const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
      for (let i = 0; i < n; i++) { const name = gl.getActiveUniform(p, i).name.replace('[0]', ''); u[name] = gl.getUniformLocation(p, name); }
      return { p, u };
    };
    const pts = program(VS, FS), bg = program(BV, BF);

    const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    [A0, ...A, SD].forEach((arr, k) => {
      const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, arr, gl.STATIC_DRAW);
      gl.enableVertexAttribArray(k); gl.vertexAttribPointer(k, k === 0 || k === 7 ? 4 : 3, gl.FLOAT, false, 0, 0);
    });
    const emptyVao = gl.createVertexArray();
    const rgb = hex => [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255);
    const flat = list => new Float32Array(list.flatMap(rgb));
    const gain = Math.sqrt(100000 / N);
    gl.useProgram(pts.p);
    gl.uniform3fv(pts.u.uC, flat(PARTICLES));
    gl.uniform1fv(pts.u.uZ, SIZE);
    gl.uniform1fv(pts.u.uI, IRIDESCENCE);
    gl.uniform1fv(pts.u.uK, GAIN.map((v, i) => v * gain * (small && (i === 6 || i === 1) ? (i === 1 ? .6 : .85) : 1)));
    gl.useProgram(bg.p);
    gl.uniform3fv(bg.u.uB, flat(BACKDROP));

    const ease = (arr, s) => { const i = Math.min(arr.length - 2, Math.floor(s)), f = s - i, e = f * f * (3 - 2 * f); return arr[i] + (arr[i + 1] - arr[i]) * e; };
    const perspective = (fov, asp, n, f) => { const t = 1 / Math.tan(fov / 2), nf = 1 / (n - f); return new Float32Array([t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) * nf, -1, 0, 0, 2 * f * n * nf, 0]); };
    const lookAt = (e, c) => {
      let z = [e[0] - c[0], e[1] - c[1], e[2] - c[2]], l = Math.hypot(...z); z = z.map(v => v / l);
      let x = [z[2], 0, -z[0]]; l = Math.hypot(...x); x = x.map(v => v / l);
      const y = [z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0]];
      const d = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
      return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -d(x, e), -d(y, e), -d(z, e), 1]);
    };
    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, small ? 1.5 : 2);
      canvas.width = Math.round(innerWidth * dpr); canvas.height = Math.round(innerHeight * dpr);
    };
    resize(); addEventListener('resize', resize);

    function draw(S, t, intro, mx, my, spin) {
      const W = canvas.width, H = canvas.height, asp = W / H;
      const k = asp < 1 ? Math.min(1.8, Math.max(1, .82 / asp)) : 1; // pull back on tall screens
      const cz = ease(CAM_Z, S) * k, eye = [mx * .35, ease(CAM_Y, S) + my * .25, cz], target = [0, ease(LOOK_Y, S), cz - 8];
      gl.viewport(0, 0, W, H);
      gl.disable(gl.BLEND); gl.useProgram(bg.p);
      gl.uniform2f(bg.u.uR, W, H); gl.uniform2f(bg.u.uM, mx, my); gl.uniform2f(bg.u.uRay, asp > 1.1 ? .23 * asp : 0, asp > 1.1 ? 0 : -.46); gl.uniform1f(bg.u.uRayK, asp > 1.1 ? 1 : .55); gl.uniform1f(bg.u.uT, t); gl.uniform1f(bg.u.uS, S);
      gl.bindVertexArray(emptyVao); gl.drawArrays(gl.TRIANGLES, 0, 3);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.useProgram(pts.p);
      gl.uniformMatrix4fv(pts.u.uP, false, perspective(.873, asp, .1, 80));
      gl.uniformMatrix4fv(pts.u.uV, false, lookAt(eye, target));
      gl.uniform1f(pts.u.uT, t); gl.uniform1f(pts.u.uS, S); gl.uniform1f(pts.u.uIn, intro); gl.uniform1f(pts.u.uSpin, spin || 0);
      gl.uniform2f(pts.u.uDna, dnaSide ? (asp > 1.1 ? 3.1 : 1.7) : 0, dnaSide && asp <= 1.1 ? .5 : 1);
      gl.uniform2f(pts.u.uO, asp > 1.1 ? 2.3 : 0, asp > 1.1 ? 0 : 2.4);
      gl.uniform1f(pts.u.uPx, H * .0095 * (1 + (k - 1) * .8));
      gl.bindVertexArray(vao); gl.drawArrays(gl.POINTS, 0, N);
    }
    return { draw };
  }
  return { create };
})();
