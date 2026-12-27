/* S.O.S. Fantômes : l'Ecto-1 dans la cour, le combat contre Bouffe-tout au mess, le Marshmallow, la fin.
   Chargé par la matrice (matrice.js) la première fois qu'on va dans un lieu de S.O.S. Fantômes, et exécuté chez elle (eval direct) :
   il se sert tel quel de tout ce qu'elle a. Ce qu'il rend (la dernière expression) : ses points d'entrée. */
/* ===================== S.O.S. Fantômes =====================
   Sur un car de la Gendarmerie, dans une voûte de la cour d'honneur, la plaque ECTO-1. On la touche : l'Ecto-1 entre dans la cour, gyrophares allumés,
   et s'arrête à côté de nous ; les quatre Ghostbusters en descendent (Egon, Ray, Venkman, Winston), discutent ; le chef de poste arrive — une chose verte
   saccage le mess, et le Président de la République doit venir ; Ray nous demande si l'on a vu leurs films… fumée blanche, le grand titre.
   Puis le combat au mess contre Bouffe-tout, le piège, et retour dans la cour. (10.504 : tout le monde est sculpté, et les effets sont calculés : voir ectos.js) */
const GB = [["egon", "Egon"], ["ray", "Ray"], ["venkman", "Venkman"], ["winston", "Winston"]], CHEF_GB = -491;
const creerGB = (cle, nom, x, z) => MD.ectos.chasseur(cle, nom, x, z), oterGB = () => { if (M.gbScene) for (const p of M.gbScene.persos) p.fin(); };
const PV3 = (x, y, z) => new THREE.Vector3(x, y, z);
/* les effets de la scène, créés une seule fois par lieu : étincelles, gouttes, poussière, bave, guimauve, brûlures, feu, explosions */
function fxGB() { const sc = M.scene; if (sc.userData.gbFx) return sc.userData.gbFx; const E = MD.ectos, l = E.leger(), B = MD.brasier; E.tic(); B && B.tic(); const cle = new THREE.PointLight(0xffeedd, 0, 7, 1.7); cle.userData.dyn = true; sc.add(cle); return sc.userData.gbFx = { cle, et: E.grains(sc, l ? 400 : 1300, { lumiere: true }), go: E.grains(sc, l ? 500 : 1500), bf: E.bouffees(sc, l ? 60 : 150), bave: E.flaques(sc, 90, 0), gui: E.flaques(sc, l ? 130 : 230, 1), br: E.flaques(sc, l ? 140 : 280, 2), feu: B ? B.foyers(sc, l ? 8 : 16, { fumee: l ? 1 : 3 }) : null, ex: B ? B.explosions(sc, 4, {}) : null, fl: [] }; }
const chaufferGB = () => { try { M.rendu.compile(M.scene, M.camera); } catch (e) {} };   // (tout ce qui servira est préparé d'avance : pas d'à-coup)
/* la caméra : des plans posés, qui glissent, respirent et tremblent */
function camGB(pos, vise, fov) { const p = pos.clone(), v = vise.clone(), tp = pos.clone(), tv = vise.clone(); let f = fov, tf = fov, k = 1.4, kv = 2.4, tps = 0;
  return { p, v, couper: (a, b, c) => { p.copy(a); tp.copy(a); v.copy(b); tv.copy(b); f = tf = c; return this; }, aller: (a, b, c, vit = 1.4, vv = vit * 1.6) => { tp.copy(a); tv.copy(b); tf = c; k = vit; kv = vv; }, viser: (b, vv = 3) => { tv.copy(b); kv = vv; }, zoom: c => { tf = c; },
    maj: (dt, sec = 0, main = 1) => { tps += dt; const a = 1 - Math.exp(-dt * k), b = 1 - Math.exp(-dt * kv); p.lerp(tp, a); v.lerp(tv, b); f += (tf - f) * a; const c = M.camera; c.position.copy(p); if (sec > 0) c.position.add(PV3(Math.sin(tps * 53) + Math.sin(tps * 31), Math.sin(tps * 47 + 1) + Math.sin(tps * 37), Math.sin(tps * 41 + 2)).multiplyScalar(.075 * sec)); c.lookAt(v); { const F = M.scene.userData.gbFx; if (F) { F.cle.position.copy(p).add(PV3(p.z - v.z, 0, v.x - p.x).normalize().multiplyScalar(-.55)); F.cle.position.y += .45; F.cle.intensity = M.lieu === 'gb-cour' ? 3.4 : 1.2; } } if (MD.brume && MD.brume.main) MD.brume.main(c, tps, main); if (sec > 0) c.rotateZ(Math.sin(tps * 43) * .012 * sec); if (M.cine) M.cine.fov = [f, Math.min(88, f * 1.38)]; } }; }
/* un plan rapproché sur celui qui parle (un chasseur, ou un bonhomme : le chef de poste) */
function planGB(K, q, cote = 1, d = 1.6, f = 33, pousse = .22) { const g = q.g.position, H = q.H || tailleBonhomme(), moi = M.gens.get(M.moiNum); let ux, uz; if (q.dir) [ux, uz] = q.dir; else { const c = M.gbScene && M.gbScene.persos[1] || moi; ux = c.g.position.x - g.x; uz = c.g.position.z - g.z; const l = Math.hypot(ux, uz) || 1; ux /= l; uz /= l; }
  /* (si quelqu'un, ou la voiture, bouche la vue de ce côté, on passe de l'autre) */
  const bouche = c => { const ax = g.x + ux * d - uz * c * .52, az = g.z + uz * d + ux * c * .52, L = Math.hypot(ax - g.x, az - g.z), nx = (ax - g.x) / L, nz = (az - g.z) / L, E = M.L.ecto1; let n = 0; for (const o of [...(M.gbScene ? M.gbScene.persos : []), moi]) { if (!o || o === q || !o.g) continue; const vx = o.g.position.x - g.x, vz = o.g.position.z - g.z, u = vx * nx + vz * nz; if (u > .05 && u < L + .6 && Math.abs(vx * nz - vz * nx) < .42 + .25 * u / L) n += 1; } if (E && E.visible) { const lx = ax - E.position.x, lz = az - E.position.z, co = Math.cos(E.rotation.y), si = Math.sin(E.rotation.y); if (Math.abs(lx * co - lz * si) < 3.4 && Math.abs(lx * si + lz * co) < 1.25) n += 3; } return n; };
  if (bouche(cote) > bouche(-cote)) cote = -cote; if (bouche(cote) > 0) { d *= .72; f *= 1.22; }
  const px = -uz * cote, pz = ux * cote, y = H * .90, v = PV3(g.x - px * .10, y - .04, g.z - pz * .10), a = PV3(g.x + ux * d + px * .52, y + .02, g.z + uz * d + pz * .52); K.couper(a, v, f); K.aller(a.clone().lerp(v, pousse), v, f - 2, .35, .35); }
function direGB(p, txt, ms) { M.gbDit = { p, fin: performance.now() + (ms || dureeLigne(txt)) }; bulle(`<b style="color:#b5573c">${esc(p.nom)}</b> : ${esc(txt)}`, ms || dureeLigne(txt)); }
/* nous : si l'on a un bonhomme sculpté, il porte lui aussi la combinaison, le pack et la lance */
function equiperMoiGB() { const moi = M.gens.get(M.moiNum), A = moi && moi.av3; if (!A || !A.sculpte) return null; if (A.gbEq) return A.gbEq; if (A.teinter) A.teinter("#c9b98f", "#c9b98f"); return A.gbEq = MD.ectos.equiper(A.sculpte); }
const canonMoiGB = moi => { const e = equiperMoiGB(); return boutCanonGB() || (e ? e.canon() : PV3(moi.g.position.x + .3, tailleBonhomme() * .48, moi.g.position.z - .15)); };
function animerGB(dt) { if (!MD.ectos) return; MD.ectos.tic(); if (MD.brasier) MD.brasier.tic(); { const F = M.scene.userData.gbFx; if (F && !M.cine) F.cle.intensity = 0; } const S = M.gbScene; if (!S) return; if (S.L !== M.L) { M.gbScene = null; return; } const now = performance.now(), moi = M.gens.get(M.moiNum), D = M.gbDit && M.gbDit.fin > now ? M.gbDit : null; dt = Math.min(.05, dt);
  for (const p of S.persos) {
    if (p.cible) { const dx = p.cible[0] - p.x, dz = p.cible[1] - p.z, d = Math.hypot(dx, dz); if (d < .05) p.cible = p.chemin && p.chemin.length ? p.chemin.shift() : null; else { const k = Math.min(d, p.vit * dt); p.x += dx / d * k; p.z += dz / d * k; p.dir = [dx / d, dz / d]; p.pas += k; } }
    else { const v = p.regard || (moi && [moi.g.position.x, moi.g.position.z]); if (v) { const dx = v[0] - p.x, dz = v[1] - p.z, d = Math.hypot(dx, dz); if (d > .01) p.dir = [dx / d, dz / d]; } }
    if (p.englue > 0) p.englue -= dt;   // (englué : couvert de slime, qui sèche peu à peu)
    p.g.position.set(p.x, 0, p.z); p.parle = !!D && D.p === p; const q = D && D.p !== p && D.p.g ? D.p.g.position : null; p.voir = S.voir || (q ? PV3(q.x, p.H * .92, q.z) : null); MD.ectos.animer(p, dt, now); p.g.visible = p.visible !== false; }
  const e = moi && moi.av3 && moi.av3.gbEq; if (e) { e.maj(dt, now, moi.englue > 0 ? Math.min(1, moi.englue / 3) * .85 : 0); } }
const dureeLigne = t => Math.min(6500, 2400 + t.length * 52);
// la fumée blanche, et le grand titre
function titreGB() { if (!M || M.gbTitre) return; M.gbTitre = true; setTimeout(() => { if (M) M.gbTitre = false; }, 7000);
  if (!document.getElementById("styleGB")) { const st = document.createElement("style"); st.id = "styleGB";   // (en animations CSS : le téléphone les joue lui-même, bien fluides, même quand la 3D peine)
    st.textContent = "@keyframes gbVoile{0%{opacity:0}16%{opacity:1}78%{opacity:1}100%{opacity:0}}@keyframes gbTitre{0%,12%{opacity:0;transform:scale(.35)}34%{opacity:1;transform:scale(1.05)}44%,100%{opacity:1;transform:scale(1)}}"; document.head.appendChild(st); }
  const d = voile("background:radial-gradient(circle,rgba(255,255,255,.97) 0%,rgba(242,242,242,.94) 60%,rgba(215,215,215,.9) 100%);opacity:0;animation:gbVoile 6.6s ease-in-out forwards;will-change:opacity;display:grid;place-items:center", 6700);
  d.innerHTML = '<img src="images/gb/titre.webp" alt="Ghostbusters" style="width:min(88%,780px);opacity:0;animation:gbTitre 6.6s cubic-bezier(.2,.8,.3,1) forwards;will-change:transform,opacity">';
  if (M.L && M.L.ecto1) brumeSH(M.L.ecto1.position.clone().setY(0), 5200); sonBruit(1.4, 600, .22); }
const MESS_GB = { X0: -10, X1: 6, Z0: -12, Z1: 12, BX0: -8.6, BX1: 4.6, BZ: -11.45, BD: .8, TOP: .9 };
function matsGB() { if (MESS_GB.m) return MESS_GB.m; const S = (o) => new THREE.MeshStandardMaterial(o);
  return (MESS_GB.m = { porcelaine: S({ color: 0xfbfaf6, roughness: .25 }), argent: S({ color: 0xd8dadd, metalness: .9, roughness: .22 }), verre: S({ color: 0xdff2ff, transparent: true, opacity: .45, roughness: .05, metalness: .1 }),
    vase: S({ color: 0x6a8fb8, roughness: .2 }), tige: S({ color: 0x3f7a2a, roughness: .7 }), fleur: S({ color: 0xffffff, roughness: .6 }), feuille: S({ color: 0x4f8c34, roughness: .6, side: THREE.DoubleSide }) }); }
// le décor des tables : chaque pièce est une instance (quelques maillages pour toute la salle) ; une pièce qui vole a sa propre matrice
function couvertsGB(scene, poses, TH) { const m = matsGB(), Y = TH + .025, items = [], kinds = [];
  const kind = (geo, mat, n) => { const im = new THREE.InstancedMesh(geo, mat, n); im.castShadow = true; im.receiveShadow = true; scene.add(im); const k = { im, n: 0 }; kinds.push(k); return k; };
  const nt = poses.length, KA = kind(new THREE.CylinderGeometry(.12, .1, .018, 22), m.porcelaine, nt * 4), KF = kind(new THREE.BoxGeometry(.018, .006, .19), m.argent, nt * 8),
    KV = kind(new THREE.CylinderGeometry(.035, .025, .13, 12, 1, true), m.verre, nt * 4), KS = kind(new THREE.BoxGeometry(.16, .008, .16), new THREE.MeshStandardMaterial({ color: 0xc23a3a, roughness: .8 }), nt * 4),
    KO = kind(new THREE.CylinderGeometry(.045, .035, .13, 14), m.vase, nt), KT = kind(new THREE.CylinderGeometry(.005, .005, .2, 4), m.tige, nt * 8), KL = kind(new THREE.SphereGeometry(.035, 10, 8), m.fleur, nt * 8),
    KE = kind(new THREE.PlaneGeometry(.06, .025), m.feuille, nt * 6);
  const coul = [0xd8243a, 0xf5c51b, 0xf28bb5, 0xffffff, 0xff7a1a, 0x9a4bd6], c = new THREE.Color();
  const pose = (k, x, y, z, ry = 0, rx = 0, rz = 0, table = -1, couleur) => { const it = { k, i: k.n++, p: new THREE.Vector3(x, y, z), q: new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, "YXZ")), table, v: null };
    if (couleur != null) k.im.setColorAt(it.i, c.setHex(couleur)); items.push(it); majPiece(it); return it; };
  poses.forEach(([x, z], t) => {
    for (const sx of [-.42, .42]) for (const sz of [-1, 1]) { const zc = z + sz * .28, r = sz > 0 ? 0 : Math.PI;
      pose(KA, x + sx, Y + .009, zc, 0, 0, 0, t); pose(KS, x + sx + sz * .02, Y + .02, zc + sz * .02, .5, 0, 0, t);
      pose(KF, x + sx - .16 * (sz > 0 ? 1 : -1), Y + .004, zc, r, 0, 0, t); pose(KF, x + sx + .16 * (sz > 0 ? 1 : -1), Y + .004, zc, r, 0, 0, t);
      pose(KV, x + sx + .13 * (sz > 0 ? 1 : -1), Y + .065, zc - sz * .14, 0, 0, 0, t); }
    pose(KO, x, Y + .065, z, 0, 0, 0, t);
    for (let f = 0; f < 8; f++) { const a = f / 8 * Math.PI * 2 + t, r = f ? .04 : 0, inc = f ? .28 : 0;
      pose(KT, x + Math.cos(a) * r * .6, Y + .2, z + Math.sin(a) * r * .6, -a, 0, inc, t);
      pose(KL, x + Math.cos(a) * r * 1.4, Y + .3 - (f ? .015 : -.01), z + Math.sin(a) * r * 1.4, 0, 0, 0, t, coul[(f + t) % coul.length]);
      if (f < 6) pose(KE, x + Math.cos(a) * .05, Y + .15, z + Math.sin(a) * .05, -a, -.6, 0, t); } });
  for (const k of kinds) { k.im.count = k.n; k.im.instanceMatrix.needsUpdate = true; if (k.im.instanceColor) k.im.instanceColor.needsUpdate = true; }
  return { items, kinds }; }
