/* Les pièces « peintes » (10.419) : modelées et éclairées à l'avance dans Blender (outils/decors), affichées ici sous n'importe quel angle.
   Chaque objet garde deux lumières : celle des lampes et celle du dehors, dosées selon l'interrupteur et l'heure. Si le fichier n'arrive pas, l'ancienne pièce reste. */
const CU_SM = `
attribute vec3 cLampe; attribute vec3 cJour; attribute vec3 cTeinte; attribute vec4 cMat;
varying vec2 vU; varying vec3 vL, vJ, vT, vN, vW; varying vec4 vM;
#ifdef PLAN
attribute vec2 uvL; varying vec2 vUL;
#endif
#include <fog_pars_vertex>
void main(){ vU = uv; vL = cLampe; vJ = cJour; vT = cTeinte; vM = cMat;
#ifdef PLAN
vUL = uvL;
#endif
vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vN = mat3(modelMatrix) * normal; vec4 mvPosition = viewMatrix * w; gl_Position = projectionMatrix * mvPosition;
#include <fog_vertex>
}`;
const CU_FR = `
uniform sampler2D tCarte, tReflet, tLamp, tJr; uniform float wL, enc, fRef, detail; uniform vec3 wJ, bMin, bMax, bC, emissive; uniform float emissiveIntensity;
varying vec2 vU; varying vec3 vL, vJ, vT, vN, vW; varying vec4 vM;
#ifdef PLAN
varying vec2 vUL;
#endif
#include <common>
#include <fog_pars_fragment>
vec3 dq(vec3 c){ return c * c * enc; }
vec3 lux(vec3 a, vec3 b){ return dq(a) * wL + dq(b) * wJ; }
void main(){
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
  const faire = (tex, plan) => { const u = { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...U, tCarte: { value: T[tex] || null }, detail: { value: { sol: .010, bois: .004, tissu: .012, tapis: .010, papier: .006 }[tex] || 0 }, emissive: { value: new THREE.Color(0) }, emissiveIntensity: { value: 0 } }, d = {}; if (tex) d.CARTE = 1; if (tex && !PETIT) d.RELIEF = 1; if (plan) d.PLAN = 1;
    const m = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: u, defines: d, vertexShader: CU_SM, fragmentShader: CU_FR, fog: true });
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
const CU_vit = o => o.userData.garde || o.children.some(CU_vit), CU_cache = g => { for (const e of g.children) { if (e.userData.garde) continue; if (CU_vit(e)) CU_cache(e); else e.visible = false; } };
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
/* (tout est chargé avant de construire l'appartement ; si un fichier manque, on rend un module vide et l'ancien salon est construit) */
(async () => { try { const P = await CU_pieces("decors/salon/"); return { salon: (L, scene) => CU_salon(P, L, scene) }; } catch (e) { console.warn("salon peint :", e); return {}; } })()
