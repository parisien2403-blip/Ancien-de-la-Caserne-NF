/* (10.569) les gens de la caserne, sculptés comme les enfants (outils/decors/caserne_gens.py) : les gendarmes, le chef, les barmen, Manu, les éboueurs, le professeur, Maman,
   les musiciens, les chanteurs, les danseurs. Des visages inventés : aucune photo.
   Le jeu choisit toujours la « pose » du bonhomme dessiné (p.corps.material.map) ; ici, cette pose n'est plus une image mais un nom, et le squelette va la prendre.
   Chargé par la matrice au premier personnage, exécuté chez elle (eval direct). */
const CG_lg = PETIT || MOBILE || GPU_MODESTE, CG_V = () => new THREE.Vector3(), CG_JETONS = {};
const CG_jeton = k => { const t = CG_JETONS[k] || (CG_JETONS[k] = Object.assign(new THREE.Texture(), { cle: k })); t.dispose = () => {}; return t; };
const CG_POSES = "repos mi haut disco1 disco2 genoux1 genoux2 madison1 madison2 madison3 madison4 madison5 dos thriller1 thriller2 thriller3 profil profilD assis assisSV boire vespa slow slowD salut camescope guitare1 guitare2 ymcaY ymcaM ymcaC ymcaA chant1 chant2 clavier1 clavier2 batterie0 batterie1 batterie2 batterie3 canne1 canne2 canne3 canne3D canne4 mix1 mix2 mix3 servir ranger essuyer".split(" ");
/* --- les poses. En mètres, le personnage regarde vers +z, sa gauche est en +x. G, D : les paumes ; cG, cD : vers où va le coude ; pG, pD : les chevilles ; b : le bassin (décalage) ;
   bu, te : le buste et la tête (tournés) ; abs : les mains visent un point du monde, pas du buste --- */
