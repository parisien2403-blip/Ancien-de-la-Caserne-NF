/* Les pièces « peintes » (10.419) : modelées et éclairées à l'avance dans Blender (outils/decors), affichées ici sous n'importe quel angle.
   Chaque objet garde deux lumières : celle des lampes et celle du dehors, dosées selon l'interrupteur et l'heure. Si le fichier n'arrive pas, l'ancienne pièce reste. */
const CU_SM = `
attribute vec3 cLampe; attribute vec3 cJour; attribute vec3 cTeinte; attribute vec4 cMat;
varying vec2 vU; varying vec3 vL, vJ, vT, vN, vW; varying vec4 vM;
#ifdef PLAN
attribute vec2 uvL; varying vec2 vUL;
#endif
#include <fog_pars_vertex>
#include <clipping_planes_pars_vertex>
void main(){ vU = uv; vL = cLampe; vJ = cJour; vT = cTeinte; vM = cMat;
#ifdef PLAN
vUL = uvL;
#endif
vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vN = mat3(modelMatrix) * normal; vec4 mvPosition = viewMatrix * w; gl_Position = projectionMatrix * mvPosition;
#include <fog_vertex>
#include <clipping_planes_vertex>
}`;
const CU_FR = `
uniform sampler2D tCarte, tReflet, tLamp, tJr; uniform float wL, enc, fRef, detail; uniform vec3 wJ, bMin, bMax, bC, emissive; uniform float emissiveIntensity;
varying vec2 vU; varying vec3 vL, vJ, vT, vN, vW; varying vec4 vM;
#ifdef PLAN
varying vec2 vUL;
#endif
#include <common>
#include <fog_pars_fragment>
#include <clipping_planes_pars_fragment>
vec3 dq(vec3 c){ return c * c * enc; }
vec3 lux(vec3 a, vec3 b){ return dq(a) * wL + dq(b) * wJ; }
void main(){
  #include <clipping_planes_fragment>
  vec3 N = normalize(gl_FrontFacing ? vN : -vN), V = normalize(cameraPosition - vW), alb = vT; float rug = vM.y;
#ifdef CARTE
  vec3 t = texture2D(tCarte, vU).rgb; alb *= t;
  #ifdef RELIEF
  float h = dot(t, vec3(.33)); vec3 px = dFdx(vW), py = dFdy(vW), r1 = cross(py, N), r2 = cross(N, px); float dt = dot(px, r1);
  vec3 g = sign(dt) * (dFdx(h) * r1 + dFdy(h) * r2); float ec = max(length(px), length(py)); N = normalize(abs(dt) * N - g * detail * min(1., .004 / max(ec, 1e-5)) );
  rug = clamp(rug + (.5 - h) * .35, .04, 1.);
  #endif
#endif
#ifdef PLAN
  vec3 L = lux(texture2D(tLamp, vUL).rgb, texture2D(tJr, vUL).rgb);
#else
  vec3 L = lux(vL, vJ);
#endif
  vec3 R = reflect(-V, N), iv = 1. / (R + step(abs(R), vec3(1e-4)) * 1e-4), a = (bMax - vW) * iv, b = (bMin - vW) * iv, m = max(a, b); float d = min(min(m.x, m.y), m.z);
  vec3 D = normalize(vW + R * max(d, 0.) - bC); vec2 e = vec2(atan(D.x, -D.z) * .15915494 + .5, asin(clamp(D.y, -1., 1.)) * .31830989 + .5);
  vec3 env = dq(textureLod(tReflet, e, rug * 7.5).rgb) * (wL + dot(wJ, vec3(.25)));
  float f = pow(1. - max(dot(N, V), 0.), 5.), occ = clamp(dot(L, vec3(.33)) * 2.2, .12, 1.);
  vec3 F = mix(vec3(.045 + .55 * f * (1. - rug)), alb + (1. - alb) * f, vM.z);
  vec3 c = alb * L * (1. - vM.z * .82) + env * F * vM.x * fRef * mix(occ, max(occ, .45), vM.z) + vT * vM.w * wL + emissive * emissiveIntensity * .25;
  gl_FragColor = vec4(c, 1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  #include <fog_fragment>
}`;
const CU_tx = {}, CU_img = (u, o = {}) => CU_tx[u] = CU_tx[u] || new Promise((ok, non) => new THREE.TextureLoader().load(u, t => { t.wrapS = t.wrapT = o.cl ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping; if (o.srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = PETIT ? 2 : 8; ok(t); }, undefined, non));
function CU_lire(buf) { const n = new DataView(buf).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), o = 4 + n; return [H, (T, d, k) => new T(buf.slice(o + d, o + d + k * T.BYTES_PER_ELEMENT))]; }
async function CU_pieces(dir) {
  const [buf, ...tx] = await Promise.all([fetch(dir + (PETIT || MOBILE || GPU_MODESTE ? "salon-l.bin" : "salon.bin") + "?v=1").then(r => { if (!r.ok) throw new Error("salon " + r.status); return new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer(); }), ...["reflet", "lum_L", "lum_J", ...["canape", "fauteuil", "plante", "horloge", "desserte"].map(n => "ombre_" + n)].map(n => CU_img(`${dir}${n}.webp?v=1`, { cl: n !== "reflet", srgb: n[0] === "o" })), ...["sol", "papier", "tapis", "tissu", "bois"].map(n => CU_img(`${dir}${n}.webp?v=1`, { srgb: true }))]);
  const [H, A] = CU_lire(buf), T = { reflet: tx[0], lum_L: tx[1], lum_J: tx[2], ombre_canape: tx[3], ombre_fauteuil: tx[4], ombre_plante: tx[5], ombre_horloge: tx[6], ombre_desserte: tx[7], sol: tx[8], papier: tx[9], tapis: tx[10], tissu: tx[11], bois: tx[12] }; return { H, A, T, dir }; }
