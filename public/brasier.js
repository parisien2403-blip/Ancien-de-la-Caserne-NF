/* Le feu (10.502) : les flammes, la fumée, les braises, les explosions, les fumigènes et les faisceaux des mondes d'horreur, calculés par la carte graphique.
   Un seul dessin pour toutes les flammes d'un lieu, un pour leur fumée, un pour leurs braises (avant : trois à cinq images par feu, chacune avec son propre dessin). Aucune image collée. */
const BR_U = { t: { value: 0 }, vp: { value: 800 } }, BR_T0 = performance.now(), BR_LEGER = () => PETIT || MOBILE || GPU_MODESTE;
const BR_tic = () => { BR_U.t.value = (performance.now() - BR_T0) / 1000; };
const BR_BRUIT = `
float h2(vec2 p){ p = fract(p*vec2(123.34, 456.21)); p += dot(p, p+45.32); return fract(p.x*p.y); }
float bruit(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h2(i), h2(i+vec2(1,0)), f.x), mix(h2(i+vec2(0,1)), h2(i+vec2(1,1)), f.x), f.y); }
float nuee(vec2 p){ float n = bruit(p)*.5+bruit(p*2.1+7.)*.28;
#ifdef FIN
  n += bruit(p*4.3+3.)*.15+bruit(p*8.9+11.)*.07;
#else
  n += bruit(p*4.6+3.)*.22;
#endif
  return n; }`;
const BR_ECRAN = `
vec3 br_d(vec3 c){ return normalize(cross(vec3(0., 1., 0.), cameraPosition-c)+vec3(1e-5)); }`;
function BR_quads(N, attrs) { const p = new THREE.PlaneGeometry(1, 1), g = new THREE.InstancedBufferGeometry(); g.index = p.index; g.setAttribute("position", p.attributes.position); g.instanceCount = N; const A = {};
  for (const [n, k] of attrs) { const a = new THREE.InstancedBufferAttribute(new Float32Array(N * k), k); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(n, a); A[n] = a; } return { g, A }; }
function BR_mat(o) { return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, ...o, defines: BR_LEGER() ? {} : { FIN: 1 }, uniforms: { uT: BR_U.t, uH: BR_U.vp, ...(o.uniforms || {}) } }); }
const BR_PRE = { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendEquation: THREE.AddEquation };   /* (la lumière s'ajoute, la suie cache : les deux à la fois) */
const BR_poser = (scene, g, m, ordre) => { const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = ordre; o.userData.dyn = true; o.raycast = () => {}; scene.add(o); return o; };