let _mGB = null, _uGB = null;
function majPiece(it) { if (!_mGB) { _mGB = new THREE.Matrix4(); _uGB = new THREE.Vector3(1, 1, 1); } if (it.k) { it.k.im.setMatrixAt(it.i, _mGB.compose(it.p, it.q, it.s || _uGB)); it.k.im.instanceMatrix.needsUpdate = true; } else { it.o.position.copy(it.p); it.o.quaternion.copy(it.q); if (it.s) it.o.scale.copy(it.s); } }
// le buffet : nappe blanche à jupe rouge plissée, et dessus de quoi nourrir un régiment
function buffetGB(scene) { const B = MESS_GB, m = matsGB(), L2 = B.BX1 - B.BX0, cxB = (B.BX0 + B.BX1) / 2, S = (o) => new THREE.MeshStandardMaterial(o), mets = [];
  const jupe = tex(toile(512, 128, (x, w, h) => { const g = x.createLinearGradient(0, 0, 32, 0); g.addColorStop(0, "#8e1620"); g.addColorStop(.5, "#c7303a"); g.addColorStop(1, "#8e1620"); x.fillStyle = g; for (let k = 0; k < w; k += 32) { x.save(); x.translate(k, 0); x.fillRect(0, 0, 32, h); x.restore(); }
    x.fillStyle = "#f4d77a"; x.fillRect(0, 0, w, 7); }), 6, 1);
  const g0 = new THREE.Group(); scene.add(g0);
  const box = (sx, sy, sz, mat, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(sx, sy, sz), mat); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; g0.add(o); return o; };
  box(L2, .04, B.BD, S({ color: 0xfdfcf8, roughness: .8 }), cxB, B.TOP - .02, B.BZ);
  box(L2, B.TOP - .04, .02, S({ map: jupe, roughness: .8 }), cxB, (B.TOP - .04) / 2, B.BZ + B.BD / 2);
  for (const s of [-1, 1]) box(.02, B.TOP - .04, B.BD, S({ map: jupe, roughness: .8 }), cxB + s * L2 / 2, (B.TOP - .04) / 2, B.BZ);
  const Y = B.TOP, mk = (x, z, f) => { const g = new THREE.Group(); f(g); g.position.set(x, Y, z); g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); scene.add(g);
    const it = { o: g, p: g.position.clone(), q: g.quaternion.clone(), v: null }; mets.push(it); return it; };
  const add = (g, geo, mat, x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) => { const o = new THREE.Mesh(geo, mat); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.scale.set(sx, sy, sz); g.add(o); return o; };
  const plat = (g, r = .26) => add(g, new THREE.CylinderGeometry(r, r * .9, .02, 28), m.argent, 0, .01, 0);
  const roti = S({ color: 0x9a4a16, roughness: .32, metalness: .05 }), pain = S({ color: 0xd59a4a, roughness: .7 }), fromage = S({ color: 0xf2c94c, roughness: .55 }), brie = S({ color: 0xf6f0dc, roughness: .8 });
  const fruits = [0xff8c1a, 0xd8262e, 0x8cc63f, 0xf7d31c, 0xff8c1a, 0xd8262e], raisin = S({ color: 0x5b2a6e, roughness: .3 }), vin = S({ color: 0x163a1e, roughness: .15, metalness: .2 }), etiquette = S({ color: 0xf1e6c8, roughness: .8 });
  const creme = S({ color: 0xfff6ea, roughness: .5 }), rose = S({ color: 0xf6b8c8, roughness: .5 }), cerise = S({ color: 0xc8102e, roughness: .2 }), jambon = S({ color: 0xe8908a, roughness: .45 }), salade = S({ color: 0x5fae3a, roughness: .6 }), saladier = S({ color: 0xf7f7f2, roughness: .2 });
  const z = B.BZ, zf = B.BZ + .12, zb = B.BZ - .15;
  const dinde = (x) => mk(x, z, g => { plat(g, .3); add(g, new THREE.SphereGeometry(.18, 20, 14), roti, 0, .13, 0, 0, 0, 0, 1.25, .75, 1); for (const s of [-1, 1]) { add(g, new THREE.CapsuleGeometry(.05, .12, 6, 10), roti, .17, .1, s * .09, 0, 0, 1.2); add(g, new THREE.CylinderGeometry(.012, .012, .06, 6), brie, .27, .14, s * .09, 0, 0, 1.2); }
    for (let k = 0; k < 6; k++) add(g, new THREE.SphereGeometry(.035, 8, 6), fruits[k % 2 ? 0 : 1] === 0 ? roti : S({ color: k % 2 ? 0xff8c1a : 0x7aa83c }), Math.cos(k) * .24, .04, Math.sin(k) * .24); });
  const corbeille = (x, zz) => mk(x, zz, g => { add(g, new THREE.SphereGeometry(.17, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), S({ color: 0xb7834a, roughness: .8, side: THREE.DoubleSide }), 0, .17, 0);
    for (let k = 0; k < 9; k++) { const a = k * 2.4, r = k < 6 ? .1 : .03; add(g, new THREE.SphereGeometry(.05, 12, 10), S({ color: fruits[k % fruits.length], roughness: .35 }), Math.cos(a) * r, .14 + (k < 6 ? 0 : .07), Math.sin(a) * r); }
    for (let k = 0; k < 10; k++) add(g, new THREE.SphereGeometry(.022, 8, 6), raisin, .12 + (k % 3) * .025, .13 - Math.floor(k / 3) * .03, .08 + (k % 2) * .02); });
  const baguettes = (x) => mk(x, zb, g => { for (let k = 0; k < 4; k++) add(g, new THREE.CapsuleGeometry(.035, .5, 6, 10), pain, (k - 1.5) * .07, .04 + (k % 2) * .05, 0, 0, 0, Math.PI / 2 + (k - 1.5) * .12); });
  const fromages = (x) => mk(x, zf, g => { add(g, new THREE.CylinderGeometry(.22, .22, .02, 6), S({ color: 0x8a5a2e, roughness: .6 }), 0, .01, 0); add(g, new THREE.CylinderGeometry(.11, .11, .07, 18, 1, false, 0, 1.4), fromage, -.06, .055, 0);
    add(g, new THREE.CylinderGeometry(.09, .09, .04, 20), brie, .09, .04, .05); add(g, new THREE.BoxGeometry(.09, .06, .06), S({ color: 0xe8d9a0, roughness: .7 }), .05, .05, -.1); for (let k = 0; k < 6; k++) add(g, new THREE.SphereGeometry(.018, 8, 6), raisin, -.12 + k * .02, .03, .14); });
  const gateau = (x) => mk(x, z, g => { plat(g, .28); [[.24, .14, creme], [.18, .12, rose], [.12, .11, creme]].reduce((y, [r, h, mt]) => { add(g, new THREE.CylinderGeometry(r, r, h, 28), mt, 0, y + h / 2, 0); for (let k = 0; k < 12; k++) add(g, new THREE.SphereGeometry(.018, 8, 6), creme, Math.cos(k / 12 * 6.28) * r, y + h, Math.sin(k / 12 * 6.28) * r); return y + h; }, .02);
    for (let k = 0; k < 5; k++) add(g, new THREE.SphereGeometry(.025, 10, 8), cerise, Math.cos(k * 1.26) * .07, .43, Math.sin(k * 1.26) * .07); });
  const bouteilles = (x) => mk(x, zb, g => { for (let k = 0; k < 3; k++) { const bx = (k - 1) * .1; add(g, new THREE.CylinderGeometry(.036, .036, .22, 14), vin, bx, .11, 0); add(g, new THREE.CylinderGeometry(.012, .03, .1, 12), vin, bx, .27, 0); add(g, new THREE.CylinderGeometry(.037, .037, .08, 14, 1, true), etiquette, bx, .1, 0); } });
  const canapes = (x) => mk(x, zf, g => { add(g, new THREE.BoxGeometry(.42, .02, .26), m.argent, 0, .01, 0); const cs = [0xf0c27a, 0xe25a5a, 0x7cb342, 0xffe08a, 0x6d4c41];
    for (let i = 0; i < 6; i++) for (let j = 0; j < 3; j++) { add(g, new THREE.BoxGeometry(.05, .02, .05), pain, -.17 + i * .068, .03, -.08 + j * .08); add(g, new THREE.SphereGeometry(.02, 8, 6), S({ color: cs[(i + j) % cs.length], roughness: .4 }), -.17 + i * .068, .045, -.08 + j * .08, 0, 0, 0, 1, .5, 1); } });
  const jambonP = (x) => mk(x, z, g => { plat(g, .26); add(g, new THREE.SphereGeometry(.16, 18, 14), jambon, 0, .12, 0, 0, 0, .3, 1.3, .8, .9); add(g, new THREE.CylinderGeometry(.025, .03, .16, 8), brie, .24, .17, 0, 0, 0, 1.1);
    for (let k = 0; k < 5; k++) add(g, new THREE.CylinderGeometry(.08, .08, .01, 16), jambon, -.12 + k * .06, .03, .16, .3); });
  const saladeP = (x) => mk(x, zf, g => { add(g, new THREE.SphereGeometry(.16, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), S({ color: 0xf7f7f2, roughness: .2, side: THREE.DoubleSide }), 0, .16, 0); void saladier;
    for (let k = 0; k < 12; k++) add(g, new THREE.SphereGeometry(.05, 8, 6), salade, Math.cos(k * 2.4) * .09, .13 + (k % 3) * .015, Math.sin(k * 2.4) * .09, 0, 0, 0, 1, .5, 1);
    for (let k = 0; k < 5; k++) add(g, new THREE.SphereGeometry(.025, 8, 6), cerise, Math.cos(k * 1.3) * .06, .16, Math.sin(k * 1.3) * .06); });
  const chauffe = (x) => mk(x, zb, g => { add(g, new THREE.BoxGeometry(.5, .1, .3), m.argent, 0, .12, 0); add(g, new THREE.CylinderGeometry(.15, .15, .5, 20, 1, false, 0, Math.PI), m.argent, 0, .17, 0, 0, 0, Math.PI / 2, 1, 1, .6);
    for (const s of [-1, 1]) add(g, new THREE.BoxGeometry(.02, .07, .26), m.argent, s * .23, .035, 0); });
  const pyramide = (x) => mk(x, zf, g => { for (let n = 3, y = 0; n > 0; n--, y += .11) for (let i = 0; i < n; i++) add(g, new THREE.CylinderGeometry(.03, .022, .1, 12, 1, true), m.verre, (i - (n - 1) / 2) * .075, y + .05, 0); });
  // de gauche à droite, en rangs serrés
  const menu = [chauffe, dinde, fromages, baguettes, corbeille, canapes, bouteilles, jambonP, saladeP, chauffe, gateau, canapes, bouteilles, dinde, corbeille, fromages, baguettes, pyramide, jambonP, saladeP, chauffe, corbeille, canapes, bouteilles];
  menu.forEach((f, k) => { const x = B.BX0 + .35 + k * (L2 - .7) / (menu.length - 1); if (f === corbeille) { corbeille(x, zf); corbeille(x + .18, zb); } else f(x); });
  return { g0, mets }; }
// une flaque de slime (au sol, sur une nappe, ou collée au mur, où elle coule), et ce qui gicle autour
function slimeGB(S, x, y, z, nx = 0, ny = 1, nz = 0, taille = .9) { const X = fxGB(); X.bave.poser(x, y, z, nx, ny, nz, taille * 1.25); X.go.jet(x + nx * .1, y + ny * .1, z + nz * .1, { n: 16, c: 0x4fb814, v: 1.5, vx: nx * 1.4, vy: ny * 1.6 + .5, vz: nz * 1.4, vie: 1, taille: .036 }); sonBruit(.18, 380, .16); }
function messGB() { const L = M.L; if (!L || !L.tablesMess || L.gbMess) return; const B = MESS_GB, scene = M.scene;
  const dec = couvertsGB(scene, L.tablesMess, L.tableMess.TH), buf = buffetGB(scene);
  // le buffet barre le fond de la salle
  const o = L.limitesNiv; L.limitesNiv = (x, z, lv) => o(x, z, lv) && (lv || !(x > B.BX0 - .3 && x < B.BX1 + .3 && z < B.BZ + B.BD / 2 + .3));
  const gl = MD.ectos.glouton(scene), lum = new THREE.PointLight(0x7dff4a, 3.2, 7, 1.6), lumP = new THREE.PointLight(0xdfeaff, 0, 9, 1.5); scene.add(lum, lumP);   // (lumP : la lumière du piège, déjà là)
  const S = L.gbMess = { dec, buf, gl, sp: { position: gl.G.position }, lum, lumP, vol: [], pos: new THREE.Vector3(-1, 2.2, B.Z0 - 1.2), vit: new THREE.Vector3(), cible: null, attente: 0, tables: new Set(), dernierMur: new THREE.Vector3(99, 0, 99), murT: 0, mange: [], t: 0, cri: 0, goutT: 0 };
  gl.G.position.copy(S.pos); fxGB(); return S; }
function voleGB(S, it, force = 1) { if (it.v || it.mange) return; const a = Math.random() * 6.28; it.v = new THREE.Vector3(Math.cos(a) * (1 + Math.random() * 2.2) * force, (2.4 + Math.random() * 2.2) * force, Math.sin(a) * (1 + Math.random() * 2.2) * force);
  it.w = new THREE.Vector3((Math.random() - .5) * 14, (Math.random() - .5) * 14, (Math.random() - .5) * 14); S.vol.push(it); }
// Slimer renverse une table : les couverts et le bouquet volent, les chaises valsent, et du slime sur la nappe (ou par terre)
function saccagerGB(S, t) { const L = M.L, T = L.tableMess; if (S.tables.has(t)) return; S.tables.add(t); const [x, z] = L.tablesMess[t];
  for (const it of S.dec.items) if (it.table === t) voleGB(S, it, .8);
  const renverse = Math.random() < .55;
  if (renverse) T.table(t, T.mk(x + (Math.random() - .5) * .5, T.TD / 2 + .06, z + (Math.random() - .5) * .5, (Math.random() - .5) * .9, Math.random() < .5 ? Math.PI / 2 : -Math.PI / 2));
  else T.table(t, T.mk(x + (Math.random() - .5) * .25, 0, z + (Math.random() - .5) * .25, (Math.random() - .5) * .5));
  for (let c = 0; c < 4; c++) { const a = Math.random() * 6.28, r = .8 + Math.random() * 1.1, couche = Math.random() < .6;
    T.chaise(t * 4 + c, couche ? T.mk(x + Math.cos(a) * r, .21, z + Math.sin(a) * r, Math.random() * 6.28, Math.random() < .5 ? Math.PI / 2 : 0, Math.random() < .5 ? 0 : Math.PI / 2) : T.mk(x + Math.cos(a) * r, 0, z + Math.sin(a) * r, Math.random() * 6.28)); }
  if (renverse) slimeGB(S, x + (Math.random() - .5), 0, z + (Math.random() - .5)); else slimeGB(S, x + (Math.random() - .5) * .6, T.TH + .03, z + (Math.random() - .5) * .3, 0, 1, 0, .75);
  sonBruit(.35, 900, .3); }
function animerSlimer(dt, now) { const L = M.L, S = L && L.gbMess; if (!S) return; const B = MESS_GB; S.t += dt;
  // les pièces qui volent : la pesanteur, un rebond, puis elles restent où elles tombent
  for (let k = S.vol.length - 1; k >= 0; k--) { const it = S.vol[k]; it.v.y -= 9.8 * dt; it.p.addScaledVector(it.v, dt);
    const e = new THREE.Euler(it.w.x * dt, it.w.y * dt, it.w.z * dt); it.q.multiply(new THREE.Quaternion().setFromEuler(e));
    if (it.p.x < B.X0 + .2 || it.p.x > B.X1 - .2) { it.v.x *= -.4; it.p.x = Math.max(B.X0 + .2, Math.min(B.X1 - .2, it.p.x)); } if (it.p.z < B.Z0 + .2) { it.v.z *= -.4; it.p.z = B.Z0 + .2; }
    if (it.p.y < .03) { it.p.y = .03; it.v.y = -it.v.y * .3; it.v.x *= .5; it.v.z *= .5; it.w.multiplyScalar(.4); if (it.v.length() < .35) { S.vol.splice(k, 1); it.v = null; } }
    majPiece(it); }
  // ce qu'il avale : aspiré vers sa bouche, et plus rien
  for (let k = S.mange.length - 1; k >= 0; k--) { const it = S.mange[k]; it.u += dt * 1.6; it.p.lerp(S.pos.clone().add(new THREE.Vector3(0, -.05, 0)), Math.min(1, dt * 6)); it.s = new THREE.Vector3(1, 1, 1).multiplyScalar(Math.max(.01, 1 - it.u));
    majPiece(it); if (it.u >= 1) { S.mange.splice(k, 1); if (it.o) M.scene.remove(it.o); } }
  // sa course (à bout de forces : il ne bouge plus, retenu par les faisceaux)
  if (S.fige) { S.cible = null; S.vit.set(0, 0, 0); S.pos.lerp(S.fige, Math.min(1, dt * (S.capt ? 8 : 1.5))); }
  else { if (!S.cible || S.attente > 0) { S.attente -= dt;
    if (!S.cible || S.attente <= 0 && S.arrive) { S.arrive = false; const r = Math.random(), libres = L.tablesMess.map((_, i) => i).filter(i => !S.tables.has(i)), restes = S.buf.mets.filter(it => !it.mange && !it.v);
      if (S.script && S.script.length) { const c = S.script.shift(); S.cible = c; }
      else if (restes.length && r < .35) { const it = restes[Math.floor(Math.random() * restes.length)]; S.cible = { x: it.p.x, y: 1.5, z: B.BZ + .7, buffet: true }; }
      else if (libres.length && r < .8) { const i = libres[Math.floor(Math.random() * libres.length)]; S.cible = { x: L.tablesMess[i][0], y: 1.35, z: L.tablesMess[i][1], table: i }; }
      else { const murs = [[B.X0 + .7, 1.4 + Math.random() * 1.5, -9 + Math.random() * 15], [B.X1 - .7, 1.4 + Math.random() * 1.5, -9 + Math.random() * 15], [-8 + Math.random() * 12, 1.8 + Math.random(), B.Z0 + .7]]; const w = murs[Math.floor(Math.random() * 3)]; S.cible = { x: w[0], y: w[1], z: w[2] }; } } }
  if (S.cible && !(S.attente > 0)) { const c = S.cible, d = new THREE.Vector3(c.x - S.pos.x, c.y - S.pos.y, c.z - S.pos.z), l = d.length(), vmax = (S.rapide ? 4.2 : 3.0) * (S.combat ? 1.35 : 1);
    const v = l > .01 ? d.multiplyScalar(Math.min(vmax, l * 2.2) / l) : d; S.vit.lerp(v, Math.min(1, dt * 2.5));
    if (l < .3) { S.arrive = true; S.attente = (c.buffet ? 1.6 : c.table != null ? .5 : .4) * (S.combat ? 2 : 1);   // (au combat : il s'attarde un peu, c'est là qu'on peut le toucher)
      if (c.buffet) { const pres = S.buf.mets.filter(it => !it.mange && !it.v && Math.abs(it.p.x - S.pos.x) < 1.6).sort((a, b) => Math.abs(a.p.x - S.pos.x) - Math.abs(b.p.x - S.pos.x));
        pres.slice(0, 2).forEach(it => { it.mange = true; it.u = 0; S.mange.push(it); }); pres.slice(2, 4).forEach(it => voleGB(S, it, 1.1)); S.miam = 1.2; slimeGB(S, S.pos.x + (Math.random() - .5) * .6, B.TOP + .01, B.BZ + .1, 0, 1, 0, .7); sonBruit(.4, 300, .3); if (Math.random() < .6) criSlimer(.8); }
      if (c.table != null) saccagerGB(S, c.table);
      S.cible = c.apres ? (c.apres(), null) : null; } } }
  S.pos.addScaledVector(S.vit, dt); S.pos.x = Math.max(B.X0 + .5, Math.min(B.X1 - .5, S.pos.x)); S.pos.y = Math.max(.9, Math.min(4.2, S.pos.y));
  // en passant : il saccage les tables qu'il frôle, et colle du slime aux murs qu'il longe
  L.tablesMess.forEach(([x, z], i) => { if (!S.tables.has(i) && S.pos.y < 2.1 && Math.hypot(S.pos.x - x, S.pos.z - z) < .9) saccagerGB(S, i); });
  if (S.pos.z > B.Z0 + .1) { const mur = S.pos.x - B.X0 < 1.0 ? [B.X0 + .075, S.pos.y, S.pos.z, 1, 0, 0] : B.X1 - S.pos.x < 1.0 ? [B.X1 - .09, S.pos.y, S.pos.z, -1, 0, 0] : S.pos.z - B.Z0 < 1.0 ? [S.pos.x, S.pos.y, B.Z0 + .075, 0, 0, 1] : null;
    if (mur && S.t - S.murT > .35 && S.dernierMur.distanceTo(new THREE.Vector3(mur[0], mur[1], mur[2])) > 1.1) { S.murT = S.t; S.dernierMur.set(mur[0], mur[1], mur[2]); slimeGB(S, mur[0], Math.max(.5, mur[1] - .2 - Math.random() * .6), mur[2], mur[3], mur[4], mur[5], 1.1); } }
  S.miam = Math.max(0, (S.miam || 0) - dt); S.cri = Math.max(0, (S.cri || 0) - dt);
  S.criT = (S.criT == null ? 3 : S.criT) - dt; if (S.criT <= 0 && !S.capFin) { S.criT = 3.5 + Math.random() * 5; criSlimer(.7); }   // (il glousse, de temps en temps)
  S.gl.maj({ x: S.pos.x, y: S.pos.y, z: S.pos.z, vit: S.vit, miam: S.miam, capt: S.capFin ? 1 : S.capt || 0, touche: S.touche, regard: S.regard || M.camera.position, cri: S.cri, face: true }, dt, now);
  const X = fxGB(), g = S.gl.G.position; S.goutT -= dt; if (S.goutT <= 0 && !S.capFin && !S.capt) { const v = S.vit.length(); S.goutT = .09 + Math.random() * .16 / (.4 + v * .3); X.go.jet(g.x, g.y - .55, g.z, { n: 2, c: 0x58c01a, v: .35, vx: S.vit.x * .3, vy: 0, vz: S.vit.z * .3, vie: 1.1, taille: .03, dis: .35 }); if (Math.random() < .10 && S.pos.z > B.Z0 + .4) X.bave.poser(g.x, 0, g.z, 0, 1, 0, .35 + Math.random() * .3, .4); }   // (il goutte partout où il passe)
  if (S.miam > 0 && Math.random() < dt * 30) X.go.jet(g.x + S.vit.x * .1, g.y - .1, g.z - .5, { n: 4, c: [0xd59a4a, 0xf2c94c, 0xc8102e, 0x9a4a16][Math.floor(Math.random() * 4)], v: 1.8, vy: 1.4, vie: 1.1, taille: .03 });   // (les miettes)
  S.lum.position.copy(g); S.lum.intensity = S.capFin ? 0 : 2.6 + Math.sin(now / 90) * .5; }
/* ----- l'arrivée de l'Ecto-1 : on touche la plaque du car, et la cinématique se joue dans la cour d'honneur « rien qu'à soi » (gb-cour) -----
   la voiture entre par le porche, gyrophares rouges et bleus, sirène, et s'arrête à côté de nous ; les quatre en descendent */
// la sirène de l'Ecto-1 (le vrai son) : elle hurle pendant que la voiture entre, puis s'éteint en fondu
function sireneGB(on) { if (!M) return; let a = M.sirGB;
  if (on) { if (!a) { a = M.sirGB = new Audio("sons/gb-sirene.mp3"); } clearInterval(a.fondu); a.currentTime = 0; a.volume = .85; a.play().catch(() => {}); return; }
  if (!a || a.paused) return; clearInterval(a.fondu); a.fondu = setInterval(() => { a.volume = Math.max(0, a.volume - .05); if (a.volume <= 0) { clearInterval(a.fondu); a.pause(); } }, 100); }