function CU_matieres(P, boite, c) { const { T, H } = P, U = { tReflet: { value: T.reflet }, tLamp: { value: T.lum_L }, tJr: { value: T.lum_J }, wL: { value: 1 }, wJ: { value: new THREE.Vector3(1, 1, 1) }, enc: { value: H.enc }, bMin: { value: boite.min }, bMax: { value: boite.max }, bC: { value: c }, fRef: { value: PETIT ? .8 : 1 } }, memo = {};
  const faire = (tex, plan) => { const u = { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...U, tCarte: { value: T[tex] || null }, detail: { value: { sol: .010, bois: .004, tissu: .012, tapis: .010, papier: .006, papC: .004, papN: .003, papF: .003, papK: .003, crepi: .010, chene: .004, pin: .003, parq: .005, carr: .004, damier: .004, faience: .004, lin: .008, laine: .012, couvre: .010, paille: .010 }[tex] || 0 }, emissive: { value: new THREE.Color(0) }, emissiveIntensity: { value: 0 } }, d = {}; if (tex) d.CARTE = 1; if (tex && !PETIT) d.RELIEF = 1; if (plan) d.PLAN = 1;
    const m = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: u, defines: d, vertexShader: CU_SM, fragmentShader: CU_FR, fog: true, clipping: true });
    m.emissive = u.emissive.value; Object.defineProperty(m, "emissiveIntensity", { get: () => u.emissiveIntensity.value, set: v => { u.emissiveIntensity.value = v; } }); return m; };   // (la lueur du meuble choisi, à l'aménagement)
  return { U, m: (tex, plan, propre) => propre ? faire(tex, plan) : memo[tex + "|" + !!plan] = memo[tex + "|" + !!plan] || faire(tex, plan) }; }