/* ——— les foyers : jusqu'à N feux, posés où l'on veut ——— */
function BR_foyers(scene, N, o = {}) { const leger = BR_LEGER(), nF = o.flammes ?? (leger ? 3 : 5), nS = o.fumee ?? (leger ? 2 : 5), nB = o.braises ?? (leger ? 6 : 16), haut = o.haut ?? 4.2;
  const F = BR_quads(N * nF, [["iP", 4], ["iR", 4]]), S = nS && BR_quads(N * nS, [["iP", 4], ["iR", 4]]), gb = nB && new THREE.BufferGeometry(), B = {}; if (nB) for (const [n, k] of [["position", 3], ["iP", 4], ["iR", 4]]) { B[n] = new THREE.BufferAttribute(new Float32Array(N * nB * k), k); if (n === "iP") B[n].setUsage(THREE.DynamicDrawUsage); gb.setAttribute(n, B[n]); }
  for (const a of [F.A.iR, S && S.A.iR, nB && B.iR]) if (a) for (let i = 0; i < a.array.length; i++) a.array[i] = Math.random();
  const mf = BR_mat({ ...BR_PRE, uniforms: { uForce: { value: 1 }, uSer: { value: o.serre ?? 1 } }, vertexShader: BR_ECRAN + `uniform float uSer; attribute vec4 iP, iR; varying vec2 vU; varying vec4 vR; varying float vL;
      void main(){ float k = iP.w; if (k < .002) { gl_Position = vec4(2., 2., 2., 1.); return; } vec3 c = iP.xyz; c.xz += (iR.xw-.5)*vec2(1.15, .8)*k*uSer*uSer;
        vec3 v = normalize(cameraPosition-c), d = br_d(c), h = normalize(mix(vec3(0., 1., 0.), cross(v, d), smoothstep(.45, .95, abs(v.y))*.85));
        float l = 1.75*k*uSer*(.7+.6*iR.y), H = 2.55*k*(.62+.62*iR.z); vU = vec2(position.x*2., position.y+.5); vR = iR; vL = smoothstep(.5, 1.6, distance(cameraPosition, c+h*H*.35)/max(.7, k*.8));
        gl_Position = projectionMatrix*viewMatrix*vec4(c+d*position.x*l+h*(position.y+.47)*H, 1.); }`,
    fragmentShader: BR_BRUIT + `uniform float uT, uForce; varying vec2 vU; varying vec4 vR; varying float vL;
      void main(){ float t = uT*(1.05+.35*vR.y)+vR.x*40.; vec2 q = vU; q.x += (bruit(vec2(t*.8, q.y*1.3+vR.z*9.))-.5)*1.05*q.y*q.y;
        vec2 n0 = vec2(q.x*1.7+vR.w*17., q.y*1.75-t*1.35); vec2 w = vec2(bruit(n0*1.4), bruit(n0*1.4+vec2(5.2, 1.3))); float n = nuee(n0*1.55+w*1.25);
        float l = mix(.86, .16, pow(q.y, .8)), d = 1.-abs(q.x)/l, ch = d*.72+(n-.5)*(1.15+2.*q.y)+.40-q.y*.86;
        float b = smoothstep(1., .72, abs(vU.x))*smoothstep(1., .80, vU.y)*smoothstep(0., .07, vU.y), a = smoothstep(.02, .30, ch)*b*vL; if (a < .004) discard;
        vec3 c = mix(vec3(.16, .014, .003), vec3(.52, .085, .008), smoothstep(.06, .38, ch)); c = mix(c, vec3(.80, .27, .035), smoothstep(.36, .78, ch)); c = mix(c, vec3(1.75, 1.02, .34), smoothstep(.80, 1.42, ch)); c *= .72+.75*smoothstep(.30, .78, n);
        c += vec3(.01, .02, .07)*smoothstep(.16, .02, vU.y)*smoothstep(.3, .0, abs(d-.35));
        gl_FragColor = vec4(c*uForce, 1.); #include <tonemapping_fragment>
        #include <colorspace_fragment>
        gl_FragColor = vec4(gl_FragColor.rgb*a, a*mix(.93, .80, smoothstep(.5, .0, ch))); }`.replace("1.); #include", "1.);\n        #include") });
  const of = BR_poser(scene, F.g, mf, 5);
  const ms = nS && BR_mat({ uniforms: { uHaut: { value: haut }, uVent: { value: new THREE.Vector2(.5, .2) } }, vertexShader: BR_ECRAN + `uniform float uT, uHaut; uniform vec2 uVent; attribute vec4 iP, iR; varying vec2 vU; varying vec4 vR; varying float vA, vV;
      void main(){ float k = iP.w; if (k < .002) { gl_Position = vec4(2., 2., 2., 1.); return; } float u = fract(uT*(.13+.05*iR.y)+iR.x); vec3 c = iP.xyz; c.xz += (iR.zw-.5)*.8*k+uVent*u*u*uHaut*k*.6+vec2(sin(u*5.+iR.x*9.), cos(u*4.+iR.w*9.))*.22*k*u; c.y += (1.2+u*uHaut)*k;
        vec3 v = normalize(cameraPosition-c), d = br_d(c), h = cross(v, d); float s = (1.1+u*2.9)*k, a = iR.z*6.28+uT*.12*(iR.w-.5); vec2 q = mat2(cos(a), sin(a), -sin(a), cos(a))*position.xy; vU = position.xy*2.; vR = iR; vV = u;
        vA = smoothstep(0., .16, u)*pow(1.-u, 1.25)*smoothstep(1.2*k, 3.6*k, distance(cameraPosition, c)); gl_Position = projectionMatrix*viewMatrix*vec4(c+(d*q.x+h*q.y)*s, 1.); }`,
    fragmentShader: BR_BRUIT + `uniform float uT; varying vec2 vU; varying vec4 vR; varying float vA, vV;
      void main(){ float r = length(vU), n = nuee(vU*1.35+vR.xy*31.+vec2(0., -uT*.18)), d = smoothstep(1., .18, r+(n-.45)*1.05)*vA*.62*smoothstep(1., .8, r); if (d < .004) discard;
        vec3 c = mix(vec3(.012, .011, .011), vec3(.085, .078, .078), n)+vec3(.85, .24, .05)*pow(1.-vV, 5.)*(.35+.65*n)*.55; gl_FragColor = vec4(c, d);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
  const os = nS && BR_poser(scene, S.g, ms, 4);
  const mb = nB && BR_mat({ blending: THREE.AdditiveBlending, uniforms: { uHaut: { value: haut } }, vertexShader: `uniform float uT, uH, uHaut; attribute vec4 iP, iR; varying float vA; varying vec3 vC;
      void main(){ float k = iP.w, u = fract(uT*(.16+.30*iR.y)+iR.x); if (k < .002) { gl_Position = vec4(2., 2., 2., 1.); gl_PointSize = 0.; return; } vec3 c = iP.xyz; float a = iR.z*6.283;
        c += vec3(cos(a), 0., sin(a))*(.15+.5*iR.w)*k; c.y += (.35+u*uHaut*(.45+.55*iR.w))*k; c.xz += vec2(sin(u*7.+iR.x*20.+uT*.7), cos(u*6.+iR.w*20.+uT*.6))*.34*k*u+vec2(.5, .2)*u*u*k;
        vec4 mv = viewMatrix*vec4(c, 1.); gl_Position = projectionMatrix*mv; float z = (.014+.028*iR.w*iR.w)*uH/max(.3, -mv.z)*sqrt(k); gl_PointSize = clamp(z*2.2, 1.6, 22.);
        vA = smoothstep(0., .08, u)*pow(1.-u, .8)*(.5+.5*sin(uT*(9.+14.*iR.y)+a))*min(1., z*1.3); vC = mix(vec3(1.7, .95, .35), vec3(1.2, .22, .03), u); }`,
    fragmentShader: `varying float vA; varying vec3 vC; void main(){ float r = length(gl_PointCoord-.5)*2.; gl_FragColor = vec4(vC*vA*(exp(-r*r*7.)+.35*exp(-r*r*2.))*step(r, 1.), 1.); }` });
  const ob = nB && new THREE.Points(gb, mb); if (nB) { ob.frustumCulled = false; ob.renderOrder = 6; ob.userData.dyn = true; ob.raycast = () => {}; ob.onBeforeRender = (r, s, cam) => { BR_U.vp.value = r.getDrawingBufferSize(BR_foyers.v || (BR_foyers.v = new THREE.Vector2())).y * cam.projectionMatrix.elements[5] * .5; }; scene.add(ob); }
  const etat = new Float32Array(N * 4).fill(NaN); let n = 0;
  const S1 = { N, poser: (i, x, y, z, k) => { const e = i * 4; if (i >= N || (etat[e] === x && etat[e + 1] === y && etat[e + 2] === z && etat[e + 3] === k)) return; etat[e] = x; etat[e + 1] = y; etat[e + 2] = z; etat[e + 3] = k;
      const met = (a, m) => { for (let j = i * m; j < (i + 1) * m; j++) a.setXYZW(j, x, y, z, k); a.needsUpdate = true; }; met(F.A.iP, nF); if (nS) met(S.A.iP, nS); if (nB) met(B.iP, nB); },
    allumer: (x, y, z, k = 1) => { const i = n++ % N; S1.poser(i, x, y, z, k); return i; }, get n() { return n; }, lire: i => [etat[i * 4], etat[i * 4 + 1], etat[i * 4 + 2]], objets: [of, os, ob].filter(Boolean), fin: () => { for (const q of S1.objets) { scene.remove(q); q.geometry.dispose(); q.material.dispose(); } } };
  return S1; }

/* ——— les explosions : N coups possibles ; .tir(x, y, z, taille, {dx, dy, dz}) ——— */
function BR_explosions(scene, N, o = {}) { const leger = BR_LEGER(), nP = o.bouffees ?? (leger ? 9 : 20), nE = o.etincelles ?? (leger ? 24 : 80), vie = o.vie ?? 6;
  const P = BR_quads(N * nP, [["iC", 4], ["iD", 4], ["iR", 4]]), E = BR_quads(N * nE, [["iC", 4], ["iD", 4], ["iR", 4]]), O = BR_quads(N, [["iC", 4], ["iD", 4]]); for (const q of [P, E, O]) for (let i = 3; i < q.A.iC.array.length; i += 4) q.A.iC.array[i] = -1e5;
  const u = { uVie: { value: vie } };
  const mp = BR_mat({ ...BR_PRE, uniforms: u, vertexShader: BR_ECRAN + `uniform float uT, uVie; attribute vec4 iC, iD, iR; varying vec2 vU; varying vec4 vR; varying float vG, vP;
      void main(){ float a = uT-iC.w-iR.w*.16; if (a < 0. || a > uVie) { gl_Position = vec4(2., 2., 2., 1.); return; } float S = iD.w; vec3 c = iC.xyz+iD.xyz*S*(1.-exp(-3.4*a))+vec3(0., 1., 0.)*S*(.55*a*(1.-exp(-a)));
        float s = S*(.25+1.05*(1.-exp(-6.*a))+.22*a)*(.75+.7*iR.y); vec3 v = normalize(cameraPosition-c), d = br_d(c), h = cross(v, d); float t = iR.z*6.28+a*(iR.x-.5)*.9; vec2 q = mat2(cos(t), sin(t), -sin(t), cos(t))*position.xy;
        vU = position.xy*2.; vR = vec4(iR.xyz, d.y*0.+sin(t)); vG = a; vP = smoothstep(.15, 1.3, distance(cameraPosition, c)/max(.8, s*.5)); gl_Position = projectionMatrix*viewMatrix*vec4(c+(d*q.x+h*q.y)*s, 1.); }`,
    fragmentShader: BR_BRUIT + `uniform float uVie; varying vec2 vU; varying vec4 vR; varying float vG, vP;
      void main(){ float r = length(vU); if (r > 1.) discard; float z = sqrt(1.-r*r); vec2 q = vU*(1.35-.35*z)*1.5+vR.xy*29.; vec2 w = vec2(bruit(q*1.3+vG*.5), bruit(q*1.3+9.-vG*.4)); float n = nuee(q+w*1.1+vec2(0., -vG*.35)), cr = abs(n-.5)*2.;
        float d = smoothstep(.98, .42, r+(n-.42)*.85); float T = 1.12-vG*.82-vR.z*.30+(n-.5)*1.5+z*.22; if (d < .004) discard;
        vec3 c = mix(vec3(.012, .011, .010), vec3(.075, .066, .06), n*z)+vec3(.55, .15, .03)*exp(-vG*1.1)*.30*z;
        c = mix(c, vec3(.42, .05, .005), smoothstep(.12, .42, T)); c = mix(c, vec3(.78, .23, .028), smoothstep(.40, .78, T)); c = mix(c, vec3(1.7, 1.0, .34), smoothstep(.95, 1.55, T)); c *= mix(1., .55+.45*cr, smoothstep(.9, .3, T));
        float a = d*(1.-smoothstep(uVie*.45, uVie, vG))*vP; gl_FragColor = vec4(c, 1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        gl_FragColor = vec4(gl_FragColor.rgb*a, a*mix(.92, .86, smoothstep(.4, 1., T))); }` });
  const me = BR_mat({ blending: THREE.AdditiveBlending, vertexShader: `uniform float uT; attribute vec4 iC, iD, iR; varying vec2 vU; varying float vA; varying vec3 vC; uniform float uH;
      vec3 ou(float a){ return iC.xyz+iD.xyz*(1.-exp(-.9*a))/.9+vec3(0., -4.2*a*a, 0.); }
      void main(){ float a = uT-iC.w, vi = .7+1.9*iR.x; if (a < 0. || a > vi) { gl_Position = vec4(2., 2., 2., 1.); return; } vec4 A = projectionMatrix*viewMatrix*vec4(ou(a), 1.), B = projectionMatrix*viewMatrix*vec4(ou(max(0., a-.045)), 1.);
        if (A.w < .2 || B.w < .2) { gl_Position = vec4(2., 2., 2., 1.); return; } vec2 e = vec2(projectionMatrix[1][1]/projectionMatrix[0][0], 1.), d = (A.xy/A.w-B.xy/B.w)*e; float L = length(d); d = L > 1e-5 ? d/L : vec2(0., 1.); vec2 p = vec2(-d.y, d.x); float w = max(.0032, iD.w*(.018+.03*iR.y)*projectionMatrix[1][1]/A.w);
        vU = position.xy*2.; float k = position.y+.5; vec4 q = mix(B, A, k); q.xy += (p*position.x*w*2.+d*(k-.5)*w*3.)/e*q.w; gl_Position = q; vA = pow(1.-a/vi, .7)*(.6+.4*sin(uT*40.*iR.z+iR.y*9.)); vC = mix(vec3(2., 1.35, .6), vec3(1.4, .28, .04), a/vi); }`,
    fragmentShader: `varying vec2 vU; varying float vA; varying vec3 vC; void main(){ float a = exp(-vU.x*vU.x*3.5)*smoothstep(1., .55, abs(vU.y))*mix(.25, 1., vU.y*.5+.5); gl_FragColor = vec4(vC*vA*a, 1.); }` });
  const mo = BR_mat({ vertexShader: `uniform float uT; attribute vec4 iC, iD; varying vec2 vU; varying float vG, vF; void main(){ vF = iD.x; float a = uT-iC.w; if (a < 0. || a > 2.6) { gl_Position = vec4(2., 2., 2., 1.); return; } vG = a; vU = position.xy*2.; float R = iD.w*(1.+5.5*(1.-exp(-2.6*a)));
        gl_Position = projectionMatrix*viewMatrix*vec4(iC.xyz+vec3(position.x*2.*R, iD.y, position.y*2.*R), 1.); }`,
    fragmentShader: BR_BRUIT + `varying vec2 vU; varying float vG, vF; void main(){ float r = length(vU), n = nuee(vU*4.+vG*.4), d = smoothstep(.55, .84, r+(n-.5)*.22)*smoothstep(1., .86, r)*(.35+.9*n)*pow(max(0., 1.-vG/2.6), 1.6); vec3 c = mix(vec3(.20, .15, .11), vec3(.8, .28, .06), exp(-vG*3.4)*vF); gl_FragColor = vec4(c, d*.75);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
  const obj = [BR_poser(scene, O.g, mo, 3), BR_poser(scene, P.g, mp, 7), BR_poser(scene, E.g, me, 8)]; let j = 0; const V = new THREE.Vector3(), D = new THREE.Vector3();
  return { objets: obj, tir: (x, y, z, S = 1, q = {}) => { const i = j++ % N, t = BR_U.t.value + (q.retard || 0); D.set(q.dx || 0, q.dy ?? .5, q.dz || 0); const f = q.souffle ?? .9;
      for (let k = i * nP; k < (i + 1) * nP; k++) { V.randomDirection(); V.y = Math.abs(V.y) * .8; V.multiplyScalar(.35 + Math.random() * .75).addScaledVector(D, f * (.2 + Math.random())); P.A.iC.setXYZW(k, x, y, z, t); P.A.iD.setXYZW(k, V.x, V.y, V.z, S); P.A.iR.setXYZW(k, Math.random(), Math.random(), Math.random(), Math.random()); }
      for (let k = i * nE; k < (i + 1) * nE; k++) { V.randomDirection(); V.y = Math.abs(V.y) + .25; V.multiplyScalar(3 + Math.random() * 9).addScaledVector(D, (3 + Math.random() * 9) * f).multiplyScalar(Math.sqrt(S)); E.A.iC.setXYZW(k, x, y, z, t); E.A.iD.setXYZW(k, V.x, V.y, V.z, S); E.A.iR.setXYZW(k, Math.random(), Math.random(), Math.random(), 0); }
      O.A.iC.setXYZW(i, x, y, z, t); O.A.iD.setXYZW(i, 1, q.sol ?? .06, 0, S); for (const q2 of [P, E, O]) for (const n in q2.A) q2.A[n].needsUpdate = true; },
    choc: (x, y, z, S = 1) => { const i = j++ % N; for (let k = i * nP; k < (i + 1) * nP; k++) P.A.iC.setW(k, -1e5); for (let k = i * nE; k < (i + 1) * nE; k++) E.A.iC.setW(k, -1e5); O.A.iC.setXYZW(i, x, y, z, BR_U.t.value); O.A.iD.setXYZW(i, 0, .05, 0, S); for (const q of [P, E, O]) for (const n in q.A) q.A[n].needsUpdate = true; },   /* (un choc au sol : l'anneau de poussière seul) */
    fin: () => { for (const q of obj) { scene.remove(q); q.geometry.dispose(); q.material.dispose(); } } }; }

/* ——— des volutes posées une à une (fumigène, poussière, brume) : .mettre(i, x, y, z, taille, opacité) ——— */
function BR_volutes(scene, N, o = {}) { const Q = BR_quads(N, [["iP", 4], ["iR", 4]]), a0 = Q.A.iR; for (let i = 0; i < N; i++) a0.setXYZW(i, Math.random(), Math.random(), Math.random(), 0);
  const m = BR_mat({ uniforms: { uC: { value: new THREE.Color(o.c ?? 0x8a0f0c) }, uL: { value: new THREE.Color(o.lum ?? 0xff5a3a) }, uOp: { value: 1 } }, vertexShader: BR_ECRAN + `uniform float uT; attribute vec4 iP, iR; varying vec2 vU, vS; varying float vA; void main(){ if (iR.w < .004) { gl_Position = vec4(2., 2., 2., 1.); return; } vec3 c = iP.xyz, v = normalize(cameraPosition-c), d = br_d(c), h = cross(v, d);
        float t = iR.z*6.28+uT*.25*(iR.x-.5); vec2 q = mat2(cos(t), sin(t), -sin(t), cos(t))*position.xy; vU = position.xy*2.; vS = iR.xy*37.; vA = iR.w*smoothstep(.2, 1.5, distance(cameraPosition, c)/max(.7, iP.w*.5)); gl_Position = projectionMatrix*viewMatrix*vec4(c+(d*q.x+h*q.y)*iP.w, 1.); }`,
    fragmentShader: BR_BRUIT + `uniform float uT, uOp; uniform vec3 uC, uL; varying vec2 vU, vS; varying float vA; void main(){ float r = length(vU), z = sqrt(max(0., 1.-r*r)); vec2 q = vU*1.5+vS; float w = bruit(q*1.2+uT*.12), n = nuee(q+w*1.2+vec2(0., -uT*.14)), d = smoothstep(1., .15, r+(n-.45)*1.1)*vA*uOp; if (d < .004) discard;
        gl_FragColor = vec4(mix(uC*.35, uL, pow(n, 2.2)*(.45+.55*z)), d);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` }), ob = BR_poser(scene, Q.g, m, 6);
  return { o: ob, m, mettre: (i, x, y, z, s, a) => { Q.A.iP.setXYZW(i, x, y, z, s); a0.array[i * 4 + 3] = a; Q.A.iP.needsUpdate = a0.needsUpdate = true; }, fin: () => { scene.remove(ob); Q.g.dispose(); m.dispose(); } }; }

/* ——— la matière d'un faisceau (un cône ouvert ; uv.y = 1 à la lampe) : le bord s'évanouit, la poussière et la pluie y passent ——— */
function BR_faisceau(c = 0xfff2d8, op = .35, inv = 0) { const m = BR_mat({ blending: THREE.AdditiveBlending, uniforms: { uC: { value: new THREE.Color(c) }, uOp: { value: op }, uInv: { value: inv } }, vertexShader: `varying vec3 vN, vV, vP; varying vec2 vU; void main(){ vU = uv; vec4 w = modelMatrix*vec4(position, 1.); vP = w.xyz; vN = normalize(mat3(modelMatrix)*normal); vV = cameraPosition-w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: BR_BRUIT + `uniform float uT, uOp, uInv; uniform vec3 uC; varying vec3 vN, vV, vP; varying vec2 vU; void main(){ float l = length(vV), f = pow(abs(dot(normalize(vN), vV/l)), 2.4), n = nuee(vP.xy*.7+vP.zx*.5+vec2(uT*.10, -uT*.25)); gl_FragColor = vec4(uC*uOp*f*(.35+1.1*n)*pow(mix(vU.y, 1.-vU.y, uInv), 1.5)*smoothstep(.4, 3.5, l), 1.);
        #include <tonemapping_fragment>
      }` });
  Object.defineProperty(m, "opacity", { get: () => m.uniforms.uOp.value, set: v => { m.uniforms.uOp.value = v; } }); m.uniforms.uOp.value = op; return m; }   /* (.opacity : comme une matière ordinaire) */

/* ——— (10.522) la lueur des feux : la clarté orange qui danse sur le sol, et le halo dans l'air ; un seul dessin pour tous ——— */
function BR_lueurs(scene, N, o = {}) { const Q = BR_quads(N * 2, [["iP", 4], ["iR", 4]]); for (let i = 0; i < N * 2; i++) Q.A.iR.setXYZW(i, Math.random(), i % 2, 0, 0);
  const m = BR_mat({ blending: THREE.AdditiveBlending, uniforms: { uC: { value: new THREE.Color(o.c ?? 0xff8f34) }, uF: { value: o.force ?? 1 } }, vertexShader: BR_ECRAN + `attribute vec4 iP, iR; varying vec2 vU; varying float vS, vR; uniform float uT;
      void main(){ float k = iP.w; if (k < .002) { gl_Position = vec4(2., 2., 2., 1.); return; } vU = position.xy*2.; vS = iR.y; vR = iR.x; vec3 c = iP.xyz, w;
        if (iR.y > .5) { vec3 d = br_d(c), v = normalize(cameraPosition-c); w = c+vec3(0., .75*k, 0.)+(d*position.x+cross(v, d)*position.y)*3.6*k+v*.25*k; } else { w = vec3(c.x+position.x*7.*k, iR.z+.012, c.z-position.y*7.*k); w += (cameraPosition-w)*.004; }
        gl_Position = projectionMatrix*viewMatrix*vec4(w, 1.); }`,
    fragmentShader: BR_BRUIT + `uniform float uT, uF; uniform vec3 uC; varying vec2 vU; varying float vS, vR; void main(){ float t = uT*7.+vR*50., f = .72+.40*bruit(vec2(t, vR*9.))+.16*bruit(vec2(t*2.7, 3.)); vec2 q = vU; if (vS < .5) q += (vec2(bruit(vU*2.+t*.35), bruit(vU*2.-t*.31))-.5)*.28;
        float d = length(q), a = vS > .5 ? pow(max(0., 1.-d), 2.2)*.26 : pow(max(0., 1.-d), 1.7)*.40; gl_FragColor = vec4(uC*a*f*uF, 1.); }` });
  const ob = BR_poser(scene, Q.g, m, 3); return { o: ob, m, poser: (i, x, y, z, k, sol = y) => { for (const j of [i * 2, i * 2 + 1]) { Q.A.iP.setXYZW(j, x, y, z, k); Q.A.iR.array[j * 4 + 2] = sol; } Q.A.iP.needsUpdate = Q.A.iR.needsUpdate = true; } }; }

/* ——— (10.522) la neige qui tombe : un pavé d'air autour de l'œil, qui se répète ; les flocons tournoient dans les rafales, les plus proches passent flous ; rien sous les toits (sauf : [x0, x1, z0, z1]) ——— */
function BR_neige(scene, N, o = {}) { const g = new THREE.BufferGeometry(), a = new Float32Array(N * 3), b = new Float32Array(N * 3); for (let i = 0; i < N * 3; i++) { a[i] = Math.random(); b[i] = Math.random(); } g.setAttribute("position", new THREE.BufferAttribute(a, 3)); g.setAttribute("iR", new THREE.BufferAttribute(b, 3));
  const m = BR_mat({ uniforms: { uC: { value: new THREE.Color(o.c ?? 0xb8c2d8) }, uOp: { value: o.op ?? .85 }, uB: { value: new THREE.Vector3(...(o.pave || [34, 20, 34])) }, uX: { value: new THREE.Vector4(...(o.sauf || [1, -1, 1, -1])) } }, vertexShader: `uniform float uT, uH; uniform vec3 uB; uniform vec4 uX; attribute vec3 iR; varying float vA, vF;
      void main(){ vec3 p = position*uB; float t = uT, g = .55+.45*sin(t*.23+sin(t*.11)*2.); p.y -= t*(.75+.95*iR.x); p.x += t*.55+sin(t*(.5+iR.y)+iR.z*40.)*(.35+.35*g); p.z += t*.18+cos(t*(.42+iR.z*.8)+iR.x*40.)*(.3+.3*g);
        vec3 c0 = cameraPosition-vec3(uB.x, uB.y*.45, uB.z)*.5; c0.y = max(-.5, c0.y); vec3 w = mod(p-c0, uB)+c0; vec4 q = viewMatrix*vec4(w, 1.); float d = -q.z; vec3 e = abs(w-c0-uB*.5)/(uB*.5);
        if (d < .15 || w.y < 0. || (w.x > uX.x && w.x < uX.y && w.z > uX.z && w.z < uX.w && w.y < 6.) || (cameraPosition.x > uX.x && cameraPosition.x < uX.y && cameraPosition.z > uX.z && cameraPosition.z < uX.w && d < 9.)) { gl_Position = vec4(2., 2., 2., 1.); gl_PointSize = 0.; return; }
        gl_Position = projectionMatrix*q; float s = (.022+.040*iR.y*iR.y)*uH*2./d; vF = smoothstep(14., 40., s); gl_PointSize = clamp(s, 1.6, 46.); vA = smoothstep(1., .72, max(e.x, e.z))*mix(1., .20, vF)*min(1., s/1.6)*smoothstep(.15, .6, d); }`,
    fragmentShader: `uniform vec3 uC; uniform float uOp; varying float vA, vF; void main(){ float r = length(gl_PointCoord-.5)*2., a = mix(exp(-r*r*3.2), smoothstep(1., .55, r), vF)*step(r, 1.)*vA*uOp; if (a < .01) discard; gl_FragColor = vec4(uC, a); #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`.replace("a); #include", "a);\n        #include") });
  const ob = new THREE.Points(g, m); ob.frustumCulled = false; ob.renderOrder = 7; ob.userData.dyn = true; ob.raycast = () => {}; ob.onBeforeRender = (r, s, cam) => { BR_U.vp.value = r.getDrawingBufferSize(BR_foyers.v || (BR_foyers.v = new THREE.Vector2())).y * cam.projectionMatrix.elements[5] * .5; }; scene.add(ob); return { o: ob, m }; }

/* ——— (10.523) l'électricité : des segments de foudre, un cœur blanc et son halo ; les raccords ne s'additionnent pas (on garde le plus clair) ; un seul dessin ——— */
function BR_eclairs(parent, N, o = {}) { const Q = BR_quads(N, [["iA", 4], ["iB", 4]]); let n = 0;
  const m = BR_mat({ blending: THREE.CustomBlending, blendEquation: THREE.MaxEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, uniforms: { uC: { value: new THREE.Color(o.c ?? 0x3f9dff) }, uOp: { value: 1 } }, vertexShader: `attribute vec4 iA, iB; varying vec2 vQ; varying float vL, vW, vI; void main(){ if (iB.w < .01) { gl_Position = vec4(2., 2., 2., 1.); return; } vec4 a = modelViewMatrix*vec4(iA.xyz, 1.), b = modelViewMatrix*vec4(iB.xyz, 1.); vec3 u = b.xyz-a.xyz; float l = max(length(u), 1e-4); u /= l; vec3 h = cross(u, normalize(a.xyz)); h = length(h) < 1e-3 ? vec3(1., 0., 0.) : normalize(h);
        float w = iA.w*9.; vL = l; vW = iA.w; vI = iB.w; vQ = vec2(position.x*(l+2.*w)+l*.5, position.y*2.*w); gl_Position = projectionMatrix*vec4(a.xyz+u*vQ.x+h*vQ.y, 1.); }`,
    fragmentShader: `uniform vec3 uC; uniform float uOp; varying vec2 vQ; varying float vL, vW, vI; void main(){ float d = length(vec2(vQ.x-clamp(vQ.x, 0., vL), vQ.y))/vW, c = smoothstep(1.5, .5, d), g = pow(max(0., 1.-d/9.), 2.6); gl_FragColor = vec4((vec3(1.)*c+uC*g*.85)*vI*uOp, 1.); }` });
  const ob = BR_poser(parent, Q.g, m, 6); ob.userData.dyn = true;
  const seg = (a, b, w, k) => { if (n >= N) return; Q.A.iA.setXYZW(n, a.x, a.y, a.z, w); Q.A.iB.setXYZW(n, b.x, b.y, b.z, k); n++; };
  return { o: ob, m, vider: () => { n = 0; }, seg,
    trait: (pts, w, k, ec, div = 2) => { let l = pts.map(q => q.clone()); for (let d = 0, e = ec; d < div; d++, e *= .52) { const t = [l[0]]; for (let i = 1; i < l.length; i++) { const c = l[i - 1].clone().lerp(l[i], .5); c.x += (Math.random() - .5) * e; c.y += (Math.random() - .5) * e; c.z += (Math.random() - .5) * e; t.push(c, l[i]); } l = t; } for (let i = 1; i < l.length; i++) seg(l[i - 1], l[i], w, k); return l; },
    finir: () => { for (let i = n; i < N; i++) { if (!Q.A.iB.array[i * 4 + 3]) break; Q.A.iB.array[i * 4 + 3] = 0; } Q.A.iA.needsUpdate = Q.A.iB.needsUpdate = true; }, fin: () => { ob.parent && ob.parent.remove(ob); Q.g.dispose(); m.dispose(); } }; }

/* ——— (10.522) les petites ampoules : le même nuage de points, mais chaque lumière a son cœur blanc, son halo et son propre scintillement ——— */
const BR_scintiller = (m, vif = .35) => { m.onBeforeCompile = s => { s.uniforms.uTB = BR_U.t; s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nuniform float uTB; varying float vSc;").replace("#include <begin_vertex>", `#include <begin_vertex>\n{ float h = fract(sin(dot(position, vec3(12.9898, 78.233, 37.719)))*43758.5453); vSc = 1.-${vif.toFixed(2)}+${vif.toFixed(2)}*sin(uTB*(1.6+3.4*h)+h*40.); }`);
    s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying float vSc;").replace("#include <map_particle_fragment>", "{ vec2 q = gl_PointCoord-.5; float r = length(q)*2.; float h = exp(-r*r*3.4)*.62, c = exp(-r*r*34.); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(1.), c*.8)*(h+c*1.4)*vSc*smoothstep(1., .7, r); }"); }; m.customProgramCacheKey = () => "scint" + vif; m.needsUpdate = true; return m; };

({ eclairs: BR_eclairs, lueurs: BR_lueurs, neige: BR_neige, scintiller: BR_scintiller, tic: BR_tic, U: BR_U, foyers: BR_foyers, explosions: BR_explosions, volutes: BR_volutes, faisceau: BR_faisceau, leger: BR_LEGER });
