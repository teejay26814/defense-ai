// The picture, brought to life: one shader relights and moves the layers cut by tools/layers.py.
// makeScene(canvas) -> { ready, draw(t) }. Everything on screen depends on t alone.
(function (root) {
  const T = (root.TWOAM = { buzz: 2.7, read: 4.9, cam: 6.4, cut: 7.9, lap: 9.15, shut: 12.35, end: 16 });
  const FS = `precision highp float;
  uniform sampler2D room, body, masks, face, eyes;
  uniform float t, lamp, lap, ping, flash, lines, nod, breath, typing, darkEyes, sweat, sweatOn;
  uniform vec3 cam;   // centre x, centre y (picture px), zoom
  uniform vec3 head;  // dx, dy, turn
  const vec2 P = vec2(756., 1344.);
  float h1(float n){ return fract(sin(n*127.1)*43758.5453); }
  float h2(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
  float noise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x), mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x), f.y); }
  vec3 tx(sampler2D s, vec2 p){ return texture2D(s, vec2(p.x/P.x, p.y/P.y)).rgb; }
  float bump(vec2 p, vec2 c, float r){ vec2 d=(p-c)/r; return exp(-dot(d,d)); }

  // water running down the glass: returns (bend.xy, shine)
  vec3 drips(vec2 p, float cell, float speed, float seed){
    float id=floor(p.x/cell), r=h1(id+seed), y0=p.y/300.;
    float wob=sin(p.y*.035+r*30.)*2.2+sin(p.y*.011+r*9.)*3.;
    float x=(fract(p.x/cell)-.5)*cell - (r-.5)*cell*.45 - wob;
    float f=fract(y0*.42 - t*speed*(.35+r*.9) + r*7.);      // 1 = the falling drop itself
    float head_=smoothstep(.965,.985,f)*smoothstep(1.,.99,f), trail=smoothstep(.55,.97,f)*(1.-smoothstep(.975,.985,f));
    float on=step(.35,h1(id*3.1+seed));
    float body_=exp(-x*x/ (head_>.01?7.:1.6));
    return vec3(x*body_*(head_*1.6+trail*.5), 0., body_*(head_*.95+trail*.30)*on);
  }
  // picture lit by the bulb -> how it looks by laptop light only
  vec3 laptopLit(vec3 c, vec2 p, float side){
    float d=length((p-vec2(640.,1090.))*vec2(1.,.82));
    float L=exp(-d/330.)*1.55+.10;
    return c*vec3(.50,.78,1.12)*L*side;
  }
  void main(){
    vec2 s=vec2(gl_FragCoord.x, 1920.-gl_FragCoord.y);
    vec2 p=(s-vec2(540.,960.))/1.42857/cam.z + cam.xy;
    vec2 q=p-cam.xy;

    // ---- where each layer reads from: far things drift less than near things ----
    vec2 drift=vec2(sin(t*.45)*2.2, sin(t*.31)*1.2);
    vec2 pr=p+drift*.9;                                    // room
    float still=1.-smoothstep(690.,1010.,p.y);
    vec2 pb=p-vec2(0.,breath*still)-drift*.35*still;       // chest and shoulders
    // fingers
    pb.y+=typing*( bump(p,vec2(536.,1194.),20.)*3.2*sin(t*31.)+bump(p,vec2(572.,1184.),19.)*3.*sin(t*27.+2.)+bump(p,vec2(600.,1118.),17.)*2.8*sin(t*29.+4.)+bump(p,vec2(648.,1128.),18.)*3.*sin(t*33.+1.)+bump(p,vec2(455.,1130.),70.)*1.2*sin(t*13.) );
    // head: turns around the base of the neck, the neck itself stretches between
    vec2 pv=vec2(296.,735.); float ca=cos(-head.z), sa=sin(-head.z);
    vec2 o=p-pv-head.xy; vec2 full=mat2(ca,sa,-sa,ca)*o+pv;
    float k=smoothstep(-62.,14., dot(full-vec2(315.,700.), vec2(.72,-.69)));
    vec2 ph=mix(pb, full-vec2(0.,breath), k);

    vec3 mr=tx(masks,pr), mb=tx(masks,pb), mh=tx(masks,ph);
    float glass=mr.b, B=mb.r, Hh=mh.g;

    // ---- room and window ----
    vec3 d1=drips(pr,19.,.55,3.), d2=drips(pr+vec2(7.,90.),31.,.38,41.);
    vec3 wet=(d1+d2)*glass;
    vec3 R=tx(room, pr+vec2(wet.x*2.4,0.));
    float lum=dot(R,vec3(.3,.59,.11));
    // traffic and windows shimmer
    R*=1.+glass*smoothstep(.45,.8,lum)*(.28*sin(t*2.3+pr.x*.09+pr.y*.05));
    // rain falling outside
    vec2 rp=vec2(pr.x+pr.y*.16, pr.y); float rid=floor(rp.x/5.);
    float rl=step(.80,h1(rid))*smoothstep(.93,1.,fract(rp.y/210.-t*(2.6+h1(rid+9.))+h1(rid+4.)))*exp(-pow((fract(rp.x/5.)-.5)*3.2,2.));
    vec3 Rb=R + glass*(vec3(.62,.75,.9)*(wet.z*.75+rl*.26));
    // bulb: halo breathes a little
    float bd=length(pr-vec2(109.,300.));
    float fl=1.+.03*sin(t*11.)+.02*sin(t*23.);
    vec3 roomLamp=Rb*mix(vec3(.80,.80,.86),vec3(1.10,1.0,.88),exp(-bd/330.))*fl + vec3(1.,.60,.30)*(exp(-bd/60.)*.10+exp(-bd/210.)*.15)*fl;
    // light off: neighbours' windows go too, only grey night is left outside
    vec3 outside=mix(vec3(dot(min(R,vec3(.42)),vec3(.3,.59,.11))),min(R,vec3(.42)),.4)*vec3(.34,.42,.62)+vec3(.5,.62,.8)*(wet.z*.22+rl*.08);
    vec3 roomDark=mix(laptopLit(R,p,.62), outside, glass);
    vec3 roomC=mix(roomDark*lap, roomLamp, lamp);
    roomC+=glass*flash*vec3(.55,.66,.95)*(.55+.8*R);

    // ---- him ----
    vec3 Cb=tx(body,pb); vec2 fuv=(ph-vec2(225.,390.))/vec2(270.,380.);
    bool inF=fuv.x>.002&&fuv.x<.998&&fuv.y>.002&&fuv.y<.998;
    vec3 Ch=inF?texture2D(face,fuv).rgb:Cb;
    // sweat drop, in the face's own space
    vec2 sd=(ph-vec2(337.+sweat*5., 612.+sweat*sweat*62.))/ (5.4*max(sweatOn,.01)); sd.y=sd.y>0.?sd.y:sd.y*.52;
    float r=length(sd), drop=(1.-smoothstep(.86,1.02,r))*step(.01,sweatOn), rim=(1.-smoothstep(1.12,1.32,r))*step(.01,sweatOn);
    Ch=mix(Ch,vec3(.10,.06,.06),rim*.8); Ch=mix(Ch,mix(vec3(.62,.82,.95),vec3(1.),smoothstep(.45,.2,length(sd-vec2(-.3,.25)))),drop);
    float faceSide=mix(.55,1.45,smoothstep(300.,465.,ph.x)), bodySide=mix(.6,1.25,smoothstep(150.,460.,pb.x));
    vec3 lampB=Cb*mix(vec3(.84,.82,.88),vec3(1.05,1.,.93),exp(-length(p-vec2(110.,420.))/420.));
    vec3 lampH=Ch*mix(vec3(.93,.92,.96),vec3(1.10,1.02,.94),smoothstep(420.,250.,ph.x));
    // screen light is there from the start; a message makes it jump
    float sc=lap*(.20+ping*.55);
    lampB+=laptopLit(Cb,p,bodySide)*sc; lampH+=laptopLit(Ch,p,faceSide)*sc*1.7;
    vec3 Bc=mix(laptopLit(Cb,p,bodySide)*1.12*lap, lampB, lamp), Hc=mix(laptopLit(Ch,p,faceSide*1.9)*lap, lampH, lamp);
    // lightning catches the window side of him
    Bc+=Cb*flash*vec3(.6,.75,1.1)*smoothstep(330.,500.,pb.x)*.8; Hc+=Ch*flash*vec3(.7,.85,1.2)*smoothstep(400.,470.,ph.x)*1.0;

    // ---- shock lines: the room drops away and only he is left ----
    if(lines>0.){
      vec2 c=p-vec2(372.,600.); float a=atan(c.y,c.x)*26., rr=length(c*vec2(1.,.8)), fr=floor(t*12.);
      float n=noise(vec2(a+fr*7.3,fr)), n2=noise(vec2(a*2.7+fr*3.1,fr+9.));
      float st=smoothstep(.60,.74,n*.72+n2*.34)*smoothstep(130.+90.*n2,330.,rr);
      vec3 bgc=mix(vec3(.055,.06,.15),vec3(.80,.86,1.),st*.9);
      roomC=mix(roomC,bgc,lines*(1.-smoothstep(820.,1000.,p.y)*.0));
    }
    Hh*=1.-smoothstep(755.,765.,ph.y);
    vec3 col=mix(roomC,Bc,B); col=mix(col,Hc,Hh); col=clamp(col,0.,1.);

    // ---- finish: contrast, soft bloom round the bulb, vignette, paper grain ----
    col=mix(col, col*col*(3.-2.*col), .38);
    vec2 v=(s-vec2(540.,960.))/vec2(1080.,1920.); col*=1.-dot(v,v)*(.95);
    col+=(h2(floor(s/1.5)+floor(t*12.))-.5)*.028*(lamp+lap*.6);
    // in the dark his eyes are the only thing left
    vec3 E=inF?texture2D(eyes,fuv).rgb:vec3(0.);
    col=mix(col, vec3(.012,.012,.03)*(1.-dot(v,v)), (1.-lamp)*(1.-lap));
    col=max(col, E*vec3(1.08,1.12,1.2)*darkEyes);
    gl_FragColor=vec4(col,1.);
  }`;
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, k) => a + (b - a) * k, sm = (k) => k * k * (3 - 2 * k);
  const key = (ks, t) => { if (t <= ks[0][0]) return ks[0][1]; for (let i = 1; i < ks.length; i++) if (t < ks[i][0]) return mix(ks[i - 1][1], ks[i][1], sm((t - ks[i - 1][0]) / (ks[i][0] - ks[i - 1][0]))); return ks[ks.length - 1][1]; };
  // which drawing of the face is up: [from second, name]
  const F = [[0, "base"], [.55, "half"], [.6, "closed"], [.7, "half"], [.76, "base"], [1.15, "half"], [1.42, "closed"], [1.95, "shock0"], [2.2, "base"], [3.0, "half"], [3.05, "closed"], [3.14, "base"], [4.1, "closed"], [4.19, "base"], [4.8, "closed"], [T.read, "shock"], [T.cam - .02, "shutup"], [T.cam + .06, "cam"], [T.cut + .22, "up"], [8.62, "shutup"], [8.7, "shock"], [T.lap + .1, "cam"], [T.shut, "shutup"]];
  const names = ["base", "half", "closed", "shock", "cam", "up", "shutup"];
  const DARKBLINK = [9.72, 10.05, 11.5];

  root.makeScene = function (canvas) {
    const gl = canvas.getContext("webgl", { preserveDrawingBuffer: true, antialias: false, alpha: false });
    const sh = (k, s) => { const o = gl.createShader(k); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); return o; };
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}")); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, "a"); gl.vertexAttribPointer(gl.getAttribLocation(pr, "a"), 2, gl.FLOAT, false, 0, 0);
    const tex = {}, U = (n) => gl.getUniformLocation(pr, n);
    const load = (id) => { const im = document.getElementById("tx-" + id); return im.decode().then(() => { const o = (tex[id] = gl.createTexture()); gl.bindTexture(gl.TEXTURE_2D, o); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, im); for (const [k, v] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, v); }); };
    const ids = ["room", "body", "masks", "eyes-cam", "eyes-shock", ...names.map((n) => "face-" + n)];
    let ok = false;
    const ready = Promise.all(ids.map(load)).then(() => { ok = true; });
    const set = (n, ...v) => gl["uniform" + v.length + "f"](U(n), ...v);
    const bind = (n, id, u) => { gl.activeTexture(gl.TEXTURE0 + u); gl.bindTexture(gl.TEXTURE_2D, tex[id]); gl.uniform1i(U(n), u); };

    function draw(t) {
      if (!ok) return;
      const lampFl = t > T.cut - .28 && t < T.cut ? (Math.floor(t * 24) % 2 ? .3 : 1) : 1, lamp = t < T.cut ? lampFl : clamp(1 - (t - T.cut) / .07);
      const lapFl = t > T.lap - .2 && t < T.lap ? (Math.floor(t * 20) % 2 ? .35 : 1) : 1, lap = t < T.lap ? lapFl * (.96 + .04 * Math.sin(t * 9)) : clamp(1 - (t - T.lap) / .09);
      let f = "base"; for (const [a, n] of F) if (t >= a) f = n; if (f === "shock0") f = "shock";
      let dark = clamp((t - T.lap) / .08) * (t < T.shut + .02 ? 1 : 0);
      for (const b of DARKBLINK) if (Math.abs(t - b) < .06) dark = 0;
      bind("room", "room", 0); bind("body", "body", 1); bind("masks", "masks", 2); bind("face", "face-" + f, 3); bind("eyes", "eyes-cam", 4);
      const nod = key([[.95, 0], [1.75, 1], [1.95, 1.05], [2.08, -.5], [2.4, 0]], t);          // drops off, jerks awake
      const rec = key([[T.read - .05, 0], [T.read + .16, 1.25], [T.read + .4, 1], [T.cam, .8], [T.cut, .6]], t);  // pulls back from the screen
      const turn = key([[T.cam - .05, 0], [T.cam + .12, 1.2], [T.cam + .3, 1], [T.cut + .15, 1], [8.7, .2], [T.lap + .1, .2], [T.lap + .4, .8]], t);
      const jolt = key([[T.cut, 0], [T.cut + .09, 1], [T.cut + .5, 0]], t);
      const br = Math.sin(t * 1.9) * 1.7 * (t > T.read && t < T.lap ? 1.5 : 1);
      set("head", nod * 6 - rec * 3 - turn * 1.5 + Math.sin(t * .8) * .8, nod * 13 - rec * 1.2 - jolt * 5, nod * .10 - rec * .014 - turn * .008 + Math.sin(t * .7) * .006);
      set("breath", br - jolt * 3); set("typing", t < .95 || (t > 2.35 && t < T.buzz + .1) ? 1 : 0);
      set("t", t); set("lamp", lamp); set("lap", lap); set("darkEyes", dark);
      set("ping", key([[T.buzz, 0], [T.buzz + .1, 1], [T.buzz + .5, .35], [T.cam, .3], [T.cam + .2, 0]], t));
      const fl = (a) => (t > a ? Math.exp(-(t - a) / .10) : 0), L = T.read + .12;
      set("flash", clamp(fl(L) + .8 * fl(L + .22) * (t > L + .22 ? 1 : 0), 0, 1.1));
      set("lines", clamp((t - T.cam) / .05) * (1 - clamp((t - T.cam - 1.0) / .22)));
      const sw = clamp((t - T.cam - .3) / 1.15); set("sweat", sw); set("sweatOn", t < T.lap ? clamp((t - T.cam - .3) / .16) : 0);
      const z = key([[0, 1.05], [T.buzz, 1.10], [T.read, 1.14], [T.cam - .04, 1.24], [T.cam + .16, 1.86], [T.cam + .3, 1.80], [T.cut, 1.88], [T.cut + .3, 1.3], [T.lap, 1.34], [T.lap + .5, 1.72], [T.shut + .4, 1.9]], t);
      const cx = key([[0, 378], [T.cam - .04, 384], [T.cam + .16, 362], [T.cut, 362], [T.cut + .3, 392], [T.lap, 392], [T.lap + .5, 388]], t);
      const cy = key([[0, 672], [T.cam - .04, 640], [T.cam + .16, 596], [T.cut, 596], [T.cut + .3, 690], [T.lap, 690], [T.lap + .5, 650]], t);
      const shk = (t > T.cam && t < T.cam + .35 ? Math.sin(t * 95) * 5 * (1 - (t - T.cam) / .35) : 0) + (t > T.cut && t < T.cut + .3 ? Math.sin(t * 110) * 4 * (1 - (t - T.cut) / .3) : 0);
      const lim = 672 - 672 / z, lx = 378 - 378 / z; // never show past the edge of the picture
      set("cam", clamp(cx + shk, 378 - lx, 378 + lx), clamp(cy + shk * .6, 672 - lim, 672 + lim), z);
      gl.drawArrays(gl.TRIANGLES, 0, 3); gl.finish();
    }
    return { ready, draw };
  };
})(window);