function obstacleEcto(L) { if (L.gbObstacle) return; L.gbObstacle = true; const lim = L.limites; L.limites = (x, z) => lim(x, z) && !(Math.abs(x - GARE_GB[0]) < 1.4 && Math.abs(z - GARE_GB[1]) < 3.5); }   // (on ne passe pas au travers de l'Ecto-1 garée)
function cineArriveeGB() { const moi = M.gens.get(M.moiNum), E = M.L.ecto1; if (!moi || !E || M.cine) return; M.L.gbIntro = true; M.gbSirCoupee = false; M.gbChef = true; M.cineSeul = CHEF_GB;
  moi.cible = null; moi.chemin = []; const mp = moi.g.position.clone(), nom = prenomSH();
  const [sx, sz] = GARE_GB, P0 = [0, 30], P1 = [0, sz + 10], P2 = [sx, sz], ROUTE = 8.5;   // (bien au milieu du porche, puis elle se range doucement)
  const bez = u => { const a = (1 - u) * (1 - u), b = 2 * u * (1 - u), c = u * u; return [a * P0[0] + b * P1[0] + c * P2[0], a * P0[1] + b * P1[1] + c * P2[1], 2 * (1 - u) * (P1[0] - P0[0]) + 2 * u * (P2[0] - P1[0]), 2 * (1 - u) * (P1[1] - P0[1]) + 2 * u * (P2[1] - P1[1])]; };
  E.visible = true; E.position.set(0, 0, 30); E.rotation.y = Math.PI / 2; sireneGB(true); sonBruit(2.2, 260, .35); musiqueGB(true, "gb-arrivee");   // (l'instrumental du film, jusqu'à l'entrée au mess)
  // ils se rangeront face à nous, entre la voiture et nous
  const ux = sx - 1.0 - mp.x, uz = sz - mp.z, ud = Math.hypot(ux, uz) || 1, dx = ux / ud, dz = uz / ud, px = -dz, pz = dx, rc = Math.min(2.3, ud * .6), cx = mp.x + dx * rc, cz = mp.z + dz * rc;
  oterGB(); const X = fxGB(), K = camGB(PV3(-2.9, .42, 12.2), PV3(0, 1, 26), 40), cen = PV3(cx, 1.2, cz);
  const S = M.gbScene = { L: M.L, persos: GB.map(([c, n]) => { const p = creerGB(c, n, sx, sz); p.visible = false; p.place = [sx, sz]; return p; }) };
  S.persos.forEach((p, k) => { p.place = viserLibre(cx + px * (k - 1.5) * .95, cz + pz * (k - 1.5) * .95); });
  const [EG, RA, VE, WI] = S.persos; let chef = null;
  const etapes = []; let t = ROUTE * 1000 + 900; const a = (f, apres = 0) => { etapes.push([t, f]); t += apres; };
  // les portières : les deux de devant, puis les deux de derrière (côté cour et côté voûte)
  const portes = [[.42, -1.35], [.42, 1.35], [-.75, -1.35], [-.75, 1.35]];
  S.persos.forEach((p, k) => a(() => { const w = posEcto(E, portes[k][0], portes[k][1]); const w0 = posEcto(E, portes[k][0], Math.sign(portes[k][1]) * .55); p.x = w0.x; p.z = w0.z; p.visible = true; p.vit = 1.7; sonBruit(.1, 1600, .25); if (E.userData.portes) E.userData.portes[k].but = 1; setTimeout(() => { if (E.userData.portes) { E.userData.portes[k].but = 0; sonBruit(.12, 500, .3); } }, 1700);
    if (portes[k][1] > 0) { const c1 = posEcto(E, portes[k][0], 2.4), c2 = posEcto(E, 4.0, 2.4), c3 = posEcto(E, 4.0, -1.7); p.cible = [w.x, w.z]; p.chemin = [[c1.x, c1.z], [c2.x, c2.z], [c3.x, c3.z], p.place]; }   // (côté droit : il fait le tour par l'avant, sans traverser la voiture)
    else { p.cible = [w.x, w.z]; p.chemin = [p.place]; } }, 520));
  a(() => { const q = PV3(mp.x + dx * .55 + px * .5, .42, mp.z + dz * .55 + pz * .5); K.couper(q, PV3(cx, 1.25, cz), 50); K.aller(q.clone().addScaledVector(PV3(dx, 0, dz), -.25), PV3(cx, 1.2, cz), 44, .5, 1); }, 2600);   // (tous les quatre marchent vers nous, vus du ras du pavé)
  let nPl = 0; const ligne = (p, txt, large) => a(() => { M.gbParle = p; direGB(p, txt); for (const q of S.persos) q.regard = null; nPl++;
    if (large) { const s = nPl % 2 ? 1 : -1, q = PV3(cx - dx * 2.1 + px * 1.5 * s, 1.45, cz - dz * 2.1 + pz * 1.5 * s); K.couper(q, PV3(cx, 1.3, cz), 42); K.aller(q.clone().lerp(PV3(cx, 1.4, cz), .22), PV3(p.x, 1.4, p.z), 36, .4, .7); } else planGB(K, p, nPl % 2 ? 1 : -1); }, dureeLigne(txt) + 300);
  ligne(VE, "Bon. D'après le standard, il y aurait un gros truc vert qui fait peur à tout le voisinage. Gluant, affamé, et très mal élevé. Mon genre de client, quoi.");
  ligne(RA, "Une apparition de classe 5, mobile, à forte manifestation ectoplasmique ! Ça, les gars, c'est du sérieux !");
  ligne(EG, "Les relevés du PKE sont hors norme. Et je rappelle une chose : il ne faut jamais croiser les effluves.", true);
  ligne(WI, "Du moment que c'est payé… Moi, je suis juste là pour le salaire.");
  // le chef de poste arrive, d'un bon pas
  a(() => { const P = (M.ctx.pnj && M.ctx.pnj()) || {}, d0 = viserLibre(mp.x - 7, mp.z + 7);
    chef = ajouterAncien({ numero: CHEF_GB, nom: P.nom || "Le chef de poste", tenue: P.tenue || "garde", couleur: P.couleur || "#1c2541", bas: P.bas, pieds: P.pieds, reglage: P.reglage || null, teteUrl: P.tete_v ? M.ctx.urlTetePNJ(P.tete_v) : "images/pere-tete.png", pnj: true, x: d0[0], z: d0[1] });
    if (chef) { chef.rapide = true; const v = viserLibre(mp.x - dx * 1.4 - px * 1.6, mp.z - dz * 1.4 - pz * 1.6); viser(chef, v[0], v[1]); } M.gbParle = chef; const q = PV3(cx + px * .5, 1.35, cz + pz * .5); K.couper(q, PV3(mp.x - dx * 1.4, 1.2, mp.z - dz * 1.4), 46); K.aller(q.clone().addScaledVector(PV3(dx, 0, dz), -.4), PV3(mp.x - dx * 1.4 - px * 1.3, 1.2, mp.z - dz * 1.4 - pz * 1.3), 38, .5, .9); }, 3600);   // (à côté de nous, du côté opposé à la voiture)
  for (const txt of ["Ah ! Vous voilà enfin arrivés !", "Il faut attraper cette chose, et vite ! Elle est au mess : elle casse tout, et elle mange tout. Le buffet, les réserves… tout y passe !", "Et le Président de la République doit arriver d'une minute à l'autre… Alors faites vite, je vous en prie !"])
    a(() => { if (chef) { M.gbParle = chef; dire(CHEF_GB, txt); M.gbDit = { p: chef, fin: performance.now() + dureeLigne(txt) }; nPl++; planGB(K, chef, nPl % 2 ? 1 : -1, 1.75, 36); } }, dureeLigne(txt) + 300);
  ligne(VE, "Le Président ? Pas de panique. On lui gardera une part du buffet… s'il en reste.");
  ligne(RA, `Et toi, ${nom}… tu as déjà vu nos films ?`);
  a(() => { M.gbParle = null; if (M.L.ecto1) brumeSH(M.L.ecto1.position.clone().setY(0), 4000); }, 2600);   // (le titre a déjà été joué, devant l'affiche)
  let i = 0, fini = false, clk = 0, prec = performance.now(), plan = 0, fumT = 0; chaufferGB();
  const finir = () => { if (fini) return; fini = true; M.gbParle = null; M.gbGare = true; M.cineSeul = null; sireneGB(false);
    voile("background:#05070a;opacity:0;transition:opacity .8s", 2600).getBoundingClientRect(); setTimeout(() => { if (!M || M.L !== L0) return; finCine(); M.gbChef = false; M.gbActe = 1; changerLieu("gb-mess", [0, LIGNE_GB], 0); }, 900); };
  const L0 = M.L; M.passerBtn = boutonPasser(() => { M.cine.maj = () => {}; setTimeout(() => { if (M && M.L === L0) finir(); }, 1200); });   /* (le titre a déjà été joué au Video Futur) */
  M.cine = { maj: now => { if (fini) return; const d = Math.min(50, Math.max(0, now - prec)); clk += d * (M.vite || 1); prec = now; gyroEcto(E, true, now);
    while (i < etapes.length && clk >= etapes[i][0]) { etapes[i][1](); i++; } if (i >= etapes.length) { finir(); return; }
    const u = Math.min(1, clk / 1000 / ROUTE), s = 1 - Math.pow(1 - u, 2.2), [ex, ez, tx, tz] = bez(s);   // (elle freine en arrivant)
    if (u < 1) { E.position.set(ex, 0, ez); E.rotation.y = Math.atan2(-tz, tx); } else if (!M.gbSirCoupee) { M.gbSirCoupee = true; obstacleEcto(M.L); setTimeout(() => sireneGB(false), 2500); }
    // la caméra : au ras du pavé, elle entre dans la cour et nous passe devant ; puis elle freine face à nous ; puis la calandre, en gros
    const dt = d / 1000, ts = clk / 1000; if (E.userData.portes) for (const p of E.userData.portes) { p.o += ((p.but || 0) - p.o) * (1 - Math.exp(-dt * 7)); p.g.rotation.y = p.s * p.o * 1.05; }
    if (u < 1) { const v = Math.hypot(tx, tz) * Math.pow(1 - u, 1.2) * 2.2 / ROUTE; if (E.userData.roues) for (const w of E.userData.roues) w.rotation.z -= v * dt / .36;
      if (plan === 0) { K.viser(PV3(ex, .95, ez), 9); if (ts > 2.75) { plan = 1; K.couper(PV3(-4.6, .62, -4.2), PV3(ex, .9, ez), 38); K.aller(PV3(-3.0, .55, -4.4), PV3(ex, .9, ez), 34, .5, 8); } }
      else if (plan === 1) { K.viser(PV3(ex, .95, ez), 8); if (ts > 6.3) { plan = 2; K.couper(PV3(sx - 2.5, .5, sz - 6.6), PV3(sx, .85, sz - 2.2), 40); K.aller(PV3(sx - 1.0, .62, sz - 6.4), PV3(sx + .1, 1.0, sz - 1.5), 33, .55, .8); } }
      if ((fumT -= dt) < 0) { fumT = .09; const q = posEcto(E, -3.0, .55); X.bf.jet(q.x, .22, q.z, .5, { c: 0xb8bcc2, v: .25, vy: .35, vie: 1.6 }); if (u > .5 && u < .86) for (const s of [-1, 1]) { const w = posEcto(E, -1.9, s * .8); X.bf.jet(w.x, .12, w.z, .55, { c: 0xd8d6d2, v: .4, vy: .3, vie: 1.8 }); } } }
    else if (plan < 3) { plan = 3; for (let k = 0; k < 5; k++) { const q = posEcto(E, 3.2, (k - 2) * .35); X.bf.jet(q.x, .15, q.z, .7, { c: 0xcfd4da, v: .3, vy: .5, vie: 2.4 }); } K.couper(PV3(sx - 3.9, 1.05, sz - 4.3), PV3(sx - .7, 1.1, sz - .3), 44); K.aller(PV3(sx - 4.1, 1.25, sz - 3.2), PV3(sx - .7, 1.15, sz + .3), 40, .45, .8); }   // (les portières s'ouvrent)
    K.maj(dt, u > .1 && u < .4 ? .10 : 0, .8); } }; }

/* ----- le combat, au mess (gb-mess) : les quatre et nous, en ligne, vus de dos ; on vise Bouffe-tout du doigt, la lance crache son faisceau -----
   immobile, il est facile à toucher ; touché, il repart aussitôt ; en mouvement, c'est bien plus dur. Un tir manqué brûle ce qu'il touche.
   Il peut foncer sur nous et nous couvrir de slime : quatre vies. Sa jauge vide : le piège à fantômes */
const LIGNE_GB = 6.4, PV_GB = 95;
/* une flamme qui reste accrochée là où le faisceau a brûlé (un mur, une table, la guimauve) : elle danse, fume, puis s'éteint ; suit : ce qui la porte, s'il bouge */
function flammeGB(P, n, s = .5, vie = 7, suit = null) { const X = fxGB(); if (!X.feu) return; let i = X.fl.findIndex(f => !f); if (i < 0) { if (X.fl.length >= X.feu.N) return; i = X.fl.length; } const p = P.clone().addScaledVector(n, .06); X.fl[i] = { p: suit ? suit.worldToLocal(p) : p, suit, t: 0, vie: vie * (.8 + Math.random() * .6), s: s * (.8 + Math.random() * .5) }; }
const _pF = { v: null };
function animerFlammes(C, dt) { const X = fxGB(), v = _pF.v || (_pF.v = PV3(0, 0, 0)); if (X.feu) X.fl.forEach((f, i) => { if (!f) return; f.t += dt; if (f.t >= f.vie) { X.feu.poser(i, 0, -50, 0, 0); X.fl[i] = null; return; } v.copy(f.p); if (f.suit) f.suit.localToWorld(v); X.feu.poser(i, v.x, v.y, v.z, f.s * Math.min(1, f.t / .5) * Math.min(1, (f.vie - f.t) / 1.8)); }); }
function eteindreGB() { const X = fxGB(); if (X.feu) X.fl.forEach((f, i) => { if (f) X.feu.poser(i, 0, -50, 0, 0); }); X.fl.length = 0; }
function brulerGB(C, h, dir, cle = "") { if (!h || !h.face) return; const n = h.face.normal.clone();
  if (h.instanceId != null && h.object.getMatrixAt) { const m4 = new THREE.Matrix4(); h.object.getMatrixAt(h.instanceId, m4); n.transformDirection(m4); }
  n.transformDirection(h.object.matrixWorld); if (n.dot(dir) > 0) n.negate(); const X = fxGB(), P = h.point;
  X.et.jet(P.x, P.y, P.z, { n: 3, c: 0xffa648, v: 2.2, vx: n.x * 1.6, vy: n.y * 1.6 + .6, vz: n.z * 1.6, vie: .5, taille: .018 });   // (le bois et le plâtre crépitent)
  C.der = C.der || {}; if (C.der[cle] && C.der[cle].distanceTo(P) < .13) return; C.der[cle] = P.clone();   // (des traînées : les brûlures se suivent le long du faisceau qui balaie)
  X.br.poser(P.x, P.y, P.z, n.x, n.y, n.z, .34 + Math.random() * .26); if (Math.random() < .35) X.bf.jet(P.x + n.x * .1, P.y + .05, P.z + n.z * .1, .35, { c: 0x4a4642, v: .15, vy: .7, vie: 1.8 }); if (Math.random() < .14) flammeGB(P, n, .42); }
function rayonGB(C, cle, A, B2, f = 1) { let y = C.rayons.get(cle); if (!y) C.rayons.set(cle, y = MD.ectos.rayon(M.scene)); y.maj(A, B2, f); const X = fxGB(); if (Math.random() < .5) X.et.jet(B2.x, B2.y, B2.z, { n: 4, c: Math.random() < .3 ? 0x9cc4ff : 0xffa040, v: 3.2, vie: .4, taille: C.sp ? .045 : .020 }); }
function hudGB(C) { if (!C.hud) { const d = document.createElement("div"); d.style.cssText = "position:absolute;left:50%;top:8px;transform:translateX(-50%);z-index:7;width:min(78%,560px);pointer-events:none;font:900 12px 'Lato',sans-serif;color:#eaffd8;text-shadow:0 1px 2px #000;text-align:center";
    d.innerHTML = '<div class="nom">BOUFFE-TOUT</div><div style="margin-top:3px;height:14px;border:2px solid #0d2a06;border-radius:8px;background:rgba(0,0,0,.55);overflow:hidden"><div class="pv" style="height:100%;width:100%;background:linear-gradient(#a6ff5a,#3fa61a);transition:width .2s"></div></div><div class="vies" style="margin-top:5px;font-size:18px;letter-spacing:3px"></div>';
    M.ctx.conteneur.appendChild(d); C.hud = d; }
  if (C.nom) C.hud.querySelector(".nom").textContent = C.nom; C.hud.querySelector(".pv").style.width = Math.max(0, C.pv / (C.pvMax || PV_GB) * 100) + "%"; C.hud.querySelector(".vies").textContent = "❤️".repeat(Math.max(0, C.vies)) + "🤍".repeat(Math.max(0, 4 - C.vies)); }
// le thème de S.O.S. Fantômes : dès qu'on entre au mess, pendant qu'on regarde Bouffe-tout tout démolir, et tout le combat
// les musiques : le thème du film (l'arrivée au mess), « Cleanin' Up the Town » (le combat, dès le « FEU ! ») ; l'une s'efface quand l'autre part
function musiqueGB(on, fichier = "gb-theme") { if (!M) return; M.musGBs = M.musGBs || {};
  const fondre = a => { if (!a || a.paused) return; clearInterval(a.fondu); a.fondu = setInterval(() => { a.volume = Math.max(0, a.volume - .04); if (a.volume <= 0) { clearInterval(a.fondu); a.pause(); } }, 100); };
  if (!on) { for (const a of Object.values(M.musGBs)) fondre(a); return; }
  for (const [k, a] of Object.entries(M.musGBs)) if (k !== fichier) fondre(a);
  let a = M.musGBs[fichier]; if (!a) { a = M.musGBs[fichier] = new Audio(`sons/${fichier}.mp3`); a.loop = true; } clearInterval(a.fondu); if (a.paused) a.currentTime = 0; a.volume = .8; a.play().catch(() => {}); }
// les cris des monstres, fabriqués à la volée : Bouffe-tout (un couinement gluant qui glousse, des gargouillis) ; le Bibendum (un rugissement grave et rocailleux)
function criSlimer(force = 1) { { const S = M && M.L && M.L.gbMess; if (S) S.cri = .9; } try { actx = actx || new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return; } const t = actx.currentTime, d = .7 + Math.random() * .6;
  const o = actx.createOscillator(), vib = actx.createOscillator(), vg = actx.createGain(), g = actx.createGain(), f = actx.createBiquadFilter(); o.type = "sawtooth"; vib.frequency.value = 22 + Math.random() * 10; vg.gain.value = 60;
  const f0 = 260 + Math.random() * 120; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f0 * (2.4 + Math.random()), t + d * .35); o.frequency.exponentialRampToValueAtTime(f0 * .8, t + d);
  vib.connect(vg); vg.connect(o.frequency); f.type = "bandpass"; f.frequency.value = 1100; f.Q.value = 1.6; o.connect(f); f.connect(g); g.connect(actx.destination);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.13 * force, t + .05); g.gain.setValueAtTime(.13 * force, t + d * .7); g.gain.linearRampToValueAtTime(0, t + d); o.start(t); vib.start(t); o.stop(t + d + .05); vib.stop(t + d + .05);
  // les gargouillis : du bruit grave, haché en bulles
  const n = Math.floor(actx.sampleRate * d), b = actx.createBuffer(1, n, actx.sampleRate), dd = b.getChannelData(0); for (let i = 0; i < n; i++) dd[i] = (Math.random() * 2 - 1) * (Math.sin(i / actx.sampleRate * 2 * Math.PI * 18) > .2 ? 1 : .1);
  const src = actx.createBufferSource(), lp = actx.createBiquadFilter(), g2 = actx.createGain(); src.buffer = b; lp.type = "lowpass"; lp.frequency.value = 420; g2.gain.value = .22 * force; src.connect(lp); lp.connect(g2); g2.connect(actx.destination); src.start(t); }
