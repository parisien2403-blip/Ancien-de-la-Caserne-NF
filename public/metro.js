/* (10.489) le métro de Paris en 1990 : une vraie station, son tunnel et la rame MF 67, tout sculpté dans outils/decors/metro.py ; sept plans, de quai à quai.
   La rame roule vraiment d'une station à l'autre (axe x) ; la lumière de la station glisse sur elle, les lampes du tunnel balaient la voiture, les phares éclairent la voûte. */
const mtB = "paris/metro", mtZC = -1.45, mtYC = 1.10, mtRA = 6.95, mtRB = 4.15, mtDC = 14.75;   // (la forme de la voûte : la même que dans metro.py)
const mtVO = (x, y, e = 0) => { const s = (y - mtYC) / mtRB, c = Math.sqrt(1 - s * s), nx = c / mtRA, ny = s / mtRB, l = Math.hypot(nx, ny); return [x, y - ny / l * e, mtZC + mtRA * c - nx / l * e]; };
const mtBRUIT = `float mh(vec2 p){ p = fract(p*vec2(123.34, 456.21)); p += dot(p, p+45.32); return fract(p.x*p.y); } float mb(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(mh(i), mh(i+vec2(1,0)), f.x), mix(mh(i+vec2(0,1)), mh(i+vec2(1,1)), f.x), f.y); }`;
const mtVS = `attribute vec4 cJ, cL, aT; uniform vec3 uO; varying vec2 vU; varying vec4 vC, vT; varying vec3 vL, vJ, vN, vP, vQ, vK;
void main(){ vU = uv; vC = vec4(color.rgb*color.rgb, color.a*255.); vL = cL.rgb; vJ = cJ.rgb; vT = aT; mat4 w = modelMatrix*instanceMatrix; vec4 q = instanceMatrix*vec4(position, 1.); vQ = q.xyz; vP = (modelMatrix*q).xyz-uO; vN = mat3(w)*normal; vK = cameraPosition-uO; gl_Position = projectionMatrix*viewMatrix*(modelMatrix*q); }`;
/* les lumières qui bougent, écrites une fois pour tout le monde : uSt = les deux stations (début, fin), uTr = notre rame (avant, arrière, clignotement), uT2 = la rame d'en face */
const mtLUM = `uniform vec4 uSt; uniform vec4 uTr, uT2; uniform float uT;
float gare(float x){ return max(smoothstep(uSt.x-5., uSt.x+3., x)*smoothstep(uSt.y+5., uSt.y-3., x), smoothstep(uSt.z-5., uSt.z+3., x)*smoothstep(uSt.w+5., uSt.w-3., x)); }
vec3 lampes(vec3 p, vec3 n){ float g = 1.-gare(p.x); vec3 d = vec3(floor(p.x/8.+.5)*8.-p.x, 1.95-p.y, 1.62-p.z); float r = length(d); return vec3(1., .70, .38)*max(0., dot(n, d/r))*g*5.5/(1.2+r*r); }
vec3 vitres(vec3 p, vec3 n){ vec3 s = vec3(0.); for (int i = 0; i < 2; i++) { vec4 T = i == 0 ? uTr : uT2; float zc = i == 0 ? 0. : -2.9; if (T.w < .5) continue; float x = p.x, in_ = smoothstep(T.y-1., T.y+1., x)*smoothstep(T.x+1., T.x-1., x); float m = mod(x-T.y, 3.6)/3.6, f = .62+.38*smoothstep(.02, .10, abs(m-.5)*2.-.14); float dz = abs(p.z-zc)-1.2; vec3 d = normalize(vec3(0., 1.35-p.y, zc-p.z)); s += vec3(1., .88, .66)*in_*f*T.z*max(0., dot(n, d))*.95/(1.+dz*dz*1.4)*smoothstep(-1.2, .9, p.y+dz*.9)*smoothstep(3.6, 1.8, p.y-dz*.5); }
  vec3 d = vec3(uTr.x+.2, -.65, 0.)-p; float r = length(d); d /= r; if (uTr.w > .5 && p.x > uTr.x) s += vec3(1., .86, .60)*max(0., dot(n, d))*max(0., -d.x)*max(0., -d.x)*(26./(3.+r*r*.32))*(1.-.75*gare(p.x)); return s; }
vec3 bandeaux(vec3 P, vec3 R, float f){ vec3 e = mix(vec3(.13, .11, .09), vec3(.60, .55, .46), smoothstep(-.5, .5, R.y)); if (R.y > .02) { float t = (3.55-P.y)/R.y; if (t > 0.) { vec2 h = (P+R*t).xz; float d = abs(abs(h.y+1.45)-5.02), m = smoothstep(.02, .06, abs(fract(h.x/1.5)-.5)*1.5-.0*f); e += vec3(5.2, 4.7, 3.9)*smoothstep(.10+f*1.1, .02, d)*(1.-f*.72)*mix(m, 1., f)*exp(-t*.05); } } return e; }
vec3 tubes(vec3 P, vec3 R, float f){ vec3 e = mix(vec3(.10, .085, .07), vec3(.62, .55, .42), smoothstep(-.4, .5, R.y)); if (R.y > .02) { float t = (2.07-P.y)/R.y, z = P.z+R.z*t; if (t > 0.) e += vec3(5.2, 4.6, 3.6)*smoothstep(.09+f*.5, .01, abs(abs(z)-.5))*(1.-f*.7)*exp(-t*.10); } return e; }`;
const mtFS = `uniform sampler2D tC, tN; uniform float enc, uNe; uniform vec3 uO; varying vec2 vU; varying vec4 vC, vT; varying vec3 vL, vJ, vN, vP, vQ, vK; ${mtBRUIT} ${mtLUM}
void main(){ vec3 V = normalize(vK-vP), N = normalize(vN); if (dot(N, V) < 0.) N = -N; float k = floor(vC.a+.5), D = length(vK-vP), rl = 0.; vec3 b = vC.rgb; vec2 uw = vU;
#ifdef AFFICHE
  float ia = floor(vT.w+.5); uw += vec2(mod(ia, 2.)*.5, (2.-floor(ia/2.))/3.);
#endif
#ifdef CARTE
  b *= texture2D(tC, uw).rgb;
#endif
#ifdef RELIEF
  { vec3 n = texture2D(tN, uw).xyz*2.-1.; vec3 p1 = dFdx(vP), p2 = dFdy(vP); vec2 u1 = dFdx(vU), u2 = dFdy(vU); vec3 q1 = cross(p2, N), q2 = cross(N, p1), T = q1*u1.x+q2*u2.x, B = q1*u1.y+q2*u2.y; float iv = inversesqrt(max(max(dot(T, T), dot(B, B)), 1e-14)); vec3 M = normalize(T*iv*n.x+B*iv*n.y+N*n.z); rl = dot(M-N, vec3(-.35, .85, -.35)); N = normalize(mix(N, M, (k == 8. ? .22 : .85)*(1.-.8*smoothstep(4., 22., D)))); }
#endif
  if (k == 5. || k == 6.) b *= vT.rgb;
  vec3 L = vL*vL*enc, lu; float g = gare(vP.x);
#ifdef RAME
  float a = vT.w < .5 ? uNe : 1.; vec3 J = vJ*vJ*enc; lu = L*a+J*g+lampes(vP, N)*.75; float oc = clamp(dot(L*a+J*g, vec3(.6)), 0., 1.);
#else
  lu = L+vitres(vP, N)
#ifdef TUNNEL
  +vec3(.030, .026, .024)
#endif
  ; float oc = clamp(dot(L, vec3(.6)), 0., 1.);
#endif
  lu = pow(lu+vec3(.012, .011, .010), vec3(1.12))*vec3(1.05, 1., .92);
  float nv = max(dot(N, V), 0.), fr = pow(1.-nv, 5.); vec3 R = reflect(-V, N), c = b*lu*(1.+rl*.55);
#ifdef RAME
  bool ded = abs(vQ.z) < 1.165 && abs(mod(vQ.x+7.375, 14.75)-7.375) < 7.17 && vQ.y > -.01; 
  #define ENV(r, f) (ded ? tubes(vec3(vP.x, vP.y, vQ.z), r, f)*a : bandeaux(vP, r, f)*(.06+.94*g)+lampes(vP, r)*.35)
#else
  #ifdef TUNNEL
  #define ENV(r, f) (lampes(vP, r)*1.2+vitres(vP, r)*1.5)
  #else
  #define ENV(r, f) (bandeaux(vP, r, f)+vitres(vP, r)*.6)
  #endif
#endif
  if (k == 1. || k == 5. || k == 6.) c += ENV(R, .16)*(.030+.62*fr)*(.25+.75*oc);
  else if (k == 8.) { float q = mb(vP.xz*vec2(1.3, 2.1))*.6+mb(vP.xz*7.)*.4; c += ENV(normalize(R+vec3(q-.5, 0., .5-q)*.05), .22+.4*q)*(.022+.72*fr)*(1.15-.8*q)*(.25+.75*oc); }
  else if (k == 2.) { float s = pow(1.-nv, 2.2); c = c*(.75+.25*nv)+(b*1.4+vec3(.02))*lu*s*.7; }
  else if (k == 3.) { vec3 t = b/max(b.r, .05); c = c*.25+t*(ENV(R, .10)*.62+ENV(R, .7)*.40)*(.20+.9*min(1., oc*1.5)); }
  else if (k == 7.) c += ENV(R, .5)*(.02+.22*fr)*(.3+.7*oc);
  else if (k == 4.) { float a4 = 1.;
#ifdef RAME
    a4 = vT.w < .5 ? uNe : 1.;
#endif
    c = b*(.25+2.6*a4)*(.7+.5*nv); }
  else if (k == 9.) c = vec3(5., 4.3, 3.)*(.4+nv*nv); else if (k == 10.) c = vec3(2.6, .10, .03)*(.5+nv); else if (k == 11.) c = vec3(.12, 2.6, .70)*(.5+nv);
  c = mix(c, vec3(.36, .33, .28)*g*.55, (1.-exp(-D*.0065))*(.25+.75*g)); gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;
/* les vitres : presque rien, un reflet de néon qui file, un peu de poussière au soleil des lampes */
const mtVV = `attribute vec4 aT; uniform vec3 uO; varying vec2 vU; varying vec4 vT; varying vec3 vN, vP, vQ, vK; void main(){ vU = uv; vT = aT; vec4 q = instanceMatrix*vec4(position, 1.); vQ = q.xyz; vP = (modelMatrix*q).xyz-uO; vN = mat3(modelMatrix)*mat3(instanceMatrix)*normal; vK = cameraPosition-uO; gl_Position = projectionMatrix*viewMatrix*modelMatrix*q; }`;
const mtFV = `uniform float uNe; varying vec2 vU; varying vec4 vT; varying vec3 vN, vP, vQ, vK; ${mtBRUIT} ${mtLUM}
void main(){ vec3 V = normalize(vK-vP), N = normalize(vN); if (dot(N, V) < 0.) N = -N; float nv = max(dot(N, V), 0.), fr = .045+.80*pow(1.-nv, 5.), g = gare(vP.x), a = vT.w < .5 ? uNe : 1.; vec3 R = reflect(-V, N); bool ded = abs(vK.z-(vP.z-vQ.z)) < 1.15 && abs(vK.y-1.05) < 1.1;
  vec3 e = ded ? tubes(vec3(vP.x, vP.y, vQ.z), R, .05)*a : bandeaux(vP, R, .05)*g+lampes(vP, R)*.6; float s = mb(vU*vec2(9., 3.))*mb(vU*vec2(31., 47.)+3.); vec3 c = e*fr*1.15+(lampes(vP, N)*.10+vec3(.05, .047, .04)*(g+a*.35))*s;
  gl_FragColor = vec4(c, .10+.55*fr);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;
/* les halos : une lueur ronde qui regarde la caméra */
const mtHalos = (U, L) => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.setAttribute("aP", new THREE.InstancedBufferAttribute(new Float32Array(L.flatMap(q => [q[0], q[1], q[2], q[3]])), 4)); g.setAttribute("aC", new THREE.InstancedBufferAttribute(new Float32Array(L.flatMap(q => q[4])), 3)); g.instanceCount = L.length;
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uK: { value: 1 } }, vertexShader: `attribute vec4 aP; attribute vec3 aC; varying vec2 vU; varying vec3 vC; void main(){ vU = position.xy; vC = aC; vec4 p = modelViewMatrix*vec4(aP.xyz, 1.); p.xyz *= 1.-.25/max(1., length(p.xyz)); p.xy += position.xy*aP.w; gl_Position = projectionMatrix*p; }`,
    fragmentShader: `uniform float uK; varying vec2 vU; varying vec3 vC; void main(){ float r = length(vU); if (r > 1.) discard; float h = exp(-r*r*5.5)*.5+exp(-r*r*60.)*1.2+exp(-abs(vU.y)*42.)*exp(-abs(vU.x)*3.6)*.28; gl_FragColor = vec4(vC*h*uK*(1.-r), 1.);
#include <colorspace_fragment>
}` })); m.frustumCulled = false; m.renderOrder = 7; return m; };
/* les stations des lignes en 1990 : quand Grands Boulevards s'appelait encore Rue Montmartre, et que la ligne 1 finissait au Pont de Neuilly */
const mtLIGNES = { pigalle: ["2", "#0b56a8", "PORTE DAUPHINE", ["La Chapelle", "Barbès", "Anvers", "Pigalle", "Blanche", "Place de Clichy", "Rome", "Villiers", "Monceau"], 4], quartier: ["7", "#f3a4ba", "MAIRIE D'IVRY", ["Stalingrad", "Louis Blanc", "Château-Landon", "Gare de l'Est", "Poissonnière", "Cadet", "Le Peletier", "Chaussée d'Antin", "Opéra"], 4], rex: ["8", "#c9a3d6", "BALARD", ["République", "Strasbourg-St-Denis", "Bonne Nouvelle", "Rue Montmartre", "Richelieu-Drouot", "Opéra", "Madeleine", "Concorde", "Invalides"], 2], tertre: ["12", "#1d8a4c", "MAIRIE D'ISSY", ["Pte de la Chapelle", "Marx Dormoy", "Marcadet", "Jules Joffrin", "Lamarck", "Abbesses", "Pigalle", "Saint-Georges", "Trinité"], 5], notredame: ["4", "#a3176d", "PORTE D'ORLÉANS", ["Château d'Eau", "Réaumur", "Étienne Marcel", "Les Halles", "Châtelet", "Cité", "Saint-Michel", "Odéon", "St-Germain"], 6], champs: ["1", "#f2b81c", "PONT DE NEUILLY", ["Châtelet", "Louvre", "Palais Royal", "Tuileries", "Concorde", "Clemenceau", "F. D. Roosevelt", "George V", "Étoile"], 8], vosges: ["1", "#f2b81c", "CH. DE VINCENNES", ["Tuileries", "Palais Royal", "Louvre", "Châtelet", "Hôtel de Ville", "Saint-Paul", "Bastille", "Gare de Lyon", "Nation"], 5] };
const mtCOUL = { pigalle: "#b81a26", quartier: "#c8782a", rex: "#d8501c", tertre: "#e09a14", notredame: "#1f5fa8", champs: "#c2272d", vosges: "#2f8a4e" };   // (la couleur des sièges et des bandeaux, station par station)
const mtToile = (w, h, f) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const mtPlaque = (nom) => mtToile(1024, 384, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#1b469e"); g.addColorStop(1, "#12337c"); c.fillStyle = "#f4f2ea"; c.fillRect(0, 0, w, h); c.fillStyle = g; c.fillRect(20, 20, w - 40, h - 40); c.strokeStyle = "#f4f2ea"; c.lineWidth = 5; c.strokeRect(34, 34, w - 68, h - 68); c.fillStyle = "#fbfaf4"; c.textAlign = "center"; c.textBaseline = "middle"; const L = nom.toUpperCase().split(/\s+[–-]\s+/); if (L.length === 1 && nom.length > 12) L.splice(0, 1, ...(() => { const m = nom.toUpperCase().split(" "), k = Math.ceil(m.length / 2); return [m.slice(0, k).join(" "), m.slice(k).join(" ")]; })()); let s = L.length > 1 ? 120 : 170; const F = () => c.font = `bold ${s}px Arial, Helvetica, sans-serif`; F(); while (Math.max(...L.map(l => c.measureText(l).width)) > w - 130) { s -= 4; F(); } L.forEach((l, i) => c.fillText(l, w / 2, h / 2 + 6 + (i - (L.length - 1) / 2) * s * 1.12)); });
const mtPlan = (k) => { const [n, col, , st, ici] = mtLIGNES[k] || mtLIGNES.rex; return mtToile(1024, 108, (c, w, h) => { c.fillStyle = "#fbf9f2"; c.fillRect(0, 0, w, h); c.fillStyle = col; c.beginPath(); c.arc(40, 62, 27, 0, 7); c.fill(); c.fillStyle = "#fff"; c.font = "bold 32px Arial"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText(n, 40, 64); c.fillStyle = col; c.fillRect(82, 74, w - 100, 11); c.font = "bold 17px Arial"; st.forEach((s, i) => { const x = 128 + i * (w - 196) / (st.length - 1); c.beginPath(); c.arc(x, 79.5, i === ici ? 13 : 9, 0, 7); c.fillStyle = i === ici ? "#c81c24" : "#fff"; c.fill(); c.lineWidth = 4; c.strokeStyle = "#1a1a1a"; c.stroke(); c.fillStyle = i === ici ? "#c81c24" : "#1a1a1a"; c.fillText(s, Math.max(100, Math.min(w - 70, x)), i % 2 ? 48 : 22); }); }); };
const mtS2 = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

async function mtPreparer() { const S = MD.sculpte || await chargerMonde("sculpte"), F = await chargerMonde("feerie"); const lg = PETIT || MOBILE || GPU_MODESTE; await Promise.all([S.charger(mtB), ...["passantef", "passanteg", "passantm", "passantv"].slice(0, lg ? 2 : 4).flatMap(n => [S.charger("perso/" + n + "-f").catch(() => {}), S.charger("perso/" + n).catch(() => {})])]); return { S, F, lg }; }

function mtFilm(dep, arr, { S, F, lg }, noir) {
  const scene = M.scene, p = M.gens.get(M.moiNum), cam = M.camera, V3 = (x, y, z) => new THREE.Vector3(x, y, z), O = V3(0, -400, 0), G = new THREE.Group(); G.position.copy(O); scene.add(G); M.sousTerre = true;   /* (10.572 : le quartier, là-haut, ne se construit plus autour de la rame qui avance : c'est ce qui faisait saccader le trajet) */
  // ---------- sous terre : tout le reste se cache, avec ses lampes ; on allume les nôtres (derrière le noir : rien ne se recalcule pendant le film)
  const caches = []; for (const o of scene.children) if (o !== G && o !== p.g && o.visible) { o.visible = false; caches.push(o); }
  const br = scene.fog && { c: scene.fog.color.getHex(), n: scene.fog.near, f: scene.fog.far, d: scene.fog.density }, fond = scene.background, env = scene.environment; if (br) { scene.fog.color.setHex(0x070605); if (br.n != null) { scene.fog.near = 60; scene.fog.far = 400; } if (br.d != null) scene.fog.density = 1e-4; } scene.background = new THREE.Color(0x030303);
  const hemi = new THREE.HemisphereLight(0xfff3dc, 0x7a6a58, 1.55), dir = new THREE.DirectionalLight(0xfff0d8, 1.5), dir2 = new THREE.DirectionalLight(0xffe2bc, .7); dir.position.set(-2, 6, 3); dir2.position.set(3, 3, -4); G.add(hemi, dir, dir.target, dir2, dir2.target);
  const D = 210, V = 18, A = 3.6, TD = 6, ta = V / A, sa = .5 * A * ta * ta, tc = (D - 2 * sa) / V, TA = TD + 2 * ta + tc;   // (3,6 m/s² au départ, 18 m/s dans le tunnel, et l'on s'arrête pile au quai)
  const pos = t => { const u = t - TD; return u <= 0 ? 0 : u < ta ? .5 * A * u * u : u < ta + tc ? sa + V * (u - ta) : u < 2 * ta + tc ? D - .5 * A * (2 * ta + tc - u) ** 2 : D; }, vit = t => { const u = t - TD; return u <= 0 || u >= 2 * ta + tc ? 0 : u < ta ? A * u : u < ta + tc ? V : A * (2 * ta + tc - u); };
  const NM = lg ? 5 : 7, LS = NM * 12, cS = [-mtDC, D - mtDC], U = { uT: { value: 0 }, uO: { value: O }, uSt: { value: new THREE.Vector4(cS[0] - LS / 2, cS[0] + LS / 2, cS[1] - LS / 2, cS[1] + LS / 2) }, uTr: { value: new THREE.Vector4(0, 0, 1, 1) }, uT2: { value: new THREE.Vector4(0, 0, 1, 0) }, uNe: { value: 1 } };
  const jeter = []; const mats = (nom, def) => { const P = S.morceaux(mtB)[nom]; return [P.g, P.tex.map(t => { const T = S.tex(t) || [], m = new THREE.ShaderMaterial({ defines: { ...def, ...(T[0] && { CARTE: 1 }), ...(T[1] && { RELIEF: 1 }), ...(t === "affmetro" && { AFFICHE: 1 }) }, uniforms: { ...U, enc: { value: P.enc }, tC: { value: T[0] || null }, tN: { value: T[1] || null } }, vertexColors: true, side: THREE.DoubleSide, vertexShader: mtVS, fragmentShader: mtFS }); jeter.push(m); return m; })]; };
  const rep = (g0, m, L, par) => { const g = g0.clone(); jeter.push(g); g.setAttribute("aT", new THREE.InstancedBufferAttribute(new Float32Array(L.flatMap(q => q.t || [1, 1, 1, 0])), 4)); const o = new THREE.InstancedMesh(g, m, L.length); L.forEach((q, i) => o.setMatrixAt(i, q.m)); o.frustumCulled = false; par.add(o); return o; };
  const place = (x, tourne) => { const m = new THREE.Matrix4().makeTranslation(x, 0, 0); if (tourne) m.multiply(new THREE.Matrix4().makeTranslation(0, 0, 2 * mtZC)).multiply(new THREE.Matrix4().makeRotationY(Math.PI)); return m; };   // (l'autre quai : le même, tourné autour de la voie)
  // ---------- les deux stations
  const mQ = mats("quai"), mSo = mats("sortie"), mA = mats("affiche"), mP = mats("pignon"), mTu = mats("tunnel", { TUNNEL: 1 }), couleur = k => { const c = new THREE.Color(mtCOUL[k] || "#d8501c"); return [c.r, c.g, c.b]; };
  const gPl = (() => { const Q = [], uv = [], I = [], n = 6; for (let j = 0; j <= n; j++) for (let i = 0; i <= 1; i++) { Q.push(...mtVO((i ? -1 : 1) * .78, 2.035 + .57 * j / n, .066)); uv.push(i, j / n); } for (let j = 0; j < n; j++) { const a = j * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(Q, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(I); return g; })();
  const stations = [dep, arr].map((st, s) => { const g = new THREE.Group(); G.add(g); const c = [...couleur(st.lieu), 0], q = [], so = [], af = [], pl = []; for (let i = 0; i < NM; i++) for (const r of [0, 1]) { const x = cS[s] + (i - (NM - 1) / 2) * 12, sort = r ? i === 1 : i === NM - 2; (sort ? so : q).push({ m: place(x, r), t: c }); pl.push({ m: place(x, r) }); for (const e of [0, 1]) if (!sort || e) af.push({ m: place(x + (r ? 6 : -6) * e, r), t: [1, 1, 1, (i * 2 + e + r * 3 + s * 2) % 6] }); }
    rep(mQ[0], mQ[1], q, g); rep(mSo[0], mSo[1], so, g); rep(mA[0], mA[1], af, g); rep(mP[0], mP[1], [{ m: place(cS[s] - LS / 2, 0) }, { m: place(cS[s] + LS / 2, 1) }], g);
    const tx = mtPlaque(st.nom), mp = new THREE.MeshBasicMaterial({ map: tx, side: THREE.DoubleSide, color: 0xd2cec4, fog: false }); jeter.push(tx, mp); rep(gPl, mp, pl, g); return g; });
  // ---------- le tunnel, et la nuit au-delà des deux bouts
  { const L = []; const x0 = cS[0] + LS / 2, x1 = cS[1] - LS / 2; for (let x = Math.floor(x0 / 8) * 8 + 8; x < x1 + 4; x += 8) L.push({ m: place(x - 0, 0) }); for (let i = 1; i < 5; i++) L.push({ m: place(Math.ceil((cS[1] + LS / 2) / 8) * 8 + i * 8 - 4, 0) }, { m: place(Math.floor((cS[0] - LS / 2) / 8) * 8 - i * 8 + 4, 0) }); L.push({ m: place(x0 + 4, 0) }, { m: place(x1 - 4, 0) }, { m: place(cS[1] + LS / 2 + 4, 0) }, { m: place(cS[0] - LS / 2 - 4, 0) }); rep(mTu[0], mTu[1], L, G); }
  // ---------- les deux rames : cinq voitures bleues, et la première classe, jaune, au milieu ; la nôtre est la quatrième
  const mV = mats("voiture", { RAME: 1 }), mB = mats("battant", { RAME: 1 }), mT = mats("tete", { RAME: 1 }), bleu = new THREE.Color("#1c4fa0").toArray(), jaune = new THREE.Color("#e8b41a").toArray(), CX = lg ? [-1, 0, 1] : [-3, -2, -1, 0, 1], cP = lg ? -1 : -1, PX = [-5.4, -1.8, 1.8, 5.4];
  const mVi = new THREE.ShaderMaterial({ uniforms: U, vertexShader: mtVV, fragmentShader: mtFV, transparent: true, depthWrite: false, side: THREE.DoubleSide }), gVi = new THREE.PlaneGeometry(1, 1); jeter.push(mVi, gVi);
  const tGi = mtToile(512, 88, (c, w, h) => { c.fillStyle = "#0f1626"; c.fillRect(0, 0, w, h); c.fillStyle = "#fff6d8"; c.font = "bold 50px Arial"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText((mtLIGNES[arr.lieu] || mtLIGNES.rex)[2], w / 2, h / 2 + 3, w - 30); }), mGi = new THREE.MeshBasicMaterial({ map: tGi, fog: false }), tPl = mtPlan(arr.lieu), mPl = new THREE.MeshBasicMaterial({ map: tPl, color: 0xd8d2c4, fog: false }); jeter.push(tGi, mGi, tPl, mPl);
  const rame = (autre) => { const R = new THREE.Group(), w = autre ? 1 : 0, T = k => [...(k === cP ? jaune : bleu), w], bat = [], vit = [], pl = []; G.add(R); rep(mV[0], mV[1], CX.map(k => ({ m: place(k * mtDC, 0), t: T(k) })), R);
    for (const k of CX) for (const s of [0, 1]) { const S0 = new THREE.Matrix4().makeTranslation(k * mtDC, 0, 0).multiply(new THREE.Matrix4().makeRotationY(s ? Math.PI : 0)), pan = (x, y, z, l, h) => vit.push({ m: S0.clone().multiply(new THREE.Matrix4().compose(V3(x, y, z), new THREE.Quaternion(), V3(l, h, 1))), t: [1, 1, 1, w] }); for (const x of PX) { for (const e of [1, -1]) bat.push({ S0, x, e, t: T(k) }); pl.push({ m: S0.clone().multiply(new THREE.Matrix4().makeTranslation(x, 2.0, 1.108)).multiply(new THREE.Matrix4().makeRotationY(Math.PI)) }); } for (const c of [-3.6, 0, 3.6]) pan(c, 1.33, 1.17, 1.9, .94); for (const c of [-6.61, 6.61]) pan(c, 1.33, 1.17, .74, .94); }
    const TE = [{ m: place(CX[CX.length - 1] * mtDC, 0), t: [...bleu, w] }, { m: new THREE.Matrix4().makeTranslation(CX[0] * mtDC, 0, 0).multiply(new THREE.Matrix4().makeRotationY(Math.PI)), t: [...bleu, w] }]; rep(mT[0], mT[1], TE, R); rep(new THREE.PlaneGeometry(1.2, .2), mGi, [{ m: new THREE.Matrix4().makeTranslation(CX[CX.length - 1] * mtDC + 7.868, 1.97, 0).multiply(new THREE.Matrix4().makeRotationY(Math.PI / 2)) }], R);
    const B = rep(mB[0], mB[1], bat.map(b => ({ m: new THREE.Matrix4(), t: b.t })), R), iv = vit.length; for (const b of bat) vit.push({ m: new THREE.Matrix4(), t: [1, 1, 1, w] }); const VI = rep(gVi, mVi, vit, R); VI.renderOrder = 5; rep(new THREE.PlaneGeometry(1.2, .127), mPl, pl, R);
    let ou = -1; const m4 = new THREE.Matrix4(), q0 = new THREE.Quaternion(); const portes = (k) => { if (k === ou) return; ou = k; bat.forEach((b, i) => { const o = b.S0.elements[0] > 0 ? k : 0;   /* (seules les portes du quai s'ouvrent) */ const x = b.x + b.e * o * .56; B.setMatrixAt(i, m4.copy(b.S0).multiply(new THREE.Matrix4().compose(V3(x, 0, 1.165 - .004), q0, V3(b.e, 1, 1)))); VI.setMatrixAt(iv + i, m4.copy(b.S0).multiply(new THREE.Matrix4().compose(V3(x + b.e * .31, 1.28, 1.165), q0, V3(.42, .88, 1)))); }); B.instanceMatrix.needsUpdate = VI.instanceMatrix.needsUpdate = true; }; portes(0);
    R.userData = { portes, av: CX[CX.length - 1] * mtDC + 8, ar: CX[0] * mtDC - 8 }; return R; };
  const R = rame(false), R2 = rame(true); R2.rotation.y = Math.PI; R2.position.z = 2 * mtZC;
  const hR = mtHalos(U, [[R.userData.av + .05, .34, .80, .95, [1.5, 1.2, .75]], [R.userData.av + .05, .34, -.80, .95, [1.5, 1.2, .75]]]); R.add(hR); hR.position.x = -.12;
  G.add(mtHalos(U, [0, 1].flatMap(s => [[cS[s] - LS / 2 + .32, 2.32, 2.03, .30, [.1, 1.1, .35]], [cS[s] + LS / 2 - .32, 2.32, 2 * mtZC - 2.03, .30, [.1, 1.1, .35]], [cS[s] - LS / 2 + .32, 1.94, 2 * mtZC - 2.03, .30, [1.3, .08, .03]], [cS[s] + LS / 2 - .32, 1.94, 2.03, .30, [1.3, .08, .03]]]).concat(Array.from({ length: Math.floor(D / 8) }, (_, i) => [i * 8, 1.95, 1.52, .55, [.95, .62, .30]]).filter(q => q[0] > cS[0] + LS / 2 && q[0] < cS[1] - LS / 2))));
  // ---------- les gens : debout la main à la barre, assis, et ceux qui attendent sur les quais
  const GENS = [], TE = [{ 3: "#5a2f38", 4: "#23262e" }, { 2: "#8a6a48", 3: "#3d5148", 4: "#4a4038" }, { 3: "#39445c", 4: "#22242c" }, { 2: "#c9c4ba", 3: "#6a5a48", 4: "#2c2a28" }, { 2: "#c79a5a", 3: "#8a3a2c", 4: "#2a3048" }, { 1: "#8d5a3b", 2: "#171210", 3: "#7a6a3c", 4: "#26262a" }], NP = ["passantef", "passantm", "passanteg", "passantv"].filter(n => S.a("perso/" + n));
  const qui = (k, x, z, ry, pose, par) => { if (!NP.length) return null; const g = S.personnage("perso/" + NP[k % NP.length], TE[k % TE.length]); g.position.set(x, pose === "assis" ? .46 - g.userData.hipY + .06 : .005, z); g.rotation.y = ry; g.userData.poser(pose, 0); par.add(g); const q = { g, pose, k, x, z, ry }; GENS.push(q); return q; };
  const H = Math.PI / 2; [[2.88, -.885, H], [4.32, .885, -H], [4.32, -.41, -H], [-2.88, .41, -H]].slice(0, lg ? 3 : 6).forEach(([x, z, r], i) => qui(i, x, z, r, "assis", R));
  [[2.13, -.37, -.76, 1.8, -.03], [-1.60, .36, -2.6, -1.8, .02], [5.05, .30, -1.4, 5.4, 0]].slice(0, lg ? 1 : 3).forEach(([x, z, r, bx, bz], i) => { const q = qui(i + (lg ? 1 : 3), x, z, r, "debout", R); if (q) q.barre = V3(bx, 1.36 + i * .05, bz); });
  [[-6.5, 4.0, -2.6, 0], [7.4, 3.2, -2.9, 0], [-16, 4.3, 2.9, 0], [2.5, -7.0, .3, 0], [-9, -6.6, -.2, 0], [D + 6.4, 4.2, -2.7, 1], [D - 5.4, 3.7, 2.8, 1], [D + 3, -6.9, .2, 1]].slice(0, lg ? 3 : 8).forEach(([x, z, r], i) => qui(i * 5 + 1, x, z, r, "debout", G));
  // ---------- l'air : la poussière dorée des quais, les étincelles bleues du frotteur sur le troisième rail
  const PO = F.poussiere(G, lg ? 120 : 420, { col: [0xffe9c0, 0xfff6e2, 0xffd08a], gravite: -.02, tourbillon: .5 }), ET = F.poussiere(G, lg ? 160 : 700, { col: [0x9fc8ff, 0xffffff, 0x5a92ff, 0xffd9a0], gravite: -6.5, frein: .6, tourbillon: .02 });
  const w = V3(), w2 = V3(), dansR = (x, y, z) => w2.set(R.position.x + x, y + O.y, z).clone(), son = sonMetro(), fp = !!M.premiere; M.premiere = false; M.cacheFP = false; p.cible = null; p.chemin = [];
  let t0 = null, sonne = 0, fini = false, tp = 0, pr = 0, dernier = -1; const n0 = voile("background:#000;opacity:0;transition:opacity .8s");
  const fin = () => { if (fini) return; fini = true; const n = voile("background:#000;opacity:1"); if (son) son.fin(); p.mains = null; if (M) M.sousTerre = false; scene.remove(G); for (const o of caches) o.visible = true; if (br) { scene.fog.color.setHex(br.c); if (br.n != null) { scene.fog.near = br.n; scene.fog.far = br.f; } if (br.d != null) scene.fog.density = br.d; } scene.background = fond; for (const j of jeter) try { j.dispose(); } catch (e) {} PO.fin(); ET.fin(); n0 && n0.remove(); noir && noir.remove(); finCine();
    changerLieu(arr.lieu, arr.arrivee, arr.yaw); if (fp && arr.lieu !== "tertre" && arr.lieu !== "jouffroy") premiere(true); setTimeout(() => { if (n) { n.style.transition = "opacity .8s"; n.style.opacity = "0"; setTimeout(() => n.remove(), 900); } }, 350); };
  /* les plans : [fin, la caméra (t en secondes, u de 0 à 1 dans le plan) → position, regard, focale] ; « r » : l'abscisse de la rame */
  const ea = u => u * u * (3 - 2 * u), mi = (a, b, u) => a + (b - a) * u, PLANS = [
    [3.3, (t, u) => [[mi(-5.6, -2.6, ea(u)), mi(1.75, 1.5, u), mi(4.9, 4.1, ea(u))], [mi(-1, 1.9, ea(u)), mi(1.7, 1.25, u), mi(1.4, .6, u)], 52]],
    [6.0, (t, u, r) => [[r + mi(-.25, .05, u), 1.62, mi(-.62, -.46, u)], [r + mi(1.95, 1.75, u), 1.36, mi(1.1, .7, u)], 62]],
    [9.4, (t, u) => [[25.6, mi(.42, .62, u), 2.35], [mi(17, 21, ea(u)), .72, mi(-.2, -.6, u)], 58]],
    [13.3, (t, u, r) => [[r + mi(.06, -.16, u), mi(1.58, 1.5, u), mi(-.44, -.50, u)], [r + mi(1.70, 1.78, u), mi(1.34, 1.30, u), mi(.02, .20, u)], 66]],
    [14.7, (t, u) => [[133.5, mi(-.10, .05, u), 1.70], [mi(117, 123.5, u), mi(.4, .65, u), mi(-.7, 0, u)], 66]],
    [18.6, (t, u, r) => [[r + R.userData.av + .55, 1.5, 0], [r + R.userData.av + 30, mi(.4, 1.0, u), mi(-.3, -1.0, ea(u))], 64]],
    [99, (t, u) => { const k = Math.min(1, (t - 18.6) / 5.5), s = mtS2(TA + 1.2, TA + 3.4, t); return [[D + mi(6.6, 4.5, ea(k)), mi(1.25, 1.5, k), mi(4.6, 4.3, ea(k))], [D + mi(mi(-1.5, 1.8, ea(k)), .8, s), mi(1.5, 1.2, k), mi(mi(.4, 1.3, k), 2.6, s)], 54]; }]];
  const TF = TA + 3.5, etape = (t, dt) => {
    const s = pos(t), v = vit(t), r = R.position.x = s, tg = v / V; U.uT.value = t; F.tic && F.tic(); R.position.y = Math.abs(Math.sin(t * 6.2)) * .008 * tg; R.rotation.x = Math.sin(t * 4.3) * .005 * tg; U.uTr.value.set(r + R.userData.av, r + R.userData.ar, U.uNe.value, 1);
    U.uNe.value = t > 10.15 && t < 11 ? (Math.sin(t * 61) + Math.sin(t * 97) > .35 ? 1 : .10) : 1;   /* (le trou de courant entre deux sections : les néons sautent, comme dans les vraies rames) */ hemi.intensity = 1.55 * (.35 + .65 * U.uNe.value); dir.intensity = 1.5 * (.25 + .75 * U.uNe.value);
    { const on = t > 10.2 && t < 13.3; R2.visible = on; const x2 = r + 36 * (12.15 - t); R2.position.x = x2; U.uT2.value.set(x2 - R2.userData.ar, x2 - R2.userData.av, 1, on ? 1 : 0); }
    stations[0].visible = t < 9.5; stations[1].visible = t > 13; const ou = t < 4.7 ? 1 - mtS2(3.95, 4.65, t) : mtS2(TA + .35, TA + 1.05, t); R.userData.portes(ou);
    if (t > 3.5 && !sonne) { sonne = 1; if (son) son.sonnerie(); } if (son) son.maj(v * .8, performance.now());
    // nous : on monte, on tient la barre, on redescend de l'autre côté
    const e1 = mtS2(.2, 2.9, t), e2 = mtS2(TA + 1.0, TA + 3.4, t), px = mi(mi(.7, 1.50, mtS2(.0, .75, e1)), .55, mtS2(.45, 1, e2)), pz = mi(mi(3.6, .24, e1), 3.3, e2), y = .01, dx = (px - (p._mx ?? px)) / Math.max(dt, .001), dz = (pz - (p._mz ?? pz)) / Math.max(dt, .001), pas = dt > 0 ? Math.hypot(dx, dz) : 0; p._mx = px; p._mz = pz; const q = p.g; if (q.parent !== scene) scene.add(q); q.position.set((t > 3.3 ? r : 0) + px, y + O.y, pz); q.visible = true; q.userData.loinCache = false; if (!p.av3 && p.corps) p.corps.visible = true;
    const fa = pas > .25 ? Math.atan2(dx, dz) : t > TA + .3 ? mi(-.4, .15, mtS2(TA + .3, TA + 1, t)) : mi(Math.PI, Math.PI + 1.35, mtS2(2.9, 3.6, t)) + (t > TD ? .12 * Math.sin(t * .8) : 0), bar = t > 3.0 && t < TA + .9; p.mains = { serre: .13 * (1 - Math.min(1, pas * 2)), face: fa > Math.PI ? fa - 2 * Math.PI : fa, pas, ...(bar && { D: dansR(1.8, 1.46, .02), ref: q.position.clone() }) };
    if (!p.av3) q.rotation.y = 0; q.traverse(o => { if (o.isMesh) o.frustumCulled = false; });
    for (const Q of GENS) { const loin = Math.abs((Q.g.parent === R ? r : 0) + Q.x - (cam.position.x)) > (Q.g.parent === R ? 14 : 40); Q.g.visible = !loin; if (loin) continue; const P = Q.g.userData; P.poser(Q.pose, t * 1000); P.vivre && P.vivre(t * 1000 + Q.k * 777); if (Q.pose === "assis") { P.parts.tete.rotation.y = Math.sin(t * .6 + Q.k * 2) * .35; P.parts.tete.rotation.x = .06; for (const i of [0, 1]) { const B = P.parts.bras[i]; B.e.rotation.set(-.55, 0, i ? .08 : -.08); B.c.rotation.x = -.95; } }
      if (Q.pose === "debout") Q.g.rotation.z = Q.barre ? Math.sin(t * 4.3 + Q.k) * .012 * tg : 0; if (Q.barre) { Q.g.updateWorldMatrix(true, true); F.main(Q.g, 1, dansR(Q.barre.x, Q.barre.y, Q.barre.z), .03); } }
    // la caméra
    const i = PLANS.findIndex(q => t < q[0]), a = i ? PLANS[i - 1][0] : 0, [c, l, f] = PLANS[i][1](t, Math.min(1, (t - a) / (PLANS[i][0] - a)), r); const tr = i === 1 || i === 3 ? tg * .006 : i === 2 || i === 4 ? tg * .010 : tg * .004; cam.position.set(c[0], c[1] + O.y + Math.sin(t * 31) * tr, c[2] + Math.sin(t * 23) * tr); cam.lookAt(l[0], l[1] + O.y, l[2]); M.cine && (M.cine.fov = [f, f + 14]);
    if (i !== dernier) { dernier = i; }
    // la poussière et les étincelles
    if ((pr += dt) > .12) { pr = 0; const x = c[0], g = t < 9.4 || t > 16; if (g) PO.jet(x + (l[0] - c[0]) * .35, 1.7, c[2] * .5, { n: lg ? 1 : 4, dis: 3.2, dv: .10, vie: 4, taille: .022 }); }
    if (v > 1 && (t < 9.4 || t > 13.2 && t < 14.8 || t > 18.6) && Math.random() < (t < 9.4 ? .30 : .5)) { const k = CX[(Math.random() * CX.length) | 0]; ET.jet(r + k * mtDC + (Math.random() < .5 ? -4.9 : 4.9), -.94, -1.25, { n: lg ? 8 : 26, dis: .05, dv: 2.6, vx: v * .45, vy: 1.4, vie: .55, taille: .05 }); if (t > 13.2) ET.jet(r + k * mtDC + 4.9, -1.0, .78, { n: lg ? 4 : 12, dis: .04, dv: 1.6, vx: v * .3, vy: 1.1, vie: .45, taille: .035, col: [0xffc060, 0xfff0c0, 0xff8a30] }); }
    if (n0) n0.style.opacity = t > TF - .85 ? "1" : "0"; if (t > TF) fin(); };
  M.cine = { gel: true, fov: [52, 66], maj: () => { if (fini) return; const now = performance.now(); if (t0 == null) { t0 = tp = now; if (noir) { noir.style.transition = "opacity .7s"; noir.style.opacity = "0"; setTimeout(() => noir.remove(), 800); } } const dt = Math.min(.1, (now - tp) / 1000); tp = now; etape((now - t0) / 1000, dt); } };
  dire(M.moiNum, "🚇 Direction " + arr.nom + "…"); M.passerBtn = boutonPasser(fin); setTimeout(() => { if (!fini && M && M.cine) try { preparerLieu(arr.lieu); } catch (e) {} }, 2500);   /* (pendant le trajet, la station d'arrivée se construit en coulisse) */
  M.metroT = { etape, fin, TA, TF }; }
({ film: mtFilm, preparer: mtPreparer })
