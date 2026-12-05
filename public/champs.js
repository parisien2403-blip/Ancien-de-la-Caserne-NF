/* (10.374) Les Champs-Élysées à Noël, vers 1990 : on y arrive en métro (George V). L'avenue, ses larges trottoirs, ses cafés et ses cinémas, les mêmes immeubles de pierre que sur les quais ;
   les platanes nus couverts de lumières, les guirlandes d'un arbre à l'autre, les grands nœuds dorés au-dessus de la chaussée ; l'Arc de Triomphe en haut ;
   en bas, la place de la Concorde : l'obélisque, les deux fontaines, les lampadaires, les palais à colonnades, la Madeleine au fond de la rue Royale.
   Les chansons de Noël de Notre-Dame. Chargé par la matrice (eval direct) la première fois qu'on y va. */
/* (10.220, fluidité sur téléphone) les formes arrondies (sphères, cylindres, cônes, anneaux) dessinées avec moins de facettes : à l'écran d'un téléphone on ne voit pas la différence, mais il y a quatre fois moins de triangles */
const __T3V = () => { if (!(PETIT || MOBILE || GPU_MODESTE)) return THREE; const T = Object.assign({}, THREE), mn = (v, m) => Math.max(3, Math.min(v ?? m, m));
  T.SphereGeometry = class extends THREE.SphereGeometry { constructor(r, w, h, ...a) { super(r, mn(w, 10), mn(h, 7), ...a); } };
  T.CylinderGeometry = class extends THREE.CylinderGeometry { constructor(a, b, h, rs, hs, ...x) { super(a, b, h, mn(rs, 10), hs, ...x); } };
  T.ConeGeometry = class extends THREE.ConeGeometry { constructor(r, h, rs, hs, ...x) { super(r, h, mn(rs, 8), hs, ...x); } };
  T.TorusGeometry = class extends THREE.TorusGeometry { constructor(r, t, rs, ts, ...x) { super(r, t, mn(rs, 4), mn(ts, 14), ...x); } };
  T.CapsuleGeometry = class extends THREE.CapsuleGeometry { constructor(r, l, c, rs) { super(r, l, mn(c, 3), mn(rs, 8)); } };
  T.LatheGeometry = class extends THREE.LatheGeometry { constructor(p, sg, ...x) { super(p, mn(sg, 10), ...x); } }; return T; };