function rugirSP(force = 1) { if (!M) return; const a = new Audio("sons/gb-rugissement.mp3"); a.volume = Math.min(1, .75 * force); a.playbackRate = .92 + Math.random() * .16; a.play().catch(() => {});   // (le vrai rugissement, un peu plus grave ou plus aigu à chaque fois)
  sonBruit(1.4, 140, .35 * force); }   // (et le grondement, dessous)
// le bruit des faisceaux : un bourdonnement électrique qui vibre, et des crépitements ; plus fort à plusieurs, et quand ça touche le monstre
function sonEffluves(n, touche) { if (!M) return; if (!n && !M.sonEff) return; try { actx = actx || new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return; }
  let S = M.sonEff;
  if (!S) { const o1 = actx.createOscillator(), o2 = actx.createOscillator(), lfo = actx.createOscillator(), lg = actx.createGain(); o1.type = "sawtooth"; o1.frequency.value = 92; o2.type = "square"; o2.frequency.value = 184.7; lfo.frequency.value = 13; lg.gain.value = 18; lfo.connect(lg); lg.connect(o1.frequency);
    const nb = actx.sampleRate * 2, b = actx.createBuffer(1, nb, actx.sampleRate), d = b.getChannelData(0); for (let i = 0; i < nb; i++) d[i] = (Math.random() * 2 - 1) * (Math.random() < .02 ? 1 : .22);   // (des étincelles : des pics de bruit)
    const src = actx.createBufferSource(); src.buffer = b; src.loop = true; const hp = actx.createBiquadFilter(); hp.type = "highpass"; hp.frequency.value = 1700;
    const bp = actx.createBiquadFilter(); bp.type = "bandpass"; bp.frequency.value = 900; bp.Q.value = .8; const gB = actx.createGain(), gC = actx.createGain(), g = actx.createGain(); gB.gain.value = .5; gC.gain.value = .5; g.gain.value = 0;
    o1.connect(bp); o2.connect(bp); bp.connect(gB); src.connect(hp); hp.connect(gC); gB.connect(g); gC.connect(g); g.connect(actx.destination); o1.start(); o2.start(); lfo.start(); src.start();
    S = M.sonEff = { g, gC, hp, o1 }; }
  const t = actx.currentTime, vol = n > 0 ? Math.min(.24, .08 + n * .03) * (touche ? 1.25 : 1) : 0;
  S.g.gain.setTargetAtTime(vol, t, n > 0 ? .05 : .12);
  if (n > 0) { S.gC.gain.setTargetAtTime((touche ? .9 : .4) + Math.random() * .6, t, .015); S.hp.frequency.setTargetAtTime(1400 + Math.random() * 1600, t, .02); S.o1.frequency.setTargetAtTime(touche ? 78 : 92, t, .1); } }   // (le crépitement change sans arrêt)
function finCombatGB() { const C = M && M.gbCombat; musiqueGB(false); sonEffluves(0); if (!C) return; if (C.hud) C.hud.remove(); if (C.piegeBtn) C.piegeBtn.remove(); for (const r of C.rayons.values()) r.fin(); M.gbCombat = null; M.gbVisee = null; }
/* (10.586) ce que touchent les faisceaux : avant, chaque faisceau était comparé, à chaque image, au million et demi de triangles du mess sculpté (d'où les à-coups).
   Le décor est rangé une fois, par petites tranches pendant l'introduction, dans une grille de cases de 10 cm (le plan de la surface dans chaque case) ; le faisceau n'a plus qu'à la parcourir */
function grilleGB(C) { const PAS = .1, X0 = -10.6, Y0 = -.1, Z0 = -12.6, NX = 172, NY = 56, NZ = 252, IX = new Int32Array(NX * NY * NZ), P = [0, 0, 0, 0], a = PV3(0, 0, 0), b = PV3(0, 0, 0), c = PV3(0, 0, 0), u = PV3(0, 0, 0), v = PV3(0, 0, 0), n = PV3(0, 0, 0), m4 = new THREE.Matrix4(), mi = new THREE.Matrix4();
  const met = (x, y, z, d) => { const i = Math.floor((x - X0) / PAS), j = Math.floor((y - Y0) / PAS), k = Math.floor((z - Z0) / PAS); if (i < 0 || j < 0 || k < 0 || i >= NX || j >= NY || k >= NZ) return; const q = (k * NY + j) * NX + i; if (!IX[q]) { IX[q] = P.length / 4; P.push(n.x, n.y, n.z, d); } };
  function* ranger() { let f = 0; for (const o of C.cibles) { const G = o.geometry, p = G && G.attributes.position; if (!p) continue; o.updateWorldMatrix(true, false); const id = G.index, N = id ? id.count : p.count, K = o.isInstancedMesh ? o.count : 1;
      for (let w = 0; w < K; w++) { m4.copy(o.matrixWorld); if (o.isInstancedMesh) { o.getMatrixAt(w, mi); m4.multiply(mi); }
        for (let i = 0; i < N; i += 3) { a.fromBufferAttribute(p, id ? id.getX(i) : i).applyMatrix4(m4); b.fromBufferAttribute(p, id ? id.getX(i + 1) : i + 1).applyMatrix4(m4); c.fromBufferAttribute(p, id ? id.getX(i + 2) : i + 2).applyMatrix4(m4); if (!(++f & 1023)) yield;
          u.subVectors(b, a); v.subVectors(c, a); n.crossVectors(u, v); const ar = n.length(); if (ar < 1e-7) continue; n.divideScalar(ar); const d = n.dot(a), L = Math.max(u.length(), v.length());
          if (L < PAS) { met((a.x + b.x + c.x) / 3, (a.y + b.y + c.y) / 3, (a.z + b.z + c.z) / 3, d); continue; }
          const nu = Math.min(400, Math.ceil(u.length() / .08)), nv = Math.min(400, Math.ceil(v.length() / .08)); for (let q = 0; q <= nu; q++) { for (let s = 0; s <= nv * (1 - q / nu); s++) met(a.x + u.x * q / nu + v.x * s / nv, a.y + u.y * q / nu + v.y * s / nv, a.z + u.z * q / nu + v.z * s / nv, d); if (nu * nv > 4000) yield; } } } } }
  const it = ranger(), ID = { matrixWorld: new THREE.Matrix4() }; return { fini: false, avancer(ms) { const t = performance.now(); while (!this.fini && performance.now() - t < ms) if (it.next().done) this.fini = true; },
    lancer(o, d, loin = 40) { for (let t = .25; t < loin; t += .05) { const x = o.x + d.x * t, y = o.y + d.y * t, z = o.z + d.z * t, i = Math.floor((x - X0) / PAS), j = Math.floor((y - Y0) / PAS), k = Math.floor((z - Z0) / PAS); if (i < 0 || j < 0 || k < 0 || i >= NX || j >= NY || k >= NZ) return null; const q = IX[(k * NY + j) * NX + i]; if (!q) continue;
        const nx = P[q * 4], ny = P[q * 4 + 1], nz = P[q * 4 + 2], e = nx * d.x + ny * d.y + nz * d.z; if (Math.abs(e) < .04) continue; const tp = (P[q * 4 + 3] - nx * o.x - ny * o.y - nz * o.z) / e; if (Math.abs(tp - t) > .13) continue; const s = e > 0 ? -1 : 1; return { point: PV3(o.x + d.x * tp, o.y + d.y * tp, o.z + d.z * tp), face: { normal: PV3(nx * s, ny * s, nz * s) }, object: ID }; } return null; } }; }
function combatGB() { const L = M.L, moi = M.gens.get(M.moiNum); if (!moi || L.gbMess || M.cine) return; const S = messGB(); if (!S) return; const B = MESS_GB;
  if (M.gbCombat) finCombatGB();
  const C = M.gbCombat = { L, vies: 4, pv: PV_GB, rayons: new Map(), t: 0, attaque: 10, contact: 0, cibles: [], fini: false };
  S.combat = true;
  // la ligne : Egon, Ray, nous au milieu, Venkman, Winston — tournés vers le fond du mess
  const xs = { egon: -2.4, ray: -1.2, venkman: 1.2, winston: 2.4 };
  oterGB();
  M.gbScene = { L, persos: GB.map(([c, n]) => { const p = creerGB(c, n, xs[c], LIGNE_GB); p.regard = [xs[c], -20]; p.tirT = 1 + Math.random() * 3; return p; }) };
  moi.g.position.set(0, 0, LIGNE_GB); moi.cible = null; moi.chemin = []; envoyerWS({ t: "aller", x: 0, z: LIGNE_GB });
  Object.assign(moi.info, { tenue: "ghostbuster", couleur: "#c9b98f", bas: "#c9b98f", pieds: "#2a2522", gbDos: true }); dessinerCorps(moi); moi.regardeA = PV3(0, 0, -20); moi.regardeVite = true;   // (nous aussi, en combinaison, le pack sur le dos)
  // ce que les tirs peuvent brûler : la salle, les tables, les chaises, le buffet (pas les gens, ni Bouffe-tout, ni le slime)
  const exclus = new Set(); for (const p of M.gens.values()) p.g.traverse(o => exclus.add(o)); for (const p of M.gbScene.persos) p.g.traverse(o => exclus.add(o)); S.gl.G.traverse(o => exclus.add(o));
  M.scene.traverse(o => { if ((o.isMesh || o.isInstancedMesh) && !exclus.has(o) && !(o.material && o.material.transparent && o.material.depthWrite === false) && o.visible) C.cibles.push(o); });
  C.grille = grilleGB(C);
  // d'abord, on le regarde tout démolir (la musique part) : le buffet, puis les tables ; ensuite seulement, on tire
  const ti = (x, z) => { const i = L.tablesMess.findIndex(([a, b]) => Math.abs(a - x) < .05 && Math.abs(b - z) < .05); return { x, y: 1.3, z, table: i }; };
  S.pos.set(-1, 2.0, B.Z0 - .8); S.script = [{ x: -1, y: 1.7, z: B.BZ + .7, buffet: true }, ti(-2.6, -7.2), { x: -5, y: 1.6, z: B.BZ + .7, buffet: true }, ti(-7.2, -4.2), ti(3.0, -1.2), { x: B.X1 - .7, y: 2.3, z: -3 }, ti(-2.6, 1.8)];
  C.intro = 14; musiqueGB(true); bulle("<i>Le mess, dressé pour le Président… et Bouffe-tout qui s'en donne à cœur joie.</i>", 4500);
  for (const k of ["moi", ...GB.map(q => q[0])]) { const y = MD.ectos.rayon(M.scene); y.g.visible = false; C.rayons.set(k, y); } chaufferGB();
  /* la caméra : le buffet au ras des nappes, la course entre les tables, la tête des quatre, puis notre place, derrière la ligne */
  const K = C.K = camGB(PV3(-4.6, 1.15, -7.6), PV3(-1, 1.5, B.BZ + .6), 40), POS = PV3(0, 2.55, LIGNE_GB + 3.3), VIS = PV3(0, 1.35, -4), VE = M.gbScene.persos[2]; let plan = -1, prec = performance.now(), T = 0; K.aller(PV3(-3.6, 1.25, -7.9), PV3(-1, 1.5, B.BZ + .6), 34, .4, 4);
  M.cine = { gb: false, maj: now => { const dt = Math.min(.05, Math.max(0, (now - prec) / 1000)); prec = now; const di = 14 - C.intro, SP = S.pos; M.gbScene.voir = C.fini && S.capFin ? null : SP;
    const n = C.intro > 0 ? di < 3.7 ? 0 : di < 7.6 ? 1 : di < 10.4 ? 2 : 3 : C.ordre > 3.4 ? 4 : C.ordre > 0 ? 5 : 6;
    if (n !== plan) { plan = n; T = 0; if (n === 1) { K.couper(PV3(.9, .98, -1.4), SP, 50); K.aller(PV3(.2, 1.25, .8), SP, 46, .5, 5); } if (n === 2) { K.couper(PV3(-2.9, 1.25, LIGNE_GB - 3.1), PV3(-1.2, 1.35, LIGNE_GB), 40); K.aller(PV3(2.4, 1.4, LIGNE_GB - 2.7), PV3(.9, 1.38, LIGNE_GB), 36, .55, .55); }
      if (n === 3) { K.couper(PV3(-.9, 1.95, LIGNE_GB + 2.1), SP, 46); K.aller(POS, SP, 55, .5, 3.4); } if (n === 4) { planGB(K, VE, -1, 1.7, 35); } if (n === 5) { K.couper(PV3(3.4, 1.15, LIGNE_GB - 1.5), PV3(-.6, 1.25, LIGNE_GB), 42); K.aller(PV3(2.9, 1.3, LIGNE_GB - 2.2), PV3(-1.2, 1.2, LIGNE_GB), 38, .5, .5); } if (n === 6) { K.couper(PV3(0, 2.0, LIGNE_GB + 2.2), VIS, 50); K.aller(POS, VIS, 55, 2.2, 2.2); } }
    T += dt; if (n < 2 || n === 3) K.viser(SP, n === 1 ? 5 : 3.4); if (C.fini) { K.aller(PV3(.4, 2.2, LIGNE_GB + 1.6), S.fige || VIS, 46, .6, .8); }
    K.maj(dt, C.secousse > 0 ? C.secousse : n === 6 && M.gbVisee ? .10 : 0, n === 6 ? .35 : .9); C.secousse = Math.max(0, (C.secousse || 0) - dt * 2); if (n === 6 && !C.fini && T > 2) M.cine.fov = [55, 70]; } }; }
// Bouffe-tout touché : il file aussitôt ailleurs, vite
function fuiteGB(S) { criSlimer(1.2); const B = MESS_GB, x = B.X0 + 1 + Math.random() * (B.X1 - B.X0 - 2), z = -10 + Math.random() * 12;
  S.cible = { x, y: 1.6 + Math.random() * 1.6, z }; S.attente = 0; S.arrive = false; S.rapide = true; S.fuiteT = 1.2; sonBruit(.25, 1200, .2); }
// il nous fonce dessus : du slime partout, une vie en moins
function salirGB() { const C = M.gbCombat, S = M.L.gbMess, moi = M.gens.get(M.moiNum); if (!C || C.fini || !S) return; C.vies--; S.rapide = true; S.attaqueEnCours = false;
  MD.ectos.ecran(0, 3600); C.secousse = 1.2;   // (l'écran couvert de slime, qui glisse peu à peu)
  if (moi) { slimeGB(S, moi.g.position.x, 0, moi.g.position.z - .2, 0, 1, 0, 1.3); moi.englue = 5; M.gbVisee = null; } sonBruit(.5, 300, .4);   // (englué de la tête aux pieds : 5 secondes sans pouvoir tirer)
  bulle(C.vies > 0 ? `<b style="color:#b5573c">Ray</b> : Beurk ! Il t'a englué, ${esc(prenomSH())} ! Tu ne peux plus bouger… tiens bon, ça va sécher !` : "<b>Bouffe-tout vous a eus…</b> On se relève, et on recommence !", 4200);
  if (C.vies <= 0) setTimeout(() => { if (M && M.gbCombat === C) { C.vies = 4; C.pv = PV_GB; hudGB(C); } }, 3500);
  hudGB(C); fuiteGB(S); }
// il a slimé l'un des quatre : couvert de vert, il s'en plaint
// il a englué l'un des quatre : couvert de slime de la tête aux pieds, il ne peut plus tirer pendant 5 secondes
function salirPersoGB(p) { const C = M.gbCombat, S = M.L.gbMess; if (!C || C.fini || !S) return; S.attaqueEnCours = false;
  p.englue = 5; p.rafale = 0; p.tire = false; p.viser = null; fxGB().go.jet(p.x, 1.2, p.z - .2, { n: 60, c: 0x4fb814, v: 2.6, vy: 1.2, vie: 1.2, taille: .045, dis: .5 }); slimeGB(S, p.x, 0, p.z - .1, 0, 1, 0, 1.3); sonBruit(.5, 300, .4); p.choc = 1;
  const r = { venkman: "Il m'a slimé ! Je ne peux plus bouger…", ray: "Beurk ! J'en ai partout, je suis collé !", egon: "Fascinant… et répugnant. Je suis englué.", winston: "Hé ! Pas sur la combinaison ! Je ne peux plus lever la lance !" }[p.cle];
  bulle(`<b style="color:#b5573c">${esc(p.nom)}</b> : ${esc(r)}`, 3600); fuiteGB(S); }
function vaincuGB(C, S) { C.fini = true; S.fige = new THREE.Vector3(-.6, 1.9, -1.5); S.cible = null; M.gbVisee = null;
  bulle(`<b style="color:#b5573c">Ray</b> : Il est à bout ! On le tient ! ${esc(prenomSH())}, lance le piège, vite !`, 7000);
  const b = document.createElement("button"); b.type = "button"; b.textContent = "🪤 Piège à fantômes";
  b.style.cssText = "position:absolute;left:50%;bottom:64px;transform:translateX(-50%);z-index:9;border:2px solid #111;border-radius:14px;padding:12px 20px;background:#f4d03f;color:#111;font:900 17px 'Lato',sans-serif;box-shadow:3px 4px 0 rgba(0,0,0,.5);cursor:pointer";
  for (const ev of ["pointerdown", "pointerup", "touchstart", "mousedown"]) b.addEventListener(ev, e => e.stopPropagation());
  b.onclick = e => { e.stopPropagation(); b.remove(); C.piegeBtn = null; cinePiegeGB(); }; M.ctx.conteneur.appendChild(b); C.piegeBtn = b; }