const CG_R = { G: [.235, .735, .035], D: [-.235, .735, .035] };
const CG_POSE = {
  repos: () => ({}),
  dos: () => ({ G: [.40, 1.10, .22], D: [-.40, 1.10, .22] }),
  mi: () => ({ G: [.42, 1.16, .30], D: [-.42, 1.16, .30], g: .03 }),
  haut: () => ({ G: [.34, 1.92, .06], D: [-.34, 1.92, .06], cG: [1, 0, .2], cD: [-1, 0, .2] }),
  disco1: () => ({ D: [-.50, 1.84, .10], G: [.215, .99, .10], cG: [1, .1, -.6], cD: [-1, -.2, 0], pG: [.21, .06, .06], pD: [-.13, .06, 0], b: [-.05, -.02, 0], bu: [0, -.12, 0], te: [-.22, -.38, 0], ge: 1 }),
  disco2: () => ({ D: [.33, .80, .30], G: [.215, .99, .10], cG: [1, .1, -.6], cD: [-.7, -.2, .5], pG: [.21, .06, .06], pD: [-.13, .06, 0], b: [.05, -.04, 0], bu: [.10, .22, 0], te: [.16, .20, 0], ge: 1 }),
  genoux1: () => ({ G: [.10, .56, .30], D: [-.10, .56, .30], b: [0, -.20, -.05], bu: [.52, 0, 0], te: [-.42, 0, 0], pG: [.17, .06, 0], pD: [-.17, .06, 0], jG: [.75, 0, 1], jD: [-.75, 0, 1], abs: 1 }),
  genoux2: () => ({ G: [-.10, .56, .30], D: [.10, .56, .30], b: [0, -.20, -.05], bu: [.52, 0, 0], te: [-.42, 0, 0], pG: [.17, .06, 0], pD: [-.17, .06, 0], jG: [-.42, 0, 1], jD: [.42, 0, 1], abs: 1 }),
  madison1: () => ({ G: [.36, 1.02, .20], D: [-.36, 1.02, .20], pD: [-.34, .065, .10], b: [.03, -.03, 0] }),
  madison3: () => ({ G: [.36, 1.02, .20], D: [-.36, 1.02, .20], pG: [.34, .065, .10], b: [-.03, -.03, 0] }),
  madison2: () => ({ G: [.026, 1.24, .36], D: [-.026, 1.24, .36], cG: [1, -.5, 0], cD: [-1, -.5, 0] }),
  madison4: () => ({ G: [-.03, .80, .30], D: [-.13, .80, .30], pD: [-.09, .42, .16], b: [.03, 0, 0], bu: [.16, 0, 0] }),
  madison5: () => ({ G: [.13, .80, .30], D: [.03, .80, .30], pG: [.09, .42, .16], b: [-.03, 0, 0], bu: [.16, 0, 0] }),
  thriller1: () => ({ G: [.50, 1.52, .32], D: [.12, 1.45, .40], cG: [1, -.3, 0], cD: [-1, -.2, .3], bu: [0, .35, -.1] }),
  thriller2: () => ({ G: [-.12, 1.45, .40], D: [-.50, 1.52, .32], cG: [1, -.2, .3], cD: [-1, -.3, 0], bu: [0, -.35, .1] }),
  thriller3: () => ({ G: [.18, 1.42, .58], D: [-.18, 1.42, .58], cG: [1, -.3, 0], cD: [-1, -.3, 0], b: [0, -.05, 0] }),
  profil: () => ({ G: [.34, 1.12, .24], D: [-.30, 1.40, .30], pG: [.09, .46, .20], b: [-.03, 0, 0], bu: [0, .24, 0] }),
  profilD: () => ({ G: [.30, 1.40, .30], D: [-.34, 1.12, .24], pD: [-.09, .46, .20], b: [.03, 0, 0], bu: [0, -.24, 0] }),
  slow: () => ({ G: [.17, 1.38, .42], D: [-.17, 1.38, .42] }), slowD: () => ({ G: [.17, 1.38, .42], D: [-.17, 1.38, .42] }),
  salut: () => ({ D: [-.115, 1.605, .085], cD: [-1, -.12, .16], poing: 0 }),
  camescope: () => ({ D: [-.165, 1.475, .185], cD: [-.7, -1, .1], G: [-.03, 1.385, .25], cG: [.7, -1, .2] }),
  ymcaY: () => ({ G: [.50, 1.82, .02], D: [-.50, 1.82, .02], cG: [1, -.4, 0], cD: [-1, -.4, 0], te: [-.12, 0, 0] }),
  ymcaM: () => ({ G: [.175, 1.475, .085], D: [-.175, 1.475, .085], cG: [1, .75, .1], cD: [-1, .75, .1] }),
  ymcaC: () => ({ D: [.18, 1.94, .10], G: [.60, 1.10, .16], cD: [-1, .3, .1], cG: [.4, -1, 0], bu: [0, 0, .16], te: [0, 0, -.08], b: [-.05, 0, 0] }),
  ymcaA: () => ({ G: [.030, 1.95, .05], D: [-.030, 1.95, .05], cG: [1, 0, .1], cD: [-1, 0, .1], te: [-.10, 0, 0] }),
  /* les guitares et la basse : le manche dans la main gauche, la droite qui gratte */
  guitare1: (t, p) => { const lg = p.info.musicien === "basse" ? .04 : 0, d = p.info.enMusique === false ? 0 : Math.sin(t / 900 + p.info.numero) * .5 + .5; return { G: [.34 + lg - d * .07, 1.165 + lg * .4 - d * .031, .185], D: [-.085, 1.015, .205], cG: [.8, -1, -.2], cD: [-1, -.1, -.25], bu: [-.03, 0, 0], te: [.16, .10, 0], pG: [.17, .06, .07], pD: [-.12, .06, -.03], ge: 1 }; },
  guitare2: (t, p) => { const q = CG_POSE.guitare1(t, p); q.D = [-.075, .945, .205]; q.te = [.26, .06, 0]; return q; },
  chant1: (t) => ({ D: [-.045, 1.425, .150], cD: [-1, -.55, .1], G: [.33, .92, .18], bu: [-.04, 0, 0], te: [-.05, Math.sin(t / 1300) * .25, 0], pG: [.19, .06, .08], pD: [-.12, .06, -.04], ge: 1 }),
  chant2: (t) => ({ D: [-.045, 1.425, .150], cD: [-1, -.55, .1], G: [.42, 1.80, .30], cG: [1, -.2, 0], bu: [-.10, .10, 0], te: [-.14, .10, 0], pG: [.21, .06, .10], pD: [-.13, .06, -.06], ge: 1 }),
  clavier1: () => ({ G: [.24, 1.215, .36], D: [-.16, 1.02, .41], cG: [1, -.6, -.4], cD: [-1, -.6, -.4], bu: [.10, 0, 0], te: [.24, .10, 0] }),
  clavier2: () => ({ G: [.15, 1.235, .36], D: [-.28, .995, .41], cG: [1, -.6, -.4], cD: [-1, -.6, -.4], bu: [.12, 0, 0], te: [.30, -.10, 0] }),
  batterie0: (t, p) => CG_batt(p, [.13, .86, .33], [-.16, .86, .33], .10),
  batterie1: (t, p) => CG_batt(p, [.20, 1.00, .36], [-.26, .80, .33], .08),
  batterie2: (t, p) => CG_batt(p, [.16, .84, .38], [-.27, 1.02, .30], .10),
  batterie3: (t, p) => CG_batt(p, [.36, 1.24, .40], [-.27, .82, .33], -.02, .30),
  /* Mr Hernandez : la canne (k : son sens ; k2 : tenue à deux mains) */
  canne1: () => ({ D: [-.34, 1.62, -.08], cD: [-1, .1, .2], G: [.215, .99, .10], cG: [1, .1, -.6], k: [1, .10, -.10], pG: [.19, .06, .05], pD: [-.14, .06, 0], ge: 1 }),
  canne2: () => ({ D: [-.27, 1.88, .08], G: [.27, 1.88, .08], cD: [-1, 0, .1], cG: [1, 0, .1], k: [1, 0, 0], k0: .06, pG: [.17, .06, 0], pD: [-.17, .06, 0] }),
  canne3: () => ({ D: [-.52, 1.55, .32], cD: [-.6, -1, 0], G: [.215, .99, .10], cG: [1, .1, -.6], k: [-.80, .42, .42], te: [-.05, -.45, 0], pG: [.18, .06, .05], pD: [-.15, .06, 0], ge: 1 }),
  canne3D: () => ({ D: [.20, 1.48, .48], cD: [-.6, -.8, .5], G: [.215, .97, .06], cG: [1, .1, -.6], k: [.85, .42, .32], bu: [0, .30, 0], te: [-.05, .30, 0], pG: [.18, .06, .05], pD: [-.15, .06, 0], ge: 1 }),
  canne4: () => ({ D: [-.33, .92, .30], G: [.36, 1.88, .06], cG: [1, 0, .2], cD: [-1, -.2, -.6], k: [-.02, -1, .06], b: [0, -.05, 0], pG: [.18, .06, 0], pD: [-.16, .06, 0], ge: 1, abs: 0 }),
  /* Manu aux platines */
  mix1: (t) => ({ G: [.26 + Math.sin(t / 700) * .05, 1.06, .40], D: [-.26 + Math.sin(t / 240) * .035, 1.06, .40 + Math.cos(t / 240) * .03], cG: [1, -.5, -.4], cD: [-1, -.5, -.4], bu: [.14, 0, 0], te: [.20, Math.sin(t / 1900) * .3, 0] }),
  mix2: (t) => { const q = CG_POSE.mix1(t); q.D = [-.135, 1.55, .055]; q.cD = [-1, -.3, .3]; q.te = [.10, -.12, .16]; return q; },
  mix3: (t) => { const q = CG_POSE.mix1(t); q.D = [-.36, 1.90, .12]; q.cD = [-1, 0, .2]; q.bu = [.02, 0, 0]; q.te = [-.05, 0, 0]; return q; },
  /* au comptoir */
  servir: () => ({ D: [-.10, 1.18, .52], cD: [-.8, -1, 0], G: [.24, 1.06, .30], cG: [1, -.5, -.4], bu: [.12, .10, 0], te: [.06, 0, 0], v: "D" }),
  ranger: () => ({ D: [-.20, 1.68, .40], cD: [-1, -.6, 0], G: [.235, .80, .10], te: [-.20, 0, 0], v: "D", demi: 1 }),
  essuyer: (t) => ({ G: [.085, 1.16, .30], D: [-.055 + Math.cos(t / 190) * .035, 1.20 + Math.sin(t / 190) * .040, .31], cG: [1, -.8, 0], cD: [-1, -.8, 0], te: [.28, 0, 0], v: "G" }),
  porter: () => ({ G: [.11, 1.075, .33], D: [-.11, 1.075, .33], cG: [.8, -1, -.2], cD: [-.8, -1, -.2] }),
  boire: () => ({ assis: 1, D: [-.085, 1.385, .205], cD: [-1, -.8, .3], G: [.17, .985, .30], v: "D", te: [-.16, 0, 0] }),
  assis: () => ({ assis: 1, D: [-.16, 1.03, .34], G: [.17, .985, .30], v: "D" }),
  assisSV: () => ({ assis: 1 }), vespa: () => ({ assis: 1, G: [.24, 1.10, .42], D: [-.24, 1.10, .42] }),
  judo: () => ({ G: [.115, .70, .16], D: [-.115, .70, .16], bu: [.62, 0, 0], te: [.12, 0, 0], b: [0, 0, -.07] }),
  tatami: () => ({ G: [.125, .985, .165], D: [-.125, .985, .165], cG: [1, -.4, -.3], cD: [-1, -.4, -.3], pG: [.15, .06, .02], pD: [-.15, .06, .02] }) };