function CU_attrs(g, H, M8, n) { const t = new Float32Array(n * 3), q = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const m = H.mats[M8[i]]; t.set(m.c, i * 3); q.set([m.refl, m.rough, m.metal, m.emit], i * 4); } g.setAttribute("cTeinte", new THREE.BufferAttribute(t, 3)); g.setAttribute("cMat", new THREE.BufferAttribute(q, 4)); }
function CU_objet(P, mats, nom, propre) { const { H, A } = P, o = H.objets[nom], n = o.n, p16 = A(Uint16Array, o.pos, n * 4), p = new Float32Array(n * 3), u16 = A(Uint16Array, o.uv, n * 2), uv = new Float32Array(n * 2), lp = A(Uint8Array, o.lampe, n * 4), jr = A(Uint8Array, o.jour, n * 4), M8 = new Uint8Array(n);
  for (let i = 0; i < n; i++) { for (let k = 0; k < 3; k++) p[i * 3 + k] = p16[i * 4 + k] / 65535 * o.pe[k] + o.p0[k]; for (let k = 0; k < 2; k++) uv[i * 2 + k] = u16[i * 2 + k] / 65535 * o.ue[k] + o.u0[k]; M8[i] = lp[i * 4 + 3]; }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); g.setAttribute("normal", new THREE.BufferAttribute(A(Int8Array, o.nor, n * 4), 4, true)); g.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); g.setAttribute("cLampe", new THREE.BufferAttribute(lp, 4, true)); g.setAttribute("cJour", new THREE.BufferAttribute(jr, 4, true)); CU_attrs(g, H, M8, n);
  const ix = A(Uint32Array, o.idx, o.i); g.setIndex(new THREE.BufferAttribute(n < 65536 ? new Uint16Array(ix) : ix, 1)); const G = o.groupes, M = G.map(([tex, d, k], i) => { g.addGroup(d, k, i); return mats.m(tex, false, propre); }), m = new THREE.Mesh(g, M); m.userData.cuit = m.userData.feuillage = true; return m; }
function CU_plans(P, mats) { const { H } = P, gr = new THREE.Group(), par = {}; for (const q of H.plans) (par[q.m] = par[q.m] || []).push(q);
  for (const [n, L] of Object.entries(par)) { const g = new THREE.BufferGeometry(), m = H.mats.findIndex(x => x.nom === n), k = L.length * 4, f = (c, w) => new THREE.Float32BufferAttribute(L.flatMap(c), w), I = []; L.forEach((q, i) => I.push(i * 4, i * 4 + 1, i * 4 + 2, i * 4, i * 4 + 2, i * 4 + 3)); g.setAttribute("position", f(q => q.p.flat(), 3)); g.setAttribute("uv", f(q => q.uv.flat(), 2)); g.setAttribute("uvL", f(q => q.l.flat(), 2)); g.setAttribute("normal", f(q => [...q.n, ...q.n, ...q.n, ...q.n], 3)); const z = new THREE.BufferAttribute(new Uint8Array(k * 3), 3, true); g.setAttribute("cLampe", z); g.setAttribute("cJour", z); CU_attrs(g, H, new Uint8Array(k).fill(m), k); g.setIndex(I);
    const o = new THREE.Mesh(g, mats.m(H.mats[m].tex, true)); o.userData.cuit = o.userData.feuillage = true; gr.add(o); } return gr; }
/* le halo doux des flammes et des globes */
const CU_cadran = () => toile(512, 512, x => { const g = x.createRadialGradient(230, 210, 20, 256, 256, 256); g.addColorStop(0, "#fffaf0"); g.addColorStop(.8, "#efe2c2"); g.addColorStop(1, "#c9b48a"); x.fillStyle = g; x.fillRect(0, 0, 512, 512); x.translate(256, 256); x.strokeStyle = "#b08a3a"; x.lineWidth = 5; for (const r of [238, 172]) { x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke(); } x.fillStyle = "#1d1a18";
  for (let i = 0; i < 60; i++) { x.save(); x.rotate(i * Math.PI / 30); x.fillRect(i % 5 ? -1.5 : -3.5, -236, i % 5 ? 3 : 7, i % 5 ? 9 : 15); x.restore(); } x.font = "bold 44px Georgia"; x.textAlign = "center"; x.textBaseline = "middle"; ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"].forEach((n, i) => { x.save(); x.rotate(i * Math.PI / 6); x.translate(0, -196); x.fillText(n, 0, 0); x.restore(); });
  x.strokeStyle = "rgba(160,110,50,.55)"; x.lineWidth = 3; for (let i = 0; i < 12; i++) { x.save(); x.rotate(i * Math.PI / 6); x.beginPath(); x.ellipse(0, -70, 17, 58, 0, 0, 7); x.stroke(); x.restore(); }
  const d = new Date(), m = d.getMinutes(), h = d.getHours() % 12 + m / 60, aig = (a, L, w) => { x.save(); x.rotate(a); x.beginPath(); x.moveTo(-w, 22); x.quadraticCurveTo(-w * 1.6, -L * .6, 0, -L); x.quadraticCurveTo(w * 1.6, -L * .6, w, 22); x.fill(); x.beginPath(); x.arc(0, -L * .62, w * 2, 0, 7); x.fill(); x.restore(); }; aig(h * Math.PI / 6, 128, 7); aig(m * Math.PI / 30, 180, 5); x.fillStyle = "#c9a227"; x.beginPath(); x.arc(0, 0, 13, 0, 7); x.fill(); });