function animerCombatGB(dt, now) { const C = M.gbCombat; if (!C) return; if (C.L !== M.L) { finCombatGB(); return; } const S = M.L.gbMess, moi = M.gens.get(M.moiNum); if (!S || !moi) return; C.t += dt;
  C.grille.avancer(C.intro > 0 || C.ordre > 0 ? 4 : 9);
  animerFlammes(C, dt); { const e = equiperMoiGB(); if (e) { e.tire = false; e.viser = C.fini && S.capFin ? null : (C.intro > 0 || C.ordre > 2.6 || moi.englue > 0) ? null : e.viser || PV3(0, 1.6, -8); } }
  S.touche = false; for (const p of M.gbScene ? M.gbScene.persos : []) { p.tire = false; p.viser = C.intro > 0 || C.ordre > 2.6 || p.englue > 0 || S.capFin ? null : PV3(p.x * .4 + S.pos.x * .6, S.pos.y, S.pos.z); }   /* (au signal, tous lèvent la lance) */
  if (C.intro > 0 || C.ordre > 0) sonEffluves(0);
  if (C.intro > 0) { C.intro -= dt; if (C.intro <= 0 || (S.script && !S.script.length && C.intro < 8)) { C.intro = 0; S.script = null; C.ordre = 6.5; hudGB(C);
      bulle(`<b style="color:#b5573c">Venkman</b> : Bon, ça suffit. Tout le monde en position… Personne ne tire avant mon signal. Visez quand il s'arrête pour manger. Et on ne croise pas les effluves !`, 6200); } return; }
  if (C.ordre > 0) { C.ordre -= dt; if (C.ordre <= 0) { C.ordre = 0; if (M.cine) M.cine.gb = true; bulle(`<b style="color:#b5573c">Venkman</b> : Attention… FEU !`, 2600); sonBruit(.3, 900, .2); musiqueGB(true, "gb-combat"); } return; }   // (personne ne tire tant qu'il n'a pas donné l'ordre)
  const ray = M.gbRay || (M.gbRay = new THREE.Raycaster()); ray.camera = M.camera; const vus = new Set();
  const statique = (S.arrive && S.attente > 0) || S.vit.length() < .7, cible = S.sp.position; M.gbCibleVue = cible;
  const tir = (cle, A, dir, degats, fuit) => { // un faisceau de A dans la direction dir : il touche Bouffe-tout, ou il brûle ce qu'il rencontre
    ray.set(A, dir); ray.far = 40; const dS = ray.ray.distanceToPoint(cible), devant = cible.clone().sub(A).dot(dir) > 0, R = statique ? .6 : .28;
    let B2;
    if (devant && dS < R && !S.capFin) { B2 = cible.clone().add(new THREE.Vector3((Math.random() - .5) * .2, (Math.random() - .5) * .2, 0)); C.touche = true; if (Math.random() < .35) fxGB().go.jet(B2.x, B2.y, B2.z, { n: 3, c: 0x6fd028, v: 2, vy: .6, vie: .9, taille: .03 }); if (!C.fini) C.pv -= degats * dt * (statique ? 1 : .7);
      if (fuit) { C.contact += dt; if (C.contact > .24 && !S.fuiteT) { C.contact = 0; fuiteGB(S); } } }
    else { const h = C.grille.lancer(A, dir); B2 = h ? h.point.clone() : A.clone().addScaledVector(dir, 25);
      if (h && (!C.brT || C.brT[cle] === undefined || now - C.brT[cle] > 28)) { C.brT = C.brT || {}; C.brT[cle] = now; brulerGB(C, h, dir, cle); } if (fuit) C.contact = 0; }
    rayonGB(C, cle, A, B2); vus.add(cle); return B2; };
  // le nôtre : là où le doigt vise
  if (moi.englue > 0) { moi.englue -= dt; M.gbVisee = null; if (moi.englue <= 0) bulle("Le slime a séché : tu peux tirer de nouveau !", 2400); }
  if (M.gbVisee && !C.fini) { const A = canonMoiGB(moi), e = equiperMoiGB();
    ray.setFromCamera(new THREE.Vector2(M.gbVisee.x, M.gbVisee.y), M.camera); const P = ray.ray.at(30, new THREE.Vector3()), hS = ray.ray.distanceToPoint(cible) < (statique ? .6 : .28) ? cible.clone() : (C.grille.lancer(ray.ray.origin, ray.ray.direction) || { point: P }).point;
    if (e) { e.viser = hS.clone(); e.tire = true; } tir("moi", A, hS.clone().sub(A).normalize(), 11, true); }
  // les quatre : des rafales sur lui quand il s'arrête (ils le tiennent tous quand il est à bout)
  for (const p of M.gbScene ? M.gbScene.persos : []) { p.tirT -= dt; const tient = C.fini && !S.capFin;
    const A = p.canon();
    if (tient) { p.tire = true; p.viser = cible.clone(); tir(p.cle, A, cible.clone().sub(A).normalize(), 0, false); continue; }
    if (C.fini) continue;
    if (p.englue > 0) continue;   // (englué : il ne tire plus)
    if (!(p.rafale > 0) && p.tirT <= 0 && statique) { p.rafale = 1 + Math.random() * 1.2; p.ecart = new THREE.Vector3((Math.random() - .5) * 1.4, (Math.random() - .5) * .8, 0); }
    if (p.rafale > 0) { const but = cible.clone().add(p.ecart); p.tire = true; p.viser = but; tir(p.cle, A, but.clone().sub(A).normalize(), .5, false); p.rafale -= dt; if (p.rafale <= 0) p.tirT = 2 + Math.random() * 4; } }
  for (const [k, r] of C.rayons) if (!vus.has(k)) r.g.visible = false;
  sonEffluves(vus.size, C.touche); S.touche = !!C.touche; C.touche = false;   // (le bruit d'électricité des faisceaux)
  if (S.fuiteT) { S.fuiteT -= dt; if (S.fuiteT <= 0) { S.fuiteT = 0; S.rapide = false; } }
  hudGB(C);
  if (!C.fini && C.pv <= 0) { C.pv = 0; vaincuGB(C, S); return; }
  // de temps en temps, il fonce sur nous
  if (!C.fini && !S.attaqueEnCours) { C.attaque -= dt; if (C.attaque <= 0) { C.attaque = 5 + Math.random() * 5; S.attaqueEnCours = true; S.rapide = true;   // (il fonce sur qui il veut : nous, ou l'un des quatre)
    const vis = [null, ...(M.gbScene ? M.gbScene.persos : [])][Math.floor(Math.random() * 5)], px = vis ? vis.x : moi.g.position.x, pz = vis ? vis.z : moi.g.position.z;
    S.cible = { x: px + (Math.random() - .5) * .4, y: 1.35, z: pz - .5, apres: vis ? () => salirPersoGB(vis) : salirGB }; S.attente = 0; S.arrive = false; criSlimer(1.3); } }
  if (S.attaqueEnCours && S.cible && !S.cible.apres) S.attaqueEnCours = false;   // (touché en route : il a filé ailleurs)
}
// le piège : lancé sous lui, il s'ouvre, un cône de lumière l'aspire, il se referme dans un nuage blanc ; puis retour dans la cour, à côté de l'Ecto-1
function cinePiegeGB() { const C = M.gbCombat, S = M.L.gbMess, moi = M.gens.get(M.moiNum); if (!C || !S || !moi) return;
  const X = fxGB(), P = MD.ectos.piege(M.scene), dep = PV3(moi.g.position.x + .3, .9, moi.g.position.z - .3), arr = PV3(S.fige.x, 0, S.fige.z), [EG, RA, VE, WI] = M.gbScene.persos; P.G.position.copy(dep);
  /* le long fil, du piège jusqu'à notre pédale, qui traîne au sol : un seul tuyau, dont les points suivent */
  const nF = 40, sF = 6, gF = new THREE.TubeGeometry(new THREE.LineCurve3(PV3(0, 0, 0), PV3(0, 0, 1)), nF, .012, sF), fil = new THREE.Mesh(gF, new THREE.MeshStandardMaterial({ color: 0x18181a, roughness: .55 })); fil.frustumCulled = false; fil.castShadow = true; fil.userData.dyn = true; M.scene.add(fil);
  const majFil = () => { const a = P.prise(), b = PV3(moi.g.position.x + .28, .05, moi.g.position.z - .25), q = gF.attributes.position, c = PV3(0, 0, 0); for (let i = 0; i <= nF; i++) { const u = i / nF; c.set(a.x + (b.x - a.x) * u + Math.sin(u * 9) * .16 * Math.sin(Math.PI * u), Math.max(.014, a.y * (1 - u) * (1 - u) + .05 * u), a.z + (b.z - a.z) * u); for (let j = 0; j <= sF; j++) { const w = j / sF * Math.PI * 2; q.setXYZ(i * (sF + 1) + j, c.x + Math.cos(w) * .012, c.y + Math.sin(w) * .012, c.z); } } q.needsUpdate = true; };
  const f0 = S.fige.clone(), lum = S.lumP; lum.position.set(arr.x, .6, arr.z); let clk = 0, prec = performance.now(), dits = 0, fini = false, plan = 0, etT = 0; sonBruit(.3, 900, .2);
  const K = camGB(PV3(arr.x + .75, .24, arr.z - 1.5), dep, 46); K.aller(PV3(arr.x + .95, .30, arr.z - 1.2), dep, 40, .6, 12); chaufferGB();
  const fin = () => { if (fini) return; fini = true; voile("background:#fff;opacity:0;transition:opacity .9s", 2600).getBoundingClientRect();
    const L0 = M.L; setTimeout(() => { if (!M || M.L !== L0) return; finCine(); finCombatGB(); M.gbCapture = true; M.gbGare = true; M.gbActe = 2; changerLieu("gb-cour", [GARE_GB[0] - 3.4, GARE_GB[1] - .2], -Math.PI / 2); }, 1000); };   // (la suite : retour dans la cour, toujours sans voitures)
  M.passerBtn = boutonPasser(fin); if (C.hud) C.hud.style.display = "none";
  M.cine = { maj: now => { if (fini) return; const d = Math.min(50, Math.max(0, now - prec)) / 1000 * (M.vite || 1); clk += d; prec = now; const t = clk; let sec = 0;
    // le lancer : il rebondit, glisse en tournoyant et s'arrête sous lui
    if (t < 1.25) { const u = t / 1.25, w = 1 - Math.pow(1 - u, 1.7); P.G.position.lerpVectors(dep, arr, w); P.G.position.y = u < .5 ? dep.y * (1 - u * 2) + .55 * Math.sin(Math.PI * u * 2) : .12 * Math.abs(Math.sin(Math.PI * (u - .5) * 4)) * (1 - u) * 2; P.G.rotation.set(u < .5 ? u * 2 * Math.PI * 2 : 0, w * 7.6, 0); if (u > .5 && Math.random() < .5) X.et.jet(P.G.position.x, .03, P.G.position.z + .1, { n: 3, c: 0xffc070, v: 1.4, vz: 1, vy: .6, vie: .35, taille: .012 }); K.viser(P.G.position.clone().setY(.25), 12); }
    else { P.G.position.copy(arr); P.G.rotation.set(0, 7.6, 0); if (!dits) { dits = 1; sonBruit(.2, 600, .3); } }
    majFil();
    // il s'ouvre, l'entonnoir de lumière, l'aspiration
    const L1 = MD.ectos.lis, ouv = t < 1.5 ? 0 : t < 1.75 ? (t - 1.5) / .25 : t < 5.3 ? 1 : t < 5.5 ? 1 - (t - 5.3) / .2 : 0, k = L1(1.7, 2.1, t) * (1 - L1(5.15, 5.4, t)); P.ouvrir(ouv); P.lumiere(k, f0.y + .55); P.voyant(dits >= 3 ? (Math.floor(now / 300) % 2 ? 1 : .15) : .25); lum.intensity = k * (15 + Math.random() * 7);
    if (plan === 0 && t > 1.35) { plan = 1; K.couper(PV3(arr.x + 1.7, .34, arr.z + 1.5), PV3(arr.x, .5, arr.z), 50); K.aller(PV3(arr.x + 1.35, .28, arr.z + 1.85), PV3(arr.x, 1.25, arr.z), 56, .8, 1.5); }
    if (plan === 1 && t > 3.3) { plan = 2; K.couper(PV3(arr.x - 2.7, 1.7, arr.z + 2.3), PV3(arr.x, 1.2, arr.z), 48); K.aller(PV3(arr.x - 1.9, 1.35, arr.z + 1.8), PV3(arr.x, .7, arr.z), 40, .5, .8); }
    if (plan === 2 && t > 5.1) { plan = 3; K.couper(PV3(arr.x + .62, .46, arr.z + .95), PV3(arr.x, .10, arr.z), 34); K.aller(PV3(arr.x + .45, .36, arr.z + .85), PV3(arr.x, .08, arr.z), 30, .5, .8); }
    if (k > 0) { sec = .22 * k; if (Math.random() < .7) { const a = Math.random() * 6.283, h = .6 + Math.random() * 1.6; X.et.jet(arr.x + Math.cos(a) * h * .5, h, arr.z + Math.sin(a) * h * .5, { n: 2, c: Math.random() < .5 ? 0xdfeaff : 0x9cff70, v: .3, vx: -Math.cos(a) * h * 1.2, vy: -2.6, vz: -Math.sin(a) * h * 1.2, g: 2, vie: .45, taille: .022 }); } if (Math.random() < .12) X.go.jet(S.gl.G.position.x, S.gl.G.position.y, S.gl.G.position.z, { n: 5, c: 0x58c01a, v: 1.6, vie: .9, taille: .035 }); }
    if (t > 1.9 && dits === 1) { dits = 2; sonBruit(2.6, 3200, .18); criSlimer(1.4); direGB(EG, "N'y regardez pas ! Ne regardez pas la lumière !", 2800); }
    if (t > 2.3 && t < 5.2) { const u = Math.pow((t - 2.3) / 2.9, 1.6); S.capt = u; S.fige.set(arr.x + (f0.x - arr.x) * (1 - u), .12 + (f0.y - .12) * (1 - u), arr.z + (f0.z - arr.z) * (1 - u)); S.touche = true; }
    if (t > 5.2) { S.capFin = true; S.lum.intensity = 0; }
    if (t > 5.45 && dits === 2) { dits = 3; sonBruit(.3, 500, .4); sec = 1; C.clac = .6; X.et.jet(arr.x, .16, arr.z, { n: 50, c: 0xcfe0ff, v: 2.4, vy: 1, vie: .6, taille: .018 }); for (let q = 0; q < 8; q++) X.bf.jet(arr.x, .14, arr.z, .45, { c: 0xe2e6ea, v: .7, vy: .5, vie: 2.2 }); M.gbScene.voir = null;
      [[VE, .55, 1.15], [RA, -.75, 1.35], [EG, -1.5, 1.9], [WI, 1.35, 1.8]].forEach(([p, x, z]) => { p.vit = 2.1; p.cible = [arr.x + x, arr.z + z]; p.regard = [arr.x, arr.z]; }); }
    if (t > 6.9 && plan === 3) { plan = 4; K.couper(PV3(arr.x - .55, .42, arr.z - 1.75), PV3(arr.x + .1, .7, arr.z + 1.2), 50); K.aller(PV3(arr.x - .30, 1.05, arr.z - 1.75), PV3(arr.x + .25, 1.22, arr.z + 1.2), 43, .5, .55); }
    if (t > 7.1 && dits === 3) { dits = 4; direGB(VE, "On l'a eu ! Le Président pourra passer à table… enfin, s'il reste quelque chose.", 4600); }
    if (dits >= 3 && (etT -= d) < 0) { etT = .16; X.bf.jet(arr.x, .16, arr.z, .22, { c: 0xd4d8dc, v: .08, vy: .75, vie: 2.4 }); if (Math.random() < .3) X.et.jet(arr.x + .2, .12, arr.z, { n: 5, c: 0x9cc4ff, v: 1.1, vie: .3, taille: .012 }); }   // (il fume encore)
    C.clac = Math.max(0, (C.clac || 0) - d); if (M.gbScene && dits < 3) M.gbScene.voir = PV3(arr.x, S.gl.G.position.y, arr.z);
    if (t > 11.8) fin(); K.maj(d, sec + C.clac * 1.5, .8); } }; }
// dans la cour, une fois Bouffe-tout capturé : les quatre restent là, près de l'Ecto-1
function garerGB() { const L = M.L, E = L.ecto1; if (!E) return; E.visible = !!M.gbGare; if (!M.gbGare || L.gbGareFait) return; L.gbGareFait = true;
  E.position.set(GARE_GB[0], 0, GARE_GB[1]); E.rotation.y = Math.PI / 2;
  obstacleEcto(L);
  if (M.gbCapture && MD.ectos && MD.ectos.pret()) { oterGB();
    const pl = [[-.5, .6], [-.6, 1.8], [-.5, 4.2], [-.7, 5.4]]; M.gbScene = { L, persos: GB.map(([c, n], k) => creerGB(c, n, pl[k][0], pl[k][1])) }; } }

/* ----- la fin : retour dans la cour (sans les voitures garées) ; on se remercie, le chef de poste se lamente sur les dégâts… puis le ciel devient vert,
   des pas de géant font trembler la cour, la façade du bâtiment du fond éclate, et le Bibendum Chamallow surgit, haut comme l'immeuble.
   Tout le monde en ligne devant l'Ecto-1 : on tire à son signal ; lui nous lance des blocs de pierre. Sa jauge vide, il explose : de la guimauve partout. FIN ----- */
const SP_Z = -12.6, SP_H = 24, PV_SP = 290, LIGNE_SP = -1.9;
// le ciel vert, en tourbillon, au-dessus de la cour (u : de 0 à 1, la bascule) ; les éclairs qui le traversent éclairent la cour
function cielVertGB(u, dt = 0) { const sc = M.scene; let G = M.L.gbCiel;
  if (!G) { const hemi = sc.children.find(o => o.isHemisphereLight), sol = sc.children.find(o => o.isDirectionalLight), vert = new THREE.AmbientLight(0x6dff7a, 0); sc.add(vert);
    G = M.L.gbCiel = { ciel: MD.ectos.ciel(sc), vert, hemi, sol, hC: hemi && hemi.color.clone(), solI: sol ? sol.intensity : 0, fog0: sc.fog ? sc.fog.color.clone() : null, bg0: sc.background, fond: new THREE.Color(0x0e3315), v0: new THREE.Color(0x1d5a24), v1: new THREE.Color(0xa8ffb0) }; }
  G.u = u; const ec = G.ciel.maj(u, dt); G.vert.intensity = .45 * u + ec * 1.6 * u;
  if (u > .6) { if (sc.background !== G.fond) sc.background = G.fond; } else if (G.bg0 && sc.background !== G.bg0) sc.background = G.bg0;
  if (sc.fog && G.fog0) sc.fog.color.copy(G.fog0).lerp(G.v0, u);
  if (G.hemi) G.hemi.color.copy(G.hC).lerp(G.v1, u * .7);
  if (G.sol) G.sol.intensity = G.solI * (1 - .55 * u); return ec; }