/* la batterie : assis au tabouret, les baguettes prolongent l'avant-bras ; le pied droit tape la grosse caisse */
function CG_batt(p, G, D, inc, ry = 0) { const c = M.lieu === "corbier", h = c ? .47 : .60; return { siege: h / p.s3.k, G: [G[0], G[1] - (c ? .02 : 0), G[2]], D: [D[0], D[1] - (c ? .02 : 0), D[2]], cG: [1, -.6, -.5], cD: [-1, -.6, -.5], bu: [inc, ry * .4, 0], te: [.12, ry, 0], pG: [.24, .06, .34], pD: [-.24, .06 + (p.info.enMusique ? Math.max(0, Math.sin(performance.now() / 230 * Math.PI)) * .025 : 0), .34], jG: [.5, .4, 1], jD: [-.5, .4, 1], abs: 1 }; }
/* --- qui est qui --- (10.601 : le chef de poste — cour, appartement, bar des Goonies, Corbier — et la maman gardent leur bonhomme d'avant, avec leur photo) */
const CG_NUM = { "-2": "manu", "-3": "barman1", "-120": "barman1", "-121": "barman2", "-122": "barman3", "-72": "gend1", "-88": "gend2", "-73": "gend3", "-74": "gend4", "-75": "gend5", "-76": "gend2", "-70": "ebou1", "-71": "ebou2", "-77": "profjudo", "-87": "promeneur", "-130": "docteur", "-129": "livreur9",
  "-18": "batteuse", "-19": "bassiste", "-20": "guitariste", "-27": "synthg", "-28": "synthc", "-29": "synthk", "-54": "eic", "-55": "eib", "-56": "eig", "-16": "rockgoth", "-8": "disco1", "-9": "disco2", "-10": "disco3", "-11": "danseurblanc", "-57": "vpcow", "-58": "vpouv", "-59": "vpplumes", "-60": "vpsold", "-61": "vpflic9", "-62": "vpmot", "-7": "hernandez" };