let CU_halT = null; const CU_halo = () => CU_halT = CU_halT || tex(toile(128, 128, (x, w) => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, "rgba(255,226,170,1)"); g.addColorStop(.12, "rgba(255,196,110,.55)"); g.addColorStop(.4, "rgba(255,160,70,.14)"); g.addColorStop(1, "rgba(255,140,50,0)"); x.fillStyle = g; x.fillRect(0, 0, w, w); }));
/* on cache les anciennes formes du meuble (elles servent encore à le toucher et à mesurer sa place), sauf ce qui vit : l'écran, le balancier */
const CU_vit = o => o.userData.garde || o.children.some(CU_vit), CU_cache = g => { for (const e of g.children) { if (e.userData.garde || e.isSprite) continue; if (CU_vit(e)) CU_cache(e); else e.visible = false; } };
/* poser le salon de la télé : centre (-4, 12.15), sol à 0,68 m */
function CU_salon(P, L, scene) { const { H, T, dir } = P, C = new THREE.Vector3(-4, .68, 12.15), boite = new THREE.Box3(new THREE.Vector3(-6.9, .68, 9.4), new THREE.Vector3(-1.1, 3.4, 14.9)), mats = CU_matieres(P, boite, new THREE.Vector3(-4, 1.98, 12.15)), U = mats.U;
  const g = new THREE.Group(); g.position.copy(C); g.add(CU_plans(P, mats), CU_objet(P, mats, "piece")); const halos = []; for (const [x, y, z, r] of H.lumieres) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: CU_halo(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .5 })); s.position.set(x, y, z); s.scale.setScalar(r > .04 ? .55 : .42); g.add(s); halos.push(s); }
  g.traverse(o => { o.raycast = () => {}; }); scene.add(g);
  const ombM = {}; for (const [nom, cle] of [["Canapé en tissu", "canape"], ["Fauteuil assorti", "fauteuil"], ["Tapis persan", "tapis"], ["Grande plante", "plante"], ["Plante suspendue", "suspendue"], ["Horloge comtoise victorienne", "horloge"], ["Desserte et télé", "desserte"], ["Desserte et télé (copie)", "desserte"]]) {
    for (const m of L.meublesAppart.filter(q => q.nom === nom)) { CU_cache(m.g); const o = CU_objet(P, mats, cle, true); m.g.add(o);
      if (H.ombres[cle]) { const [x0, x1, y0, y1] = H.ombres[cle]; ombM[cle] = ombM[cle] || new THREE.MeshBasicMaterial({ map: T["ombre_" + cle], blending: THREE.MultiplyBlending, transparent: true, depthWrite: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }); const s = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, y1 - y0), ombM[cle]); s.rotation.x = -Math.PI / 2; s.position.set((x0 + x1) / 2, .018, -(y0 + y1) / 2); s.renderOrder = 1; s.raycast = () => {}; m.g.add(s); } } }
  /* les vitres du bow-window */
  { const V = [[-1.3, .1], [-.65, .9], [.65, .9], [1.3, .1]], mv = new THREE.MeshStandardMaterial({ color: 0xdfeaf2, transparent: true, opacity: .14, roughness: .04, metalness: .1, depthWrite: false }); for (let i = 0; i < 3; i++) { const [a, b] = V[i], [c, d] = V[i + 1], p = new THREE.Mesh(new THREE.PlaneGeometry(Math.hypot(c - a, d - b) - .2, 1.85), mv); p.position.set(-2.9 - (b + d) / 2, 1.475, -(a + c) / 2); p.rotation.y = Math.PI / 2 + Math.atan2(d - b, c - a); g.add(p); } }
  /* le cadran de l'horloge (l'heure qu'il est) et son balancier */
  for (const m of L.meublesAppart.filter(q => q.nom === "Horloge comtoise victorienne")) { const bal = m.g.children.find(o => o.isGroup && !o.userData.cuit); if (bal) { bal.visible = true; bal.traverse(o => { o.visible = true; }); }
    const c = new THREE.Mesh(new THREE.CircleGeometry(.186, 48), new THREE.MeshBasicMaterial({ map: tex(CU_cadran()) })); c.position.set(0, 1.8, .178); m.g.add(c); m.g.userData.cadran = c; }
  /* la lumière suit l'interrupteur de la pièce, et l'heure */
  let k = 1; const jour = new THREE.Vector3(1, .98, .94), nuit = new THREE.Vector3(.10, .14, .26); g.children[0].children[0].onBeforeRender = () => { const LA = L.lumieresAppart, on = LA && LA.etat[10] === false ? 0 : 1; k += (on - k) * .12; if (Math.abs(on - k) < .003) k = on; U.wL.value = k; U.wJ.value.copy(L.nuit ? nuit : jour); for (const h of halos) h.material.opacity = .5 * k; };
  L.salonCuit = { g, U, mats, P }; return g; }