function construireChamps(A0, L, scene) { const THREE = __T3V();
  const ECH = PETIT ? .5 : (MOBILE || GPU_MODESTE) ? .7 : 1, PEU = PETIT || MOBILE || GPU_MODESTE;
  let graine = 1990; const al = () => (graine = (graine * 16807) % 2147483647) / 2147483647;
  const tT = (w, h, f, rx, ry) => { const cv = document.createElement("canvas"); cv.width = Math.max(8, Math.round(w * ECH)); cv.height = Math.max(8, Math.round(h * ECH)); const x = cv.getContext("2d"); x.scale(cv.width / w, cv.height / h); f(x, w, h);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (rx) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry || 1); } return t; };
  const G = new THREE.Group(); scene.add(G);
  const mat = (o) => new THREE.MeshStandardMaterial({ roughness: .85, ...o });
  const add = (geo, m, x, y, z, ry = 0, par = G) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.y = ry; par.add(o); return o; };
  const box = (w, h, d, m, x, y, z, ry = 0, par) => add(new THREE.BoxGeometry(w, h, d), m, x, y, z, ry, par);
  const cyl = (rt, rb, h, m, x, y, z, seg = 10) => add(new THREE.CylinderGeometry(rt, rb, h, seg), m, x, y, z);
  const sol = (x0, x1, z0, z1, m, y) => { const s = add(new THREE.PlaneGeometry(x1 - x0, z1 - z0), m, (x0 + x1) / 2, y, (z0 + z1) / 2); s.rotation.x = -Math.PI / 2; return s; };
  L.nuitObjets = L.nuitObjets || []; const OBS = [], NUIT = [], AMB = [], LAMPES = [], TROT = .15, MX = 1e9, MZ = 1e9, serif = "Georgia, 'Times New Roman', serif", V = {};
  /* ---------- les immeubles anciens : la façade de pierre, les balcons filants, les toits d'ardoise ; au rez-de-chaussée les cafés à stores rouges, les librairies à stores verts ---------- */
  const teintes = ["#dccaa6", "#d6c39e", "#e2d2b2", "#d2bf98", "#dac8a8"];   /* (la pierre de taille chaude des images) */
  const ENS = [["LE FOUQUET'S", "#8a1a1a", 1], ["CINÉMA NORMANDIE", "#7a1414", 0], ["DRUGSTORE PUBLICIS", "#1a1a1a", 0], ["LE LIDO", "#2a2a5a", 0], ["CAFÉ LE COLISÉE", "#7a1a1a", 1], ["GUERLAIN", "#1e2a4a", 0], ["PATHÉ MARIGNAN", "#4a1a1a", 0], ["VIRGIN MEGASTORE", "#a01010", 0], ["CAFÉ DU TRIOMPHE", "#8a1a1a", 1], ["UGC GEORGE V", "#1a2a5a", 0], ["LADURÉE", "#3a6a5a", 1], ["GAUMONT AMBASSADE", "#5a1a2a", 0]];   /* (10.374 : les enseignes des Champs-Élysées, vers 1990) */   /* (les enseignes des Champs-Élysées, en 1944) */
  const storeR = mat({ color: 0xa82424, roughness: .8 }), storeV = mat({ color: 0x2a4a3a, roughness: .8 }), tableM = mat({ color: 0x2a2a2a, metalness: .4, roughness: .5 }), chaiseM = mat({ color: 0xb8925a, roughness: .7 });
  let kI = 0; const TERR = [], SERV = []; let NOMF = null, DPROF = 12;
  const vitreP = new THREE.MeshStandardMaterial({ color: 0xd8e8ec, transparent: true, opacity: .28, roughness: .05, metalness: .3, depthWrite: false }), boisP = mat({ color: 0x5a2a1a, roughness: .6 }), chaiseR = mat({ color: 0xb02a22, roughness: .6 }), ardoiseM = mat({ map: tT(64, 96, (c, w, h) => { c.fillStyle = "#1e2420"; c.fillRect(0, 0, w, h); c.strokeStyle = "#8a6a42"; c.lineWidth = 6; c.strokeRect(0, 0, w, h); c.fillStyle = "#f2f0e6"; c.font = "bold 10px Georgia"; c.textAlign = "center"; c.fillText("MENU", w / 2, 18); c.font = "8px Georgia"; ["Croque-monsieur", "Soupe à l'oignon", "Crêpe sucre", "Café crème", "Vin chaud"].forEach((t, i) => c.fillText(t, w / 2, 34 + i * 12)); }), roughness: .9 });
  const lierre = [0x2e5a24, 0x3a6a2a, 0x4a7a30].map(cc => mat({ color: cc, roughness: .9 }));
  const feuille = (c, x, y, s, an, col) => { c.save(); c.translate(x, y); c.rotate(an); c.fillStyle = col; c.beginPath(); c.moveTo(0, -s); c.quadraticCurveTo(s * .9, -s * .6, s * .55, s * .15); c.quadraticCurveTo(s * .3, s * .7, 0, s * .45); c.quadraticCurveTo(-s * .3, s * .7, -s * .55, s * .15); c.quadraticCurveTo(-s * .9, -s * .6, 0, -s); c.fill(); c.strokeStyle = "rgba(200,230,170,.35)"; c.lineWidth = 1; c.beginPath(); c.moveTo(0, -s * .8); c.lineTo(0, s * .4); c.stroke(); c.restore(); };
  const vertsL = ["#2a5a20", "#3a6e28", "#4a8030", "#2e6424", "#5a8a36"];
  const lierreT = [0, 1, 2].map(k => { const t = tT(128, 256, (c, w, h) => { c.clearRect(0, 0, w, h); for (let s = 0; s < 6; s++) { let x = 12 + s * 21 + (al() - .5) * 8; const L2 = h * (.45 + al() * .55); c.strokeStyle = "#3a4a22"; c.lineWidth = 1.5; c.beginPath(); c.moveTo(x, 0);
      for (let y = 0; y < L2; y += 10) { x += (al() - .5) * 5; c.lineTo(x, y); } c.stroke(); let xx = 12 + s * 21; for (let y = 4; y < L2; y += 9 + al() * 5) { xx += (al() - .5) * 5; feuille(c, xx + (al() - .5) * 10, y, 6 + al() * 5 - y / L2 * 2, (al() - .5) * 1.4 + Math.PI, vertsL[(al() * 5) | 0]); } } }); return new THREE.MeshStandardMaterial({ map: t, alphaTest: .45, side: THREE.DoubleSide, roughness: .85 }); });
  const lierreM = [0, 1, 2].map(k => { const t = tT(128, 64, (c, w, h) => { c.clearRect(0, 0, w, h); for (let i = 0; i < 70; i++) { const x = 8 + al() * (w - 16), y = h * .25 + al() * h * .75 - Math.sin(x / w * Math.PI) * h * .2; feuille(c, x, y, 5 + al() * 4, (al() - .5) * 3, vertsL[(al() * 5) | 0]); } }); return new THREE.MeshStandardMaterial({ map: t, alphaTest: .45, side: THREE.DoubleSide, roughness: .85 }); });
  const fleurs = [0xd8203a, 0xe8487a, 0xf2c040, 0x3a6a2a].map(cc => mat({ color: cc, roughness: .8 }));
  /* ---------- (d'après les images, construits en relief) les immeubles de pierre de taille : les bossages du rez-de-chaussée, les boutiques et leurs stores,
     la porte cochère ; les fenêtres et leurs encadrements, les frontons, les corniches, les balcons filants de fer forgé, les balconnets ; la corniche à denticules ;
     le toit de zinc à la Mansart, ses lucarnes, les souches de cheminée en brique et leurs pots ; le dôme d'angle ---------- */
  const uvBox = (g, w, h, d, tu) => { const uv = g.attributes.uv, dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]]; for (let f = 0; f < 6; f++) for (let v = 0; v < 4; v++) { const i = f * 4 + v; uv.setXY(i, uv.getX(i) * dims[f][0] / tu, uv.getY(i) * dims[f][1] / tu); } uv.needsUpdate = true; return g; };
  const mkInst = () => { const R = {}; return { def: (k, geo, m) => { R[k] = { geo, m, L: [] }; },
    P: (k, T, x, y, z, sx, sy, sz, rx = 0, col = null, ry = 0, rz = 0) => { const m4 = new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(sx, sy, sz)); if (T) m4.premultiply(T); R[k].L.push([m4, col]); },
    fin: () => { const out = []; for (const k in R) { const r = R[k]; if (!r.L.length) continue; const im = new THREE.InstancedMesh(r.geo, r.m, r.L.length), co = new THREE.Color(), aC = r.L.some(q => q[1] != null);
      r.L.forEach(([m4, c], i) => { im.setMatrixAt(i, m4); if (aC) im.setColorAt(i, co.set(c == null ? 0xffffff : c)); }); im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; im.receiveShadow = true; im.frustumCulled = false; scene.add(im); out.push([k, im]); } return out; } }; };
  const pierreFinT = tT(128, 128, (c, w, h) => { c.fillStyle = "#f6f2ea"; c.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(${al() < .5 ? "120,105,80" : "255,255,250"},${al() * .09})`; c.fillRect(al() * w, al() * h, 1 + al() * 5, 1 + al() * 4); } });
  const murT = tT(256, 256, (c, w, h) => { c.fillStyle = "#ffffff"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) for (let x = ((y / 32) % 2) * 32 - 64; x < w; x += 64) { c.fillStyle = `rgba(${al() < .5 ? "130,115,90" : "255,252,245"},${al() * .1})`; c.fillRect(x + 1, y + 1, 62, 30); c.fillStyle = "rgba(120,104,80,.32)"; c.fillRect(x, y, 64, 1.5); c.fillRect(x, y, 1.5, 32); } for (let i = 0; i < 400; i++) { c.fillStyle = `rgba(90,80,60,${al() * .06})`; c.fillRect(al() * w, al() * h, 2 + al() * 6, 1 + al() * 3); } }, 1, 1);
  const vitreT = tT(64, 112, (c, w, h) => { c.fillStyle = "#efe9dc"; c.fillRect(0, 0, w, h); const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#a8bccb"); g.addColorStop(.45, "#4a5a68"); g.addColorStop(1, "#2a333c"); c.fillStyle = g; c.fillRect(5, 5, w - 10, h - 10);
    c.fillStyle = "rgba(238,230,214,.75)"; c.fillRect(6, 6, 9, h * .8); c.fillRect(w - 15, 6, 9, h * .8); c.fillStyle = "#efe9dc"; c.fillRect(w / 2 - 1.5, 0, 3, h); c.fillRect(0, 40, w, 2.5); c.fillRect(0, 76, w, 2.5); c.fillStyle = "rgba(255,255,255,.14)"; c.beginPath(); c.moveTo(8, 60); c.lineTo(30, 8); c.lineTo(40, 8); c.lineTo(14, 70); c.fill(); });
  const ferT = tT(128, 96, (c, w, h) => { c.clearRect(0, 0, w, h); c.strokeStyle = "#000"; c.lineWidth = 5; for (const y of [4, 92]) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); } c.lineWidth = 3; c.beginPath(); c.moveTo(0, 72); c.lineTo(w, 72); c.stroke(); c.beginPath(); c.moveTo(0, 14); c.lineTo(w, 14); c.stroke();
    c.lineWidth = 2; for (let x = 4; x < w; x += 8) { c.beginPath(); c.moveTo(x, 72); c.lineTo(x, 92); c.stroke(); } for (let x = 0; x <= w; x += 32) { c.lineWidth = 3; c.beginPath(); c.moveTo(x, 4); c.lineTo(x, 92); c.stroke(); c.lineWidth = 2.4; for (const s of [-1, 1]) { c.beginPath(); c.arc(x + s * 9, 30, 8, 0, 7); c.stroke(); c.beginPath(); c.arc(x + s * 9, 55, 8, 0, 7); c.stroke(); } c.beginPath(); c.moveTo(x + 16, 14); c.lineTo(x + 16, 72); c.stroke(); } });
  const vitrineT = tT(128, 96, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#f4dcaa"); g.addColorStop(1, "#7a5838"); c.fillStyle = g; c.fillRect(0, 0, w, h); for (let r = 0; r < 4; r++) { const y = 14 + r * 21; c.fillStyle = "#5a3e26"; c.fillRect(0, y + 14, w, 3); for (let x = 2; x < w - 4; x += 4 + al() * 3) { c.fillStyle = ["#a82a22", "#2a4a8a", "#e8d8b0", "#2a6a3a", "#c8902a", "#6a2a5a", "#f2efe6"][(al() * 7) | 0]; c.fillRect(x, y + 2 + al() * 3, 3, 12); } }
    c.fillStyle = "rgba(255,255,255,.16)"; c.beginPath(); c.moveTo(10, h); c.lineTo(50, 0); c.lineTo(66, 0); c.lineTo(26, h); c.fill(); });
  const zincT = tT(64, 64, (c, w, h) => { c.fillStyle = "#8c96a2"; c.fillRect(0, 0, w, h); for (let i = 0; i < 200; i++) { c.fillStyle = `rgba(${al() < .5 ? "60,70,80" : "220,228,236"},${al() * .08})`; c.fillRect(al() * w, al() * h, 3, 3); } for (let x = 0; x < w; x += 16) { c.fillStyle = "#b2bcc6"; c.fillRect(x, 0, 2, h); c.fillStyle = "#5e6874"; c.fillRect(x + 2, 0, 1, h); } }, 1, 1);
  const zincM = mat({ map: zincT, roughness: .45, metalness: .35 }), MURM = {};
  /* (10.177) le dos des immeubles, côté cour (on le voit d'en haut, depuis les tours ou le vélo volant) : des rangées de fenêtres, leurs volets, quelques-unes allumées le soir */
  const DOSD = (() => { const B = 4, F = 4, w = 512, h = 512, bw = w / B, bh = h / F, mur = document.createElement("canvas"), lum = document.createElement("canvas"); mur.width = lum.width = w; mur.height = lum.height = h; const c = mur.getContext("2d"), l = lum.getContext("2d"); c.fillStyle = "#e6dccb"; c.fillRect(0, 0, w, h); l.fillStyle = "#000"; l.fillRect(0, 0, w, h);
      for (let i = 0; i < 1500; i++) { c.fillStyle = `rgba(120,100,80,${Math.random() * .06})`; c.fillRect(Math.random() * w, Math.random() * h, 3, 2); }
      for (let fy = 0; fy < F; fy++) { c.fillStyle = "rgba(150,130,110,.35)"; c.fillRect(0, fy * bh + bh - 5, w, 3); for (let bx = 0; bx < B; bx++) { const x = bx * bw + bw * .3, y = fy * bh + bh * .18, ww = bw * .4, hh = bh * .62;
          c.fillStyle = "#f4efe4"; c.fillRect(x - 4, y - 4, ww + 8, hh + 8); c.fillStyle = "#3a4656"; c.fillRect(x, y, ww, hh); c.fillStyle = "#f4efe4"; c.fillRect(x + ww / 2 - 1.5, y, 3, hh); c.fillRect(x, y + hh * .45, ww, 3);
          const volets = (bx + fy) % 3 !== 0; if (volets) { c.fillStyle = (bx * 3 + fy) % 2 ? "#5a6a5a" : "#7a8a96"; c.fillRect(x - 4 - ww * .45, y - 2, ww * .42, hh + 4); c.fillRect(x + ww + 4, y - 2, ww * .42, hh + 4); c.fillStyle = "rgba(0,0,0,.25)"; for (let s = 0; s < 8; s++) { c.fillRect(x - 4 - ww * .45, y + s * hh / 8, ww * .42, 1.5); c.fillRect(x + ww + 4, y + s * hh / 8, ww * .42, 1.5); } }
          c.fillStyle = "#2a2a2a"; c.fillRect(x - 6, y + hh + 2, ww + 12, 3); for (let s = 0; s < 7; s++) c.fillRect(x - 5 + s * (ww + 10) / 6, y + hh - 10, 2, 13);
          if (Math.random() < .38) { l.fillStyle = Math.random() < .5 ? "#ffd890" : "#ffe8b0"; l.fillRect(x, y, ww, hh); c.fillStyle = "#c8b890"; c.fillRect(x, y, ww, hh); c.fillStyle = "#f4efe4"; c.fillRect(x + ww / 2 - 1.5, y, 3, hh); c.fillRect(x, y + hh * .45, ww, 3); } } }
      const tm = new THREE.CanvasTexture(mur), tl = new THREE.CanvasTexture(lum); for (const t of [tm, tl]) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; } return { tm, tl, B, F }; })(), DOSM = {};
  const IM = mkInst(), ub = new THREE.BoxGeometry(1, 1, 1);
  const frS = new THREE.Shape(); frS.moveTo(-.5, 0); frS.lineTo(.5, 0); frS.lineTo(0, 1); frS.closePath(); const frontonG = new THREE.ExtrudeGeometry(frS, { depth: 1, bevelEnabled: false }); frontonG.translate(0, 0, -.5);
  IM.def("pierre", ub, mat({ map: pierreFinT, roughness: .85 })); IM.def("fronton", frontonG, mat({ map: pierreFinT, roughness: .85 }));
  IM.def("vitre", new THREE.PlaneGeometry(1, 1), mat({ map: vitreT, roughness: .25, metalness: .3 }));
  IM.def("fer", new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ map: ferT, alphaTest: .5, side: THREE.DoubleSide, color: 0x1c1c1c, roughness: .6, metalness: .4 }));
  IM.def("zinc", ub, mat({ color: 0x8c96a2, roughness: .45, metalness: .35 })); IM.def("brique", ub, mat({ color: 0xa65a3e, roughness: .9 })); IM.def("pot", new THREE.CylinderGeometry(.5, .6, 1, 8), mat({ color: 0xc0623e, roughness: .8 }));
  IM.def("store", ub, mat({ roughness: .85 })); IM.def("peint", ub, mat({ roughness: .55 })); IM.def("bois", ub, mat({ color: 0x6a4426, roughness: .7 }));
  IM.def("vitrine", new THREE.PlaneGeometry(1, 1), mat({ map: vitrineT, emissive: 0xffe0b0, emissiveMap: vitrineT, emissiveIntensity: .22, roughness: .3 }));
  IM.def("lumiere", new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: 0xffd48a })); IM.def("fleur", new THREE.IcosahedronGeometry(1, 0), mat({ roughness: .8 })); IM.def("jardin", ub, mat({ color: 0x3a5a2a, roughness: .9 }));
  IM.def("int", ub, mat({ roughness: .8, emissive: 0xffe6c0, emissiveIntensity: .16 })); IM.def("rond", new THREE.CylinderGeometry(1, 1, 1, 12), mat({ roughness: .5, metalness: .4 })); IM.def("lampe", new THREE.SphereGeometry(1, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffe2a8 }));
  IM.def("verre", new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ color: 0xc8dae2, transparent: true, opacity: .16, roughness: .05, metalness: .5, depthWrite: false }));
  const LARG = { long: 30, angle: 18, std: 21 };
  const immeuble = (x, z, rot, W = 18, nE = 5, terrasse = true, type = null, coin = 0) => { const k = kI++, [nom, coul, cafe] = NOMF || ENS[k % ENS.length], te = teintes[k % teintes.length];
    const T = new THREE.Matrix4().makeRotationY(rot).setPosition(x, TROT, z), P = (kk, ...a) => IM.P(kk, T, ...a), HR = 4.4, HE = 3.15, H = HR + nE * HE, D = DPROF;
    const mesh = (g, m, px, py, pz) => { const o = new THREE.Mesh(g, m); o.position.set(px, py, pz); o.applyMatrix4(T); o.receiveShadow = true; scene.add(o); return o; };
    const MM = MURM[te] || (MURM[te] = mat({ map: murT, color: te, roughness: .9 })), PR = 3.2;   // (PR : la profondeur des boutiques)
    { const Hh = H - HR, g = uvBox(new THREE.BoxGeometry(W, Hh, D), W, Hh, D, 4); mesh(g, MM, 0, HR + Hh / 2, -D / 2); }
    { const Hh = H - HR, g = new THREE.PlaneGeometry(W, Hh), uv = g.attributes.uv, nb = Math.max(3, Math.round(W / 2.75)); for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * nb / DOSD.B, uv.getY(i) * nE / DOSD.F + (k % 4) / 4); g.rotateY(Math.PI);
      const DM = DOSM[te] || (DOSM[te] = (() => { const m = mat({ map: DOSD.tm, color: te, roughness: .9, emissive: 0xffd890, emissiveMap: DOSD.tl, emissiveIntensity: 0 }); NUIT.push([m, 0, .9]); return m; })()); mesh(g, DM, 0, HR + Hh / 2, -D - .03); }   /* (10.177 : le dos, côté cour, avec ses fenêtres) */
    { const Hh = H - HR, nb = Math.max(2, Math.round(D / 2.75));   /* (10.180 : les murs de côté aussi, avec leurs fenêtres — on les voit au bout des rangées, et d'en haut) */
      for (const s of [-1, 1]) { const g = new THREE.PlaneGeometry(D, Hh), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * nb / DOSD.B + .5 * (s > 0 ? 1 : 0), uv.getY(i) * nE / DOSD.F + ((k + 2) % 4) / 4); g.rotateY(s * Math.PI / 2); mesh(g, DOSM[te], s * (W / 2 + .03), HR + Hh / 2, -D / 2); } }
    { const DB = D - PR, g = uvBox(new THREE.BoxGeometry(W, HR, DB), W, HR, DB, 4); mesh(g, MM, 0, HR / 2, -PR - DB / 2); }
    const n = Math.max(3, Math.round(W / 2.75)), pas = W / n, xs = [...Array(n)].map((_, i) => -W / 2 + pas * (i + .5)), porte = type === "long" ? Math.floor(n / 2) : -1, navy = cafe && (NOMF ? !!NOMF[3] : k % 3 === 0), sc = cafe ? 0x8a1c1c : 0x2a4a38, pc = navy ? 0x1a2440 : cafe ? 0x5a1414 : 0x23382c;   /* (10.149 : certains restaurants, comme celui de la photo : la boiserie bleu nuit, ses moulures dorées) */
    // le rez-de-chaussée : les bossages, les boutiques, leurs stores, la porte cochère
    // les trumeaux de pierre entre les boutiques, leurs bossages
    for (let i = 0; i <= n; i++) { const xb = -W / 2 + i * pas, x0 = Math.max(-W / 2, xb - .45), x1 = Math.min(W / 2, xb + .45); mesh(uvBox(new THREE.BoxGeometry(x1 - x0, HR, PR), x1 - x0, HR, PR, 4), MM, (x0 + x1) / 2, HR / 2, -PR / 2); for (let j = 0; j < 8; j++) P("pierre", (x0 + x1) / 2, .3 + j * .52, .05, x1 - x0, .44, .1, 0, te); }
    xs.forEach((xc, i) => { const w = pas - .9;
      if (i === porte) mesh(new THREE.BoxGeometry(w, HR, PR), MM, xc, HR / 2, -PR / 2 - .02); else mesh(new THREE.BoxGeometry(w, HR - 3.3, PR), MM, xc, (HR + 3.3) / 2, -PR / 2);
      if (i === porte) { P("bois", xc, 1.9, .1, 2.3, 3.8, .1); for (const s of [-1, 1]) { P("pierre", xc + s * 1.35, 2.0, .16, .4, 4.0, .22, 0, te); for (let j = 0; j < 4; j++) P("bois", xc + s * .6, .7 + j * .9, .17, .8, .7, .04, 0, 0x5a3a20); } P("pierre", xc, 4.05, .17, 3.1, .35, .26, 0, te); P("pierre", xc, 4.0, .3, .45, .7, .2, 0, te); return; }
      // l'intérieur de la boutique, en profondeur : le plancher, le plafond, les murs, le fond ; le café (son comptoir, ses tables) ou la librairie (ses rayonnages, sa table de livres) ; la vitre
      P("int", xc, .03, -PR / 2, w, .04, PR, 0, cafe ? 0x5a3420 : 0x7a5a3a); P("int", xc, 3.28, -PR / 2, w, .04, PR, 0, 0xf2e6cc); for (const s of [-1, 1]) P("int", xc + s * (w / 2 - .02), 1.65, -PR / 2, .04, 3.3, PR, 0, cafe ? 0xc89a6a : 0xe8dcc0);
      P("vitrine", xc, 1.65, -PR + .02, w, 3.3, 1); P("lampe", xc, 3.05, -PR / 2, .22, .22, .22);
      if (cafe) { P("int", xc, .55, -PR + .55, w * .75, 1.1, .5, 0, 0x5a2a18); P("int", xc, 1.12, -PR + .55, w * .8, .05, .62, 0, 0xb8b8b0);
        for (const tx of [-w / 4, w / 4]) { P("rond", xc + tx, .74, -1.2, .34, .04, .34, 0, 0x2a2a2a); P("rond", xc + tx, .37, -1.2, .03, .72, .03, 0, 0x2a2a2a); for (const s of [-1, 1]) { P("int", xc + tx + s * .5, .46, -1.2, .4, .05, .4, 0, 0xb8925a); P("int", xc + tx + s * .7, .7, -1.2, .04, .45, .4, 0, 0xb8925a); } } }
      else { for (const s of [-1, 1]) P("vitrine", xc + s * (w / 2 - .06), 1.5, -PR / 2, PR - .2, 2.6, 1, 0, null, -s * Math.PI / 2); P("int", xc, .42, -1.4, w * .5, .84, .9, 0, 0x5a3a20);
        for (let b = 0; b < 8; b++) P("store", xc - w * .22 + (b % 4) * w * .14, .87, -1.65 + ((b / 4) | 0) * .45, .2, .04, .27, -.1, [0xc83a2a, 0x2a5aa8, 0xe8d8b0, 0x2a7a4a, 0xd8a020, 0x7a2a6a][(b + i) % 6]); }
      P("verre", xc, 1.75, .05, w, 3.0, 1);
      if (navy) { for (const [yy, hh] of [[.42, .05], [3.18, .05]]) P("peint", xc, yy, .24, w + .2, hh, .04, 0, 0xc8a040); for (const s of [-1, 1]) { P("peint", xc + s * (w / 2 + .1), 1.8, .24, .05, 2.8, .04, 0, 0xc8a040); P("peint", xc + s * (w / 2 + .1), 3.5, .24, .14, .14, .05, 0, 0xc8a040); } P("peint", xc, 3.5, .3, w * .5, .05, .04, 0, 0xc8a040); }
      for (const s of [-1, 1]) P("peint", xc + s * (w / 2 + .09), 1.8, .16, .18, 3.1, .12, 0, pc); P("peint", xc, .2, .16, w + .36, .4, .14, 0, pc); P("peint", xc, 3.5, .2, w + .45, .55, .16, 0, pc);
      for (let j = 1; j < 3; j++) P("peint", xc - w / 2 + j * w / 3, 1.8, .15, .06, 2.7, .05, 0, pc);
      P("store", xc, 3.15, .95, w + .2, .05, 1.8, .34, sc); P("store", xc, 2.68, 1.8, w + .2, .32, .03, 0, sc); });
    { const j = xs.findIndex((_, i) => i !== porte), xc = xs[j]; const st = tT(512, 64, (c, w, h) => { c.fillStyle = "#" + new THREE.Color(pc).getHexString(); c.fillRect(0, 0, w, h); c.strokeStyle = "#c8a85a"; c.lineWidth = 3; c.strokeRect(4, 4, w - 8, h - 8); c.fillStyle = "#f2e6c8"; c.font = `bold 34px ${serif}`; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText(nom, w / 2, h / 2 + 2); });
      mesh(new THREE.PlaneGeometry(pas - .5, .48), mat({ map: st, roughness: .6 }), xc, 3.5, .29); }
    // les étages : bandeaux, fenêtres et leurs encadrements, frontons, balcons
    P("pierre", 0, HR - .1, .2, W + .3, .32, .42, 0, te);
    for (const s of [-1, 1]) P("pierre", s * (W / 2 - .3), HR + nE * HE / 2, .06, .6, nE * HE, .12, 0, te);
    for (let e = 0; e < nE; e++) { const y0 = HR + e * HE, yc = y0 + 1.55, filant = e === 1 || e === nE - 1;
      if (e > 0) P("pierre", 0, y0 + .05, .07, W, .16, .14, 0, te);
      if (filant) { P("pierre", 0, y0 + .1, .46, W - .3, .16, .92, 0, te); for (const xc of xs) for (const s of [-1, 1]) P("pierre", xc + s * .9, y0 - .14, .35, .2, .3, .6, 0, te);
        for (let xr = -W / 2 + .75; xr < W / 2 - .3; xr += 1.2) P("fer", xr, y0 + .66, .9, 1.2, .95, 1); for (const s of [-1, 1]) P("fer", s * (W / 2 - .17), y0 + .66, .46, .9, .95, 1, 0, null, Math.PI / 2); }
      xs.forEach((xc, i) => { P("vitre", xc, yc, .03, 1.15, 2.05, 1); if (al() < .28) P("lumiere", xc, yc, .036, 1.0, 1.9, 1);
        for (const s of [-1, 1]) P("pierre", xc + s * .69, yc, .06, .22, 2.25, .12, 0, te);
        P("pierre", xc, yc - 1.1, .1, 1.62, .1, .22, 0, te);
        if (e === 0 || e === 2) { P("pierre", xc, yc + 1.2, .1, 1.62, .16, .2, 0, te); if ((i + e) % 2 === 0 || e === 0) P("fronton", xc, yc + 1.28, .1, 1.75, .44, .22, 0, te); else P("pierre", xc, yc + 1.42, .12, 1.7, .14, .26, 0, te); }
        else if (e === 1) { P("pierre", xc, yc + 1.22, .14, 1.72, .14, .3, 0, te); for (const s of [-1, 1]) P("pierre", xc + s * .78, yc + 1.06, .14, .14, .32, .24, 0, te); }
        else P("pierre", xc, yc + 1.17, .08, 1.48, .2, .14, 0, te);
        if (!filant) { P("pierre", xc, yc - .98, .22, 1.36, .08, .34, 0, te); P("fer", xc, yc - .56, .38, 1.3, .84, 1); }
        if (al() < (filant ? .25 : .35)) { const zj = filant ? .75 : .3; P("jardin", xc, yc - .86, zj, 1.0, .2, .2, 0, 0x8a4a2a); for (let f = 0; f < 6; f++) P(f % 3 === 2 ? "jardin" : "fleur", xc - .4 + f * .16, yc - .7 + (f % 2) * .06, zj + .02, .1, .09, .1, 0, f % 3 === 2 ? 0x3a6a2a : [0xd8203a, 0xe8487a, 0xd83a2a, 0xf06a8a][(f + i + e) % 4]); } }); }   // (les géraniums aux balcons)
    // la corniche à denticules
    P("pierre", 0, H - .15, .3, W + .5, .42, .7, 0, te); P("pierre", 0, H + .12, .46, W + .7, .14, .96, 0, te); for (let xd = -W / 2 + .1; xd < W / 2; xd += .5) P("pierre", xd, H - .48, .22, .2, .18, .26, 0, te);
    // le toit de zinc à la Mansart, ses lucarnes, les souches de cheminée
    { const t = new THREE.Shape(); t.moveTo(0, 0); t.lineTo(D, 0); t.lineTo(D - 1.1, 3.0); t.lineTo(D / 2, 4.3); t.lineTo(1.1, 3.0); t.closePath(); const g = new THREE.ExtrudeGeometry(t, { depth: W, bevelEnabled: false }); g.rotateY(Math.PI / 2); g.translate(-W / 2, H + .2, 0); mesh(g, zincM, 0, 0, 0); }
    xs.forEach((xc) => { P("pierre", xc, H + 1.5, -.55, 1.2, 1.8, 1.15, 0, te); P("vitre", xc, H + 1.45, .04, .74, 1.2, 1); P("fronton", xc, H + 2.4, -.5, 1.45, .55, 1.2, 0, te); P("zinc", xc, H + 2.62, -1.2, 1.3, .5, 1.3); });
    for (const [cx, cz] of [[-W / 2 + .7, -D / 2], [W / 2 - .7, -D / 2], [0, -D / 2 - .5]]) { P("brique", cx, H + 3.7, cz, 1.0, 2.6, 2.6); P("pierre", cx, H + 5.05, cz, 1.15, .14, 2.75, 0, te); for (let j = 0; j < 4; j++) P("pot", cx, H + 5.4, cz - .9 + j * .6, .14, .55, .14); }
    // le dôme d'angle
    if (coin) { const dx = coin * (W / 2 - 2.6); P("pierre", dx, H + 2.6, -2.6, 4.6, 1.4, 4.6, 0, te); const dm = mesh(new THREE.SphereGeometry(2.3, 18, 9, 0, Math.PI * 2, 0, Math.PI / 2), zincM, dx, H + 3.3, -2.6); dm.scale.y = 1.25;
      P("pierre", dx, H + 6.4, -2.6, .8, .9, .8, 0, te); P("zinc", dx, H + 7.0, -2.6, .3, .9, .3); for (const a of [0, 1, 2, 3]) P("vitre", dx + Math.sin(a * Math.PI / 2) * 2.31, H + 2.6, -2.6 + Math.cos(a * Math.PI / 2) * 2.31, .9, 1.0, 1, 0, null, a * Math.PI / 2); }
    /* (10.149, d'après la photo) la terrasse : deux rangs de guéridons, les chaises bistrot cannées (rouges ou en rotin), le paravent vitré et ses jardinières fleuries, l'ardoise du jour ; un serveur */
    if (cafe && terrasse) { const pw = new THREE.Vector3(0, 0, 0).applyMatrix4(T); if (Math.abs(pw.x - MX) < 9 && Math.abs(pw.z - MZ) < 6) return;
      const W2 = W / 2 - 1.2, hT = TROT, PT = (w, h, d, m, x, y, z, ry = 0) => { const q = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); q.position.set(x, y, z); q.rotation.y = ry; q.applyMatrix4(T); scene.add(q); return q; };
      // le paravent vitré : le cadre de bois, le verre, les jardinières et leurs fleurs ; les côtés
      PT(W2 * 2, .9, .06, vitreP, 0, hT + .55, 4.2); PT(W2 * 2, .08, .14, boisP, 0, hT + 1.02, 4.2); PT(W2 * 2, .12, .12, boisP, 0, hT + .08, 4.2); for (let x = -W2; x <= W2 + .01; x += W2 / 3) PT(.08, 1.0, .1, boisP, x, hT + .55, 4.2);
      for (const s of [-1, 1]) { PT(.06, .9, 2.6, vitreP, s * W2, hT + .55, 2.9); PT(.14, .08, 2.6, boisP, s * W2, hT + 1.02, 2.9); }
      PT(W2 * 2, .3, .32, mat({ color: 0x6a4a2a, roughness: .8 }), 0, hT + 1.22, 4.2); { const qT = (w, h, m, x, y, z, ry = 0, rx = 0) => { const q = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); q.position.set(x, y, z); q.rotation.set(rx, ry, 0); q.applyMatrix4(T); scene.add(q); };
        for (let x = -W2 + .3; x < W2 - .1; x += .55) { const v = (Math.abs(x * 7.3) | 0) % 3; qT(.62, .32, lierreM[0], x, hT + 1.5, 4.2, 0); qT(.62, .32, lierreM[1], x, hT + 1.5, 4.2, Math.PI / 2.3); qT(.62, .32, lierreM[2], x, hT + 1.5, 4.2, -Math.PI / 2.3);   // (la touffe, en croix)
          qT(.6, .95 + v * .18, lierreT[v], x, hT + 1.33 - (.95 + v * .18) / 2, 4.38, 0, .05); qT(.55, .7, lierreT[(v + 1) % 3], x, hT + 1.33 - .35, 4.03, Math.PI, -.05); } }   /* (10.152 : de vraies plantes retombantes — des feuilles de lierre dessinées, des tiges qui pendent, de part et d'autre du paravent) */
      { const ar = new THREE.Vector3(W2 - .4, 0, 4.7).applyMatrix4(T); PT(.6, .85, .05, ardoiseM, W2 - .4, hT + .95, 4.75, .2); for (const s of [-1, 1]) PT(.04, .9, .04, boisP, W2 - .4 + s * .3, hT + .45, 4.75 + .1, .2); OBS.push([ar.x - .4, ar.x + .4, ar.z - .4, ar.z + .4]); }
      { const a1 = new THREE.Vector3(-W2, 0, 1.6).applyMatrix4(T), a2 = new THREE.Vector3(W2, 0, 4.3).applyMatrix4(T); OBS.push([Math.min(a1.x, a2.x), Math.max(a1.x, a2.x), Math.min(a1.z, a2.z), Math.max(a1.z, a2.z)]); }
      const chM = k % 2 ? chaiseR : chaiseM;
      for (const zt of [2.1, 3.4]) for (let lx = -W2 + .9; lx < W2 - .6; lx += 1.75) { const p = new THREE.Vector3(lx, 0, zt).applyMatrix4(T); cyl(.3, .3, .04, tableM, p.x, .74 + hT, p.z, 14); cyl(.03, .03, .72, tableM, p.x, .37 + hT, p.z, 6); cyl(.18, .2, .03, tableM, p.x, hT + .02, p.z, 10);
        for (const sx of [-.55, .55]) { const c = new THREE.Vector3(lx + sx, 0, zt).applyMatrix4(T), cap = Math.atan2(p.x - c.x, p.z - c.z), dx = Math.sin(cap), dz = Math.cos(cap);
          box(.4, .05, .4, chM, c.x, .46 + hT, c.z, cap); box(.4, .42, .04, chM, c.x - dx * .19, .7 + hT, c.z - dz * .19, cap); for (const [ex, ez] of [[-.16, -.16], [.16, -.16], [-.16, .16], [.16, .16]]) cyl(.015, .015, .46, tableM, c.x + ex * Math.cos(cap) + ez * Math.sin(cap), .23 + hT, c.z - ex * Math.sin(cap) + ez * Math.cos(cap), 4);
          (L.tabourets = L.tabourets || []).push([c.x, c.z, cap, .46]); TERR.push([c.x, c.z, cap, T, lx]); } }
      SERV.push({ T, W2, k }); } };

  const drapArc = () => new THREE.MeshStandardMaterial({ map: tT(96, 64, (cx, w, h) => { cx.fillStyle = "#1f3f9a"; cx.fillRect(0, 0, w / 3, h); cx.fillStyle = "#f4f2ee"; cx.fillRect(w / 3, 0, w / 3, h); cx.fillStyle = "#d2232a"; cx.fillRect(2 * w / 3, 0, w / 3, h); }), side: THREE.DoubleSide, roughness: .8 });
  /* ---------- l'avenue : la chaussée pavée, les larges trottoirs, les platanes ---------- */
  const ZA = -306, XF = 36, Z0 = PEU ? 150 : 210, Z1 = ZA + 70, RE = 78;   // (RE : le rayon de la place de l'Étoile)   // (ZA : l'Arc de Triomphe ; XF : l'alignement des façades)
  const paveT = tT(256, 256, (cx, w, h) => { cx.fillStyle = "#8a8378"; cx.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) for (let x = (y / 16) % 2 * 8; x < w; x += 16) { const v = 110 + al() * 40 | 0; cx.fillStyle = `rgb(${v},${v - 6},${v - 14})`; cx.fillRect(x + 1, y + 1, 14, 14); } }, 30, 60);
  const trotT = tT(128, 128, (cx, w, h) => { cx.fillStyle = "#b8ad98"; cx.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { cx.fillStyle = `rgba(${al() < .5 ? "90,80,60" : "240,235,220"},${al() * .12})`; cx.fillRect(al() * w, al() * h, 2, 2); } }, 12, 160);
  const paveM = (w, l) => mat({ map: tex(textures().paves, w / 4, l / 4), roughness: .9 });   /* (les pavés de granit de la caserne, en éventail) */
  sol(-14, 14, Z1 - 100, Z0, paveM(28, Z0 - Z1 + 100), .01); for (const s of [-1, 1]) { sol(s < 0 ? -XF : 14, s < 0 ? -14 : XF, Z1, Z0, mat({ map: trotT, roughness: .95 }), .15); box(.35, .16, Z0 - Z1, mat({ color: 0x9a968e }), s * 14.1, .08, (Z0 + Z1) / 2); }
  { const fond = mat({ color: 0x6a645a, roughness: 1 }); sol(-900, 900, -1200, 600, fond, -.6);   /* (10.348 : bien en dessous, plus de scintillement avec la chaussée) */ }
  /* la place de l'Étoile autour de l'Arc */
  { const g = new THREE.CircleGeometry(RE + 2, 64); g.rotateX(-Math.PI / 2); add(g, paveM(2 * RE + 4, 2 * RE + 4), 0, .07, ZA); }
  /* ---------- les immeubles, les mêmes que sur les quais ; pavoisés ---------- */
  const prèsM = (x, z) => [[24, Z0 - 16], [-24, Z0 - 16], [24, ZA + RE + 16], [-24, ZA + RE + 16]].some(([a, b]) => a === x && Math.abs(z - b) < 14);
  const FACADES = []; { const types = ["angle", "long", "std", "long", "std", "angle", "std", "long"]; for (const s of [-1, 1]) { let z = Z0 - 4, i = 0; const zmin = ZA + Math.sqrt(RE * RE - XF * XF) + 1;   // (10.376 : la rangée d'immeubles va droit jusqu'à l'Étoile)
      while (z > zmin) { const t = types[(i + (s > 0 ? 3 : 0)) % types.length], W = LARG[t]; const zc = z - W / 2; NOMF = null; immeuble(s * XF, zc, s < 0 ? Math.PI / 2 : -Math.PI / 2, W, 5, !prèsM(s * 24, zc), t, t === "angle" ? (s < 0 ? 1 : -1) : 0); FACADES.push([s, zc, W]); z -= W; i++; } } }
  /* ---------- la ville autour : l'Étoile, immense rond-point d'où partent douze avenues ; dans chaque angle, les immeubles en arc de cercle ;
     derrière et tout autour, les îlots d'immeubles de Paris, à perte de vue ---------- */
  { const NAV = 12, larg = (k) => ((k % NAV) + NAV) % NAV === 0 ? 40 : 16;
    for (let k = 0; k < NAV; k++) { const a0 = k / NAV * Math.PI * 2, a1 = (k + 1) / NAV * Math.PI * 2, aD = a0 + Math.atan2(larg(k), RE), aF = a1 - Math.atan2(larg(k + 1), RE), arc = (aF - aD) * RE, nb = Math.max(1, Math.round(arc / (PEU ? 34 : 24)));
      if (arc < 8) continue;   // (10.376 : l'Étoile plus petite — à côté de l'avenue, plus de place : pas d'immeuble retourné en travers du trottoir)
      for (let i = 0; i < nb; i++) { const a = aD + (i + .5) * (aF - aD) / nb, x = Math.sin(a) * RE, z = ZA + Math.cos(a) * RE; NOMF = null; immeuble(x, z, a + Math.PI, arc / nb - .6, 6, false, i % 2 ? "std" : "long", i === 0 ? 1 : i === nb - 1 ? -1 : 0); } }
    // (10.376) côté Concorde : les façades de pierre qui regardent la place, avec leurs boutiques, de l'avenue jusqu'au bord de la place
    for (const s of [-1, 1]) { let x = XF + 1; const fin = 84; let i = 0; while (x < fin - 8) { const t = ["long", "std", "angle", "std"][i % 4], W = Math.min(LARG[t], fin - x); NOMF = null; immeuble(s * (x + W / 2), Z0 - 4.6, 0, W, 5, false, t, 0); x += W; i++; } }
    for (const [k, im] of IM.fin()) if (k === "lumiere") { im.visible = false; V.lumF = im; }   // (10.376 : allumées le soir — de la vie aux fenêtres)
    // les avenues qui partent de l'Étoile
    for (let k = 1; k < NAV; k++) { const a = k / NAV * Math.PI * 2, Lg = 700, pl = new THREE.PlaneGeometry(2 * larg(k) - 6, Lg); pl.rotateX(-Math.PI / 2); pl.translate(0, 0, Lg / 2 + RE - 20); pl.rotateY(a); const o = add(pl, paveM(2 * larg(k) - 6, Lg), 0, .04, ZA); void o; }
    // les îlots : des immeubles de pierre, leurs fenêtres et leurs toits de zinc, partout où il n'y a ni avenue ni place
    const facT = tT(256, 256, (cx, w, h) => { cx.fillStyle = "#d8c8a6"; cx.fillRect(0, 0, w, h); for (let i = 0; i < 600; i++) { cx.fillStyle = `rgba(${al() < .5 ? "120,100,80" : "255,250,240"},${al() * .08})`; cx.fillRect(al() * w, al() * h, 3, 2); }
        for (let r = 0; r < 6; r++) { const y = 10 + r * 41; cx.fillStyle = "rgba(120,104,80,.4)"; cx.fillRect(0, y + 34, w, 3); for (let i = 0; i < 6; i++) { const x = 8 + i * 42; if (r === 5) { cx.fillStyle = "#2a2622"; cx.fillRect(x, y + 4, 32, 32); cx.fillStyle = ["#8a1c1c", "#2a4a38", "#3a3a5a"][(i + r) % 3]; cx.fillRect(x - 2, y, 36, 6); continue; }
          cx.fillStyle = "#ece4d0"; cx.fillRect(x + 4, y + 2, 24, 30); cx.fillStyle = "#3a4654"; cx.fillRect(x + 7, y + 5, 18, 25); cx.fillStyle = "#ece4d0"; cx.fillRect(x + 15, y + 5, 2, 25); if (r === 1 || r === 4) { cx.fillStyle = "#1a1a1a"; cx.fillRect(0, y + 27, w, 2); for (let b = 0; b < w; b += 4) cx.fillRect(b, y + 27, 1, 7); } } } });
    facT.wrapS = facT.wrapT = THREE.RepeatWrapping; const facM = mat({ map: facT, roughness: .95 }), toitM = mat({ color: 0x7a8592, roughness: .5, metalness: .3 }), BL = 30, BH = 21;
    const geo = new THREE.BoxGeometry(BL, BH, BL); { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * BL / 25, uv.getY(i) * BH / 21); }
    /* (10.354) les toits de Paris : le brisis en zinc à joints debout, presque droit, puis le terrasson en pente douce ; les lucarnes à fronton tout autour ; la corniche de pierre ;
       les souches de cheminée en brique et leurs pots de terre cuite */
    const zincT = tT(256, 128, (cx, w, h) => { cx.fillStyle = "#7c8794"; cx.fillRect(0, 0, w, h); for (let x = 0; x < w; x += 8) { cx.fillStyle = "rgba(40,48,58,.55)"; cx.fillRect(x, 0, 2, h); cx.fillStyle = "rgba(220,228,236,.35)"; cx.fillRect(x + 2, 0, 1, h); } for (let i = 0; i < 60; i++) { cx.fillStyle = `rgba(${al() < .5 ? "50,60,70" : "200,210,220"},${al() * .12})`; cx.fillRect(al() * w, al() * h, 6 + al() * 20, 3 + al() * 10); } });
    zincT.wrapS = zincT.wrapT = THREE.RepeatWrapping; zincT.repeat.set(12, 1); const zincM2 = mat({ map: zincT, roughness: .55, metalness: .25 });
    const brisis = new THREE.CylinderGeometry(BL / 2 * 1.2, BL / 2 * 1.41, 3.6, 4, 1, true); brisis.rotateY(Math.PI / 4); brisis.translate(0, 1.8, 0);
    const terr = new THREE.CylinderGeometry(BL / 2 * .25, BL / 2 * 1.2, 2.2, 4, 1); terr.rotateY(Math.PI / 4); terr.translate(0, 4.7, 0);
    const toitG = fusionHV([brisis.toNonIndexed(), terr.toNonIndexed()]); toitG.computeVertexNormals();
    const lucT = tT(64, 96, (cx, w, h) => { cx.fillStyle = "#e2d6bc"; cx.fillRect(0, 0, w, h); cx.fillStyle = "#3a4654"; cx.fillRect(14, 22, 36, 60); cx.fillStyle = "#e2d6bc"; cx.fillRect(30, 22, 4, 60); cx.fillRect(14, 48, 36, 3); cx.fillStyle = "#c8baa0"; cx.beginPath(); cx.moveTo(4, 20); cx.lineTo(32, 2); cx.lineTo(60, 20); cx.fill(); });
    const lucG = new THREE.BoxGeometry(1.5, 2.2, 1.2); const lucM = mat({ map: lucT, roughness: .9 }), corM = mat({ color: 0xd2c4a2, roughness: .9 });
    const PTS = [], pas = PEU ? 46 : 38, dedans = (x, z, marge = 0) => { const dx = x, dz = z - ZA, d = Math.hypot(dx, dz); if (d < RE + 14 + BL * .72 + marge) return true; if (Math.abs(x) < 50 + BL * .72 + marge && z > ZA && z < Z0 + 20) return true; if (z > Z0 + 20 && Math.abs(x) < 180 && z < Z0 + 240) return true;
        for (let k = 1; k < NAV; k++) { const a = k / NAV * Math.PI * 2, t2 = dx * Math.sin(a) + dz * Math.cos(a), pe = Math.abs(dx * Math.cos(a) - dz * Math.sin(a)); if (t2 > 0 && pe < larg(k) + 2 + BL * .72 + marge) return true; } return false; };
    // le long de chaque avenue de l'Étoile, une rangée continue d'immeubles de chaque côté ; une deuxième couronne derrière les façades de la place
    for (let k = 1; k < NAV; k++) { const a = k / NAV * Math.PI * 2, sa = Math.sin(a), ca = Math.cos(a); for (let r = RE + 28; r < 760; r += BL + 1.5) for (const s2 of [-1, 1]) { const off = larg(k) + 1.5 + BL / 2, x = sa * r + ca * off * s2, z = ZA + ca * r - sa * off * s2; PTS.push([x, z, .9 + al() * .25, a]); } }
    for (let k = 0; k < NAV; k++) { const a0 = k / NAV * Math.PI * 2, a1 = (k + 1) / NAV * Math.PI * 2, r2 = RE + 14 + BL / 2, aD = a0 + Math.atan2(larg(k) + BL / 2 + 2, r2), aF = a1 - Math.atan2(larg(k + 1) + BL / 2 + 2, r2); for (let a = aD; a <= aF + .001; a += Math.max(.01, (aF - aD) / Math.max(1, Math.round((aF - aD) * r2 / (BL + 1))))) PTS.push([Math.sin(a) * r2, ZA + Math.cos(a) * r2, .95 + al() * .2, a]); }
    // derrière les immeubles des Champs-Élysées, un rang continu
    for (const s2 of [-1, 1]) for (let z = ZA + RE + 30; z < Z0 + 10; z += BL + 1.5) PTS.push([s2 * (48 + BL / 2 + 1), z, .9 + al() * .25, 0]);
    for (let x = -700; x <= 700; x += pas) for (let z = ZA - 720; z <= Z0 + 260; z += pas) { const xx = x + (al() - .5) * 6, zz = z + (al() - .5) * 6; if (dedans(xx, zz)) continue; PTS.push([xx, zz, .85 + al() * .35, (al() * 4 | 0) * Math.PI / 2]); }
    for (let i = PTS.length - 1; i >= 0; i--) { const [x, z] = PTS[i]; if ((Math.abs(x) < XF + BL * .72 + 2 && z > ZA && z < Z0 + 20) || (Math.abs(x) < 84 + BL * .72 && z > Z0 - 22 - BL * .72 && z < Z0 + 20)) PTS.splice(i, 1); }   // (10.376 : rien dans l'avenue — plus d'îlots en entonnoir)
    void 0;
    const blocs = new THREE.InstancedMesh(geo, facM, PTS.length), toits = new THREE.InstancedMesh(toitG, zincM2, PTS.length), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), one = new THREE.Vector3(1, 1, 1);
    PTS.forEach(([x, z, sh, ry], i) => { e.set(0, ry, 0); q.setFromEuler(e); m4.compose(new THREE.Vector3(x, BH * sh / 2, z), q, new THREE.Vector3(1, sh, 1)); blocs.setMatrixAt(i, m4); m4.compose(new THREE.Vector3(x, BH * sh, z), q, one); toits.setMatrixAt(i, m4); }); G.add(blocs, toits); void toitM;
    { const NL = PEU ? 2 : 4, luc = new THREE.InstancedMesh(lucG, lucM, PTS.length * 4 * NL), cor = new THREE.InstancedMesh(new THREE.BoxGeometry(BL + .9, .55, BL + .9), corM, PTS.length); let n = 0; const v = new THREE.Vector3(), qq = new THREE.Quaternion(), ee = new THREE.Euler();
      PTS.forEach(([x, z, sh, ry], i) => { m4.makeTranslation(x, BH * sh + .2, z); cor.setMatrixAt(i, m4); for (let f2 = 0; f2 < 4; f2++) for (let j = 0; j < NL; j++) { const a = ry + f2 * Math.PI / 2, u = (j + .5) / NL * BL * .8 - BL * .4, d = BL / 2 * 1.1; v.set(x + Math.sin(a) * d + Math.cos(a) * u, BH * sh + 1.5, z + Math.cos(a) * d - Math.sin(a) * u); ee.set(0, a, 0); qq.setFromEuler(ee); m4.compose(v, qq, one); luc.setMatrixAt(n++, m4); } });
      luc.count = n; G.add(luc, cor); }
    // les cheminées sur les toits
    const chem = new THREE.InstancedMesh(new THREE.BoxGeometry(1.2, 2.6, 4), mat({ color: 0xa65a3e, roughness: .9 }), PTS.length * 2); PTS.forEach(([x, z, sh], i) => { for (let j = 0; j < 2; j++) { m4.makeTranslation(x + (j ? 9 : -9), BH * sh + 5.2, z + (al() - .5) * 10); chem.setMatrixAt(i * 2 + j, m4); } }); G.add(chem);
    { const pots = new THREE.InstancedMesh(new THREE.CylinderGeometry(.18, .22, .55, 6), mat({ color: 0xc0623e, roughness: .85 }), PTS.length * 2 * 3), p0 = new THREE.Vector3(); let n = 0; for (let i = 0; i < PTS.length * 2; i++) { chem.getMatrixAt(i, m4); p0.setFromMatrixPosition(m4); for (let j = 0; j < 3; j++) { m4.makeTranslation(p0.x, p0.y + 1.55, p0.z - 1.2 + j * 1.2); pots.setMatrixAt(n++, m4); } } G.add(pots); } }
  /* ---------- l'Arc de Triomphe, en volume : le socle, les quatre piles, la grande arche et sa voûte à caissons, les arches de côté et leurs archivoltes,
     le bandeau d'imposte, les quatre grands groupes sculptés sur leurs piédestaux, les bas-reliefs, les Renommées des écoinçons,
     l'entablement et sa frise, la corniche à modillons, l'attique et ses trente boucliers, la corniche du haut et ses palmettes ---------- */
  { const W = 45, H = 50, D = 22, HA = 29.2, LA = 14.6, LS = 8.4, HS = 18.7, ZS = (D - LS) / 2;
    const pierreT = tT(256, 256, (cx, w, h) => { cx.fillStyle = "#ddd2b8"; cx.fillRect(0, 0, w, h); for (let i = 0; i < 2600; i++) { cx.fillStyle = `rgba(${al() < .5 ? "120,105,80" : "255,250,238"},${al() * .1})`; cx.fillRect(al() * w, al() * h, 1 + al() * 3, 1 + al() * 2); }
      cx.strokeStyle = "rgba(120,104,80,.45)"; cx.lineWidth = 1.4; for (let y = 0; y <= h; y += 32) { cx.beginPath(); cx.moveTo(0, y); cx.lineTo(w, y); cx.stroke(); for (let x = ((y / 32) % 2) * 32; x < w; x += 64) { cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x, y + 32); cx.stroke(); } }
      for (let i = 0; i < 30; i++) { const x = al() * w, y = al() * h, g2 = cx.createRadialGradient(x, y, 1, x, y, 20 + al() * 30); g2.addColorStop(0, `rgba(90,80,60,${al() * .12})`); g2.addColorStop(1, "rgba(90,80,60,0)"); cx.fillStyle = g2; cx.fillRect(x - 50, y - 50, 100, 100); } });
    pierreT.wrapS = pierreT.wrapT = THREE.RepeatWrapping; V.pierreArc = pierreT;
    const P = mat({ map: pierreT, roughness: .92 }), PC = mat({ map: pierreT, color: 0xf0e8d8, roughness: .9 }), PF = mat({ map: pierreT, color: 0xc8bc9e, roughness: .95 });
    const uvW = (g, k = 3.2) => { const p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { const nx = Math.abs(n.getX(i)), ny = Math.abs(n.getY(i)), nz = Math.abs(n.getZ(i)); if (ny > nx && ny > nz) uv.setXY(i, p.getX(i) / k, p.getZ(i) / k); else if (nx > nz) uv.setXY(i, p.getZ(i) / k, p.getY(i) / k); else uv.setXY(i, p.getX(i) / k, p.getY(i) / k); } uv.needsUpdate = true; return g; };
    const A = new THREE.Group(); A.position.set(0, 0, ZA); G.add(A); const pose = (g, m) => { const o = new THREE.Mesh(g, m); A.add(o); return o; };
    const bx = (w, h, d, m, x, y, z) => { const g = new THREE.BoxGeometry(w, h, d); g.translate(x, y, z); uvW(g); return pose(g, m); };
    const ext = (sh, prof, m) => { const g = new THREE.ExtrudeGeometry(sh, { depth: prof, bevelEnabled: false, curveSegments: 28 }); g.computeVertexNormals(); return g; };
    // le corps : les deux tranches de face (la grande arche en encoche), la tranche du milieu (les passages de côté), le dessus de la grande arche
    { const f = new THREE.Shape(); f.moveTo(-W / 2, 0); f.lineTo(-LA / 2, 0); f.lineTo(-LA / 2, HA - LA / 2); f.absarc(0, HA - LA / 2, LA / 2, Math.PI, 0, true); f.lineTo(LA / 2, 0); f.lineTo(W / 2, 0); f.lineTo(W / 2, H - 13.8); f.lineTo(-W / 2, H - 13.8); f.closePath();
      for (const sz of [-1, 1]) { const g = ext(f, ZS, P); g.translate(0, 0, sz > 0 ? LS / 2 : -D / 2); uvW(g); pose(g, P); }
      const s = new THREE.Shape(); s.moveTo(-LS / 2, HS - LS / 2); s.lineTo(-LS / 2, H - 13.8); s.lineTo(LS / 2, H - 13.8); s.lineTo(LS / 2, HS - LS / 2); s.absarc(0, HS - LS / 2, LS / 2, 0, Math.PI, false);
      for (const sx of [-1, 1]) { const L2 = (W - LA) / 2, g = ext(s, L2, P); g.rotateY(-Math.PI / 2); g.translate(sx > 0 ? W / 2 : -LA / 2, 0, 0); uvW(g); pose(g, P); }
      const t = new THREE.Shape(); t.moveTo(-LA / 2, HA - LA / 2); t.lineTo(-LA / 2, H - 13.8); t.lineTo(LA / 2, H - 13.8); t.lineTo(LA / 2, HA - LA / 2); t.absarc(0, HA - LA / 2, LA / 2, 0, Math.PI, false); { const g = ext(t, LS, P); g.translate(0, 0, -LS / 2); uvW(g); pose(g, P); } }
    // la voûte à caissons de la grande arche, et les nervures des passages de côté
    { const nerv = new THREE.TorusGeometry(LA / 2 - .08, .22, 6, 28, Math.PI); for (let z = -D / 2 + 1.4; z < D / 2 - 1; z += 2.3) { const o = new THREE.Mesh(nerv, PF); o.position.set(0, HA - LA / 2, z); A.add(o); }
      const ros = new THREE.IcosahedronGeometry(.32, 1); for (let z = -D / 2 + 2.55; z < D / 2 - 2; z += 2.3) for (let k = 1; k < 8; k++) { const a = k / 8 * Math.PI, o = new THREE.Mesh(ros, PC); o.position.set(Math.cos(a) * (LA / 2 - .2), HA - LA / 2 + Math.sin(a) * (LA / 2 - .2), z); A.add(o); }
      const nervS = new THREE.TorusGeometry(LS / 2 - .06, .16, 6, 20, Math.PI); for (const sx of [-1, 1]) for (let x = LA / 2 + 1.4; x < W / 2 - 1; x += 2.4) { const o = new THREE.Mesh(nervS, PF); o.rotation.y = Math.PI / 2; o.position.set(sx * x, HS - LS / 2, 0); A.add(o); } }
    // les archivoltes, la clé de voûte
    for (const sz of [-1, 1]) { for (const [r, tb] of [[LA / 2 + .5, .42], [LA / 2 + 1.35, .26]]) { const o = new THREE.Mesh(new THREE.TorusGeometry(r, tb, 8, 32, Math.PI), PC); o.position.set(0, HA - LA / 2, sz * (D / 2 + .05)); A.add(o); } bx(1.5, 2.6, .9, PC, 0, HA + .9, sz * (D / 2 + .3)); }
    for (const sx of [-1, 1]) { for (const [r, tb] of [[LS / 2 + .4, .32], [LS / 2 + 1.0, .2]]) { const o = new THREE.Mesh(new THREE.TorusGeometry(r, tb, 8, 24, Math.PI), PC); o.rotation.y = Math.PI / 2; o.position.set(sx * (W / 2 + .05), HS - LS / 2, 0); A.add(o); } bx(.8, 1.8, 1.1, PC, sx * (W / 2 + .25), HS + .6, 0); }
    // le socle et les bandeaux : en bas des piles, et l'imposte qui court à la naissance des arcs
    for (const sz of [-1, 1]) for (const sx of [-1, 1]) { const xc = sx * (LA / 2 + (W - LA) / 4), wp = (W - LA) / 2 + .6; bx(wp, 1.3, .9, PF, xc, .65, sz * (D / 2 + .2)); bx(wp, .5, 1.0, PC, xc, 1.5, sz * (D / 2 + .2)); bx(wp, 1.1, 1.0, PC, xc, 19.4, sz * (D / 2 + .25)); bx(wp, .5, 1.25, PC, xc, 20.1, sz * (D / 2 + .3)); }
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const zc = sz * (LS / 2 + ZS / 2), dp = ZS + .6; bx(.9, 1.3, dp, PF, sx * (W / 2 + .2), .65, zc); bx(1.0, 1.1, dp, PC, sx * (W / 2 + .25), 19.4, zc); bx(1.25, .5, dp, PC, sx * (W / 2 + .3), 20.1, zc); }
    // les colonnes engagées (pilastres) aux angles
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) { bx(1.2, 17.6, .5, PC, sx * (W / 2 - .7), 10.4, sz * (D / 2 + .1)); bx(.5, 17.6, 1.2, PC, sx * (W / 2 + .1), 10.4, sz * (D / 2 - .7)); }
    // les statues de pierre : des personnages taillés dans la pierre, aux poses fières (les groupes de Rude, de Cortot, d'Étex)
    const statue = (x, y, z, ech, ry, pose, mb = {}) => { const s = personne3D({ taille: 1.75, peau: "#fff", ch: "#fff", haut: "#fff", bas: "#fff", chaussures: "#fff", coif: mb.coif || "court", robe: !!mb.robe, pantalon: !mb.robe }); s.userData.poser(pose === "genou" ? "assis" : "debout", 0); const Pp = s.userData.parts;
      if (mb.bras) Pp.bras[1].e.rotation.set(...mb.bras); if (mb.bras0) Pp.bras[0].e.rotation.set(...mb.bras0); if (mb.tete) Pp.tete.rotation.set(...mb.tete); if (mb.buste) Pp.buste.rotation.set(...mb.buste);
      if (mb.epee) { const e = new THREE.Mesh(new THREE.BoxGeometry(.04, .9, .03), PC); e.position.y = -.55; Pp.bras[1].c.add(e); } if (mb.ailes) for (const sg of [-1, 1]) { const ws = new THREE.Shape(); ws.moveTo(0, 0); ws.quadraticCurveTo(.4, .5, .9, .75); ws.quadraticCurveTo(.6, .2, .75, -.15); ws.quadraticCurveTo(.35, -.15, 0, -.2); const w = new THREE.Mesh(new THREE.ShapeGeometry(ws), PC); w.scale.x = sg; w.position.set(sg * .05, .35, -.1); w.rotation.y = sg * -.4; Pp.buste.add(w); }
      if (mb.casque) { const c2 = new THREE.Mesh(new THREE.SphereGeometry(.14, 10, 6, 0, 6.3, 0, 1.6), PC); c2.position.y = .06; Pp.tete.add(c2); const cr = new THREE.Mesh(new THREE.BoxGeometry(.03, .14, .3), PC); cr.position.y = .2; Pp.tete.add(cr); }
      if (mb.bouclier) { const b2 = new THREE.Mesh(new THREE.CylinderGeometry(.28, .28, .05, 14), PC); b2.rotation.x = Math.PI / 2; b2.position.set(0, -.3, .1); Pp.bras[0].c.add(b2); }
      { const dr = new THREE.Mesh(new THREE.CylinderGeometry(.13, .27, .62, 12, 1, true), PC); dr.material.side = THREE.DoubleSide; dr.position.y = .12; Pp.buste.add(dr); const cape = new THREE.Mesh(new THREE.CylinderGeometry(.18, .34, .9, 12, 1, true, Math.PI * .6, Math.PI * .8), PC); cape.position.set(0, -.05, -.05); Pp.buste.add(cape); for (const B2 of Pp.bras) { const m = new THREE.Mesh(new THREE.CylinderGeometry(.05, .075, .3, 8), PC); m.position.y = -.13; B2.e.add(m); } }   /* (le drapé : la tunique, la cape, les manches — des statues pleines, pas des pantins) */
      s.traverse(o => { if (o.isMesh) o.material = PC; }); s.scale.set(ech * 1.45, ech, ech * 1.45); s.position.set(x, y, z); s.rotation.y = ry; if (mb.rz) s.rotation.z = mb.rz; A.add(s); return s; };
    // les quatre grands groupes : sur leur piédestal, adossés à un fond de pierre ; en haut, le génie ailé qui les entraîne
    for (const sz of [-1, 1]) for (const sx of [-1, 1]) { const xc = sx * (LA / 2 + (W - LA) / 4), zf = sz * (D / 2), ry = sz > 0 ? 0 : Math.PI, dz = sz;
      bx(9.6, 3.4, 2.6, PF, xc, 2.9, zf + dz * 1.3); bx(10.2, .5, 3.0, PC, xc, 4.85, zf + dz * 1.45); bx(8.6, 11.8, .5, PF, xc, 10.9, zf + dz * .25);
      const y0 = 5.1, z1 = zf + dz * 1.4, v = (sx + sz) & 3;
      statue(xc - sx * .4, y0, z1, 3.4, ry + sx * .15, "debout", { bras: [-2.7, 0, -.3], bras0: [-.4, 0, .5], epee: true, casque: true, tete: [-.2, 0, 0] });
      statue(xc + 2.4, y0, z1 - dz * .3, 3.0, ry - .35, v % 2 ? "genou" : "debout", { bras: [-1.3, 0, -.6], bouclier: true, casque: v % 2 === 0, buste: [.25, 0, 0] });
      statue(xc - 2.5, y0, z1 - dz * .3, 3.1, ry + .4, "debout", { bras: [-1.6, 0, .2], bras0: [-.8, 0, .6], robe: v === 1, coif: v === 1 ? "long" : "court", tete: [-.3, .3, 0] });
      statue(xc, 13.2, zf + dz * .9, 2.7, ry, "debout", { ailes: true, robe: true, coif: "long", bras: [-2.9, 0, -.2], bras0: [-1.2, 0, .9], buste: [-.35, 0, 0], rz: sx * .15 }); }
    // les bas-reliefs au-dessus des groupes : le cadre mouluré, et la scène en léger relief
    for (const sz of [-1, 1]) for (const sx of [-1, 1]) { const xc = sx * (LA / 2 + (W - LA) / 4), zf = sz * D / 2, ry = sz > 0 ? 0 : Math.PI;
      bx(10.2, 6.0, .35, PC, xc, 24.3, zf + sz * .17); bx(9.2, 5.0, .2, PF, xc, 24.3, zf + sz * .36);
      for (let k = 0; k < (PEU ? 3 : 5); k++) { const s = statue(xc - 3.4 + k * 1.7, 21.9, zf + sz * .45, 1.95, ry + (k % 2 ? .3 : -.3), k === 2 ? "debout" : (k % 2 ? "debout" : "genou"), { bras: [-1.5 - (k % 3) * .5, 0, -.3], casque: k % 2 === 1, robe: k === 4 }); s.scale.z *= .35; } }
    // les Renommées couchées dans les écoinçons de la grande arche, leurs trompettes
    for (const sz of [-1, 1]) for (const sx of [-1, 1]) { const s = statue(sx * (LA / 2 - .4), HA - 1.4, sz * (D / 2 + .3), 2.3, sz > 0 ? 0 : Math.PI, "debout", { ailes: true, robe: true, coif: "long", bras: [-2.4, 0, sx * -.6], rz: sx * 1.15 }); s.scale.z *= .45; }
    // l'entablement : l'architrave, la grande frise sculptée tout autour, la corniche et ses modillons
    bx(W + 1.0, 1.4, D + 1.0, PC, 0, HA + 2.3, 0); bx(W + .4, 3.6, D + .4, PF, 0, HA + 4.8, 0); bx(W + 2.4, 1.0, D + 2.4, PC, 0, HA + 7.1, 0); bx(W + 3.0, .7, D + 3.0, PC, 0, HA + 7.95, 0);
    { const fg = new THREE.CapsuleGeometry(.22, 1.4, 3, 6), N2 = Math.round((W + D) * 2 / .75), fr = new THREE.InstancedMesh(fg, PC, N2), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); let n = 0;
      const pos = (u) => { const per = 2 * (W + D); u = ((u % per) + per) % per; if (u < W) return [-W / 2 + u, D / 2 + .3, 0]; u -= W; if (u < D) return [W / 2 + .3, D / 2 - u, Math.PI / 2]; u -= D; if (u < W) return [W / 2 - u, -D / 2 - .3, Math.PI]; u -= W; return [-W / 2 - .3, -D / 2 + u, -Math.PI / 2]; };
      for (let i = 0; i < N2; i++) { const [a, b, ry] = pos(i * .75 + .4), x = Math.abs(ry) === Math.PI / 2 ? a : a, z = Math.abs(ry) === Math.PI / 2 ? b : b; e.set(0, ry, (al() - .5) * .5); q.setFromEuler(e); m4.compose(new THREE.Vector3(x, HA + 4.8 + (al() - .5) * .3, z), q, new THREE.Vector3(1, .8 + al() * .3, .6)); fr.setMatrixAt(n++, m4); } A.add(fr);
      const md = new THREE.InstancedMesh(new THREE.BoxGeometry(.35, .45, 1.1), PC, Math.round((W + D) * 2 / 1.1)); n = 0; for (let i = 0; i < md.count; i++) { const [a, b, ry] = pos(i * 1.1 + .5); e.set(0, ry, 0); q.setFromEuler(e); const d = .9; m4.compose(new THREE.Vector3(a + (Math.abs(ry) === Math.PI / 2 ? Math.sign(a) * d : 0), HA + 6.4, b + (Math.abs(ry) === Math.PI / 2 ? 0 : Math.sign(b) * d)), q, new THREE.Vector3(1, 1, 1)); md.setMatrixAt(n++, m4); } A.add(md); }
    // l'attique : ses pilastres, ses trente boucliers, la corniche du haut, les palmettes
    { const y0 = HA + 8.3, ha = 9.0; bx(W, ha, D, P, 0, y0 + ha / 2, 0); bx(W + .6, .6, D + .6, PC, 0, y0 + .3, 0);
      const bou = new THREE.CylinderGeometry(.95, .95, .3, 18), st = (x, z, ry) => { const o = new THREE.Mesh(bou, PC); o.rotation.set(Math.PI / 2, 0, 0); const g = new THREE.Group(); g.add(o); g.position.set(x, y0 + ha * .55, z); g.rotation.y = ry; A.add(g); };
      for (const sz of [-1, 1]) for (let i = 0; i < 10; i++) { const x = -W / 2 + 2.25 + i * 4.5; bx(.9, ha - .4, .35, PC, x - 2.25 + (i === 0 ? .6 : 0), y0 + ha / 2, sz * (D / 2 + .15)); st(x, sz * (D / 2 + .2), 0); }
      for (const sx of [-1, 1]) for (let i = 0; i < 5; i++) { const z = -D / 2 + 2.2 + i * 4.4; bx(.35, ha - .4, .9, PC, sx * (W / 2 + .15), y0 + ha / 2, z - 2.2 + (i === 0 ? .6 : 0)); const o = new THREE.Mesh(bou, PC); o.rotation.set(0, 0, Math.PI / 2); o.position.set(sx * (W / 2 + .2), y0 + ha * .55, z); A.add(o); }
      bx(W + 1.4, 1.1, D + 1.4, PC, 0, y0 + ha + .55, 0); bx(W + .6, 1.4, D + .6, P, 0, y0 + ha + 1.8, 0);
      const pal = new THREE.InstancedMesh(new THREE.ConeGeometry(.35, 1.0, 5), PC, Math.round((W + D) * 2 / 1.5)), m4 = new THREE.Matrix4(); let n = 0; for (let u = .7; n < pal.count; u += 1.5) { const per = 2 * (W + D); let x, z, uu = u % per; if (uu < W) { x = -W / 2 + uu; z = D / 2 + .1; } else if ((uu -= W) < D) { x = W / 2 + .1; z = D / 2 - uu; } else if ((uu -= D) < W) { x = W / 2 - uu; z = -D / 2 - .1; } else { uu -= W; x = -W / 2 - .1; z = -D / 2 + uu; } m4.makeTranslation(x, y0 + ha + 3.0, z); pal.setMatrixAt(n++, m4); } A.add(pal); }
    const HTOT = HA + 8.3 + 9 + 2.5;
    box(W - .5, .4, D - .5, mat({ color: 0x8a8478 }), 0, HTOT + .2, ZA); { const hm = new THREE.CylinderGeometry(.08, .08, 7, 6); for (const sx of [-1, 1]) { add(hm, mat({ color: 0x5a5a52 }), sx * 9, HTOT + 3.5, ZA); add(new THREE.PlaneGeometry(4, 2.6), drapArc(), sx * 9 + 2, HTOT + 5.5, ZA); } }
    /* la flamme du Soldat inconnu, sous l'Arc */
    box(3, .3, 2, mat({ color: 0x4a4a46 }), 0, .15, ZA + 4); const fl = new THREE.PointLight(0xff9a40, 8, 10, 1.5); fl.position.set(0, 1, ZA + 4); G.add(fl); const flm = new THREE.Mesh(new THREE.ConeGeometry(.25, .9, 8), new THREE.MeshBasicMaterial({ color: 0xffa040 })); flm.position.set(0, .75, ZA + 4); G.add(flm); V.flamme = [fl, flm]; flm.userData.dyn = true; }

  /* ---------- (10.374) la place de la Concorde, d'après les photos : le grand dallage clair ; l'obélisque de Louxor, ses hiéroglyphes et son pyramidion d'or, sur son haut piédestal gravé d'or,
     entouré de sa grille ; les deux fontaines (des Mers, des Fleuves) : le bassin de pierre, les tritons et les néréides de bronze vert et or, les deux vasques, les jets d'eau ;
     les grands lampadaires de fonte et les colonnes rostrales ; au nord, les deux palais à colonnades (l'hôtel de la Marine, l'hôtel de Crillon), la rue Royale entre eux, et la Madeleine au fond ;
     au sud, la balustrade sur la Seine ; à l'est, les arbres des Tuileries ---------- */
  const OZ = Z0 + 85, CO = { x0: -80, x1: 80, z0: Z0, z1: Z0 + 160 };   // (le centre de la place, l'obélisque ; ses limites)
  L.concorde = { OZ, Z0 };
  { const dalT = tT(256, 256, (cx, w, h) => { cx.fillStyle = "#cfc4ae"; cx.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { const v = 196 + al() * 22 | 0; cx.fillStyle = `rgb(${v},${v - 8},${v - 22})`; cx.fillRect(x + 1, y + 1, 62, 62); }
      cx.strokeStyle = "rgba(120,108,88,.5)"; cx.lineWidth = 2; for (let i = 0; i <= w; i += 64) { cx.beginPath(); cx.moveTo(i, 0); cx.lineTo(i, h); cx.stroke(); cx.beginPath(); cx.moveTo(0, i); cx.lineTo(w, i); cx.stroke(); } for (let i = 0; i < 700; i++) { cx.fillStyle = `rgba(90,80,60,${al() * .08})`; cx.fillRect(al() * w, al() * h, 2, 2); } }, 60, 60);
    sol(-175, 175, Z0 + .5, Z0 + 235, paveM(350, 235), .02); sol(CO.x0, CO.x1, CO.z0 + 2, CO.z1 - 6, mat({ map: dalT, roughness: .9 }), .04); }
  // l'obélisque : le fût de granit rose qui s'effile, les trois colonnes de hiéroglyphes sur chaque face, le pyramidion doré ; le piédestal et ses dessins d'or ; les marches ; la grille
  { const hiero = tT(128, 1024, (cx, w, h) => { const g = cx.createLinearGradient(0, 0, w, 0); g.addColorStop(0, "#b89a82"); g.addColorStop(.5, "#c8aa90"); g.addColorStop(1, "#b0927a"); cx.fillStyle = g; cx.fillRect(0, 0, w, h);
      for (let i = 0; i < 1600; i++) { cx.fillStyle = `rgba(${al() < .5 ? "90,60,50" : "240,220,200"},${al() * .12})`; cx.fillRect(al() * w, al() * h, 2, 2); }
      cx.strokeStyle = "rgba(70,46,36,.9)"; cx.lineWidth = 2.2; for (const x0 of [18, 52, 86]) { cx.strokeRect(x0, 30, 26, h - 60); for (let y = 40; y < h - 40; y += 16) { const k = (al() * 7) | 0; cx.beginPath();
          if (k === 0) { cx.arc(x0 + 13, y + 6, 5, 0, 7); } else if (k === 1) { cx.moveTo(x0 + 5, y + 12); cx.lineTo(x0 + 13, y + 1); cx.lineTo(x0 + 21, y + 12); } else if (k === 2) { cx.moveTo(x0 + 4, y + 6); cx.lineTo(x0 + 22, y + 6); cx.moveTo(x0 + 13, y + 1); cx.lineTo(x0 + 13, y + 12); }
          else if (k === 3) { cx.ellipse(x0 + 13, y + 6, 8, 4, 0, 0, 7); cx.moveTo(x0 + 9, y + 6); cx.lineTo(x0 + 17, y + 6); } else if (k === 4) { cx.moveTo(x0 + 6, y + 12); cx.quadraticCurveTo(x0 + 6, y, x0 + 16, y + 3); cx.lineTo(x0 + 20, y + 12); } else if (k === 5) { cx.rect(x0 + 7, y + 2, 12, 9); } else { cx.moveTo(x0 + 5, y + 2); cx.bezierCurveTo(x0 + 22, y, x0 + 4, y + 12, x0 + 21, y + 11); } cx.stroke(); } } });
    const ob = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.75, 23, 4, 1), mat({ map: hiero, roughness: .8 })); ob.geometry.rotateY(Math.PI / 4); ob.position.set(0, 9.4 + 11.5, OZ); G.add(ob);
    const pyr = new THREE.Mesh(new THREE.ConeGeometry(1.63, 2.6, 4), mat({ color: 0xe8b830, metalness: .85, roughness: .22, emissive: 0x6a4a08, emissiveIntensity: .3 })); pyr.rotation.y = Math.PI / 4; pyr.position.set(0, 9.4 + 23 + 1.3, OZ); G.add(pyr);
    const ped = tT(256, 512, (cx, w, h) => { cx.fillStyle = "#a89a88"; cx.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { cx.fillStyle = `rgba(${al() < .5 ? "70,60,50" : "230,220,200"},${al() * .1})`; cx.fillRect(al() * w, al() * h, 2, 2); }
      cx.strokeStyle = "#e8c040"; cx.fillStyle = "#e8c040"; cx.lineWidth = 3; cx.strokeRect(18, 40, w - 36, h - 80); cx.lineWidth = 2; cx.beginPath(); cx.moveTo(40, h * .62); cx.lineTo(w - 40, h * .62); cx.stroke();   // (les dessins dorés : le levage de l'obélisque, ses machines)
      for (let i = 0; i < 6; i++) { cx.beginPath(); cx.moveTo(50 + i * 30, h * .62); cx.lineTo(90 + i * 22, h * .3); cx.stroke(); } cx.beginPath(); cx.moveTo(w * .25, h * .58); cx.lineTo(w * .8, h * .36); cx.lineWidth = 7; cx.stroke(); cx.lineWidth = 2; cx.beginPath(); cx.arc(w * .5, h * .78, 22, 0, 7); cx.stroke(); cx.font = "bold 16px Georgia"; cx.textAlign = "center"; cx.fillText("LOUXOR", w / 2, h * .9); });
    const pm = mat({ map: ped, roughness: .7, metalness: .1 }), pg = mat({ color: 0xa69886, roughness: .8 });
    box(3.8, 7.6, 3.8, pm, 0, 1.6 + 3.8, OZ); box(4.6, .6, 4.6, pg, 0, 9.1, OZ); box(4.4, .95, 4.4, pg, 0, 1.43, OZ); for (let k = 0; k < 3; k++) box(8 - k * 1.2, .32, 8 - k * 1.2, mat({ color: 0xbfb4a0, roughness: .9 }), 0, .16 + k * .32, OZ);
    // la grille basse, noire, ses pointes dorées
    const fer = mat({ color: 0x1e1e1e, metalness: .5, roughness: .45 }), orG = mat({ color: 0xd8a830, metalness: .8, roughness: .3 }), RG = 8.2, NG = PEU ? 60 : 120;
    for (let i = 0; i < NG; i++) { const a = i / NG * Math.PI * 2; const b = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, 1.1, 5), fer); b.position.set(Math.cos(a) * RG, .55, OZ + Math.sin(a) * RG); G.add(b); if (i % 2 === 0) { const t = new THREE.Mesh(new THREE.ConeGeometry(.05, .14, 5), orG); t.position.set(b.position.x, 1.15, b.position.z); G.add(t); } }
    for (const y of [.15, 1.0]) { const r = new THREE.Mesh(new THREE.TorusGeometry(RG, .03, 4, 96), fer); r.rotation.x = Math.PI / 2; r.position.set(0, y, OZ); G.add(r); }
    OBS.push([-RG - .2, RG + .2, OZ - RG - .2, OZ + RG + .2, "rond", 0, OZ, RG + .3]); }
  // les deux fontaines : au nord (+x) et au sud (-x) de l'obélisque
  const EAUX = [];
  { const bronze = mat({ color: 0x3e6a58, metalness: .55, roughness: .45 }), bronzeC = mat({ color: 0x5a8a70, metalness: .5, roughness: .45 }), orF = mat({ color: 0xe0b038, metalness: .85, roughness: .28 }), pierre = mat({ color: 0xd8ccb2, roughness: .85 });
    const eauT = tT(128, 128, (cx, w, h) => { cx.fillStyle = "#3aa8a8"; cx.fillRect(0, 0, w, h); for (let i = 0; i < 60; i++) { cx.strokeStyle = `rgba(220,255,250,${.15 + al() * .25})`; cx.lineWidth = 1 + al() * 2; cx.beginPath(); const x = al() * w, y = al() * h; cx.moveTo(x, y); cx.quadraticCurveTo(x + 10, y - 4, x + 22, y); cx.stroke(); } }, 6, 6);
    const eauM = new THREE.MeshStandardMaterial({ map: eauT, color: 0x8ae0d8, roughness: .08, metalness: .2, transparent: true, opacity: .88, emissive: 0xff5aa8, emissiveMap: eauT, emissiveIntensity: 0 }); NUIT.push([eauM, 0, 1.1]);
    const gouT = tT(32, 32, (cx, w, h) => { const g = cx.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(1, "rgba(220,245,255,0)"); cx.fillStyle = g; cx.fillRect(0, 0, w, h); });
    const statue = (x, y, z, ry, s, assis, poisson) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; g.scale.setScalar(s); G.add(g);
      const corps = new THREE.Mesh(new THREE.CapsuleGeometry(.28, .7, 4, 10), bronze); corps.position.y = assis ? .75 : .95; corps.rotation.x = assis ? -.25 : 0; g.add(corps); const t = new THREE.Mesh(new THREE.SphereGeometry(.2, 12, 10), bronzeC); t.position.set(0, assis ? 1.45 : 1.7, assis ? .1 : 0); g.add(t);
      if (assis) { const jb = new THREE.Mesh(new THREE.CapsuleGeometry(.16, .6, 4, 8), bronze); jb.rotation.x = Math.PI / 2; jb.position.set(-.15, .35, .4); g.add(jb); const jb2 = jb.clone(); jb2.position.x = .15; g.add(jb2); }
      for (const sx of [-1, 1]) { const br = new THREE.Mesh(new THREE.CapsuleGeometry(.09, .55, 4, 8), bronze); br.position.set(sx * .34, assis ? 1.0 : 1.2, .18); br.rotation.set(-1.1, 0, sx * .3); g.add(br); }
      if (poisson) { const p = new THREE.Mesh(new THREE.ConeGeometry(.2, .8, 8), orF); p.rotation.x = Math.PI / 2 + .5; p.position.set(0, assis ? 1.05 : 1.25, .62); g.add(p); }
      const ch = new THREE.Mesh(new THREE.TorusGeometry(.2, .05, 6, 14, Math.PI), orF); ch.position.set(0, assis ? 1.58 : 1.84, assis ? .1 : 0); g.add(ch); return g; };
    for (const sx of [-1, 1]) { const fx = sx * 42, fz = OZ, R0 = 11.5;
      // le grand bassin : la margelle de pierre moulurée, ses bornes et leurs vases verts ; l'eau
      const mg = new THREE.Mesh(new THREE.CylinderGeometry(R0 + .5, R0 + .65, .9, 64, 1, true), pierre); mg.position.set(fx, .45, fz); mg.material.side = THREE.DoubleSide; G.add(mg); const mg2 = new THREE.Mesh(new THREE.TorusGeometry(R0 + .55, .22, 6, 64), pierre); mg2.rotation.x = Math.PI / 2; mg2.position.set(fx, .92, fz); G.add(mg2);
      const eau = new THREE.Mesh(new THREE.CircleGeometry(R0 + .4, 64), eauM); eau.rotation.x = -Math.PI / 2; eau.position.set(fx, .62, fz); G.add(eau);
      for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, x = fx + Math.cos(a) * (R0 + .55), z = fz + Math.sin(a) * (R0 + .55); box(.7, 1.3, .7, pierre, x, .65, z, -a); const v = new THREE.Mesh(new THREE.SphereGeometry(.32, 12, 8), bronzeC); v.scale.y = .8; v.position.set(x, 1.55, z); G.add(v); const v2 = new THREE.Mesh(new THREE.ConeGeometry(.1, .3, 8), orF); v2.position.set(x, 1.9, z); G.add(v2); }
      // les tritons et les néréides autour, sur leurs proues, qui tiennent un poisson doré : un jet d'eau en arc vers le centre
      for (let i = 0; i < 6; i++) { const a = (i + .5) / 6 * Math.PI * 2, x = fx + Math.cos(a) * 7.2, z = fz + Math.sin(a) * 7.2, ry = Math.atan2(fx - x, fz - z); box(1.2, .6, 1.6, bronze, x, .9, z, ry); statue(x, 1.2, z, ry, 1.1, true, true);
        EAUX.push({ x0: x + Math.sin(ry) * .9, y0: 2.6, z0: z + Math.cos(ry) * .9, dx: Math.sin(ry), dz: Math.cos(ry), l: 5.2, h: 2.4, ph: al() * 10, n: PEU ? 40 : 90 }); }
      for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; EAUX.push({ x0: fx + Math.cos(a) * (R0 - .3), y0: .8, z0: fz + Math.sin(a) * (R0 - .3), dx: -Math.cos(a), dz: -Math.sin(a), l: 3.6, h: 3.2, ph: al() * 10, n: PEU ? 24 : 60 }); }   /* (10.378) une couronne de jets depuis le bord du bassin */
      // le pied, les grandes figures assises sous la vasque, la vasque basse (vert, bandeau d'or), le fût, les figures debout, la vasque haute, la couronne
      const pied = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 2.4, 2.4, 24), pierre); pied.position.set(fx, 1.8, fz); G.add(pied);
      for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + .4; statue(fx + Math.cos(a) * 2.4, .9, fz + Math.sin(a) * 2.4, Math.atan2(Math.cos(a), Math.sin(a)), 1.5, true, i % 2 === 0); }
      const v1 = new THREE.Mesh(new THREE.CylinderGeometry(4.8, 2.2, 1.3, 40, 1, true), bronze); v1.material.side = THREE.DoubleSide; v1.position.set(fx, 4.6, fz); G.add(v1); const b1 = new THREE.Mesh(new THREE.TorusGeometry(4.75, .14, 6, 48), orF); b1.rotation.x = Math.PI / 2; b1.position.set(fx, 5.25, fz); G.add(b1);
      const e1 = new THREE.Mesh(new THREE.CircleGeometry(4.6, 40), eauM); e1.rotation.x = -Math.PI / 2; e1.position.set(fx, 5.1, fz); G.add(e1); const fu = new THREE.Mesh(new THREE.CylinderGeometry(.6, .9, 2.6, 16), bronzeC); fu.position.set(fx, 6.3, fz); G.add(fu);
      for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2; statue(fx + Math.cos(a) * .9, 5.2, fz + Math.sin(a) * .9, Math.atan2(Math.cos(a), Math.sin(a)), .95, false, false); }
      const v2 = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 1.0, .9, 32, 1, true), bronze); v2.material.side = THREE.DoubleSide; v2.position.set(fx, 7.9, fz); G.add(v2); const b2 = new THREE.Mesh(new THREE.TorusGeometry(2.55, .1, 6, 36), orF); b2.rotation.x = Math.PI / 2; b2.position.set(fx, 8.35, fz); G.add(b2);
      const co = new THREE.Mesh(new THREE.CylinderGeometry(.5, .8, 1.2, 12), orF); co.position.set(fx, 8.9, fz); G.add(co); const bu = new THREE.Mesh(new THREE.SphereGeometry(.4, 12, 8), orF); bu.position.set(fx, 9.6, fz); G.add(bu);
      // les nappes d'eau qui débordent des vasques
      const nappe = mat({ color: 0xe6fafa, transparent: true, opacity: .32, roughness: .05, side: THREE.DoubleSide, depthWrite: false, emissive: 0xffc060, emissiveIntensity: 0 }); NUIT.push([nappe, 0, 1.6]);
      for (const [r, y0, y1] of [[4.85, 5.2, .7], [2.65, 8.3, 5.2]]) { const n = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 1.03, y0 - y1, 40, 1, true), nappe); n.position.set(fx, (y0 + y1) / 2, fz); n.userData.dyn = true; G.add(n); }
      EAUX.push({ x0: fx, y0: 9.9, z0: fz, dx: 0, dz: 0, l: 2.2, h: 3.6, ph: 0, n: PEU ? 90 : 240, gerbe: true }); for (const [r, y0, y1] of [[4.85, 5.15, .7], [2.65, 8.3, 5.2]]) EAUX.push({ x0: fx, y0, z0: fz, r, y1, ph: al(), n: PEU ? 80 : 220, rideau: true });   /* (10.378) le grand jet, et les rideaux d'eau qui tombent des vasques */
      OBS.push([fx - R0 - 1, fx + R0 + 1, fz - R0 - 1, fz + R0 + 1, "rond", fx, fz, R0 + .9]); }
    // les jets : des gouttes qui suivent leur arc
    let NT = 0; for (const E of EAUX) NT += E.n; const pos = new Float32Array(NT * 3), geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    const col = new Float32Array(NT * 3); for (let i = 0; i < NT; i++) { const c = (i * 7) % 5 < 2 ? [1, .22, .6] : (i * 7) % 5 < 4 ? [1, .66, .12] : [1, .85, .9]; col.set(c, i * 3); } geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
    const pts = new THREE.Points(geo, new THREE.PointsMaterial({ map: gouT, size: .26, transparent: true, depthWrite: false, opacity: .85, color: 0xe8fbff })); pts.frustumCulled = false; pts.userData.dyn = true; G.add(pts);
    { let n0 = null; AMB.push(() => { const n = !!L.nuit; if (n === n0) return; n0 = n; const m = pts.material; m.vertexColors = n; m.color.setHex(n ? 0xffffff : 0xe8fbff); m.blending = n ? THREE.AdditiveBlending : THREE.NormalBlending; m.size = n ? .32 : .26; m.opacity = n ? .95 : .85; m.needsUpdate = true; }); }   /* (10.378) la nuit, l'eau en lumière rose et or */
    AMB.push((tm) => { const t = tm / 1000; let k = 0; for (const E of EAUX) for (let i = 0; i < E.n; i++, k++) { const u = (t * .8 + i / E.n + E.ph) % 1;
        if (E.rideau) { const a = i * 2.399 + E.ph * 6, rr = E.r + u * u * .5; pos[k * 3] = E.x0 + Math.cos(a) * rr; pos[k * 3 + 1] = E.y0 - (E.y0 - E.y1) * u * u; pos[k * 3 + 2] = E.z0 + Math.sin(a) * rr; }
        else if (E.gerbe) { const a = i * 2.399, r = E.l * u; pos[k * 3] = E.x0 + Math.cos(a) * r; pos[k * 3 + 1] = E.y0 + E.h * 4 * u * (1 - u) - u * 1.2; pos[k * 3 + 2] = E.z0 + Math.sin(a) * r; }
        else { pos[k * 3] = E.x0 + E.dx * E.l * u; pos[k * 3 + 1] = E.y0 + E.h * 4 * u * (1 - u) - u * 2.1; pos[k * 3 + 2] = E.z0 + E.dz * E.l * u; } } geo.attributes.position.needsUpdate = true; }); }
  // les grands lampadaires de fonte (le fût cannelé vert bronze, les bagues dorées, la lanterne), et les colonnes rostrales (les proues de navire dorées) autour de la place
  const LANT = mat({ color: 0xfff0c8, emissive: 0xffd080, emissiveIntensity: .15, roughness: .3 }); NUIT.push([LANT, .15, 2.4]);
  const lampadaire = (x, z, grand) => { const fonteV = lampadaire.f || (lampadaire.f = mat({ color: 0x2e3a30, metalness: .55, roughness: .45 })), orL = lampadaire.o || (lampadaire.o = mat({ color: 0xd8a830, metalness: .85, roughness: .3 })), H = grand ? 9 : 5.2;
    box(.9, .9, .9, fonteV, x, .45, z); cyl(.32, .42, .5, fonteV, x, 1.15, z, 12); cyl(.13, .2, H - 1.6, fonteV, x, 1.4 + (H - 1.6) / 2, z, 12); for (const y of [1.5, H * .55, H - .2]) cyl(.22, .22, .12, orL, x, y, z, 12);
    if (grand) for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2; const p = new THREE.Mesh(new THREE.ConeGeometry(.16, .7, 6), orL); p.rotation.set(Math.PI / 2, 0, 0); p.rotation.y = a; p.position.set(x + Math.sin(a) * .3, H * .45, z + Math.cos(a) * .3); G.add(p); }   // (les proues)
    const la = new THREE.Mesh(new THREE.CylinderGeometry(.34, .22, .8, 6), LANT); la.position.set(x, H + .45, z); G.add(la); const ca = new THREE.Mesh(new THREE.ConeGeometry(.45, .5, 6), fonteV); ca.position.set(x, H + 1.1, z); G.add(ca); const ep = new THREE.Mesh(new THREE.SphereGeometry(.1, 8, 6), orL); ep.position.set(x, H + 1.42, z); G.add(ep);
    LAMPES.push([x, H + .3, z]); OBS.push([x - .5, x + .5, z - .5, z + .5]); };
  for (let i = 0; i < 8; i++) { const a = (i + .5) / 8 * Math.PI * 2; lampadaire(Math.cos(a) * 20, OZ + Math.sin(a) * 20, true); }
  for (const sx of [-1, 1]) { for (let i = 0; i < 6; i++) { const a = (i + .5) / 6 * Math.PI * 2; lampadaire(sx * 42 + Math.cos(a) * 16, OZ + Math.sin(a) * 16, false); } }
  for (let z = CO.z0 + 14; z < CO.z1 - 10; z += 22) for (const x of [CO.x0 + 4, CO.x1 - 4]) lampadaire(x, z, false);
  // les palais du nord (+x) : l'hôtel de la Marine et l'hôtel de Crillon — le rez-de-chaussée à arcades en bossages ; au-dessus, la colonnade de douze colonnes corinthiennes ;
  // l'entablement, la balustrade ; aux deux bouts, les pavillons à fronton triangulaire. Entre eux, la rue Royale ; au fond, la Madeleine
  { const pierreP = mat({ map: tT(256, 256, (cx, w, h) => { cx.fillStyle = "#dccfae"; cx.fillRect(0, 0, w, h); for (let i = 0; i < 1500; i++) { cx.fillStyle = `rgba(${al() < .5 ? "110,95,70" : "255,248,230"},${al() * .1})`; cx.fillRect(al() * w, al() * h, 2, 2); } cx.strokeStyle = "rgba(120,104,80,.35)"; for (let y = 0; y < h; y += 32) { cx.beginPath(); cx.moveTo(0, y); cx.lineTo(w, y); cx.stroke(); } }, 1, 1), roughness: .9 });
    pierreP.map.wrapS = pierreP.map.wrapT = THREE.RepeatWrapping; const sombre = mat({ color: 0x2a2a30, roughness: .7 }), vitreP2 = mat({ color: 0x3a4250, emissive: 0xffd8a0, emissiveIntensity: 0, roughness: .3 }); NUIT.push([vitreP2, 0, .8]);
    const zinc = mat({ color: 0x6e7884, roughness: .5, metalness: .3 });
    const palais = (xf, zc, Lg) => { const P = new THREE.Group(); P.position.set(xf, 0, zc); P.rotation.y = -Math.PI / 2; G.add(P);   // (local : x le long de la façade, +z vers la place)
      const B = (w, h, d, m, x, y, z) => { const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * Math.max(w, d) / 6, uv.getY(i) * h / 6); const o = new THREE.Mesh(g, m); o.position.set(x, y, z); P.add(o); return o; };
      const C = (r, h, m, x, y, z, s = 12) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 1.08, h, s), m); o.position.set(x, y, z); P.add(o); return o; };
      const PR = 22, HR = 7.5, HC = 11, HE = 2.4, HB = 1.4;   // (la profondeur ; le rez-de-chaussée ; la colonnade ; l'entablement ; la balustrade)
      B(Lg, HR, PR, pierreP, 0, HR / 2, -PR / 2);   // (le corps du rez-de-chaussée)
      const nA = Math.round(Lg / 4.2); for (let i = 0; i < nA; i++) { const x = -Lg / 2 + (i + .5) * Lg / nA; B(2.4, 4.6, .3, sombre, x, 2.3, .02); const ar = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.2, .3, 16, 1, false, 0, Math.PI), sombre); ar.rotation.set(Math.PI / 2, 0, Math.PI / 2); ar.position.set(x, 4.6, .02); P.add(ar); B(.25, 4.9, .4, pierreP, x - 1.4, 2.45, .1); B(.25, 4.9, .4, pierreP, x + 1.4, 2.45, .1); }
      for (let y = .6; y < HR; y += .75) B(Lg, .06, .25, mat({ color: 0xb8aa8a }), 0, y, .02);   // (les refends des bossages)
      B(Lg + .4, .5, 1, pierreP, 0, HR + .25, .1);
      // l'étage noble, en retrait derrière la colonnade : les hautes fenêtres
      B(Lg - 1, HC, PR - 3, pierreP, 0, HR + HC / 2, -PR / 2 - 1.5); const nF = Math.round(Lg / 4.2); for (let i = 0; i < nF; i++) { const x = -Lg / 2 + (i + .5) * Lg / nF; for (const [y, h] of [[HR + 3.4, 5.2], [HR + 8.6, 2.6]]) { B(1.8, h, .2, vitreP2, x, y, -3); B(2.3, .3, .3, pierreP, x, y + h / 2 + .2, -2.9); } }
      // la colonnade : douze colonnes, leurs bases et chapiteaux dorés de lumière ; la balustrade entre elles
      const nC = 12, LC = Lg * .66; for (let i = 0; i < nC; i++) { const x = -LC / 2 + i * LC / (nC - 1); C(.5, HC - 1, pierreP, x, HR + .5 + (HC - 1) / 2, -.6, 16); C(.7, .5, pierreP, x, HR + .75, -.6, 12); B(1.4, .6, 1.4, pierreP, x, HR + HC - .3, -.6); }
      B(LC + 1, .9, .3, pierreP, 0, HR + 1.3, .2); for (let x = -LC / 2; x <= LC / 2; x += .45) C(.1, .8, pierreP, x, HR + 1.0, .2, 6);
      // les pavillons des bouts, en avancée, avec leurs fronton et colonnes
      for (const sx of [-1, 1]) { const xp = sx * (Lg / 2 - 5.5); B(11, HC, 1.6, pierreP, xp, HR + HC / 2, .3); for (const dx of [-3.5, -1.2, 1.2, 3.5]) C(.45, HC - 1, pierreP, xp + dx, HR + .5 + (HC - 1) / 2, 1.3, 14);
        const sh = new THREE.Shape(); sh.moveTo(-6, 0); sh.lineTo(6, 0); sh.lineTo(0, 3.2); sh.closePath(); const fr = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 1.4, bevelEnabled: false }), pierreP); fr.position.set(xp, HR + HC + HE, .6); P.add(fr);
        const tym = new THREE.Mesh(new THREE.CircleGeometry(.9, 16), mat({ color: 0xc8b898 })); tym.position.set(xp, HR + HC + HE + 1.1, 2.02); P.add(tym); }
      // l'entablement, la corniche, la balustrade du toit et ses vases ; le toit de zinc
      B(Lg + .6, HE, PR + 1, pierreP, 0, HR + HC + HE / 2, -PR / 2 + .5); B(Lg + 1, .4, PR + 1.6, pierreP, 0, HR + HC + HE + .2, -PR / 2 + .5);
      for (let x = -Lg / 2 + .4; x <= Lg / 2 - .4; x += .5) C(.11, HB - .3, pierreP, x, HR + HC + HE + .4 + (HB - .3) / 2, .8, 6); B(Lg + .8, .25, .5, pierreP, 0, HR + HC + HE + .4 + HB - .2, .8);
      for (let x = -Lg / 2 + 3; x < Lg / 2; x += 7) { const v = new THREE.Mesh(new THREE.SphereGeometry(.35, 10, 8), pierreP); v.scale.y = 1.3; v.position.set(x, HR + HC + HE + HB + .7, .8); P.add(v); }
      const toit = B(Lg - 2, 4, PR - 6, zinc, 0, HR + HC + HE + 2.2, -PR / 2 - 1); toit.scale.set(1, 1, 1);
      // les drapeaux tricolores sur le toit
      const ft = tT(96, 64, (cx, w, h) => { cx.fillStyle = "#1f3f9a"; cx.fillRect(0, 0, w / 3, h); cx.fillStyle = "#f4f2ee"; cx.fillRect(w / 3, 0, w / 3, h); cx.fillStyle = "#d2232a"; cx.fillRect(2 * w / 3, 0, w / 3, h); });
      for (const sx of [-1, 1]) { C(.05, 5, sombre, sx * (Lg / 2 - 5.5), HR + HC + HE + 5.2 + 2.5, -2, 6); const d = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.2), mat({ map: ft, side: THREE.DoubleSide })); d.position.set(sx * (Lg / 2 - 5.5) + .92, HR + HC + HE + 5.2 + 4.3, -2); P.add(d); } };
    const XN = CO.x1 + 8; palais(XN, OZ - 42, 62); palais(XN, OZ + 42, 62);
    // la rue Royale : les immeubles de chaque côté, jusqu'à la Madeleine
    const facT2 = tT(256, 256, (cx, w, h) => { cx.fillStyle = "#d8c8a6"; cx.fillRect(0, 0, w, h); for (let r = 0; r < 6; r++) for (let i = 0; i < 6; i++) { const x = 10 + i * 41, y = 14 + r * 40; cx.fillStyle = "#ece4d0"; cx.fillRect(x, y, 22, 30); cx.fillStyle = "#3a4654"; cx.fillRect(x + 3, y + 3, 16, 25); } cx.fillStyle = "rgba(40,40,40,.6)"; for (let y = 52; y < h; y += 80) cx.fillRect(0, y, w, 3); });
    facT2.wrapS = facT2.wrapT = THREE.RepeatWrapping; const facM2 = mat({ map: facT2, roughness: .95 });
    for (const sz of [-1, 1]) { const g = new THREE.BoxGeometry(200, 22, 30), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 200 / 25, uv.getY(i)); const o = new THREE.Mesh(g, facM2); o.position.set(XN + 100 + 22, 11, OZ + sz * 26); G.add(o); box(200, 4, 26, zinc, XN + 122, 24, OZ + sz * 26); }
    sol(XN - 12, XN + 230, OZ - 11, OZ + 11, paveM(240, 22), .03);
    // la Madeleine : le podium et ses marches, le péristyle de colonnes corinthiennes, le fronton sculpté, le toit
    { const MX2 = XN + 245, P = new THREE.Group(); P.position.set(MX2, 0, OZ); G.add(P); const pm = mat({ color: 0xd8ccb0, roughness: .85 });
      const B2 = (w, h, d, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), pm); o.position.set(x, y, z); P.add(o); };
      B2(100, 7, 44, 40, 3.5, 0); for (let k = 0; k < 14; k++) B2(1, .5, 44 - 0, -10 - 14 * .9 + k * .9 + .45, k * .5 + .25, 0);
      B2(96, 22, 40, 42, 7 + 11, 0); for (let i = 0; i < 8; i++) { const z = -16 + i * 32 / 7, c = new THREE.Mesh(new THREE.CylinderGeometry(.95, 1.05, 19.5, 16), pm); c.position.set(-7, 7 + 9.75, z); P.add(c); }
      B2(6, 3, 42, -6, 7 + 19.5 + 1.5, 0); const sh = new THREE.Shape(); sh.moveTo(-21, 0); sh.lineTo(21, 0); sh.lineTo(0, 7); sh.closePath(); const fr = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: 100, bevelEnabled: false }), pm); fr.rotation.y = Math.PI / 2; fr.position.set(-9, 7 + 22.5, 0); P.add(fr); }
    // au sud (-x) : la balustrade de pierre au bord de la Seine, et la Seine au-delà
    { const bal = mat({ color: 0xd0c4a8, roughness: .9 }); box(2, 1.2, CO.z1 - CO.z0, bal, CO.x0 - 2, .6, (CO.z0 + CO.z1) / 2); const eauS = mat({ color: 0x3a5a62, roughness: .15, metalness: .3 }); sol(CO.x0 - 60, CO.x0 - 4, Z0 - 300, Z0 + 400, eauS, -2); }
    // à l'est : la grille dorée des Tuileries, et ses arbres
    { const tr = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), mat({ color: 0x5a5a48, roughness: .95, flatShading: true }), 120), m4 = new THREE.Matrix4(); let n = 0; for (let x = -160; x <= 160 && n < 120; x += 9) for (const z of [CO.z1 + 8, CO.z1 + 20]) { m4.compose(new THREE.Vector3(x, 8, z), new THREE.Quaternion(), new THREE.Vector3(4.5, 5, 4.5)); tr.setMatrixAt(n++, m4); } tr.count = n; G.add(tr);
      box(320, 2.6, .4, mat({ color: 0x1e1e1e, metalness: .5 }), 0, 1.3, CO.z1 + 1); for (const sx of [-1, 1]) { box(2.4, 6, 2.4, mat({ color: 0xd0c4a8 }), sx * 9, 3, CO.z1 + 1); } } }
  /* ---------- (10.374) Noël sur les Champs-Élysées : les platanes nus (comme ceux de Notre-Dame, l'hiver), leurs branches et leurs rameaux couverts de milliers de petites lumières ;
     d'un arbre à l'autre, les guirlandes qui pendent ; au-dessus de l'avenue, de loin en loin, les grands nœuds dorés ---------- */
  const glowT = tT(64, 64, (c, w, h) => { const g = c.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.22, "rgba(255,255,255,.85)"); g.addColorStop(.5, "rgba(255,255,255,.22)"); g.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = g; c.fillRect(0, 0, w, h); });
  const points = (pos, col, taille, halo) => { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
    const Q = new THREE.Group(); for (const [s, op] of halo ? [[taille, 1], [taille * 3.2, .3]] : [[taille, 1]]) { const p = new THREE.Points(g, new THREE.PointsMaterial({ map: glowT, size: s, vertexColors: true, transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
      p.frustumCulled = false; p.userData.perso = true; Q.add(p); } Q.userData.perso = true; Q.userData.dyn = true; return Q; };
  const HV = [], ET = [], OBSH = [];   // (10.377) ce qui n'existe que l'hiver (Noël) ; ce qui n'existe que l'été (le feuillage) ; les obstacles d'hiver
  const METROS = [[24, Z0 - 16], [-24, Z0 - 16], [24, ZA + RE + 16], [-24, ZA + RE + 16]], prèsMetro = (x, z, dx, dz) => METROS.some(([a, b]) => Math.abs(x - a) < dx && Math.abs(z - b) < dz);
  const PLAT = []; { const tronc = mat({ map: tT(128, 256, (c, w, h) => { c.fillStyle = "#a89a80"; c.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { c.fillStyle = ["#c8bc9c", "#8a8a6a", "#e2dac0", "#7a7058", "#b0a888"][(al() * 5) | 0]; c.beginPath(); c.ellipse(al() * w, al() * h, 6 + al() * 18, 8 + al() * 26, al() * 3, 0, 7); c.fill(); } }, 1, 2), roughness: .9 });
    const PAS = PEU ? 16 : 12; for (const x of [-17.5, -30.5, 17.5, 30.5]) for (let z = Z0 - 6; z > ZA + RE + 6; z -= PAS) { if (prèsMetro(x, z, 8, 5)) continue; PLAT.push({ x, z, k: .95 + ((z * 7 + x) % 3 + 3) % 3 * .05 }); }
    const TR = new THREE.InstancedMesh(new THREE.CylinderGeometry(.2, .34, 5.2, 8), tronc, PLAT.length), PI = new THREE.InstancedMesh(new THREE.CylinderGeometry(.3, .45, .5, 8), tronc, PLAT.length), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), s3 = new THREE.Vector3();
    const seg = [], lp = [], lc = [], OR = [[1, .86, .6], [1, .92, .74], [1, .8, .52], [1, .97, .88]], push = (x, y, z) => { lp.push(x, y, z); const c = OR[(al() * 4) | 0]; lc.push(c[0], c[1], c[2]); };
    const ligne = (a, b, pas) => { const d = a.distanceTo(b), n = Math.max(2, Math.round(d / pas)); for (let i = 0; i <= n; i++) { const p = a.clone().lerp(b, i / n); push(p.x + (al() - .5) * .08, p.y + (al() - .5) * .08, p.z + (al() - .5) * .08); } };
    PLAT.forEach((P, i) => { const { x, z, k } = P; m4.compose(new THREE.Vector3(x, 2.6 * k, z), q.identity(), s3.set(k, k, k)); TR.setMatrixAt(i, m4); m4.compose(new THREE.Vector3(x, .25 * k, z), q.identity(), s3.set(k, k, k)); PI.setMatrixAt(i, m4);
      for (let t = 0, n = PEU ? 22 : 40; t < n; t++) { const u = t / n, an = u * Math.PI * 2 * 4, r = (.36 - u * .14) * k; push(x + Math.cos(an) * r, .8 + u * 4.4 * k, z + Math.sin(an) * r); }   // (la guirlande enroulée autour du tronc)
      const base = new THREE.Vector3(x, 5.1 * k, z); for (let b = 0; b < 4; b++) { const an = b / 4 * Math.PI * 2 + al(), l = (2.6 + al() * 1.2) * k, inc = .55 + al() * .25, bt = new THREE.Vector3(x + Math.cos(an) * Math.sin(inc) * l, 5.1 * k + Math.cos(inc) * l, z + Math.sin(an) * Math.sin(inc) * l);
        seg.push([base, bt, .13 * k]); ligne(base, bt, .24); const dir = bt.clone().sub(base).normalize();
        for (let j = 0; j < (PEU ? 2 : 3); j++) { const d2 = dir.clone().add(new THREE.Vector3((al() - .5) * 1.4, .35 + al() * .5, (al() - .5) * 1.4)).normalize(), b2 = bt.clone().addScaledVector(d2, (1.3 + al() * 1.1) * k); seg.push([bt, b2, .05 * k]); ligne(bt, b2, .24);
          if (!PEU) { const d3 = d2.clone().add(new THREE.Vector3((al() - .5) * 1.2, .3 + al() * .4, (al() - .5) * 1.2)).normalize(), b3 = b2.clone().addScaledVector(d3, (.7 + al() * .6) * k); seg.push([b2, b3, .028 * k]); ligne(b2, b3, .26); } } }
      OBS.push([x - .45, x + .45, z - .45, z + .45]); });
    G.add(TR, PI); const cg = new THREE.CylinderGeometry(.6, 1, 1, 5); cg.translate(0, .5, 0); const IM = new THREE.InstancedMesh(cg, mat({ color: 0x9a907a, roughness: .95 }), seg.length);
    seg.forEach(([a, b, r], i) => { const d = b.clone().sub(a), l = d.length(); q.setFromUnitVectors(up, d.normalize()); m4.compose(a, q, s3.set(r, l, r)); IM.setMatrixAt(i, m4); }); G.add(IM);
    // (10.375, d'après les photos des Champs en décembre) chaque arbre tout habillé de lumière : des rideaux de petites ampoules champagne qui épousent la silhouette du houppier, du haut jusqu'aux basses branches
    for (const P of PLAT) { const { x, z, k } = P, NS = PEU ? 12 : 22, st = PEU ? .42 : .26, y0 = 4.4 * k, H = 6.6 * k;
      for (let s = 0; s < NS; s++) { const an = (s + al() * .6) / NS * Math.PI * 2; for (let y = y0 + al() * st; y < y0 + H; y += st) { const u = (y - y0) / H, r = 2.75 * k * Math.pow(Math.sin(Math.PI * (.1 + .82 * u)), .55) + (al() - .5) * .2;
          push(x + Math.cos(an + (al() - .5) * .08) * r, y, z + Math.sin(an + (al() - .5) * .08) * r); } } }
    const LUM = points(lp, lc, PEU ? .3 : .26, true); G.add(LUM); L.lumArbres = LUM; HV.push(LUM);
    { const NB = PEU ? 4 : 7, FG = new THREE.IcosahedronGeometry(1, 2), FM = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .95 }), FO = new THREE.InstancedMesh(FG, FM, PLAT.length * NB), cF = new THREE.Color(), e3 = new THREE.Euler();   // (10.377) l'été : les platanes en feuilles, un houppier vert en boules
      PLAT.forEach((P, i) => { const { x, z, k } = P; for (let b = 0; b < NB; b++) { const an = b / NB * 6.283 + i, rr = b === 0 ? 0 : 1.7 * k, y = (b === 0 ? 8.4 : 6.6 + (b % 3) * .9) * k, sc = (b === 0 ? 2.6 : 2.1 + al() * .5) * k;
        m4.compose(new THREE.Vector3(x + Math.cos(an) * rr, y, z + Math.sin(an) * rr), q.setFromEuler(e3.set(al() * 3, al() * 3, 0)), s3.set(sc, sc * .82, sc)); FO.setMatrixAt(i * NB + b, m4); cF.setHSL(.24 + al() * .06, .42 + al() * .15, .24 + al() * .09); FO.setColorAt(i * NB + b, cF); } });
      FO.instanceColor.needsUpdate = true; FO.castShadow = true; G.add(FO); ET.push(FO); }
    AMB.push((tm) => { const h = LUM.children[1]; if (h) h.material.opacity = (L.nuit ? .34 : .16) + Math.sin(tm / 700) * .05; const c = LUM.children[0]; if (c) c.material.opacity = L.nuit ? 1 : .8; }); }
  // les grands nœuds dorés, tendus au-dessus de l'avenue, d'une rangée d'arbres à l'autre ; leurs guirlandes en éventail
  { const OR3 = [1, .8, .42], courbe = (pts, ferme) => new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(p[0], p[1], p[2] || 0)), !!ferme, "centripetal");
    const semer = (cu, pas, P, C, col, jit = 0) => { const n = Math.max(2, Math.round(cu.getLength() / pas)); for (let i = 0; i <= n; i++) { const p = cu.getPoint(i / n); P.push(p.x + (al() - .5) * jit, p.y + (al() - .5) * jit, p.z + (al() - .5) * jit); C.push(col[0], col[1], col[2]); } };
    const chaine = (a, b, sag) => new THREE.QuadraticBezierCurve3(new THREE.Vector3(...a), new THREE.Vector3((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - sag * 2, (a[2] + b[2]) / 2), new THREE.Vector3(...b));
    const cableM = mat({ color: 0x1a1a1a, roughness: .6 }), orLum = new THREE.MeshStandardMaterial({ color: 0xffd98a, emissive: 0xffb84a, emissiveIntensity: 1.1, metalness: .5, roughness: .35, toneMapped: false });
    const PAS = PEU ? 1.6 : 1;
    const noeud = (cx, cy, cz, lx, e) => { const Q = new THREE.Group(); Q.position.set(cx, cy, cz); G.add(Q); HV.push(Q); Q.userData.dyn = true; const P = [], C = [];
      const boucle = [[0, 0], [-.55, .5], [-1.35, .98], [-1.95, .78], [-2.08, .08], [-1.55, -.36], [-.72, -.22]], queue = [[-.12, -.18], [-.5, -.85], [-.38, -1.55], [-.82, -2.25], [-.62, -2.7]];
      for (const sg of [-1, 1]) { for (const k of [1, .8]) { const cu = courbe(boucle.map(([x, y]) => [-sg * x * e * k, y * e * k, (1 - k) * .3]), true); Q.add(new THREE.Mesh(new THREE.TubeGeometry(cu, 60, .07 * e, 8, true), orLum)); semer(cu, .065 * PAS, P, C, OR3, .05); }
        for (const dx of [0, .32]) { const cu = courbe(queue.map(([x, y]) => [-sg * (x - dx * (1 + y * .15)) * e, y * e, 0])); Q.add(new THREE.Mesh(new THREE.TubeGeometry(cu, 40, .06 * e, 8), orLum)); semer(cu, .065 * PAS, P, C, OR3, .05); } }
      { const nk = new THREE.Mesh(new THREE.TorusGeometry(.26 * e, .13 * e, 12, 28), orLum); nk.scale.set(1, .8, .7); Q.add(nk); }
      for (const sg of [-1, 1]) { const cu0 = chaine([0, .2, 0], [sg * lx, 1.4, 0], .5); Q.add(new THREE.Mesh(new THREE.TubeGeometry(cu0, 24, .018, 4), cableM)); for (let j = 0; j < 7; j++) { const yf = -1.6 + j * .62, cu = chaine([sg * 1.6 * e, .2 - j * .06, 0], [sg * lx, 1.2 + yf * .55 + 1.2, (j - 3) * .35], .55 + j * .18); semer(cu, .11 * PAS, P, C, j % 3 === 1 ? [1, .9, .62] : OR3, .03); } }
      Q.add(points(P, C, PEU ? .22 : .17, true)); };
    for (let z = Z0 - 28; z > ZA + RE + 30; z -= PEU ? 110 : 76) noeud(0, 9.6, z, XF - 2, 1.9); }   // (10.376 : les grands nœuds dorés reviennent, leurs guirlandes jusqu'aux façades)   // (10.375 : plus de nœuds au-dessus de l'avenue — sur les Champs, ce sont les arbres qui brillent)
  const oM = OBS.length;
  /* ---------- (10.376) le marché de Noël des Champs-Élysées, en bas de l'avenue : les chalets de bois sur les deux trottoirs, leurs enseignes, leurs étals éclairés, les guirlandes ;
     le grand panneau « Marché de Noël — Champs-Élysées » ; le grand sapin doré de la Ville de Paris dans son bac d'or ; des nœuds de velours rouge aux façades ---------- */
  { const GM = new THREE.Group(); G.add(GM); HV.push(GM); const boisT = tT(256, 256, (c, w, h) => { c.fillStyle = "#8a5a32"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) { c.fillStyle = "rgba(40,22,10,.55)"; c.fillRect(0, y, w, 3); c.fillStyle = "rgba(255,220,170,.12)"; c.fillRect(0, y + 4, w, 6); } for (let i = 0; i < 300; i++) { c.fillStyle = `rgba(60,30,12,${al() * .18})`; c.fillRect(al() * w, al() * h, 20 + al() * 40, 1); } });
    const bois = mat({ map: boisT }), boisF = mat({ color: 0x5a3820 }), toitM = mat({ color: 0x4a2a1a, roughness: .9 }), neigeM = mat({ color: 0xf6f8f8, roughness: .9 });
    const PROD = [["VIN CHAUD", "#7a1020"], ["CRÊPES", "#1e4a2a"], ["MARRONS CHAUDS", "#5a2a10"], ["PAIN D'ÉPICES", "#7a4a10"], ["CHOCOLAT CHAUD", "#3a1a0a"], ["SANTONS", "#1e3a6a"], ["BOULES DE NOËL", "#7a1020"], ["NOUGAT", "#1e4a2a"], ["CHURROS", "#6a3a10"], ["JOUETS EN BOIS", "#1e3a6a"]];
    const etalT = (k) => tT(256, 128, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#ffe6b0"); g.addColorStop(1, "#c88a48"); c.fillStyle = g; c.fillRect(0, 0, w, h);
      for (let r = 0; r < 3; r++) { c.fillStyle = "#6a4020"; c.fillRect(0, 34 + r * 36, w, 4); for (let i = 0; i < 14; i++) { c.fillStyle = ["#c8202a", "#e8c040", "#2a7a3a", "#f2f0ea", "#8a4a20", "#3a5aa8"][(i + r + k) % 6]; const x = 8 + i * 18; if ((i + k) % 3) { c.beginPath(); c.arc(x + 6, 26 + r * 36, 6, 0, 7); c.fill(); } else c.fillRect(x, 16 + r * 36, 12, 18); } } });
    const ensT = (t, col) => tT(512, 112, (c, w, h) => { c.fillStyle = "#2a160a"; c.fillRect(0, 0, w, h); c.fillStyle = col; c.fillRect(8, 8, w - 16, h - 16); c.strokeStyle = "#e8c060"; c.lineWidth = 4; c.strokeRect(14, 14, w - 28, h - 28); c.fillStyle = "#f8ecd0"; c.textAlign = "center"; c.textBaseline = "middle"; c.font = `bold ${t.length > 12 ? 40 : 50}px Georgia`; c.fillText(t, w / 2, h / 2 + 2); });
    const lp = [], lc = [], pu = (x, y, z, c) => { lp.push(x, y, z); lc.push(c[0], c[1], c[2]); }, CH = [];
    // le grand panneau, en arc au-dessus du trottoir, à l'entrée du marché
    { const pt = tT(1024, 256, (c, w, h) => { c.fillStyle = "#3a1e0c"; c.fillRect(0, 0, w, h); c.fillStyle = "#5a3418"; c.fillRect(12, 12, w - 24, h - 24); c.strokeStyle = "#e8c060"; c.lineWidth = 6; c.strokeRect(24, 24, w - 48, h - 48);
        c.fillStyle = "#fff4dc"; c.textAlign = "center"; c.font = "italic bold 92px Georgia"; c.fillText("Marché de Noël", w / 2, 122); c.font = "italic 56px Georgia"; c.fillText("Champs-Élysées", w / 2, 200); c.fillStyle = "#e8c060"; for (const x of [80, w - 80]) { c.font = "64px serif"; c.fillText("★", x, 150); } });
      const pm = mat({ map: pt, emissive: 0xffffff, emissiveMap: pt, emissiveIntensity: .2 }); NUIT.push([pm, .2, .8]);
      for (const s of [-1, 1]) { const z = Z0 + 16, X = s * 19, g = new THREE.Group(); g.position.set(X, .05, z); g.rotation.y = Math.PI / 2; GM.add(g); for (const sx of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(.22, 4.4, .22), boisF); p.position.set(sx * 4.6, 2.2, 0); g.add(p); }
        for (const rz of [0, Math.PI]) { const b = new THREE.Mesh(new THREE.PlaneGeometry(8.4, 2.1), pm); b.position.set(0, 4.3, rz ? -.06 : .06); b.rotation.y = rz; g.add(b); } const bb = new THREE.Mesh(new THREE.BoxGeometry(8.6, 2.3, .1), boisF); bb.position.y = 4.3; g.add(bb);
        for (let i = 0; i <= 60; i++) { const u = i / 60; pu(X + .1, 5.4 + Math.sin(u * Math.PI) * .25, z - 4.3 + 8.6 * u, [1, .86, .55]); }
        for (const sx of [-1, 1]) OBS.push([X - .2, X + .2, z + sx * 4.6 - .2, z + sx * 4.6 + .2]); } }

    // le grand sapin doré de la Ville de Paris, dans son grand bac d'or
    { const X = -24, Z = Z0 - 168, H = 12.5, R = 3.5, g = new THREE.Group(); g.position.set(X, TROT, Z); GM.add(g); V.grandSapin = [X, Z];
      const bacT = tT(1024, 128, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#e8c870"); gr.addColorStop(.5, "#c89a40"); gr.addColorStop(1, "#a07a28"); c.fillStyle = gr; c.fillRect(0, 0, w, h); c.fillStyle = "#fff6dc"; c.textAlign = "center"; c.font = "bold 34px Georgia"; for (const x of [128, 640]) { c.fillText("PARIS", x, 78); c.font = "16px Georgia"; c.fillText("VILLE DE", x, 44); c.font = "bold 34px Georgia"; } });
      const bac = new THREE.Mesh(new THREE.CylinderGeometry(R - .3, R - .3, 1.4, 48), new THREE.MeshStandardMaterial({ map: bacT, metalness: .6, roughness: .3 })); bac.position.y = .7; g.add(bac); const ter = new THREE.Mesh(new THREE.CylinderGeometry(R - .4, R - .4, .1, 32), mat({ color: 0x2a1e14 })); ter.position.y = 1.4; g.add(ter);
      const tr = new THREE.Mesh(new THREE.CylinderGeometry(.15, .25, 2, 8), mat({ color: 0x4a3222 })); tr.position.y = 2; g.add(tr); const vs = [0x173a26, 0x1c4430, 0x13331f].map(c => mat({ color: c, roughness: 1 }));
      for (let t = 0; t < 9; t++) { const u = t / 9, rr = R * (1 - u * .86), hh = H * .2, c = new THREE.Mesh(new THREE.ConeGeometry(rr, hh, 16), vs[t % 3]); c.position.y = 2.2 + u * H * .82 + hh / 2; c.rotation.y = t * .4; g.add(c); }
      const NL = PEU ? 700 : 1600; for (let i = 0; i < NL; i++) { const u = 1 - Math.sqrt(1 - al() * .97), y = 2.3 + u * H * .98, rr = R * (1 - (y - 2.2) / (H * 1.02)) + .08, a = al() * 6.3; pu(X + Math.cos(a) * rr, TROT + y, Z + Math.sin(a) * rr, al() < .25 ? [1, .97, .86] : [1, .8, .42]); }
      const bo = new THREE.InstancedMesh(new THREE.SphereGeometry(.16, 10, 8), new THREE.MeshStandardMaterial({ color: 0xe8c060, metalness: .8, roughness: .2 }), 80), m4 = new THREE.Matrix4(); for (let i = 0; i < 80; i++) { const u = al() * .9, y = 2.5 + u * H * .85, rr = R * (1 - (y - 2.2) / (H * 1.02)) + .02, a = al() * 6.3; m4.makeTranslation(Math.cos(a) * rr, y, Math.sin(a) * rr); bo.setMatrixAt(i, m4); } g.add(bo);
      const em = new THREE.MeshStandardMaterial({ color: 0xfff4d0, emissive: 0xffd870, emissiveIntensity: 1.6, metalness: .4, roughness: .25, toneMapped: false }), sh = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? .3 : .75; sh[i ? "lineTo" : "moveTo"](Math.cos(a) * r, Math.sin(a) * r); } sh.closePath();
      const st = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: .15, bevelEnabled: false }), em); st.position.set(0, 2.2 + H * .82 + H * .2 + .5, -.07); g.add(st); st.userData.dyn = true; AMB.push((tm) => { st.rotation.y = tm / 1600; });
      OBS.push([X - R - .2, X + R + .2, Z - R - .2, Z + R + .2, "rond", X, Z, R + .1]); }

    // des nœuds de velours rouge aux façades, au-dessus des boutiques
    { const vel = mat({ color: 0xb0101c, roughness: .75 }), tg = new THREE.TorusGeometry(.42, .14, 8, 16), bg = new THREE.BoxGeometry(.24, 1.1, .08), kg = new THREE.SphereGeometry(.2, 10, 8);
      let i = 0; for (let z = Z0 - 20; z > ZA + RE + 20; z -= 23) { const s = i++ % 2 ? 1 : -1, g = new THREE.Group(); g.position.set(s * (XF - .35), TROT + 5.35, z); g.rotation.y = -s * Math.PI / 2; GM.add(g);
        for (const sx of [-1, 1]) { const l = new THREE.Mesh(tg, vel); l.scale.set(1.1, .7, .6); l.position.set(sx * .46, .1, 0); l.rotation.z = sx * .25; g.add(l); const t = new THREE.Mesh(bg, vel); t.position.set(sx * .22, -.6, 0); t.rotation.z = sx * .3; g.add(t); }
        g.add(new THREE.Mesh(kg, vel)); } }
    GM.add(points(lp, lc, PEU ? .18 : .15, true)); }

  // ——— (10.372) le marché de Noël du parvis : des chalets de bois (vin chaud, chocolat chaud, crêpes, pain d'épices, marrons, sucreries…), un vendeur ou une vendeuse dans chacun ———
    { const RNG = al, V3 = THREE.Vector3, HIVER = HV; const uvS = (g, w, h, d, s = 1) => { const uv = g.attributes.uv, dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]]; for (let f = 0; f < 6; f++) for (let v = 0; v < 4; v++) { const i = f * 4 + v; uv.setXY(i, uv.getX(i) * dims[f][0] / s, uv.getY(i) * dims[f][1] / s); } uv.needsUpdate = true; return g; };
      // le bois : des madriers horizontaux, chacun bombé (clair au milieu, sombre aux joints), le fil du bois, quelques nœuds
      const boisT = (base, fonce) => tT(256, 256, (c, w, h) => { const n = 8, ph = h / n; for (let i = 0; i < n; i++) { const y = i * ph, g = c.createLinearGradient(0, y, 0, y + ph); g.addColorStop(0, fonce); g.addColorStop(.18, base); g.addColorStop(.55, base); g.addColorStop(.9, fonce); g.addColorStop(1, "#2a1608"); c.fillStyle = g; c.fillRect(0, y, w, ph);
          c.strokeStyle = "rgba(60,30,10,.18)"; c.lineWidth = 1; for (let k = 0; k < 5; k++) { const yy = y + 4 + RNG() * (ph - 8); c.beginPath(); c.moveTo(0, yy); for (let x = 0; x <= w; x += 32) c.lineTo(x, yy + Math.sin(x * .05 + k) * 1.4); c.stroke(); }
          if (RNG() < .6) { const nx = RNG() * w, ny = y + ph * (.3 + RNG() * .4); c.fillStyle = "rgba(70,35,12,.55)"; c.beginPath(); c.ellipse(nx, ny, 5, 2.5, 0, 0, 7); c.fill(); } } }, 1, 1);
      const bT = boisT("#d29a5c", "#8a5426"), bT2 = boisT("#c48848", "#7a4a1e"); bT.wrapS = bT.wrapT = bT2.wrapS = bT2.wrapT = THREE.RepeatWrapping;
      const boisM = new THREE.MeshStandardMaterial({ map: bT, roughness: .85 }), boisI = new THREE.MeshStandardMaterial({ map: bT2, roughness: .9, color: 0xf0d0a8, emissive: 0x4a2a10, emissiveMap: bT2, emissiveIntensity: .9 }), boisF = mat({ color: 0x6a3e1c, roughness: .8 });
      const neigeM = mat({ color: 0xf4f8ff, roughness: .95 }), toitM = mat({ color: 0x5a3418, roughness: .9 }), sapM = mat({ color: 0x1f4a2a, roughness: 1 }), rougeM = mat({ color: 0xb0141e, roughness: .55 }), nappe = mat({ color: 0x8a1018, roughness: .9 });
      const lumM = new THREE.MeshBasicMaterial({ color: 0xffd9a0, toneMapped: false }), fondM = new THREE.MeshBasicMaterial({ color: 0x6a4224 });
      // les enseignes peintes, en lettres crème sur bois sombre
      const enseigne = (txt) => tT(512, 128, (c, w, h) => { c.fillStyle = "#3a1e0c"; c.fillRect(0, 0, w, h); c.strokeStyle = "#e8c070"; c.lineWidth = 5; c.strokeRect(8, 8, w - 16, h - 16); c.fillStyle = "#fbecc8"; c.textAlign = "center"; c.textBaseline = "middle"; c.font = `italic bold 62px Georgia, "Times New Roman", serif`; c.fillText(txt, w / 2, h / 2 + 3); });
      // l'ardoise des prix, écrite à la craie, selon ce que vend le chalet
      const PRIX = { vin: ["Vin chaud rouge|4 €", "Vin chaud blanc|4 €", "Grand verre|6 €", "Jus de pomme chaud|3 €", "Consigne du gobelet|1 €"], choco: ["Chocolat chaud|3,50 €", "+ chantilly|1 €", "Café|2 €", "Thé de Noël|3 €", "Lait d'amande|3,50 €"],
        crepe: ["Crêpe au sucre|3 €", "Crêpe Nutella|4 €", "Crêpe châtaigne|4,50 €", "Gaufre|4 €", "Gaufre chantilly|5 €"], epice: ["Pain d'épices|5 €", "Au miel, la tranche|2 €", "Petits cœurs|2 €", "Bredele, 100 g|4 €", "Le coffret|12 €"],
        marron: ["Petit cornet|4 €", "Grand cornet|6 €", "Châtaignes, 500 g|7 €", "Marrons glacés|8 €"], bonbon: ["Sucre d'orge|2 €", "Pomme d'amour|3 €", "Guimauves|3 €", "Nougat, 100 g|4 €", "Calissons|5 €"] }, ARD = {};
      const ardoise = (typ) => ARD[typ] || (ARD[typ] = tT(256, 340, (c, w, h) => { c.fillStyle = "#1e2420"; c.fillRect(0, 0, w, h); c.fillStyle = "rgba(255,255,255,.05)"; for (let i = 0; i < 60; i++) c.fillRect(RNG() * w, RNG() * h, 30 + RNG() * 50, 2);
        c.strokeStyle = "#7a5a32"; c.lineWidth = 12; c.strokeRect(6, 6, w - 12, h - 12); c.fillStyle = "#f4f2ea"; c.textBaseline = "middle"; c.textAlign = "center"; c.font = `italic bold 34px "Segoe Print", "Comic Sans MS", "Chalkboard SE", cursive`; c.fillText("Tarifs", w / 2, 42);
        c.strokeStyle = "rgba(244,242,234,.7)"; c.lineWidth = 2; c.beginPath(); c.moveTo(60, 64); c.lineTo(w - 60, 64); c.stroke(); const L5 = PRIX[typ] || PRIX.bonbon;
        L5.forEach((l, i) => { const [a, b] = l.split("|"), y = 98 + i * 50; let fs = 22; const F = (g) => `${g}${fs}px "Segoe Print", "Comic Sans MS", "Chalkboard SE", cursive`; for (;;) { c.font = F(""); const la = c.measureText(a).width; c.font = F("bold "); if (la + c.measureText(b).width < w - 60 || fs < 14) break; fs--; }
          c.textAlign = "left"; c.font = F(""); c.fillStyle = "#f4f2ea"; c.fillText(a, 22, y); c.textAlign = "right"; c.fillStyle = "#ffd88a"; c.font = F("bold "); c.fillText(b, w - 22, y); }); }));
      const TYPES = [["Vin chaud", "vin"], ["Chocolat chaud", "choco"], ["Crêpes & gaufres", "crepe"], ["Pain d'épices", "epice"], ["Marrons chauds", "marron"], ["Sucreries", "bonbon"], ["Vin chaud", "vin"], ["Nougats & guimauves", "bonbon"]];
      const VEND = [{ taille: 1.62, peau: "#f0c8a8", ch: "#a8522a", haut: "#7a1a20", bas: "#2a2a3a", coif: "long", robe: false, pantalon: true }, { taille: 1.78, peau: "#d8a888", ch: "#2a1a12", haut: "#2a4a3a", bas: "#2a2a30", coif: "court", pantalon: true },
        { taille: 1.66, peau: "#8d5a3b", ch: "#1d1410", haut: "#c8a050", bas: "#3a2a20", coif: "queue", pantalon: true }, { taille: 1.74, peau: "#f2cfb0", ch: "#8a8a8a", haut: "#5a2a1a", bas: "#2a2a30", coif: "court", pantalon: true }];
      const W = 3.0, D = 2.3, H = 2.25, HR = 3.15, E = .09, CMP = 1.05;   // (largeur, profondeur, hauteur des murs, du faîte ; épaisseur ; le comptoir)
      const CHS = [], OBS2 = [];
      const chalet = (cx, cz, ry, k) => { const [nom, typ] = TYPES[k % TYPES.length], G = new THREE.Group(); G.position.set(cx, 0, cz); G.rotation.y = ry; scene.add(G); HIVER.push(G); CHS.push(G); const LP = [], LC = [];
        const B = (w, h, d, m, x, y, z, s = 1) => { const o = new THREE.Mesh(uvS(new THREE.BoxGeometry(w, h, d), w, h, d, s), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; G.add(o); return o; };
        B(W + .1, .16, D + .1, boisF, 0, .08, 0);   // (le plancher, sur ses cales)
        B(W, H, E, boisM, 0, .16 + H / 2, -D / 2 + E / 2, 2);   // (le mur du fond)
        // les murs de côté, avec leur pignon : une forme extrudée (le profil de la maison) — le toit à deux pentes est perpendiculaire à la façade
        for (const sg of [-1, 1]) B(E, H, D, boisM, sg * (W / 2 - E / 2), .16 + H / 2, 0, 2);
        { const sh = new THREE.Shape(); sh.moveTo(-W / 2, 0); sh.lineTo(W / 2, 0); sh.lineTo(0, HR - H); sh.closePath(); for (const z of [-D / 2 + E / 2, D / 2 - E / 2]) { const gg = new THREE.ExtrudeGeometry(sh, { depth: E, bevelEnabled: false }); gg.translate(0, 0, -E / 2); const uv = gg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / 2, uv.getY(i) / 2); const o = new THREE.Mesh(gg, boisM); o.position.set(0, .16 + H, z); o.castShadow = true; G.add(o); } }
        // la façade : le bas du comptoir (en madriers), la planche du comptoir qui avance, les deux montants ; le haut est ouvert
        B(W, CMP - .16, E, boisM, 0, .16 + (CMP - .16) / 2, D / 2 - E / 2, 2); B(W + .1, .07, .55, boisF, 0, CMP + .035, D / 2 + .12);
        for (const sg of [-1, 1]) B(.16, H, .16, boisF, sg * (W / 2 - .08), .16 + H / 2, D / 2 - .08);
        B(W, .22, .16, boisF, 0, .16 + H - .11, D / 2 - .08);   // (le linteau)
        // le volet relevé, qui fait auvent au-dessus du comptoir
        { const v = B(W - .1, .06, 1.0, boisM, 0, 0, 0, 2); v.position.set(0, .16 + H + .02 - Math.sin(.42) * .5, D / 2 + Math.cos(.42) * .5); v.rotation.x = .42; for (const sg of [-1, 1]) { const t = B(.03, .03, 1.05, boisF, sg * (W / 2 - .2), .16 + H - .45, D / 2 + .42); t.rotation.x = -.62; } }
        // le toit : deux pans qui débordent, couverts d'une épaisse couche de neige, et la neige qui déborde aux rives
        { const pente = Math.atan2(HR - H, W / 2), lp = Math.hypot(W / 2, HR - H) + .45; for (const sg of [-1, 1]) { const p = new THREE.Group(); p.position.set(0, .16 + HR + .02, 0); p.rotation.z = -sg * pente; G.add(p);
            const t = new THREE.Mesh(new THREE.BoxGeometry(lp, .08, D + .8), toitM); t.position.set(sg * lp / 2, 0, .1); t.castShadow = true; p.add(t); const n = new THREE.Mesh(new THREE.BoxGeometry(lp - .05, .16, D + .76), neigeM); n.position.set(sg * lp / 2, .11, .1); p.add(n);
            const bo = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, D + .76, 8), neigeM); bo.rotation.x = Math.PI / 2; bo.position.set(sg * (lp - .04), .1, .1); bo.scale.y = 1; p.add(bo); }
          const fa = new THREE.Mesh(new THREE.CylinderGeometry(.17, .17, D + .8, 8), neigeM); fa.rotation.x = Math.PI / 2; fa.position.set(0, .16 + HR + .12, .1); G.add(fa); }
        // l'intérieur : la lumière chaude des ampoules, les étagères du fond garnies, le plan de travail
        B(W - 2 * E, .04, D - 2 * E, boisI, 0, .19, 0); B(W - 2 * E, H - .1, .02, boisI, 0, .16 + H / 2, -D / 2 + E + .01, 1.5);
        const it = new THREE.Mesh(new THREE.PlaneGeometry(W - .3, HR - H - .05), boisI); it.position.set(0, .16 + H + (HR - H) / 2 - .1, -D / 2 + E + .03); G.add(it);
        B(W - .3, .9, .5, boisI, 0, .61, -D / 2 + .38);   // (le plan de travail, contre le fond)
        for (const y of [1.45, 1.85]) B(W - .4, .04, .26, boisF, 0, y, -D / 2 + E + .14);
        const pl = new THREE.PointLight(0xffb060, PEU ? 0 : 4.5, 4.2, 1.6); pl.position.set(0, 2.0, .1); void pl;
        // la marchandise, selon le chalet
        const objets = new THREE.Group(); G.add(objets); const coul = typ === "vin" ? [0x7a1020, 0xa01828, 0x501018] : typ === "choco" ? [0x5a2e14, 0xe8d8c0, 0xb02020] : typ === "bonbon" ? [0xe83a7a, 0x3ab0e8, 0xf0d020, 0x50c050, 0xffffff] : typ === "epice" ? [0xb06a28, 0x8a4a18, 0xd0a050] : typ === "crepe" ? [0xe0b060, 0xf0d090, 0x7a3a14] : [0x6a3a1a, 0x8a5020, 0x3a2010];
        for (const y of [1.47, 1.87]) for (let i = 0; i < 11; i++) { const x = -W / 2 + .4 + i * (W - .8) / 10, c = coul[(i + (y > 1.6 ? 1 : 0)) % coul.length];
          const o = typ === "vin" ? new THREE.Mesh(new THREE.CylinderGeometry(.035, .04, .3, 8), mat({ color: c, roughness: .25, metalness: .1 })) : typ === "bonbon" ? new THREE.Mesh(new THREE.CylinderGeometry(.06, .06, .16, 10), new THREE.MeshStandardMaterial({ color: c, roughness: .2, transparent: true, opacity: .85 })) : new THREE.Mesh(new THREE.BoxGeometry(.14, .12 + (i % 3) * .04, .1), mat({ color: c, roughness: .7 }));
          o.geometry.computeBoundingBox(); o.position.set(x, y + .02 - o.geometry.boundingBox.min.y, -D / 2 + E + .14); objets.add(o); }
        // sur le comptoir : selon le chalet, la marmite de vin chaud qui fume, les tasses, les pains d'épices, les cornets de marrons, les bocaux de bonbons
        const yc = CMP + .07;
        if (typ === "vin" || typ === "choco") { const ma = new THREE.Mesh(new THREE.CylinderGeometry(.24, .2, .32, 18), mat({ color: 0x9a9aa2, metalness: .8, roughness: .3 })); ma.position.set(-1.05, yc + .16, D / 2 - .05); G.add(ma); const li = new THREE.Mesh(new THREE.CircleGeometry(.22, 18), mat({ color: typ === "vin" ? 0x5a0a14 : 0x4a2410, roughness: .2 })); li.rotation.x = -Math.PI / 2; li.position.set(-1.05, yc + .3, D / 2 - .05); G.add(li); G.userData.fumee = new V3(-1.05, yc + .34, D / 2 - .05);
          for (let i = 0; i < 6; i++) { const t = new THREE.Mesh(new THREE.CylinderGeometry(.045, .038, .1, 10), mat({ color: [0xb01818, 0xf4f0e8, 0x1a5a2a][i % 3], roughness: .4 })); t.position.set(-.2 + (i % 3) * .14, yc + .05, D / 2 + .02 + Math.floor(i / 3) * .13); G.add(t); } }
        else if (typ === "crepe") { for (const x of [-.6, .1]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.22, .22, .05, 20), mat({ color: 0x2a2a2a, metalness: .6, roughness: .4 })); p.position.set(x, yc + .03, D / 2 - .02); G.add(p); const c = new THREE.Mesh(new THREE.CylinderGeometry(.2, .2, .01, 20), mat({ color: 0xe8b060, roughness: .8 })); c.position.set(x, yc + .06, D / 2 - .02); G.add(c); } G.userData.fumee = new V3(-.6, yc + .1, D / 2 - .02); }
        else for (let i = 0; i < 4; i++) { const pa = new THREE.Mesh(new THREE.CylinderGeometry(.2, .16, .12, 14, 1, true), mat({ color: 0x9a6a32, roughness: 1, side: THREE.DoubleSide })); pa.position.set(-.9 + i * .5, yc + .06, D / 2); G.add(pa);
          for (let j = 0; j < 5; j++) { const o = typ === "bonbon" ? new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 6), mat({ color: coul[(i + j) % coul.length], roughness: .3 })) : typ === "marron" ? new THREE.Mesh(new THREE.SphereGeometry(.04, 8, 6), mat({ color: 0x4a2410, roughness: .6 })) : new THREE.Mesh(new THREE.BoxGeometry(.09, .025, .12), mat({ color: 0xa86428, roughness: .9 })); o.position.set(-.9 + i * .5 + (RNG() - .5) * .18, yc + .12 + j * .02, D / 2 + (RNG() - .5) * .16); o.rotation.set(RNG(), RNG(), RNG()); G.add(o); } }
        if (typ === "marron") { const br = new THREE.Mesh(new THREE.CylinderGeometry(.3, .24, .8, 16), mat({ color: 0x2a2a2a, metalness: .6, roughness: .5 })); br.position.set(W / 2 - .55, .2 + .4, -.15); G.add(br); const fe = new THREE.Mesh(new THREE.CircleGeometry(.27, 16), new THREE.MeshBasicMaterial({ color: 0xff5a14, toneMapped: false })); fe.rotation.x = -Math.PI / 2; fe.position.set(W / 2 - .55, 1.005, -.15); G.add(fe);   /* (10.373 : le brasero, dans le chalet ; ses braises sur le dessus) */
          for (let j = 0; j < 9; j++) { const mr = new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 6), mat({ color: 0x4a2410, roughness: .6 })); mr.position.set(W / 2 - .55 + (RNG() - .5) * .3, 1.03, -.15 + (RNG() - .5) * .3); G.add(mr); } G.userData.fumee = new V3(W / 2 - .55, 1.05, -.15); }
        // l'enseigne, au-dessus du volet, et l'ardoise des prix
        { const en = new THREE.Mesh(new THREE.BoxGeometry(1.6, .42, .04), [boisF, boisF, boisF, boisF, new THREE.MeshStandardMaterial({ map: enseigne(nom), roughness: .7, emissive: 0x332010, emissiveMap: enseigne(nom), emissiveIntensity: .8 }), boisF]); en.position.set(0, .16 + H + .58, D / 2 + .72); G.add(en);   /* (10.373 : l'enseigne pend devant la guirlande, au-dessus du volet — on la lit de l'allée) */
          for (const sg of [-1, 1]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, .5, 4), boisF); t.position.set(sg * .65, .16 + H + 1.0, D / 2 + .7); G.add(t); }
          const arT = ardoise(typ), noirA = mat({ color: 0x1a1a1a, roughness: .9 }), ar = new THREE.Mesh(new THREE.BoxGeometry(.5, .66, .03), [boisF, boisF, boisF, boisF, new THREE.MeshStandardMaterial({ map: arT, roughness: .9, emissive: 0x222222, emissiveMap: arT, emissiveIntensity: .6 }), noirA]); ar.position.set(W / 2 + .05, .36, D / 2 + .3); ar.rotation.set(-.2, -.5, 0); G.add(ar); }
        // la guirlande de sapin, avec ses nœuds rouges et ses ampoules, tout le long du bord du toit et autour du volet
        { const cu = new THREE.CatmullRomCurve3([new V3(-W / 2 - .3, .16 + H + .05, D / 2 + .55), new V3(0, .16 + HR - .05, D / 2 + .55), new V3(W / 2 + .3, .16 + H + .05, D / 2 + .55)]);
          const tb = new THREE.Mesh(new THREE.TubeGeometry(cu, 40, .1, 7), sapM); G.add(tb); for (let i = 0; i <= 26; i++) { const p = cu.getPoint(i / 26); LP.push(p.x, p.y - .06, p.z + .06); LC.push(1, .82, .5); }
          for (const t of [.2, .5, .8]) { const p = cu.getPoint(t), n = new THREE.Mesh(new THREE.TorusGeometry(.07, .03, 6, 12), rougeM); n.position.set(p.x, p.y - .1, p.z + .1); n.scale.set(1.4, 1, 1); G.add(n); }
          const cu2 = new THREE.CatmullRomCurve3([new V3(-W / 2 + .1, .16 + H - .05, D / 2 + .02), new V3(-W / 4, .16 + H - .3, D / 2 + .04), new V3(0, .16 + H - .12, D / 2 + .04), new V3(W / 4, .16 + H - .3, D / 2 + .04), new V3(W / 2 - .1, .16 + H - .05, D / 2 + .02)]);
          G.add(new THREE.Mesh(new THREE.TubeGeometry(cu2, 40, .07, 6), rougeM)); for (let i = 0; i <= 18; i++) { const p = cu2.getPoint(i / 18); LP.push(p.x, p.y - .04, p.z + .05); LC.push(1, .9, .65); } }
        // dedans, le vendeur ou la vendeuse, derrière le comptoir
        { const v = personne3D(VEND[k % VEND.length]); v.position.set(cx, .2, cz); v.rotation.y = ry; scene.add(v); HIVER.push(v); v.userData.poser("debout", 0); v.userData.anime = true; const lo = new V3(.25 * (k % 2 ? 1 : -1), 0, .15).applyAxisAngle(new V3(0, 1, 0), ry); v.position.add(lo); G.userData.vend = v; }
        // les lumières, dans le repère de la place
        G.add(points(LP, LC, PEU ? .2 : .16, true)); G.traverse(o => { o.userData.perso = true; }); OBS2.push([cx, cz, ry]); };
      // (10.376) sur les Champs : devant les boutiques, de chaque côté, le dos aux façades, le comptoir vers l'avenue
      { let k = 0; for (const s of [-1, 1]) for (const [zr, ry] of [[Z0 + 10, 0], [Z0 + 22, Math.PI]]) for (let i = 0; i < (PEU ? 4 : 6); i++) { const cx = s * (22.5 + i * 3.25), cz = zr; chalet(cx, cz, ry, k++); OBS.push([cx - W / 2 - .15, cx + W / 2 + .15, cz - D / 2 - .5, cz + D / 2 + .5]); } /* (10.377) au bout de l'avenue, sur la Concorde : de chaque côté, une allée de chalets qui se font face */ }
      // la vapeur au-dessus des marmites et du brasero, et les vendeurs qui s'affairent
      { const vap = tT(64, 64, (c, w, h) => { const g = c.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); g.addColorStop(0, "rgba(255,255,255,.5)"); g.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = g; c.fillRect(0, 0, w, h); }), vm = new THREE.SpriteMaterial({ map: vap, transparent: true, depthWrite: false });
        const VP = []; for (const G of CHS) if (G.userData.fumee) for (let i = 0; i < 4; i++) { const s = new THREE.Sprite(vm); s.userData.pasNuage = true; G.add(s); VP.push({ s, o: G.userData.fumee, p: i / 4 }); }
        AMB.push((tm) => { const vu = !!(M && M.hiver); for (const G of CHS) { G.visible = vu; G.userData.vend.visible = vu; } if (!vu) return; const t = tm / 1000; for (const V of VP) { const k = (t * .35 + V.p) % 1; V.s.position.set(V.o.x + Math.sin(t + V.p * 6) * .06 * k, V.o.y + k * .9, V.o.z); V.s.scale.setScalar(.15 + k * .45); V.s.material.opacity = 1; }
          CHS.forEach((G, i) => { const v = G.userData.vend, P = v && v.userData.parts; if (P && P.bras) { const a = Math.sin(t * 1.3 + i * 2); P.bras[0].e.rotation.set(-.5 - a * .25, 0, -.05); P.bras[0].c.rotation.set(-.6 - Math.max(0, a) * .4, 0, 0); P.bras[1].e.rotation.set(-.3 + a * .1, 0, .05); P.bras[1].c.rotation.set(-.4, 0, 0); } }); }); }
    }

  OBSH.push(...OBS.slice(oM));
  // (10.376) de petits sapins chics dans leurs caisses de Versailles, sur le trottoir
  const sapinClasse = (() => { let K = null; return (par, x, y0, z, h, push) => {   /* (10.376) le petit sapin chic : la caisse de Versailles vert sombre et ses boules dorées, le sapin étagé bien taillé, des lumières blanc chaud, une petite étoile d'or */
    if (!K) K = { caisse: new THREE.BoxGeometry(.92, .72, .92), mont: new THREE.BoxGeometry(.11, .86, .11), boule: new THREE.SphereGeometry(.075, 10, 8), cone: new THREE.ConeGeometry(1, 1, 14), tronc: new THREE.CylinderGeometry(.05, .07, .3, 6), eto: new THREE.OctahedronGeometry(.1, 0),
      vC: mat({ color: 0x1c3628, roughness: .45, metalness: .1 }), vM: mat({ color: 0x14281d, roughness: .5 }), or: new THREE.MeshStandardMaterial({ color: 0xd2a84a, metalness: .75, roughness: .28 }), brun: mat({ color: 0x4a3222 }),
      sap: [0x163a26, 0x1a4430, 0x13331f].map(c => mat({ color: c, roughness: .95 })), etoM: new THREE.MeshStandardMaterial({ color: 0xfff2c8, emissive: 0xffd070, emissiveIntensity: 1.4, metalness: .5, roughness: .3, toneMapped: false }) };
    const g = new THREE.Group(); g.position.set(x, y0, z); par.add(g); const M3 = (geo, m, px, py, pz, s) => { const o = new THREE.Mesh(geo, m); o.position.set(px, py, pz); if (s) o.scale.set(s[0], s[1], s[2]); g.add(o); return o; };
    M3(K.caisse, K.vC, 0, .36, 0); for (const [sx, sz] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { M3(K.mont, K.vM, sx * .46, .43, sz * .46); M3(K.boule, K.or, sx * .46, .93, sz * .46); }
    M3(K.tronc, K.brun, 0, .87, 0); const n = 6; for (let i = 0; i < n; i++) { const t = i / n, r = h * .3 * (1 - t * .82), hh = h * .3; M3(K.cone, K.sap[i % 3], 0, 1.0 + t * h * .78 + hh / 2, 0, [r, hh, r]).rotation.y = i * .5; }
    M3(K.eto, K.etoM, 0, 1.0 + h * .78 + h * .3 + .02, 0);
    for (let i = 0; i < 80; i++) { const u = Math.random(), a = Math.random() * 6.283, r = (1 - u) * h * .29 + .04; push(x + Math.cos(a) * r, y0 + 1.05 + u * h * 1.02, z + Math.sin(a) * r, Math.random() < .3 ? [1, .97, .88] : [1, .86, .58]); }
    return g; }; })();
  
  { const GS = new THREE.Group(); G.add(GS); HV.push(GS); const oS = OBS.length; const lp = [], lc = [], pu = (x, y, z, c) => { lp.push(x, y, z); lc.push(c[0], c[1], c[2]); }; for (const s of [-1, 1]) for (let z = Z0 - 20; z > ZA + RE + 20; z -= PEU ? 50 : 32) { let zz = z; if (prèsMetro(s * 24, zz, 3, 6)) zz += 9; if (prèsMetro(s * 24, zz, 3, 7)) continue; if (V.grandSapin && Math.abs(s * 24 - V.grandSapin[0]) < 1 && Math.abs(zz - V.grandSapin[1]) < 14) continue;
      sapinClasse(GS, s * 24, TROT, zz, 2.1, pu); OBS.push([s * 24 - .6, s * 24 + .6, zz - .6, zz + .6]); } GS.add(points(lp, lc, PEU ? .16 : .13, true)); OBSH.push(...OBS.slice(oS)); }

  /* ---------- (10.374) (10.375) les quatre bouches de métro : deux en haut de l'avenue, côté Étoile (Charles de Gaulle – Étoile), deux en bas, côté Concorde (Champs-Élysées – Clemenceau) ---------- */
  const boucheM = (MX, MZ) => { const G = new THREE.Group(); G.position.set(MX, TROT, MZ); G.rotation.y = 0; scene.add(G);   /* (l'entrée tournée vers la place) */
    const vert = mat({ color: 0x2e4a3a, roughness: .45, metalness: .5 }), verreD = mat({ color: 0xe8efe6, roughness: .2, metalness: .05, transparent: true, opacity: .72, side: THREE.DoubleSide, emissive: 0xfff4d8, emissiveIntensity: 0 }); NUIT.push([verreD, 0, .35]);
    const W2 = 1.35, Z0 = -2.4, Z1 = 1.5;
    { /* (10.377) la trémie : l'escalier qui descend vraiment sous le trottoir, le palier carrelé de blanc, éclairé ; un masque efface le sol au-dessus de l'ouverture */
      const K = boucheM.K || (boucheM.K = { masque: new THREE.ShaderMaterial({ vertexShader: "void main() { gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }", fragmentShader: "void main() { gl_FragColor = vec4(0.0); gl_FragDepth = 1.0; }", colorWrite: false, depthFunc: THREE.AlwaysDepth }),
        marche: mat({ color: 0x8a867e, roughness: .9 }), nez: mat({ color: 0x3a3a38, metalness: .4, roughness: .5 }),
        carreau: mat({ map: tT(128, 128, (c, w, h) => { c.fillStyle = "#cfcac0"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) for (let x = (y / 16 % 2) * 16; x < w; x += 32) { c.fillStyle = "#f6f2ea"; c.fillRect(x + 1, y + 1, 30, 14); } }, 2, 2), emissive: 0xfff0d8, emissiveIntensity: .32, roughness: .3 }),
        fond: mat({ map: tT(256, 128, (c, w, h) => { c.fillStyle = "#f2eee6"; c.fillRect(0, 0, w, h); c.fillStyle = "#1a3a8a"; c.fillRect(30, 36, w - 60, 46); c.fillStyle = "#fff"; c.font = "bold 26px Arial"; c.textAlign = "center"; c.fillText("Accès aux quais  ➜", w / 2, 68); }), emissive: 0xffffff, emissiveIntensity: .35, roughness: .4 }), lampe: new THREE.MeshBasicMaterial({ color: 0xfff4d8 }) });
      const P = new THREE.Group(); G.add(P); const bx = (w, h, d, m, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); P.add(o); return o; };
      const X = W2 - .06, NM = 14, RUN = (Z1 - Z0) / NM, RISE = .19, BAS = -NM * RISE, ZF = Z0 - 2.6;
      const mq = new THREE.Mesh(new THREE.PlaneGeometry(2 * X, Z1 - Z0 - .02), K.masque); mq.rotation.x = -Math.PI / 2; mq.position.set(0, .012, (Z0 + Z1) / 2); mq.renderOrder = -1; G.add(mq);
      for (let i = 0; i < NM; i++) { const zt = Z1 - i * RUN, y = -(i + 1) * RISE + RISE; bx(2 * X, y - BAS + .3, RUN, K.marche, 0, (y + BAS - .3) / 2, zt - RUN / 2); bx(2 * X, .03, .05, K.nez, 0, y + .015, zt - .03); }
      bx(2 * X, .3, Z0 - ZF + .1, K.marche, 0, BAS - .15, (Z0 + ZF) / 2);
      for (const sx of [-1, 1]) bx(.08, .3 - BAS, Z1 - ZF, K.carreau, sx * (X + .04), (BAS - .3) / 2, (Z1 + ZF) / 2);
      bx(2 * X + .16, .3 - BAS, .08, K.fond, 0, (BAS - .3) / 2, ZF - .04); bx(2 * X + .16, .08, Z0 - ZF, K.carreau, 0, -.04, (Z0 + ZF) / 2);
      for (const z of [Z0 - .6, Z0 - 1.9]) bx(.9, .05, .18, K.lampe, 0, -.1, z);
      P.traverse(o => { o.userData.perso = true; }); }
    // les panneaux de fonte décorés, en bas ; les vitres au-dessus, et leurs meneaux
    const panT = tT(128, 96, (c, w, h) => { c.fillStyle = "#2e4a3a"; c.fillRect(0, 0, w, h); c.strokeStyle = "#5a7a5a"; c.lineWidth = 3; for (let x = 6; x < w; x += 40) { c.strokeRect(x, 8, 32, h - 16); c.beginPath(); c.moveTo(x + 16, 14); c.bezierCurveTo(x + 4, 40, x + 28, 56, x + 16, h - 14); c.stroke(); c.beginPath(); c.arc(x + 16, 30, 6, 0, 7); c.stroke(); } }, 1, 1);
    const pan = mat({ map: panT, roughness: .5, metalness: .4 });
    const cote = (x, z0, z1) => { const L3 = z1 - z0; box(.06, 1.0, L3, pan, x, .5, (z0 + z1) / 2, 0, G); box(.03, .85, L3, verreD, x, 1.45, (z0 + z1) / 2, 0, G); box(.08, .06, L3, vert, x, 1.02, (z0 + z1) / 2, 0, G); box(.08, .06, L3, vert, x, 1.9, (z0 + z1) / 2, 0, G); for (let z = z0; z <= z1 + .01; z += .45) box(.05, .9, .05, vert, x, 1.45, z, 0, G); };
    cote(-W2, Z0, Z1); cote(W2, Z0, Z1); { const L3 = W2 * 2; box(L3, 1.0, .06, pan, 0, .5, Z0, 0, G); box(L3, .85, .03, verreD, 0, 1.45, Z0, 0, G); box(L3, .06, .08, vert, 0, 1.9, Z0, 0, G); for (let x = -W2; x <= W2 + .01; x += .45) box(.05, .9, .05, vert, x, 1.45, Z0, 0, G); }
    for (const sx of [-1, 1]) { const ra = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, 2.6, 6), vert); ra.position.set(sx * (W2 - .2), .6, -.3); ra.rotation.x = -.45; G.add(ra); }   // (les rampes de l'escalier)
    // les deux montants qui montent, se courbent et se rejoignent en arc ; le cartouche
    const mont = (sx) => { const pts = [[sx * W2, 0, Z1], [sx * W2, 1.4, Z1], [sx * W2 * .98, 2.3, Z1 + .05], [sx * W2 * .8, 2.9, Z1 + .12], [sx * W2 * .4, 3.15, Z1 + .18], [0, 3.2, Z1 + .2]].map(([a, b, c]) => new THREE.Vector3(a, b, c)); G.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 30, .07, 8), vert)); const pied = new THREE.Mesh(new THREE.CylinderGeometry(.13, .18, .35, 10), vert); pied.position.set(sx * W2, .17, Z1); G.add(pied); };
    mont(-1); mont(1); for (const z of [Z0, (Z0 + Z1) / 2]) for (const sx of [-1, 1]) { const po = new THREE.Mesh(new THREE.CylinderGeometry(.05, .07, 2.1, 8), vert); po.position.set(sx * W2, 1.05, z); G.add(po); }
    { const t = tT(512, 200, (c, w, h) => { c.fillStyle = "#e8dcb0"; c.beginPath(); c.ellipse(w / 2, h / 2, w / 2 - 4, h / 2 - 4, 0, 0, 7); c.fill(); c.fillStyle = "#2e4a3a"; c.beginPath(); c.ellipse(w / 2, h / 2, w / 2 - 18, h / 2 - 18, 0, 0, 7); c.fill(); c.fillStyle = "#efe2b4"; c.textAlign = "center"; c.textBaseline = "middle"; c.font = `bold 108px ${serif}`; c.save(); c.translate(w / 2, h / 2 + 6); c.scale(1.15, 1.05); c.fillText("METRO", 0, 0); c.restore(); });
      const m = mat({ map: t, transparent: true, alphaTest: .5, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: .05, side: THREE.DoubleSide }); NUIT.push([m, .05, .7]); const pp = new THREE.Mesh(new THREE.PlaneGeometry(1.5, .58), m); pp.position.set(0, 2.72, Z1 + .2); G.add(pp); }
    // la marquise en éventail : le verre dépoli, les nervures qui rayonnent et finissent en pointes, au-dessus de l'entrée ; derrière, le toit de verre en pente
    { const C = new THREE.Vector3(0, 3.05, Z1 + .1), R = 2.6, N = 13; const sh = new THREE.Shape(); sh.moveTo(0, 0); for (let i = 0; i <= 24; i++) { const a = Math.PI * i / 24; sh.lineTo(Math.cos(a) * R, Math.sin(a) * R * 1.1); } sh.lineTo(0, 0);
      const ev = new THREE.Mesh(new THREE.ShapeGeometry(sh, 24), verreD); ev.position.copy(C); ev.rotation.x = -1.15; G.add(ev);
      for (let i = 0; i < N; i++) { const a = Math.PI * (i + .5) / N, d = new THREE.Vector3(Math.cos(a), Math.sin(a) * 1.1, 0).applyAxisAngle(new THREE.Vector3(1, 0, 0), -1.15), l = R * 1.08; const n = new THREE.Mesh(new THREE.CylinderGeometry(.018, .03, l, 5), vert); n.position.copy(C).addScaledVector(d, l / 2); n.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d); G.add(n);
        const pt = new THREE.Mesh(new THREE.ConeGeometry(.03, .22, 5), vert); pt.position.copy(C).addScaledVector(d, l + .1); pt.quaternion.copy(n.quaternion); G.add(pt); const bo = new THREE.Mesh(new THREE.SphereGeometry(.035, 6, 5), vert); bo.position.copy(C).addScaledVector(d, R * .92); G.add(bo); }
      const toit = new THREE.Mesh(new THREE.PlaneGeometry(W2 * 2 + .5, Z1 - Z0 + .3), verreD); toit.position.set(0, 2.55, (Z0 + Z1) / 2 - .1); toit.rotation.x = -Math.PI / 2 + .12; G.add(toit);
      for (let x = -W2 - .2; x <= W2 + .25; x += .4) { const r = box(.04, .04, Z1 - Z0 + .3, vert, x, 2.56, (Z0 + Z1) / 2 - .1, 0, G); r.rotation.x = .12; } box(W2 * 2 + .5, .06, .08, vert, 0, 2.38, Z0 - .2, 0, G); }
    G.updateMatrixWorld(true); const devant = G.localToWorld(new THREE.Vector3(0, 0, Z1 + .9)), c1 = G.localToWorld(new THREE.Vector3(-W2 - .3, 0, Z0 - .3)), c2 = G.localToWorld(new THREE.Vector3(W2 + .3, 0, Z1));
    (L.metroCE = L.metroCE || []).push({ x: devant.x, z: devant.z }); OBS.push([Math.min(c1.x, c2.x), Math.max(c1.x, c2.x), Math.min(c1.z, c2.z), Math.max(c1.z, c2.z), "metro"]); }; L.metroCE = []; for (const [x, z] of METROS) boucheM(x, z);

  /* ---------- les réverbères de l'avenue : allumés le soir ---------- */
  { const fonte = mat({ color: 0x2a2e2a, metalness: .4, roughness: .5 }), N0 = []; for (let z = Z0 - 12; z > ZA + RE + 8; z -= 24) for (const s2 of [-1, 1]) N0.push([s2 * 14.6, z]);
    const mt = new THREE.InstancedMesh(new THREE.CylinderGeometry(.08, .16, 4.6, 8), fonte, N0.length), la = new THREE.InstancedMesh(new THREE.CylinderGeometry(.22, .14, .55, 6), LANT, N0.length), ca = new THREE.InstancedMesh(new THREE.ConeGeometry(.3, .3, 6), fonte, N0.length), m4 = new THREE.Matrix4();
    N0.forEach(([x, z], i) => { m4.makeTranslation(x, 2.45, z); mt.setMatrixAt(i, m4); m4.makeTranslation(x, 5.0, z); la.setMatrixAt(i, m4); m4.makeTranslation(x, 5.42, z); ca.setMatrixAt(i, m4); LAMPES.push([x, 4.8, z]); OBS.push([x - .3, x + .3, z - .3, z + .3]); }); G.add(mt, la, ca); }

  /* ---------- (10.374) les promeneurs de décembre : en manteau, écharpe et bonnet, qui remontent et descendent les trottoirs, ou traversent la Concorde ---------- */
  const MARCH = []; { const PE = ["#f0c9a6", "#c78f62", "#e8bd95", "#8d5a3b", "#f6d6bc", "#6a4028"], HA = ["#2a3a5a", "#7a2a3a", "#3a3a40", "#e8e2d6", "#5a4636", "#2f5a4a", "#c8a040", "#1a1a1c", "#8a2a2a", "#4a5a7a"];
    const gens = (k) => { const f = k % 2 === 1; const m = personne3D({ taille: f ? 1.64 : 1.76, peau: PE[k % 6], ch: ["#2a1a12", "#5a3a22", "#141010", "#8a8a8a", "#e2c27a"][k % 5], haut: HA[k % 10], bas: ["#26324e", "#2a2a30", "#3a3028", "#5a6a7a"][k % 4], chaussures: ["#1a1a1a", "#3a2414"][k % 2], coif: f ? (k % 3 ? "long" : "carre") : "court", pantalon: !f || k % 4 === 3, robe: f && k % 4 !== 3 });
      const P = m.userData.parts, T = f ? 1.64 : 1.76, man = new THREE.Mesh(new THREE.CylinderGeometry(T * .085, T * .11, T * .42, 12), mat({ color: HA[(k + 3) % 10], roughness: .9 })); man.position.y = T * .12; P.buste.add(man);   // (le manteau)
      const ec = new THREE.Mesh(new THREE.TorusGeometry(T * .05, T * .018, 6, 14), mat({ color: ["#b02020", "#e8e0d0", "#2a4a8a", "#3a6a3a"][k % 4], roughness: 1 })); ec.rotation.x = Math.PI / 2; ec.position.y = T * .31; P.buste.add(ec);   // (l'écharpe)
      if (k % 3 !== 2) { const bo = new THREE.Mesh(new THREE.SphereGeometry(T * .066, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), mat({ color: ["#b02020", "#2a3a6a", "#e8e0d0", "#3a3a3a"][k % 4], roughness: 1 })); bo.position.y = T * .012; P.tete.add(bo); }   // (le bonnet)
      return m; };
    const R = []; for (const s of [-1, 1]) { R.push([[s * 15.6, Z0 - 2], [s * 15.6, ZA + RE + 4]]); R.push([[s * 21, ZA + RE + 4], [s * 21, Z0 - 2]]); R.push([[s * 27.5, Z0 - 2], [s * 27.5, ZA + RE + 4]]); }
    R.push([[-21, Z0 - 10], [-16, Z0 + 2], [-16, Z0 + 32], [-62, Z0 + 36], [-70, OZ], [-64, CO.z1 - 12], [-32, CO.z1 - 8], [-64, CO.z1 - 12], [-70, OZ], [-62, Z0 + 36], [-16, Z0 + 32], [-16, Z0 + 2]]);   // (10.375 : sur le pourtour de la place, jamais sur la chaussée)
    R.push([[21, Z0 - 10], [16, Z0 + 2], [16, Z0 + 32], [62, Z0 + 36], [70, OZ], [72, CO.z1 - 45], [70, OZ], [62, Z0 + 36], [16, Z0 + 32], [16, Z0 + 2]]);
    for (let k = 0, n = PEU ? 22 : 54; k < n; k++) { const Rr = R[k % R.length], m = gens(k), i0 = k % Rr.length, a = Rr[i0], b = Rr[(i0 + 1) % Rr.length], u = ((k * 37) % 100) / 100;
      m.position.set(a[0] + (b[0] - a[0]) * u + (al() - .5) * 1.2, 0, a[1] + (b[1] - a[1]) * u); m.userData.poser("marche", 0); m.userData.anime = true; scene.add(m); MARCH.push({ m, R: Rr, i: (i0 + 1) % Rr.length, v: .9 + (k % 5) * .12, dx: (al() - .5) * 1.4 }); } }

  /* ---------- (10.375) la circulation : les voitures des années 80 et les bus verts et crème de la RATP (le 73) qui montent l'avenue, font le tour de l'Étoile, redescendent
     et tournent autour de l'obélisque ; ils s'arrêtent aux feux rouges, derrière la voiture de devant, et devant le piéton qui traverse ---------- */
  const FEUX = []; { const ZC = [Z0 - 60, Math.round((Z0 + ZA + RE) / 2), ZA + RE + 46];   // (les trois passages piétons de l'avenue)
    const LANES = [4.2, 8.6], CHEM = LANES.map(l => { const P = [], rE = RE - 26 + l, rC = 20.5 + l * .9;
      for (let z = OZ - rC; z > ZA + RE - 1; z -= 6) P.push([-l, z]);   // (on monte l'avenue, à droite)
      const a0 = Math.asin(l / rE); for (let a = -a0; a > -Math.PI * 2 + a0; a -= .04) P.push([Math.sin(a) * rE, ZA + Math.cos(a) * rE]);   // (le tour de l'Étoile)
      for (let z = ZA + RE - 1; z < OZ - rC; z += 6) P.push([l, z]);   // (on redescend)
      const b0 = Math.asin(l / rC); for (let b = Math.PI - b0; b > -Math.PI + b0; b -= .05) P.push([Math.sin(b) * rC, OZ + Math.cos(b) * rC]);   // (le tour de l'obélisque)
      const S = [0]; for (let i = 1; i <= P.length; i++) { const a = P[i - 1], b = P[i % P.length]; S.push(S[i - 1] + Math.hypot(b[0] - a[0], b[1] - a[1])); } return { P, S, T: S[P.length], l }; });
    const ou = (C, s) => { s = ((s % C.T) + C.T) % C.T; let lo = 0, hi = C.P.length; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (C.S[m] <= s) lo = m; else hi = m; } const a = C.P[lo], b = C.P[(lo + 1) % C.P.length], u = (s - C.S[lo]) / Math.max(1e-6, C.S[lo + 1] - C.S[lo]);
      return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, b[0] - a[0], b[1] - a[1]]; };
    // les véhicules
    const noir = mat({ color: 0x151515, roughness: .8 }), vitre = mat({ color: 0x22303a, roughness: .1, metalness: .4 }), phare = new THREE.MeshBasicMaterial({ color: 0xfff6d8 }), feuR = new THREE.MeshBasicMaterial({ color: 0xd01020 }), chrome = mat({ color: 0xd8dadd, metalness: .8, roughness: .25 });
    const COUL = [0xc8102e, 0xf2f0ea, 0xd8c9a3, 0x1f4e8c, 0x2e6b3a, 0x8a8f96, 0xe2b11f, 0x6b1e2b, 0x3a3a3a, 0x9fc2d8, 0x1a1a1a, 0x4b3a6b], rG = new THREE.CylinderGeometry(.31, .31, .22, 12); rG.rotateX(Math.PI / 2);
    const vbox = (g, w, h, d, m, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); g.add(o); return o; };
    const auto = (k) => { const g = new THREE.Group(), c = mat({ color: COUL[k % COUL.length], roughness: .4, metalness: .2 }), Lg = 3.7 + (k % 4) * .25, bi = k % 3 !== 0;
      vbox(g, Lg, .6, 1.64, c, 0, .62, 0); const lc = bi ? Lg * .55 : Lg * .45, xc = bi ? -Lg * .1 : -Lg * .02; vbox(g, lc, .52, 1.52, c, xc, 1.18, 0); vbox(g, lc - .16, .4, 1.54, vitre, xc, 1.18, 0); vbox(g, lc + .02, .38, 1.4, vitre, xc, 1.18, 0);
      for (const s of [-1, 1]) { vbox(g, .06, .14, .32, phare, Lg / 2, .72, s * .55); vbox(g, .06, .12, .3, feuR, -Lg / 2, .74, s * .58); for (const x of [Lg * .32, -Lg * .32]) { const r = new THREE.Mesh(rG, noir); r.position.set(x, .31, s * .78); g.add(r); } }
      vbox(g, .14, .16, 1.7, noir, Lg / 2 + .02, .42, 0); vbox(g, .14, .16, 1.7, noir, -Lg / 2 - .02, .42, 0); return [g, Lg]; };
    const bus = () => { const g = new THREE.Group(), vertB = mat({ color: 0x2f7a52, roughness: .5 }), creme = mat({ color: 0xece4cc, roughness: .5 }), Lg = 11;
      vbox(g, Lg, 1.2, 2.5, vertB, 0, 1.0, 0); vbox(g, Lg, 1.3, 2.5, creme, 0, 2.25, 0); vbox(g, Lg - .6, .95, 2.52, vitre, -.1, 2.2, 0); vbox(g, .05, 1.1, 2.2, vitre, Lg / 2 + .01, 2.1, 0); vbox(g, Lg, .25, 2.5, creme, 0, 3.0, 0);
      const ind = tT(256, 64, (c, w, h) => { c.fillStyle = "#111"; c.fillRect(0, 0, w, h); c.fillStyle = "#ffb020"; c.font = "bold 44px Arial"; c.textAlign = "center"; c.fillText("73  ÉTOILE", w / 2, 48); });
      const sg = new THREE.Mesh(new THREE.PlaneGeometry(1.9, .45), new THREE.MeshBasicMaterial({ map: ind })); sg.rotation.y = Math.PI / 2; sg.position.set(Lg / 2 + .03, 2.95, 0); g.add(sg);
      for (const s of [-1, 1]) { vbox(g, .06, .2, .36, phare, Lg / 2, .75, s * .85); vbox(g, .06, .2, .3, feuR, -Lg / 2, .85, s * .9); for (const x of [Lg * .32, -Lg * .3]) { const r = new THREE.Mesh(rG, noir); r.scale.set(1.5, 1.5, 1.4); r.position.set(x, .46, s * 1.12); g.add(r); } } return [g, Lg]; };
    const VEH = []; CHEM.forEach((C, li) => { const n = PEU ? 20 : 56; for (let i = 0; i < n; i++) { const [g, Lg] = (li === 0 ? i % 4 === 1 : i % 7 === 3) ? bus() : auto(i * 3 + li * 7); g.userData.dyn = true; g.position.y = .1; G.add(g);
        VEH.push({ g, C, s: (i + al() * .4) / n * C.T, v: 0, vmax: Lg > 8 ? 9 : 11 + (i % 4) * 1.6, Lg }); } });
    // les passages piétons (bandes blanches) et les feux tricolores, de chaque côté
    { const blanc = mat({ color: 0xf4f4f0, roughness: .6 }), fonteF = mat({ color: 0x2a2d2a, metalness: .4, roughness: .5 }), LUMF = [0xff2a1a, 0xffb020, 0x30ff70].map(c => new THREE.MeshBasicMaterial({ color: c })), ETEINT = mat({ color: 0x1a1a1a });
      for (const zc of ZC) { for (let x = -13.2; x <= 13.2; x += 1.1) box(.55, .03, 4, blanc, x, .13, zc);
        for (const [sx, sz, ry] of [[-14.6, zc + 3, 0], [14.6, zc - 3, Math.PI]]) { const p = new THREE.Group(); p.position.set(sx, TROT, sz); p.rotation.y = ry; G.add(p); p.userData.dyn = true; const mt = new THREE.Mesh(new THREE.CylinderGeometry(.07, .09, 3.2, 8), fonteF); mt.position.y = 1.6; p.add(mt);
          const bx = new THREE.Mesh(new THREE.BoxGeometry(.34, .95, .26), fonteF); bx.position.set(0, 3.0, 0); p.add(bx); const L3 = [0, 1, 2].map(i => { const b = new THREE.Mesh(new THREE.CircleGeometry(.11, 14), ETEINT); b.position.set(0, 3.3 - i * .3, ry ? -.14 : .14); if (ry) b.rotation.y = Math.PI; p.add(b); return b; });
          FEUX.push({ zc, L3, LUMF, ETEINT }); OBS.push([sx - .25, sx + .25, sz - .25, sz + .25]); } }
      // les lignes de la chaussée : la ligne du milieu, les tirets entre les voies
      for (let z = Z0 - 4; z > ZA + RE + 2; z -= 9) { if (ZC.some(zc => Math.abs(z - zc) < 4)) continue; box(.15, .02, 4.5, blanc, 0, .125, z); for (const s of [-1, 1]) box(.12, .02, 3, blanc, s * 6.4, .125, z); }
      // les panneaux : « sens giratoire » à l'entrée de l'Étoile ; les plaques bleues de Paris aux coins de l'avenue
      const giro = tT(128, 128, (c, w, h) => { c.fillStyle = "#1a4ab8"; c.beginPath(); c.arc(64, 64, 62, 0, 7); c.fill(); c.strokeStyle = "#fff"; c.lineWidth = 9; for (let i = 0; i < 3; i++) { const a = i * 2.094; c.beginPath(); c.arc(64, 64, 34, a, a + 1.5); c.stroke(); const ex = 64 + Math.cos(a + 1.5) * 34, ey = 64 + Math.sin(a + 1.5) * 34; c.fillStyle = "#fff"; c.beginPath(); c.arc(ex, ey, 8, 0, 7); c.fill(); } });
      for (const sx of [-1, 1]) { const x = sx * 14.6, z = ZA + RE + 5; cyl(.05, .05, 2.6, fonteF, x, TROT + 1.3, z); const pn = add(new THREE.CircleGeometry(.4, 24), mat({ map: giro, roughness: .5, side: THREE.DoubleSide }), x, TROT + 2.6, z + .06); pn.rotation.y = 0; OBS.push([x - .2, x + .2, z - .2, z + .2]); }
      const plaque = tT(512, 160, (c, w, h) => { c.fillStyle = "#1f3f8a"; c.fillRect(0, 0, w, h); c.strokeStyle = "#e8eef8"; c.lineWidth = 8; c.strokeRect(10, 10, w - 20, h - 20); c.fillStyle = "#e8eef8"; c.textAlign = "center"; c.font = "bold 24px Arial"; c.fillText("8e Arrt", w / 2, 46); c.font = "bold 40px Arial"; c.fillText("AVENUE DES", w / 2, 92); c.fillText("CHAMPS-ÉLYSÉES", w / 2, 136); });
      const pm = mat({ map: plaque, roughness: .4 }); for (const sx of [-1, 1]) for (const z of [Z0 - 9, ZA + RE + 16]) { const p = add(new THREE.PlaneGeometry(1.6, .5), pm, sx * (XF - .08), 4.2, z); p.rotation.y = -sx * Math.PI / 2; } }
    // la marche des véhicules
    const ETAT = (tm) => { const c = (tm / 1000) % 26; return c < 16 ? 2 : c < 19 ? 1 : 0; };   // (2 : vert, 1 : orange, 0 : rouge — pour les voitures)
    let etatV = -1; const v3 = new THREE.Vector3();
    AMB.push((tm, dt) => { dt = Math.min(.1, dt || 0); const E = ETAT(tm); if (E !== etatV) { etatV = E; for (const F of FEUX) F.L3.forEach((b, i) => { b.material = i === E ? F.LUMF[i] : F.ETEINT; }); }
      const moi = M && M.moiNum && M.gens.get(M.moiNum), q = moi && moi.g.position;
      for (const C of CHEM) { const V2 = VEH.filter(V => V.C === C).sort((a, b) => a.s - b.s);
        V2.forEach((V, i) => { const N = V2[(i + 1) % V2.length], gap = ((N.s - V.s) % C.T + C.T) % C.T - (N.Lg + V.Lg) / 2; let cible = V.vmax;
          if (gap < 14) cible = Math.min(cible, Math.max(0, (gap - 3) * 1.2));
          const [x, z, dx, dz] = ou(C, V.s), dl = Math.hypot(dx, dz) || 1, hx = dx / dl, hz = dz / dl;
          if (E < 2 && Math.abs(Math.abs(x) - C.l) < .5) for (const zc of ZC) { const stop = zc - hz * 3.2, d = (stop - z) * hz - V.Lg / 2; if (d > -.5 && d < 16 && !(E === 1 && d < 3)) cible = Math.min(cible, Math.max(0, d * .9)); }
          if (q) { const px = q.x - x, pz = q.z - z, av = px * hx + pz * hz, lat = Math.abs(-px * hz + pz * hx); if (av > 0 && av < V.Lg / 2 + 6 && lat < 1.6) cible = 0; }
          V.v += Math.max(-9 * dt, Math.min(3 * dt, cible - V.v)); V.s += V.v * dt; const [x2, z2, dx2, dz2] = ou(C, V.s); V.g.position.set(x2, .1, z2); const ry = Math.atan2(-dz2, dx2); let d = ry - V.g.rotation.y; d = Math.atan2(Math.sin(d), Math.cos(d)); V.g.rotation.y += d * Math.min(1, dt * 6); }); } void v3; }); }

  /* ---------- (10.375) la Concorde en décembre, d'après les photos : la grande roue tout illuminée devant les Tuileries ; au pied de l'obélisque, un bosquet de sapins floqués de neige
     et de sapins de lumière ; l'obélisque baigné de bleu et de mauve le soir, constellé de petites lumières ; et, au loin, au-delà de la Seine, la tour Eiffel dorée et son phare ---------- */
  { // la grande roue
    const WX = 0, WZ = CO.z1 - 24, R = 32, HY = R + 5,   /* (10.376 : immense, dans l'axe, derrière l'obélisque) */ ROUE = new THREE.Group(); ROUE.position.set(WX, HY, WZ); ROUE.userData.dyn = true; G.add(ROUE);
    const blancM = mat({ color: 0xeef0f2, metalness: .5, roughness: .35, emissive: 0xfff4e0, emissiveIntensity: 0, fog: false }), P = [], C = [], BL = [.92, .95, 1], OR2 = [1, .88, .6];
    for (const dz of [-1.2, 1.2]) { const t = new THREE.Mesh(new THREE.TorusGeometry(R, .22, 6, 96), blancM); t.position.z = dz; ROUE.add(t); const t2 = new THREE.Mesh(new THREE.TorusGeometry(R * .55, .12, 6, 64), blancM); t2.position.z = dz; ROUE.add(t2);
      for (let i = 0; i < 360; i++) { const a = i / 360 * Math.PI * 2; P.push(Math.cos(a) * R, Math.sin(a) * R, dz); C.push(...BL); }
      for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2, sp = new THREE.Mesh(new THREE.CylinderGeometry(.08, .08, R, 5), blancM); sp.position.set(Math.cos(a) * R / 2, Math.sin(a) * R / 2, dz); sp.rotation.z = a - Math.PI / 2; ROUE.add(sp);
        for (let k = 1; k < 40; k++) { const r = k / 40 * R; P.push(Math.cos(a) * r, Math.sin(a) * r, dz); C.push(...(k % 8 === 0 ? OR2 : BL)); } } }
    { const hub = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 3.2, 20), blancM); hub.rotation.x = Math.PI / 2; ROUE.add(hub); for (let i = 0; i < 90; i++) { const a = i / 90 * Math.PI * 2; P.push(Math.cos(a) * 1.5, Math.sin(a) * 1.5, 1.7); C.push(...OR2); } }
    const NAC = []; { /* (10.378) des sièges de manège, ouverts : la banquette de velours rouge, le dossier, la barre de sécurité dorée, les deux tiges, l'ombrelle rayée */
      const velours = mat({ color: 0xa8121e, roughness: .7 }), orS = new THREE.MeshStandardMaterial({ color: 0xd8b050, metalness: .8, roughness: .3 }), ombT = tT(128, 32, (c, w, h) => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? "#f4f0e6" : "#c8202a"; c.fillRect(i * 16, 0, 16, h); } }, 1, 1);
      const omb = mat({ map: ombT, roughness: .6, side: THREE.DoubleSide }), geo = { tige: new THREE.CylinderGeometry(.035, .035, 2.05, 6), banc: new THREE.BoxGeometry(1.8, .14, .75), dos: new THREE.BoxGeometry(1.8, .8, .1), acc: new THREE.BoxGeometry(.08, .35, .7), pied: new THREE.BoxGeometry(1.8, .06, .4), barre: new THREE.CylinderGeometry(.035, .035, 1.7, 8), omb: new THREE.ConeGeometry(1.25, .5, 16, 1, true), boule: new THREE.SphereGeometry(.09, 8, 6) };
      const siege = () => { const n = new THREE.Group(), A = (g, m, x, y, z, rz = 0, rx = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.rotation.set(rx, 0, rz); n.add(o); return o; };
        for (const sx of [-1, 1]) { A(geo.tige, orS, sx * .95, -1.05, 0); A(geo.acc, orS, sx * .92, -2.0, 0); }
        A(geo.banc, velours, 0, -2.2, 0); A(geo.dos, velours, 0, -1.78, .34); A(geo.pied, orS, 0, -2.55, -.3); A(geo.barre, orS, 0, -1.92, -.42, Math.PI / 2); A(geo.omb, omb, 0, .05, 0); A(geo.boule, orS, 0, .36, 0); return n; };
      V.siegeRoue = siege; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2, n = siege(); n.position.set(Math.cos(a) * R, Math.sin(a) * R, 0); n.scale.setScalar(1.35); ROUE.add(n); NAC.push(n); } }
    ROUE.add(points(P, C, PEU ? .5 : .42, true)); NUIT.push([blancM, 0, 1.15]);
    // les pieds en A, la plate-forme, la caisse
    for (const sz of [-2.6, 2.6]) for (const sx of [-1, 1]) { const a = new THREE.Vector3(WX + sx * 14, 0, WZ + sz * 2.2), b = new THREE.Vector3(WX, HY, WZ + sz * .55), d = b.clone().sub(a), l = d.length(), m = new THREE.Mesh(new THREE.CylinderGeometry(.32, .45, l, 8), blancM);
      m.position.copy(a.clone().add(b).multiplyScalar(.5)); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); G.add(m);
      { const lp2 = [], lc2 = []; for (let k = 0; k < 60; k++) { const p = a.clone().lerp(b, k / 60); lp2.push(p.x, p.y, p.z); lc2.push(...OR2); } G.add(points(lp2, lc2, .24, true)); } }
    box(32, .5, 10, mat({ color: 0x8a1420, roughness: .6 }), WX, .25, WZ); OBS.push([WX - 16.5, WX + 16.5, WZ - 5.3, WZ + 5.3]);
    V.roue = { ROUE, NAC, WX, WZ, HY, R }; let tR = 0; AMB.push((tm) => { const dt = tR ? Math.min(.25, (tm - tR) / 1000) : 0; tR = tm; ROUE.rotation.z -= dt * (V.roueV ?? .035); for (const n of NAC) n.rotation.z = -ROUE.rotation.z; });

    // (10.376) le bosquet de sapins enneigés au pied de l'obélisque : des sapins bien étagés, la neige posée sur chaque étage, de petites lumières blanc chaud
    { const N = []; for (let i = 0; i < (PEU ? 40 : 70); i++) { const a = al() * Math.PI * 2, r = 9.2 + al() * 7.6, x = Math.cos(a) * r, z = OZ + Math.sin(a) * r; if (N.some(([x2, z2]) => Math.hypot(x - x2, z - z2) < 1.9)) continue; N.push([x, z, 2.2 + al() * 2.6]); }
      const NT = 5, cg = new THREE.ConeGeometry(1, 1, 12), tg = new THREE.CylinderGeometry(.08, .11, 1, 6), verts = mat({ color: 0x1b3f2a, roughness: 1 }), neige = mat({ color: 0xf4f7f6, roughness: .9 }), brun = mat({ color: 0x4a3222 });
      const IV = new THREE.InstancedMesh(cg, verts, N.length * NT), IN = new THREE.InstancedMesh(cg, neige, N.length * NT), IT = new THREE.InstancedMesh(tg, brun, N.length), m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), e4 = new THREE.Euler(), s4 = new THREE.Vector3(), p4 = new THREE.Vector3(), lp = [], lc = []; let j = 0;
      N.forEach(([x, z, h], k) => { m4.compose(p4.set(x, .25, z), q4.identity(), s4.set(1, .5, 1)); IT.setMatrixAt(k, m4);
        for (let t = 0; t < NT; t++) { const u = t / NT, rr = h * .36 * (1 - u * .8), hh = h * .34, y = .35 + u * h * .72 + hh / 2; q4.setFromEuler(e4.set(0, k + t * .7, 0));
          m4.compose(p4.set(x, y, z), q4, s4.set(rr, hh, rr)); IV.setMatrixAt(j, m4); m4.compose(p4.set(x, y + hh * .2, z), q4, s4.set(rr * .82, hh * .62, rr * .82)); IN.setMatrixAt(j++, m4); }
        for (let i = 0; i < 26; i++) { const u = al(), a = al() * 6.3, rr = (1 - u) * h * .34 + .05; lp.push(x + Math.cos(a) * rr, .45 + u * h * .95, z + Math.sin(a) * rr); lc.push(1, .9, .7); } });
      { const g = new THREE.Group(); g.add(IV, IN, IT, points(lp, lc, PEU ? .18 : .15, true)); G.add(g); HV.push(g); } OBS.push([-17.5, 17.5, OZ - 17.5, OZ + 17.5, "rond", 0, OZ, 17.2]); OBSH.push(OBS[OBS.length - 1]); }

    // l'obélisque, le soir : baigné de bleu et de mauve, et ses petites lumières blanches
    { let ob = null; G.traverse(o => { if (!ob && o.isMesh && o.geometry && o.geometry.type === "CylinderGeometry" && o.geometry.parameters.height === 23) ob = o; });
      if (ob) { ob.userData.dyn = true; const m = ob.material; m.emissive = new THREE.Color(0x6a5aff); m.emissiveMap = m.map; m.emissiveIntensity = 0; m.needsUpdate = true; NUIT.push([m, 0, 1.25]); }
      const lp = [], lc = []; for (let i = 0; i < (PEU ? 140 : 260); i++) { const y = al() * 22, f = (al() * 4) | 0, w = 1.75 - (1.75 - 1.15) * y / 23, t = (al() - .5) * 2 * w * .9, n = w + .04;
        const [x, z] = [[t, n], [n, t], [t, -n], [-n, t]][f]; lp.push(x * .71 - z * .71 + 0, 9.4 + y, OZ + x * .71 + z * .71); lc.push(1, 1, 1); }
      const SP = points(lp, lc, .3, true); SP.userData.dyn = true; G.add(SP); const SCA = SP.children[0].geometry.attributes.color, C0 = Float32Array.from(SCA.array);
      AMB.push((tm) => { SP.visible = !!L.nuit; if (!SP.visible) return; const t = tm / 1000; for (let i = 0; i < C0.length; i += 3) { const k = .35 + .65 * Math.max(0, Math.sin(t * 2.2 + i * 1.7)); SCA.array[i] = C0[i] * k; SCA.array[i + 1] = C0[i + 1] * k; SCA.array[i + 2] = C0[i + 2] * k; } SCA.needsUpdate = true; }); }

    // la tour Eiffel, au loin, au-delà de la Seine (derrière les Tuileries et la Seine) : la dentelle de fer ; le soir, toute dorée, et son phare qui tourne
    { const TX = -300, TZ = Z0 + 480, T = new THREE.Group(); T.position.set(TX, 0, TZ); T.userData.dyn = true; G.add(T);
      const fer = new THREE.MeshStandardMaterial({ color: 0x7a6a58, roughness: .8, fog: false, transparent: true, opacity: .92, depthWrite: false }), lp = [], lc = [], OR4 = [[1, .78, .38], [1, .84, .46], [1, .72, .3]];
      const poutre = (a, b, r) => { const d = b.clone().sub(a), l = d.length(), m = new THREE.Mesh(new THREE.CylinderGeometry(r * .8, r, l, 4), fer); m.position.copy(a.clone().add(b).multiplyScalar(.5)); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); T.add(m); };
      const lum = (a, b, pas) => { const n = Math.max(2, Math.round(a.distanceTo(b) / pas)); for (let i = 0; i <= n; i++) { const p = a.clone().lerp(b, i / n); lp.push(p.x, p.y, p.z); const c = OR4[(al() * 3) | 0]; lc.push(c[0], c[1], c[2]); } };
      const V = (x, y, z) => new THREE.Vector3(x, y, z), NIV = [[0, 34], [38, 15], [72, 8.5], [118, 4.6], [172, 2]];   // (hauteur, demi-largeur du carré)
      for (const [sx, sz] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) for (let k = 0; k + 1 < NIV.length; k++) { const [y0, w0] = NIV[k], [y1, w1] = NIV[k + 1], c0 = (k === 0 ? 1.15 : 1);
          const a = V(sx * w0 * c0, y0, sz * w0 * c0), b = V(sx * w1, y1, sz * w1); poutre(a, b, k === 0 ? 2.6 : k === 1 ? 1.8 : 1.2); lum(a, b, PEU ? 1.8 : 1.1);
          for (const [ix, iz] of [[1, 0], [0, 1]]) { const a2 = ix ? V(-sx * w0 * c0, y0, sz * w0 * c0) : V(sx * w0 * c0, y0, -sz * w0 * c0), b2 = ix ? V(-sx * w1, y1, sz * w1) : V(sx * w1, y1, -sz * w1); lum(a, b2, PEU ? 2.6 : 1.6); void a2; } }
      for (const [y, w, h] of [[38, 17, 3.4], [72, 10, 2.6], [172, 2.6, 2.4]]) { const pl = new THREE.Mesh(new THREE.BoxGeometry(w * 2, h, w * 2), fer); pl.position.y = y; T.add(pl); const CC = [[-1, -1], [1, -1], [1, 1], [-1, 1]]; for (let i = 0; i < 4; i++) lum(V(CC[i][0] * w, y + h / 2, CC[i][1] * w), V(CC[(i + 1) % 4][0] * w, y + h / 2, CC[(i + 1) % 4][1] * w), .9); }
      for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2, P2 = []; for (let k = 0; k <= 24; k++) { const u = k / 24, x = -30 + 60 * u, y = 34 - 12 * Math.sin(u * Math.PI); P2.push(V(Math.cos(a) * x - Math.sin(a) * 31, y, Math.sin(a) * x + Math.cos(a) * 31)); } for (let k = 0; k + 1 < P2.length; k++) lum(P2[k], P2[k + 1], 1.2); }   // (les grandes arches entre les pieds)
      poutre(V(0, 172, 0), V(0, 196, 0), .5); lum(V(0, 174, 0), V(0, 196, 0), .8);
      const LT = new THREE.Points(new THREE.BufferGeometry().setAttribute("position", new THREE.Float32BufferAttribute(lp, 3)).setAttribute("color", new THREE.Float32BufferAttribute(lc, 3)), new THREE.PointsMaterial({ map: glowT, size: 3, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, toneMapped: false }));
      LT.frustumCulled = false; T.add(LT); const SC = lp.length / 3, CA = LT.geometry.attributes.color, C0 = Float32Array.from(lc);
      const PH = new THREE.Group(); PH.position.y = 186; T.add(PH); const faisceau = new THREE.Mesh(new THREE.CylinderGeometry(9, .5, 260, 16, 1, true), new THREE.MeshBasicMaterial({ color: 0xbfd8ff, transparent: true, opacity: .09, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }));
      faisceau.geometry.translate(0, 130, 0); faisceau.rotation.z = -Math.PI / 2 + .05; PH.add(faisceau);
      AMB.push((tm) => { const n = !!L.nuit; LT.visible = PH.visible = n; fer.color.setHex(n ? 0x6a4a20 : 0x7a6a58); fer.emissive.setHex(n ? 0xffa83a : 0); fer.emissiveIntensity = n ? 1.1 : 0; if (!n) return; PH.rotation.y = tm / 1000 * .55;
        if (Math.floor(tm / 1000) % 60 < 5) { for (let i = 0; i < SC; i++) { const on = Math.sin(tm / 40 + i * 12.9898) > .55; CA.array[i * 3] = on ? 1.6 : C0[i * 3] * .5; CA.array[i * 3 + 1] = on ? 1.6 : C0[i * 3 + 1] * .5; CA.array[i * 3 + 2] = on ? 1.7 : C0[i * 3 + 2] * .5; } CA.needsUpdate = true; T.userData.sc = 1; }   // (à chaque heure… ici chaque minute : le scintillement)
        else if (T.userData.sc) { T.userData.sc = 0; CA.array.set(C0); CA.needsUpdate = true; } }); } }


  /* (10.377) l'hiver passé, les décorations de Noël s'en vont (chalets, sapins, nœuds, lumières des arbres) ; l'été, les platanes reprennent leurs feuilles */
  { for (const o of HV) o.traverse(q => { q.userData.perso = true; }); let e0 = null; AMB.push(() => { const hv = !!(M && M.hiver); if (hv === e0) return; e0 = hv; for (const o of HV) o.visible = hv; for (const o of ET) o.visible = !hv;
      for (const b of OBSH) { const i = OBS.indexOf(b); if (hv && i < 0) OBS.push(b); else if (!hv && i >= 0) OBS.splice(i, 1); } }); }
  /* (10.377) les colonnes Morris, comme sur le parvis de Notre-Dame : les affiches de cinéma, la corniche « SPECTACLES », le dôme à écailles */
  { const vertM = mat({ color: 0x1f4a36, roughness: .5, metalness: .35 }), zs0 = Math.round((Z0 + ZA + RE) / 2) + 22, MORR = []; let affT0 = null;
    for (const s of [-1, 1]) for (let z = Z0 - 46 - (s > 0 ? 34 : 0); z > ZA + RE + 20; z -= 68) { if (Math.abs(z - zs0) < 7 || prèsMetro(s * 24, z, 9, 8)) continue; MORR.push([s * 18.3, z]); }
    for (const [cx, cz] of MORR) { const affT = affT0 || (affT0 = tT(512, 256, (c, w, h) => { c.fillStyle = "#e8dcc0"; c.fillRect(0, 0, w, h);
          const A = [["LE GUÉPARD", "#e8dcc0", "#c8201a", 0], ["LE BON, LA BRUTE", "#f2d020", "#c81a1a", 1], ["LE CAÏD", "#f2ead8", "#3a2a6a", 2], ["LA GRANDE VADROUILLE", "#9ac8e8", "#f2f2f2", 3], ["LE GENTLEMAN D'EPSOM", "#e8a040", "#c8201a", 4], ["SPARTACUS", "#e85a2a", "#f8f0e0", 5], ["LES VIEUX DE LA VIEILLE", "#f2e6b8", "#c8201a", 6], ["LA SOUPE AUX CHOUX", "#a8c8e8", "#e868a8", 7]];
          A.forEach(([t, f, e, k], i) => { const x = (i % 4) * 128, y = (i / 4 | 0) * 128; c.fillStyle = f; c.fillRect(x + 3, y + 3, 122, 122); c.strokeStyle = "rgba(0,0,0,.25)"; c.lineWidth = 2; c.strokeRect(x + 6, y + 6, 116, 116);
            const tete = (cx, cy, r, peau, chap) => { c.fillStyle = peau; c.beginPath(); c.ellipse(x + cx, y + cy, r * .8, r, 0, 0, 7); c.fill(); c.fillStyle = "rgba(0,0,0,.55)"; c.fillRect(x + cx - r * .4, y + cy - r * .15, r * .25, r * .1); c.fillRect(x + cx + r * .15, y + cy - r * .15, r * .25, r * .1); c.fillRect(x + cx - r * .3, y + cy + r * .45, r * .6, r * .08); if (chap) { c.fillStyle = chap; c.beginPath(); c.ellipse(x + cx, y + cy - r * .8, r * 1.3, r * .3, 0, 0, 7); c.fill(); c.fillRect(x + cx - r * .7, y + cy - r * 1.5, r * 1.4, r * .75); } };
            if (k === 0) { tete(64, 48, 18, "#e8c4a0"); tete(28, 58, 13, "#d8b090", "#141414"); tete(100, 62, 12, "#e8c4a0"); }
            else if (k === 1) { tete(36, 36, 16, "#c8905a", "#8a6a3a"); tete(92, 34, 16, "#b8804a", "#5a4a2a"); tete(64, 70, 16, "#c8905a", "#7a5a2a"); }
            else if (k === 2) { c.fillStyle = "#c8201a"; c.fillRect(x + 12, y + 20, 26, 70); tete(70, 48, 18, "#e8c4a0", "#4a4a5a"); c.fillStyle = "#d8d8dc"; c.fillRect(x + 50, y + 68, 40, 30); }
            else if (k === 3) { c.fillStyle = "#3a3a3a"; c.beginPath(); c.moveTo(x + 22, y + 92); c.lineTo(x + 30, y + 40); c.lineTo(x + 38, y + 92); c.fill(); tete(72, 44, 14, "#e8c4a0", "#5a6a4a"); tete(72, 74, 14, "#e8c4a0", "#5a6a4a"); }
            else if (k === 4) { tete(42, 52, 20, "#e8c4a0"); tete(90, 46, 18, "#f0d0b0"); c.fillStyle = "#f8f8f8"; c.fillRect(x + 78, y + 14, 24, 22); }
            else if (k === 5) { c.fillStyle = "#3a2a1a"; c.fillRect(x + 58, y + 10, 12, 50); c.strokeStyle = "#5a5a5a"; c.lineWidth = 3; c.beginPath(); c.moveTo(x + 52, y + 30); c.lineTo(x + 76, y + 36); c.stroke(); tete(64, 72, 16, "#c88a5a"); c.fillStyle = "#d8d8e0"; c.beginPath(); c.moveTo(x + 84, y + 96); c.lineTo(x + 116, y + 82); c.lineTo(x + 86, y + 90); c.fill(); }
            else if (k === 6) { tete(92, 34, 13, "#e8c4a0", "#2a3a6a"); tete(92, 62, 13, "#e8c4a0"); tete(92, 88, 13, "#e8c4a0", "#1a2a5a"); c.fillStyle = "#f2f2f2"; c.fillRect(x + 82, y + 94, 20, 6); }
            else { tete(40, 64, 17, "#e8c4a0", "#2a2a3a"); tete(88, 64, 17, "#e8c4a0", "#8a7a6a"); c.fillStyle = "#e8d040"; c.beginPath(); c.arc(x + 64, y + 26, 14, 0, 7); c.fill(); c.fillStyle = "#c8201a"; c.beginPath(); c.arc(x + 60, y + 18, 5, 0, 7); c.arc(x + 70, y + 18, 5, 0, 7); c.fill(); }
            c.fillStyle = e; c.textAlign = "center"; let fs = 15; c.font = `bold ${fs}px ${serif}`; while (c.measureText(t).width > 112 && fs > 7) { fs--; c.font = `bold ${fs}px ${serif}`; } c.strokeStyle = "rgba(0,0,0,.6)"; c.lineWidth = 3; c.strokeText(t, x + 64, y + 112); c.fillText(t, x + 64, y + 112); }); }, 2, 1));
        cyl(1.0, 1.1, .35, vertM, cx, .18, cz, 20); cyl(.85, .85, 2.9, mat({ map: affT, roughness: .8 }), cx, 1.8, cz, 24); cyl(.9, .9, .1, vertM, cx, 3.3, cz, 24);
        const bT = tT(512, 48, (c, w, h) => { c.fillStyle = "#1f4a36"; c.fillRect(0, 0, w, h); for (let i = 0; i < 2; i++) { const x = i * w / 2; c.fillStyle = "#efe6c8"; c.beginPath(); c.roundRect(x + 30, 8, w / 2 - 60, 32, 8); c.fill(); c.fillStyle = "#141414"; c.font = "bold 22px Arial"; c.textAlign = "center"; c.fillText("SPECTACLES", x + w / 4, 32); } }, 1, 1);
        { const co = add(new THREE.CylinderGeometry(1.2, .92, .45, 24, 1, true), mat({ map: bT, roughness: .5, side: THREE.DoubleSide }), cx, 3.55, cz); void co; } cyl(1.22, 1.22, .08, vertM, cx, 3.8, cz, 24);
        const dome = add(new THREE.SphereGeometry(.85, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), mat({ map: tT(64, 64, (c, w, h) => { c.fillStyle = "#1f4a36"; c.fillRect(0, 0, w, h); c.strokeStyle = "#163a2a"; c.lineWidth = 2; for (let y = 0; y < h; y += 8) for (let x = (y / 8 % 2) * 4; x < w; x += 8) { c.beginPath(); c.arc(x, y, 4, 0, Math.PI); c.stroke(); } }, 6, 3), roughness: .5, metalness: .3 }), cx, 3.84, cz); dome.scale.y = 1.4;
        add(new THREE.ConeGeometry(.12, .7, 8), vertM, cx, 5.4, cz); add(new THREE.SphereGeometry(.08, 8, 6), vertM, cx, 5.8, cz); OBS.push([cx - 1.2, cx + 1.2, cz - 1.2, cz + 1.2]); }
  }
  /* (10.377) des bancs sur l'avenue, entre les petits sapins, tournés vers la chaussée ; on peut s'y asseoir */
  { const boisB = mat({ color: 0x5a3a22, roughness: .8 }), fonteB = mat({ color: 0x1e2620, metalness: .5, roughness: .5 }), lat = new THREE.BoxGeometry(.1, .045, 1.9), pied = new THREE.BoxGeometry(.5, .45, .07), dos = new THREE.BoxGeometry(.05, .5, .07);
    for (const s of [-1, 1]) for (let z = Z0 - 36; z > ZA + RE + 16; z -= PEU ? 64 : 32) { if (prèsMetro(s * 24, z, 4, 8) || (V.grandSapin && s * 24 === V.grandSapin[0] && Math.abs(z - V.grandSapin[1]) < 7)) continue;
      const g = new THREE.Group(); g.position.set(s * 24, TROT, z); g.rotation.y = s > 0 ? 0 : Math.PI; G.add(g); const P2 = (geo, m, x, y, zz, rz = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, zz); o.rotation.z = rz; g.add(o); };
      for (let i = 0; i < 4; i++) P2(lat, boisB, -.22 + i * .13, .46, 0); for (let i = 0; i < 3; i++) P2(lat, boisB, .22 + .07 * i, .62 + i * .13, 0, .2);
      for (const zz of [-.8, .8]) { P2(pied, fonteB, 0, .23, zz); P2(dos, fonteB, .27, .7, zz, .2); }
      OBS.push([s * 24 - .4, s * 24 + .4, z - 1, z + 1]); for (const zz of [-.5, .5]) (L.tabourets = L.tabourets || []).push([s * 24 - s * .05, z + zz, s > 0 ? -Math.PI / 2 : Math.PI / 2, .46]); } }
  /* (10.377) les fontaines de la Concorde illuminées le soir, été comme hiver : des projecteurs sous la margelle, l'or des vasques éclairé, les jets en lumière */
  { const lp = [], lc = [], pu = (x, y, z, c) => { lp.push(x, y, z); lc.push(c[0], c[1], c[2]); };
    for (const sx of [-1, 1]) { const fx = sx * 42, fz = OZ; for (const [r, y, n, c] of [[12.05, .98, 120, [1, .9, .66]], [11.6, .7, 80, [1, .42, .72]], [4.85, 5.28, 60, [1, .86, .5]], [2.6, 8.4, 36, [1, .86, .5]], [6.6, .72, 40, [1, .45, .75]]])
        for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; pu(fx + Math.cos(a) * r, y, fz + Math.sin(a) * r, c); }
      for (let i = 0; i < 40; i++) { const u = i / 40; pu(fx + (al() - .5) * .3, 9.9 + Math.sin(u * Math.PI) * 1.2, fz + (al() - .5) * .3, [.8, .95, 1]); } }
    const FL = points(lp, lc, PEU ? .4 : .34, true); G.add(FL); AMB.push(() => { FL.visible = !!L.nuit; }); }
  /* (10.377) les sols d'abord (avant le masque des trémies du métro) */
  G.traverse(o => { if (o.isMesh && o.geometry && o.geometry.type === "PlaneGeometry" && Math.abs(o.rotation.x + Math.PI / 2) < .01 && o.position.y < .2) o.renderOrder = -2; });
  /* (10.377) Noël devant les magasins, tout du long de l'avenue : des guirlandes en festons au-dessus des vitrines, des étoiles entre elles ; dans chaque vitrine, un petit sapin illuminé et des paquets-cadeaux */
  { const GV = new THREE.Group(); G.add(GV); HV.push(GV); const lp = [], lc = [], pu = (x, y, z, c) => { lp.push(x, y, z); lc.push(c[0], c[1], c[2]); }, WIN = [];
    for (const [s, zc, W] of FACADES) { const n = Math.max(3, Math.round(W / 2.75)), pas = W / n; for (let i = 0; i < n; i++) WIN.push([s, zc - W / 2 + pas * (i + .5), pas]);
      const xo = s * (XF - .3), y0 = TROT + 3.45; for (let i = 0; i < n; i++) { const za = zc - W / 2 + pas * i, k = 30; for (let j = 0; j <= k; j++) { const u = j / k; pu(xo, y0 - Math.sin(u * Math.PI) * .45, za + pas * u, j % 4 === 0 ? [1, .25, .2] : [1, .86, .55]); pu(xo - s * .05, y0 + 1.15 - Math.sin(u * Math.PI) * .3, za + pas * u, j % 3 === 0 ? [1, .78, .3] : [1, .95, .85]); if (j % 2 === 0) for (let h = 1; h <= 3; h++) pu(xo, y0 - Math.sin(u * Math.PI) * .45 - h * .2 * (1 + (j % 4) * .3), za + pas * u, [1, .9, .7]); }
        for (let j = 0; j < 10; j++) { const a = j / 10 * Math.PI * 2, r = j % 2 ? .12 : .28; pu(xo - s * .02, y0 + .25 + Math.sin(a) * r, za + Math.cos(a) * r, [1, .92, .6]); }
        for (let j = 0; j < 7; j++) pu(xo, y0 - .1 - j * .32, za + (j % 2 ? .05 : -.05), [1, .9, .65]); } }
    const nW = WIN.length, cone = new THREE.InstancedMesh(new THREE.ConeGeometry(.42, 1.5, 10), mat({ color: 0x1c4a2c, roughness: .9 }), nW), cad = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), mat({ color: 0xffffff, roughness: .6 }), nW * 3), m4 = new THREE.Matrix4(), cc = new THREE.Color(), PAQ = [0xb01820, 0xd8a838, 0x1e5a3a, 0xf2f0ea, 0x2a4a9a];
    WIN.forEach(([s, z, pas], i) => { const x = s * (XF + .55); m4.makeTranslation(x, TROT + .9, z); cone.setMatrixAt(i, m4);
      for (let j = 0; j < 22; j++) { const u = Math.random(), a = Math.random() * 6.283, r = (1 - u) * .4 + .03; pu(x + Math.cos(a) * r, TROT + .2 + u * 1.45, z + Math.sin(a) * r, j % 5 === 0 ? [1, .2, .2] : j % 5 === 1 ? [1, .8, .3] : [1, .95, .85]); }
      pu(x, TROT + 1.72, z, [1, .9, .4]);
      for (let j = 0; j < 3; j++) { const sz = .22 + ((i + j) % 3) * .08, dz = (j - 1) * Math.min(.55, pas * .22); m4.makeScale(sz, sz * .8, sz).setPosition(x - s * .25, TROT + sz * .4, z + dz + .35 * (j === 1 ? 0 : 1) * Math.sign(dz || 1)); cad.setMatrixAt(i * 3 + j, m4); cad.setColorAt(i * 3 + j, cc.setHex(PAQ[(i + j * 2) % PAQ.length])); } });
    cad.instanceColor.needsUpdate = true; GV.add(cone, cad, points(lp, lc, PEU ? .2 : .16, true)); }


  /* (10.378) la grande roue : le quai d'embarquement (l'escalier, la plate-forme, les rambardes dorées, le portique « GRANDE ROUE »), la caisse et son forain, le cercle jaune ;
     le tour : on s'assoit dans un siège, la roue nous monte tout en haut… et le siège se détache, file au-dessus des Champs-Élysées jusqu'à l'Arc de Triomphe, en fait le tour, et revient se raccrocher à la roue */
  L.regard360 = L.regard360 || ((yaw0 = 0, pit0 = 0) => { const R = { yaw: yaw0, pit: pit0 }, K = {}, cv = M.rendu.domElement, bor = (v) => Math.max(-1.35, Math.min(.9, v)); let gl = null, t0 = performance.now();
    const dn = (e) => { gl = [e.clientX, e.clientY]; }, mv = (e) => { if (!gl) return; R.yaw -= (e.clientX - gl[0]) * .006; R.pit = bor(R.pit - (e.clientY - gl[1]) * .004); gl = [e.clientX, e.clientY]; }, up = () => { gl = null; }, kd = (e) => { K[e.code] = true; }, ku = (e) => { K[e.code] = false; };
    cv.addEventListener("pointerdown", dn); addEventListener("pointermove", mv); addEventListener("pointerup", up); addEventListener("keydown", kd); addEventListener("keyup", ku);
    R.maj = () => { const t = performance.now(), dt = Math.min(.1, (t - t0) / 1000); t0 = t; let gx = 0, gy = 0;
      try { for (const g of (navigator.getGamepads ? navigator.getGamepads() : [])) { if (!g || !g.connected) continue; const a = (i) => { const v = g.axes[i] || 0; return Math.abs(v) < .2 ? 0 : (v - Math.sign(v) * .2) / .8; }; gx += a(2) + a(0); gy += a(3) + a(1); break; } } catch (e) {}
      gx += (K.ArrowRight || K.KeyD ? 1 : 0) - (K.ArrowLeft || K.KeyA || K.KeyQ ? 1 : 0); gy += (K.ArrowDown || K.KeyS ? 1 : 0) - (K.ArrowUp || K.KeyW || K.KeyZ ? 1 : 0);
      R.yaw -= Math.max(-1.5, Math.min(1.5, gx)) * dt * 1.8; R.pit = bor(R.pit - Math.max(-1.5, Math.min(1.5, gy)) * dt * 1.1); };
    R.dir = () => new THREE.Vector3(Math.sin(R.yaw) * Math.cos(R.pit), Math.sin(R.pit), Math.cos(R.yaw) * Math.cos(R.pit));
    R.fini = () => { cv.removeEventListener("pointerdown", dn); removeEventListener("pointermove", mv); removeEventListener("pointerup", up); removeEventListener("keydown", kd); removeEventListener("keyup", ku); }; return R; });
  L.__roue = V.roue; { const { ROUE, NAC, WX, WZ, HY, R } = V.roue, YQ = 1.5, ZQ0 = WZ - 1.1, ZQ1 = WZ - 6, EX = WX, EZ = ZQ1 - 5.3;
    const bois = mat({ color: 0x6a4428, roughness: .8 }), rougeQ = mat({ color: 0x8a1420, roughness: .6 }), orQ = new THREE.MeshStandardMaterial({ color: 0xd8b050, metalness: .8, roughness: .3 }), blancQ = mat({ color: 0xf2eee6, roughness: .5 });
    box(9, YQ, ZQ0 - ZQ1, rougeQ, WX, YQ / 2, (ZQ0 + ZQ1) / 2); box(9.1, .08, ZQ0 - ZQ1 + .1, bois, WX, YQ + .04, (ZQ0 + ZQ1) / 2);
    const NM = 8, RUN = .5; for (let i = 0; i < NM; i++) { const h = YQ * (NM - i) / NM; box(3, h, RUN, bois, WX, h / 2, ZQ1 - RUN * (i + .5)); }
    { const rb = (x0, z0, x1, z1, y0, y1) => { const a = new THREE.Vector3(x0, y0 + 1, z0), b = new THREE.Vector3(x1, y1 + 1, z1), d = b.clone().sub(a), m = new THREE.Mesh(new THREE.CylinderGeometry(.04, .04, d.length(), 6), orQ); m.position.copy(a).add(b).multiplyScalar(.5); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); G.add(m);
        for (let u = 0; u <= 1.001; u += 1 / Math.max(1, Math.round(d.length() / 1.1 * (b.distanceTo(a) / d.length())))) { const p = new THREE.Vector3(x0, 0, z0).lerp(new THREE.Vector3(x1, 0, z1), u), y = y0 + (y1 - y0) * u; cyl(.03, .03, 1, orQ, p.x, y + .5, p.z, 6); } };
      for (const sx of [-1, 1]) { rb(WX + sx * 4.45, ZQ1, WX + sx * 4.45, ZQ0, YQ, YQ); rb(WX + sx * 4.45, ZQ1, WX + sx * 1.5, ZQ1, YQ, YQ); rb(WX + sx * 1.5, ZQ1, WX + sx * 1.5, ZQ1 - RUN * NM, YQ, 0); } }
    { const t = tT(512, 128, (c, w, h) => { c.fillStyle = "#7a1020"; c.fillRect(0, 0, w, h); c.strokeStyle = "#e8c060"; c.lineWidth = 6; c.strokeRect(8, 8, w - 16, h - 16); c.fillStyle = "#fff4d8"; c.font = "bold 50px Georgia"; c.textAlign = "center"; c.fillText("★ GRANDE ROUE ★", w / 2, 86); }), pm = mat({ map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: .25 }); NUIT.push([pm, .25, .9]);
      for (const sx of [-1, 1]) cyl(.1, .12, 3.4, orQ, WX + sx * 1.6, YQ + 1.7, ZQ1, 10); const pa = new THREE.Mesh(new THREE.BoxGeometry(3.6, .9, .12), [orQ, orQ, orQ, orQ, pm, pm]); pa.position.set(WX, YQ + 3.5, ZQ1); G.add(pa);
      const lp = [], lc = []; for (let i = 0; i <= 40; i++) { const u = i / 40; lp.push(WX - 1.8 + 3.6 * u, YQ + 4.05, ZQ1 - .08); lc.push(1, .85, .5); } for (let i = 0; i <= 60; i++) { const u = i / 60; lp.push(WX - 4.45 + 8.9 * u, YQ + 1.05, ZQ0); lc.push(1, .9, .65); } G.add(points(lp, lc, .22, true)); }
    OBS.push([WX - 4.6, WX + 4.6, ZQ1 - .2, ZQ0 + .2], [WX - 1.65, WX + 1.65, ZQ1 - RUN * NM - .1, ZQ1]);
    // la caisse du forain, à côté de l'escalier ; le forain dedans, derrière sa vitre ; « TICKETS »
    { const KX = WX + 4.2, KZ = ZQ1 - 3.4, g = new THREE.Group(); g.position.set(KX, 0, KZ); g.rotation.y = -.35; G.add(g); const B = (w, h, d, m, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); g.add(o); return o; };
      B(2.2, 1.0, 1.8, rougeQ, 0, .5, 0); B(.12, 1.4, 1.8, blancQ, -1.04, 1.7, 0); B(.12, 1.4, 1.8, blancQ, 1.04, 1.7, 0); B(2.2, 1.4, .12, blancQ, 0, 1.7, .84); B(2.2, .12, .5, orQ, 0, 1.06, -.95);
      const toit = new THREE.Mesh(new THREE.ConeGeometry(1.75, .9, 4, 1), mat({ map: tT(128, 32, (c, w, h) => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? "#f4f0e6" : "#c8202a"; c.fillRect(i * 16, 0, 16, h); } }, 1, 1), roughness: .6 })); toit.rotation.y = Math.PI / 4; toit.position.y = 2.85; g.add(toit);
      const tk = tT(256, 64, (c, w, h) => { c.fillStyle = "#1e3a6a"; c.fillRect(0, 0, w, h); c.fillStyle = "#ffe08a"; c.font = "bold 40px Georgia"; c.textAlign = "center"; c.fillText("TICKETS", w / 2, 46); }), tm = mat({ map: tk, emissive: 0xffffff, emissiveMap: tk, emissiveIntensity: .3 }); NUIT.push([tm, .3, 1]); const pt = new THREE.Mesh(new THREE.PlaneGeometry(1.8, .45), tm); pt.position.set(0, 2.6, -.93); pt.rotation.y = Math.PI; g.add(pt);
      const v = personne3D({ taille: 1.74, peau: "#e8c4a0", ch: "#2a1a12", haut: "#7a1a20", bas: "#1a1a1c", chaussures: "#1a1a1a", coif: "court", pantalon: true }); v.position.set(0, .1, .1); v.rotation.y = Math.PI; g.add(v); v.userData.poser("debout", 0); v.userData.anime = true;
      const lp = [], lc = []; for (let i = 0; i <= 30; i++) { const a = i / 30 * Math.PI * 2; lp.push(KX + Math.cos(a) * 1.5, 2.45, KZ + Math.sin(a) * 1.5); lc.push(1, .86, .5); } G.add(points(lp, lc, .2, true));
      OBS.push([KX - 1.3, KX + 1.3, KZ - 1.2, KZ + 1.2]); }
    // le cercle jaune, au pied de l'escalier : « on peut y aller »
    const CJ = new THREE.Group(); CJ.position.set(EX, .06, EZ); CJ.renderOrder = 3; G.add(CJ); CJ.userData.dyn = true;
    { const RC = .95, an = new THREE.Mesh(new THREE.RingGeometry(RC - .07, RC, 48), new THREE.MeshBasicMaterial({ color: 0xf5b82e, transparent: true, opacity: .95, depthWrite: false, side: THREE.DoubleSide })), di = new THREE.Mesh(new THREE.CircleGeometry(RC - .07, 48), new THREE.MeshBasicMaterial({ color: 0xffe28a, transparent: true, opacity: .35, depthWrite: false, side: THREE.DoubleSide })), ha = new THREE.Mesh(new THREE.RingGeometry(RC, RC + .15, 48), new THREE.MeshBasicMaterial({ color: 0xffd25a, transparent: true, opacity: .45, depthWrite: false, side: THREE.DoubleSide }));
      for (const o of [an, di, ha]) { o.rotation.x = -Math.PI / 2; CJ.add(o); } AMB.push((tm) => { const b = .5 + .5 * Math.sin(tm / 420); ha.material.opacity = .25 + .35 * b; ha.scale.setScalar(1 + .06 * b); }); }
    // le tour
    let tour = null; const w = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), dirV = new THREE.Vector3(), OEIL = new THREE.Vector3(0, -1.42, -.05);
    const ETAPES = [[0, 30, OZ - 10], [0, 20, Z0 - 30], [6, 17, Z0 - 150], [0, 19, ZA + RE + 20], [-34, 25, ZA + 30], [-38, 30, ZA - 30], [0, 34, ZA - 52], [38, 30, ZA - 30], [34, 25, ZA + 30], [0, 30, ZA + RE + 40], [-6, 34, Z0 - 120], [0, 40, Z0 - 10], [0, 58, WZ - 50], [0, 66, WZ - 16]].map(p => new THREE.Vector3(...p)), VV = 24; let VOL = null, LV = 1;
    const monter = () => { const p = M && M.moiNum && M.gens.get(M.moiNum); if (!p || tour) return; let best = 0, bd = 1e9;
      NAC.forEach((n, i) => { const a = Math.atan2(n.position.y, n.position.x) + ROUE.rotation.z + Math.PI / 2, d = Math.abs(Math.atan2(Math.sin(a), Math.cos(a))); if (d < bd) { bd = d; best = i; } });
      const n = NAC[best], R3 = L.regard360(0, -.12), a0 = ROUE.rotation.z; p.g.visible = false; CJ.visible = false; V.roueV = .16; const SF = V.siegeRoue(); SF.scale.setScalar(1.35); SF.visible = false; SF.userData.dyn = true; scene.add(SF);
      tour = { p, ph: "monte", s: 0, base: new THREE.Vector3() };
      const fe = document.createElement("div"); fe.style.cssText = "position:absolute;left:50%;top:30%;transform:translate(-50%,-50%);z-index:60;text-align:center;pointer-events:none"; fe.innerHTML = "<div style='background:rgba(20,30,60,.82);color:#fff;padding:10px 18px;border-radius:12px;font:600 16px Lato,Arial,sans-serif'>🎡 Bien assis ? La roue démarre…<br><span style='font-weight:400;font-size:13px'>Glisse le doigt, la souris, les flèches ou les joysticks pour regarder autour</span></div>"; (M.ctx.conteneur || document.body).appendChild(fe); setTimeout(() => fe.remove(), 4500);
      let tP = performance.now(); const vue = (pos, yaw) => { R3.maj(); const d = R3.dir(); dirV.set(d.x, d.y, d.z).applyAxisAngle(up, yaw); M.camera.position.copy(pos); M.camera.lookAt(pos.clone().add(dirV)); };
      M.cine = { gel: true, fov: [66, 74], maj: () => { const t = performance.now(), dt = Math.min(.25, (t - tP) / 1000); tP = t; const T = tour;
          if (T.ph === "monte" || T.ph === "redescend") { n.updateWorldMatrix(true, false); w.copy(OEIL); n.localToWorld(w); vue(w, Math.PI); const tourne = Math.abs(ROUE.rotation.z - a0);
            if (T.ph === "monte" && tourne >= Math.PI) { T.ph = "vol"; T.s = 0; V.roueV = 0; n.getWorldPosition(T.base); VOL = new THREE.CatmullRomCurve3([T.base.clone(), T.base.clone().add(new THREE.Vector3(0, 2, -14)), ...ETAPES, T.base.clone().add(new THREE.Vector3(0, 1, -6)), T.base.clone()], false, "centripetal"); LV = VOL.getLength(); n.visible = false; SF.visible = true; }
            else if (T.ph === "redescend" && tourne >= Math.PI * 2) { V.roueV = null; R3.fini(); finCine(); scene.remove(SF); CJ.visible = true; p.g.position.set(EX, 0, EZ - 1.2); p.g.rotation.set(0, Math.PI, 0); p.cible = null; p.chemin = []; p.g.visible = true; try { envoyerWS({ t: "aller", x: EX, z: EZ - 1.2 }); } catch (e) {} placerCamera(true); tour = null; } return; }
          // le vol : le siège suit la courbe ; il ralentit au départ et à l'arrivée, il penche dans les virages
          const u0 = T.s / LV, v = VV * Math.min(1, .25 + u0 * 8, .25 + (1 - u0) * 8); T.s = Math.min(LV, T.s + v * dt); const u = T.s / LV, P = VOL.getPointAt(u), Tg = VOL.getTangentAt(Math.min(.999, u + .002)), yaw = Math.atan2(-Tg.x, -Tg.z);
          SF.position.copy(P); SF.rotation.set(0, yaw, 0); SF.updateMatrixWorld(true); w.copy(OEIL); SF.localToWorld(w); vue(w, yaw + Math.PI);
          if (u >= 1) { T.ph = "redescend"; SF.visible = false; n.visible = true; V.roueV = .16; } } }; };
    const a0c = L.actionLieu; L.actionLieu = (x, z, moi) => { const r = a0c && a0c(x, z, moi); if (r) return r; return !tour && Math.hypot(x - EX, z - EZ) < 1.6 ? { type: "lieu", id: "roue", label: "🎡 Monter dans la grande roue", faire: monter } : null; }; }

  /* (10.377) des clients aux terrasses des cafés de l'avenue, comme à Montmartre */
  { const PE = ["#f0c9a6", "#c78f62", "#e8bd95", "#8d5a3b", "#f6d6bc", "#6a4028"], HA = ["#2a3a5a", "#7a2a3a", "#3a3a40", "#e8e2d6", "#5a4636", "#2f5a4a", "#c8a040", "#1a1a1c", "#8a2a2a", "#4a5a7a"], pris = new Set();
    TERR.forEach((t, i) => { if (((i * 7919) % 104729) % 10 >= (PEU ? 3 : 6)) return; const [x, z, cap] = t, f = i % 2 === 1, m = personne3D({ taille: f ? 1.64 : 1.76, peau: PE[i % 6], ch: ["#2a1a12", "#5a3a22", "#141010", "#8a8a8a", "#e2c27a", "#a5532a"][i % 6], haut: HA[i % 10], bas: ["#26324e", "#2a2a30", "#3a3028", "#1a1a1c"][i % 4], chaussures: ["#1a1a1a", "#3a2418"][i % 2], coif: f ? (i % 3 ? "long" : "carre") : i % 5 ? "court" : "chauve", pantalon: !f || i % 3 === 0, robe: f && i % 3 !== 0, parle: i % 3 === 0 });
      m.position.set(x, TROT + .5 - m.userData.hipY, z); m.rotation.y = cap; m.userData.poser("assis", 0); scene.add(m); pris.add(x.toFixed(2) + "," + z.toFixed(2)); });
    if (L.tabourets) L.tabourets = L.tabourets.filter(([x, z]) => !pris.has(x.toFixed(2) + "," + z.toFixed(2))); }
  /* (10.375) la chaussée du rond-point de l'Étoile : l'asphalte, le trottoir et sa bordure, l'îlot de l'Arc ; et l'Arc doré, illuminé le soir */
  { const asph = mat({ color: 0x4a4b50, roughness: .92 }), bord = mat({ color: 0xb8b2a4, roughness: .8 }), g1 = new THREE.RingGeometry(31, RE - 9, 128, 1); g1.rotateX(-Math.PI / 2); add(g1, asph, 0, .1, ZA);
    for (const [r0, r1] of [[RE - 9, RE - 8.7], [30.7, 31]]) { const g = new THREE.RingGeometry(r0, r1, 128, 1); g.rotateX(-Math.PI / 2); add(g, bord, 0, .12, ZA); }
    const lb = mat({ color: 0xeeeeea, roughness: .7 }); for (const r of [RE - 33, RE - 20]) for (let a = 0; a < 6.283; a += 6 / r) { const g = new THREE.PlaneGeometry(.18, 3); g.rotateX(-Math.PI / 2); const m = add(g, lb, Math.sin(a) * r, .11, ZA + Math.cos(a) * r); m.rotation.y = a; }
    const vus = new Set(); G.traverse(o => { const m = o.material; if (!o.isMesh || !m || Array.isArray(m) || m.map !== V.pierreArc || vus.has(m)) return; vus.add(m); m.emissive = new THREE.Color(0xffa840); m.emissiveMap = V.pierreArc; m.emissiveIntensity = 0; m.needsUpdate = true; NUIT.push([m, 0, .45]); }); }
  /* ---------- où l'on peut marcher : l'avenue et ses trottoirs, la place de l'Étoile (pas dans les piles de l'Arc), la Concorde (pas dans les fontaines ni la grille de l'obélisque), la rue Royale ---------- */
  const dansArc = (x, z) => { const ax = Math.abs(x), az = Math.abs(z - ZA); return ax < 22.8 && az < 11.3 && ax > 7.0 && az > 4.0; };
  L.limites = (x, z) => { let ok = false;
    if (z <= Z0 + 2 && z >= ZA + RE - 14 && Math.abs(x) < XF - .7 && Math.hypot(x, z - ZA) > RE - 9) ok = true;
    else if (Math.hypot(x, z - ZA) < RE - 1.2) { if (Math.hypot(x, z - ZA) > RE - 9) ok = true; }   // (10.375 : autour de l'Étoile, seulement le trottoir — la chaussée du rond-point est aux voitures)
    else if (z > Z0 - 4 && z < CO.z1 - 1 && x > CO.x0 + .4 && x < CO.x1 - .5) ok = true;
    else if (x >= CO.x1 - 1 && x < CO.x1 + 240 && Math.abs(z - OZ) < 10.5) ok = true;
    if (!ok || dansArc(x, z)) return false;
    for (const o of OBS) if (o && x > o[0] && x < o[1] && z > o[2] && z < o[3]) { if (o[4] === "rond") { if (Math.hypot(x - o[5], z - o[6]) < o[7]) return false; continue; } return false; }
    return true; };
  L.hauteur = (x, z) => (z <= Z0 && z >= ZA + RE - 4 && Math.abs(x) > 14.1 && Math.abs(x) < XF) ? TROT : 0;
  /* (10.376) l'arrêt du bus 73, au milieu de l'avenue, de chaque côté : on vient aux Champs-Élysées en bus, et on en repart vers la caserne, Hauteville, le Rex ou Notre-Dame */
  { const zs = Math.round((Z0 + ZA + RE) / 2) + 22, DEST = [{ vers: "rue", nom: "Rue du Faubourg-Poissonnière (la caserne)", arrivee: [10, -4.7], yawA: 0 }, { vers: "grande", nom: "Rue d'Hauteville", arrivee: [-6, -154.6], yawA: Math.PI }, { vers: "rex", nom: "Bonne-Nouvelle (le Grand Rex)", arrivee: [-26, -10.2], yawA: 0 }, { vers: "notredame", nom: "Saint-Michel (Notre-Dame)", arrivee: [30, -31.8], yawA: 0 }];
    const BL = []; for (const s of [1, -1]) { busLigne(L, scene, { axeZ: true, ax: s * 14.7, az: zs, abri: [s * 15.0, zs, -s * Math.PI / 2], affiche: s > 0 ? "pere-noel" : "orangina", voie: s * 11.5, sens: s, x0: zs - s * 140, x1: zs + s * 160, dest: DEST }); BL.push(L.busL); OBS.push([s > 0 ? 15.1 : -16.4, s > 0 ? 16.4 : -15.1, zs - 2.1, zs + 2.1]); }
    L.arretCE = zs; AMB.push(() => { if (BL.some(B => B.phase !== "rien")) { const B = BL.find(B => B.phase !== "rien"); if (L.busL !== B) L.busL = B; return; } const moi = M && M.moiNum && M.gens.get(M.moiNum); if (!moi) return; const q = moi.g.position; L.busL = BL[q.x > 0 ? 0 : 1]; }); }
  { const inv = new THREE.MeshBasicMaterial({ visible: false }), pl = (x0, x1, z0, z1, y) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), inv); m.rotation.x = -Math.PI / 2; m.position.set((x0 + x1) / 2, y, (z0 + z1) / 2); scene.add(m); m.updateMatrixWorld(true); return m; };
    L.sol = pl(-XF, XF, ZA + RE - 4, Z0 + 2, .02); L.solsPlus = [pl(CO.x0, CO.x1, Z0, CO.z1, .05), pl(-RE, RE, ZA - RE, ZA + RE, .08)]; }
  L.depart = [24, ZA + RE + 20]; L.taille = 1.8; L.suivi = { d: 6.5, h: 3.6, av: 3, vy: 2 }; L.fov = [60, 74];
  L.zone = [-RE, CO.x1 + 240, ZA - RE, CO.z1]; L.cam = { pos: [24, 6, ZA + RE + 30], vise: [0, 4, ZA + RE + 100] }; L.sansMusique = true; L.loin = PEU ? 650 : 1000; L.dehorsNeige = null;

  /* ---------- (10.374) la musique de Noël : les chansons de Notre-Dame en mode neige (Michael Bublé), en boucle ; coupée quand on quitte l'avenue ---------- */
  { const a11 = L.anim; L.anim = (tm) => { try { a11 && a11(tm); } catch (e) {} if (!M || M.L !== L) return; const A2 = (window.__noelCE = window.__noelCE || (() => { const PL = [1, 2, 3, 4].map(i => `sons/notredame-noel-${i}.mp3?v=1`), au = Object.assign(new Audio(PL[0]), { loop: false, preload: "auto" }); au._k = 0;
        au.addEventListener("ended", () => { au._k = (au._k + 1) % PL.length; au.src = PL[au._k]; au.play().catch(() => {}); }); return au; })());
      if (window.mxArcadeOn) { if (!A2.paused) A2.pause(); return; }
      if (!M.hiver) { if (!A2.paused) { A2.volume = Math.max(0, A2.volume - .02); if (A2.volume < .02) A2.pause(); } return; }   /* (10.377) hors de l'hiver, pas de chansons de Noël : le bruit de la ville */
      if (A2.paused && !A2._essai && !A2._attente) { A2._essai = true; A2.volume = 0; A2.play().then(() => { A2._essai = false; }).catch(() => { A2._essai = false; A2._attente = true; }); }
      if (A2._attente && !A2._ecoute) { A2._ecoute = true; const go = () => { A2._attente = false; A2._ecoute = false; if (M && M.L === L) A2.play().catch(() => {}); removeEventListener("pointerdown", go); removeEventListener("keydown", go); }; addEventListener("pointerdown", go); addEventListener("keydown", go); }
      if (!A2.paused) try { const cv = window.__ndDuck ?? .35; A2.volume = Math.max(0, Math.min(1, A2.volume + Math.max(-.01, Math.min(.006, cv - A2.volume)))); } catch (e) {} };
    quitterLieu.add(() => { const A2 = window.__noelCE; if (A2) { A2.pause(); A2._attente = false; A2._essai = false; A2._ecoute = false; } }); }

  /* ---------- la fluidité : tout ce qui ne bouge pas est fondu, matière par matière ---------- */
  for (const o of HV.concat(ET)) o.userData.dyn = true;   // (10.377 : l'été / l'hiver — jamais fondus avec le reste)
  { const SG = new THREE.Group(); for (const o of [...G.children]) { if (o.userData.dyn || o.isLight || o.isSprite || o.isInstancedMesh || o.isPoints) continue; SG.add(o); } G.add(SG); try { fusionnerParMatiere(SG); } catch (e) { console.warn("fusion", e); } }

  /* ---------- la nuit, les lampes ; l'animation (les promeneurs, la flamme, l'eau) ---------- */
  { const N = (MOBILE || GPU_MODESTE) ? 5 : 8, POOL = []; for (let i = 0; i < N; i++) { const l = new THREE.PointLight(0xffd08a, 14, 16, 1.5); l.visible = false; scene.add(l); L.nuitObjets.push(l); POOL.push(l); }
    let nV = null, tp = 0; const a1 = L.anim; L.anim = (tm) => { try { a1 && a1(tm); } catch (e) {} const n = !!L.nuit; if (n !== nV) { nV = n; for (const [m, j, nn] of NUIT) m.emissiveIntensity = n ? nn : j; if (V.lumF) V.lumF.visible = n; }
      const dt = tp ? Math.min(.1, (tm - tp) / 1000) : 0; tp = tm; for (const f of AMB) try { f(tm, dt); } catch (e) {}
      const c = M && M.camera && M.camera.position; if (!c) return;
      if (n) { const pr = LAMPES.map(p => [p, (p[0] - c.x) ** 2 + (p[2] - c.z) ** 2]).sort((a, b) => a[1] - b[1]); POOL.forEach((l, i) => { const p = pr[i]; if (p && p[1] < 3600) { l.visible = true; l.position.set(p[0][0], p[0][1], p[0][2]); } else l.visible = false; }); } else POOL.forEach(l => { l.visible = false; });
      if (V.flamme) { const f = .8 + Math.sin(tm / 90) * .15 + Math.sin(tm / 37) * .08; V.flamme[0].intensity = 8 * f; V.flamme[1].scale.set(1, f, 1); }
      const R2 = ((MOBILE || GPU_MODESTE) ? 45 : 80) ** 2;
      for (const W of MARCH) { const m = W.m, d2c = (m.position.x - c.x) ** 2 + (m.position.z - c.z) ** 2; m.visible = d2c < R2 * 4;
        const [tx0, tz] = W.R[W.i], tx = tx0 + W.dx, dx = tx - m.position.x, dz = tz - m.position.z, d = Math.hypot(dx, dz); if (d < .4) { W.i = (W.i + 1) % W.R.length; continue; }
        const v = Math.min(d, W.v * dt); m.position.x += dx / d * v; m.position.z += dz / d * v; m.position.y = L.hauteur(m.position.x, m.position.z); m.rotation.y = Math.atan2(dx, dz); if (d2c < R2) m.userData.poser("marche", tm * W.v / 1.2); } }; }
}
({ construireChamps })