/* la façade éclatée, du sol au toit : un vrai trou dans le mur (toutes les matières qui passent là se percent), les chambres éventrées derrière, les planchers cassés, les briques arrachées au bord, l'éboulis au pied */
const BRE = { x: 6.7, y: 11.2, h: 11.9 }, brecheR = a => .93 + .06 * Math.sin(a * 5 + 1) + .045 * Math.sin(a * 11 + 2) + .03 * Math.sin(a * 23 + .5);
const uBreGB = { get value() { return M && M.lieu === "gb-cour" && M.L && M.L.gbTrou ? 1 : 0; } };   // (jamais ailleurs qu'ici, même si une matière sert aussi dans une autre carte)
const GLSL_BRE = `uniform float uBre; bool dansBre(vec3 w){ if (uBre < .5 || w.z < -18.9 || w.z > -16.2) return false; vec2 q = vec2(w.x/${BRE.x.toFixed(2)}, (w.y-${BRE.y.toFixed(2)})/${BRE.h.toFixed(2)}); if (w.y < 8.) q.x *= 1.+(8.-w.y)*.016; float a = atan(q.y, q.x); a = a < 0. ? a+6.2831853 : a; vec2 b = vec2(floor(w.x/.23)*.23, floor(w.y/.078)*.078); float br = fract(sin(dot(b, vec2(12.99, 78.23)))*43758.5)*.045; return length(q) < .93+.06*sin(a*5.+1.)+.045*sin(a*11.+2.)+.03*sin(a*23.+.5)+br; }`;
function preparerBreche() { const sc = M.scene; if (sc.userData.gbBre) return; sc.userData.gbBre = true; const vus = new Set(), W = new THREE.Matrix4(), bb = new THREE.Box3(), zone = new THREE.Box3(new THREE.Vector3(-7.6, 0, -18.8), new THREE.Vector3(7.6, 24, -16.4)); sc.updateMatrixWorld(true);
  const touche = o => { const g = o.geometry; if (!g || !g.attributes.position) return false; if (!g.boundingBox) g.computeBoundingBox(); const n = o.isInstancedMesh ? Math.max(o.count, 1) : 1; for (let i = 0; i < n; i++) { if (o.isInstancedMesh) { o.getMatrixAt(i, W); W.premultiply(o.matrixWorld); } else W.copy(o.matrixWorld); if (bb.copy(g.boundingBox).applyMatrix4(W).intersectsBox(zone)) return true; } return false; };
  sc.traverse(o => { if (!o.isMesh || o.isSkinnedMesh || o.userData.perso) return; const L = [].concat(o.material).filter(m => m && !vus.has(m)); if (!L.length) return; if (!o.isInstancedMesh && !touche(o)) return;   /* (les séries — étages, fenêtres, balcons — se remplissent selon la caméra : toutes) */
    for (const m of L) { vus.add(m); if (m.userData.gbBre) continue; m.userData.gbBre = true;
      if (m.isShaderMaterial) { if (!/varying vec3 vN, vW;/.test(m.fragmentShader)) continue; m.uniforms.uBre = uBreGB; m.fragmentShader = m.fragmentShader.replace("void main(){", GLSL_BRE + "\nvoid main(){ if (dansBre(vW)) discard;"); m.needsUpdate = true; continue; }
      if (!m.isMeshStandardMaterial && !m.isMeshBasicMaterial && !m.isMeshLambertMaterial) continue; const av = m.onBeforeCompile, cle = m.customProgramCacheKey ? m.customProgramCacheKey() : "";
      m.onBeforeCompile = (s, r) => { av && av.call(m, s, r); s.uniforms.uBre = uBreGB; s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vBw;").replace("#include <project_vertex>", "#include <project_vertex>\n { vec4 wB = vec4(transformed, 1.);\n#ifdef USE_INSTANCING\n wB = instanceMatrix*wB;\n#endif\n vBw = (modelMatrix*wB).xyz; }");
        s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vBw; " + GLSL_BRE).replace("#include <clipping_planes_fragment>", "#include <clipping_planes_fragment>\n if (dansBre(vBw)) discard;"); };
      m.customProgramCacheKey = () => cle + "|breche"; m.needsUpdate = true; } }); }
function trouFacadeGB() { const g = new THREE.Group(), N = 60, Z = -17.80, l = MD.ectos.leger(); preparerBreche(); M.scene.add(g); const bord = a => { const r = brecheR(a); return [Math.cos(a) * r * BRE.x, Math.max(.05, BRE.y + Math.sin(a) * r * BRE.h)]; }, pts = [...Array(N)].map((_, k) => bord(k / N * Math.PI * 2));
  /* l'intérieur : le fond noir de poussière, et de chaque côté ce qui reste des chambres, étage par étage : le papier peint, la porte, le cadre, l'ampoule qui pend */
  const PAP = [["#b9a77e", "#8d6f45"], ["#7f9a92", "#dcd3b4"], ["#b98a7c", "#ead9c0"], ["#8a93ac", "#d9d6cc"], ["#a8a06a", "#5e6b3c"], ["#c2b6a2", "#7c4a42"]], ET = [6.6, 9.4, 12.2, 15, 17.8, 20.6];
  const mur = (i, s) => { const [a, b] = PAP[(i * 2 + (s > 0 ? 1 : 0)) % 6]; return new THREE.MeshStandardMaterial({ roughness: 1, map: tex(toile(256, 128, x => { x.fillStyle = a; x.fillRect(0, 0, 256, 128); x.strokeStyle = x.fillStyle = b; x.globalAlpha = .55; for (let c = 0; c < 16; c++) { if (i % 2) x.fillRect(c * 16, 0, 5, 128); else for (let r = 0; r < 8; r++) { x.beginPath(); x.ellipse(c * 16 + (r % 2) * 8, r * 16 + 6, 3.4, 5, 0, 0, 7); x.fill(); } } x.globalAlpha = 1; x.fillStyle = "#6b4a30"; x.fillRect(0, 118, 256, 10); x.fillRect(150, 30, 46, 98); x.fillStyle = "#4c321f"; x.fillRect(155, 36, 36, 38); x.fillRect(155, 80, 36, 42); x.fillStyle = "#d8b45a"; x.fillRect(185, 78, 4, 5); x.fillStyle = "#4a3a22"; x.fillRect(60, 34, 44, 34); x.fillStyle = i % 2 ? "#7d95a6" : "#a5764c"; x.fillRect(64, 38, 36, 26); const q = x.createLinearGradient(s > 0 ? 0 : 256, 0, s > 0 ? 150 : 106, 0); q.addColorStop(0, "rgba(8,6,5,1)"); q.addColorStop(1, "rgba(8,6,5,0)"); x.fillStyle = q; x.fillRect(0, 0, 256, 128); })) }); };
  const noir = new THREE.Mesh(new THREE.PlaneGeometry(17, 25), new THREE.MeshStandardMaterial({ color: 0x0b0908, roughness: 1 })); noir.position.set(0, 11.6, -21.4); g.add(noir);
  const cote = new THREE.MeshStandardMaterial({ color: 0x8d8371, roughness: 1 }), [brique, pierre] = matGravat(), haut2 = new THREE.MeshStandardMaterial({ color: 0xb8ae9c, roughness: 1 });
  ET.forEach((y, i) => { for (const s of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 2.62), mur(i, s)); w.position.set(s * 5.4, y + 1.45, -21.2); g.add(w); const c2 = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 2.62), cote); c2.rotation.y = -s * Math.PI / 2; c2.position.set(s * 7.9, y + 1.45, -19.6); g.add(c2);
      const lg = 3.4 + Math.random() * 1.8, sl = new THREE.Mesh(new THREE.BoxGeometry(lg, .20, 3.3, l ? 6 : 14, 1, l ? 3 : 8), haut2), p = sl.geometry.attributes.position; for (let k = 0; k < p.count; k++) { const x = p.getX(k) * s; if (x < -lg / 2 + 1.3) { const u = 1 - (x + lg / 2) / 1.3; p.setY(k, p.getY(k) - u * u * .5); p.setX(k, p.getX(k) + s * u * (.5 + .5 * Math.sin(p.getZ(k) * 9 + i * 3)) * .7); } } sl.geometry.computeVertexNormals(); sl.position.set(s * (8 - lg / 2), y, -19.7); g.add(sl);
      for (let k = 0; k < 4; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(.8 + Math.random() * 1.2, .14, .12), matBoisGB()); b.position.set(s * (8 - lg - .1 - Math.random() * .4), y - .2 - Math.random() * .25, -20.8 + k * .8); b.rotation.z = s * (.15 + Math.random() * .6); b.rotation.y = (Math.random() - .5) * .5; g.add(b); }   // (les solives cassées)
      if ((i * 3 + (s > 0 ? 1 : 0)) % 5 === 1) { const f = new THREE.Mesh(new THREE.CylinderGeometry(.008, .008, .7, 5), matBoisGB()), a = new THREE.Mesh(new THREE.SphereGeometry(.09, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffd894 })), h = MD.ectos.halo(0xffc070, 1.5); f.position.set(s * 5.6, y + 2.35, -19.8); a.position.set(s * 5.6, y + 1.95, -19.8); h.position.copy(a.position); h.material.opacity = .6; g.add(f, a, h); } } });
  const nB = l ? 190 : 420, nR = l ? 60 : 130, q = new THREE.Object3D(), c = new THREE.Color(), im = new THREE.InstancedMesh(new THREE.BoxGeometry(.225, .072, .11), new THREE.MeshStandardMaterial({ roughness: .95 }), nB * 2);
  for (let k = 0; k < nB * 2; k++) { const a = Math.random() * Math.PI * 2, d = 1 + (Math.random() * Math.random() * .055 - .018), [x, y] = bord(a); q.position.set(x * d, Math.max(.05, Math.round((BRE.y + (y - BRE.y) * d) / .078) * .078), Z - .5 + Math.random() * .62); q.rotation.set((Math.random() - .5) * .4, (Math.random() - .5) * .9, (Math.random() - .5) * .4); q.scale.setScalar(.95 + Math.random() * .3); q.updateMatrix(); im.setMatrixAt(k, q.matrix); im.setColorAt(k, c.setHSL(.022 + Math.random() * .03, .42 + Math.random() * .2, .17 + Math.random() * .15)); } im.castShadow = im.receiveShadow = true; g.add(im);
  { const nM = l ? 40 : 90, r = new THREE.InstancedMesh(gravatGeo(1), brique, nM); for (let k = 0; k < nM; k++) { const [x, y] = bord(k / nM * Math.PI * 2 + Math.random() * .05); q.position.set(x * 1.012, y, Z - .30); q.rotation.set((Math.random() - .5) * .5, (Math.random() - .5) * .5, Math.random() * 6); q.scale.setScalar(.34 + Math.random() * .30); q.updateMatrix(); r.setMatrixAt(k, q.matrix); } r.castShadow = r.receiveShadow = true; g.add(r); }   // (l'épaisseur du mur, déchirée)
  for (const [mt, f] of [[brique, .5], [pierre, .5]]) { const n = Math.round(nR * f), r = new THREE.InstancedMesh(gravatGeo(1), mt, n); for (let k = 0; k < n; k++) { const s = Math.random() < .5 ? -1 : 1, x = s * (3.4 + Math.random() * 5), h = Math.max(0, 1.7 - Math.abs(Math.abs(x) - 5.6) * .55); q.position.set(x, Math.random() * h, Z + .6 + Math.random() * 2.6 * (1.2 - h * .35)); q.rotation.set(Math.random() * 6, Math.random() * 6, Math.random() * 6); q.scale.setScalar(.22 + Math.random() * .62); q.updateMatrix(); r.setMatrixAt(k, q.matrix); } r.castShadow = r.receiveShadow = true; g.add(r); }
  g.traverse(o => { o.userData.dyn = true; });
  const v = new THREE.Vector3(), dans = o => { o.getWorldPosition(v); if (!(Math.abs(v.x) < 6.4 && v.y > .6 && v.y < 22 && v.z > -18.4 && v.z < -16.6)) return false; const h = o.geometry; if (h && !h.boundingSphere) h.computeBoundingSphere(); return !h || h.boundingSphere.radius < 3; };
  const ote = []; M.scene.traverse(o => { if ((o.isMesh || o.isSprite) && !o.isInstancedMesh && !o.userData.dyn && dans(o)) ote.push(o); }); for (const o of ote) { o.visible = false; if (o.parent) o.parent.remove(o); }   // (les silhouettes, l'horloge : partis avec le mur)
  M.L.gbTrou = true; return g; }
let _boisGB = null; const matBoisGB = () => _boisGB || (_boisGB = new THREE.MeshStandardMaterial({ color: 0x4a3420, roughness: .9 }));
let matsGravat = null;
/* les gravats : de vrais morceaux de mur — des briques à leur taille, le mortier en creux, les cassures à vif ; ou de la pierre de taille éclatée (tout est calculé dans l'espace du bloc) */
function matGravat() { if (matsGravat) return matsGravat;
  const faire = br => { const m = new THREE.MeshStandardMaterial({ roughness: .96, flatShading: true });
    m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vGp, vGn;").replace("#include <begin_vertex>", `#include <begin_vertex>
 vGp = position; vGn = normal;
#ifdef USE_INSTANCING
 vGp *= length(instanceMatrix[0].xyz); vGp += instanceMatrix[3].xyz*.37;
#endif`);
      s.fragmentShader = s.fragmentShader.replace("#include <common>", `#include <common>
varying vec3 vGp, vGn; float gh(vec3 p){ p = fract(p*.3183099+.1); p *= 17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float gn(vec3 x){ vec3 i = floor(x), f = fract(x); f = f*f*(3.-2.*f); return mix(mix(mix(gh(i), gh(i+vec3(1,0,0)), f.x), mix(gh(i+vec3(0,1,0)), gh(i+vec3(1,1,0)), f.x), f.y), mix(mix(gh(i+vec3(0,0,1)), gh(i+vec3(1,0,1)), f.x), mix(gh(i+vec3(0,1,1)), gh(i+vec3(1,1,1)), f.x), f.y), f.z); }`)
        .replace("#include <color_fragment>", br ? `#include <color_fragment>
 { vec3 p = vGp+.012*(gn(vGp*24.)-.5); vec3 an = abs(vGn); float ry = p.y/.078, r = floor(ry), dec = mod(r, 2.)*.5; float ux = (an.x > an.z ? p.z/.115 : p.x/.235)+dec; float c = floor(ux); vec2 q = vec2(fract(ux), fract(ry)); float jx = .012/(an.x > an.z ? .115 : .235), e = smoothstep(0., jx, min(q.x, 1.-q.x)-jx*.5)*smoothstep(0., .10, min(q.y, 1.-q.y)-.05);
   if (an.y > .75) { vec2 w = vec2(p.x/.235, p.z/.115); w.x += mod(floor(w.y), 2.)*.5; c = floor(w.x)+floor(w.y)*7.; q = fract(w); e = smoothstep(.02, .07, min(q.x, 1.-q.x))*smoothstep(.04, .12, min(q.y, 1.-q.y)); }
   float h = gh(vec3(c, r, 3.)), gr = gn(p*46.), ta = gn(p*7.); vec3 b = mix(vec3(.185, .058, .034), vec3(.36, .135, .080), h)*(.70+.5*gr); b = mix(b, vec3(.075, .035, .028), step(.88, h)*.7); vec3 mo = vec3(.33, .29, .235)*(.7+.45*gr);
   vec3 k = mix(mo, b, e*(1.-smoothstep(.62, .80, ta)*.75)); k = mix(k, vec3(.40, .36, .30), smoothstep(.45, 1., vGn.y)*.28*ta); diffuseColor.rgb = k; }` : `#include <color_fragment>
 { float a = gn(vGp*6.), b = gn(vGp*31.), v = smoothstep(.47, .5, gn(vGp*3.1+7.))*smoothstep(.53, .5, gn(vGp*3.1+7.)); diffuseColor.rgb = mix(vec3(.40, .345, .26), vec3(.60, .54, .43), a)*(.68+.5*b)*(1.-.45*v); }`)
        .replace("#include <normal_fragment_maps>", `#include <normal_fragment_maps>
 { float hB = dot(diffuseColor.rgb, vec3(.6))+gn(vGp*38.)*.22; vec3 dx = dFdx(-vViewPosition), dy = dFdy(-vViewPosition); vec3 a1 = cross(dy, normal), a2 = cross(normal, dx); float dt = dot(dx, a1); normal = normalize(abs(dt)*normal-sign(dt)*(dFdx(hB)*a1+dFdy(hB)*a2)*.010); }`); };
    m.customProgramCacheKey = () => "gravat" + br; return m; };
  return (matsGravat = [faire(1), faire(0)]); }
/* un bloc cassé : un pan de mur, taillé par des plans au hasard, les arêtes ébréchées */
function gravatGeo(s) { const l = MD.ectos.leger(), g0 = new THREE.BoxGeometry(1.7, 1.25, .95, l ? 5 : 9, l ? 4 : 7, l ? 3 : 5), p = g0.attributes.position, v = new THREE.Vector3(), P = [], memo = {}, sx = .75 + Math.random() * .5, sy = .7 + Math.random() * .5;
  for (let k = 0; k < 7; k++) { const n = new THREE.Vector3(Math.random() - .5, Math.random() - .5, (Math.random() - .5) * .5).normalize(); P.push([n, .42 + Math.random() * .30]); }
  for (let i = 0; i < p.count; i++) { v.set(p.getX(i), p.getY(i), p.getZ(i)); const cle = v.x.toFixed(3) + v.y.toFixed(3) + v.z.toFixed(3); for (const [n, d] of P) { const h = v.dot(n) - d; if (h > 0) v.addScaledVector(n, -h); } const f = memo[cle] || (memo[cle] = [0, 0, 0].map(() => (Math.random() - .5) * (l ? .07 : .085))); p.setXYZ(i, (v.x + f[0]) * sx * s, (v.y + f[1]) * sy * s, (v.z + f[2] * .6) * s); }
  const g = g0.toNonIndexed(); g0.dispose(); g.computeVertexNormals(); return g; }
function gravatGB(s) { const [brique, pierre] = matGravat(), o = new THREE.Mesh(gravatGeo(s * .62), Math.random() < .72 ? brique : pierre); o.castShadow = true; o.receiveShadow = true; return o; }
function eclatsGB(F) { const X = fxGB(), l = MD.ectos.leger();
  for (let k = 0; k < (l ? 26 : 52); k++) { const s = .35 + Math.random() * 1.1, o = gravatGB(s); o.userData.dyn = true;
    o.position.set((Math.random() - .5) * 12, 3 + Math.random() * 18, -17.2); M.scene.add(o);
    F.eclats.push({ o, v: new THREE.Vector3((Math.random() - .5) * 8, Math.random() * 5, 3 + Math.random() * 8), w: new THREE.Vector3(Math.random() * 6, Math.random() * 6, Math.random() * 6), s }); }
  X.go.jet(0, 12, -17, { n: 260, c: 0x8a5a44, v: 6, vz: 5, vy: 1.5, vie: 3, taille: .13, dis: 9 });
  for (let k = 0; k < 34; k++) X.bf.jet((Math.random() - .5) * 13, Math.random() * 21, -16.8, 5 + Math.random() * 3, { c: k % 3 ? 0x9a8d80 : 0x7d6d62, v: 1.3, vy: .7, vz: 3.4, vie: 5, etale: .5 });
  for (let k = 0; k < 12; k++) X.bf.jet((Math.random() - .5) * 16, .6, -15.5, 4, { c: 0xa89c8e, v: 1.2, vy: .2, vz: 5.5, vie: 6, etale: 1.2 }); }