/* ---------- le reste de l'appartement (10.464) : huit pièces et leurs meubles ----------
   Chaque pièce a sa lumière (son interrupteur), son reflet ; un meuble prend ceux de la pièce où il est posé. */
const CU_TA = ["papC", "papN", "papF", "papK", "crepi", "chene", "ronce", "pin", "parq", "carr", "damier", "faience", "lin", "laine", "couvre", "paille", "etiq", "bois"], CU_CLES = { couloir: "c", ch1: 1, ch2: 2, ch3: 3, sdb: 4, cuisine: 7, wc: 8, salon1: 9 };
async function CU_paquet(dir) { const l = PETIT || MOBILE || GPU_MODESTE ? "-l" : "", bin = async n => { const r = await fetch(`${dir}${n}${l}.bin?v=1`); if (!r.ok) throw new Error(n + " " + r.status); return CU_lire(await new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()); }, K = Object.keys(CU_CLES);
  const [a, b, tx, rf] = await Promise.all([bin("pieces"), bin("meubles"), Promise.all(CU_TA.map(n => CU_img(n === "bois" ? "decors/salon/bois.webp?v=1" : `${dir}${n}.webp?v=1`, { srgb: true, cl: n === "etiq" }))), Promise.all(K.map(n => CU_img(`${dir}reflet_${n}.webp?v=1`, {})))]);
  const T = {}, R = {}; CU_TA.forEach((n, i) => { T[n] = tx[i]; }); K.forEach((n, i) => { R[n] = rf[i]; }); return { dir, R, pieces: { H: a[0], A: a[1], T }, meubles: { H: b[0], A: b[1], T } }; }
/* dehors : la rue du Faubourg d'un côté, la troisième cour de l'autre, prises dans le jeu ; chaque côté est une boîte à ses vraies distances : la vue glisse quand on marche */
const CU_SV = "varying vec3 vP;\n#include <clipping_planes_pars_vertex>\nvoid main(){ vP = position; vec4 mvPosition = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * mvPosition;\n#include <clipping_planes_vertex>\n}", CU_SF = "uniform samplerCube t; uniform vec3 c; varying vec3 vP;\n#include <common>\n#include <clipping_planes_pars_fragment>\nvoid main(){\n#include <clipping_planes_fragment>\nvec3 d = vP - c; gl_FragColor = vec4(textureCube(t, vec3(-d.x, d.y, d.z)).rgb, 1.);\n#include <colorspace_fragment>\n}";
function CU_dehors(P, L, scene) { const vues = {}, cube = k => { const t = new THREE.CubeTextureLoader().load([0, 1, 2, 3, 4, 5].map(i => `${P.dir}vue/${k}${i}.webp?v=1`)); t.colorSpace = THREE.SRGBColorSpace; return t; }, t = { value: vues.j = cube("j") };
  for (const [x0, x1, c, bas] of [[-17.9, 0, [-7.9, 1.6, 2], -14.3], [0, 40, [6.9, 1.6, 2], -14.3]]) { const w = x1 - x0, g = new THREE.BoxGeometry(w, 64, 150); g.translate(x0 + w / 2, bas + 32, 2); g.setIndex([...g.index.array].filter((_, i) => (i / 6 | 0) !== (x0 < 0 ? 0 : 1)));   /* (pas de cloison entre les deux moitiés) */ g.clearGroups(); const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: { t, c: { value: new THREE.Vector3(...c) } }, vertexShader: CU_SV, fragmentShader: CU_SF, toneMapped: false, clipping: true, fog: false })); o.frustumCulled = false; o.raycast = () => {}; o.renderOrder = -5; o.userData.cuit = o.userData.feuillage = true; scene.add(o); }
  return n => { const h = !!(M && M.hiver), k = (h ? "h" : "") + (n ? "n" : "") || "j"; L.hiverCiel = h; t.value = vues[k] = vues[k] || cube(k); }; }