const CG_STATION = { "-60": "batteuse", "-61": "bassiste", "-62": "guitariste" };
const qui = info => { if (!info || !info.pnj || !M || !M.L || M.L.apo || M.L.lb || M.L.sh || M.L.poste || M.L.gb || estBttf(M.lieu) || /^gb-/.test(M.lieu || "") || info.vrai || info.heros) return null; return (M.lieu === "corbier" && CG_STATION[info.numero]) || CG_NUM[info.numero] || null; };
/* --- on l'habille : la sculpture à la place du panneau --- */
async function dresser(p, nom) { const S = MD.sculpte || await chargerMonde("sculpte"), f = "perso/" + nom; await S.charger(f); if (!M || M.gens.get(p.info.numero) !== p) return; libererPoses(p);
  if (p.s3) p.g.remove(p.s3.P); const P = S.personnage(f), u = P.userData, k = TAILLE_3D * hauteurDe(p) * u.stature / 1.72, O = u.os; P.scale.setScalar(k);
  const s3 = p.s3 = { P, u, k, nom, maj: animer, cap: null, v: 0, ph: Math.random() * 6, q: {}, B0: CG_V().copy(O.bassin.position), U0: CG_V().copy(O.bassin.position).add(O.buste.position), ep: Math.abs(O.bras1.position.x) };
  s3.scene = p.info.dj ? Math.PI : M.lieu === "fetes" ? 0 : M.lieu === "corbier" ? Math.PI : null;
  P.traverse(o => { if (o.isSkinnedMesh && CG_lg) o.castShadow = false; }); p.g.add(P);
  if (nom === "hernandez") { const c = s3.canne = new THREE.Group(), noir = new THREE.MeshStandardMaterial({ color: 0x141416, roughness: .3, metalness: .2 }), ar = new THREE.MeshStandardMaterial({ color: 0xd8dadc, roughness: .22, metalness: .85 }), cy = (r, h, y, m) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 12), m); o.position.y = y; c.add(o); o.castShadow = true; }; cy(.0095, .80, .32, noir); cy(.0105, .06, .73, ar); const b = new THREE.Mesh(new THREE.SphereGeometry(.024, 16, 12), ar); b.position.y = -.09; c.add(b); P.add(c); }
  p.poses = {}; for (const c of CG_POSES) p.poses[c] = CG_jeton(c);
  if (p.corps) { p.corps.material.map = p.poses.repos; p.corps.visible = false; }
  else { const H = tailleBonhomme(), geo = new THREE.PlaneGeometry(1, 1); geo.translate(0, .5, 0); const mat = new THREE.MeshBasicMaterial({ map: p.poses.repos, transparent: true, side: THREE.DoubleSide });
    p.corps = new THREE.Mesh(geo, mat); p.corps.droit = true; p.corps.userData.perso = true; p.corps.rotation.order = "YXZ"; Object.defineProperty(mat, "rotation", { get: () => p.corps.rotation.z, set: v => { p.corps.rotation.z = v; } });
    p.corps.scale.set(H * .476 * 1.6 * hauteurDe(p), H * hauteurDe(p), 1); p.corps.visible = false; p.g.add(p.corps); }   /* (le panneau reste, invisible : c'est lui qu'on touche du doigt) */
  animer(p, 1, performance.now()); }