function poussiereGB(F, P, taille, couleur = 0x9a8f86) { const X = fxGB(); X.bf.jet(P.x, P.y, P.z, taille * .7, { n: 4, c: couleur, v: 1.4, vy: .8, vie: 2.4, dis: .5 }); X.go.jet(P.x, P.y + .1, P.z, { n: 22, c: 0x8a7a68, v: 3.4, vy: 2.4, vie: 1.2, taille: .06 }); }
function animerEclatsGB(F, dt) {
  for (const e of F.eclats) { if (!e.v) continue; e.v.y -= 9.8 * dt; e.o.position.addScaledVector(e.v, dt); e.o.rotation.x += e.w.x * dt; e.o.rotation.y += e.w.y * dt;
    if (e.o.position.y < e.s * .25) { e.o.position.y = e.s * .25; if (e.v.y < -3) { e.v.y *= -.25; e.v.x *= .5; e.v.z *= .5; e.w.multiplyScalar(.5); } else e.v = null; } }
}
// le Bibendum : sculpté, articulé ; x, z : où il est ; cap : vers où il va
function creerSPGB() { const B = MD.ectos.geant(M.scene, SP_H); Object.assign(B, { x: 0, z: -26, cap: 0, marche: false, cri: 0, frappe: [0, 0], boum: 0 }); B.G.visible = false; return B; }
function majSPGB(B, now, dt = .016) { B.cri = Math.max(0, B.cri - dt); B.maj({ x: B.x, z: B.z, cap: B.cap, marche: B.marche, frappe: B.frappe, cri: Math.min(1, B.cri * 2), boum: B.boum, baisse: B.baisse || 0, tourne: B.tourne || 0 }, dt, now); }
const pasSPGB = (F, f = 1) => { sonBruit(1.2, 80, 1); F.secousse = Math.max(F.secousse, 1.1 * f); };
function cineFinaleGB() { const moi = M.gens.get(M.moiNum), E = M.L.ecto1; if (!moi || !E || M.cine) return; M.L.gbIntro = true; M.gbChef = true; M.cineSeul = CHEF_GB;
  const F = M.gbFinale = { L: M.L, eclats: [], secousse: 0, ciel: 0 }; musiqueGB(true, "gb-midnight");   // (la musique de la discussion, avant le géant)
  E.visible = true; E.position.set(GARE_GB[0], 0, GARE_GB[1]); E.rotation.y = Math.PI / 2; obstacleEcto(M.L);
  moi.cible = null; moi.chemin = []; const mp = moi.g.position.clone(); moi.info.gbDos = false;
  oterGB(); const X = fxGB(); cielVertGB(0); F.lum = new THREE.PointLight(0xffa040, 0, 90, 1.2); F.lum.position.set(0, 11, SP_Z + 5); M.scene.add(F.lum); F.sp = creerSPGB(); for (const k of ["moi", ...GB.map(q => q[0])]) { const y = MD.ectos.rayon(M.scene); y.g.visible = false; (F.rayons = F.rayons || new Map()).set(k, y); }
  const pl = [[mp.x - 1.6, mp.z - 2.0], [mp.x - .5, mp.z - 2.4], [mp.x + .6, mp.z - 2.3], [mp.x + 1.5, mp.z - 1.6]], cg = PV3(mp.x, 1.2, mp.z - 1.9), K = camGB(PV3(mp.x - 3.6, .5, mp.z + 2.6), cg, 44); K.aller(PV3(mp.x - 2.4, 1.15, mp.z + 1.7), cg, 38, .5, .8);
  const S = M.gbScene = { L: M.L, persos: GB.map(([c, n], k) => creerGB(c, n, pl[k][0], pl[k][1])) }, [EG, RA, VE, WI] = S.persos; let chef = null, nPl = 0; moi.regardeA = PV3(mp.x, 0, mp.z - 5);
  const etapes = []; let t = 900; const a = (f, apres = 0) => { etapes.push([t, f]); t += apres; };
  const ligne = (p, txt) => a(() => { F.parle = p; direGB(p, txt); planGB(K, p, nPl++ % 2 ? 1 : -1); }, dureeLigne(txt) + 300);
  const chefDit = txt => a(() => { if (chef) { F.parle = chef; dire(CHEF_GB, txt); M.gbDit = { p: chef, fin: performance.now() + dureeLigne(txt) }; planGB(K, chef, 1, 1.8, 36); } }, dureeLigne(txt) + 300);
  // le chef de poste revient, et l'on se remercie
  a(() => { const P = (M.ctx.pnj && M.ctx.pnj()) || {}, d0 = viserLibre(mp.x - 6, mp.z + 6);
    chef = ajouterAncien({ numero: CHEF_GB, nom: P.nom || "Le chef de poste", tenue: P.tenue || "garde", couleur: P.couleur || "#1c2541", bas: P.bas, pieds: P.pieds, reglage: P.reglage || null, teteUrl: P.tete_v ? M.ctx.urlTetePNJ(P.tete_v) : "images/pere-tete.png", pnj: true, x: d0[0], z: d0[1] });
    if (chef) { chef.rapide = true; const v = viserLibre(mp.x - 2.4, mp.z - .4); viser(chef, v[0], v[1]); } });
  ligne(RA, "On l'a eu ! Il est bien au chaud dans le piège.");
  ligne(VE, "Une bonne chose de faite. On accepte les chèques, les espèces… et les remerciements, aussi.");
  chefDit("Merci… Mais vous avez vu l'état du mess ?! C'est une catastrophe ! Tout est brûlé, du slime jusqu'au plafond… et le Président qui arrive !");
  ligne(VE, "Disons que c'est… de la décoration contemporaine. Très tendance, à New York.");
  ligne(WI, "Hé… c'est moi, ou le ciel devient vert ?");
  // le ciel vire au vert et se met à tourner ; des pas de géant ; un béret de marin glisse derrière les toits ; tout le monde s'affole
  a(() => { F.parle = null; F.vise = "ciel"; F.cielT = 0; sonBruit(3, 180, .3); musiqueGB(false); S.voir = PV3(mp.x - 2, 26, mp.z - 14); K.couper(PV3(mp.x + 1.9, .55, mp.z + 1.3), PV3(mp.x - .1, 2.2, mp.z - 2), 52); K.aller(PV3(mp.x + 1.5, .5, mp.z + 1.9), PV3(mp.x - 1.5, 11, mp.z - 9), 62, .5, .9); }, 3900);
  for (let k = 0; k < 4; k++) a(() => { pasSPGB(F, .8 + k * .12); sonBruit(.5, 300, .5); for (let q = 0; q < 7; q++) { const x = (Math.random() - .5) * 20, z = -16 + Math.random() * 20; X.bf.jet(x, .1, z, .8, { c: 0xa89c8e, v: .4, vy: .5, vie: 1.8 }); X.go.jet(x, .05, z, { n: 6, c: 0x7a7268, v: .8, vy: 1.8, vie: .7, taille: .03 }); }
      if (k === 0) { K.couper(PV3(mp.x + 2.0, .24, mp.z + .4), PV3(mp.x - .6, .65, mp.z - 2.1), 48); K.aller(PV3(mp.x + 1.7, .22, mp.z + .1), PV3(mp.x - .8, .9, mp.z - 2.2), 40, .5, .7); }
      if (k === 1) { F.sp.G.visible = true; F.sp.x = 13; F.sp.z = -27.5; F.sp.cap = -Math.PI / 2; F.sp.marche = true; F.vaX = -3.1; K.couper(PV3(mp.x + 1.4, 1.3, mp.z + 7.5), PV3(6, 17, -20), 40); K.aller(PV3(mp.x + .8, 1.3, mp.z + 7.2), PV3(1, 18, -20), 36, .5, .7); }
      if (k === 3) { K.couper(PV3(mp.x + .3, 1.5, mp.z - 4.6), PV3(mp.x - .1, 1.35, mp.z - 1.6), 44); K.aller(PV3(mp.x + .2, 1.3, mp.z - 4.0), PV3(mp.x - .1, 1.4, mp.z - 1.6), 38, .6, .8); }
      for (const p of S.persos) { p.vit = 3.4; p.cible = viserLibre(p.x + (Math.random() - .5) * 2.0, p.z + (Math.random() - .5) * 1.6); p.regard = [p.x * .4, -20]; } if (chef && k % 2) { const v = viserLibre(chef.g.position.x + (Math.random() - .5) * 3, chef.g.position.z + (Math.random() - .5) * 3); viser(chef, v[0], v[1]); } }, 1300);
  a(() => { direGB(EG, "Les relevés explosent ! Quelque chose d'énorme approche !", 3000); EG.cible = null; planGB(K, EG, 1, 1.5, 34, .3); }, 2300);
  a(() => { pasSPGB(F); if (chef) { dire(CHEF_GB, "Qu'est-ce que c'est que ça ?!"); planGB(K, chef, -1, 1.7, 36, .3); } }, 1700);
  // la façade du fond éclate, et il la traverse
  a(() => { F.vise = "facade"; F.vaX = 0; Object.assign(F.sp, { x: 0, z: -24.5, cap: 0, marche: false }); F.sp.G.visible = false; F.trou = trouFacadeGB(); eclatsGB(F); sonBruit(2.4, 160, 1); sonBruit(1.2, 700, .7); F.secousse = 2.2; S.voir = PV3(0, 12, -17); K.couper(PV3(mp.x - .9, .7, mp.z + 2.2), PV3(0, 10.5, -17), 68); K.aller(PV3(mp.x - .6, .6, mp.z + 3.6), PV3(0, 9.0, -17), 64, .6, .8); }, 1900);
  a(() => { F.sp.G.visible = true; F.sp.marche = true; F.vaZ = 2.55; F.sp.cri = 1.4; F.vise = "sp"; rugirSP(1.3); }, 700);
  for (let k = 0; k < 4; k++) a(() => { pasSPGB(F, 1.2); for (let q = 0; q < 8; q++) X.bf.jet(F.sp.x + (Math.random() - .5) * 9, .4, F.sp.z + 3 + Math.random() * 2, 2.6, { c: 0xa89c8e, v: 1.6, vy: .4, vie: 2.6 }); if (k === 1) { K.couper(PV3(-6.5, .5, F.sp.z + 11), PV3(-1, 5, F.sp.z), 62); K.aller(PV3(-6.0, .45, F.sp.z + 12.5), PV3(0, 12, F.sp.z + 3), 66, .6, .8); } if (k === 3) { K.couper(PV3(mp.x + .5, .55, mp.z + 2.6), PV3(-.2, 8.5, SP_Z), 70); K.aller(PV3(mp.x + .3, .5, mp.z + 3.0), PV3(0, 9.5, SP_Z), 66, .5, .7); } }, 1100);
  a(() => { F.sp.marche = false; F.sp.cri = 1.8; rugirSP(1.1); F.secousse = .8; F.sp.baisse = .12; K.couper(PV3(6.4, 15.2, SP_Z + 21), PV3(0, 17.6, SP_Z), 44); K.aller(PV3(4.2, 15.6, SP_Z + 19), PV3(0, 18, SP_Z), 39, .6, .9); }, 2100);   // (sa tête, à hauteur des toits)
  a(() => { F.parle = RA; F.sp.baisse = .34; RA.cible = null; direGB(RA, "Oh non… J'ai essayé de penser à la chose la plus inoffensive qui soit… un souvenir d'enfance… le Bibendum Chamallow !", 6200); planGB(K, RA, -1, 1.7, 36, .3); }, 3300);
  a(() => { K.couper(PV3(RA.x + 1.0, .75, RA.z + 2.9), PV3(0, 7, SP_Z), 66); K.aller(PV3(RA.x + .7, .7, RA.z + 2.6), PV3(0, 8.6, SP_Z), 60, .5, .7); }, 3100);
  a(() => { F.parle = VE; VE.cible = null; direGB(VE, "Bravo, Ray. Bon : tout le monde devant la voiture, en ligne ! Personne ne tire avant mon signal !", 5000); planGB(K, VE, 1, 1.5, 34, .25); }, 2700);
  a(() => { K.couper(PV3(GARE_GB[0] - 5.4, .5, LIGNE_SP - 2.4), PV3(GARE_GB[0] - 1, 1, LIGNE_SP + 1), 52); K.aller(PV3(GARE_GB[0] - 4.2, .7, LIGNE_SP - 3.4), PV3(GARE_GB[0], 1.2, LIGNE_SP), 46, .6, .9); const xs = [GARE_GB[0] - 3.2, GARE_GB[0] - 1.6, GARE_GB[0] + 1.6, GARE_GB[0] + 3.2]; S.persos.forEach((p, k) => { p.vit = 3.4; p.cible = [xs[k], LIGNE_SP]; p.regard = [xs[k], -30]; }); }, 2400);
  let i = 0, fini = false, clk = 0, prec = performance.now(); preparerBreche(); chaufferGB();
  const finir = () => { if (fini) return; fini = true; M.cineSeul = null; combatSPGB(); };
  M.passerBtn = boutonPasser(() => { cielVertGB(1); F.cielT = 9; if (!F.trou) { F.trou = trouFacadeGB(); eclatsGB(F); } finir(); });
  M.cine = { maj: now => { if (fini) return; const d = Math.min(50, Math.max(0, now - prec)); clk += d * (M.vite || 1); prec = now; const dt = d / 1000;
    while (i < etapes.length && clk >= etapes[i][0]) { etapes[i][1](); i++; } if (i >= etapes.length && clk > t) { finir(); return; }
    gyroEcto(E, true, now); if (F.cielT != null) { F.cielT += dt; cielVertGB(Math.min(1, F.cielT / 3), dt); }
    const B = F.sp; if (B.marche) { B.x += (F.vaX || 0) * dt; if (F.vaZ) B.z = Math.min(SP_Z, B.z + F.vaZ * dt); } majSPGB(B, now, dt);
    animerEclatsGB(F, dt); F.secousse = Math.max(0, F.secousse - dt * 1.6); K.maj(dt, F.secousse, .9); } }; }
// le combat contre le Bibendum, devant l'Ecto-1
function combatSPGB() { const F = M.gbFinale, moi = M.gens.get(M.moiNum); if (!F || !moi) return; finCine();
  if (M.gbCombat) finCombatGB(); const S0 = M.gbScene;
  const C = M.gbCombat = { L: M.L, sp: true, nom: "BIBENDUM CHAMALLOW", pvMax: PV_SP, vies: 4, pv: PV_SP, rayons: new Map(), cailloux: [], prep: null, t: 0, jet: 4, ordre: 3.2, fini: false };
  const xs = [GARE_GB[0] - 3.2, GARE_GB[0] - 1.6, GARE_GB[0] + 1.6, GARE_GB[0] + 3.2];
  M.gbScene.persos.forEach((p, k) => { p.x = xs[k]; p.z = LIGNE_SP; p.cible = null; p.regard = [xs[k], -30]; p.tirT = Math.random(); });
  moi.g.position.set(GARE_GB[0], 0, LIGNE_SP); moi.cible = null; moi.chemin = []; envoyerWS({ t: "aller", x: GARE_GB[0], z: LIGNE_SP });
  Object.assign(moi.info, { tenue: "ghostbuster", couleur: "#c9b98f", bas: "#c9b98f", pieds: "#2a2522", gbDos: true }); dessinerCorps(moi);
  Object.assign(F.sp, { x: 0, z: SP_Z, cap: 0, marche: false, baisse: .30 }); F.sp.G.visible = true;
  if (M.gbChef) { setTimeout(() => { if (M && M.gens.get(CHEF_GB)) retirerAncien(CHEF_GB); if (M) M.gbChef = false; }, 200); }
  if (F.rayons) { C.rayons = F.rayons; F.rayons = null; } moi.regardeA = PV3(0, 0, SP_Z); moi.regardeVite = true; S0.voir = null; hudGB(C); musiqueGB(true, "gb-geant");   // (la musique du combat contre le géant)
  const gx = GARE_GB[0], POS = PV3(gx, 3.1, LIGNE_SP + 9), VIS = PV3(gx * .5, 9.4, SP_Z), K = C.K = camGB(PV3(gx - 3.6, .62, LIGNE_SP - 3.4), PV3(gx, 1.35, LIGNE_SP), 48); K.aller(PV3(gx - 1.6, .75, LIGNE_SP - 3.6), PV3(gx, 1.35, LIGNE_SP), 42, .6, .8); let prec = performance.now(), T = 0, plan = 0;
  M.cine = { gb: false, fov: [66, 84], maj: now => { const dt = Math.min(.05, Math.max(0, (now - prec) / 1000)); prec = now; T += dt; if (!C.boum) { if (plan === 0 && T > 1.7) { plan = 1; K.couper(PV3(gx + 1.2, 1.2, LIGNE_SP + 3.4), PV3(0, 11, SP_Z), 58); K.aller(POS, VIS, 66, 2, 2); } if (plan === 1) { VIS.set(F.sp.x * .5 + gx * .5, 9.4, SP_Z); K.viser(VIS, 2); } }
    K.maj(dt, F.secousse * .8, C.boum ? .8 : .4); if (plan === 1 && !C.boum && T > 4) M.cine.fov = [66, 84]; } }; }
// sur le Bibendum : là où les faisceaux le touchent, sa peau brûle, rougeoie, fond en coulures ; des gouttes de guimauve en tombent, des flammes s'y accrochent
function brulerSP(C, B, P, cle, now) { const X = fxGB(); if (Math.random() < .5) X.go.jet(P.x, P.y, P.z + .3, { n: 3, c: 0xf4efe4, v: 1.6, vz: 2, vy: .5, vie: 2.4, taille: .16 });
  C.spT = C.spT || {}; if (C.spT[cle] && now - C.spT[cle] < 120) return; C.spT[cle] = now; if (!B.bruler(P)) return; X.bf.jet(P.x, P.y, P.z + .6, 1.6, { n: 2, c: 0x6a625a, v: .5, vy: 1.6, vie: 2.4 });
  if (Math.random() < .5) flammeGB(P, PV3(0, 0, 1), 1.5, 6, B.G); }
/* un bloc de maçonnerie arraché à la façade : il le soulève, l'arme au-dessus de sa tête, le lance */
function rocherGB(C, B, cibleP, verMoi, p) { const o = gravatGB(.75 + Math.random() * .45); o.userData.dyn = true; o.visible = false; M.scene.add(o); C.prep = { i: cibleP.x < B.x ? 0 : 1, u: 0, o, arr: cibleP.clone(), moi: verMoi, p, parti: false }; sonBruit(.3, 400, .3); if (Math.random() < .55) { rugirSP(.9); B.cri = .9; } }
function armerRocher(C, B, dt) { const q = C.prep; if (!q) return; q.u += dt / 1.15; B.frappe[q.i] = Math.min(1, q.u); if (!q.parti) { q.o.visible = q.u > .12; q.o.position.copy(B.main(q.i)); q.o.rotation.x += dt; if (q.u > .62) { q.parti = true; C.cailloux.push({ o: q.o, dep: q.o.position.clone(), arr: q.arr, u: 0, dur: 1.15 + Math.random() * .3, moi: q.moi, p: q.p }); } } if (q.u >= 1) { B.frappe[q.i] = 0; C.prep = null; } }
function animerCombatSP(dt, now) { const C = M.gbCombat, F = M.gbFinale; if (!C || !C.sp || !F) return; if (C.L !== M.L) { finCombatGB(); return; } const moi = M.gens.get(M.moiNum), B = F.sp; if (!moi || !B) return; C.t += dt;
  gyroEcto(M.L.ecto1, true, now); cielVertGB(C.boum ? Math.max(0, 1 - C.boum.t / 4) : 1, dt); animerEclatsGB(F, dt);   /* (après l'explosion, le ciel redevient normal) */ animerFlammes(C, dt); F.secousse = Math.max(0, F.secousse - dt * 1.6);
  if (!C.fini) { B.vx = Math.cos(C.t * .35) * 1.4; B.x = Math.sin(C.t * .35) * 4; B.cap = B.vx * .10; armerRocher(C, B, dt); } else B.vx = 0; B.marche = !C.fini && !C.prep; majSPGB(B, now, dt);
  { const e = equiperMoiGB(); if (e) { e.tire = false; e.viser = C.boum || C.ordre > 2.2 ? null : e.viser || PV3(B.x, 9, B.z); } } for (const p of M.gbScene ? M.gbScene.persos : []) { p.tire = false; p.viser = C.boum || C.ordre > 2.2 ? null : p.viser || PV3(B.x + p.x * .5, 9, B.z); }
 
  if (!C.boum) { C.rugT = (C.rugT == null ? 5 : C.rugT) - dt; if (C.rugT <= 0) { C.rugT = 6 + Math.random() * 6; rugirSP(); B.cri = 1.2; } }
  if (C.boum || C.ordre > 0) sonEffluves(0);
  if (C.boum) { animerBoumGB(C, dt, now); return; }
  if (C.ordre > 0) { C.ordre -= dt; if (C.ordre <= 0) { M.cine.gb = true; bulle(`<b style="color:#b5573c">Venkman</b> : FEU !`, 2200); sonBruit(.3, 900, .2); } return; }
  const ray = M.gbRay || (M.gbRay = new THREE.Raycaster()); const vus = new Set(); M.gbCibleVue = new THREE.Vector3(B.x, SP_H * .5, B.z);
  // touché ? (là où le faisceau rencontre sa guimauve : les boules du corps, de la tête, des bras et des jambes)
  const touche = (A, dir) => B.toucher(A, dir);
  const tir = (cle, A, dir, degats) => { let B2 = touche(A, dir);
    if (B2) { C.pv -= degats * dt; C.touche = true; brulerSP(C, B, B2, cle, now); } else { const k = dir.y < -.01 ? -A.y / dir.y : 40; B2 = A.clone().addScaledVector(dir, Math.min(40, k));
      if (dir.y < -.01 && k < 40 && (!C.brT || !C.brT[cle] || now - C.brT[cle] > 30)) { C.brT = C.brT || {}; C.brT[cle] = now; brulerGB(C, { point: B2.clone(), face: { normal: new THREE.Vector3(0, 1, 0) }, object: { matrixWorld: new THREE.Matrix4() } }, dir, cle); } }   // (le pavé brûlé)
    rayonGB(C, cle, A, B2, 1.15); vus.add(cle); return B2; };
  if (M.gbVisee && !C.fini) { const A = canonMoiGB(moi), e = equiperMoiGB();
    ray.setFromCamera(new THREE.Vector2(M.gbVisee.x, M.gbVisee.y), M.camera); const P = touche(ray.ray.origin, ray.ray.direction) || ray.ray.at(30, new THREE.Vector3());
    const dir = P.clone().sub(A).normalize(); if (e) { e.viser = P.clone(); e.tire = true; } tir("moi", A, dir, 4);
    // le faisceau détruit les blocs qu'il croise
    for (const c of C.cailloux) if (!c.mort && ray.ray.distanceToPoint(c.o.position) < .6) { c.mort = true; poussiereGB(F, c.o.position.clone(), 2.5, 0xb8aea4); sonBruit(.25, 1400, .3); M.scene.remove(c.o); }
  }
  for (const p of M.gbScene ? M.gbScene.persos : []) { if (C.fini) break; p.tirT -= dt; if (!(p.rafale > 0) && p.tirT <= 0) { p.rafale = 1.5 + Math.random() * 2; p.ecart = new THREE.Vector3((Math.random() - .5) * 8, 4 + Math.random() * 14, 0); }
    if (p.rafale > 0) { const but = new THREE.Vector3(B.x + p.ecart.x, p.ecart.y, B.z); p.tire = true; p.viser = but; const A = p.canon(); tir(p.cle, A, but.clone().sub(A).normalize(), .45); p.rafale -= dt; if (p.rafale <= 0) p.tirT = 1 + Math.random() * 2.5; } }
  for (const [k, r] of C.rayons) if (!vus.has(k)) r.g.visible = false;
  sonEffluves(vus.size, C.touche); C.touche = false;
  // il lance des blocs de pierre sur nous cinq
  if (!C.fini && !C.prep) { C.jet -= dt; if (C.jet <= 0) { C.jet = 1.6 + Math.random() * 1.4; const k = Math.floor(Math.random() * 5), p = k < 4 ? M.gbScene.persos[k] : null, cp = p ? new THREE.Vector3(p.x, 0, p.z) : moi.g.position.clone().setY(0);
    rocherGB(C, B, cp.add(new THREE.Vector3((Math.random() - .5) * .8, 0, (Math.random() - .5) * .8)), !p, p); } }
  for (let k = C.cailloux.length - 1; k >= 0; k--) { const c = C.cailloux[k]; if (c.mort) { C.cailloux.splice(k, 1); continue; } c.u += dt / c.dur; const u = Math.min(1, c.u);
    c.o.position.lerpVectors(c.dep, c.arr, u); c.o.position.y = c.dep.y * (1 - u) + c.arr.y * u + Math.sin(Math.PI * u) * 7 + .4; c.o.rotation.x += dt * 5; c.o.rotation.z += dt * 3; if (Math.random() < dt * 22) fxGB().bf.jet(c.o.position.x, c.o.position.y, c.o.position.z, .8, { c: 0x9a8d80, v: .2, vy: .2, vie: 1.2 });
    if (u >= 1) { C.cailloux.splice(k, 1); poussiereGB(F, c.arr.clone().setY(.4), 3); sonBruit(.5, 260, .6); F.secousse = .8;
      if (c.moi && !C.fini) { C.vies--; const d = voile("background:radial-gradient(circle,rgba(0,0,0,0) 30%,rgba(160,20,10,.6));opacity:1", 900); setTimeout(() => d.remove(), 600);
        bulle(C.vies > 0 ? `<b style="color:#b5573c">Winston</b> : Attention ! Ça va, ${esc(prenomSH())} ?` : "<b>Le Bibendum vous a écrasés…</b> On se relève, et on recommence !", 3000);
        if (C.vies <= 0) setTimeout(() => { if (M && M.gbCombat === C) { C.vies = 4; C.pv = PV_SP; hudGB(C); } }, 3200); }
      else if (c.p) { c.p.choc = 1; if (Math.random() < .5) bulle(`<b style="color:#b5573c">${esc(c.p.nom)}</b> : ${esc(["Ouh là !", "C'était moins une !", "Il vise bien, le bougre !"][Math.floor(Math.random() * 3)])}`, 2200); } } }
  hudGB(C);
  if (!C.fini && C.pv <= 0) { C.pv = 0; C.fini = true; M.gbVisee = null; for (const r of C.rayons.values()) r.g.visible = false; if (C.prep) { M.scene.remove(C.prep.o); C.prep = null; } B.frappe[0] = B.frappe[1] = 0; if (C.hud) C.hud.style.display = "none"; C.boum = { t: 0, pluie: 0 }; rugirSP(1.5); sonBruit(3, 140, 1); sonBruit(1.5, 900, .8); F.secousse = 2; } }