/* les voilages de la cuisine : une fine étamine froncée, brodée au bas, un ourlet, sur une tringle de laiton à boules */
function CU_voilages(scene) { const c = toile(512, 1024, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = "rgba(255,253,246,.40)"; x.fillRect(0, 0, w, h); x.strokeStyle = "rgba(255,255,255,.10)"; for (let i = 0; i < w; i += 4) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, h); x.stroke(); } for (let i = 0; i < h; i += 4) { x.beginPath(); x.moveTo(0, i); x.lineTo(w, i); x.stroke(); }
      x.fillStyle = "rgba(255,253,246,.55)"; x.fillRect(0, 0, w, 30); x.fillRect(0, h - 34, w, 34); x.strokeStyle = "rgba(255,255,255,.95)"; x.fillStyle = "rgba(255,255,255,.92)"; x.lineWidth = 5;
      for (let k = 0; k < 2; k++) { const X = 128 + k * 256, Y = h - 130; for (let i = 0; i < 8; i++) { x.save(); x.translate(X, Y); x.rotate(i * Math.PI / 4); x.beginPath(); x.ellipse(0, -34, 11, 24, 0, 0, 7); x.fill(); x.restore(); } x.beginPath(); x.arc(X, Y, 8, 0, 7); x.fill(); x.beginPath(); x.moveTo(X - 128, Y + 40); x.bezierCurveTo(X - 90, Y - 40, X - 70, Y + 90, X - 40, Y + 30); x.moveTo(X + 128, Y + 40); x.bezierCurveTo(X + 90, Y - 40, X + 70, Y + 90, X + 40, Y + 30); x.stroke(); for (const s of [-1, 1]) for (const [a, b] of [[84, 6], [62, 48], [108, 40]]) { x.beginPath(); x.ellipse(X + s * a, Y + b, 6, 14, s * .7, 0, 7); x.fill(); } }
      for (let k = 0; k < 40; k++) for (let j = 0; j < 9; j++) { x.beginPath(); x.arc((j + .5 + (k % 2) * .5) * w / 9, 70 + k * 20, 2.4, 0, 7); x.globalAlpha = .5; x.fill(); x.globalAlpha = 1; } }), m = new THREE.MeshStandardMaterial({ map: tex(c), transparent: true, side: THREE.DoubleSide, depthWrite: false, roughness: .95, emissive: 0xfff6e6, emissiveIntensity: .16 }), g = new THREE.Group(); g.position.set(5.32, .68, 5.25); scene.add(g);
  for (const s of [-1, 1]) { const q = new THREE.PlaneGeometry(1, 1.58, 120, 20), p = q.attributes.position; for (let i = 0; i < p.count; i++) { const u = p.getX(i) + .5, v = .79 - p.getY(i), f = .35 + .65 * v / 1.58, a = u * 2 * Math.PI * 11; p.setXYZ(i, (Math.sin(a) * .028 + Math.sin(a * .37 + s) * .012) * f, 2.42 - v, s * (.03 + (.80 + .02 * v) * u + Math.cos(a) * .006 * f)); } q.computeVertexNormals(); q.attributes.uv.needsUpdate = true; const o = new THREE.Mesh(q, m); o.raycast = () => {}; o.renderOrder = 3; g.add(o); }
  const l = new THREE.MeshStandardMaterial({ color: 0xc9a24a, metalness: .35, roughness: .3, emissive: 0x6b4c14, emissiveIntensity: .7 }), t = new THREE.Mesh(new THREE.CylinderGeometry(.010, .010, 1.86, 16), l); t.rotation.x = Math.PI / 2; t.position.y = 2.42; g.add(t); for (const s of [-1, 1]) { const b = new THREE.Mesh(new THREE.SphereGeometry(.024, 20, 14), l); b.position.set(0, 2.42, s * .94); g.add(b); const pt = new THREE.Mesh(new THREE.CylinderGeometry(.006, .006, .12, 10), l); pt.rotation.z = Math.PI / 2; pt.position.set(.055, 2.42, s * .86); g.add(pt); } }