const CG_verre = tasse => { if (tasse) { const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: 0xf6f2ea, roughness: .28 }), a = new THREE.Mesh(new THREE.LatheGeometry([[0, -.04], [.026, -.04], [.036, -.02], [.040, .035], [.037, .035], [.033, -.015], [0, -.02]].map(q => new THREE.Vector2(...q)), 20), m), c = new THREE.Mesh(new THREE.CircleGeometry(.036, 18), new THREE.MeshStandardMaterial({ color: 0x3a2012, roughness: .2 })), n = new THREE.Mesh(new THREE.TorusGeometry(.018, .005, 8, 16), m); c.rotation.x = -Math.PI / 2; c.position.y = .022; n.position.set(-.05, 0, 0); g.add(a, c, n); return g; } const g = new THREE.Group(), a = new THREE.Mesh(new THREE.CylinderGeometry(.036, .030, .125, 16, 1, true), new THREE.MeshStandardMaterial({ color: 0xe8f2f5, transparent: true, opacity: .42, roughness: .05, side: THREE.DoubleSide })), f = new THREE.Mesh(new THREE.CylinderGeometry(.030, .030, .008, 16), a.material); f.position.y = -.058; g.add(a, f); return g; };
/* --- la cinématique inverse : un bras (ou une jambe) à deux os vers un point, le coude du côté demandé --- */
const cT = { a: null }; function CG_init() { if (cT.a) return; for (const n of ["a", "d", "h", "e", "d1", "d2", "X", "Y", "Z", "w", "p"]) cT[n] = CG_V(); cT.m = new THREE.Matrix4(); cT.q = new THREE.Quaternion(); cT.qa = new THREE.Quaternion(); cT.e1 = new THREE.Euler(); }
function CG_ik(o1, o2, cible, pole, l1, l2, k, jambe) { const { d, h, d1, d2, X, Y, Z, m, q } = cT; d.copy(cible).sub(o1.position); let L = d.length(); const Lm = (l1 + l2) * .998, Li = Math.abs(l1 - l2) + .03; if (L < 1e-4) return; d.divideScalar(L); L = Math.max(Li, Math.min(Lm, L));
  h.copy(pole).cross(d); if (h.lengthSq() < 1e-6) h.set(-1, 0, 0); h.normalize(); const ca = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L), a = Math.acos(Math.max(-1, Math.min(1, ca))), cb = (l1 * l1 + l2 * l2 - L * L) / (2 * l1 * l2), b = Math.PI - Math.acos(Math.max(-1, Math.min(1, cb)));
  d1.copy(h).cross(d).multiplyScalar(-Math.sin(a)).addScaledVector(d, Math.cos(a));   /* (vers le coude) */
  X.copy(h); if (!jambe) X.negate(); Y.copy(d1).negate(); Z.copy(X).cross(Y); m.makeBasis(X, Y, Z); q.setFromRotationMatrix(m); o1.quaternion.slerp(q, k); cT.qa.setFromEuler(cT.e1.set(jambe ? b : -b, 0, 0)); o2.quaternion.slerp(cT.qa, k); }