/* l'explosion : il gonfle, sa peau craque et rougeoie… puis la boule de feu, l'onde de choc, des paquets de guimauve projetés dans toute la cour, la fumée qui monte */
const T_BOUM = 1.5;
function explosionGB(X, B, dt, t) { const F = M.gbFinale, fx = fxGB(), cy = SP_H * .46, cz = B.z + 1.5;
  if (t < T_BOUM) { const u = t / T_BOUM; B.boum = u * u * 1.6 + Math.sin(t * 40) * .06 * u; B.cri = 1; F.secousse = Math.max(F.secousse, u * 1.1); F.lum.intensity = 120 * u * u; if (Math.random() < .8) { const P = B.G.localToWorld(PV3((Math.random() - .5) * 9, 6 + Math.random() * 12, .6)); fx.go.jet(P.x, P.y, P.z, { n: 5, c: 0xf4efe4, v: 5, vz: 4, vie: 2.6, taille: .22 }); fx.et.jet(P.x, P.y, P.z, { n: 6, c: 0xffa040, v: 7, vz: 3, vie: .7, taille: .09 }); } return; }
  const e = t - T_BOUM; if (!X.feu) { X.feu = true; B.G.visible = false; eteindreGB(); const l = MD.ectos.leger();
    if (fx.ex) { fx.ex.tir(B.x, cy, cz, 9, { dy: .3, dz: .6, souffle: 1.2, sol: 0 }); fx.ex.tir(B.x - 2.5, cy + 4.5, cz, 6, { retard: .10, dx: -.4, dy: .8, dz: .3 }); fx.ex.tir(B.x + 2.5, cy - 5, cz + .5, 6, { retard: .18, dx: .4, dy: .2, dz: .6 }); fx.ex.choc(B.x, .1, cz, 9); }
    for (let k = 0; k < (l ? 5 : 9); k++) { const a = k / 9 * 6.283; fx.go.jet(B.x + Math.cos(a) * 2.5, cy + Math.sin(a) * 6, cz, { n: l ? 40 : 90, c: 0xf6f1e8, v: 11, vx: Math.cos(a) * 5, vy: 5 + Math.sin(a) * 4, vz: 9, vie: 4.2, taille: .34 }); }
    fx.et.jet(B.x, cy, cz, { n: 420, c: 0xffb050, v: 22, vy: 6, vz: 6, vie: 2.6, taille: .16 });
    for (let k = 0; k < 46; k++) fx.bf.jet(B.x + (Math.random() - .5) * 9, 1 + Math.random() * 20, cz + Math.random() * 2, 5.5, { c: k % 3 ? 0xe9e2d6 : 0x8c8078, v: 3.4, vy: 2.2, vz: 3, vie: 5.5, etale: .5 }); }
  F.lum.intensity = e < .12 ? 900 * e / .12 : 900 * Math.pow(Math.max(0, 1 - (e - .12) / 3), 2.4); if (e < 2.5) F.secousse = Math.max(F.secousse, 2.4 * (1 - e / 2.5));
  if (e > .8 && e < 6 && Math.random() < dt * 14) fx.bf.jet(B.x + (Math.random() - .5) * 10, 2 + Math.random() * 12, B.z - 2, 5, { c: 0xb8b0a6, v: .8, vy: 2.4, vie: 5 }); }
// la guimauve sur un personnage : des paquets blancs et des coulures, découpés exactement sur sa silhouette
function gooToile(img) { const w = img.width, h = img.height; return toile(w, h, (x) => {
  for (let k = 0; k < 46; k++) { const cx = Math.random() * w, cy = Math.random() * h * .9, r = w * (.05 + Math.random() * .11), g = x.createRadialGradient(cx - r * .3, cy - r * .3, r * .1, cx, cy, r);
    g.addColorStop(0, "#ffffff"); g.addColorStop(.7, "#f3f0e8"); g.addColorStop(1, "#d6d1c4"); x.fillStyle = g; x.beginPath(); x.ellipse(cx, cy, r, r * (.6 + Math.random() * .5), Math.random() * 3, 0, 7); x.fill(); }
  x.fillStyle = "#f6f3ec"; for (let k = 0; k < 14; k++) { const cx = Math.random() * w, cy = Math.random() * h * .7, l = h * (.05 + Math.random() * .16), lw = w * (.025 + Math.random() * .03); x.fillRect(cx - lw / 2, cy, lw, l); x.beginPath(); x.arc(cx, cy + l, lw * .8, 0, 7); x.fill(); }
  x.globalCompositeOperation = "destination-in"; x.drawImage(img, 0, 0, w, h); }); }
function couvrirGoo(cible) {   // (un bonhomme de papier : un calque collé sur sa silhouette)
  const p = cible, c = p.corps, im = c && c.material.map && c.material.map.image; if (!im || !im.width) return false;
  if (p.goo) return true;
  const t = new THREE.CanvasTexture(gooToile(im)); t.colorSpace = THREE.SRGBColorSpace;   // (collé sur le corps lui-même, dessiné par-dessus : il suit ses mouvements)
  const mat = { map: t, alphaTest: .5, transparent: true, depthWrite: false }, o = c.isSprite ? new THREE.Sprite(new THREE.SpriteMaterial(mat)) : new THREE.Mesh(c.geometry, new THREE.MeshBasicMaterial(mat));
  if (!c.isSprite) o.position.z = .012; o.renderOrder = 12; c.add(o); p.goo = o; return true; }
function animerBoumGB(C, dt, now) { const F = M.gbFinale, X = C.boum, B = F.sp, E = M.L.ecto1, K = C.K, fx = fxGB(); X.t += dt; const t = X.t, moi = M.gens.get(M.moiNum), gx0 = GARE_GB[0];
  if (!X.plan) { X.plan = 1; K.aller(PV3(gx0 * .4, 1.4, LIGNE_SP + 5.4), PV3(B.x, 10.5, B.z), 58, .9, 1.4); M.gbDit = null; }
  explosionGB(X, B, dt, t);
  if (t > T_BOUM && !X.eclair) { X.eclair = true; const d = voile("background:radial-gradient(circle,#fffbe8 0%,#ffd890 45%,rgba(255,150,60,.7) 100%);opacity:1;transition:opacity .7s ease-out", 1200); d.getBoundingClientRect(); d.style.opacity = "0"; }
  if (t > T_BOUM + .9 && X.plan === 1) { X.plan = 2; K.couper(PV3(gx0 - 7.4, 3.2, LIGNE_SP + 7.5), PV3(gx0 - .4, 1.4, LIGNE_SP - 1), 56); K.aller(PV3(gx0 - 6.2, 2.2, LIGNE_SP + 7), PV3(gx0, 1.2, LIGNE_SP), 50, .5, .7); }   // (la pluie sur la cour, la voiture et nous)
  // la pluie de guimauve : chaque paquet tombe, et s'étale là où il s'écrase — le pavé, la voiture
  if (t > T_BOUM + .5 && t < 7.4 && (X.pluie -= dt) < 0) { X.pluie = MD.ectos.leger() ? .06 : .03; for (let k = 0; k < 2; k++) { const surV = E && Math.random() < .10, x = surV ? E.position.x + (Math.random() - .5) * 1.5 : (Math.random() - .5) * 24, z = surV ? E.position.z + (Math.random() - .5) * 4.6 : -16 + Math.random() * 30, sol = surV ? 1.62 : 0, y = 15 + Math.random() * 7, tb = Math.sqrt(2 * (y - sol) / 9.8); fx.go.jet(x, y, z, { n: 1, c: 0xf6f1e8, v: 0, vie: 9, taille: .5 }); fx.gui.poser(x, sol, z, 0, 1, 0, surV ? .7 + Math.random() * .7 : 1.3 + Math.random() * 1.9, tb); } }
  // et toute la cour : les façades, les flancs de la voiture ; elle nous tombe dessus aussi
  if (t > T_BOUM + 1.1 && !X.partout) { X.partout = true; const nM = MD.ectos.leger() ? 30 : 64;
    for (let k = 0; k < nM; k++) { const c = Math.floor(Math.random() * 3), y = 1 + Math.random() * 13; if (c === 0) fx.gui.poser((Math.random() < .5 ? -1 : 1) * (7.5 + Math.random() * 5), y, -17.6, 0, 0, 1, 1.4 + Math.random() * 2.2, Math.random()); else fx.gui.poser(c === 1 ? -12.3 : 12.3, Math.min(y, 6), -14 + Math.random() * 27, c === 1 ? 1 : -1, 0, 0, 1.2 + Math.random() * 1.8, Math.random()); }
    if (E) for (const s of [-1, 1]) for (let k = 0; k < 4; k++) fx.gui.poser(E.position.x + s * 1.05, .6 + Math.random() * .7, E.position.z + (Math.random() - .5) * 4.6, s, 0, 0, .7 + Math.random() * .6, Math.random()); }
  if (t > T_BOUM + 1.2 && !X.reunis) { X.gk = Math.min(.8, (X.gk || 0) + dt * .5); for (const p of M.gbScene.persos) p.guimauve = X.gk; const e = equiperMoiGB(); if (e) e.guimauve = X.gk; }
  if (t > 4.2 && !X.ecran) { X.ecran = true; MD.ectos.ecran(1, 2600); }
  // la dernière scène : tous les six réunis devant l'Ecto-1, couverts de guimauve
  if (t > 5.9 && !X.reunis) { X.reunis = true; const gx = GARE_GB[0] - 3.4, gz = GARE_GB[1] - 2.2;
    M.gbScene.persos.forEach((p, k) => { p.x = gx + [-1.7, -.8, 1.0, 1.9][k]; p.z = gz + [.3, -.2, -.2, .3][k]; p.cible = null; p.regard = [gx + .2, gz - 6]; p.choc = 0; });
    if (moi) { moi.info.gbDos = false; moi.g.position.set(gx + .1, 0, gz - .4); moi.cible = null; moi.chemin = []; }
    const P = (M.ctx.pnj && M.ctx.pnj()) || {}; if (!M.gens.has(CHEF_GB)) { M.gbChef = true; X.chef = ajouterAncien({ numero: CHEF_GB, nom: P.nom || "Le chef de poste", tenue: P.tenue || "garde", couleur: P.couleur || "#1c2541", bas: P.bas, pieds: P.pieds, reglage: P.reglage || null, teteUrl: P.tete_v ? M.ctx.urlTetePNJ(P.tete_v) : "images/pere-tete.png", pnj: true, x: gx - 2.8, z: gz + .6 }); }
    moi && (moi.regardeA = PV3(gx + .2, 0, gz - 6)); if (F.sp) F.sp.G.visible = false; X.large = [PV3(gx + .2, 1.5, gz - 5.4), PV3(gx + .1, 1.1, gz)]; K.couper(PV3(gx + 2.8, .5, gz - 4.6), PV3(gx, 1.0, gz), 44); K.aller(X.large[0], X.large[1], 40, .45, .7); }
  if (X.reunis) { for (const p of M.gbScene.persos) p.guimauve = .8; const e = equiperMoiGB(); if (e) e.guimauve = .8; for (const q of [moi, X.chef]) if (q && !(q.av3 && q.av3.gbEq)) couvrirGoo(q); }
  if (t > 6.2 && !X.chanson) { X.chanson = true; musiqueGB(true, "gb-chanson"); }   // (la chanson du film, sur la dernière scène)
  const lignes = [[7.4, "Venkman", "…On l'a eu ?"], [9.6, "Ray", "On est couverts de guimauve ! De la tête aux pieds !"], [12.8, "Winston", "J'adore ce boulot. Mais là, je veux une prime."],
    [16, "chef", "Une PRIME ?! Le mess brûlé, du slime jusqu'au plafond, une façade éventrée… et maintenant de la GUIMAUVE partout !"], [21.6, "Venkman", "Voyez le bon côté : vous n'aurez plus jamais besoin d'acheter de sucre."],
    [25.2, "chef", "Le Président arrive dans CINQ MINUTES ! Vous allez me nettoyer tout ça ! TOUT DE SUITE !"], [30, "Egon", "Techniquement, la guimauve est biodégradable. Dans quatre cents ans, environ."],
    [33.6, "Ray", "Hé ! On a quand même sauvé la caserne !"], [36.8, "Venkman", "Exactement. On est venus, on a vu… et on vous envoie la facture."]];
  for (const [tt, qui, txt] of lignes) if (t > tt && !X["l" + tt]) { X["l" + tt] = true; const n = X.nP = (X.nP || 0) + 1; if (qui === "chef") { const ch = M.gens.get(CHEF_GB); if (ch) { dire(CHEF_GB, txt); M.gbDit = { p: ch, fin: performance.now() + 4800 }; if (n === 4) planGB(K, ch, 1, 2.4, 40); else { K.couper(X.large[0].clone().add(PV3(-1.6, -.5, .6)), X.large[1], 46); K.aller(X.large[0], X.large[1], 42, .4, .6); } } } else { const p = M.gbScene.persos.find(q => q.nom === qui); direGB(p, txt, 3400); planGB(K, p, n % 2 ? 1 : -1, 1.6, 35); } }
  if (t > 38.9 && !X.adieu) { X.adieu = true; K.couper(X.large[0].clone().add(PV3(0, -.4, 1)), X.large[1], 42); K.aller(X.large[0].clone().add(PV3(-.6, 1.6, -3.2)), X.large[1].clone().setY(1.6), 50, .5, .6); }   // (la caméra s'éloigne : tous les six, la voiture, la cour toute blanche)
  // le chef de poste, furieux, saute sur place en tapant des pieds
  const ch = M.gens.get(CHEF_GB); if (ch) { const rage = (t > 16 && t < 21.4) || (t > 25.2 && t < 29.8); ch.g.position.y = rage ? Math.abs(Math.sin(t * 9)) * .45 : 0; if (rage && Math.sin(t * 9) * Math.sin((t - dt) * 9) < 0) sonBruit(.12, 220, .25); }
  if (t > 40.5 && !X.fin) { X.fin = true; finGB(); } }
// FIN : le logo, et le mot FIN ; la plaque disparaît du sol ; retour dans la vraie cour, à côté de l'Ecto-1
function finGB() { const d = voile("background:rgba(8,8,10,.92);opacity:0;display:grid;place-items:center;align-content:center;gap:18px", 7400);
  d.innerHTML = '<img src="images/gb/titre.webp" alt="Ghostbusters" style="width:min(80%,640px);background:#fff;padding:14px 22px;border-radius:18px;box-shadow:0 6px 30px rgba(0,0,0,.6)"><div style="font:900 64px/1 Georgia,serif;color:#fff;letter-spacing:8px;text-align:center">FIN</div>';
  let u = 0; const it = setInterval(() => { u += .05; if (!d.isConnected) { clearInterval(it); return; } d.style.opacity = String(Math.min(1, u * 1.6, (7 - u * 1.4) / 1.4)); if (u * 1.4 > 7) clearInterval(it); }, 70);
  envoyerWS({ t: "plaque_fin" });
  const L0 = M.L; setTimeout(() => { if (!M || M.L !== L0) return; finCombatGB(); M.gbChef = false; M.gbFinale = null; M.gbActe = 0; M.gbCapture = false; M.gbGare = false; changerLieu("grande", [GARE_GB[0] - 3.4, GARE_GB[1] - .2], -Math.PI / 2); }, 6200); }

({ cineArriveeGB, cineFinaleGB, combatGB, garerGB, animerGB, animerSlimer, animerCombatGB, animerCombatSP, musiqueGB, titreGB, sireneGB, finCombatGB });