const CU_NOMS = [["Machine à laver", "lavelinge"], ["Sèche-linge", "seche"], ["Frigo", "frigo"], ["Congélateur coffre", "congelateur"], ["Table ronde de la cuisine", "table"], ["Chaise bistrot", "bistrot"], ["Enfilade en chêne", "enfilade"], ["Le chien et sa couverture", "chien"], ["Lit deux places", "lit"], ["Bureau et ordinateur", "pc"], ["Table de ferme", "ferme"], ["Chaise paillée", "paillee"], ["Buffet en chêne", "buffet"], ["Canapé-lit déplié", "canapeB"], ["Penderie noire à miroirs", "penderie"], ["Bureau de travail et sa chaise", "bureauT"], ["Grand miroir debout", "miroir"], ["Drapeau du PSG", "psg"], ["Lit à barreaux d'enfant", "barreaux"], ["Bergère Louis XVI", "bergere"], ["Lit superposé", "superpose"], ["Commode et sa télé", "commode"], ["Coffre à jouets de pirate", "coffre"], ["Maison de poupée Barbie", "barbie"], ["Bureau d'écolier et sa chaise", "ecolier"]];
function CU_appart(P, L, scene, anciens) { for (const o of anciens) scene.remove(o); for (const o of L.solsAppart) { o.material = new THREE.MeshBasicMaterial({ visible: false }); o.receiveShadow = o.castShadow = false; }   /* (les anciens sols restent, invisibles : c'est eux qu'on touche pour marcher) */
  const HP = P.pieces.H, PC = {}, halos = [], V = a => new THREE.Vector3(...a), jour = new THREE.Vector3(1, .98, .94), nuit = new THREE.Vector3(.10, .14, .26);
  for (const [n, cle] of Object.entries(CU_CLES)) { const o = HP.objets[n], b = new THREE.Box3(V(o.p0), V(o.p0).add(V(o.pe))), mats = CU_matieres({ T: { ...P.pieces.T, reflet: P.R[n] }, H: HP }, b, V(HP.centres[n])); PC[n] = { n, cle, U: mats.U, k: 1, b };
    const m = CU_objet(P.pieces, mats, n); m.raycast = () => {}; m.onBeforeRender = () => maj(); scene.add(m); PC[n].m = m;
    for (const p of HP.lumieres[n]) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: CU_halo(), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: .5 })); s.position.set(...p); s.scale.setScalar(.5); s.raycast = () => {}; scene.add(s); halos.push([s, PC[n]]); } }
  let tMaj = 0; const pieces = Object.values(PC), maj = () => { const t = performance.now(); if (t - tMaj < 8) return; tMaj = t; const LA = L.lumieresAppart; for (const p of pieces) { const on = LA && LA.etat[p.cle] === false ? 0 : 1; p.k += (on - p.k) * .12; if (Math.abs(on - p.k) < .003) p.k = on; p.U.wL.value = p.k; p.U.wJ.value.copy(L.nuit ? nuit : jour); } for (const [s, p] of halos) s.material.opacity = .5 * p.k; suivre(); };
  /* les meubles : l'ancienne forme reste pour le toucher et mesurer la place ; la nouvelle est posée par-dessus, avec son ombre */
  const HM = P.meubles.H, omb = {}, poses = [], uM = CU_matieres({ T: P.pieces.T, H: HM }, PC.couloir.b, new THREE.Vector3()), ombre = n => { const o = HM.ombres[n]; if (!o) return null; if (!omb[n]) { const a = Uint8Array.from(atob(o[5]), c => c.charCodeAt(0)), N = o[4], d = new Uint8Array(N * N * 4); for (let i = 0; i < N * N; i++) { d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = a[i]; d[i * 4 + 3] = 255; } const t = new THREE.DataTexture(d, N, N); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; omb[n] = new THREE.MeshBasicMaterial({ map: t, blending: THREE.MultiplyBlending, transparent: true, depthWrite: false, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }); }
    const [x0, x1, y0, y1] = o, s = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, y1 - y0), omb[n]); s.rotation.x = -Math.PI / 2; s.position.set((x0 + x1) / 2, .012, -(y0 + y1) / 2); s.renderOrder = 1; s.raycast = () => {}; return s; };
  const poser = (g, n) => { const o = CU_objet(P.meubles, uM, n, true); g.add(o); const s = ombre(n); if (s) g.add(s); if (n === "bergere") { o.position.z += .135; if (s) s.position.z += .135; }   /* (le dossier incliné reste devant le mur) */ poses.push({ o, g, p: null }); return o; };
  for (const [nom, cle] of CU_NOMS) for (const m of L.meublesAppart.filter(q => q.nom === nom)) { CU_cache(m.g); poser(m.g, nom === "Canapé-lit déplié" && m.g.position.x > 0 ? "canapeR" : cle); }
  /* où est le meuble ? il prend la lumière et le reflet de sa pièce */
  const w = new THREE.Vector3(), chez = (x, z) => { for (const p of pieces) if (p.n !== "couloir" && x > p.b.min.x - .1 && x < p.b.max.x + .1 && z > p.b.min.z - .1 && z < p.b.max.z + .1) return p; return x < -1 && z > 9.1 && L.salonCuit ? (PC.tele = PC.tele || { U: L.salonCuit.U }) : PC.couloir; };
  const suivre = () => { for (const q of poses) { q.g.getWorldPosition(w); const p = chez(w.x, w.z); if (p === q.p) continue; q.p = p; for (const m of q.o.material) for (const k of ["tReflet", "wL", "wJ", "bMin", "bMax", "bC"]) m.uniforms[k] = p.U[k]; } };
  /* le lapin gris, dans sa cage : il respire, remue le nez, une oreille */
  { const l = new THREE.Group(); l.position.set(-3.66, .68 + .055, 1.86); l.rotation.y = .5; l.scale.setScalar(.92); scene.add(l); const corps = poser(l, "lapin"), or = [["oreilleG", -1], ["oreilleD", 1]].map(([n, s]) => { const o = poser(l, n); o.position.set(s * .015, .122, .070); return o; });
    const av = L.anim; L.anim = t => { av && av(t); const s = (t || performance.now()) / 1000; corps.scale.y = 1 + .012 * Math.sin(s * 5.5); or[0].rotation.x = -Math.max(0, Math.sin(s * .9) - .9) * 4; or[1].rotation.x = -Math.max(0, Math.sin(s * .9 + 2) - .9) * 4; }; }
  /* les vitres des quatre grandes fenêtres */
  { const mv = new THREE.MeshStandardMaterial({ color: 0xdfeaf2, transparent: true, opacity: .13, roughness: .04, metalness: .1, depthWrite: false }); for (const [x, z, y, lg, h] of [[-5.47, -1.9, 1.6, 1.7, 1.9], [-5.47, -6.1, 1.6, 1.7, 1.9], [5.47, -1.9, 1.6, 1.7, 1.9], [5.47, 5.25, .68 + 1.575, 1.5, 1.45], [-6.97, 6.8, .68 + 1.55, 1.8, 2.0]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(lg, h), mv); p.position.set(x, y, z); p.rotation.y = x < 0 ? Math.PI / 2 : -Math.PI / 2; p.raycast = () => {}; scene.add(p); } }
  CU_voilages(scene); const vue = CU_dehors(P, L, scene); L.setNuit = n => { L.nuit = n; vue(n); }; L.setNuit(!!L.nuit); suivre(); L.appartCuit = { PC, poses, P }; }
/* (tout est chargé avant de construire l'appartement ; ce qui manque est remplacé par l'ancien) */
(async () => { const R = {}; await Promise.all([CU_pieces("decors/salon/").then(P => { R.salon = (L, scene) => CU_salon(P, L, scene); }).catch(e => console.warn("salon peint :", e)), CU_paquet("decors/appart/").then(P => { R.appart = (L, scene, anciens) => CU_appart(P, L, scene, anciens); }).catch(e => console.warn("appartement peint :", e))]); return R; })()