/* --- à chaque image --- */
const CG_lisse = (Q, n, v, k) => { const a = Q[n] || (Q[n] = v.slice()); for (let i = 0; i < a.length; i++) a[i] += (v[i] - a[i]) * k; return a; };
function animer(p, dt, t) { const s = p.s3; if (!s) return; CG_init(); const u = s.u, O = u.os, P = s.P, C = p.corps, gp = p.g.position, info = p.info; C.visible = false; dt = Math.min(.1, dt);
  const cam = M.camera.position, dc = Math.hypot(cam.x - gp.x, cam.z - gp.z); if (dc > 40 && ((s.saut = (s.saut || 0) + 1) % 3)) return;
  const dx = gp.x - (s.px ?? gp.x), dz = gp.z - (s.pz ?? gp.z); s.px = gp.x; s.pz = gp.z; const vit = Math.min(6, Math.hypot(dx, dz) / Math.max(.004, dt)); s.v += ((vit > 5.9 ? 0 : vit) - s.v) * (1 - Math.exp(-dt * 9));
  let cle = (C.material.map && C.material.map.cle) || "repos"; const now = performance.now(), scene = !!(info.danseur || info.musicien || info.dj), enDanse = !!info.danse && info.danse !== "camescope" && !p.cible, marche = s.v > .22 && !(enDanse && scene);
  if (p.porteFT || p.serv && p.serv.plat && p.serv.plat.visible) cle = "porter"; if (info.numero === PROF) cle = p.salutT && now - p.salutT < 1700 ? "judo" : marche ? "repos" : "tatami";
  const assis = Number.isInteger(info.assis), E = (CG_POSE[cle] || CG_POSE.repos)(t, p); if (assis) E.assis = 1;
  /* le tour sur soi-même : le panneau s'amincissait, puis montrait son dos ; ici, il tourne vraiment */
  let tour = 0; { const sx = tailleBonhomme() * .476 * 1.6 * hauteurDe(p), r = Math.min(1, Math.abs(C.scale.x) / sx); if (enDanse && (cle === "dos" || r < .97)) { const a = Math.acos((cle === "dos" ? -1 : 1) * r); if (s.a0 == null) s.sensT = 1; if (cle === "dos" && s.a0 != null && a < s.a0 - 1e-4) s.sensT = -1; s.a0 = a; tour = s.sensT > 0 ? a : Math.PI * 2 - a; } else s.a0 = null; if (tour) { E.G = [.40, 1.12, .22]; E.D = [-.40, 1.12, .22]; } }
  /* où il regarde */
  const moi = M.moiNum && M.gens.get(M.moiNum), mp = moi && moi !== p ? moi.g.position : cam, dm = Math.hypot(mp.x - gp.x, mp.z - gp.z); let cap = s.cap, vite = 6;
  if (assis) { const T = M.L.maman; if (info.maman && T) cap = T.cap ?? -Math.PI / 2 + .1; else if (info.numero === CHEF_APPART) { const f = (M.L.meublesAppart || []).find(m => /^Fauteuil assorti/.test(m.nom) && !m.range && m.g.visible); cap = f ? f.g.rotation.y : cap ?? 0; } else { const tb = (M.L.tabourets || [])[info.assis]; if (tb && tb[2] != null) cap = tb[2]; } }
  else if (info.barmanSS && M.L.posBarSS) { cap = M.L.posBarSS.zVerre > M.L.posBarSS.z ? 0 : Math.PI; if (marche) cap += (dx > 0 ? 1 : -1) * (cap ? -1 : 1) * .9; }
  else if (info.numero === BARMAN && M.L.posBar) { cap = M.L.posBar.xVerre > M.L.posBar.x ? Math.PI / 2 : -Math.PI / 2; if (marche) cap = Math.atan2(dx, dz) * .6 + cap * .4; if (E.demi) cap += Math.PI; }
  else if (marche && Math.hypot(dx, dz) > 1e-4) { cap = Math.atan2(dx, dz); vite = 9; }
  else if (info.numero === LOOMIS) cap = Math.atan2(mp.x - gp.x, mp.z - gp.z);
  else if (s.scene != null && scene && !p.cible) cap = s.scene;
  else if (enDanse || (info.salutT && now - info.salutT < 2600) || dm < 4.5) cap = Math.atan2(mp.x - gp.x, mp.z - gp.z);
  if (cap == null) cap = Math.atan2(mp.x - gp.x, mp.z - gp.z); if (s.cap == null) s.cap = cap; { let d = cap - s.cap; d = Math.atan2(Math.sin(d), Math.cos(d)); s.cap += d * Math.min(1, dt * vite); }
  P.rotation.set(0, s.cap + tour - p.g.rotation.y, 0); if (assis) P.position.set(0, 0, 0); else P.position.set(C.position.x, Math.max(0, C.position.y), info.dj ? -.20 : 0);   /* (Manu : contre ses platines) */
  /* la marche : le pas suit la vitesse */
  const w = marche ? Math.min(1, s.v / .9) : 0; s.w = (s.w || 0) + (w - (s.w || 0)) * Math.min(1, dt * 10); s.ph += dt * (1.9 + s.v * 3.1) * (s.w > .02 ? 1 : 0); const am = s.w * Math.min(.34, .10 + s.v * .15), sn = Math.sin(s.ph), cs = Math.cos(s.ph), libreG = !E.G, libreD = !E.D;
  const b = (E.b || [0, 0, 0]).slice(), bu = (E.bu || [0, 0, 0]).slice(), te = (E.te || [0, 0, 0]).slice(); let pG = E.pG || [.080, .06, .010], pD = E.pD || [-.080, .06, .010], G = E.G || CG_R.G, D = E.D || CG_R.D;
  if (s.w > .02) { pG = [.075, .06 + Math.max(0, cs) * .085 * s.w, sn * am]; pD = [-.075, .06 + Math.max(0, -cs) * .085 * s.w, -sn * am]; b[1] += -am * am * .55 + Math.abs(cs) * .010 * s.w; bu[1] += -sn * .10 * s.w; bu[0] += .035 * s.w; if (libreG) G = [.225, .745 + Math.abs(sn) * .03, .05 - sn * am * .95]; if (libreD) D = [-.225, .745 + Math.abs(sn) * .03, .05 + sn * am * .95]; }
  /* la danse : le panneau penchait ; ici les hanches et le buste roulent, les genoux amortissent */
  const inc = C.rotation.order === "YXZ" ? C.rotation.z : 0; if (inc && !assis) { b[0] += -inc * .45; bu[2] += inc * 1.1; te[2] += -inc * .6; }
  if (enDanse && !assis && !E.siege) { const fl = .022 + (E.ge ? .02 : 0); b[1] -= fl * (1 - Math.min(1, P.position.y / .05)); if (scene && s.v > .25) { const f = Math.sin(t / 150); pG = [pG[0] + .03, .06 + Math.max(0, f) * .05, pG[2]]; pD = [pD[0] - .03, .06 + Math.max(0, -f) * .05, pD[2]]; } }
  /* il respire ; il écoute, il regarde qui s'approche */
  const re = Math.sin(t / 1350 + info.numero); bu[0] += re * .009; if (!E.D && !E.G && s.w < .1) { b[0] += Math.sin(t / 3700 + info.numero * 2) * .012; bu[2] += Math.sin(t / 3700 + info.numero * 2) * -.012; }
  if (dm < 6 && !marche && (!scene || info.dj)) { let d = Math.atan2(mp.x - gp.x, mp.z - gp.z) - s.cap; d = Math.atan2(Math.sin(d), Math.cos(d)); if (Math.abs(d) < 1.7) te[1] += Math.max(-.85, Math.min(.85, d)) * (E.te ? .5 : 1); }
  if (info.enMusique || (M.djJoue && (info.dj || info.musicien))) te[0] += Math.max(0, Math.sin(t / 230 * Math.PI)) * .09;
  let jG = E.jG || [.10, 0, 1], jD = E.jD || [-.10, 0, 1];
  if (E.assis || E.siege) { let h = E.siege; if (!h) { const tb = (M.L.tabourets || [])[info.assis]; h = (info.maman ? .46 : info.numero === CHEF_APPART ? .66 : tb && tb[3] != null ? tb[3] : .66) / s.k; } b[1] = h + .075 - s.B0.y; b[2] += -.03; if (E.assis) { if (info.sansVerre && !info.maman) { E.v = null; G = E.G = [.33, .955, .21]; D = E.D = [-.33, .955, .21]; } const bas = h < .56, ps = bas ? .06 : .30; if (!E.pG) { pG = [.105, ps, .40]; pD = [-.105, ps, .40]; } if (!E.G) G = [.13, .985, .335]; if (!E.D) D = [-.13, .985, .335]; if (info.maman) { const g2 = (t + 900) % 9000 < 1700; D = g2 ? [-.085, 1.385, .205] : [-.12, 1.03, .36]; E.cD = [-1, -.8, .2]; te[0] += g2 ? -.14 : .06; s.tasse = 1; } jG = [.12, 1, .4]; jD = [-.12, 1, .4]; if (bas) bu[0] -= .04; } }
  const kk = 1 - Math.exp(-dt * (/batterie|guitare|clavier/.test(cle) ? 19 : 12.5)), Q = s.q, bL = CG_lisse(Q, "b", b, kk), uL = CG_lisse(Q, "bu", bu, kk), tL = CG_lisse(Q, "te", te, kk), kp = s.w > .02 || enDanse ? 1 - Math.exp(-dt * 24) : kk;
  O.bassin.position.set(s.B0.x + bL[0], s.B0.y + bL[1], s.B0.z + bL[2]); O.bassin.rotation.set(0, uL[1] * -.25, bL[0] * .8); O.buste.rotation.set(uL[0], uL[1], uL[2]); O.tete.rotation.set(tL[0] - uL[0] * .5, tL[1], tL[2]);
  /* les mains */
  const { a, w: ww, p: pl, q } = cT; O.bassin.updateMatrix(); O.buste.updateMatrix(); const mains = (i, c, n, po) => { const v = CG_lisse(Q, n, c, kk), pp = CG_lisse(Q, n + "c", po, kk); a.set(v[0], v[1], v[2]); if (E.abs) { cT.m.copy(O.bassin.matrix).multiply(O.buste.matrix).invert(); a.applyMatrix4(cT.m); } else a.sub(s.U0); pl.set(pp[0], pp[1], pp[2]); CG_ik(O["bras" + i], O["avant" + i], a, pl, .305, .325, 1, false); };
  mains(1, G, "G", E.cG || [.55, -.3, -1]); mains(0, D, "D", E.cD || [-.55, -.3, -1]);
  /* les pieds restent au sol, quand le bassin bouge */
  for (const [i, c, n, po] of [[1, pG, "pG", jG], [0, pD, "pD", jD]]) { const v = CG_lisse(Q, n, c, kp), pp = CG_lisse(Q, n + "j", po, kk); a.set(v[0], v[1], v[2]); a.sub(O.bassin.position); q.copy(O.bassin.quaternion).invert(); a.applyQuaternion(q); pl.set(pp[0], pp[1], pp[2]); CG_ik(O["cuisse" + i], O["tibia" + i], a, pl, .415, .385, 1, true); }
  /* le verre dans la main, la canne */
  const av = E.v || (s.tasse && "D"); if (av && !s.verre) { s.verre = CG_verre(s.tasse); P.add(s.verre); } if (s.verre) { s.verre.visible = !!av; if (av) { const v = Q[av]; a.set(v[0], v[1], v[2]).sub(s.U0); cT.m.copy(O.bassin.matrix).multiply(O.buste.matrix); a.applyMatrix4(cT.m); s.verre.position.set(a.x + (av === "G" ? -.02 : .02), a.y + (cle === "boire" || te[0] < -.1 ? .055 : .02), a.z + .035); s.verre.rotation.x = cle === "boire" || (s.tasse && te[0] < -.1) ? -.7 : 0; } }
  if (s.canne) { const v = Q.D, kd = CG_lisse(Q, "k", E.k || [.05, -1, .22], kk); a.set(v[0], v[1], v[2]).sub(s.U0); cT.m.copy(O.bassin.matrix).multiply(O.buste.matrix); a.applyMatrix4(cT.m); s.canne.position.copy(a); ww.set(kd[0], kd[1], kd[2]).normalize(); s.canne.quaternion.setFromUnitVectors(cT.Y.set(0, 1, 0), ww); }
  if (p.serv && p.serv.plat) p.serv.plat.position.set(Math.sin(s.cap) * .36, 1.13, Math.cos(s.cap) * .36);
  /* il parle, il chante */
  const parle = p.bulle && p.bulle.isConnected !== false || (info.parleT && now < info.parleT); u.parle = parle ? 1 : 0; u.chante = /^chant/.test(cle) && (info.enMusique || M.djJoue) ? .25 + .75 * Math.abs(Math.sin(t / 260) * Math.sin(t / 610 + 1)) : info.danseur && enDanse && M.djJoue && /ymca|beegees|alive/.test(String(info.danse)) ? .15 + .55 * Math.abs(Math.sin(t / 300 + info.numero) * Math.sin(t / 730)) : null; u.vivre(t); }
const oter = p => { const s = p.s3; if (!s) return; p.g.remove(s.P); s.P.traverse(o => { if (o.isSkinnedMesh && o.skeleton) o.skeleton.dispose(); else if (o.isMesh && !o.isSkinnedMesh) { o.geometry.dispose(); o.material.dispose(); } }); p.s3 = null; };
({ qui, dresser, animer, oter })
