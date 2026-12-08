/* (10.387) Le Nautilus du capitaine Nemo — d'après Jules Verne : la sortie de la Seine devant Notre-Dame, puis (à venir) le salon, la descente, l'Atlantide, le Kraken.
   Chargé par la matrice (chargerMonde), exécuté chez elle. */
/* le Nautilus : un long fuseau de tôles rivetées, l'éperon, la plate-forme, la cage du timonier, le fanal, les panneaux du salon, l'hélice */
function nautilus3D() {
  const g = new THREE.Group(), L = 26, R = 2.3;   // (longueur, rayon au maître-couple)
  // --- la texture de la coque : tôles de cuivre rivetées, rouille et vert-de-gris ; le ventre plus sombre
  const cv = document.createElement("canvas"); cv.width = 2048; cv.height = 512; const c = cv.getContext("2d");
  // (u : autour de la coque → x de la toile ; v : le long → y)
  const gr = c.createLinearGradient(0, 0, 2048, 0);
  for (const [u, col] of [[0, "#2a2622"], [.18, "#3a2c22"], [.3, "#7a4426"], [.4, "#a8602f"], [.5, "#c27440"], [.6, "#a8602f"], [.7, "#7a4426"], [.82, "#3a2c22"], [1, "#2a2622"]]) gr.addColorStop(u, col);   // (u=0 : le ventre, en fer sombre ; u=.5 : le dos, en cuivre)
  c.fillStyle = gr; c.fillRect(0, 0, 2048, 512);
  const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  for (let i = 0; i < 2600; i++) { const x = rnd() * 2048, y = rnd() * 512, r = 2 + rnd() * 18; c.fillStyle = rnd() < .5 ? `rgba(60,30,14,${.05 + rnd() * .12})` : rnd() < .5 ? `rgba(200,120,70,${.04 + rnd() * .1})` : `rgba(70,120,96,${.03 + rnd() * .08})`; c.beginPath(); c.ellipse(x, y, r, r * (.4 + rnd()), rnd() * 3, 0, 7); c.fill(); }
  for (let i = 0; i < 260; i++) { const x = rnd() * 2048, y = rnd() * 512; c.strokeStyle = `rgba(40,22,12,${.15 + rnd() * .2})`; c.lineWidth = 1 + rnd() * 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (rnd() - .5) * 6, y + 10 + rnd() * 40); c.stroke(); }   // (coulures)
  c.strokeStyle = "rgba(30,16,8,.75)"; c.lineWidth = 3;
  for (let y = 0; y <= 512; y += 32) { c.beginPath(); c.moveTo(0, y); c.lineTo(2048, y); c.stroke(); }
  for (let y = 0; y < 512; y += 32) for (let x = (y / 32 % 2) * 48; x < 2048; x += 96) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 32); c.stroke(); }
  for (let y = 0; y <= 512; y += 32) for (let x = 0; x < 2048; x += 12) { c.fillStyle = "rgba(255,210,160,.35)"; c.beginPath(); c.arc(x + 1, y + 4, 1.8, 0, 7); c.fill(); c.fillStyle = "rgba(25,12,6,.6)"; c.beginPath(); c.arc(x + 1.6, y + 4.6, 1.4, 0, 7); c.fill(); }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.wrapS = THREE.RepeatWrapping;
  // (relief : les tôles et les rivets)
  const cb = document.createElement("canvas"); cb.width = 2048; cb.height = 512; const b = cb.getContext("2d"); b.fillStyle = "#808080"; b.fillRect(0, 0, 2048, 512);
  b.strokeStyle = "#404040"; b.lineWidth = 4; for (let y = 0; y <= 512; y += 32) { b.beginPath(); b.moveTo(0, y); b.lineTo(2048, y); b.stroke(); } for (let y = 0; y < 512; y += 32) for (let x = (y / 32 % 2) * 48; x < 2048; x += 96) { b.beginPath(); b.moveTo(x, y); b.lineTo(x, y + 32); b.stroke(); }
  b.fillStyle = "#e0e0e0"; for (let y = 0; y <= 512; y += 32) for (let x = 0; x < 2048; x += 12) { b.beginPath(); b.arc(x + 1, y + 4, 2.2, 0, 7); b.fill(); }
  const bump = new THREE.CanvasTexture(cb); bump.wrapS = THREE.RepeatWrapping;
  const mCoque = new THREE.MeshStandardMaterial({ map: tex, bumpMap: bump, bumpScale: 1.2, metalness: .5, roughness: .55, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: .3 });   /* (la nuit, le cuivre se lit quand même) */
  const mCuivre = new THREE.MeshStandardMaterial({ color: 0x9a5a34, metalness: .7, roughness: .45, emissive: 0x4a2410, emissiveIntensity: .5 }), mLaiton = new THREE.MeshStandardMaterial({ color: 0xc8a050, metalness: .9, roughness: .3, emissive: 0x5a4010, emissiveIntensity: .5 }),
    mFer = new THREE.MeshStandardMaterial({ color: 0x2c2826, metalness: .6, roughness: .6 }), mVitre = new THREE.MeshStandardMaterial({ color: 0xffd890, emissive: 0xffb850, emissiveIntensity: 1.4, metalness: .2, roughness: .2 }),
    mVerre = new THREE.MeshStandardMaterial({ color: 0x1a2a2a, metalness: .9, roughness: .1, emissive: 0x2a2010, emissiveIntensity: .4 });
  // --- la coque : un fuseau (profil le long de y, puis couché le long de x ; l'avant vers +x)
  const pr = []; const N = 60; for (let i = 0; i <= N; i++) { const u = i / N, y = (u - .5) * L; let r = R * Math.pow(Math.sin(Math.PI * Math.pow(u, .92)), .62); if (u > .8) r *= 1 - (u - .8) * 1.2; pr.push(new THREE.Vector2(Math.max(.02, r), y)); }
  const coque = new THREE.Mesh(new THREE.LatheGeometry(pr, 64), mCoque); coque.rotation.z = -Math.PI / 2; coque.rotation.x = Math.PI / 2; g.add(coque);   // (u=0 de la toile en haut)
  const rayon = (x) => { const u = x / L + .5; if (u <= 0 || u >= 1) return 0; let r = R * Math.pow(Math.sin(Math.PI * Math.pow(u, .92)), .62); if (u > .8) r *= 1 - (u - .8) * 1.2; return r; };
  // les cerclages de laiton
  for (const x of [-9, -5, 0, 5, 8.5]) { const r = rayon(x); const t = new THREE.Mesh(new THREE.TorusGeometry(r + .02, .06, 8, 64), mCuivre); t.rotation.y = Math.PI / 2; t.position.x = x; g.add(t); }
  // --- l'éperon, à l'avant
  const ep = new THREE.Mesh(new THREE.ConeGeometry(.32, 4.2, 12), mFer); ep.rotation.z = -Math.PI / 2; ep.position.x = L / 2 + 1.7; g.add(ep);
  const col = new THREE.Mesh(new THREE.CylinderGeometry(.38, .5, .8, 14), mLaiton); col.rotation.z = Math.PI / 2; col.position.x = L / 2 - .1; g.add(col);
  // la quille, avec ses dents de scie sous le ventre (l'éperon se prolonge)
  /* (10.406) la quille s'interrompt autour de la trappe du sas, sous le ventre : on voit la trappe, fermée, à chaque passage du Nautilus */
  const quilleG = (x0, x1, n) => { const qs = new THREE.Shape(); qs.moveTo(x0, -rayon(x0) + .25); for (let i = 0; i <= n; i++) { const x = x0 + i * (x1 - x0) / n; qs.lineTo(x, -rayon(x) - (i === 0 || i === n ? .05 : .3 + (i % 2) * .28)); } for (let i = n; i >= 0; i--) { const x = x0 + i * (x1 - x0) / n; qs.lineTo(x, -rayon(x) + .25); } return new THREE.ExtrudeGeometry(qs, { depth: .14, bevelEnabled: false }); };
  const quille = new THREE.Group(); for (const [a, b, n] of [[-L * .36, -.4, 10], [2.8, L * .4, 6]]) { const q = new THREE.Mesh(quilleG(a, b, n), mFer); q.position.z = -.07; quille.add(q); } g.add(quille);
  const sasB = new THREE.Group(); sasB.position.set(1.2, -rayon(1.2) + .03, 0); g.add(sasB);
  { const an = new THREE.Mesh(new THREE.TorusGeometry(.95, .09, 10, 40), mLaiton); an.rotation.x = Math.PI / 2; an.scale.set(1.35, 1, 1); sasB.add(an);
    const pg = new THREE.CircleGeometry(.92, 36); pg.scale(1.35, 1, 1); const po = new THREE.Mesh(pg, new THREE.MeshStandardMaterial({ color: 0x6a4a30, metalness: .7, roughness: .4, side: THREE.DoubleSide })); po.rotation.x = Math.PI / 2; po.position.y = -.05; sasB.add(po);
    for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2, b = new THREE.Mesh(new THREE.SphereGeometry(.05, 6, 5), mLaiton); b.position.set(Math.cos(a) * 1.15, -.05, Math.sin(a) * .8); sasB.add(b); }
    const vo = new THREE.Mesh(new THREE.TorusGeometry(.3, .04, 8, 20), mLaiton); vo.position.y = -.08; vo.rotation.x = Math.PI / 2; sasB.add(vo); for (let k = 0; k < 3; k++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, .6, 6), mLaiton); r.rotation.set(0, k * Math.PI / 3, Math.PI / 2); r.position.y = -.08; sasB.add(r); } }
  // --- la plate-forme, sur le dos : un pont de bois avec sa rambarde
  const mBois = new THREE.MeshStandardMaterial({ color: 0x4a3626, roughness: .9 });
  const pont = new THREE.Mesh(new THREE.BoxGeometry(11, .16, 1.9), mBois); pont.position.set(-.5, R - .05, 0); g.add(pont);
  { const ca = new THREE.Mesh(new THREE.BoxGeometry(11.4, 1.3, 1.62), mCuivre); ca.position.set(-.5, R - .78, 0); g.add(ca); const cb = new THREE.Mesh(new THREE.CylinderGeometry(.97, 1.08, 1.3, 24), mCuivre); cb.position.set(5.6, R - .72, 0); g.add(cb); const cf = new THREE.Mesh(new THREE.CylinderGeometry(.55, .7, 1.2, 18), mCuivre); cf.position.set(-6.6, R - .75, 0); g.add(cf); }   /* (10.389 : le caisson sous le pont, la cage et le fanal : ils reposent sur la coque, plus de jour dessous) */
  for (const z of [-.95, .95]) { const rb = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 11, 6), mLaiton); rb.rotation.z = Math.PI / 2; rb.position.set(-.5, R + .7, z); g.add(rb); for (let x = -5.8; x <= 4.9; x += 1.1) { const pt = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, .7, 6), mLaiton); pt.position.set(x, R + .37, z); g.add(pt); } }
  // --- la cage du timonier, à l'avant de la plate-forme : une petite tour aux hublots lenticulaires
  const cage = new THREE.Group(); cage.position.set(5.6, R - .1, 0); g.add(cage);
  const ct = new THREE.Mesh(new THREE.CylinderGeometry(.75, .95, 1.5, 24), mCuivre); ct.position.y = .75; cage.add(ct);
  const dome = new THREE.Mesh(new THREE.SphereGeometry(.76, 24, 12, 0, 6.3, 0, Math.PI / 2), mCuivre); dome.position.y = 1.5; cage.add(dome);
  for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; const h = new THREE.Mesh(new THREE.CircleGeometry(.2, 20), mVitre); h.position.set(Math.cos(a) * .79, 1.05, Math.sin(a) * .79); h.lookAt(Math.cos(a) * 5, 1.05, Math.sin(a) * 5); cage.add(h);
    const fr = new THREE.Mesh(new THREE.TorusGeometry(.21, .04, 6, 20), mLaiton); fr.position.copy(h.position); fr.quaternion.copy(h.quaternion); cage.add(fr); }
  // --- le fanal, à l'arrière : la grande lumière
  const fanal = new THREE.Group(); fanal.position.set(-6.6, R - .2, 0); g.add(fanal);
  const fb = new THREE.Mesh(new THREE.CylinderGeometry(.55, .75, 1.1, 20), mCuivre); fb.position.y = .55; fanal.add(fb);
  const lent = new THREE.Mesh(new THREE.SphereGeometry(.46, 20, 14), mVitre); lent.position.y = 1.2; fanal.add(lent);
  const cap = new THREE.Mesh(new THREE.ConeGeometry(.55, .5, 20), mCuivre); cap.position.y = 1.75; fanal.add(cap);
  // --- les panneaux du salon : deux grandes baies ovales de chaque côté, cerclées de laiton
  for (const s of [1, -1]) for (const x of [-1.6, 1.8]) { const r = rayon(x), y = .2, z = Math.sqrt(Math.max(0, r * r - y * y)) * s;
    const ov = new THREE.Group(); ov.position.set(x, y, z); ov.lookAt(x, y, z * 3); g.add(ov);
    const v = new THREE.Mesh(new THREE.CircleGeometry(.62, 40), mVitre); v.scale.set(1.5, 1, 1); v.position.z = .04; ov.add(v);
    const f = new THREE.Mesh(new THREE.TorusGeometry(.64, .08, 10, 48), mLaiton); f.scale.set(1.5, 1, 1); f.position.z = .06; ov.add(f);
    for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2; const bo = new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 6), mLaiton); bo.position.set(Math.cos(a) * .64 * 1.5, Math.sin(a) * .64, .12); ov.add(bo); }
    for (let k = 1; k < 4; k++) { const ba = new THREE.Mesh(new THREE.BoxGeometry(.04, 1.2, .04), mLaiton); ba.position.set((k - 2) * .45, 0, .08); ba.scale.y = Math.sqrt(1 - Math.pow((k - 2) * .45 / .93, 2)); ov.add(ba); } }
  // les hublots de la coursive, en file
  for (const s of [1, -1]) for (let x = -8; x <= 8; x += 1.4) { if (Math.abs(x + 1.6) < 1.3 || Math.abs(x - 1.8) < 1.3) continue; const r = rayon(x), y = .95, z = Math.sqrt(Math.max(0, r * r - y * y)) * s; if (r < 1.2) continue;
    const h = new THREE.Mesh(new THREE.CircleGeometry(.13, 16), mVitre); h.position.set(x, y, z); h.lookAt(x, y * 2, z * 3); h.translateZ(.02); g.add(h); const f = new THREE.Mesh(new THREE.TorusGeometry(.14, .03, 6, 16), mLaiton); f.position.copy(h.position); f.quaternion.copy(h.quaternion); g.add(f); }
  // --- l'arrière : les gouvernails en croix et l'hélice à quatre pales
  const ax = -L / 2 + 1.2; for (const [ry, sc] of [[0, 1], [Math.PI / 2, .8]]) { const sh = new THREE.Shape(); sh.moveTo(0, -1.8); sh.lineTo(-1.6, -1.2); sh.lineTo(-1.8, 0); sh.lineTo(-1.6, 1.2); sh.lineTo(0, 1.8); sh.lineTo(.6, 0); sh.lineTo(0, -1.8);
    const gv = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: .1, bevelEnabled: false }), mCuivre); gv.position.set(ax, 0, -.05); gv.rotation.x = ry; gv.scale.set(1, sc, 1); g.add(gv); }
  const hel = new THREE.Group(); hel.position.x = -L / 2 - .5; g.add(hel);
  const moy = new THREE.Mesh(new THREE.SphereGeometry(.28, 14, 10), mLaiton); moy.scale.x = 1.6; hel.add(moy);
  for (let k = 0; k < 4; k++) { const p = new THREE.Mesh(new THREE.SphereGeometry(.5, 12, 8), mLaiton); p.scale.set(.12, 1.6, .55); p.position.y = .8; const pv = new THREE.Group(); pv.rotation.x = k * Math.PI / 2; p.rotation.y = .5; pv.add(p); hel.add(pv); }
  // --- les ailerons de plongée, à l'avant
  for (const s of [1, -1]) { const a = new THREE.Mesh(new THREE.BoxGeometry(1.2, .08, 1.1), mCuivre); a.position.set(7.5, -.6, s * (rayon(7.5) + .4)); g.add(a); }
  // --- la trappe, sur la plate-forme (elle s'ouvre)
  const tr = new THREE.Group(); tr.position.set(1.6, R + .04, -.45); g.add(tr);
  const col2 = new THREE.Mesh(new THREE.CylinderGeometry(.5, .5, .2, 24), mLaiton); col2.position.set(0, .06, .45); g.add(col2); col2.position.add(tr.position).sub(new THREE.Vector3(0, 0, 0)); col2.position.set(1.6, R + .1, 0);
  const trap = new THREE.Mesh(new THREE.CylinderGeometry(.46, .46, .08, 24), mCuivre); trap.position.set(0, .14, .45); tr.add(trap);
  const vol = new THREE.Mesh(new THREE.TorusGeometry(.2, .03, 6, 16), mLaiton); vol.rotation.x = Math.PI / 2; vol.position.set(0, .2, .45); tr.add(vol);
  const trou = new THREE.Mesh(new THREE.CircleGeometry(.44, 24), new THREE.MeshStandardMaterial({ color: 0xffc070, emissive: 0xffa040, emissiveIntensity: 1.2 })); trou.rotation.x = -Math.PI / 2; trou.position.set(1.6, R + .205, 0); g.add(trou);
  g.userData = { trappe: tr, helice: hel, fanal: lent, vitre: mVitre, trou, sasB, ouvrir: (u) => { tr.rotation.x = -u * 1.9; }, anime: (t) => { hel.rotation.x = t * 3; } };
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g; }
/* le capitaine Nemo (un personnage à nous, d'après le livre) : grand, droit ; cheveux et barbe noirs, striés de gris ; la longue vareuse bleu nuit à double rangée de boutons de laiton, col montant ;
   la casquette de marin, son insigne doré en forme de coquille de nautile ; la longue-vue de laiton à la main */
function fabNemo() {
  const T = 1.86, N = personne3D({ taille: T, peau: "#d9ab86", ch: "#16120f", coif: "court", haut: "#16203a", bas: "#141a2c", chaussures: "#0a0a0c", pantalon: true }), P = N.userData.parts; N.userData.anime = true;
  const r = T * .062, tr = T * .3, M3 = (o) => new THREE.MeshStandardMaterial({ roughness: .8, ...o });
  const O = (geo, m, par, x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.scale.set(sx, sy, sz); o.castShadow = true; par.add(o); return o; };
  const H = P.tete, noirP = M3({ color: 0x1a1512, roughness: .9 }), grisP = M3({ color: 0x5a5450, roughness: .9 }), laiton = M3({ color: 0xd2a640, metalness: .85, roughness: .3 }), bleu = P.buste.children[0].material;
  // le visage : comme les autres héros du jeu — les yeux en deux points noirs brillants, un nez rond ; mais le regard grave (les sourcils droits, épais)
  H.children.forEach(o => { if (!o.isMesh || !o.material || !o.material.color) return; const hx = o.material.color.getHex(); if (hx === 0xffffff || hx === new THREE.Color("#1a120c").getHex() || o.geometry.type === "TorusGeometry") o.visible = false; });
  for (const sx of [-1, 1]) { O(new THREE.SphereGeometry(r * .12, 12, 10), M3({ color: 0x0c0a0a, roughness: .15 }), H, sx * r * .33, r * .1, r * .9); O(new THREE.SphereGeometry(r * .035, 6, 5), M3({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: .6 }), H, sx * r * .33 + r * .04, r * .15, r * 1.0);
    O(new THREE.BoxGeometry(r * .42, r * .1, r * .1), noirP, H, sx * r * .34, r * .32, r * .9, 0, 0, sx * .12); }   // (les sourcils noirs, droits)
  O(new THREE.SphereGeometry(r * .15, 10, 8), M3({ color: 0xc8906c, roughness: .8 }), H, 0, -r * .08, r * 1.0);   // (le nez)
  // la barbe noire, taillée court et carrée, striée de gris ; la moustache
  const barbe = O(new THREE.SphereGeometry(r * .62, 18, 12, 0, Math.PI * 2, Math.PI * .35, Math.PI * .65), noirP, H, 0, -r * .25, r * .22, 0, 0, 0, 1.12, 1.18, 1.0);
  O(new THREE.SphereGeometry(r * .3, 12, 10), grisP, H, 0, -r * .92, r * .5, 0, 0, 0, 1.1, .7, .7);
  for (const sx of [-1, 1]) O(new THREE.CapsuleGeometry(r * .1, r * .3, 4, 8), noirP, H, sx * r * .2, -r * .3, r * .95, 0, 0, sx * (Math.PI / 2 + .35));
  O(new THREE.BoxGeometry(r * .3, r * .05, r * .05), M3({ color: 0x5a2a24 }), H, 0, -r * .48, r * .96);   // (la bouche, serrée)
  for (const sx of [-1, 1]) O(new THREE.BoxGeometry(r * .12, r * .5, r * .2), grisP, H, sx * r * .92, r * .12, r * .1);   // (les tempes grises)
  // la casquette : le bandeau bleu nuit, le dessus plat, la visière vernie, le galon doré et l'insigne (une coquille de nautile)
  const kep = new THREE.Group(); kep.position.set(0, r * .78, 0); H.add(kep);
  O(new THREE.CylinderGeometry(r * 1.02, r * .98, r * .42, 28), M3({ color: 0x141a30, roughness: .6 }), kep, 0, 0, 0);
  O(new THREE.CylinderGeometry(r * 1.18, r * 1.04, r * .14, 28), M3({ color: 0x141a30, roughness: .6 }), kep, 0, r * .26, -r * .05, -.08);
  O(new THREE.CylinderGeometry(r * 1.03, r * 1.03, r * .07, 28), laiton, kep, 0, -r * .12, 0);
  const vis = O(new THREE.CylinderGeometry(r * .95, r * .95, r * .04, 24, 1, false, -Math.PI / 2, Math.PI), M3({ color: 0x050508, roughness: .15, metalness: .3 }), kep, 0, -r * .2, r * .25, .22); vis.scale.set(1, 1, .75);
  { const tx = new THREE.CanvasTexture(toile(128, 128, (c) => { c.clearRect(0, 0, 128, 128); c.strokeStyle = "#f2cf64"; c.lineWidth = 9; c.lineCap = "round"; c.beginPath(); for (let a = 0; a < 15; a += .1) { const rr = 5 + a * 3.6; a ? c.lineTo(64 + Math.cos(a) * rr, 64 + Math.sin(a) * rr) : c.moveTo(64 + rr, 64); } c.stroke(); c.lineWidth = 5; c.beginPath(); c.arc(64, 64, 58, 0, 7); c.stroke(); })); tx.colorSpace = THREE.SRGBColorSpace;
    const ins = new THREE.Mesh(new THREE.PlaneGeometry(r * .5, r * .5), new THREE.MeshStandardMaterial({ map: tx, transparent: true, metalness: .7, roughness: .3, emissive: 0x403010 })); ins.position.set(0, r * .02, r * 1.03); kep.add(ins); }
  H.children.forEach(o => { if (o !== kep && o.isMesh && o.material && o.material.color && o.material.color.getHex() === new THREE.Color("#16120f").getHex() && o.position.y > r * .5) o.visible = false; });   // (les cheveux du dessus : sous la casquette)
  H.scale.setScalar(1.2); H.position.y += r * .2;
  // la vareuse : le col montant, la double rangée de boutons, les épaulettes discrètes, les basques jusqu'à mi-cuisse
  P.buste.children[0].scale.set(1.12, 1, .8);
  const col = O(new THREE.CylinderGeometry(T * .034, T * .04, T * .05, 14, 1, true), bleu, P.buste, 0, tr + T * .005, 0); col.material = bleu.clone(); col.material.side = THREE.DoubleSide;
  for (let k = 0; k < 5; k++) for (const sx of [-1, 1]) O(new THREE.SphereGeometry(T * .007, 8, 6), laiton, P.buste, sx * T * .026, tr * (.26 + k * .14), T * .064);
  for (const sx of [-1, 1]) { O(new THREE.BoxGeometry(T * .06, T * .012, T * .05), bleu, P.buste, sx * T * .08, tr * .98, 0); O(new THREE.BoxGeometry(T * .058, T * .004, T * .052), laiton, P.buste, sx * T * .08, tr * .98 + T * .008, 0); }
  const bq = O(new THREE.CylinderGeometry(T * .088, T * .112, T * .2, 22, 1, true, .4, Math.PI * 2 - .8), bleu, P.buste, 0, -T * .07, 0, 0, 0, 0, 1.05, 1, .84); bq.material = bleu.clone(); bq.material.side = THREE.DoubleSide;
  O(new THREE.CylinderGeometry(T * .1, T * .102, T * .02, 20, 1, true), M3({ color: 0x0c0c10, roughness: .5 }), P.buste, 0, T * .015, 0, 0, 0, 0, 1.08, 1, .82).material.side = THREE.DoubleSide;
  for (const A of P.bras) { const av = A.c.children.find(o => o.geometry && o.geometry.type === "CapsuleGeometry"); if (av) av.material = bleu; }
  // la longue-vue, dans la main droite
  { const A = P.bras[1], lv = new THREE.Group(); lv.position.set(0, -T * .2, T * .02); A.c.add(lv); O(new THREE.CylinderGeometry(T * .012, T * .014, T * .16, 12), laiton, lv, 0, 0, 0); O(new THREE.CylinderGeometry(T * .015, T * .015, T * .03, 12), M3({ color: 0x3a2414 }), lv, 0, -T * .03, 0); N.userData.longueVue = lv; }
  return N; }
/* (10.394) le salon victorien : la mappemonde et le globe d'époque (dessinés ici, d'après les cartes anciennes), les plans du Nautilus encadrés,
   le grand orgue sculpté, la rosace de fer qui ferme la baie, les rideaux de velours, le tapis d'Orient, les fauteuils, les appliques, le lustre */
// les continents, en gros (longitude, latitude) : assez pour une carte ancienne
const nCONT = [
  [[-168, 66], [-160, 70], [-140, 70], [-120, 72], [-95, 72], [-80, 68], [-65, 60], [-56, 52], [-66, 45], [-70, 42], [-76, 35], [-81, 31], [-80, 25], [-84, 30], [-90, 29], [-97, 26], [-97, 21], [-92, 18], [-87, 21], [-88, 15], [-83, 10], [-79, 8], [-86, 12], [-92, 15], [-105, 20], [-110, 23], [-115, 30], [-118, 34], [-124, 40], [-124, 48], [-133, 56], [-150, 60], [-160, 58], [-165, 62]],
  [[-79, 8], [-75, 11], [-62, 10], [-51, 4], [-35, -6], [-39, -14], [-41, -22], [-48, -26], [-53, -33], [-58, -38], [-65, -42], [-68, -52], [-72, -54], [-75, -48], [-73, -38], [-71, -28], [-70, -18], [-76, -14], [-81, -5], [-80, 1]],
  [[-10, 36], [-9, 43], [-2, 44], [-5, 48], [2, 51], [8, 54], [10, 58], [5, 62], [14, 68], [25, 71], [40, 68], [60, 70], [80, 73], [105, 77], [130, 72], [160, 70], [180, 68], [178, 62], [163, 60], [157, 51], [142, 54], [140, 46], [130, 42], [126, 37], [122, 31], [120, 24], [110, 20], [108, 12], [104, 2], [100, 8], [98, 16], [92, 22], [87, 21], [80, 15], [77, 8], [72, 20], [67, 25], [57, 26], [50, 30], [56, 25], [59, 22], [52, 16], [43, 12], [35, 28], [34, 31], [36, 36], [27, 37], [26, 40], [23, 36], [20, 40], [14, 45], [16, 39], [12, 44], [8, 44], [3, 43], [-1, 37], [-6, 36]],
  [[-17, 21], [-16, 12], [-8, 4], [5, 5], [9, 3], [10, -3], [13, -10], [12, -18], [15, -27], [18, -34], [25, -34], [32, -29], [35, -22], [40, -15], [40, -5], [44, 2], [51, 11], [43, 12], [38, 18], [33, 28], [32, 31], [20, 32], [11, 37], [0, 36], [-6, 35], [-10, 30]],
  [[114, -22], [114, -34], [118, -35], [124, -33], [131, -31], [138, -35], [146, -39], [150, -37], [153, -28], [153, -24], [145, -15], [142, -11], [136, -12], [131, -12], [126, -14], [122, -18]],
  [[-50, 60], [-42, 60], [-20, 70], [-18, 78], [-30, 83], [-55, 82], [-70, 78], [-58, 72], [-52, 66]],
  [[-180, -72], [-120, -74], [-60, -66], [0, -70], [60, -67], [120, -66], [180, -72], [180, -90], [-180, -90]],
  [[44, -25], [47, -15], [50, -15], [47, -25]], [[130, 31], [134, 34], [141, 41], [141, 36], [135, 33]], [[-6, 50], [2, 51], [0, 55], [-4, 58], [-6, 56]], [[95, 5], [105, -6], [100, 0]], [[110, 1], [118, 7], [119, 0], [116, -4], [110, -2]], [[131, -1], [141, -3], [150, -10], [141, -9], [132, -4]], [[167, -46], [174, -37], [178, -38], [172, -44]]];
const nPAP = (c, w, h, vieux = 1) => { const g = c.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .2, w / 2, h / 2, Math.max(w, h) * .75); g.addColorStop(0, "#f2e4c0"); g.addColorStop(1, "#c8a46a"); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 60 * vieux; i++) { c.fillStyle = `rgba(${120 + Math.random() * 40},${80 + Math.random() * 30},30,${Math.random() * .08})`; c.beginPath(); c.arc(Math.random() * w, Math.random() * h, 4 + Math.random() * w * .06, 0, 7); c.fill(); } };
// la mappemonde à deux hémisphères (toile w×h) ; et la carte en projection pour le globe
function nMappemonde(w, h) { return toile(w, h, (c) => { nPAP(c, w, h, 1.5); const R = h * .36, cy = h * .56;
  const ortho = (lon, lat, l0) => { const L = (lon - l0) * Math.PI / 180, P = lat * Math.PI / 180, x = Math.cos(P) * Math.sin(L), y = Math.sin(P), z = Math.cos(P) * Math.cos(L); return [x, y, z]; };
  for (const [cx, l0] of [[w * .27, -90], [w * .73, 90]]) {
    c.save(); c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fillStyle = "#e8d8ae"; c.fill(); c.clip();
    c.strokeStyle = "rgba(120,90,50,.35)"; c.lineWidth = 1; for (let la = -60; la <= 60; la += 30) { c.beginPath(); for (let lo = l0 - 90; lo <= l0 + 90; lo += 3) { const [x, y] = ortho(lo, la, l0); const X = cx + x * R, Y = cy - y * R; lo === l0 - 90 ? c.moveTo(X, Y) : c.lineTo(X, Y); } c.stroke(); }
    for (let lo = l0 - 90; lo <= l0 + 90; lo += 30) { c.beginPath(); for (let la = -90; la <= 90; la += 3) { const [x, y] = ortho(lo, la, l0); const X = cx + x * R, Y = cy - y * R; la === -90 ? c.moveTo(X, Y) : c.lineTo(X, Y); } c.stroke(); }
    nCONT.forEach((P, k) => { c.beginPath(); let on = false; for (const [lo, la] of P) { const [x, y, z] = ortho(lo, la, l0); const X = cx + x * R, Y = cy - y * R; if (z < 0) { on = false; continue; } on ? c.lineTo(X, Y) : c.moveTo(X, Y); on = true; } c.closePath();
      c.fillStyle = ["#d8c48a", "#c8d090", "#e0b8a0", "#d8c48a", "#c0c890", "#e8e0c8", "#e8e4d8"][k % 7]; c.fill(); c.strokeStyle = "#5a3a18"; c.lineWidth = 1.6; c.stroke(); });
    c.restore(); c.strokeStyle = "#3a2410"; c.lineWidth = 4; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.stroke(); c.lineWidth = 1.5; c.beginPath(); c.arc(cx, cy, R + 8, 0, 7); c.stroke();
    for (let k = 0; k < 72; k++) { const a = k / 72 * Math.PI * 2; c.beginPath(); c.moveTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); c.lineTo(cx + Math.cos(a) * (R + 8), cy + Math.sin(a) * (R + 8)); c.stroke(); } }
  // le ruban du titre, le cartouche, les roses des vents
  c.fillStyle = "#e8d4a8"; c.strokeStyle = "#6a4020"; c.lineWidth = 2; c.beginPath(); c.moveTo(w * .12, h * .1); c.quadraticCurveTo(w * .5, h * .02, w * .88, h * .1); c.lineTo(w * .88, h * .17); c.quadraticCurveTo(w * .5, h * .09, w * .12, h * .17); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = "#4a2a10"; c.font = `italic bold ${h * .05 | 0}px Georgia, serif`; c.textAlign = "center"; c.fillText("MAPPEMONDE", w * .5, h * .125);
  c.fillStyle = "#8a2a2a"; c.beginPath(); c.ellipse(w * .5, h * .27, w * .05, h * .07, 0, 0, 7); c.fill(); c.strokeStyle = "#d8b048"; c.lineWidth = 3; c.stroke(); c.fillStyle = "#d8b048"; c.font = `bold ${h * .06 | 0}px Georgia, serif`; c.fillText("N", w * .5, h * .29);
  c.fillStyle = "#5a3a18"; c.font = `italic ${h * .028 | 0}px Georgia, serif`; c.fillText("Mer du Sud", w * .2, h * .62); c.fillText("Mer des Indes", w * .78, h * .72); c.strokeStyle = "#3a2410"; c.lineWidth = 3; c.strokeRect(6, 6, w - 12, h - 12); }); }
function nCarteGlobe(w, h) { return toile(w, h, (c) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#c8b080"); g.addColorStop(.5, "#a89060"); g.addColorStop(1, "#c8b080"); c.fillStyle = g; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 200; i++) { c.fillStyle = `rgba(60,40,20,${Math.random() * .06})`; c.beginPath(); c.arc(Math.random() * w, Math.random() * h, 3 + Math.random() * 20, 0, 7); c.fill(); }
  c.strokeStyle = "rgba(60,40,20,.4)"; c.lineWidth = 1; for (let lo = 0; lo < 360; lo += 15) { c.beginPath(); c.moveTo(lo / 360 * w, 0); c.lineTo(lo / 360 * w, h); c.stroke(); } for (let la = -75; la <= 75; la += 15) { c.beginPath(); c.moveTo(0, (90 - la) / 180 * h); c.lineTo(w, (90 - la) / 180 * h); c.stroke(); }
  nCONT.forEach((P, k) => { c.beginPath(); P.forEach(([lo, la], i) => { const X = (lo + 180) / 360 * w, Y = (90 - la) / 180 * h; i ? c.lineTo(X, Y) : c.moveTo(X, Y); }); c.closePath(); c.fillStyle = ["#e0cc98", "#d4c890", "#e8c8a0", "#dcc48c", "#d0cc98", "#f0e8d0", "#f0ece0"][k % 7]; c.fill(); c.strokeStyle = "#4a2a10"; c.lineWidth = 2; c.stroke(); });
  c.strokeStyle = "#7a2a20"; c.lineWidth = 2; c.beginPath(); c.moveTo(0, h / 2); c.lineTo(w, h / 2); c.stroke(); }); }
// les plans du Nautilus (le nôtre) : élévation, vue de dessus, coupes ; l'encre brune sur le papier jauni
function nPlan(w, h, k) { return toile(w, h, (c) => { nPAP(c, w, h, 2); c.strokeStyle = "rgba(90,60,30,.18)"; c.lineWidth = 1; for (let x = 0; x < w; x += w / 24) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } for (let y = 0; y < h; y += w / 24) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
  c.strokeStyle = "#4a2c14"; c.fillStyle = "rgba(120,70,40,.18)"; c.lineWidth = 2;
  const coque = (cx, cy, L, R, dessus) => { c.beginPath(); c.moveTo(cx - L / 2, cy); c.bezierCurveTo(cx - L * .45, cy - R * 1.05, cx + L * .3, cy - R * 1.1, cx + L * .45, cy - R * .2); c.lineTo(cx + L * .6, cy); c.lineTo(cx + L * .45, cy + R * .2); c.bezierCurveTo(cx + L * .3, cy + R * 1.1, cx - L * .45, cy + R * 1.05, cx - L / 2, cy); c.fill(); c.stroke();
    for (let i = 1; i < 14; i++) { const x = cx - L / 2 + i * L / 14, r = R * Math.sin(Math.PI * Math.min(1, i / 14 * 1.05)) * .95; c.beginPath(); c.moveTo(x, cy - r); c.lineTo(x, cy + r); c.stroke(); }
    if (!dessus) { c.strokeRect(cx - L * .1, cy - R * 1.45, L * .09, R * .5); c.beginPath(); c.arc(cx - L * .055, cy - R * 1.45, L * .045, Math.PI, 0); c.stroke(); c.strokeRect(cx + L * .2, cy - R * 1.25, L * .05, R * .3);
      for (let i = 0; i < 6; i++) { c.beginPath(); c.ellipse(cx - L * .3 + i * L * .08, cy - R * .2, 4, 6, 0, 0, 7); c.stroke(); } }
    c.beginPath(); c.moveTo(cx - L / 2, cy); c.lineTo(cx - L / 2 - L * .04, cy - R * .4); c.lineTo(cx - L / 2 - L * .04, cy + R * .4); c.closePath(); c.stroke();
    c.beginPath(); c.moveTo(cx + L * .6, cy); c.lineTo(cx + L * .72, cy); c.stroke(); };
  if (k === 0) { coque(w * .45, h * .3, w * .62, h * .09, false); coque(w * .45, h * .6, w * .62, h * .07, true); c.beginPath(); c.moveTo(w * .1, h * .45); c.lineTo(w * .9, h * .45); c.setLineDash([8, 6]); c.stroke(); c.setLineDash([]);
    for (const x of [w * .2, w * .8]) { c.beginPath(); c.arc(x, h * .83, h * .08, 0, 7); c.stroke(); for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; c.beginPath(); c.moveTo(x, h * .83); c.lineTo(x + Math.cos(a) * h * .08, h * .83 + Math.sin(a) * h * .08); c.stroke(); } } }
  else { for (let i = 0; i < 3; i++) { const x = w * (.2 + i * .3), y = h * .4, r = h * (.16 - i * .02); c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.moveTo(x - r, y + r * .3); c.lineTo(x + r, y + r * .3); c.stroke(); c.strokeRect(x - r * .5, y - r * .5, r, r * .8); }
    coque(w * .5, h * .78, w * .7, h * .07, false); }
  c.fillStyle = "#3a2410"; c.textAlign = "center"; c.font = `italic bold ${h * .055 | 0}px Georgia, serif`; c.fillText(k ? "Coupes transversales" : "Sous-marin « Nautilus »", w * .5, h * (k ? .12 : .12)); c.font = `italic ${h * .03 | 0}px Georgia, serif`; c.fillText(k ? "Salon · Bibliothèque · Machines" : "Plan général · Élévation et vue de dessus", w * .5, h * .17);
  c.textAlign = "right"; c.fillText("Cap. N.", w * .92, h * .95); c.strokeStyle = "#3a2410"; c.lineWidth = 3; c.strokeRect(8, 8, w - 16, h - 16); }); }
// le tapis d'Orient
function nTapis(w, h) { return toile(w, h, (c) => { c.fillStyle = "#6a1418"; c.fillRect(0, 0, w, h); const B = [["#1a2a48", .02], ["#c89848", .06], ["#3a1010", .09], ["#c89848", .1]]; for (const [col, f] of B) { c.strokeStyle = col; c.lineWidth = w * .02; c.strokeRect(w * f, w * f, w - 2 * w * f, h - 2 * w * f); }
  for (let i = 0; i < 40; i++) { const x = w * .03 + (i / 40) * w * .94; c.fillStyle = i % 2 ? "#e8c070" : "#2a4a7a"; c.beginPath(); c.arc(x, w * .04, w * .007, 0, 7); c.fill(); c.beginPath(); c.arc(x, h - w * .04, w * .007, 0, 7); c.fill(); }
  c.fillStyle = "#1e2e50"; c.beginPath(); c.ellipse(w / 2, h / 2, w * .22, h * .3, 0, 0, 7); c.fill(); c.strokeStyle = "#d8a850"; c.lineWidth = 4; c.stroke();
  for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2; c.fillStyle = k % 2 ? "#d8a850" : "#a83030"; c.beginPath(); c.ellipse(w / 2 + Math.cos(a) * w * .13, h / 2 + Math.sin(a) * h * .18, w * .03, h * .015, a, 0, 7); c.fill(); }
  c.fillStyle = "#e8c070"; c.beginPath(); c.arc(w / 2, h / 2, w * .04, 0, 7); c.fill();
  for (const [x, y] of [[.2, .2], [.8, .2], [.2, .8], [.8, .8]]) { c.fillStyle = "#2a4a7a"; c.beginPath(); c.arc(w * x, h * y, w * .06, 0, 7); c.fill(); c.strokeStyle = "#d8a850"; c.lineWidth = 3; c.stroke(); } }); }
// les bois sculptés (rinceaux en relief peints)
function nSculpte(w, h, fond = "#4a2410") { return toile(w, h, (c) => { c.fillStyle = fond; c.fillRect(0, 0, w, h); c.lineCap = "round";
  for (const [col, dx] of [["rgba(20,8,2,.8)", 2], ["#c89040", 0]]) { c.strokeStyle = col; c.lineWidth = 3; for (let i = 0; i < 6; i++) { const x0 = (i + .5) / 6 * w + dx; c.beginPath(); c.moveTo(x0, h * .5 + dx); for (let t = 0; t < 1; t += .05) { const a = t * Math.PI * 3, r = (1 - t) * Math.min(w / 14, h * .35); c.lineTo(x0 + Math.cos(a) * r + dx, h * .5 + Math.sin(a) * r + dx); } c.stroke(); } }
  c.strokeStyle = "#d8a848"; c.lineWidth = 2; c.strokeRect(3, 3, w - 6, h - 6); }); }

function nSalonVictorien(g, o) {
  const { add, M, laiton, bois, bois2, velours, LX, LZ, HM, RB, YB2, BAIE, PEU } = o; const tx = (cv, rx = 1, ry = 1) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (rx !== 1 || ry !== 1) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); } return t; };
  const orT = M({ color: 0xe8be5a, metalness: .9, roughness: .22, emissive: 0x6a4410, emissiveIntensity: .55 }), ivoire = M({ color: 0xf4eedc, roughness: .3 }), ebene = M({ color: 0x14100c, roughness: .3 }), sculpte = M({ map: tx(nSculpte(512, 64), 2, 1), roughness: .45 });
  const cadre = (x, y, z, ry, w, h, map, par = g) => { const F = new THREE.Group(); F.position.set(x, y, z); F.rotation.y = ry; par.add(F); add(new THREE.PlaneGeometry(w, h), M({ map, roughness: .85 }), 0, 0, .025, 0, 0, 0, F);
    for (const [cw, ch, px, py] of [[w + .16, .08, 0, h / 2 + .04], [w + .16, .08, 0, -h / 2 - .04], [.08, h, -w / 2 - .04, 0], [.08, h, w / 2 + .04, 0]]) add(new THREE.BoxGeometry(cw, ch, .06), orT, px, py, .02, 0, 0, 0, F);
    for (const sx of [-1, 1]) for (const sy of [-1, 1]) add(new THREE.SphereGeometry(.045, 10, 8), orT, sx * (w / 2 + .04), sy * (h / 2 + .04), .05, 0, 0, 0, F); return F; };

  // --- le tapis d'Orient, sous le canapé et la table
  add(new THREE.PlaneGeometry(5.2, 3.4), M({ map: tx(nTapis(1024, 680)), roughness: .95 }), -1.0, .012, .3, -Math.PI / 2);

  // --- la carte du monde (mur du fond, travée de droite) et les plans du Nautilus (au-dessus des vitrines), tous au milieu de leur travée
  cadre(4.0, 1.75, LZ - .03, Math.PI, 1.3, .86, tx(nMappemonde(1024, 680)));
  cadre(.8, 2.05, LZ - .03, Math.PI, 1.0, .7, tx(nPlan(768, 540, 0))); cadre(2.4, 2.05, LZ - .03, Math.PI, 1.0, .7, tx(nPlan(768, 540, 1)));
  cadre(-4.0, 1.95, -LZ + .03, 0, .9, .64, tx(nPlan(768, 540, 0))); cadre(4.0, 1.95, -LZ + .03, 0, 1.2, .8, tx(nMappemonde(1024, 680)));

  // --- les appliques à globe, au milieu de chaque travée libre ; le lustre au centre
  for (const [x, z, ry] of [[-5.6, LZ - .05, Math.PI], [5.6, -LZ + .05, 0], [-5.6, -LZ + .05, 0]]) { const A = new THREE.Group(); A.position.set(x, 2.25, z); A.rotation.y = ry; g.add(A);
    add(new THREE.CylinderGeometry(.08, .1, .04, 14), laiton, 0, 0, .02, Math.PI / 2, 0, 0, A); add(new THREE.TorusGeometry(.12, .015, 6, 16, Math.PI), laiton, 0, -.05, .14, 0, 0, Math.PI, A); add(new THREE.SphereGeometry(.09, 14, 10), new THREE.MeshBasicMaterial({ color: 0xffe0a8 }), 0, .1, .22, 0, 0, 0, A); }
  { const L = new THREE.Group(); L.position.set(-1.0, HM + .95, 0); g.add(L); add(new THREE.CylinderGeometry(.015, .015, .8, 6), laiton, 0, .4, 0, 0, 0, 0, L); add(new THREE.TorusGeometry(.5, .03, 8, 40), orT, 0, -.1, 0, Math.PI / 2, 0, 0, L); add(new THREE.SphereGeometry(.1, 12, 10), orT, 0, -.12, 0, 0, 0, 0, L);
    for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2; add(new THREE.SphereGeometry(.07, 12, 10), new THREE.MeshBasicMaterial({ color: 0xfff0c8 }), Math.cos(a) * .5, -.02, Math.sin(a) * .5, 0, 0, 0, L); for (let j = 0; j < 3; j++) add(new THREE.SphereGeometry(.018, 6, 5), M({ color: 0xffffff, roughness: .05, metalness: .1, transparent: true, opacity: .7 }), Math.cos(a) * .42, -.2 - j * .06, Math.sin(a) * .42, 0, 0, 0, L); }
    const lu = new THREE.PointLight(0xffd8a0, 4, 9, 1.5); lu.position.set(0, -.3, 0); L.add(lu); }

  // --- les rideaux de velours rouge, de part et d'autre de la baie, retenus par une embrasse dorée ; la tringle
  { const rid = M({ color: 0x8a1018, roughness: .85, emissive: 0x200406, emissiveIntensity: .5, side: THREE.DoubleSide });
    for (const sx of [-1, 1]) { const ge = new THREE.PlaneGeometry(.9, 2.9, 24, 20), P = ge.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), u = (y + 1.45) / 2.9, f = u < .3 ? .55 + .45 * (1 - u / .3) * .7 : .3 + .7 * Math.pow((u - .3) / .7, .7); P.setX(i, x * f + sx * (1 - f) * .3); P.setZ(i, Math.sin(x * 22) * .05 * (u < .3 ? .6 : 1)); } ge.computeVertexNormals();
      add(ge, rid, sx * (RB + 1.12), 1.55, -LZ + .3); add(new THREE.TorusGeometry(.12, .025, 6, 16), orT, sx * (RB + 1.12), 1.15, -LZ + .35, Math.PI / 2); }   /* (10.396 : écartés du cadre de laiton de la baie, et un peu devant : ils se mêlaient au hublot) */
    add(new THREE.CylinderGeometry(.03, .03, (RB + 1.7) * 2, 10), orT, 0, 3.05, -LZ + .3, 0, 0, Math.PI / 2); for (const sx of [-1, 1]) add(new THREE.SphereGeometry(.07, 10, 8), orT, sx * (RB + 1.7), 3.05, -LZ + .3);
    const lam = new THREE.Mesh(new THREE.PlaneGeometry((RB + 1.65) * 2, .35, 40, 4), rid); { const P = lam.geometry.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); P.setY(i, y - (y < 0 ? .12 * Math.abs(Math.sin(x * 2.2)) : 0)); P.setZ(i, Math.sin(x * 9) * .03); } lam.geometry.computeVertexNormals(); } lam.position.set(0, 2.92, -LZ + .33); g.add(lam); }

  // --- deux fauteuils de velours au dossier rond, devant la baie
  for (const sx of [-1, 1]) { const F = new THREE.Group(); F.position.set(sx * 1.9, 0, -LZ + 1.55); F.rotation.y = sx * .55 + Math.PI; g.add(F);
    add(new THREE.CylinderGeometry(.36, .34, .14, 20), velours, 0, .44, 0, 0, 0, 0, F); const vD = velours.clone(); vD.side = THREE.DoubleSide; add(new THREE.CylinderGeometry(.38, .38, .55, 24, 1, true, -Math.PI * .5, Math.PI), vD, 0, .78, 0, 0, Math.PI, 0, F);
    add(new THREE.TorusGeometry(.38, .025, 8, 24, Math.PI), orT, 0, 1.05, 0, Math.PI / 2, 0, Math.PI, F); add(new THREE.TorusGeometry(.36, .025, 8, 28), orT, 0, .37, 0, Math.PI / 2, 0, 0, F);
    for (let k = 0; k < 4; k++) { const a = k / 4 * Math.PI * 2 + Math.PI / 4; add(new THREE.CylinderGeometry(.02, .03, .37, 8), orT, Math.cos(a) * .3, .185, Math.sin(a) * .3, 0, 0, 0, F); add(new THREE.SphereGeometry(.035, 8, 6), orT, Math.cos(a) * .3, .02, Math.sin(a) * .3, 0, 0, 0, F); } }

  // --- la rosace : une plaque de fer à lames qui ferme la baie, et s'ouvre en tournant (derrière le mur : on ne la voit que dans la baie)
  const IR = new THREE.Group(); IR.position.z = -.06; BAIE.add(IR); const NB = 12, LAM = [];
  { const mL = M({ color: 0x6a5038, metalness: .7, roughness: .38, emissive: 0x120a04, emissiveIntensity: .5, side: THREE.DoubleSide }), al = Math.PI * 2 / NB * 1.5, R2 = RB + .12;
    for (let k = 0; k < NB; k++) { const s = new THREE.Shape(); s.moveTo(0, 0); for (let i = 0; i <= 10; i++) { const a = al * i / 10; s.lineTo(Math.cos(a) * R2, Math.sin(a) * R2); } for (let i = 10; i >= 0; i--) { const u = i / 10, a = al * (1 - Math.pow(1 - u, 1.6)) * .55 + al * .45 * u; s.lineTo(Math.cos(a) * R2 * u * .98, Math.sin(a) * R2 * u * .98 + 0); }
      const ge = new THREE.ExtrudeGeometry(s, { depth: .015, bevelEnabled: false, curveSegments: 6 }); const lm = new THREE.Mesh(ge, mL); const pv = new THREE.Group(), sw = new THREE.Group(), a0 = k / NB * Math.PI * 2; pv.rotation.z = a0; pv.position.set(Math.cos(a0) * R2, Math.sin(a0) * R2, -k * .0012); pv.add(sw); sw.add(lm); lm.position.x = -R2; IR.add(pv);
      for (let r = 0; r < 3; r++) { const a = al * (.3 + r * .2), rr = R2 * (.45 + r * .18); add(new THREE.SphereGeometry(.018, 6, 5), laiton, Math.cos(a) * rr, Math.sin(a) * rr, .02, 0, 0, 0, lm); } LAM.push({ sw }); }
    add(new THREE.TorusGeometry(RB + .02, .06, 10, 64), laiton, 0, 0, -.01, 0, 0, 0, BAIE); }
  const IRIS = (k) => { const o2 = Math.max(0, Math.min(1, k)); IR.visible = o2 < .999; for (const L of LAM) L.sw.rotation.z = -o2 * 1.9; IR.rotation.z = o2 * .25; };   /* (chaque lame pivote sur son rivet du bord, comme un diaphragme) */
  IRIS(0);

  // --- LE GRAND ORGUE : le buffet sculpté, trois claviers d'ivoire, les tirants de jeux, le pédalier, le banc de velours, les trois tourelles de tuyaux dorés, le fronton et son médaillon au « N », la rambarde de laiton
  const ORG = new THREE.Group(); ORG.position.set(LX - .62, 0, .35); ORG.rotation.y = -Math.PI / 2; ORG.scale.setScalar(.9); g.add(ORG);
  { const bS = M({ map: tx(nSculpte(512, 128, "#3a1c0c"), 1, 1), roughness: .45 }), bF = M({ color: 0x3a1c0c, roughness: .4, metalness: .05 });
    add(new THREE.BoxGeometry(2.9, .95, .9), bF, 0, .475, -.1, 0, 0, 0, ORG); add(new THREE.BoxGeometry(2.92, .2, .92), bS, 0, .85, -.1, 0, 0, 0, ORG);
    for (const sx of [-1, 1]) { add(new THREE.CylinderGeometry(.07, .08, 1.0, 14), orT, sx * 1.42, .5, .36, 0, 0, 0, ORG); add(new THREE.SphereGeometry(.09, 12, 10), orT, sx * 1.42, 1.04, .36, 0, 0, 0, ORG); }
    // les claviers en gradins
    for (let m = 0; m < 3; m++) { const y = .98 + m * .11, z = .42 - m * .13, KB = new THREE.Group(); KB.position.set(0, y, z); ORG.add(KB); add(new THREE.BoxGeometry(1.9, .06, .2), bF, 0, -.035, -.02, 0, 0, 0, KB);
      const nW = 36, wW = 1.7 / nW, IW = new THREE.InstancedMesh(new THREE.BoxGeometry(wW * .92, .022, .15), ivoire, nW), IB = new THREE.InstancedMesh(new THREE.BoxGeometry(wW * .55, .03, .09), ebene, nW), m4 = new THREE.Matrix4(); let nb = 0;
      for (let i = 0; i < nW; i++) { const x = -.85 + (i + .5) * wW; m4.makeTranslation(x, 0, .02); IW.setMatrixAt(i, m4); if ([0, 1, 3, 4, 5].includes(i % 7) && i < nW - 1) { m4.makeTranslation(x + wW / 2, .02, -.015); IB.setMatrixAt(nb++, m4); } } IB.count = nb; KB.add(IW); KB.add(IB); }
    // les jambages aux tirants de jeux
    for (const sx of [-1, 1]) { const J = new THREE.Group(); J.position.set(sx * 1.12, 1.15, .22); J.rotation.y = -sx * .5; ORG.add(J); add(new THREE.BoxGeometry(.3, .5, .1), bS, 0, 0, -.05, 0, 0, 0, J);
      for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) { add(new THREE.CylinderGeometry(.018, .018, .07, 8), ebene, -.09 + q * .09, .18 - r * .11, .03, Math.PI / 2, 0, 0, J); add(new THREE.CylinderGeometry(.026, .026, .012, 12), ivoire, -.09 + q * .09, .18 - r * .11, .07, Math.PI / 2, 0, 0, J); } }
    // le pupitre et sa partition, les deux bougeoirs
    add(new THREE.BoxGeometry(1.0, .34, .03), bS, 0, 1.52, .0, -.25, 0, 0, ORG); add(new THREE.PlaneGeometry(.8, .28), M({ map: tx(toile(256, 96, (c, w, h) => { c.fillStyle = "#f0e6cc"; c.fillRect(0, 0, w, h); c.strokeStyle = "#3a2a1a"; c.lineWidth = 1; for (let s = 0; s < 3; s++) for (let l = 0; l < 5; l++) { c.beginPath(); c.moveTo(6, 14 + s * 28 + l * 3); c.lineTo(w - 6, 14 + s * 28 + l * 3); c.stroke(); } c.fillStyle = "#1a120a"; for (let i = 0; i < 60; i++) { c.beginPath(); c.ellipse(10 + Math.random() * (w - 20), 12 + ((i % 3) * 28) + Math.random() * 14, 2.5, 1.8, -.4, 0, 7); c.fill(); } })), roughness: .9 }), 0, 1.52, .02, -.25, 0, 0, ORG);
    for (const sx of [-1, 1]) { add(new THREE.CylinderGeometry(.02, .05, .3, 10), orT, sx * .62, 1.5, .05, 0, 0, 0, ORG); add(new THREE.CylinderGeometry(.02, .02, .1, 8), ivoire, sx * .62, 1.7, .05, 0, 0, 0, ORG); add(new THREE.SphereGeometry(.025, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffd070 }), sx * .62, 1.77, .05, 0, 0, 0, ORG); }
    // le pédalier, le banc
    for (let i = 0; i < 13; i++) add(new THREE.BoxGeometry(.05, .04, .5), i % 3 === 1 ? ebene : bois2, -.6 + i * .1, .03, .55, 0, 0, 0, ORG);
    add(new THREE.BoxGeometry(1.5, .07, .4), bF, 0, .5, .95, 0, 0, 0, ORG); add(new THREE.BoxGeometry(1.42, .08, .36), velours, 0, .57, .95, 0, 0, 0, ORG); for (const sx of [-1, 1]) add(new THREE.BoxGeometry(.06, .48, .36), bS, sx * .7, .24, .95, 0, 0, 0, ORG);
    // le buffet haut : l'arche, les trois tourelles de tuyaux, les bouches noires des tuyaux
    add(new THREE.BoxGeometry(3.1, 3.0, .12), M({ color: 0x24120a, roughness: .5 }), 0, 2.45, -.62, 0, 0, 0, ORG);
    const tuyaux = (cx, n, w, h0, h1, z) => { for (let k = 0; k < n; k++) { const u = n > 1 ? (k / (n - 1)) * 2 - 1 : 0, hh = h0 + (h1 - h0) * (1 - Math.abs(u)), x = cx + u * w / 2, r = .045 + .015 * (1 - Math.abs(u)), y0 = 1.62; add(new THREE.CylinderGeometry(r, r, hh, 14), orT, x, y0 + hh / 2, z, 0, 0, 0, ORG); add(new THREE.ConeGeometry(r, .12, 14), orT, x, y0 - .06, z, Math.PI, 0, 0, ORG); add(new THREE.BoxGeometry(r * 1.2, .07, .01), ebene, x, y0 + .16, z + r, 0, 0, 0, ORG); add(new THREE.TorusGeometry(r + .006, .006, 4, 14), orT, x, y0 + hh * .9, z, Math.PI / 2, 0, 0, ORG); } };
    tuyaux(0, PEU ? 9 : 15, 1.1, 1.3, 2.6, -.4); tuyaux(-1.15, PEU ? 5 : 7, .6, 1.0, 1.7, -.36); tuyaux(1.15, PEU ? 5 : 7, .6, 1.0, 1.7, -.36);
    for (const sx of [-1, 0, 1]) { const w = sx ? .7 : 1.2, y = sx ? 3.38 : 4.28; const ar = add(new THREE.TorusGeometry(w / 2, .06, 10, 32, Math.PI), orT, sx * 1.15, y, -.3, 0, 0, 0, ORG); void ar; add(new THREE.BoxGeometry(w + .14, .12, .18), bS, sx * 1.15, sx ? 1.6 : 1.6, -.3, 0, 0, 0, ORG); }
    for (const sx of [-.58, .58, -1.62, 1.62]) add(new THREE.CylinderGeometry(.06, .07, Math.abs(sx) > 1 ? 1.8 : 2.7, 14), bS, sx, 1.6 + (Math.abs(sx) > 1 ? .9 : 1.35), -.3, 0, 0, 0, ORG);
    // le fronton : la couronne de rinceaux, le médaillon au « N »
    const med = toile(256, 256, (c, w, h) => { const gg = c.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, w / 2); gg.addColorStop(0, "#1e3a5a"); gg.addColorStop(1, "#0a1828"); c.fillStyle = gg; c.fillRect(0, 0, w, h); c.strokeStyle = "#e8c060"; c.lineWidth = 6; c.beginPath(); c.arc(w / 2, h / 2, w * .44, 0, 7); c.stroke(); c.fillStyle = "#e8c060"; c.font = "bold 150px Georgia, serif"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText("N", w / 2, h / 2 + 8); });
    add(new THREE.CircleGeometry(.36, 40), M({ map: tx(med), roughness: .4, emissive: 0x204060, emissiveIntensity: .3 }), 0, 4.55, -.16, 0, 0, 0, ORG); add(new THREE.TorusGeometry(.38, .06, 10, 40), orT, 0, 4.55, -.15, 0, 0, 0, ORG);
    for (let k = 0; k < 14; k++) { const a = Math.PI * (k / 13), r = .62; add(new THREE.ConeGeometry(.04, .3, 6), orT, Math.cos(a) * r, 4.55 + Math.sin(a) * r, -.16, 0, 0, a - Math.PI / 2, ORG); }
    for (const sx of [-1, 1]) { const vo = add(new THREE.TorusGeometry(.28, .045, 8, 24, Math.PI * 1.4), orT, sx * .62, 4.1, -.18, 0, sx > 0 ? Math.PI : 0, .4, ORG); void vo; }
    // la rambarde de laiton en demi-cercle, devant l'orgue
    { const Rr = 1.65; for (let k = 0; k <= 16; k++) { const a = Math.PI * (k / 16); if (k > 6 && k < 10) continue; add(new THREE.CylinderGeometry(.018, .018, .85, 8), orT, Math.cos(a) * Rr, .43, .7 + Math.sin(a) * Rr * .55, 0, 0, 0, ORG); }
      for (const y of [.86, .5]) for (const [a0, a1] of [[0, Math.PI * .4], [Math.PI * .6, Math.PI]]) { const pts = []; for (let i = 0; i <= 12; i++) { const a = a0 + (a1 - a0) * i / 12; pts.push(new THREE.Vector3(Math.cos(a) * Rr, y, .7 + Math.sin(a) * Rr * .55)); } add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, .022, 6), orT, 0, 0, 0, 0, 0, 0, ORG); } } }

  // --- le globe d'époque sur la table : la sphère de la carte ancienne, le méridien de laiton, l'horizon de bois doré sur quatre pieds à volutes et son balustre
  { const GL = new THREE.Group(); GL.position.set(-2.0, .8, -.4); g.add(GL); const doreB = M({ color: 0xc89a48, metalness: .75, roughness: .3, emissive: 0x3a2408, emissiveIntensity: .4 });
    const sph = add(new THREE.SphereGeometry(.2, 40, 28), M({ map: tx(nCarteGlobe(1024, 512)), roughness: .45, metalness: .05 }), 0, .46, 0, 0, 0, .41, GL); o.GLOBE = sph;
    add(new THREE.TorusGeometry(.215, .008, 6, 48), laiton, 0, .46, 0, 0, .3, .41, GL); add(new THREE.TorusGeometry(.235, .02, 6, 48), doreB, 0, .4, 0, Math.PI / 2, 0, 0, GL); add(new THREE.CylinderGeometry(.24, .24, .008, 48), M({ map: tx(nSculpte(256, 32, "#e8d8a8"), 4, 1), roughness: .6 }), 0, .41, 0, 0, 0, 0, GL);
    add(new THREE.CylinderGeometry(.02, .04, .22, 10), doreB, 0, .13, 0, 0, 0, 0, GL); add(new THREE.SphereGeometry(.04, 10, 8), doreB, 0, .25, 0, 0, 0, 0, GL);
    for (let k = 0; k < 4; k++) { const a = k / 4 * Math.PI * 2 + Math.PI / 4, pts = []; for (let i = 0; i <= 10; i++) { const u = i / 10; pts.push(new THREE.Vector3(Math.cos(a) * (.05 + .2 * u + .03 * Math.sin(u * Math.PI * 2)), .4 - .4 * u + .05 * Math.sin(u * Math.PI), Math.sin(a) * (.05 + .2 * u + .03 * Math.sin(u * Math.PI * 2)))); }
      add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 20, .014, 6), doreB, 0, 0, 0, 0, 0, 0, GL); add(new THREE.SphereGeometry(.025, 8, 6), doreB, Math.cos(a) * .25, .01, Math.sin(a) * .25, 0, 0, 0, GL); } }
  // --- et la mappemonde, déroulée sur la table
  add(new THREE.PlaneGeometry(.62, .41), M({ map: tx(nMappemonde(768, 510)), roughness: .9 }), -2.15, .812, -.25, -Math.PI / 2, 0, .35);
  return { IRIS, ORG };
}

/* (10.387) le salon du Nautilus (à notre façon, d'après le livre) : une longue salle sous une voûte de tôles rivetées et de grands arceaux de laiton, des tuyaux qui courent au plafond ;
   le parquet ciré, le grand tapis d'Orient ; à gauche, la grande baie ronde sur la mer, cerclée de laiton, et le canapé de velours rouge qui lui fait face ;
   à droite, la bibliothèque, les vitrines de coquillages et de coraux, les tableaux de marine ; au fond, l'orgue aux tuyaux dorés ; à l'entrée, l'échelle qui descend de la trappe.
   Derrière la baie : la mer (une sphère dont la couleur change avec la profondeur, des rais de lumière, des bulles, des poissons, des méduses qui brillent) */
function salonNautilus(PEU) {
  const g = new THREE.Group(), LX = 7, LZ = 3, HM = 3.4, rnd = (() => { let s = 21; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  const T = (w, h, f, rx, ry) => { const t = new THREE.CanvasTexture(toile(w, h, f)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (rx) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry || 1); } return t; };
  const M = (o) => new THREE.MeshStandardMaterial({ roughness: .7, ...o });
  const add = (geo, m, x, y, z, rx = 0, ry = 0, rz = 0, par = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); par.add(o); return o; };
  const laiton = M({ color: 0xd0a248, metalness: .85, roughness: .28, emissive: 0x3a2808, emissiveIntensity: .4 }), fer = M({ color: 0x3a2e26, metalness: .6, roughness: .5 });
  // les tôles rivetées des murs et de la voûte
  const toleT = T(512, 512, (c, w, h) => { const gr = c.createLinearGradient(0, 0, w, h); gr.addColorStop(0, "#7a5236"); gr.addColorStop(.5, "#8e6040"); gr.addColorStop(1, "#6a4630"); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(${rnd() < .5 ? "40,24,12" : "190,130,80"},${rnd() * .08})`; c.beginPath(); c.arc(rnd() * w, rnd() * h, 4 + rnd() * 30, 0, 7); c.fill(); }
    c.strokeStyle = "rgba(30,16,8,.8)"; c.lineWidth = 4; for (let y = 0; y <= h; y += 128) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); } for (let x = 0; x <= w; x += 256) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); }
    for (let y = 0; y <= h; y += 128) for (let x = 8; x < w; x += 16) { c.fillStyle = "rgba(255,210,150,.5)"; c.beginPath(); c.arc(x, y + 8, 3, 0, 7); c.fill(); c.fillStyle = "rgba(20,10,4,.6)"; c.beginPath(); c.arc(x + 1, y + 9, 2, 0, 7); c.fill(); }
    for (let x = 0; x <= w; x += 256) for (let y = 8; y < h; y += 16) { c.fillStyle = "rgba(255,210,150,.5)"; c.beginPath(); c.arc(x + 8, y, 3, 0, 7); c.fill(); } }, 4, 1);
  const mTole = M({ map: toleT, metalness: .45, roughness: .55 });
  // le parquet ciré
  const parqT = T(512, 512, (c, w, h) => { for (let i = 0; i < 16; i++) { const v = 90 + rnd() * 40; c.fillStyle = `rgb(${v + 40},${v * .55 | 0},${v * .28 | 0})`; c.fillRect(0, i * 32, w, 32); for (let k = 0; k < 30; k++) { c.strokeStyle = `rgba(40,18,6,${.1 + rnd() * .15})`; c.lineWidth = 1; c.beginPath(); const y = i * 32 + rnd() * 32; c.moveTo(0, y); c.bezierCurveTo(w * .3, y + rnd() * 6 - 3, w * .6, y + rnd() * 6 - 3, w, y); c.stroke(); } c.fillStyle = "rgba(20,8,2,.7)"; c.fillRect(0, i * 32, w, 2); const cut = rnd() * w; c.fillRect(cut, i * 32, 2, 32); } }, 3, 3);
  const sol = add(new THREE.PlaneGeometry(LX * 2, LZ * 2), M({ map: parqT, roughness: .35, metalness: .1 }), 0, 0, 0, -Math.PI / 2);
  // le tapis d'Orient
  const tapT = T(512, 768, (c, w, h) => { c.fillStyle = "#7a1622"; c.fillRect(0, 0, w, h); const bd = (m, col, lw) => { c.strokeStyle = col; c.lineWidth = lw; c.strokeRect(m, m, w - 2 * m, h - 2 * m); }; bd(14, "#1a2a52", 26); bd(34, "#d8b060", 6); bd(52, "#1a2a52", 18); bd(70, "#e8d8a8", 3);
    for (let y = 30; y < h; y += 46) for (const x of [30, w - 30]) { c.fillStyle = "#d8b060"; c.beginPath(); c.moveTo(x, y - 10); c.lineTo(x + 8, y); c.lineTo(x, y + 10); c.lineTo(x - 8, y); c.closePath(); c.fill(); }
    c.save(); c.translate(w / 2, h / 2); for (let r = 0; r < 8; r++) { c.rotate(Math.PI / 4); c.fillStyle = r % 2 ? "#1a2a52" : "#d8b060"; c.beginPath(); c.ellipse(0, 70, 26, 60, 0, 0, 7); c.fill(); c.fillStyle = "#e8d8a8"; c.beginPath(); c.ellipse(0, 70, 10, 30, 0, 0, 7); c.fill(); } c.fillStyle = "#e8d8a8"; c.beginPath(); c.arc(0, 0, 30, 0, 7); c.fill(); c.fillStyle = "#7a1622"; c.beginPath(); c.arc(0, 0, 16, 0, 7); c.fill(); c.restore();
    for (let i = 0; i < 60; i++) { const x = 100 + rnd() * (w - 200), y = 100 + rnd() * (h - 200); if (Math.hypot(x - w / 2, y - h / 2) < 150) continue; c.fillStyle = ["#d8b060", "#1a2a52", "#e8d8a8", "#3a6a5a"][i % 4]; c.beginPath(); c.arc(x, y, 5 + rnd() * 6, 0, 7); c.fill(); } });
  // (10.395 : l'ancien tapis est retiré : il clignotait sous le nouveau tapis d'Orient)
  // les murs : la baie sur le mur de gauche (z = -LZ) — un mur percé d'un grand trou rond
  const RB = 1.55, YB2 = 1.65; { const sh = new THREE.Shape(); sh.moveTo(-LX, 0); sh.lineTo(LX, 0); sh.lineTo(LX, HM); sh.lineTo(-LX, HM); sh.closePath(); const ho = new THREE.Path(); ho.absarc(0, YB2, RB, 0, Math.PI * 2, true); sh.holes.push(ho);
    const geo = new THREE.ShapeGeometry(sh, 48); const uv = geo.attributes.uv, p = geo.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / 3.5, p.getY(i) / 2.4); add(geo, mTole, 0, 0, -LZ); }
  add(new THREE.PlaneGeometry(LX * 2, HM), mTole, 0, HM / 2, LZ, 0, Math.PI);
  add(new THREE.PlaneGeometry(LZ * 2, HM), mTole, -LX, HM / 2, 0, 0, Math.PI / 2);
  // (10.393) le mur de la porte est percé : derrière la porte, un vrai couloir (et non plus la tôle de la coque)
  { const z0 = -2.62, z1 = -1.64, hP = 2.05, sh = new THREE.Shape(); sh.moveTo(-LZ, 0); sh.lineTo(z0, 0); sh.lineTo(z0, hP); sh.lineTo(z1, hP); sh.lineTo(z1, 0); sh.lineTo(LZ, 0); sh.lineTo(LZ, HM); sh.lineTo(-LZ, HM); sh.closePath();
    const ge = new THREE.ShapeGeometry(sh); { const uv = ge.attributes.uv, P = ge.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (P.getX(i) + LZ) / (LZ * 2), P.getY(i) / HM); } add(ge, mTole, LX, 0, 0, 0, -Math.PI / 2);
    const CL = 4.2, CH = 2.25, zc = (z0 + z1) / 2, wc = z1 - z0 + .5, cg = new THREE.Group(); cg.position.set(LX, 0, zc); g.add(cg);
    const tC = toleT.clone(); tC.needsUpdate = true; tC.repeat.set(2, 1); const mC = M({ map: tC, metalness: .45, roughness: .5 }), mSolC = M({ color: 0x5a3418, roughness: .5 });
    add(new THREE.PlaneGeometry(CL, wc), mSolC, CL / 2, .005, 0, -Math.PI / 2, 0, 0, cg); add(new THREE.PlaneGeometry(CL, wc), mC, CL / 2, CH, 0, Math.PI / 2, 0, 0, cg);
    for (const sz of [-1, 1]) add(new THREE.PlaneGeometry(CL, CH), mC, CL / 2, CH / 2, sz * wc / 2, 0, sz > 0 ? Math.PI : 0, 0, cg);
    add(new THREE.PlaneGeometry(wc, CH), mC, CL, CH / 2, 0, 0, -Math.PI / 2, 0, cg);
    for (let k = 0; k < 3; k++) add(new THREE.TorusGeometry(.62, .05, 8, 24, Math.PI), laiton, .6 + k * 1.3, CH - .62, 0, 0, Math.PI / 2, 0, cg);   // (les arceaux de laiton)
    add(new THREE.BoxGeometry(CL, .04, .5), laiton, CL / 2, .01, 0, 0, 0, 0, cg);   // (le tapis de laiton du couloir)
    for (const sz of [-1, 1]) add(new THREE.CylinderGeometry(.04, .04, CL, 10), M({ color: 0x8a5a36, metalness: .7, roughness: .4 }), CL / 2, CH - .3, sz * (wc / 2 - .08), 0, 0, Math.PI / 2, cg);
    for (let k = 0; k < 2; k++) { add(new THREE.SphereGeometry(.09, 12, 8), new THREE.MeshBasicMaterial({ color: 0xffd890 }), 1.1 + k * 1.8, CH - .12, 0, 0, 0, 0, cg); const l = new THREE.PointLight(0xffc070, 1.6, 4, 1.5); l.position.set(1.1 + k * 1.8, CH - .3, 0); cg.add(l); }
    const hub = add(new THREE.TorusGeometry(.3, .05, 8, 28), laiton, CL - .02, 1.4, 0, 0, Math.PI / 2, 0, cg); add(new THREE.CircleGeometry(.28, 24), new THREE.MeshBasicMaterial({ color: 0x3aa0d0 }), CL - .03, 1.4, 0, 0, -Math.PI / 2, 0, cg); void hub;   // (au bout, un hublot bleu : la mer)
  }
  // la voûte : un demi-cylindre aplati, et les grands arceaux de laiton rivetés
  { const geo = new THREE.CylinderGeometry(LZ, LZ, LX * 2, 32, 1, true, 0, Math.PI); geo.rotateZ(Math.PI / 2); const vo = add(geo, M({ map: toleT, metalness: .45, roughness: .55, side: THREE.BackSide }), 0, HM, 0); vo.scale.y = .55; }
  for (const sx of [-1, 1]) { const cap = add(new THREE.CircleGeometry(LZ, 32, 0, Math.PI), mTole, sx * LX, HM, 0, 0, -sx * Math.PI / 2); cap.scale.y = .55; }   // (les deux bouts de la voûte)
  for (let x = -LX + .6; x <= LX - .5; x += 1.6) { const ar = add(new THREE.TorusGeometry(LZ - .05, .09, 8, 32, Math.PI), laiton, x, HM, 0, 0, Math.PI / 2, 0); ar.scale.set(1, .55, 1);
    for (const sz of [-1, 1]) { const pi = add(new THREE.BoxGeometry(.2, HM, .14), laiton, x, HM / 2, sz * (LZ - .07)); if (sz < 0 && Math.abs(x) < RB + .3) pi.visible = false; } }
  // les gros tuyaux du plafond
  for (const [z, r] of [[-1.1, .16], [1.0, .13], [.2, .09]]) { add(new THREE.CylinderGeometry(r, r, LX * 2, 14), M({ color: 0x8a5a36, metalness: .7, roughness: .4, emissive: 0x2a1408, emissiveIntensity: .4 }), 0, HM + 1.0 - Math.abs(z) * .35, z, 0, 0, Math.PI / 2);
    for (let x = -LX + 1; x < LX; x += 2.2) add(new THREE.TorusGeometry(r + .02, .03, 6, 14), laiton, x, HM + 1.0 - Math.abs(z) * .35, z, 0, Math.PI / 2, 0); }
  // les lambris de bois en bas des murs
  const bois = M({ color: 0x4a2a16, roughness: .45, metalness: .05 }), bois2 = M({ color: 0x6a3c1e, roughness: .4 });
  for (const sz of [-1, 1]) for (let x = -LX + 1.4; x < LX - .5; x += 1.6) { if (sz < 0 && Math.abs(x) < RB + .5) continue; add(new THREE.BoxGeometry(1.3, .9, .05), bois, x, .45, sz * (LZ - .04)); add(new THREE.BoxGeometry(1.0, .62, .03), bois2, x, .45, sz * (LZ - .07)); }   // (10.394 : chaque panneau au milieu de sa travée, entre deux arceaux)
  // la grande baie : le cerclage de laiton, les boulons, les rayons et l'anneau intérieur, la vitre
  const BAIE = new THREE.Group(); BAIE.position.set(0, YB2, -LZ); g.add(BAIE);
  add(new THREE.TorusGeometry(RB + .08, .2, 16, 64), laiton, 0, 0, .05, 0, 0, 0, BAIE); add(new THREE.TorusGeometry(RB + .42, .08, 10, 64), laiton, 0, 0, .02, 0, 0, 0, BAIE);
  for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2; add(new THREE.SphereGeometry(.07, 10, 8), laiton, Math.cos(a) * (RB + .3), Math.sin(a) * (RB + .3), .1, 0, 0, 0, BAIE); }
  add(new THREE.TorusGeometry(RB * .42, .04, 8, 40), laiton, 0, 0, -.02, 0, 0, 0, BAIE); for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2 + Math.PI / 2, b = add(new THREE.BoxGeometry(.05, RB * .58, .04), laiton, 0, 0, -.02, 0, 0, a, BAIE); b.position.set(Math.cos(a) * RB * .71, Math.sin(a) * RB * .71, -.02); b.rotation.z = a + Math.PI / 2; }
  const vitre = add(new THREE.CircleGeometry(RB, 48), new THREE.MeshBasicMaterial({ color: 0x9fe8ff, transparent: true, opacity: .08, depthWrite: false, blending: THREE.AdditiveBlending }), 0, 0, -.03, 0, 0, 0, BAIE);
  // la rambarde dorée devant la baie, le canapé de velours rouge qui lui fait face
  for (let x = -2.1; x <= 2.1; x += .35) add(new THREE.CylinderGeometry(.02, .02, .9, 6), laiton, x, .45, -LZ + .75); add(new THREE.CylinderGeometry(.04, .04, 4.4, 8), laiton, 0, .92, -LZ + .75, 0, 0, Math.PI / 2);
  const velours = M({ color: 0x8a1420, roughness: .9, emissive: 0x200408, emissiveIntensity: .5 }); { const C = new THREE.Group(); C.position.set(0, 0, 1.1); g.add(C); add(new THREE.BoxGeometry(2.6, .42, .8), velours, 0, .21, 0, 0, 0, 0, C); add(new THREE.BoxGeometry(2.6, .7, .2), velours, 0, .6, .38, -.12, 0, 0, C);
    for (const sx of [-1, 1]) add(new THREE.CylinderGeometry(.2, .2, .8, 14), velours, sx * 1.3, .45, 0, Math.PI / 2, 0, 0, C); for (let k = 0; k < 4; k++) add(new THREE.SphereGeometry(.04, 6, 5), laiton, -1 + k * .66, .02, -.32, 0, 0, 0, C); }
  // la bibliothèque (mur de droite) : les rayonnages, les livres reliés
  const BIB = new THREE.Group(); BIB.position.set(-4.0, 0, LZ - .25); BIB.scale.x = .4; g.add(BIB); add(new THREE.BoxGeometry(3.4, 2.2, .04), bois, 0, 1.1, .18, 0, 0, 0, BIB); for (const sx of [-1, 1]) add(new THREE.BoxGeometry(.06, 2.2, .4), bois, sx * 1.68, 1.1, 0, 0, 0, 0, BIB); add(new THREE.BoxGeometry(3.42, .12, .44), bois2, 0, 2.2, 0, 0, 0, 0, BIB);
  { const n = PEU ? 90 : 180, im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), M({ roughness: .6 }), n), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), cl = new THREE.Color(); let k = 0;
    for (let sh2 = 0; sh2 < 5; sh2++) { let x = -1.6; while (x < 1.55 && k < n) { const w = .035 + rnd() * .03, hh = .26 + rnd() * .12; m4.compose(new THREE.Vector3(x + w / 2, .15 + sh2 * .42 + hh / 2, .02), q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), rnd() < .06 ? .2 : 0), new THREE.Vector3(w, hh, .26)); im.setMatrixAt(k, m4); im.setColorAt(k, cl.set(["#b02828", "#2a7a4a", "#3a3a9a", "#9a6a24", "#c8a040", "#7a2020"][k % 6])); x += w + .004; k++; } add(new THREE.BoxGeometry(3.3, .03, .36), bois2, 0, .135 + sh2 * .42, 0, 0, 0, 0, BIB); }
    im.count = k; BIB.add(im); } { const B2 = BIB.clone(); B2.position.x = -2.4; g.add(B2); }   // (deux bibliothèques, chacune dans sa travée)
  // les vitrines de coquillages et de coraux
  for (const vx of [.8, 2.4]) { const V = new THREE.Group(); V.position.set(vx, 0, LZ - .55); V.scale.x = .7; g.add(V); add(new THREE.BoxGeometry(1.8, .85, .7), bois, 0, .42, 0, 0, 0, 0, V); add(new THREE.BoxGeometry(1.7, .02, .62), M({ color: 0x1a3a2a, roughness: .9 }), 0, .86, 0, 0, 0, 0, V);
    const verre = add(new THREE.BoxGeometry(1.76, .4, .66), new THREE.MeshStandardMaterial({ color: 0xcfefff, transparent: true, opacity: .18, roughness: .05, metalness: .2, depthWrite: false }), 0, 1.07, 0, 0, 0, 0, V);
    for (let k = 0; k < 7; k++) { const col = [0xff7a8a, 0xf4e0c0, 0xffb060, 0xd070ff, 0x60e0d0, 0xfff0e0, 0xff5060][k], x = -.7 + k * .23; if (k % 2) { const s = add(new THREE.SphereGeometry(.07, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), M({ color: col, roughness: .3, emissive: col, emissiveIntensity: .15 }), x, .87, (k % 3 - 1) * .15, 0, 0, 0, V); s.scale.set(1.2, .6, 1); }
      else for (let b = 0; b < 4; b++) add(new THREE.CylinderGeometry(.008, .014, .16 + rnd() * .1, 5), M({ color: col, emissive: col, emissiveIntensity: .25 }), x + (b - 1.5) * .02, .95, (k % 3 - 1) * .15, 0, 0, (b - 1.5) * .3, V); }
    add(new THREE.SphereGeometry(.05, 16, 12), M({ color: 0xfff8f0, roughness: .1, metalness: .3, emissive: 0xfff0e0, emissiveIntensity: .3 }), .55, .92, .1, 0, 0, 0, V); }   // (une perle)
  // les tableaux de marine dans leurs cadres dorés
  const marine = (k) => T(256, 192, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, ["#e8c898", "#9ab8c8", "#e8a878"][k]); gr.addColorStop(.55, ["#6a8aa0", "#4a6a80", "#a86a58"][k]); gr.addColorStop(1, "#1a2a3a"); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.fillStyle = "rgba(255,255,255,.25)"; for (let i = 0; i < 30; i++) c.fillRect(rnd() * w, h * .6 + rnd() * h * .4, 10 + rnd() * 20, 2); c.fillStyle = "#2a1a10"; c.beginPath(); c.moveTo(w * .3, h * .62); c.lineTo(w * .7, h * .62); c.lineTo(w * .65, h * .7); c.lineTo(w * .35, h * .7); c.fill(); c.fillRect(w * .48, h * .2, 4, h * .42); c.fillStyle = "#f4ecd8"; c.beginPath(); c.moveTo(w * .5, h * .22); c.lineTo(w * .66, h * .5); c.lineTo(w * .5, h * .55); c.fill(); });
  [[-6.95, 1.75, -1.3, Math.PI / 2, 0], [-6.95, 1.75, 1.3, Math.PI / 2, 1], [5.6, 1.8, LZ - .03, Math.PI, 2], [-.8, 1.85, LZ - .03, Math.PI, 0]].forEach(([x, y, z, ry, k]) => { const F = new THREE.Group(); F.position.set(x, y, z); F.rotation.y = ry; g.add(F); add(new THREE.PlaneGeometry(.9, .66), M({ map: marine(k), roughness: .8 }), 0, 0, .03, 0, 0, 0, F); add(new THREE.BoxGeometry(1.04, .8, .04), laiton, 0, 0, 0, 0, 0, 0, F); });
  // l'entrée : l'échelle de laiton qui descend de la trappe (le rai de lumière du dehors)
  for (const sz of [-.25, .25]) add(new THREE.CylinderGeometry(.025, .025, 3.6, 8), laiton, -LX + .7, 1.8, sz); for (let k = 0; k < 10; k++) add(new THREE.CylinderGeometry(.018, .018, .5, 6), laiton, -LX + .7, .2 + k * .36, 0, Math.PI / 2);
  // les lampes : des globes dorés aux arceaux, la lampe de la table
  const LAMP = []; for (const x of [-4.8, -1.6, 1.6, 4.8]) { const b = add(new THREE.SphereGeometry(.12, 14, 10), new THREE.MeshBasicMaterial({ color: 0xffd8a0 }), x, HM + .6, 0); LAMP.push(b); add(new THREE.CylinderGeometry(.01, .01, .6, 5), laiton, x, HM + .95, 0); }
  // la table de cartes, au milieu, la carte marine dépliée, le globe
  add(new THREE.CylinderGeometry(.55, .55, .05, 24), bois2, -2.0, .78, -.4); add(new THREE.CylinderGeometry(.06, .12, .76, 10), bois, -2.0, .38, -.4);
  // la barre du Nautilus, près de l'orgue : la grande roue de bois et de laiton sur sa colonne, face à la baie
  const BARRE = new THREE.Group(); BARRE.position.set(LX - 2.3, 0, -1.4); BARRE.rotation.y = Math.PI * .85; g.add(BARRE);
  add(new THREE.CylinderGeometry(.1, .16, 1.1, 14), laiton, 0, .55, 0, 0, 0, 0, BARRE); add(new THREE.CylinderGeometry(.22, .26, .08, 18), laiton, 0, .04, 0, 0, 0, 0, BARRE);
  const ROUE = new THREE.Group(); ROUE.position.set(0, 1.28, .14); BARRE.add(ROUE); add(new THREE.TorusGeometry(.42, .035, 8, 40), bois2, 0, 0, 0, 0, 0, 0, ROUE); add(new THREE.TorusGeometry(.42, .012, 6, 40), laiton, 0, 0, .03, 0, 0, 0, ROUE);
  add(new THREE.CylinderGeometry(.08, .08, .08, 16), laiton, 0, 0, 0, Math.PI / 2, 0, 0, ROUE); for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2, sp = add(new THREE.CylinderGeometry(.016, .016, .66, 6), bois2, Math.cos(a) * .3, Math.sin(a) * .3, 0, 0, 0, a + Math.PI / 2, ROUE); sp.scale.y = .9;
    const po = add(new THREE.CylinderGeometry(.022, .03, .16, 8), bois2, Math.cos(a) * .55, Math.sin(a) * .55, 0, 0, 0, a + Math.PI / 2, ROUE); add(new THREE.SphereGeometry(.03, 8, 6), laiton, Math.cos(a) * .64, Math.sin(a) * .64, 0, 0, 0, 0, ROUE); }
  add(new THREE.CylinderGeometry(.2, .2, .06, 20), M({ color: 0x14243a, emissive: 0x3080c0, emissiveIntensity: .6 }), 0, 1.0, .1, Math.PI / 2 - .5, 0, 0, BARRE);   // (le cadran de profondeur)
  // (10.389) la porte du poste de pilotage, à l'avant, à côté de l'orgue : une porte de tôle rivetée au hublot rond, dans son cadre de laiton ; derrière, la coursive éclairée
  const PORTE = new THREE.Group(); PORTE.position.set(LX - .05, 0, -2.62); g.add(PORTE); const pM = M({ map: toleT, metalness: .55, roughness: .45, color: 0xb08860 });
  add(new THREE.BoxGeometry(.07, 2.05, .98), pM, 0, 1.03, .5, 0, 0, 0, PORTE); add(new THREE.TorusGeometry(.17, .03, 8, 24), laiton, -.045, 1.45, .5, 0, Math.PI / 2, 0, PORTE); add(new THREE.CircleGeometry(.15, 20), new THREE.MeshBasicMaterial({ color: 0xffd8a0 }), -.04, 1.45, .5, 0, -Math.PI / 2, 0, PORTE);
  add(new THREE.CylinderGeometry(.025, .025, .22, 8), laiton, -.07, 1.0, .85, 0, 0, Math.PI / 2, PORTE); for (const y of [.12, 1.94]) for (let k = 0; k < 6; k++) add(new THREE.SphereGeometry(.018, 6, 4), laiton, -.04, y, .1 + k * .16, 0, 0, 0, PORTE);
  const LUMP = add(new THREE.PlaneGeometry(.98, 2.05), new THREE.MeshBasicMaterial({ color: 0xffd090, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }), LX - .03, 1.03, -2.12, 0, -Math.PI / 2, 0);
  for (const z of [-2.66, -1.58]) add(new THREE.BoxGeometry(.1, 2.2, .08), laiton, LX - .05, 1.1, z); add(new THREE.BoxGeometry(.1, .1, 1.16), laiton, LX - .05, 2.15, -2.12);
  const VI = nSalonVictorien(g, { add, M, laiton, bois, bois2, velours, LX, LZ, HM, RB, YB2, BAIE, PEU }), ORG = VI.ORG;
  g.userData = { BAIE, vitre, RB, YB2, LX, LZ, LAMP, ORG, BARRE, ROUE, PORTE, LUMP, IRIS: VI.IRIS };
  return g; }

/* la mer derrière la baie : une grande sphère dont la couleur suit la profondeur, des rais de lumière, des bulles, des bancs de poissons, des méduses qui brillent (bleues, roses, rouges) */
function merNautilus(PEU) {
  const g = new THREE.Group(), rnd = Math.random;
  const ciel = new THREE.CanvasTexture(toile(32, 256, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#ffffff"); gr.addColorStop(.35, "#d0d0d0"); gr.addColorStop(.6, "#707070"); gr.addColorStop(1, "#202020"); c.fillStyle = gr; c.fillRect(0, 0, w, h); }));
  const fond = new THREE.Mesh(new THREE.SphereGeometry(60, 32, 20), new THREE.MeshBasicMaterial({ map: ciel, side: THREE.BackSide, color: 0x2a6a5a, fog: false, depthWrite: false })); g.add(fond);
  const pt = new THREE.CanvasTexture(toile(64, 64, (x) => { const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(.3, "rgba(255,255,255,.6)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); }));
  // les rais de lumière qui tombent de la surface
  const raiT = new THREE.CanvasTexture(toile(64, 256, (x) => { const gr = x.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "rgba(255,255,255,.9)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 256); const h = x.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,1)"); h.addColorStop(.5, "rgba(0,0,0,0)"); h.addColorStop(1, "rgba(0,0,0,1)"); x.globalCompositeOperation = "destination-out"; x.fillStyle = h; x.fillRect(0, 0, 64, 256); }));
  const RAIS = []; for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(2.5 + rnd() * 3, 34), new THREE.MeshBasicMaterial({ map: raiT, color: 0xc8fff4, transparent: true, opacity: .2, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); m.position.set(-14 + i * 3.5, 6, -10 - rnd() * 12); m.rotation.set(0, rnd() * .6 - .3, .25 + rnd() * .1); g.add(m); RAIS.push(m); }
  // les bulles
  const NB = PEU ? 120 : 260, bg = new THREE.BufferGeometry(), bp = new Float32Array(NB * 3); for (let i = 0; i < NB; i++) bp.set([(rnd() - .5) * 16, (rnd() - .5) * 12, -1.5 - rnd() * 10], i * 3); bg.setAttribute("position", new THREE.BufferAttribute(bp, 3));
  const BUL = new THREE.Points(bg, new THREE.PointsMaterial({ size: 5, sizeAttenuation: false, map: pt, color: 0xe8ffff, transparent: true, opacity: .8, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); BUL.frustumCulled = false; g.add(BUL);
  // les méduses : un chapeau translucide qui pulse, quatre fleurs au centre, de longs filaments ; elles brillent
  const MED = []; const nm = PEU ? 40 : 90; for (let i = 0; i < nm; i++) { const rouge = i % 9 === 3, rose = i % 9 === 5 || i % 9 === 7, violet = i % 9 === 1, col = new THREE.Color(rouge ? 0xff3a5a : rose ? 0xff7ad0 : violet ? 0xb07aff : i % 3 ? 0x5ac8ff : 0x7af0ff);
    const M2 = new THREE.Group(); const cha = new THREE.Mesh(new THREE.SphereGeometry(.5, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: .45, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); cha.scale.y = .7; M2.add(cha);
    const coe = new THREE.Mesh(new THREE.SphereGeometry(.22, 12, 8), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: .6, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); coe.scale.y = .5; coe.position.y = .08; M2.add(coe);
    const hal = new THREE.Sprite(new THREE.SpriteMaterial({ map: pt, color: col, transparent: true, opacity: .55, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); hal.scale.setScalar(2.4); M2.add(hal);
    const fil = []; for (let k = 0; k < 8; k++) { const pts = []; for (let j = 0; j <= 8; j++) pts.push(new THREE.Vector3(0, 0, 0)); const geo = new THREE.BufferGeometry().setFromPoints(pts), l = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: col, transparent: true, opacity: .55, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); l.userData.a = k / 8 * Math.PI * 2; M2.add(l); fil.push(l); }
    const s = .5 + rnd() * 1.1, zz = -2 - Math.pow(rnd(), 1.6) * 16; M2.scale.setScalar(s); M2.position.set((rnd() - .5) * (8 - zz * 1.1), (rnd() - .5) * (6 - zz * .7), zz); M2.userData = { cha, coe, fil, hal, ph: rnd() * 6, v: .15 + rnd() * .25, x0: M2.position.x, y0: M2.position.y }; g.add(M2); MED.push(M2); }
  // le plancton qui brille : des voiles de petites lumières de couleur, en profondeur
  const plT = new THREE.CanvasTexture(toile(512, 512, (x) => { for (let i = 0; i < 700; i++) { const px = Math.random() * 512, py = Math.random() * 512, r = .6 + Math.random() * 2.2; x.fillStyle = ["#7af0ff", "#ff9ae0", "#c8a0ff", "#a0ffb0", "#fff0a0"][i % 5]; x.globalAlpha = .4 + Math.random() * .6; x.beginPath(); x.arc(px, py, r, 0, 7); x.fill(); } }));
  const PLA = [0, 1].map(k => { const m = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), new THREE.MeshBasicMaterial({ map: plT, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); m.position.set(0, 0, -6 - k * 7); g.add(m); return m; });
  // les poissons : des bancs argentés et dorés qui tournent
  const NP = PEU ? 70 : 160, ESP = nEspeces(), FI = ESP.slice(0, 4).map(E => { const n = Math.ceil(NP / 4), C = new THREE.InstancedMesh(E.corps, E.matB, n), Qm = new THREE.InstancedMesh(E.queue, E.matB, n); C.frustumCulled = Qm.frustumCulled = false; const z0 = new THREE.Matrix4().makeScale(0, 0, 0); for (let k = 0; k < n; k++) { C.setMatrixAt(k, z0); Qm.setMatrixAt(k, z0); } g.add(C); g.add(Qm); return { C, Q: Qm, n: 0 }; }), pd = [], POI = FI[0].C;   /* (10.390 : les vraies espèces des récifs) */
  for (let i = 0; i < NP; i++) { const ban = i % 4; pd.push({ ban, k: FI[ban].n++, r: 2 + rnd() * 1.6, ph: rnd() * 6.3, y: (rnd() - .5) * 1.4, v: .4 + rnd() * .2, s: .16 + rnd() * .08, cx: [-6, 5, -2, 8][ban], cy: [1.5, -1, 3, 2][ban], cz: [-7, -9, -12, -6][ban] }); }
   const m4 = new THREE.Matrix4(), mq = new THREE.Matrix4(), mq2 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), V3 = new THREE.Vector3(), S3 = new THREE.Vector3(1, 1, 1);
  const anime = (t, dt, P) => {   // P : { couleur (THREE.Color), rais (0..1), bulles (0..1), meduses (0..1), poissons (0..1), monte (vitesse des bulles), }
    fond.material.color.copy(P.couleur); RAIS.forEach((m, i) => { m.material.opacity = P.rais * (.12 + .08 * Math.sin(t * .6 + i)); });
    for (let i = 0; i < NB; i++) { let y = bp[i * 3 + 1] + dt * (P.monte || 1.2) * (.6 + (i % 5) * .2); if (y > 7) y = -7; bp[i * 3 + 1] = y; } bg.attributes.position.needsUpdate = true; BUL.material.opacity = .8 * P.bulles;
    MED.forEach((m, i) => { const u = m.userData, k = Math.max(0, Math.min(1, P.meduses * 1.6 - (i % 3) * .2)), on = k > .005, pu = Math.sin(t * 1.6 + u.ph); m.visible = on; if (!on) return; u.cha.scale.set(1 + pu * .12, .7 - pu * .14, 1 + pu * .12); m.position.y = u.y0 + Math.sin(t * u.v + u.ph) * 1.2;   /* (10.388 : elles se dévoilent toutes ensemble, en fondu) */ u.cha.material.opacity = .45 * k; u.coe.material.opacity = .6 * k; m.position.x = u.x0 + Math.sin(t * .2 + u.ph) * .8;
      u.hal.material.opacity = (.35 + .25 * (pu * .5 + .5)) * k; u.fil.forEach(l => { l.material.opacity = .55 * k; const p = l.geometry.attributes.position; for (let j = 0; j <= 8; j++) { const a = l.userData.a; p.setXYZ(j, Math.cos(a) * .3 + Math.sin(t * 2 + j * .6 + a) * .06 * j, -j * .28, Math.sin(a) * .3 + Math.cos(t * 1.7 + j * .5) * .06 * j); } p.needsUpdate = true; }); });
    for (let i = 0; i < NP; i++) { const d = pd[i], F = FI[d.ban], on = i / NP < P.poissons, hb = d.ban % 2 ? Math.PI : 0, fr = ((d.ph / 6.3 + t * d.v * .12) % 1 + 1) % 1, al = (fr - .5) * 22; if (!on) { m4.makeScale(0, 0, 0); F.C.setMatrixAt(d.k, m4); F.Q.setMatrixAt(d.k, m4); continue; } V3.set(d.cx * .3 + Math.cos(hb) * al, d.cy + d.y + Math.sin(t + i) * .1, d.cz + (d.r - 2.8) * 1.2); e.set(0, hb + Math.sin(t * 2.2 + i) * .08, Math.sin(t * 2 + i) * .06); q.setFromEuler(e); S3.setScalar(d.s * Math.min(1, Math.sin(Math.PI * fr) * 4)); m4.compose(V3, q, S3); F.C.setMatrixAt(d.k, m4);
      m4.multiply(mq.makeTranslation(-.88, 0, 0)).multiply(mq2.makeRotationY(Math.sin(t * 9 + i) * .45)).multiply(mq.makeTranslation(.88, 0, 0)); F.Q.setMatrixAt(d.k, m4); }
    for (const F of FI) F.C.instanceMatrix.needsUpdate = F.Q.instanceMatrix.needsUpdate = true; PLA.forEach((q2, i) => { q2.material.opacity = P.plancton * (.4 + .4 * Math.sin(t * 2 + i)); q2.rotation.z = t * .02 * (i ? -1 : 1); }); };
  g.userData = { anime, fond, MED, POI };
  return g; }

/* (10.387) la sortie du Nautilus, calée sur la musique (« Iron under the Seine ») :
   0 s le quai, la nuit calme ; 7 s l'eau s'allume, turquoise, des bulles d'or montent ; 14 s elle bouillonne, des cercles d'écume ; 21 s la lumière grandit sous la surface ;
   26 s l'éperon crève l'eau, une gerbe d'écume pailletée ; 34 s toute la coque sort et se pose, l'eau ruisselle ; 38 s les hublots s'allument un à un ; 44 s le fanal ;
   48 s la trappe s'ouvre dans un rai de lumière dorée, le capitaine Nemo monte ; 53 s il parle ; 70 s la passerelle se déploie, on monte à bord, on descend par la trappe */
// sous l'eau, le ciel de Paris (avec ses nuages) ne doit jamais apparaître derrière la mer : un fond bleu océan, remis en place au retour
let nBG0 = null, nFar0 = null; const nBGM = new THREE.Color(0x0c4a66);
const nCielMer = (SC) => { if (SC.background !== nBGM) { if (nBG0 === null) nBG0 = SC.background; SC.background = nBGM; } nBGM.setHex(0x0c4a66); if (SC.fog && SC.fog.color) nBGM.copy(SC.fog.color);
  const c = M.camera; if (c && c.far < 160) { if (nFar0 === null) nFar0 = c.far; c.far = 160; c.updateProjectionMatrix(); } };   // (et la caméra voit assez loin pour ne pas couper la mer du hublot)
/* (10.412) libérer la mémoire de la carte graphique d'un décor qu'on quitte (le Titanic : sur téléphone, garder l'épave en mémoire derrière Notre-Dame faisait perdre l'image — écran blanc à la fin) */
const nLiberer = (g) => { const vus = new Set(); g.traverse(o => { if (o.geometry) o.geometry.dispose(); if (o.isInstancedMesh && o.dispose) o.dispose(); for (const m of o.material ? (Array.isArray(o.material) ? o.material : [o.material]) : []) { if (vus.has(m)) continue; vus.add(m); for (const k in m) { const v = m[k]; if (v && v.isTexture) v.dispose(); } m.dispose(); } }); };
const nCielRend = (SC) => { if (SC.background === nBGM) SC.background = nBG0; nBG0 = null; const c = M.camera; if (c && nFar0 !== null) { c.far = nFar0; c.updateProjectionMatrix(); } nFar0 = null; };
// Voix du capitaine Nemo : réplique -> fichier sons/nemo/nemo-XX.mp3 (la musique baisse pendant la voix)
const nVOIX = {
  "Ne craignez rien. Je suis le capitaine Nemo… et voici le Nautilus.": 1,
  "Une créature s'est éveillée dans les profondeurs. Si elle remonte la Seine, Paris est perdu.": 2,
  "J'ai besoin de vous. Vite, montez à bord !": 3,
  "Bienvenue à bord du Nautilus. Ici, sous la mer, nous sommes libres.": 4,
  "Accrochez-vous… Plongée !": 5,
  "Les profondeurs de la Seine cachent bien des choses… bien plus que les Parisiens ne l’imaginent.": 6,
  "Regardez. Peu d'hommes ont vu ce que vous voyez en ce moment.": 7,
  "La créature se cache au-delà de l'Atlantide. Venez… au poste de pilotage !": 8,
  "Asseyez-vous. Prenez les commandes : le Nautilus vous obéira.": 9,
  "En avant… toute !": 10,
  "Regardez bien, mon ami… Peu d'hommes ont vu ce que vous allez voir.": 11,
  "Le royaume des méduses… Voyez : elles s'écartent pour nous laisser passer.": 12,
  "On les dirait faites de lumière… et de rêve.": 13,
  "Une baleine… Elle chante pour les siens. Écoutez.": 14,
  "Le grand récif. Des milliers de couleurs que le soleil ne voit jamais.": 15,
  "Des raies mantas… Elles nous font une escorte d'honneur.": 16,
  "Ces colonnes… Nous approchons.": 17,
  "Les abysses. J'allume le fanal.": 18,
  "Là… cette petite lumière… Une baudroie. Gardons nos distances.": 19,
  "Voici ce que la mer cache depuis dix mille ans…": 20,
  "La gardienne au trident veille encore sur sa cité.": 21,
  "Ses temples, ses jardins de pierre… Tout est resté comme les Atlantes l'ont laissé.": 22,
  "Arrêtez les machines… Regardez la tour.": 23,
  "Le Kraken !": 24,
  "Tenez-vous bien… J'électrise la coque !": 25,
  "Encore !": 26,
  "Une dernière fois !": 27,
  "Il s'enfuit vers le large… Paris est sauvé.": 28,
  "L'Atlantide retrouve sa paix. Gardons son secret, voulez-vous ?": 29,
  "Remontons vers la lumière.": 30,
  "Il est reparti dans les abysses. Il ne reviendra pas de sitôt.": 31,
  "Paris ne saura jamais ce qu'il vous doit… mais moi, je le sais.": 32,
  "Vous avez le cœur d'un vrai marin.": 33,
  "Remontons. La Seine nous attend.": 34,
  "Nous voici chez vous.": 35,
  "Le Nautilus n'oubliera jamais votre courage.": 36,
  "Les mers sont immenses… et il me reste tant de merveilles à vous montrer.": 37,
  "Vous savez… pendant des années, j'ai fui les hommes.": 38,
  "Mais vous m'avez rappelé ce qu'est un ami.": 39,
  "Voulez-vous marcher dans ses rues ? Les scaphandres sont prêts.": 43, "Le sas s'ouvre. Respirez lentement… et suivez-moi.": 44,
  "Ici, les Atlantes célébraient la mer. Chaque pierre raconte une histoire.": 45, "Des dauphins ! Ils viennent saluer les gardiens de la cité.": 46,
  "Doucement près des méduses… Elles sont belles, mais elles piquent.": 47, "La gardienne vous regarde… Je crois qu'elle vous remercie.": 48,
  "Ne vous éloignez pas trop, mon ami.": 49, "Notre air s'épuise. Retournons au Nautilus.": 50,
  "Celui-ci vous a pris en amitié… Accrochez-vous à son aileron : il veut vous montrer la cité !": 51,
  "Quelle promenade ! Mais l\'air commence à manquer… Il est temps de rentrer au Nautilus.": 52,
  /* (10.407) le voyage vers le Titanic */
  "Deux voyages vous attendent : la cité engloutie de l'Atlantide… ou le plus célèbre naufrage de l'histoire. Choisissez.": 53,
  "Le Titanic. Le plus grand paquebot de son temps, que l'on disait insubmersible.": 54,
  "Dans la nuit du 14 au 15 avril 1912, il a heurté un iceberg. En moins de trois heures, il a sombré dans l'Atlantique Nord.": 55,
  "Plus de mille cinq cents âmes ont péri cette nuit-là. Nous irons là-bas avec respect.": 56,
  "Il repose à près de quatre mille mètres de fond. Descendons.": 57,
  "À cette profondeur, aucun scaphandre ne résiste : l'eau vous écraserait. C'est pourquoi j'ai construit ceci.": 58,
  "Mon robot d'exploration. Une coque de laiton, deux projecteurs, des hélices… et un œil de verre qui verra tout pour nous.": 59,
  "C'est vous qui le piloterez. Doucement : l'épave est fragile.": 60,
  "Plus un rayon de soleil… Ce qui tombe autour de nous, c'est la neige marine.": 61,
  "Trois mille huit cents mètres. Nous y sommes.": 62,
  "Regardez… la proue.": 63,
  "J'ouvre la trappe. Le robot est à vous.": 64,
  "La proue… Les rambardes sont encore là, couvertes de rouille.": 65,
  "Ces stalactites rousses, ce sont des « rusticles » : des bactéries qui dévorent le fer, lentement.": 66,
  "L'ancre de bâbord, toujours à sa place depuis plus d'un siècle.": 67,
  "Ici s'élevait le grand escalier, sous sa verrière. Il n'en reste qu'un puits ouvert.": 68,
  "La passerelle… Il ne reste du gouvernail de commande que cette colonne de bronze.": 69,
  "Des cabines. Un lit de fer, des fenêtres… C'était la vie de quelqu'un.": 70,
  "Le navire s'est brisé en deux. La poupe repose à six cents mètres d'ici, au milieu des débris.": 71,
  "Les batteries du robot faiblissent. Ramenez-le vers la trappe.": 72,
  "Laissons-les en paix. Remontons.": 73,
  "Voilà Paris. Le Titanic dort là-bas… et vous l'avez vu de vos yeux.": 74,
  "La salle à manger des premières classes… Les vitraux ont résisté à tout.": 75,
  "Le grand couloir de l'équipage. Il traversait tout le navire, de l'avant à l'arrière.": 76,
  "La cale avant… Des caisses, des malles, tout ce que l'on emportait vers l'Amérique.": 77,
  "Ils sont toujours là… Ils veillent sur leur navire. N'ayez pas peur.": 78,
  "Laissez-moi d'abord vous guider. Je connais ce navire mieux que personne.": 79,
  "Le temps d'un souffle… la salle à manger telle qu'elle était, un soir d'avril 1912.": 80,
  "À vous, maintenant. Explorez librement… mais surveillez les batteries.": 81,
  "Ce n'est pas un adieu…": 40,
  "…c'est un au revoir.": 41,
  "Non… plutôt un à bientôt.": 42,
};
let nVX = null;
// (iPhone, iPad : un son lancé en plein film, sans geste du joueur, est bloqué. On débloque donc un seul lecteur au lancement, pendant le geste, et on le réutilise pour chaque réplique.)
function nVoixPrime() { try { if (!nVX) { nVX = new Audio(); nVX.preload = "auto"; nVX.setAttribute("playsinline", ""); }
  nVX.muted = true; nVX.src = "sons/nemo/nemo-05.mp3"; const pr = nVX.play(); if (pr) pr.then(() => { nVX.pause(); nVX.currentTime = 0; nVX.muted = false; }).catch(() => { nVX.muted = false; }); else nVX.muted = false; } catch (e) {} }
function nVoix(txt, mus) {
  const n = nVOIX[txt]; if (!n) return; if (!nVX) nVoixPrime();
  const v = nVX, vg = M.volumeGeneral ?? 1, rend = () => { if (mus) mus.volume = vg; };
  try { v.pause(); } catch (e) {} v.muted = false; v.volume = Math.min(1, vg); v.src = "sons/nemo/nemo-" + String(n).padStart(2, "0") + ".mp3"; v.onended = rend; v.onerror = rend;
  if (mus) mus.volume = vg * .45; const pr = v.play(); if (pr) pr.catch(rend);
}
/* (10.396) l'eau qui ruisselle le long de la coque quand le Nautilus sort de l'eau : des filets qui suivent la courbe des tôles,
   s'accélèrent, puis tombent en gouttes dans la Seine ; et des nappes qui débordent du pont et coulent sur les flancs */
function nRuissel(NA, PEU) {
  const L = 26, R = 2.3, rayon = (x) => { const u = x / L + .5; if (u <= 0 || u >= 1) return 0; let r = R * Math.pow(Math.sin(Math.PI * Math.pow(u, .92)), .62); if (u > .8) r *= 1 - (u - .8) * 1.2; return r; };
  const G = new THREE.Group(); NA.add(G); const n = PEU ? 220 : 480, pos = new Float32Array(n * 6), col = new Float32Array(n * 6), geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
  const LS = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); LS.frustumCulled = false; G.add(LS);
  const F = Array.from({ length: n }, () => ({ x: Math.random() * 21 - 11, s: Math.random() < .5 ? -1 : 1, th: Math.random() * 2, w: .5 + Math.random() * .7, ch: false, y: 0, z: 0, vy: 0, b: .5 + Math.random() * .5, tf: 1.75 + Math.random() * .5 }));
  // les nappes : une bande qui épouse la coque puis tombe droit
  const tx = new THREE.CanvasTexture(toile(64, 256, (c, w, h) => { c.clearRect(0, 0, w, h); for (let i = 0; i < 26; i++) { const x = Math.random() * w, lw = 1 + Math.random() * 3, y0 = Math.random() * h, l = 40 + Math.random() * 140, g = c.createLinearGradient(0, y0, 0, y0 + l); g.addColorStop(0, "rgba(255,255,255,0)"); g.addColorStop(.5, "rgba(230,250,255,.9)"); g.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = g; c.fillRect(x, y0, lw, l); c.fillRect(x, y0 - h, lw, l); } }));
  tx.wrapS = tx.wrapT = THREE.RepeatWrapping; const mN = new THREE.MeshBasicMaterial({ map: tx, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
  for (const x0 of [-8, -4.5, -1, 2.5, 6]) for (const s of [-1, 1]) { const W = .7 + Math.random() * .5, NS = 14, NV = NS + 6, vs = [], uv = [], ix = [];
    for (let j = 0; j <= NV; j++) { const th = j <= NS ? .35 + 1.55 * j / NS : 1.9; for (let k = 0; k < 2; k++) { const x = x0 + (k - .5) * W, r = rayon(x) + .035; let y = r * Math.cos(th), z = s * r * Math.sin(th); if (j > NS) { y -= (j - NS) * .7; z += s * (j - NS) * .05; } vs.push(x, y, z); uv.push(k, -j / NV * 1.6); } }
    for (let j = 0; j < NV; j++) { const a = j * 2; ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(vs, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); const m = new THREE.Mesh(g, mN); m.frustumCulled = false; G.add(m); }
  const maj = (dt, k, yEau) => { G.visible = k > .01; if (!G.visible) return; tx.offset.y += dt * 1.6; mN.opacity = .8 * k;
    for (let i = 0; i < n; i++) { const f = F[i]; let hx, hy, hz, qx, qy, qz;
      if (!f.ch) { f.w += dt * 1.6; f.th += dt * f.w * .55; const r = rayon(f.x) + .03; hx = f.x; hy = r * Math.cos(f.th); hz = f.s * r * Math.sin(f.th); const t2 = f.th - .1 - f.w * .05; qx = f.x; qy = r * Math.cos(t2); qz = f.s * r * Math.sin(t2);
        if (f.th > f.tf) { f.ch = true; f.y = hy; f.z = hz; f.vy = -f.w * r * .6; } }
      else { f.vy -= dt * 9.8; f.y += f.vy * dt; f.z += f.s * dt * .3; hx = qx = f.x; hy = f.y; hz = qz = f.z; qy = f.y - f.vy * .045;
        if (f.y < yEau) { f.ch = false; f.th = Math.random() * .4; f.w = .4 + Math.random() * .6; f.x = Math.random() * 21 - 11; } }
      if (rayon(f.x) < .4) { hy = qy = -999; } const a = (Math.random() < .5 ? 1 : .55) * f.b * k * (i / n < k ? 1 : 0); pos.set([hx, hy, hz, qx, qy, qz], i * 6); col.set([.85 * a, .96 * a, a, .2 * a, .26 * a, .3 * a], i * 6); }
    geo.attributes.position.needsUpdate = true; geo.attributes.color.needsUpdate = true; };
  return { G, maj };
}
/* (10.397) la musique d'une partie entre en fondu pendant que la précédente s'éteint : les passages d'une cinématique à l'autre s'enchaînent sans coupure */
function nMusFondu(mus, ms) { const vg = M.volumeGeneral ?? 1, t0 = performance.now(); mus.volume = 0; const f = () => { const k = Math.min(1, (performance.now() - t0) / ms); if (mus.volume < vg * .5 || k < 1) mus.volume = Math.max(mus.volume, vg * k * k); if (k < 1) requestAnimationFrame(f); }; f(); }
/* (10.407) le robot d'exploration du capitaine Nemo — une création à nous, dans le style du Nautilus : une coque de laiton rivetée en fuseau, cerclée de fer ;
   à l'avant, le grand œil de verre (l'objectif, derrière) ; deux bras qui portent les projecteurs ; quatre hélices carénées (deux pour avancer, deux pour monter) ;
   les patins dessous, la pince repliée, l'anneau de levage dessus. L'avant vers +z ; environ 1,6 m de long. */
function nRobot() {
  const g = new THREE.Group(), L = 1.5, R = .36;
  const rivT = new THREE.CanvasTexture(toile(256, 128, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#f0c86a"); gr.addColorStop(.5, "#c8963a"); gr.addColorStop(1, "#8a5a20"); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(${Math.random() < .5 ? "90,50,10" : "255,230,160"},${Math.random() * .12})`; c.fillRect(Math.random() * w, Math.random() * h, 3 + Math.random() * 30, 2 + Math.random() * 6); }
    c.strokeStyle = "rgba(60,34,8,.7)"; c.lineWidth = 2; for (let x = 0; x <= w; x += 64) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } for (let y = 0; y <= h; y += 64) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
    for (let x = 6; x < w; x += 10) for (let y = 0; y <= h; y += 64) { c.fillStyle = "#ffe8a8"; c.beginPath(); c.arc(x, y + 5, 2, 0, 7); c.fill(); c.fillStyle = "rgba(60,30,6,.8)"; c.beginPath(); c.arc(x + .8, y + 5.8, 1.3, 0, 7); c.fill(); } }));
  rivT.wrapS = rivT.wrapT = THREE.RepeatWrapping; rivT.repeat.set(3, 1); rivT.colorSpace = THREE.SRGBColorSpace;
  const mB = new THREE.MeshStandardMaterial({ map: rivT, metalness: .85, roughness: .32, color: 0xffffff }), mF = new THREE.MeshStandardMaterial({ color: 0x2a2622, metalness: .7, roughness: .45 }), mL = new THREE.MeshStandardMaterial({ color: 0xe8c060, metalness: .95, roughness: .22 });
  // la coque en fuseau
  const pr = []; for (let i = 0; i <= 24; i++) { const u = i / 24, r = R * Math.pow(Math.sin(Math.PI * (.08 + .84 * u)), .55); pr.push(new THREE.Vector2(Math.max(.02, r), (u - .5) * L)); }
  const co = new THREE.Mesh(new THREE.LatheGeometry(pr, 40), mB); co.rotation.x = Math.PI / 2; co.scale.set(1, 1, .92); g.add(co);
  for (const z of [-.42, -.05, .32]) { const t = new THREE.Mesh(new THREE.TorusGeometry(R * .99, .022, 8, 40), mF); t.position.z = z; t.scale.y = .92; g.add(t); }
  // le grand œil de verre et son objectif
  const ce = new THREE.Mesh(new THREE.TorusGeometry(.27, .045, 10, 36), mL); ce.position.z = L / 2 - .08; g.add(ce);
  const ve = new THREE.Mesh(new THREE.SphereGeometry(.27, 28, 16, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x9fd8ff, metalness: .1, roughness: .05, transparent: true, opacity: .4, depthWrite: false })); ve.rotation.x = Math.PI / 2; ve.position.z = L / 2 - .08; g.add(ve);
  const ob = new THREE.Mesh(new THREE.CylinderGeometry(.09, .12, .16, 20), mF); ob.rotation.x = Math.PI / 2; ob.position.z = L / 2 - .1; g.add(ob);
  const len = new THREE.Mesh(new THREE.CircleGeometry(.075, 20), new THREE.MeshStandardMaterial({ color: 0x0a1a2a, emissive: 0x1a6aff, emissiveIntensity: .8, roughness: .1 })); len.position.z = L / 2 - .01; g.add(len);
  // les bras et les projecteurs
  const PRJ = []; for (const sx of [-1, 1]) { const br = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .42, 8), mF); br.rotation.z = Math.PI / 2; br.position.set(sx * (R + .14), .06, .38); g.add(br);
    const pj = new THREE.Group(); pj.position.set(sx * (R + .34), .06, .42); g.add(pj); const cy = new THREE.Mesh(new THREE.CylinderGeometry(.09, .11, .22, 18), mL); cy.rotation.x = Math.PI / 2; pj.add(cy);
    const vi = new THREE.Mesh(new THREE.CircleGeometry(.085, 18), new THREE.MeshBasicMaterial({ color: 0xfff4d8 })); vi.position.z = .112; pj.add(vi); PRJ.push({ pj, vi }); }
  // les hélices carénées
  const HEL = []; const helice = (x, y, z, vert) => { const gr = new THREE.Group(); gr.position.set(x, y, z); if (vert) gr.rotation.x = Math.PI / 2; g.add(gr);
    const ca = new THREE.Mesh(new THREE.CylinderGeometry(.15, .15, .14, 24, 1, true), mL); ca.material = mL; ca.rotation.x = Math.PI / 2; gr.add(ca); const an = new THREE.Mesh(new THREE.TorusGeometry(.15, .018, 6, 24), mL); an.position.z = .07; gr.add(an);
    const ro = new THREE.Group(); gr.add(ro); for (let k = 0; k < 3; k++) { const pa = new THREE.Mesh(new THREE.BoxGeometry(.03, .12, .012), mF); pa.position.y = .065; pa.rotation.y = .5; const pv = new THREE.Group(); pv.rotation.z = k * Math.PI * 2 / 3; pv.add(pa); ro.add(pv); }
    const mo = new THREE.Mesh(new THREE.SphereGeometry(.035, 8, 6), mF); ro.add(mo); HEL.push(ro); };
  for (const sx of [-1, 1]) { helice(sx * .3, -.02, -L / 2 + .12, false); helice(sx * .44, .12, -.1, true); const su = new THREE.Mesh(new THREE.BoxGeometry(.2, .03, .06), mF); su.position.set(sx * (R + .02), .12, -.1); g.add(su); }
  // les patins, la pince, l'anneau
  for (const sx of [-1, 1]) { const pa = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, 1.1, 8), mF); pa.rotation.x = Math.PI / 2; pa.position.set(sx * .2, -R - .12, 0); g.add(pa); for (const z of [-.35, .35]) { const pi = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, .16, 6), mF); pi.position.set(sx * .2, -R - .05, z); g.add(pi); } }
  { const p1 = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, .3, 8), mL); p1.position.set(0, -R + .02, .42); p1.rotation.x = 1.1; g.add(p1); for (const sx of [-1, 1]) { const d = new THREE.Mesh(new THREE.BoxGeometry(.02, .02, .1), mF); d.position.set(sx * .03, -R - .06, .56); d.rotation.y = sx * .3; g.add(d); } }
  { const an = new THREE.Mesh(new THREE.TorusGeometry(.08, .018, 8, 18), mL); an.position.set(0, R + .06, 0); g.add(an); const fl = new THREE.Mesh(new THREE.SphereGeometry(.03, 8, 6), new THREE.MeshBasicMaterial({ color: 0xff4020 })); fl.position.set(0, R - .01, -.3); g.add(fl); g.userData.balise = fl; }
  g.userData.PRJ = PRJ; g.userData.HEL = HEL; g.userData.lampes = (k) => { for (const P of PRJ) P.vi.material.color.setRGB(.25 + .75 * k, .23 + .72 * k, .2 + .65 * k); };
  g.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  return g; }
/* (10.407) au panneau du quai : Nemo propose deux voyages — l'Atlantide, ou l'épave du Titanic */
function choixNautilus(L, o) {
  if (!M || M.cine || L.cineNaut || document.getElementById("nChoix")) return; nVoixPrime();
  const C0 = M.ctx.conteneur || document.body, d = document.createElement("div"); d.id = "nChoix";
  d.style.cssText = "position:absolute;inset:0;z-index:60;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle,rgba(4,30,48,.55),rgba(0,6,12,.85));opacity:0;transition:opacity .6s";
  const carte = (ico, titre, sous, fond) => `<button data-m="${titre}" style="all:unset;cursor:pointer;width:min(42vw,290px);min-height:min(48vw,250px);border-radius:18px;padding:18px 14px;box-sizing:border-box;text-align:center;background:${fond};border:2px solid #d8b060;box-shadow:0 0 26px rgba(120,220,255,.35),0 8px 24px #000a;color:#f6e6bc;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">
    <div style="font-size:clamp(44px,9vw,74px);line-height:1">${ico}</div><div style="font:700 clamp(17px,3.2vw,26px)/1.15 Georgia,serif;letter-spacing:.06em;color:#ffd77a">${titre}</div><div style="font:italic 400 clamp(12px,2vw,16px)/1.35 Georgia,serif;color:#cfeef0">${sous}</div></button>`;
  d.innerHTML = `<div style="display:flex;flex-direction:column;align-items:center;gap:18px;padding:16px;max-width:100%"><div style="font:italic 400 clamp(15px,2.6vw,24px)/1.3 Georgia,serif;color:#f3d27a;text-align:center;text-shadow:0 2px 6px #000">Où le Nautilus vous emmène-t-il ?</div>
    <div style="display:flex;gap:clamp(10px,3vw,28px);flex-wrap:wrap;justify-content:center">${carte("🏛️", "L'Atlantide", "la cité engloutie, ses temples, ses dauphins", "linear-gradient(160deg,#0f5a78,#062a40)")}${carte("🚢", "Le Titanic", "l'épave, à quatre mille mètres sous l'Atlantique", "linear-gradient(160deg,#23303a,#05090d)")}</div>
    <button data-m="x" style="all:unset;cursor:pointer;color:#cfd8dc;font:600 15px Lato,Arial,sans-serif;padding:8px 18px;border-radius:99px;border:1px solid #fff4">Plus tard</button></div>`;
  C0.appendChild(d); requestAnimationFrame(() => { d.style.opacity = "1"; });
  const txt = "Deux voyages vous attendent : la cité engloutie de l'Atlantide… ou le plus célèbre naufrage de l'histoire. Choisissez."; setTimeout(() => { if (d.parentNode) { stFilm(txt, 8100, "Capitaine Nemo"); nVoix(txt, null); } }, 350);
  const fermer = () => { d.style.opacity = "0"; setTimeout(() => d.remove(), 600); try { if (nVX) nVX.pause(); } catch (e) {} };
  let pris = false; const choisir = (m) => { if (pris) return; pris = true; fermer(); if (m === "x") return; sortieNautilus(L, { ...o, mode: m === "Le Titanic" ? "titanic" : "atlantide" }); };
  d.addEventListener("pointerdown", e => { const b = e.target.closest && e.target.closest("button"); if (!b) return; e.preventDefault(); e.stopPropagation(); choisir(b.dataset.m); }, true);
  /* (10.409) à la manette (ou aux flèches et Entrée) : gauche / droite pour choisir, A pour valider, B pour « Plus tard » */
  const BT = [...d.querySelectorAll("button")]; let sel = 0, lache = false, prec = {}, rep = 0;
  const marque = () => BT.forEach((b, i) => { b.style.outline = i === sel ? "4px solid #ffe08a" : "none"; b.style.outlineOffset = "4px"; b.style.transform = i === sel ? "scale(1.05)" : ""; b.style.transition = "transform .15s"; }); marque();
  const bouge = (k) => { sel = (sel + k + BT.length) % BT.length; marque(); };
  const kd = (e) => { if (!d.parentNode || pris) return; const k = e.key; if (k === "ArrowRight" || k === "ArrowDown") bouge(1); else if (k === "ArrowLeft" || k === "ArrowUp") bouge(-1); else if (k === "Enter" || k === " ") choisir(BT[sel].dataset.m); else if (k === "Escape") choisir("x"); else return; e.preventDefault(); e.stopPropagation(); };
  window.addEventListener("keydown", kd, true);
  const boucle = (now) => { if (!d.parentNode || pris) { window.removeEventListener("keydown", kd, true); return; } requestAnimationFrame(boucle);
    let g = null; try { for (const g2 of (navigator.getGamepads ? navigator.getGamepads() : [])) if (g2 && g2.connected) { g = g2; break; } } catch (e) {} if (!g) return;
    const B = (i) => !!(g.buttons[i] && g.buttons[i].pressed), ax = g.axes[0] || 0, dir = B(15) || ax > .5 ? 1 : B(14) || ax < -.5 ? -1 : B(13) || (g.axes[1] || 0) > .5 ? 2 : B(12) || (g.axes[1] || 0) < -.5 ? -2 : 0;
    if (!lache) { if (!B(0) && !B(1) && !dir) lache = true; return; }   /* (on attend que le bouton qui a ouvert le panneau soit relâché) */
    if (dir && (dir !== prec.dir || now > rep)) { bouge(dir === 2 ? (sel < 2 ? 2 - sel : -2) : dir === -2 ? (sel === 2 ? -2 : 0) : dir); rep = now + 350; } prec.dir = dir;
    if (B(0) && !prec.a) choisir(BT[sel].dataset.m); else if (B(1) && !prec.b) choisir("x"); prec.a = B(0); prec.b = B(1); };
  requestAnimationFrame(boucle); }
function sortieNautilus(L, o) {
  if (!M || M.cine || L.cineNaut) return; const p = M.gens.get(M.moiNum); if (!p) return; L.cineNaut = true;
  if (M.prets) for (const k of Object.keys(M.prets)) { const q = M.prets[k]; delete M.prets[k]; try { if (q && q.scene) libererScene(q.scene); } catch (e) {} }   /* (10.402 : le lieu voisin préparé d'avance est libéré : sur téléphone, la carte graphique saturait en montant à bord) */
  const TI = o.mode === "titanic", PEU = PETIT || MOBILE || GPU_MODESTE, YE = o.YE, YB = o.YB, X0 = -61.6, Z0 = 13.4, YF = YE - .75, XH = X0 + 1.6, SC = M.scene, c = M.camera;
  const G = new THREE.Group(); SC.add(G); const NA = nautilus3D(); NA.visible = false; NA.position.set(X0, YE - 11, Z0); G.add(NA); const U = NA.userData; U.vitre.emissiveIntensity = 0; U.trou.material.emissiveIntensity = 0;
  const NE = fabNemo(); NE.visible = false; G.add(NE);
  for (const q of [NA, NE]) q.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });   /* (pas d'ombres portées : le film reste fluide) */
  const sm = (a, b, t) => { const u = Math.min(1, Math.max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u); };
  const pt = (() => { const cv = toile(64, 64, (x) => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.25, "rgba(255,255,255,.8)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); }); const t = new THREE.CanvasTexture(cv); return t; })();
  const nuage = (n, taille) => { const geo = new THREE.BufferGeometry(), pos = new Float32Array(n * 3), col = new Float32Array(n * 3); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
    const m = new THREE.Points(geo, new THREE.PointsMaterial({ size: taille * Math.min(2, devicePixelRatio || 1), sizeAttenuation: false, map: pt, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 1 })); m.frustumCulled = false; G.add(m); return { m, pos, col, geo, n }; };
  const COUL = [[.3, 1, .95], [1, .82, .35], [.55, .85, 1], [1, .55, .85], [.7, .5, 1]];
  // 1. la lueur sous la surface : turquoise, qui grandit et palpite
  const lueurT = new THREE.CanvasTexture(toile(256, 256, (x) => { const g = x.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, "rgba(180,255,245,1)"); g.addColorStop(.35, "rgba(40,220,210,.75)"); g.addColorStop(.7, "rgba(20,120,170,.3)"); g.addColorStop(1, "rgba(0,40,80,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 256); }));
  const lueur = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: lueurT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 })); lueur.rotation.x = -Math.PI / 2; lueur.position.set(X0, YE + .04, Z0); lueur.renderOrder = 4; G.add(lueur);
  const lumE = { intensity: 0 };   /* (pas de vraie lumière ajoutée en pleine scène : tout le décor devrait se recalculer — des halos à la place) */
  // les colonnes de lumière qui montent de l'eau (la magie) : des voiles verticaux, turquoise et or, qui ondulent
  const colT = new THREE.CanvasTexture(toile(64, 256, (x) => { const g = x.createLinearGradient(0, 256, 0, 0); g.addColorStop(0, "rgba(255,255,255,.9)"); g.addColorStop(.35, "rgba(255,255,255,.35)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 256); const h = x.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,1)"); h.addColorStop(.5, "rgba(0,0,0,0)"); h.addColorStop(1, "rgba(0,0,0,1)"); x.globalCompositeOperation = "destination-out"; x.fillStyle = h; x.fillRect(0, 0, 64, 256); }));
  const COLS = []; for (let i = 0; i < (PEU ? 7 : 14); i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: colT, color: i % 3 ? 0x50ffe8 : 0xffd070, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    const a = i / 7 * Math.PI, rr = 2 + (i % 4) * 2.2; m.position.set(X0 + Math.cos(a * 2.3) * rr * 1.6, YE, Z0 + Math.sin(a * 1.7) * 2.2); m.rotation.y = a * 1.3; m.userData.k = i; G.add(m); COLS.push(m); }
  // 2. les bulles qui crèvent la surface ; 3. les cercles d'écume
  const BU = nuage(PEU ? 260 : 600, 6), buP = []; for (let i = 0; i < BU.n; i++) { const a = Math.random() * 6.3, rr = Math.sqrt(Math.random()); buP.push([X0 + Math.cos(a) * rr * 11, Z0 + Math.sin(a) * rr * 3.6, Math.random(), .6 + Math.random() * 1.2, Math.random()]); const k = COUL[i % 5]; BU.col.set(k, i * 3); }
  const ANN = []; for (let i = 0; i < 6; i++) { const a = new THREE.Mesh(new THREE.RingGeometry(.92, 1, 64), new THREE.MeshBasicMaterial({ color: 0xe8fffc, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending })); a.rotation.x = -Math.PI / 2; a.position.set(X0 + (i - 2.5) * 3, YE + .05, Z0 + (i % 2 ? .8 : -.8)); a.renderOrder = 5; G.add(a); ANN.push(a); }
  // 4. la gerbe : des gouttes pailletées lancées en l'air ; 5. l'eau qui ruisselle de la coque ; 6. les paillettes magiques
  const GE = nuage(PEU ? 300 : 700, 5), geV = []; for (let i = 0; i < GE.n; i++) { geV.push([0, 0, 0, 0, 0, 0, -1]); GE.pos[i * 3 + 1] = -999; const k = i % 3 ? [.85, .97, 1] : COUL[i % 5]; GE.col.set(k, i * 3); }
  const RUI = nRuissel(NA, PEU), RU = nuage(PEU ? 160 : 360, 3), ruV = []; for (let i = 0; i < RU.n; i++) { ruV.push([Math.random() * 24 - 12, Math.random() < .5 ? -1 : 1, Math.random(), Math.random()]); RU.col.set([.75, .92, 1], i * 3); }
  const PA = nuage(PEU ? 120 : 260, 6), paP = []; for (let i = 0; i < PA.n; i++) { paP.push([X0 + (Math.random() - .5) * 30, YE + Math.random() * 9, Z0 + (Math.random() - .5) * 9, Math.random() * 6.3, .3 + Math.random()]); PA.col.set(COUL[(i * 7) % 5], i * 3); }
  const ecume = new THREE.Mesh(new THREE.RingGeometry(.9, 1.15, 64), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide })); ecume.rotation.x = -Math.PI / 2; ecume.scale.set(12.6, 2.3, 1); ecume.position.set(X0, YE + .05, Z0); ecume.renderOrder = 5; G.add(ecume);
  // 7. le fanal : un faisceau doré vers l'avant ; 8. le rai de lumière de la trappe
  const fais = new THREE.Mesh(new THREE.ConeGeometry(2.2, 14, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0xffe6a0, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); fais.rotation.z = Math.PI / 2; fais.position.set(-7, 0, 0); U.fanal.add(fais);
  const lumF = { intensity: 0 };
  const rai = new THREE.Mesh(new THREE.CylinderGeometry(.55, .4, 9, 20, 1, true), new THREE.MeshBasicMaterial({ color: 0xffd070, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide })); rai.position.set(1.6, 2.3 + 4.5, 0); NA.add(rai);
  const lumT = { intensity: 0 };
  // 9. la passerelle de laiton, qui se déploie du pont jusqu'au quai
  const pas = new THREE.Group(); pas.position.set(XH, 0, Z0 + .95); G.add(pas); pas.scale.z = .001;
  { const mL = new THREE.MeshStandardMaterial({ color: 0xc8a050, metalness: .85, roughness: .35 }), mB = new THREE.MeshStandardMaterial({ color: 0x4a3626, roughness: .9 }); const lg = 17.9 - (Z0 + .95);
    const pl = new THREE.Mesh(new THREE.BoxGeometry(1.0, .06, 1), mB); pl.position.z = .5; pas.add(pl); for (const sx of [-.5, .5]) { const r = new THREE.Mesh(new THREE.BoxGeometry(.04, .04, 1), mL); r.position.set(sx, .85, .5); pas.add(r); for (let k = 0; k <= 4; k++) { const po = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, .85, 6), mL); po.position.set(sx, .42, k / 4); pas.add(po); } }
    pas.userData.lg = lg; }
  // l'écran noir des fondus
  const voile = document.createElement("div"); voile.style.cssText = "position:absolute;inset:0;background:#000;opacity:0;transition:opacity .9s;pointer-events:none;z-index:40"; (M.ctx.conteneur || document.body).appendChild(voile);
  // l'intérieur : le salon et la mer derrière la baie, loin du quai (les lampes n'éclairent que lui) ; préparé dès le début, derrière le noir
  const OFF = new THREE.Vector3(20000, 0, 20000), IN = new THREE.Group(); IN.position.copy(OFF); IN.visible = false; SC.add(IN); const SA = salonNautilus(PEU), SU = SA.userData; IN.add(SA);
  const MER = merNautilus(PEU); MER.position.set(0, SU.YB2, -SU.LZ); IN.add(MER);
  const LUM = []; for (const x of [-4.8, -1.6, 1.6, 4.8]) { const l = new THREE.PointLight(0xffc888, 6, 9, 1.6); l.position.set(x, 3.6, 0); IN.add(l); LUM.push(l); }
  const lumB = new THREE.PointLight(0x40c0ff, 8, 7, 1.5); lumB.position.set(0, 1.7, -2.2); IN.add(lumB); const lumO = new THREE.PointLight(0xffb050, 5, 5, 1.5); lumO.position.set(5.6, 2.6, 0); IN.add(lumO);
  const hemi = new THREE.HemisphereLight(0xffe0c0, 0x402010, 0); IN.add(hemi);
  const lumC = new THREE.PointLight(0xffd8a0, 0, 6, 1.5); lumC.position.set(0, 2.4, -39.5); IN.add(lumC); const lumCB = new THREE.PointLight(0x60d0ff, 0, 7, 1.5); lumCB.position.set(0, 1.5, -41.4); IN.add(lumCB);   /* (le poste de pilotage) */
  const W2 = (x, y, z) => [OFF.x + x, OFF.y + y, OFF.z + z];   // (du salon au monde)
  const C1 = new THREE.Color(0x3a5a3a), C2 = new THREE.Color(0x1a8ab0), C3 = new THREE.Color(0x082a50), CC = new THREE.Color(), fog0 = SC.fog;
  // les bandes noires du cinéma, le titre ; on prépare tout (les matériaux) derrière un noir, pour qu'il n'y ait pas d'à-coup pendant le film
  const C0 = M.ctx.conteneur || document.body, bande = (h) => { const b = document.createElement("div"); b.style.cssText = `position:absolute;left:0;right:0;${h}:0;height:0;background:#000;transition:height 1.6s ease;z-index:39;pointer-events:none`; C0.appendChild(b); return b; }, B1 = bande("top"), B2 = bande("bottom");
  const titre = document.createElement("div"); titre.style.cssText = "position:absolute;left:0;right:0;top:34%;text-align:center;z-index:41;pointer-events:none;opacity:0;transition:opacity 2.2s ease, letter-spacing 9s ease;font:700 clamp(34px,8vw,92px)/1 Georgia,'Times New Roman',serif;letter-spacing:.12em;color:#f3d27a;text-shadow:0 0 18px rgba(255,200,90,.65),0 0 60px rgba(60,220,210,.45),0 4px 10px #000";
  titre.innerHTML = "NAUTILUS<div style='font:italic 400 clamp(14px,2.6vw,26px)/1.6 Georgia,serif;letter-spacing:.3em;color:#bfeee8;margin-top:12px'>" + (TI ? "vers l'épave du Titanic" : "les merveilles des profondeurs") + "</div>"; C0.appendChild(titre);
  voile.style.transition = "none"; voile.style.opacity = "1"; NA.visible = NE.visible = IN.visible = true; hemi.intensity = .5; try { M.rendu.compile(SC, c); } catch (e) {} NA.visible = NE.visible = IN.visible = false; if (TI) nPrepTitanic(PEU);
  setTimeout(() => { voile.style.transition = "opacity 1.6s"; voile.style.opacity = "0"; B1.style.height = B2.style.height = "11vh"; }, 120);
  nVoixPrime(); const mus = new Audio("sons/nautilus-sortie.mp3"); mus.volume = M.volumeGeneral ?? 1; mus.play().catch(() => {});
  const p0 = p.g.position.clone(), r0 = p.g.rotation.y; let t0 = performance.now(); mus.addEventListener("playing", () => { const d = (performance.now() - t0) / 1000 - mus.currentTime; if (d > 0 && d < 3) t0 += d * 1000; }, { once: true });   /* (l'horloge : le temps réel, recalé une fois sur le début de la musique) */ let tPrec = 0, fini = false; const dits = new Set();
  const dire = (k, t, txt, ms) => { if (t >= k && !dits.has(k)) { dits.add(k); stFilm(txt, ms, "Capitaine Nemo"); nVoix(txt, mus); } };
  const W = new THREE.Vector3(), prow = () => NA.localToWorld(W.set(13.5, 0, 0)).clone(), tete = () => { NE.userData.parts.tete.getWorldPosition(W); return W.clone(); };
  const PL = [   // (les plans : du quai, puis depuis la Seine — le quai et ses lumières en arrière-plan)
    { t: 0, a: [-55.2, -3.5, 22.6], b: [-56.4, -3.8, 21.9], v: [-64, -6, 12], fov: [48, 60] },   // le quai, la nuit, la pancarte, la Seine
    { t: 7, a: [-50, -5.75, 2], b: [-54.5, -5.65, 3.5], v: [-62, -6.2, 12.5], fov: [44, 56] },   // au ras de l'eau, depuis la Seine : elle s'allume
    { t: 14, a: [-44, 3.2, -6], b: [-51, 1.6, -3], v: [-62, -6.3, 13], fov: [46, 58] },   // la grue : le cercle d'écume, vu d'en haut
    { t: 21, a: [-71, -6.12, 5.5], b: [-67.5, -6.05, 7], v: [-60, -6.1, 13], fov: [42, 54] },   // tout au ras : la lumière grandit sous la surface
    { t: 26, a: [-42.5, -5.9, 6.5], b: [-44, -5.5, 7.5], v: () => { const q = prow(); return [q.x, Math.max(YE + .6, q.y), q.z]; }, fov: [44, 56], sh: 1 },   // contre-plongée : l'éperon crève l'eau
    { t: 31, a: [-80, -4.9, 4.5], b: [-50, -4.6, 5.5], v: () => [c.position.x + 6, NA.position.y + 1.2, Z0], fov: [44, 56] },   // travelling le long de la coque qui ruisselle
    { t: 38, a: [-67, -5.55, 9.4], b: [-60.5, -5.35, 9.7], v: () => [c.position.x + 3, -6.0, 13], fov: [40, 50] },   // les hublots s'allument, de près
    { t: 44, a: [-41, -4.7, 1.5], b: [-45, -4.2, 2.5], v: [-61, -5.0, 13], fov: [46, 58] },   // le grand plan : le Nautilus, le quai, Paris — le titre
    { t: 48.5, a: [-57.3, -3.0, 10.3], b: [-58.2, -3.25, 11.1], v: () => [XH, NA.position.y + 2.6, Z0], fov: [44, 56] },   // la trappe s'ouvre, le rai de lumière
    { t: 53, a: [-59.1, -3.62, 16.5], b: [-59.4, -3.68, 16.1], v: tete, fov: [34, 44] },   // Nemo, de face
    { t: 58.5, a: [XH - .55, -2.55, Z0 - 1.3], b: [XH - .45, -2.6, Z0 - 1.05], v: [-59.2, -3.6, 20.3], fov: [44, 54] },   // par-dessus son épaule : nous, sur le quai
    { t: 64, a: [-59.6, -3.72, 15.7], b: [-59.85, -3.76, 15.3], v: tete, fov: [30, 40] },   // Nemo, plus près
    { t: 70, a: [-51, -3.3, 3.5], b: [-55, -3.0, 5], v: () => [XH, -4.6, 15.5], fov: [44, 56] },
    { t: 76.2, a: [-57.6, -3.1, 11.2], b: [-57.9, -3.2, 11.5], v: () => [XH, NA.position.y + 2.1, Z0], fov: [40, 50] }], FIN = TI ? 168 : 177;   // la trappe : on y descend comme dans un ascenseur   // depuis la Seine : la passerelle, on monte à bord   // la passerelle ; on monte à bord
  let H1 = null; const fin = () => { if (fini) return; fini = true; try { window.__nautCfgInt = nCptLum(SC); window.__nautFogLin = !!(SC.fog && SC.fog.isFog); } catch (e) {} { const v0 = mus.volume, ta = performance.now(); const fo = () => { const k = (performance.now() - ta) / 2400; if (k >= 1) { try { mus.pause(); } catch (e) {} return; } mus.volume = v0 * (1 - k); requestAnimationFrame(fo); }; fo(); } voile.style.opacity = "1";   /* (10.397 : la musique s'éteint en fondu, la suivante entre par-dessus) */
    setTimeout(() => { if (PIL) { SC.remove(PIL); PIL = null; } p.g.visible = true; nCielRend(SC); if (H1) { H1.forEach(ob => { ob.visible = true; }); H1 = null; } B1.remove(); B2.remove(); titre.remove(); SC.remove(IN); SC.fog = fog0; SC.remove(G); G.traverse(q => { if (q.geometry) q.geometry.dispose(); }); finCine(); p.g.position.copy(p0); p.g.rotation.y = r0; p.g.visible = true; placerCamera(true); L.cineNaut = false; voile.style.opacity = "0"; setTimeout(() => voile.remove(), 1000); try { if (TI) fondsTitanic(L, o); else fondsNautilus(L, o); } catch (e) { console.warn("nautilus fonds", e); } }, 950); };   /* (10.388 : la suite — on pilote le Nautilus) */
  /* (10.387) l'intérieur, sur la suite de la musique : 80 s on descend l'échelle sous la trappe ; 86 s le salon se découvre, Nemo nous précède ; 98 s il nous accueille devant la baie ;
     108 s « Plongée ! » — l'eau de la Seine monte sur la vitre, les bulles ; 122 s le bleu, les rais de lumière, les premiers poissons ; 134 s les premières méduses ;
     144 s la musique éclate : la nuée de méduses, nous deux en ombres devant la baie ; 160 s « Prenez la barre » ; 172 s la barre, et l'on plonge vers la suite */
  const CZ = -40, CAB = cabineNautilus(), CU = CAB.userData; CAB.position.z = CZ; CAB.visible = false; IN.add(CAB); let entre = false, cab = false, caleR = false, PIL = null; const dits2 = new Set(), dire2 = (k, t, txt, ms, nom) => { if (t >= k && !dits2.has(k)) { dits2.add(k); stFilm(txt, ms, nom || "Capitaine Nemo"); if (!nom) nVoix(txt, mus); } };
  const PL2 = [
    { t: 79.6, a: [-6.3, 4.4, .05], b: [-6.3, 1.75, .05], v: [-2, 1.2, -.3], fov: [56, 66] },   // on descend l'échelle
    { t: 86, a: [-5.6, 1.62, .4], b: [1.2, 1.7, .7], v: [6.5, 1.9, -.2], fov: [52, 62] },   // le salon se découvre : la voûte, la bibliothèque, l'orgue au fond
    { t: 98, a: [1.6, 1.6, 1.4], b: [1.2, 1.62, 1.1], v: () => tete(), fov: [42, 52] },   // Nemo devant la baie
    { t: 108, a: [.6, 1.6, -.9], b: [.3, 1.62, -1.6], v: [0, 1.65, -3.5], fov: [48, 58], sh: 1 },   // la plongée : l'eau monte sur la vitre
    { t: 122, a: [0, 1.66, -1.2], b: [0, 1.66, -2.2], v: [0, 1.66, -6], fov: [50, 60] },   // le bleu, les rais, les poissons : on s'approche de la baie
    { t: 134, a: [-.35, 1.7, -2.35], b: [.35, 1.62, -2.45], v: [0, 1.7, -8], fov: [44, 54] },   // tout contre la vitre : les premières méduses
    { t: 144, a: [.2, 1.5, 2.2], b: [0, 1.75, 2.9], v: [0, 1.6, -3], fov: [54, 64] },   // le grand plan : nous deux en ombres devant la nuée de méduses
    { t: 155, a: [-2.2, 1.4, -1.6], b: [-1.6, 1.55, -1.9], v: () => tete(), fov: [40, 50] },   // Nemo se tourne vers nous
    { t: 157.4, a: [-2.6, 1.7, 1.7], b: [-.8, 1.7, 1.9], v: [6.8, 1.3, -2.1], fov: [50, 60] },   // on le suit vers l'avant du navire : la porte du poste de pilotage
    { t: 158.9, a: [1.6, 1.7, 1.3], b: [2.6, 1.68, .8], v: [7.3, 1.2, -2.1], fov: [48, 58] },   // (10.389) Nemo ouvre la porte ; on passe derrière lui, dans la lumière de la coursive
    // (10.388) le poste de pilotage : on s'y assoit, côte à côte, devant la grande vitre
    { t: 160.95, a: [0, 1.95, CZ + 1.3], b: [0, 1.8, CZ + 1.0], v: [0, 1.35, CZ - 7], fov: [52, 62] },   // de derrière les fauteuils : la vitre, la mer
    { t: 163.5, a: [-2.0, 1.35, CZ - .95], b: [-1.9, 1.38, CZ - .7], v: () => tete(), fov: [40, 50] },   // Nemo, assis, de profil
    { t: 167, a: [.78, 1.34, CZ + .26], b: [.76, 1.32, CZ + .18], v: [.3, .98, CZ - .95], fov: [58, 64] },   // (10.394) à nos yeux : seulement nos mains qui se posent sur la roue, et Nemo à côté
    { t: 170.5, a: [0, 1.45, CZ + .9], b: [0, 1.38, CZ - .6], v: [0, 1.4, CZ - 12], fov: [54, 64] }];   // on avance vers la vitre… la mer nous appelle
  let RB = null; const RBP = [-3.3, 1.12, -1.15, .7];   /* (10.407 : le robot, sur son socle, dans le salon) */
  const rbV = (dy = 0) => W2(RBP[0], RBP[1] + .15 + dy, RBP[2]);
  const PL2T = PL2.filter(P => P.t < 144).concat([
    { t: 144, a: [.2, 1.5, 2.2], b: [0, 1.75, 2.9], v: [0, 1.6, -3], fov: [54, 64] },   // nous deux, devant la nuée de méduses
    { t: 146.5, a: [-.2, 1.75, .6], b: [-1.2, 1.6, .5], v: () => rbV(), fov: [40, 50] },   // Nemo se tourne : le robot sur son socle
    { t: 153.4, a: [-2.15, 1.25, -.05], b: [-2.6, 1.2, -.3], v: () => rbV(-.05), fov: [36, 44] },   // de près : le laiton, l'œil de verre, les hélices qui tournent
    { t: 158.5, a: [-3.3 + 1.6 * Math.sin(1.9), 1.4, -1.15 + 1.6 * Math.cos(1.9)], b: [-3.3 + 1.7 * Math.sin(2.9), 1.5, -1.15 + 1.7 * Math.cos(2.9)], v: () => rbV(), fov: [40, 50] },   // on en fait le tour
    { t: 162.5, a: [1.4, 1.62, .4], b: [1.0, 1.62, .2], v: () => tete(), fov: [40, 50] }]);   // Nemo : « C'est vous qui le piloterez »
  const salon = (t, dt, now) => { const t9 = t; if (TI) t = Math.min(t, 154.6);
    if (!entre && TI) { RB = nRobot(); RB.position.set(RBP[0], RBP[1], RBP[2]); RB.rotation.y = RBP[3]; IN.add(RB); RB.userData.lampes(1); const so = new THREE.Mesh(new THREE.CylinderGeometry(.5, .62, RBP[1] - .55, 28), new THREE.MeshStandardMaterial({ color: 0x5a3418, metalness: .3, roughness: .5 })); so.position.set(RBP[0], (RBP[1] - .55) / 2, RBP[2]); IN.add(so); const cs = new THREE.Mesh(new THREE.TorusGeometry(.56, .04, 8, 32), new THREE.MeshStandardMaterial({ color: 0xe8c060, metalness: .95, roughness: .25 })); cs.rotation.x = Math.PI / 2; cs.position.set(RBP[0], RBP[1] - .55, RBP[2]); IN.add(cs); const lr = new THREE.PointLight(0xffd8a0, 4, 4, 1.6); lr.position.set(RBP[0] + .4, RBP[1] + 1.4, RBP[2] + .6); IN.add(lr); }
    if (!entre) { entre = true; SU.BARRE.visible = false; IN.visible = true; G.visible = false; SC.fog = null; hemi.intensity = .5; p.g.visible = true; IN.add(NE); NE.visible = true; NE.position.set(-5.2, 0, -.4); voile.style.opacity = "0"; }
    // la mer, selon la profondeur
    const k1 = sm(108, 124, t), k2 = sm(130, 146, t); CC.copy(C1).lerp(C2, k1).lerp(C3, k2);
    MER.userData.anime(t, dt, { couleur: CC, rais: t < 108 ? .2 : .2 + .8 * k1 * (1 - k2 * .7), bulles: t < 108 ? .2 : 1 - k2 * .6, meduses: sm(134, 150, t), poissons: sm(120, 132, t) * (1 - sm(150, 160, t) * .4), monte: t < 108 ? 1 : 1 + 6 * (1 - sm(112, 124, t)), plancton: sm(128, 146, t) });
    lumB.color.copy(CC).lerp(new THREE.Color(0x60e0ff), .5); lumB.intensity = 6 + 6 * sm(140, 150, t);
    LUM.forEach((l, i) => { l.intensity = t > 108 && t < 112 ? (Math.sin(now / 40 + i * 2) > 0 ? 6 : 1) : t > 144 ? 3.5 : 6; });   // (les lampes vacillent quand on plonge ; plus douces devant les méduses)
    // Nemo : il nous précède jusqu'à la baie, s'y retourne, puis va vers la barre
    const NP = [[79.6, -5.2, -.4], [86, -5.2, -.4], [96, -.6, -1.7], [155.3, -.6, -1.7], [158.4, SU.LX - .75, -2.0], [158.8, SU.LX - .75, -2.0], [160, SU.LX + 1.2, -2.1]]; let j = 0; while (j < NP.length - 2 && t >= NP[j + 1][0]) j++; const A0 = NP[j], A1 = NP[j + 1], u = Math.min(1, Math.max(0, (t - A0[0]) / (A1[0] - A0[0])));
    const nx = A0[1] + (A1[1] - A0[1]) * u, nz = A0[2] + (A1[2] - A0[2]) * u, bouge = u > 0 && u < 1 && (A1[1] !== A0[1] || A1[2] !== A0[2]); NE.position.set(nx, 0, nz);
    if (bouge) { NE.rotation.y = Math.atan2(A1[1] - A0[1], A1[2] - A0[2]); NE.userData.poser("marche", now); } else { NE.userData.poser("debout", now); NE.rotation.y = t > 98 && t < 108 ? .9 : t >= 108 && t < 155 ? Math.PI : t >= 155 && t < 163 ? .6 : NE.rotation.y; }
    
    // nous : on descend l'échelle, on suit Nemo jusqu'à la baie, puis jusqu'à la barre
    const MP = [[79.6, -6.3, .1, 3.6], [85, -6.3, .1, 0], [88, -5.4, .3, 0], [99, 1.0, -1.0, 0], [156, 1.0, -1.0, 0], [159.2, SU.LX - 1.3, -1.9, 0], [160.6, SU.LX + .9, -2.1, 0]]; let jm = 0; while (jm < MP.length - 2 && t >= MP[jm + 1][0]) jm++; const B0 = MP[jm], B1 = MP[jm + 1], w = Math.min(1, Math.max(0, (t - B0[0]) / (B1[0] - B0[0])));
    const px = B0[1] + (B1[1] - B0[1]) * w, pz = B0[2] + (B1[2] - B0[2]) * w, py = B0[3] + (B1[3] - B0[3]) * w; p.g.position.set(OFF.x + px, OFF.y + py, OFF.z + pz);
    if (w > 0 && w < 1 && (B1[1] !== B0[1] || B1[2] !== B0[2])) { p.g.rotation.y = Math.atan2(B1[1] - B0[1], B1[2] - B0[2]); p.g.userData.poser && p.g.userData.poser("marche", now); } else { p.g.userData.poser && p.g.userData.poser("debout", now); if (t > 99 && t < 156) p.g.rotation.y = Math.PI; }
    SU.IRIS(sm(98.4, 103, t) * (1 - sm(155.5, 157.5, t)));   /* (10.394 : la rosace de fer s'ouvre sur la mer, et se referme avant qu'on quitte le salon) */ { const op = sm(158.0, 158.8, t); SU.PORTE.rotation.y = -1.65 * op; SU.LUMP.material.opacity = op * .15; if (t > 157.9 && t < 158.9) { const Pn = NE.userData.parts; Pn.bras[1].e.rotation.x = -1.2; } }   // (Nemo ouvre la porte)
    // (10.388) le poste de pilotage : la mer passe derrière la grande vitre ; on s'assoit, Nemo à gauche (le télégraphe), nous à droite (la roue)
    if (!TI && t >= 160.95) { if (!cab) { cab = true; CAB.visible = true; SA.visible = false; MER.position.set(0, CU.YC + .15, CZ + CU.ZW); for (const l of LUM) l.intensity = 0; lumO.intensity = 0; }
      const assoir = (o, S) => { const hip = o.userData.parts ? o.userData.parts.bassin.position.y : .85; o.position.set(OFF.x + S.x, OFF.y + .5 - hip, OFF.z + CZ + S.z - .04); o.rotation.y = Math.PI; o.userData.poser && o.userData.poser("assis", now); };
      NE.position.set(CU.SIEGES[0].x, .5 - NE.userData.parts.bassin.position.y, CZ + CU.SIEGES[0].z - .04); NE.rotation.y = Math.PI; NE.userData.poser("assis", now); if (!PIL) { const I = p.info || {}; PIL = personne3D({ taille: 1.7, peau: I.peau || "#e8c09c", ch: "#3a2416", coif: "court", haut: I.couleur || "#2a4a8a", bas: I.bas || "#2a3346", chaussures: I.pieds || "#1a1410", pantalon: true }); PIL.traverse(m => { if (m.isMesh) m.visible = false; }); PIL.userData.parts.bras.forEach(b => b.e.traverse(m => { if (m.isMesh) m.visible = true; }));   /* (seulement nos bras : on ne voit pas ce double) */ SC.add(PIL);
        }
      p.g.visible = false; assoir(PIL, CU.SIEGES[1]); PIL.visible = t >= 166.95 && t < 170.5;
      // (Nemo et nous : les deux mains posées sur sa roue ; la roue est calée une fois pour toutes sous les mains, et les mains la suivent quand elle tourne)
      const vir = t > 166 ? Math.sin((t - 166) * 1.1) * .22 : 0;
      [NE, PIL].forEach((o, k) => { const Pq = o.userData.parts; if (!Pq) return; const po = k && caleR ? sm(167.3, 168.3, t) : 1; Pq.bras.forEach((b, i) => { const sg = i ? 1 : -1; b.e.rotation.set((-1.2 + sg * vir * .25) * po - .25 * (1 - po), 0, sg * .32 * po + sg * .1 * (1 - po)); if (b.c) b.c.rotation.set(-.45 * po - .9 * (1 - po), 0, 0); }); });   /* (nos mains viennent se poser sur la roue) */
      if (!caleR) { caleR = true; CAB.updateMatrixWorld(true); [NE, PIL].forEach((o, k) => { const Pq = o.userData.parts; if (!Pq) return; o.updateMatrixWorld(true);
        const hs = Pq.bras.map(b => { const c = b.c || b.e, m = c.children[c.children.length - 1]; return CAB.worldToLocal(m.getWorldPosition(new THREE.Vector3())); });
        const R = CU.ROUES[k], mid = hs[0].clone().add(hs[1]).multiplyScalar(.5), d = hs[0].distanceTo(hs[1]); R.RO.position.copy(mid); R.RO.rotation.set(-.35, 0, 0); R.ROUE.scale.setScalar(Math.max(.6, Math.min(1.6, d / 2 / .26)));
        R.col.scale.y = Math.max(.2, (mid.y - .9) / Math.cos(.35)); R.col.position.y = -R.col.scale.y / 2; }); }
      for (const R of CU.ROUES) R.ROUE.rotation.z = vir; CU.pTE.rotation.z = -1.1 * sm(168, 169, t) + .3; CU.AIG.forEach((a, k) => { a.rotation.y = -1.8 + 2.4 * sm(165 + k * .4, 171 + k * .3, t) + Math.sin(now / 300 + k) * .04; }); CU.LEV.forEach((l, k) => { l.rotation.x = -.3 + .7 * sm(168 + k * .3, 169 + k * .3, t); });
      lumC.intensity = 3; lumCB.intensity = 5 + 4 * sm(170, 174, t); lumCB.color.copy(CC).lerp(new THREE.Color(0x80e8ff), .6); }
    if (!TI && t > 159.95 && t < 160.95) voile.style.opacity = "1"; else if (t >= 160.95 && t < 174 && voile.style.opacity === "1") voile.style.opacity = "0";
    // les paroles (à nous : ni le roman, ni le film — des mots pour ce voyage)
    t = t9; if (TI && RB) { RB.userData.HEL.forEach((h, k) => { h.rotation.z = t * (k % 2 ? 9 : -9) * sm(150, 152, t); }); RB.position.y = RBP[1] + .03 * Math.sin(t * 1.4); if (t > 146) { NE.userData.poser("debout", now); NE.rotation.y = Math.atan2(RBP[0] - NE.position.x, RBP[2] - NE.position.z); if (t > 147.5 && t < 152) NE.userData.parts.bras[0].e.rotation.x = -1.1; }
      if (t > 146) { p.g.rotation.y = Math.atan2(RBP[0] - (p.g.position.x - OFF.x), RBP[2] - (p.g.position.z - OFF.z)); } }
    dire2(99.5, t, "Bienvenue à bord du Nautilus. Ici, sous la mer, nous sommes libres.", 5200);
    dire2(105, t, "Accrochez-vous… Plongée !", 3200);
    if (TI) { dire2(123, t, "Plus de mille cinq cents âmes ont péri cette nuit-là. Nous irons là-bas avec respect.", 5800); dire2(146.5, t, "À cette profondeur, aucun scaphandre ne résiste : l'eau vous écraserait. C'est pourquoi j'ai construit ceci.", 7500);
      dire2(154.1, t, "Mon robot d'exploration. Une coque de laiton, deux projecteurs, des hélices… et un œil de verre qui verra tout pour nous.", 8500); dire2(162.7, t, "C'est vous qui le piloterez. Doucement : l'épave est fragile.", 4100); }
    else { dire2(123, t, "Les profondeurs de la Seine cachent bien des choses… bien plus que les Parisiens ne l’imaginent.", 5000);
    dire2(146.5, t, "Regardez. Peu d'hommes ont vu ce que vous voyez en ce moment.", 5600);
    dire2(156, t, "La créature se cache au-delà de l'Atlantide. Venez… au poste de pilotage !", 4200);
    dire2(162, t, "Asseyez-vous. Prenez les commandes : le Nautilus vous obéira.", 5200);
    dire2(168, t, "En avant… toute !", 3200); }
    if (TI && t > 166.2) { voile.style.background = "#000"; voile.style.opacity = "1"; }
    if (!TI && t > 174) { voile.style.background = "radial-gradient(circle, #bff4ff, #0a6aa0)"; voile.style.opacity = "1"; }
    // la caméra
    const PLc = TI ? PL2T : PL2; let i = 0; while (i < PLc.length - 1 && t >= PLc[i + 1].t) i++; const P = PLc[i], tb = i < PLc.length - 1 ? PLc[i + 1].t : FIN, uu = Math.min(1, Math.max(0, (t - P.t) / (tb - P.t))), e = uu * uu * (3 - 2 * uu);
    const v = typeof P.v === "function" ? P.v() : W2(...P.v), vv = Array.isArray(v) ? v : [v.x, v.y, v.z], sh = P.sh ? .025 : 0;
    const roulis = t > 108 && t < 122 ? Math.sin(t * 1.3) * .04 * (1 - sm(116, 122, t)) : 0;
    c.position.set(...W2(P.a[0] + (P.b[0] - P.a[0]) * e + Math.sin(now / 90) * sh, P.a[1] + (P.b[1] - P.a[1]) * e + Math.sin(now / 70) * sh, P.a[2] + (P.b[2] - P.a[2]) * e)); c.up.set(Math.sin(roulis), Math.cos(roulis), 0); c.lookAt(vv[0], vv[1], vv[2]); c.up.set(0, 1, 0); M.cine.fov = P.fov; };
  M.passerBtn = boutonPasser(fin);
  M.cine = { gel: true, fov: [48, 60], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, t = window.__nautForceT != null ? window.__nautForceT : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now;
      window.__nautT = t; if (t > FIN || (window.__nautForceT == null && tr > FIN + 30) || !M || M.L !== L) { fin(); return; }
      if (t >= 79.6) { if (!H1) H1 = SC.children.filter(ob => ob !== IN && ob !== p.g && ob.visible && !ob.isLight); for (const ob of H1) ob.visible = false; nCielMer(SC); salon(t, dt, now); return; }   // (dans le Nautilus, Paris s'éteint : par le hublot, on voyait les nuages se refléter dans l'eau)
      // l'eau : la lueur, les bulles, les cercles d'écume
      const ve = sm(6, 20, t) * (1 - sm(44, 52, t)), pul = .8 + .2 * Math.sin(t * 5); lueur.material.opacity = ve * pul; lueur.scale.set(6 + 22 * sm(6, 26, t), 4 + 9 * sm(6, 26, t), 1); lumE.intensity = ve * 40 * pul; lueur.material.color.setHSL(.47 - .05 * Math.sin(t * .7), 1, .6);
      COLS.forEach(m => { const k = m.userData.k, h = (3 + (k % 3) * 2.5) * sm(9, 24, t), on = sm(9 + k * .4, 18 + k * .4, t) * (1 - sm(40, 47, t)); m.scale.set(.5 + (k % 2) * .5, Math.max(.01, h), 1); m.position.y = YE + h / 2; m.material.opacity = on * (.35 + .25 * Math.sin(t * 2.2 + k)); m.rotation.y += dt * .15; });
      for (let i = 0; i < BU.n; i++) { const b = buP[i]; b[2] += dt * b[3]; if (b[2] > 1) { b[2] = 0; b[4] = Math.random(); } const on = b[4] < sm(7, 22, t) * (1 - sm(46, 56, t)); BU.pos[i * 3] = b[0]; BU.pos[i * 3 + 1] = on ? YE + .02 + Math.sin(b[2] * Math.PI) * (.25 + .5 * sm(14, 26, t)) : -999; BU.pos[i * 3 + 2] = b[1]; }
      BU.geo.attributes.position.needsUpdate = true;
      ANN.forEach((a, i) => { const ph = ((t * .45 + i / 6) % 1), on = sm(13, 18, t) * (1 - sm(40, 46, t)); a.scale.setScalar(1 + ph * 11); a.material.opacity = on * (1 - ph) * .7; });
      // le Nautilus : il monte, l'éperon d'abord, puis se pose et tangue doucement
      NA.visible = t > 22; const m1 = sm(24.5, 30.5, t), m2 = sm(30.5, 40, t), pi = .42 * m1 * (1 - m2); NA.position.y = YE - 11 + 7.6 * m1 + (YF - YE + 3.4) * m2 + (t > 40 ? Math.sin((t - 40) * 1.3) * .08 * Math.exp(-(t - 40) * .15) + Math.sin(t * .9) * .03 : 0); NA.rotation.z = pi + (t > 40 ? Math.sin(t * .7) * .008 : 0); NA.position.x = X0 - 3 * (1 - m2); U.anime(t);
      U.vitre.emissiveIntensity = 1.4 * sm(38, 43, t) * (t < 43 ? (Math.sin(t * 40) > -.3 ? 1 : .3) : 1); lumF.intensity = 16 * sm(44, 46, t); fais.material.opacity = .14 * sm(44, 47, t);
      ecume.material.opacity = sm(30, 36, t) * (.35 + .15 * Math.sin(t * 3)) * (1 - sm(60, 75, t) * .6);
      // la gerbe : tant que la coque crève la surface
      const jet = t > 25.5 && t < 40 ? (t < 34 ? 1 : .4) : 0;
      for (let i = 0; i < GE.n; i++) { const v = geV[i]; if (v[6] < 0) { if (jet && Math.random() < jet * dt * 3) { const x = t < 31 ? NA.localToWorld(W.set(6 + Math.random() * 8, 0, 0)).x : X0 + (Math.random() - .5) * 24; v[0] = x; v[1] = YE + .1; v[2] = Z0 + (Math.random() < .5 ? -1 : 1) * (1.6 + Math.random()); v[3] = (Math.random() - .5) * 2; v[4] = 3 + Math.random() * 6; v[5] = (v[2] - Z0) * (.6 + Math.random()); v[6] = 0; } else { GE.pos[i * 3 + 1] = -999; continue; } }
        v[4] -= 9.8 * dt; v[0] += v[3] * dt; v[1] += v[4] * dt; v[2] += v[5] * dt; v[6] += dt; if (v[1] < YE) v[6] = -1; GE.pos[i * 3] = v[0]; GE.pos[i * 3 + 1] = v[1]; GE.pos[i * 3 + 2] = v[2]; }
      GE.geo.attributes.position.needsUpdate = true;
      // l'eau qui ruisselle de la coque
      const ru = sm(33, 36, t) * (1 - sm(52, 60, t)); for (let i = 0; i < RU.n; i++) { const r = ruV[i]; r[2] += dt * (1.2 + r[3]); if (r[2] > 1) { r[2] = 0; r[0] = Math.random() * 24 - 12; } const on = r[3] < ru; const y0 = NA.position.y + 2.2, y = y0 - r[2] * (y0 - YE); RU.pos[i * 3] = X0 + r[0]; RU.pos[i * 3 + 1] = on ? y : -999; RU.pos[i * 3 + 2] = Z0 + r[1] * (2.0 + r[2] * .5); }
      RU.geo.attributes.position.needsUpdate = true; RUI.maj(dt, sm(31, 34, t) * (1 - sm(56, 64, t)), YE - NA.position.y);
      // les paillettes magiques, qui scintillent
      const pa = sm(20, 30, t); for (let i = 0; i < PA.n; i++) { const q = paP[i], sc = Math.max(0, Math.sin(t * 3 * q[4] + q[3])); PA.pos[i * 3] = q[0] + Math.sin(t * .3 + q[3]) * .5; PA.pos[i * 3 + 1] = i / PA.n < pa ? q[1] + Math.sin(t * .4 + q[3]) * .4 : -999; PA.pos[i * 3 + 2] = q[2]; const k = COUL[(i * 7) % 5]; PA.geo.attributes.color.setXYZ(i, k[0] * sc, k[1] * sc, k[2] * sc); }
      PA.geo.attributes.position.needsUpdate = true; PA.geo.attributes.color.needsUpdate = true;
      // la trappe, le rai de lumière, Nemo qui monte
      U.ouvrir(sm(48.5, 50.5, t)); U.trou.material.emissiveIntensity = 1.4 * sm(48.5, 50, t); rai.material.opacity = .32 * sm(48.5, 50, t) * (1 - sm(51.5, 53, t) * .85); lumT.intensity = 10 * sm(48.5, 50, t);
      { const de = NA.position.y + 2.33, mt = sm(50, 52.5, t); NE.visible = t > 50; NE.position.set(XH, de - 1.9 * (1 - mt), Z0 + .1); NE.rotation.y = 0; NE.userData.poser && NE.userData.poser("debout", now); const Pb = NE.userData.parts; if (t > 53 && t < 58) Pb.bras[0].e.rotation.x = -1.2 - Math.sin(t * 2) * .1; if (t > 64 && t < 70) { Pb.bras[0].e.rotation.x = -1.9; Pb.bras[0].e.rotation.z = -.4; } }   // (il nous fait signe, puis montre la trappe)
      if (TI) { dire(53.2, t, "Le Titanic. Le plus grand paquebot de son temps, que l'on disait insubmersible.", 6000); dire(59.4, t, "Dans la nuit du 14 au 15 avril 1912, il a heurté un iceberg. En moins de trois heures, il a sombré dans l'Atlantique Nord.", 9600); dire(69.2, t, "Il repose à près de quatre mille mètres de fond. Descendons.", 4300); }   /* (10.407) */
      else { dire(53.2, t, "Ne craignez rien. Je suis le capitaine Nemo… et voici le Nautilus.", 5000);
      dire(58.6, t, "Une créature s'est éveillée dans les profondeurs. Si elle remonte la Seine, Paris est perdu.", 5200);
      dire(64.5, t, "J'ai besoin de vous. Vite, montez à bord !", 5000); }
      // la passerelle, puis on monte à bord
      const ps = sm(69, 71.5, t); pas.scale.z = Math.max(.001, ps * pas.userData.lg); pas.position.y = NA.position.y + 2.33; pas.rotation.x = Math.atan2(pas.position.y - YB, pas.userData.lg) * ps;   /* (10.388 : en pente, posée sur le quai) */
      if (t > 71.5) { const w = sm(71.5, 76.8, t), A = [-59.2, YB, 20.3], B = [XH, YB, 17.9], C = [XH, pas.position.y, Z0 + .95], D2 = [XH, pas.position.y, Z0 + .1]; let q;
        if (w < .3) { const u = w / .3; q = A.map((a, k) => a + (B[k] - a) * u); } else if (w < .8) { const u = (w - .3) / .5; q = B.map((a, k) => a + (C[k] - a) * u); q[1] += .045; } else { const u = (w - .8) / .2; q = C.map((a, k) => a + (D2[k] - a) * u); q[1] += .045 * (1 - u); }   /* (les pieds sur les planches, pas dedans) */
        const dx = q[0] - p.g.position.x, dz = q[2] - p.g.position.z; if (Math.hypot(dx, dz) > .002) p.g.rotation.y = Math.atan2(dx, dz); p.g.position.set(q[0], q[1], q[2]); if (p.g.userData.poser) p.g.userData.poser("marche", now);
        if (w > .99) { const el = sm(77, 78.4, t); p.g.position.y = D2[1] - 1.95 * el; p.g.rotation.y = Math.PI * .15; if (p.g.userData.poser) p.g.userData.poser("debout", now); p.g.visible = el < .995; }   /* (10.394 : on descend dans la trappe comme dans un ascenseur, debout, lentement) */ NE.visible = t < 72.5 ? true : t < 74 ? (NE.position.y -= 0, true) : false; }
      if (t > 78.5) voile.style.opacity = "1";
      if (t > 44.5 && t < 51 && titre.style.opacity !== "1") { titre.style.opacity = "1"; titre.style.letterSpacing = ".32em"; } else if (t >= 51 && titre.style.opacity === "1") titre.style.opacity = "0";
      // la caméra
      let i = 0; while (i < PL.length - 1 && t >= PL[i + 1].t) i++; const P = PL[i], tb = i < PL.length - 1 ? PL[i + 1].t : FIN, u = Math.min(1, Math.max(0, (t - P.t) / (tb - P.t))), e = u * u * (3 - 2 * u);
      const v = typeof P.v === "function" ? P.v() : P.v, vv = Array.isArray(v) ? v : [v.x, v.y, v.z], sh = P.sh ? .03 : 0;
      c.position.set(P.a[0] + (P.b[0] - P.a[0]) * e + Math.sin(now / 90) * sh, P.a[1] + (P.b[1] - P.a[1]) * e + Math.sin(now / 70) * sh, P.a[2] + (P.b[2] - P.a[2]) * e); c.lookAt(vv[0], vv[1], vv[2]); M.cine.fov = P.fov; } };
}

/* (10.388) un vrai poisson : le corps en fuseau aplati, le dos sombre et le ventre clair, l'œil noir, les nageoires (dorsale, anale, pectorales) ;
   la queue fourchue à part (elle bat). La tête vers +x ; longueur ≈ 3 (de -1.5 à 1). */
/* (10.390) les poissons des récifs, d'après de vraies espèces : le chirurgien jaune, le poisson-papillon cuivré, le poisson-clown, le chirurgien bleu, l'anthias.
   Chacun est peint de profil (corps, nageoires, bandes, œil) ; un corps en relief porte la peinture, une fine membrane porte les nageoires, la queue bat à part. */
let nESP = null;
function nEspeces() { if (nESP) return nESP;
  const W = 512, H = 256, sx = W / 2.6, sy = H / 1.5;
  const lisse = (c, P) => { const n = P.length; c.beginPath(); c.moveTo(P[0][0], P[0][1]); for (let i = 0; i < n; i++) { const p0 = P[(i - 1 + n) % n], p1 = P[i], p2 = P[(i + 1) % n], p3 = P[(i + 2) % n]; c.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]); } c.closePath(); };
  const remplir = (c, P, f, bord, lw = .025) => { lisse(c, P); c.fillStyle = f; c.fill(); if (bord) { c.strokeStyle = bord; c.lineWidth = lw; c.stroke(); } };
  const rayons = (c, P, bx, by, col, n = 26) => { c.save(); lisse(c, P); c.clip(); c.strokeStyle = col; c.lineWidth = .008; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; c.beginPath(); c.moveTo(bx, by); c.lineTo(bx + Math.cos(a) * 2, by + Math.sin(a) * 2); c.stroke(); } c.restore(); };
  const dansCorps = (c, Ps, f) => { for (const P of Ps) { c.save(); lisse(c, P); c.clip(); f(); c.restore(); } };
  const oeil = (c, x, y, r, iris) => { c.fillStyle = iris; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.fillStyle = "#050505"; c.beginPath(); c.arc(x + r * .08, y, r * .58, 0, 7); c.fill(); c.fillStyle = "rgba(255,255,255,.9)"; c.beginPath(); c.arc(x + r * .3, y + r * .3, r * .2, 0, 7); c.fill(); };
  const grad = (c, x, y, r, a, b) => { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, a); g.addColorStop(1, b); return g; };
  const peint = (f) => { const t = new THREE.CanvasTexture(toile(W, H, (c) => { c.setTransform(sx, 0, 0, -sy, 1.6 * sx, H / 2); c.lineJoin = c.lineCap = "round"; f(c); })); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const E = [
    { // le chirurgien jaune : un disque jaune vif, le museau pointu, la petite épine blanche près de la queue
      b: [.9, .44, .15, .02], f: (c) => {
        const DO = [[.55, .33], [.3, .62], [-.1, .73], [-.5, .62], [-.82, .24], [-.7, .2], [-.3, .42], [.2, .47]], AN = [[.2, -.46], [-.1, -.7], [-.5, -.63], [-.82, -.24], [-.7, -.2], [-.3, -.42]];
        const QU = [[-.88, .06], [-1.2, .3], [-1.5, .52], [-1.4, .22], [-1.36, 0], [-1.4, -.22], [-1.5, -.52], [-1.2, -.3], [-.88, -.06]], CO = [[1.0, -.06], [.86, .14], [.55, .37], [.1, .5], [-.4, .42], [-.8, .16], [-.93, .07], [-.93, -.07], [-.8, -.16], [-.4, -.42], [.1, -.5], [.55, -.4], [.86, -.22]];
        for (const P of [DO, AN, QU]) { remplir(c, P, "#f2c800"); rayons(c, P, -.1, 0, "rgba(160,110,0,.35)"); } remplir(c, CO, grad(c, .2, .1, 1.1, "#fff46a", "#efbf00"));
        dansCorps(c, [CO], () => { c.strokeStyle = "rgba(190,140,0,.22)"; c.lineWidth = .012; for (let x = -.9; x < .9; x += .06) { c.beginPath(); c.moveTo(x, -.6); c.quadraticCurveTo(x + .05, 0, x, .6); c.stroke(); } });
        c.fillStyle = "#fffbe8"; c.beginPath(); c.ellipse(-.82, 0, .05, .018, 0, 0, 7); c.fill(); remplir(c, [[.38, -.02], [.1, -.14], [.05, -.04], [.3, .04]], "rgba(255,240,120,.9)"); oeil(c, .6, .14, .075, "#e89a10"); } },
    { // le poisson-papillon cuivré : blanc nacré, des bandes orange bordées de noir, un long museau, un faux œil sur la nageoire
      b: [.72, .4, .13, -.1], f: (c) => {
        const CO = [[.62, .04], [.5, .3], [.15, .48], [-.3, .45], [-.72, .22], [-.87, .08], [-.87, -.08], [-.72, -.22], [-.3, -.45], [.15, -.46], [.5, -.28], [.62, -.04]], DO = [[.3, .42], [0, .63], [-.45, .66], [-.83, .3], [-.75, .2], [-.3, .45]], AN = [[.0, -.46], [-.35, -.61], [-.79, -.32], [-.72, -.22], [-.3, -.45]];
        const QU = [[-.85, .07], [-1.18, .26], [-1.32, 0], [-1.18, -.26], [-.85, -.07]], MU = [[.5, .1], [.8, .06], [1.0, .03], [1.0, -.02], [.8, -.04], [.5, -.07]];
        remplir(c, QU, "rgba(225,225,215,.85)"); dansCorps(c, [QU], () => { c.fillStyle = "#111"; c.fillRect(-.97, -.4, .05, .8); c.fillStyle = "#fff"; c.fillRect(-.92, -.4, .02, .8); });
        for (const P of [DO, AN]) remplir(c, P, "#f4f0e4"); remplir(c, CO, grad(c, 0, .1, 1, "#ffffff", "#e4e2d8")); remplir(c, MU, "#f4f0e4");
        const bande = (x, w) => { c.fillStyle = "#1a1410"; c.fillRect(x - w / 2 - .018, -1, w + .036, 2); c.fillStyle = "#f08a10"; c.fillRect(x - w / 2, -1, w, 2); c.fillStyle = "rgba(255,255,255,.5)"; c.fillRect(x - .004, -1, .008, 2); };
        dansCorps(c, [CO, DO, AN, MU], () => { bande(.52, .09); bande(.22, .13); bande(-.12, .14); bande(-.45, .14); c.fillStyle = "#1a1410"; c.fillRect(-.82, -1, .05, 2); });
        c.fillStyle = "#fff"; c.beginPath(); c.arc(-.53, .47, .088, 0, 7); c.fill(); c.fillStyle = "#0a0a0a"; c.beginPath(); c.arc(-.53, .47, .068, 0, 7); c.fill();
        c.fillStyle = "#ffd040"; c.fillRect(.92, -.025, .08, .055); oeil(c, .5, .1, .055, "#3a2a10"); } },
    { // le poisson-clown : orange vif, trois bandes blanches cernées de noir, des nageoires rondes bordées de noir
      b: [.9, .31, .2, .02], f: (c) => {
        const CO = [[.95, 0], [.85, .2], [.5, .36], [0, .38], [-.5, .3], [-.82, .14], [-.9, .1], [-.9, -.1], [-.82, -.14], [-.5, -.28], [0, -.36], [.5, -.33], [.85, -.18]];
        const DO = [[.45, .33], [.32, .53], [.12, .52], [0, .42], [-.15, .56], [-.5, .53], [-.76, .25], [-.5, .29]], AN = [[-.15, -.34], [-.35, -.56], [-.66, -.45], [-.76, -.2], [-.5, -.27]], PE = [[.35, -.32], [.25, -.6], [.08, -.52], [.15, -.33]];
        const QU = [[-.88, .1], [-1.2, .4], [-1.42, .32], [-1.5, 0], [-1.42, -.32], [-1.2, -.4], [-.88, -.1]];
        for (const P of [DO, AN, PE, QU]) { remplir(c, P, "#ff7a14", "#111", .035); rayons(c, P, -.2, 0, "rgba(150,50,0,.3)"); }
        remplir(c, CO, grad(c, .2, .05, 1, "#ffa040", "#f06008"));
        const blanc = (P) => { remplir(c, P, "#fbfbf6", "#111", .03); };
        dansCorps(c, [CO, DO, AN], () => { blanc([[.64, .5], [.47, .5], [.4, .2], [.42, -.2], [.47, -.5], [.64, -.5], [.56, -.2], [.55, .2]]); blanc([[.1, .7], [-.13, .7], [-.22, .2], [-.18, -.3], [-.1, -.7], [.08, -.7], [.0, -.3], [-.02, .2]]); blanc([[-.73, .3], [-.86, .3], [-.86, -.3], [-.73, -.3]]); });
        remplir(c, [[.42, -.04], [.18, -.2], [.12, -.08], [.3, .04]], "#ff8a20", "#111", .02); oeil(c, .72, .1, .07, "#e8620a"); } },
    { // le chirurgien bleu : bleu roi, la grande palette noire, la queue jaune
      b: [.92, .38, .16, .02], f: (c) => {
        const CO = [[1.0, -.02], [.85, .2], [.45, .42], [-.1, .45], [-.6, .3], [-.88, .1], [-.88, -.1], [-.6, -.3], [-.1, -.42], [.45, -.38], [.85, -.2]], DO = [[.5, .38], [0, .58], [-.6, .44], [-.86, .14], [-.6, .29], [0, .44]], AN = [[.1, -.41], [-.3, -.56], [-.7, -.36], [-.86, -.14], [-.6, -.29]];
        const QU = [[-.86, .1], [-1.2, .36], [-1.46, .46], [-1.34, 0], [-1.46, -.46], [-1.2, -.36], [-.86, -.1]];
        remplir(c, QU, "#ffd21a"); dansCorps(c, [QU], () => { c.fillStyle = "#101020"; c.fillRect(-1.6, .3, .8, .3); c.fillRect(-1.6, -.6, .8, .3); });
        for (const P of [DO, AN]) { remplir(c, P, "#1a4fe0", "#0a0a20", .04); } remplir(c, CO, grad(c, .3, 0, 1.1, "#3a78ff", "#123cc0"));
        dansCorps(c, [CO, DO], () => { lisse(c, [[.6, .3], [.1, .4], [-.5, .32], [-.85, .1], [-.7, .04], [-.35, .1], [-.2, -.02], [-.45, -.14], [-.3, -.2], [0, -.06], [.25, .14], [.6, .17]]); c.fillStyle = "#0a0a1e"; c.fill(); });
        remplir(c, [[-.72, .06], [-.86, .0], [-.72, -.06]], "#ffd21a"); oeil(c, .66, .1, .065, "#101018"); } },
    { // l'anthias : orange rosé, un trait violet sous l'œil, la queue en lyre
      b: [.92, .22, .15, .02], f: (c) => {
        const CO = [[1.0, 0], [.85, .14], [.4, .27], [-.2, .26], [-.7, .13], [-.88, .07], [-.88, -.07], [-.7, -.12], [-.2, -.24], [.4, -.24], [.85, -.12]], DO = [[.45, .25], [.4, .58], [.24, .33], [-.2, .37], [-.72, .17], [-.2, .26]], AN = [[-.05, -.23], [-.4, -.42], [-.72, -.14]];
        const QU = [[-.86, .06], [-1.2, .24], [-1.58, .6], [-1.32, .12], [-1.26, 0], [-1.32, -.12], [-1.58, -.6], [-1.2, -.24], [-.86, -.06]];
        for (const P of [DO, AN, QU]) { remplir(c, P, "#ff8a6a"); rayons(c, P, -.2, 0, "rgba(255,220,120,.35)"); } remplir(c, CO, grad(c, .2, .05, 1, "#ffb08a", "#f0603a"));
        dansCorps(c, [CO], () => { c.fillStyle = "rgba(255,230,90,.55)"; for (let i = 0; i < 70; i++) { c.beginPath(); c.arc(-.8 + Math.random() * 1.6, (Math.random() - .5) * .44, .012, 0, 7); c.fill(); } c.strokeStyle = "#c050f0"; c.lineWidth = .03; c.beginPath(); c.moveTo(.8, .02); c.quadraticCurveTo(.6, -.08, .4, -.1); c.stroke(); });
        oeil(c, .74, .07, .055, "#d04820"); } }];
  nESP = E.map((e) => { const map = peint(e.f), [bx, by, bz, bc] = e.b;
    const corps = new THREE.SphereGeometry(1, 28, 16), P = corps.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i) * bx + bc, k = Math.max(.16, x < -.3 ? 1 - .75 * (-.3 - x) / .6 : 1); P.setXYZ(i, x, P.getY(i) * by * k, P.getZ(i) * bz * k); }
    const nag = new THREE.PlaneGeometry(1.92, 1.5); nag.translate(.04, 0, 0); const q = new THREE.PlaneGeometry(.74, 1.5); q.translate(-1.24, 0, 0);
    const uv = (g) => { const p = g.attributes.position, u = new Float32Array(p.count * 2); for (let i = 0; i < p.count; i++) { u[i * 2] = (p.getX(i) + 1.6) / 2.6; u[i * 2 + 1] = (p.getY(i) + .75) / 1.5; } g.setAttribute("uv", new THREE.BufferAttribute(u, 2)); return g; };
    const g = uv(nFusion([[corps, null], [nag, null]])), qg = uv(nFusion([[q, null]]));
    const mat = new THREE.MeshStandardMaterial({ map, alphaTest: .5, side: THREE.DoubleSide, roughness: .42, metalness: .12, emissive: 0xffffff, emissiveMap: map, emissiveIntensity: .22 }), matB = new THREE.MeshBasicMaterial({ map, alphaTest: .5, side: THREE.DoubleSide, fog: false });
    return { corps: g, queue: qg, mat, matB }; });
  return nESP; }

/* (10.388) le poste de pilotage : une petite cabine à l'avant, la grande vitre ovale cerclée de laiton qui donne sur la mer, le pupitre aux cadrans et aux leviers,
   la roue du gouvernail devant le siège du pilote, le télégraphe des machines devant celui du capitaine ; deux fauteuils de cuir rouge, côte à côte */
function cabineNautilus() {
  const g = new THREE.Group(), W = 4.6, D = 3.4, H = 2.7, ZW = -D / 2, YC = 1.35;
  const M = (o) => new THREE.MeshStandardMaterial({ roughness: .6, ...o }), add = (geo, m, x, y, z, rx = 0, ry = 0, rz = 0, par = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); par.add(o); return o; };
  const toleT = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#8a5a38"; c.fillRect(0, 0, w, h); for (let i = 0; i < 200; i++) { c.fillStyle = `rgba(${Math.random() < .5 ? "40,24,12" : "200,140,90"},${Math.random() * .1})`; c.beginPath(); c.arc(Math.random() * w, Math.random() * h, 4 + Math.random() * 20, 0, 7); c.fill(); }
    c.strokeStyle = "rgba(30,16,8,.8)"; c.lineWidth = 3; c.strokeRect(1, 1, w - 2, h - 2); c.fillStyle = "#c89a60"; for (let x = 8; x < w; x += 16) for (const y of [6, h - 6]) { c.beginPath(); c.arc(x, y, 2.5, 0, 7); c.fill(); } }));
  toleT.wrapS = toleT.wrapT = THREE.RepeatWrapping; toleT.repeat.set(3, 2); toleT.colorSpace = THREE.SRGBColorSpace;
  const mMur = M({ map: toleT, metalness: .45, roughness: .5, side: THREE.DoubleSide }), lai = M({ color: 0xd8a840, metalness: .85, roughness: .26, emissive: 0x3a2808, emissiveIntensity: .4 }), bois = M({ color: 0x5a3018, roughness: .55 }), cuir = M({ color: 0x8a1818, roughness: .45 }), noir = M({ color: 0x18120e, roughness: .5 });
  // la paroi avant et sa grande vitre ovale
  const sh = new THREE.Shape(); sh.moveTo(-W / 2, 0); sh.lineTo(W / 2, 0); sh.lineTo(W / 2, H); sh.lineTo(-W / 2, H); sh.lineTo(-W / 2, 0); const ho = new THREE.Path(); ho.absellipse(0, YC + .15, 1.9, .92, 0, Math.PI * 2, true); sh.holes.push(ho);
  add(new THREE.ShapeGeometry(sh, 40), mMur, 0, 0, ZW); const cad = add(new THREE.TorusGeometry(1, .06, 10, 72), lai, 0, YC + .15, ZW + .03); cad.scale.set(1.9, .92, 1);
  const cad2 = add(new THREE.TorusGeometry(1, .035, 8, 72), lai, 0, YC + .15, ZW + .08); cad2.scale.set(2.02, 1.02, 1);
  for (let k = 0; k < 24; k++) { const a = k / 24 * Math.PI * 2; add(new THREE.SphereGeometry(.03, 8, 6), lai, Math.cos(a) * 2.0, YC + .15 + Math.sin(a) * 1.0, ZW + .09); }
  for (const x of [-.65, .65]) { const hh = .92 * Math.sqrt(1 - (x / 1.9) ** 2) * 2; add(new THREE.BoxGeometry(.05, hh, .05), lai, x, YC + .15, ZW + .03); }
  const vit = add(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ color: 0x70d0ff, transparent: true, opacity: .07, blending: THREE.AdditiveBlending, depthWrite: false }), 0, YC + .15, ZW + .01); vit.scale.set(1.9, .92, 1);
  // les murs, le plafond, le plancher
  add(new THREE.PlaneGeometry(D, H), mMur, -W / 2, H / 2, 0, 0, Math.PI / 2); add(new THREE.PlaneGeometry(D, H), mMur, W / 2, H / 2, 0, 0, -Math.PI / 2); add(new THREE.PlaneGeometry(W, H), mMur, 0, H / 2, D / 2, 0, Math.PI);
  add(new THREE.PlaneGeometry(W, D), M({ color: 0x3a2418, roughness: .8 }), 0, H, 0, Math.PI / 2); add(new THREE.PlaneGeometry(W, D), M({ color: 0x6a3a1c, roughness: .55 }), 0, 0, 0, -Math.PI / 2);
  for (const z of [-1, 0, 1]) add(new THREE.BoxGeometry(W, .08, .1), lai, 0, H - .05, z);
  for (const sg of [-1, 1]) { for (const y of [.5, 2.25]) add(new THREE.CylinderGeometry(.045, .045, D, 10), lai, sg * (W / 2 - .08), y, 0, Math.PI / 2); const hu = add(new THREE.TorusGeometry(.22, .04, 8, 28), lai, sg * (W / 2 - .02), 1.5, .4, 0, Math.PI / 2); add(new THREE.CircleGeometry(.2, 24), new THREE.MeshBasicMaterial({ color: 0x2a90c0 }), sg * (W / 2 - .01), 1.5, .4, 0, -sg * Math.PI / 2); }
  // la lampe du plafond
  add(new THREE.SphereGeometry(.22, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), lai, 0, H - .02, .4, Math.PI); add(new THREE.SphereGeometry(.1, 12, 8), new THREE.MeshBasicMaterial({ color: 0xffe0a0 }), 0, H - .16, .4);
  // le pupitre : le plateau en pente, les cadrans qui s'allument, les leviers, les voyants
  const zP = ZW + .55; add(new THREE.BoxGeometry(W - .5, .85, .5), bois, 0, .42, zP + .2); const pl = add(new THREE.BoxGeometry(W - .5, .06, .62), bois, 0, .9, zP, .38); add(new THREE.BoxGeometry(W - .5, .04, .04), lai, 0, .87, zP + .3);
  const dialT = new THREE.CanvasTexture(toile(128, 128, (c, w, h) => { const gr = c.createRadialGradient(64, 64, 4, 64, 64, 64); gr.addColorStop(0, "#fff8e0"); gr.addColorStop(1, "#e8d4a0"); c.fillStyle = gr; c.beginPath(); c.arc(64, 64, 62, 0, 7); c.fill(); c.strokeStyle = "#3a2010"; c.lineWidth = 2; for (let k = 0; k <= 10; k++) { const a = Math.PI * .75 + k / 10 * Math.PI * 1.5; c.beginPath(); c.moveTo(64 + Math.cos(a) * 50, 64 + Math.sin(a) * 50); c.lineTo(64 + Math.cos(a) * (k % 5 ? 56 : 60), 64 + Math.sin(a) * (k % 5 ? 56 : 60)); c.stroke(); } c.fillStyle = "#a02010"; c.beginPath(); c.arc(64, 64, 52, Math.PI * 2.0, Math.PI * 2.25); c.lineTo(64, 64); c.fill(); }));
  const mDial = new THREE.MeshStandardMaterial({ map: dialT, emissive: 0xffe0a0, emissiveMap: dialT, emissiveIntensity: .6, roughness: .3 }), AIG = [];
  for (const [x, r] of [[-1.55, .13], [-1.15, .1], [-.3, .15], [.3, .15], [1.3, .1], [1.65, .1]]) { const d = new THREE.Group(); d.position.set(x, .93, zP - .02); d.rotation.x = .38 - Math.PI / 2; pl.parent.add(d);
    add(new THREE.CylinderGeometry(r, r, .025, 28), mDial, 0, .02, 0, 0, 0, 0, d); add(new THREE.TorusGeometry(r, .014, 6, 28), lai, 0, .035, 0, Math.PI / 2, 0, 0, d); const ai = new THREE.Group(); ai.position.y = .04; d.add(ai); add(new THREE.BoxGeometry(.008, .006, r * .85), noir, 0, 0, -r * .4, 0, 0, 0, ai); AIG.push(ai); }
  for (let k = 0; k < 5; k++) add(new THREE.SphereGeometry(.025, 8, 6), new THREE.MeshBasicMaterial({ color: [0x40ff60, 0xff4040, 0xffc040, 0x40c0ff, 0x40ff60][k] }), -.9 + k * .12, .97, zP + .12);
  const LEV = []; for (let k = 0; k < 3; k++) { const l = new THREE.Group(); l.position.set(-.95 + k * .16, .96, zP + .18); g.add(l); add(new THREE.CylinderGeometry(.012, .012, .32, 8), lai, 0, .16, 0, 0, 0, 0, l); add(new THREE.SphereGeometry(.035, 10, 8), M({ color: 0xa01010, roughness: .3 }), 0, .33, 0, 0, 0, 0, l); l.rotation.x = -.3; LEV.push(l); }
  // le télégraphe des machines, entre les deux fauteuils
  const TE = new THREE.Group(); TE.position.set(0, .95, zP + .3); TE.scale.setScalar(.8); g.add(TE); add(new THREE.CylinderGeometry(.05, .07, .32, 12), lai, 0, .16, 0, 0, 0, 0, TE); const tb = add(new THREE.CylinderGeometry(.16, .16, .08, 24), lai, 0, .42, 0, Math.PI / 2, 0, 0, TE);
  add(new THREE.CircleGeometry(.13, 24), mDial, 0, .42, .045, 0, 0, 0, TE); const pTE = new THREE.Group(); pTE.position.set(0, .42, .06); TE.add(pTE); add(new THREE.BoxGeometry(.02, .26, .02), lai, 0, .1, 0, 0, 0, 0, pTE); add(new THREE.SphereGeometry(.03, 8, 6), lai, 0, .23, 0, 0, 0, 0, pTE);
  // les deux roues du gouvernail : une devant le fauteuil du capitaine, une devant le nôtre (placées ensuite sous les mains, voir caleRoue)
  const ROUES = [-.75, .75].map(x => { const RO = new THREE.Group(); RO.position.set(x, 1.12, zP + .5); RO.rotation.x = -.35; g.add(RO); const col = add(new THREE.CylinderGeometry(.04, .05, 1, 10), lai, 0, -.5, -.06, 0, 0, 0, RO);
    const ROUE = new THREE.Group(); RO.add(ROUE); add(new THREE.TorusGeometry(.26, .022, 8, 36), bois, 0, 0, 0, 0, 0, 0, ROUE); add(new THREE.CylinderGeometry(.05, .05, .06, 14), lai, 0, 0, 0, Math.PI / 2, 0, 0, ROUE);
    for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2; add(new THREE.CylinderGeometry(.008, .008, .26, 6), lai, Math.cos(a) * .13, Math.sin(a) * .13, 0, 0, 0, a + Math.PI / 2, ROUE); add(new THREE.CylinderGeometry(.016, .022, .1, 8), bois, Math.cos(a) * .32, Math.sin(a) * .32, 0, 0, 0, a + Math.PI / 2, ROUE); }
    return { RO, ROUE, col }; });
  const ROUE = ROUES[1].ROUE;
  // les deux fauteuils de cuir rouge, sur leur pied de laiton
  const SIEGES = [-.75, .75].map(x => { const s = new THREE.Group(); s.position.set(x, 0, ZW + 1.85); g.add(s); add(new THREE.CylinderGeometry(.06, .2, .3, 14), lai, 0, .15, 0, 0, 0, 0, s); add(new THREE.BoxGeometry(.6, .14, .56), cuir, 0, .38, 0, 0, 0, 0, s);
    add(new THREE.BoxGeometry(.6, .78, .12), cuir, 0, .82, .3, -.12, 0, 0, s); for (const sg of [-1, 1]) add(new THREE.BoxGeometry(.08, .1, .5), cuir, sg * .34, .58, .02, 0, 0, 0, s); for (let k = 0; k < 6; k++) add(new THREE.SphereGeometry(.018, 6, 4), lai, -.22 + (k % 3) * .22, .62 + ((k / 3) | 0) * .3, .235, 0, 0, 0, s); return { x, z: ZW + 1.85, y: .45 }; });
  g.userData = { ZW, YC, ROUE, ROUES, AIG, LEV, pTE, SIEGES, vit, zP };
  return g; }

/* ====================================================================================================
   (10.389) LA TRAVERSÉE DES FONDS — sur « Beneath the marble pillars ». Le Nautilus avance seul ; on tourne la caméra autour de lui.
   La nuée de méduses (elles s'écartent sur notre passage), la baleine, le grand récif et les raies mantas, les abysses et la baudroie,
   puis l'ATLANTIDE, immense : la gardienne au trident, les anneaux de la cité, les temples à frontons, la tour de lumière — et le Kraken enroulé autour.
   ==================================================================================================== */
const nSm = (a, b, t) => { const u = Math.min(1, Math.max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u); };
const nK = (K, t) => { let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[i + 1], u = Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))), e = u * u * (3 - 2 * u); return a[1] + (b[1] - a[1]) * e; };
const nKc = (K, t, out) => { let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[i + 1], u = Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))); return out.setHex(a[1]).lerp(new THREE.Color(b[1]), u * u * (3 - 2 * u)); };
const nM4 = (x, y, z, rx = 0, ry = 0, rz = 0, s = 1, sy, sz) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(s, sy ?? s, sz ?? s));
function nFusion(list) { const ps = [], ns = []; let n = 0; for (const [g0, m] of list) { const g = g0.index ? g0.toNonIndexed() : g0.clone(); if (m) g.applyMatrix4(m); g.computeVertexNormals(); ps.push(g.attributes.position.array); ns.push(g.attributes.normal.array); n += g.attributes.position.count; }
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3); let o = 0; ps.forEach((a, i) => { P.set(a, o); N.set(ns[i], o); o += a.length; }); const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(P, 3)); g.setAttribute("normal", new THREE.BufferAttribute(N, 3)); return g; }
const nTexPt = () => new THREE.CanvasTexture(toile(64, 64, (x) => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.22, "rgba(255,255,255,.75)"); g.addColorStop(.55, "rgba(255,255,255,.18)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); }));
// le relief : une grande plaine de sable ouverte, des collines au loin ; la falaise des abysses ; le grand bassin rond de l'Atlantide et sa colline sacrée au centre
const nCX = 1000, nCZ = 0;
const nSOL = (x, z) => { const dn = 2.2 * Math.sin(x * .045 + z * .03) * Math.sin(z * .05) + 1.2 * Math.sin(x * .13 + 1) * Math.sin(z * .11) + .5 * Math.sin(x * .4 + z * .33);
  const bords = 34 * nSm(110, 190, Math.abs(z)) * (1 - nSm(760, 820, x)), r = Math.hypot(x - nCX, z - nCZ), ab = nSm(600, 640, x) * (1 - nSm(772, 800, x)), vi = nSm(772, 800, x);
  let y = -26 + dn + bords; const yV = -80 + .8 * dn + 40 * nSm(235, 330, r) + 22 * (1 - nSm(26, 60, r)); y = y * (1 - vi) + yV * vi; return y * (1 - ab) + (-118 + 3 * dn) * ab; };
// le chemin du Nautilus, réglé sur la musique (t, x, y, z)
const nWP = [[0, -70, -8, 0], [10, -25, -8, 2], [22, 70, -6, 18], [34, 170, -9, 6], [46, 280, -7, -16], [58, 400, -14, -4], [70, 520, -15, 12], [78, 610, -16, 4], [86, 680, -50, -6], [92, 735, -70, 0], [98, 787, -52, 1], [104, 835, -45, 12],
  [110, 880, -40, -20], [116, 935, -36, -78], [124, 1005, -36, -92], [130, 1032, -34, -44], [146, 1036, -33, -40], [152, 1060, -28, -58], [164, 1085, -17, -70], [177, 1105, -7, -80]];
const nCHEM = new THREE.CatmullRomCurve3(nWP.map(w => new THREE.Vector3(w[1], w[2], w[3])), false, "centripetal");
const nAtX = (x) => { if (!nAtX.T) { nAtX.T = []; for (let t = 0; t <= 177; t += .5) nAtX.T.push(nPos(t, new THREE.Vector3())); } let b = nAtX.T[0]; for (const p of nAtX.T) if (Math.abs(p.x - x) < Math.abs(b.x - x)) b = p; return b.clone(); };
const nPos = (t, out) => { const T = Math.max(0, Math.min(177, t)); let i = 0; while (i < nWP.length - 2 && T >= nWP[i + 1][0]) i++; const u = (T - nWP[i][0]) / (nWP[i + 1][0] - nWP[i][0]); return nCHEM.getPoint((i + Math.min(1, Math.max(0, u))) / (nWP.length - 1), out); };

// la matière des méduses : translucide, les bords qui brillent (comme un verre de lumière)
const nMatMeduse = (op) => { const m = new THREE.MeshBasicMaterial({ transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
  m.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vNj; varying vec3 vVj;").replace("#include <project_vertex>", "#include <project_vertex>\nvec3 nj = normal;\n#ifdef USE_INSTANCING\nnj = mat3(instanceMatrix) * nj;\n#endif\nvNj = normalize(normalMatrix * nj); vVj = -mvPosition.xyz;");
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vNj; varying vec3 vVj;").replace("#include <opaque_fragment>", "float frj = 1.0 - abs(dot(normalize(vNj), normalize(vVj))); outgoingLight *= (0.16 + 2.4 * pow(frj, 2.0));\n#include <opaque_fragment>"); };
  return m; };

function fondsMonde(PEU) {
  const G = new THREE.Group(), rnd = Math.random, PT = nTexPt(), S = { G }; const std = (o) => new THREE.MeshStandardMaterial({ roughness: .8, ...o });
  // ---------- le fond
  const sab = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#bbb"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 2) { c.fillStyle = `rgba(255,255,255,${.06 + .06 * Math.sin(y * .35)})`; c.fillRect(0, y, w, 1); } for (let i = 0; i < 900; i++) { c.fillStyle = Math.random() < .5 ? "rgba(90,80,60,.25)" : "rgba(255,250,230,.3)"; c.fillRect(Math.random() * w, Math.random() * h, 2, 2); } }));
  sab.wrapS = sab.wrapT = THREE.RepeatWrapping; sab.repeat.set(200, 90);
  const fg = new THREE.PlaneGeometry(1700, 760, PEU ? 150 : 250, PEU ? 70 : 115); fg.rotateX(-Math.PI / 2); fg.translate(550, 0, 0);
  { const P = fg.attributes.position, C = new Float32Array(P.count * 3), cS = new THREE.Color(0xb8a882), cA = new THREE.Color(0x18222e), cV = new THREE.Color(0x9ab0b8), cR = new THREE.Color(0x7a8a84), k = new THREE.Color();
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), y = nSOL(x, z); P.setY(i, y); const ab = nSm(630, 680, x) * (1 - nSm(780, 800, x)); k.copy(cS).lerp(cR, nSm(110, 190, Math.abs(z)) * .7).lerp(cV, nSm(780, 820, x)).lerp(cA, ab); const n = .85 + .3 * Math.sin(x * 1.7 + z * 2.3) * Math.sin(x * .37); C.set([k.r * n, k.g * n, k.b * n], i * 3); }
    fg.setAttribute("color", new THREE.BufferAttribute(C, 3)); fg.computeVertexNormals(); }
  G.add(new THREE.Mesh(fg, std({ vertexColors: true, map: sab, roughness: 1 })));
  /* (10.405) la hauteur du sol telle qu'on la voit : le maillage, triangle par triangle (entre deux sommets, il n'épouse pas tout à fait nSOL : les pieds du scaphandre s'y enfonçaient) */
  { const NX = PEU ? 150 : 250, NZ = PEU ? 70 : 115, dx = 1700 / NX, dz = 760 / NZ, Y = fg.attributes.position, hv = (i, j) => Y.getY(Math.min(NZ, Math.max(0, j)) * (NX + 1) + Math.min(NX, Math.max(0, i)));
    S.solM = (x, z) => { const gx = (x + 300) / dx, gz = (z + 380) / dz, i = Math.floor(gx), j = Math.floor(gz); if (i < 0 || j < 0 || i >= NX || j >= NZ) return nSOL(x, z); const fx = gx - i, fz = gz - j, a = hv(i, j), b = hv(i, j + 1), c = hv(i + 1, j + 1), d = hv(i + 1, j);
      return fx + fz <= 1 ? a + fx * (d - a) + fz * (b - a) : c + (1 - fx) * (b - c) + (1 - fz) * (d - c); }; }
  const cau = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); c.strokeStyle = "rgba(255,255,255,.9)"; c.lineCap = "round"; for (let i = 0; i < 60; i++) { c.lineWidth = 1 + Math.random() * 3; c.beginPath(); let x = Math.random() * w, y = Math.random() * h; c.moveTo(x, y); for (let k = 0; k < 4; k++) { x += (Math.random() - .5) * 70; y += (Math.random() - .5) * 70; c.quadraticCurveTo(x + (Math.random() - .5) * 40, y + (Math.random() - .5) * 40, x, y); } c.stroke(); } }));
  cau.wrapS = cau.wrapT = THREE.RepeatWrapping; cau.repeat.set(90, 40); const sol2 = new THREE.Mesh(fg, new THREE.MeshBasicMaterial({ map: cau, color: 0x6ff0ff, transparent: true, opacity: .2, blending: THREE.AdditiveBlending, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); sol2.position.y = .03; G.add(sol2); S.cau = cau; S.sol2 = sol2;
  // ---------- le ciel de l'eau, la surface vue d'en dessous, le soleil à travers l'eau
  const cielT = new THREE.CanvasTexture(toile(16, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#ffffff"); g.addColorStop(.3, "#d8d8d8"); g.addColorStop(.5, "#9e9e9e"); g.addColorStop(.62, "#7a7a7a"); g.addColorStop(1, "#262626"); c.fillStyle = g; c.fillRect(0, 0, w, h); }));
  const ciel = new THREE.Mesh(new THREE.SphereGeometry(320, 24, 16), new THREE.MeshBasicMaterial({ map: cielT, side: THREE.BackSide, fog: false, depthWrite: false })); ciel.renderOrder = -10; G.add(ciel); S.ciel = ciel;
  const surfT = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#2a8aa8"; c.fillRect(0, 0, w, h); for (let i = 0; i < 140; i++) { c.fillStyle = `rgba(220,255,255,${.15 + Math.random() * .4})`; c.beginPath(); c.ellipse(Math.random() * w, Math.random() * h, 6 + Math.random() * 20, 3 + Math.random() * 8, Math.random() * 3, 0, 7); c.fill(); } }));
  surfT.wrapS = surfT.wrapT = THREE.RepeatWrapping; surfT.repeat.set(30, 30); const surf = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), new THREE.MeshBasicMaterial({ map: surfT, side: THREE.DoubleSide, fog: false, transparent: true, opacity: 0, depthWrite: false })); surf.rotation.x = -Math.PI / 2; surf.position.y = 2; G.add(surf); S.surf = surf; S.surfT = surfT;
  const soleil = new THREE.Sprite(new THREE.SpriteMaterial({ map: PT, color: 0xe8ffff, transparent: true, opacity: .0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); soleil.scale.setScalar(160); G.add(soleil); S.soleil = soleil;
  // ---------- les halos tournés vers la caméra
  const HAL = []; const halM = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: PT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }), PEU ? 520 : 900); halM.frustumCulled = false; halM.count = 0; G.add(halM);
  const halo = (p, s, col, k = 1) => { const h = { p, s, c: new THREE.Color(col), k }; HAL.push(h); return h; }; S.halo = halo;
  // ---------- LES MÉDUSES : des cloches de verre lumineux, un cœur qui brille, de longs filaments et des bras ondulants ; des poussières d'étoiles tombent de leurs filaments
  const capG = (() => { const pr = [[0, 1], [.42, .96], [.74, .8], [.94, .52], [1.04, .2], [1.0, .02], [.9, .08], [.7, .2]].map(([a, b]) => new THREE.Vector2(a, b)); return new THREE.LatheGeometry(pr, 28); })();
  const NM = PEU ? 75 : 190, NG = PEU ? 5 : 10, MED = [], NF = PEU ? 6 : 10, NS = PEU ? 8 : 11, NBR = 4;
  const capM = new THREE.InstancedMesh(capG, nMatMeduse(.75), NM), corM = new THREE.InstancedMesh(new THREE.SphereGeometry(.38, 12, 8), new THREE.MeshBasicMaterial({ transparent: true, opacity: .9, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }), NM);
  capM.frustumCulled = corM.frustumCulled = false; G.add(capM); G.add(corM);
  const NSEG = NM * (NF * NS + NBR * NS), fP = new Float32Array(NSEG * 6), fC = new Float32Array(NSEG * 6), fG = new THREE.BufferGeometry(); fG.setAttribute("position", new THREE.BufferAttribute(fP, 3)); fG.setAttribute("color", new THREE.BufferAttribute(fC, 3));
  const fil = new THREE.LineSegments(fG, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); fil.frustumCulled = false; G.add(fil);
  const MCOL = [0x6ad8ff, 0x9af6ff, 0xff8ae0, 0xff5a8a, 0xb88aff, 0x7affd8, 0xffc0f4, 0x6a9aff, 0xffd890];
  for (let i = 0; i < NM; i++) { const geant = i < NG; let x, z, y; const r = rnd();
    if (geant) { x = -10 + rnd() * 280; const sg = rnd() < .5 ? -1 : 1; z = nAtX(x).z + sg * (32 + rnd() * 40); y = -10 + rnd() * 10; }
    else if (r < .8) { x = -20 + rnd() * 310; const P = nAtX(x); z = P.z + (rnd() - .5) * 90; y = P.y + (rnd() - .5) * 26; }
    else if (r < .9) { x = 860 + rnd() * 200; z = (rnd() - .5) * 220; y = -55 + rnd() * 35; } else { x = 1040 + rnd() * 80; z = -90 + rnd() * 60; y = -40 + rnd() * 34; }
    y = Math.max(y, nSOL(x, z) + 4); const col = new THREE.Color(MCOL[(i * 7) % MCOL.length]);
    const m = { p: new THREE.Vector3(x, y, z), b: new THREE.Vector3(x, y, z), d: new THREE.Vector3(), s: geant ? 6 + rnd() * 4 : .8 + rnd() * 2.2, col, c2: col.clone(), ph: rnd() * 6.3, v: .25 + rnd() * .25, eclat: 0, hue: rnd(), f0: 0 };
    m.h = halo(m.p, m.s * 4.5, col, .5); m.h2 = halo(m.p, m.s * 11, col, .18); MED.push(m); }
  { const k0 = new THREE.Color(0, 0, 0), z0 = new THREE.Matrix4().makeScale(0, 0, 0); for (let i = 0; i < NM; i++) { capM.setColorAt(i, k0); corM.setColorAt(i, k0); capM.setMatrixAt(i, z0); corM.setMatrixAt(i, z0); } }
  S.MED = MED; const ETO = (() => { const n = PEU ? 260 : 700, geo = new THREE.BufferGeometry(), pos = new Float32Array(n * 3).fill(-9999), col = new Float32Array(n * 3); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
    const m = new THREE.Points(geo, new THREE.PointsMaterial({ size: 4 * Math.min(2, devicePixelRatio || 1), sizeAttenuation: false, map: PT, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); m.frustumCulled = false; G.add(m); return { m, pos, col, geo, n, v: new Float32Array(n), i: 0 }; })();
  // ---------- (10.390) les poissons des récifs, de vraies espèces, en bancs ; ils s'écartent du Nautilus
  const ESP = nEspeces(), ANC = [6, 14, 20, 28, 36, 44, 50, 54, 58, 62, 66, 70, 74, 106, 110, 114, 118, 122, 150, 156, 162, 168].map(v => nPos(v, new THREE.Vector3())), SPB = [0, 4, 1, 3, 2, 4, 0, 3, 4, 1, 2, 0, 3, 4, 0, 1, 4, 3, 4, 0, 2, 3];
  const PPB = PEU ? 14 : 30, BANCS = ANC.map((a, b) => ({ a: a.clone().add(new THREE.Vector3((rnd() - .5) * 20, (rnd() - .3) * 8, (b % 2 ? 1 : -1) * (8 + rnd() * 14))), c: new THREE.Vector3(), d: new THREE.Vector3(), sc: .55 + (b % 3) * .1, sp: SPB[b % SPB.length] })); S.BANCS = BANCS;
  const NSP = ESP.map(() => 0); BANCS.forEach(b => { NSP[b.sp] += PPB; }); const IMF = ESP.map((E, k) => { const C = new THREE.InstancedMesh(E.corps, E.mat, Math.max(1, NSP[k])), Qm = new THREE.InstancedMesh(E.queue, E.mat, Math.max(1, NSP[k])); C.frustumCulled = Qm.frustumCulled = false; if (!NSP[k]) C.count = Qm.count = 0; G.add(C); G.add(Qm); return { C, Q: Qm, n: 0 }; });
  const PD = []; BANCS.forEach((B, b) => { for (let j = 0; j < PPB; j++) PD.push({ b, sp: B.sp, k: IMF[B.sp].n++, r: 3 + rnd() * 4, ph: rnd() * 6.3, y: (rnd() - .5) * 4, v: .4 + rnd() * .25, s: .75 + rnd() * .5 }); }); const NPO = PD.length;
  // ---------- (10.390) le récif : des massifs de roche couverts de coraux, comme sur les photos — gorgones en éventail aux polypes duveteux, coraux mous magenta en buissons,
  //            coraux branchus, coraux-cerveaux, tables, éponges en tubes, anémones ; le long du chemin (x 360 à 640) et quelques massifs dans la cité
  const cy = (r0, r1, h, s = 8) => new THREE.CylinderGeometry(r0, r1, h, s, 1);
  const degrade = (g, h1, a = .5, b = 1.18) => { const p = g.attributes.position, C = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const k = a + (b - a) * Math.min(1, Math.max(0, p.getY(i) / h1)); C[i * 3] = C[i * 3 + 1] = C[i * 3 + 2] = k; } g.setAttribute("color", new THREE.BufferAttribute(C, 3)); return g; };
  const seg = (L, A, B, r0, r1, s = 7) => { const d = new THREE.Vector3().subVectors(B, A), l = d.length(), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); L.push([new THREE.CylinderGeometry(r1, r0, l, s, 1), new THREE.Matrix4().compose(A.clone().add(B).multiplyScalar(.5), q, new THREE.Vector3(1, 1, 1))]); };
  const arbre = (L, P, dir, l, r, n, prof, bout) => { const B = P.clone().addScaledVector(dir, l); seg(L, P, B, r, r * .72); if (prof <= 0) { if (bout) bout(L, B, r); return; }
    for (let k = 0; k < n; k++) { const d2 = dir.clone().add(new THREE.Vector3((rnd() - .5) * 1.3, rnd() * .5, (rnd() - .5) * 1.3)).normalize(); arbre(L, B, d2, l * (.68 + rnd() * .15), r * .72, n, prof - 1, bout); } };
  // les coraux branchus (les bouts plus clairs)
  const gBr = (() => { const L = []; for (let k = 0; k < 4; k++) arbre(L, new THREE.Vector3(0, 0, 0), new THREE.Vector3((rnd() - .5) * .6, 1, (rnd() - .5) * .6).normalize(), .55, .1, 2, 3, (L2, B, r) => L2.push([new THREE.SphereGeometry(r * 1.3, 6, 4), nM4(B.x, B.y, B.z)])); return degrade(nFusion(L), 1.8, .45, 1.25); })();
  // les coraux mous : un tronc pâle, des branches, et des grappes de petites boules de couleur (comme des choux-fleurs)
  const gMou = (() => { const L = []; const bout = (L2, B) => { for (let i = 0; i < 9; i++) L2.push([new THREE.IcosahedronGeometry(.07 + rnd() * .06, 0), nM4(B.x + (rnd() - .5) * .3, B.y + (rnd() - .3) * .25, B.z + (rnd() - .5) * .3)]); };
    arbre(L, new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, 1, 0), .5, .16, 3, 2, bout); arbre(L, new THREE.Vector3(.1, 0, .05), new THREE.Vector3(.4, 1, .2).normalize(), .4, .12, 3, 2, bout); return degrade(nFusion(L), 1.4, .55, 1.2); })();
  const gCe = (() => { const g = new THREE.SphereGeometry(1, 30, 16, 0, Math.PI * 2, 0, Math.PI / 2), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), n = 1 + .05 * Math.sin(x * 14 + Math.sin(z * 9) * 3) * Math.sin(z * 13 + y * 6); P.setXYZ(i, x * n, y * n * .7, z * n); } return degrade(nFusion([[g, null]]), .7, .6, 1.1); })();
  const gTa = degrade(nFusion([[cy(.14, .2, .7), nM4(0, .35, 0)], [new THREE.CylinderGeometry(1.25, 1.0, .1, 18), nM4(0, .75, 0)], [new THREE.CylinderGeometry(.9, .7, .08, 16), nM4(.55, 1.05, .2)], [new THREE.CylinderGeometry(.6, .5, .07, 14), nM4(-.4, .95, -.4)]]), 1.1, .6, 1.15);
  const gTu = degrade(nFusion([[new THREE.CylinderGeometry(.24, .17, 1.7, 12, 1, true), nM4(0, .85, 0)], [new THREE.CylinderGeometry(.19, .14, 1.2, 12, 1, true), nM4(.38, .6, .1, 0, 0, -.25)], [new THREE.CylinderGeometry(.22, .15, 1.4, 12, 1, true), nM4(-.32, .7, -.16, .2, 0, .2)], [new THREE.TorusGeometry(.23, .03, 6, 14), nM4(0, 1.7, 0, Math.PI / 2)]]), 1.7, .5, 1.2);
  const gAn = (() => { const L = [[cy(.32, .38, .35, 14), nM4(0, .17, 0)]]; for (let k = 0; k < 44; k++) { const a = k * 2.4, r0 = .08 + (k % 4) * .06, A = new THREE.Vector3(Math.cos(a) * r0, .34, Math.sin(a) * r0), o = new THREE.Vector3(Math.cos(a), 0, Math.sin(a));
      const B = A.clone().addScaledVector(o, .22).add(new THREE.Vector3(0, .25, 0)), C2 = B.clone().addScaledVector(o, .18).add(new THREE.Vector3(0, .22, 0)), D = C2.clone().addScaledVector(o, .06).add(new THREE.Vector3(0, .2, 0)); seg(L, A, B, .035, .03, 5); seg(L, B, C2, .03, .025, 5); seg(L, C2, D, .025, .012, 5); } return degrade(nFusion(L), 1, .5, 1.3); })();
  // la gorgone en éventail : peinte (les branches rouge orangé, couvertes de polypes blancs duveteux), sur une membrane un peu courbée
  const fanT = new THREE.CanvasTexture(toile(512, 512, (c, w, h) => { const P = []; const br = (x, y, a, l, lw, d) => { if (d > 8 || l < 4) return; const x2 = x + Math.cos(a) * l, y2 = y - Math.sin(a) * l; const g = c.createLinearGradient(x, y, x2, y2); g.addColorStop(0, d < 3 ? "#9a2a10" : "#d0501a"); g.addColorStop(1, "#ff8a30"); c.strokeStyle = g; c.lineWidth = lw; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo((x + x2) / 2 + (Math.random() - .5) * l * .3, (y + y2) / 2, x2, y2); c.stroke();
      for (let i = 0; i < 4; i++) P.push([x + (x2 - x) * i / 4, y + (y2 - y) * i / 4, lw]); const n = d < 2 ? 3 : 2; for (let k = 0; k < n; k++) br(x2, y2, a + (k - (n - 1) / 2) * (.38 + Math.random() * .25), l * (.7 + Math.random() * .2), Math.max(1.2, lw * .72), d + 1); };
    c.lineCap = "round"; br(256, 512, Math.PI / 2, 92, 16, 0); for (const [x, y, lw] of P) for (let k = 0; k < 4; k++) { c.fillStyle = Math.random() < .7 ? "rgba(255,236,232,.85)" : "rgba(255,200,120,.9)"; c.beginPath(); c.arc(x + (Math.random() - .5) * (lw + 6), y + (Math.random() - .5) * (lw + 6), .8 + Math.random() * 1.6, 0, 7); c.fill(); } }));
  fanT.colorSpace = THREE.SRGBColorSpace; const gFa = new THREE.PlaneGeometry(2, 2, 8, 8); { const P = gFa.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, .22 * P.getX(i) * P.getX(i)); } gFa.translate(0, 1, 0); gFa.computeVertexNormals();
  // les massifs de roche : des bosses couvertes de petits polypes, pâles, tachées de mauve et de vert
  const rocT = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#d8ccb4"; c.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { c.fillStyle = ["rgba(170,130,190,.35)", "rgba(120,160,110,.35)", "rgba(230,200,160,.4)", "rgba(110,90,80,.3)"][i % 4]; c.beginPath(); c.ellipse(Math.random() * w, Math.random() * h, 8 + Math.random() * 26, 6 + Math.random() * 18, Math.random() * 3, 0, 7); c.fill(); }
    for (let i = 0; i < 1500; i++) { const x = Math.random() * w, y = Math.random() * h; c.strokeStyle = "rgba(90,70,60,.35)"; c.lineWidth = 1; c.beginPath(); c.arc(x, y, 1.5 + Math.random() * 1.5, 0, 7); c.stroke(); } })); rocT.wrapS = rocT.wrapT = THREE.RepeatWrapping; rocT.colorSpace = THREE.SRGBColorSpace;
  const gRo = (() => { const g = new THREE.IcosahedronGeometry(1, 3), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), n = 1 + .16 * Math.sin(x * 3.1 + z * 2.3) * Math.sin(y * 2.7 + x * 1.3) + .06 * Math.sin(x * 9 + y * 7 + z * 8); P.setXYZ(i, x * n, Math.max(-.2, y) * n, z * n); } g.computeVertexNormals(); return g; })();
  const gPl = degrade(nFusion([[new THREE.CylinderGeometry(1, .9, .07, 20), nM4(0, 0, 0)], [new THREE.CylinderGeometry(.7, .6, .06, 18), nM4(.3, .28, .2, .1, 0, .1)]]), .3, .8, 1.1);
  const TY = [[gBr, [0xd8a0ff, 0x80d0ff, 0xffd080, 0xa0ffb0, 0xff9ab0], .9, 1.8, 3], [gMou, [0xff3a9a, 0xd02aff, 0xff6a3a, 0xff2a6a, 0xff8ad0], 1.2, 2.6, 3], [gCe, [0xd8c8a0, 0xb8d890, 0xe0b0c0, 0xc0c8e0], .8, 1.8, 2],
    [gTa, [0xc8b8a0, 0xa8c8b8, 0xe8c8d8], 1, 2, 1], [gTu, [0xffa040, 0xff6080, 0x80c0ff, 0xc080ff], 1, 2, 1], [gAn, [0xc8e8a0, 0xffb0e0, 0xa0e0ff], .9, 1.6, 1.5], [gFa, [0xffffff, 0xffd0e0, 0xfff0a0, 0xe0b0ff, 0xffb090], 1.4, 3.2, 2.5], [gPl, [0xd8c0a8, 0xc8d0b0, 0xe0c0d0], .8, 1.6, 1]];
  const MT = TY.map(() => []), CT = TY.map(() => []), RO = [], tot = TY.reduce((a, b) => a + b[4], 0);
  const massif = (x, z, R) => { const y0 = nSOL(x, z), h = R * (.35 + rnd() * .25), sz = .7 + rnd() * .5; RO.push([nM4(x, y0 - .4, z, 0, rnd() * 6, 0, R, h, R * sz), new THREE.Color().setHSL(.08 + rnd() * .05, .2, .62 + rnd() * .15)]);
    const n = Math.round((PEU ? 9 : 16) * R / 6); for (let i = 0; i < n; i++) { let u = rnd() * tot, k = 0; while (u > TY[k][4]) { u -= TY[k][4]; k++; } const T2 = TY[k], a = rnd() * 6.3, r = Math.sqrt(rnd()) * 1.05, cx = x + Math.cos(a) * r * R, cz = z + Math.sin(a) * r * R * sz;
      const yy = Math.max(nSOL(cx, cz), y0 - .4 + h * Math.max(0, 1 - r * r) * .92) - .12, s = T2[2] + rnd() * (T2[3] - T2[2]), fan = T2[0] === gFa;
      MT[k].push(nM4(cx, yy, cz, fan ? (rnd() - .5) * .3 : (rnd() - .5) * .25, rnd() * 6.3, (rnd() - .5) * .25, s)); CT[k].push(new THREE.Color(T2[1][(rnd() * T2[1].length) | 0]).multiplyScalar(.85 + rnd() * .3)); } };
  for (let i = 0; i < (PEU ? 26 : 46); i++) { const x = 360 + rnd() * 280, P = nAtX(x), sd = rnd() < .5 ? -1 : 1; massif(x, P.z + sd * (9 + rnd() * 60), 3.5 + rnd() * 6); }
  for (let i = 0; i < (PEU ? 5 : 9); i++) { const a = rnd() * 6.3, rr = 60 + rnd() * 150; massif(nCX + Math.cos(a) * rr, nCZ + Math.sin(a) * rr, 3 + rnd() * 4); }
  { const IM = new THREE.InstancedMesh(gRo, std({ map: rocT, roughness: .95 }), RO.length); RO.forEach(([m, c], i) => { IM.setMatrixAt(i, m); IM.setColorAt(i, c); }); G.add(IM); }
  TY.forEach((T2, k) => { if (!MT[k].length) return; const fan = T2[0] === gFa, IM = new THREE.InstancedMesh(T2[0], fan ? new THREE.MeshStandardMaterial({ map: fanT, alphaTest: .35, side: THREE.DoubleSide, roughness: .8, emissive: 0x200804 }) : std({ vertexColors: true, roughness: .62, emissive: T2[0] === gMou ? 0x1a0414 : 0x0a0a10 }), MT[k].length);
    MT[k].forEach((m, i) => { IM.setMatrixAt(i, m); IM.setColorAt(i, CT[k][i]); }); G.add(IM); });
  { const n = PEU ? 140 : 280, IM = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1, 0), std({ roughness: 1, flatShading: true }), n); for (let i = 0; i < n; i++) { const x = -60 + rnd() * 700, z = (rnd() - .5) * 300, s = .8 + rnd() * rnd() * 5; IM.setMatrixAt(i, nM4(x, nSOL(x, z) - s * .3, z, rnd() * 3, rnd() * 3, rnd() * 3, s, s * .6, s)); IM.setColorAt(i, new THREE.Color().setHSL(.08 + rnd() * .06, .15, .25 + rnd() * .2)); } G.add(IM); }
  // les algues géantes : des forêts qui ondulent
  const kelT = new THREE.CanvasTexture(toile(64, 256, (c, w, h) => { c.strokeStyle = "#8a9a40"; c.lineWidth = 3; c.beginPath(); c.moveTo(32, h); c.bezierCurveTo(26, h * .6, 38, h * .3, 32, 0); c.stroke(); for (let y = 10; y < h; y += 14) for (const sg of [-1, 1]) { const g = c.createLinearGradient(32, y, 32 + sg * 28, y - 16); g.addColorStop(0, "#4a7a2a"); g.addColorStop(1, "#a8c860"); c.fillStyle = g; c.beginPath(); c.ellipse(32 + sg * 13, y - 4, 14, 5, sg * -.5, 0, 7); c.fill(); } }));
  const kg = new THREE.PlaneGeometry(1.8, 14, 1, 8); kg.translate(0, 7, 0); const NKE = PEU ? 120 : 280, KEL = new THREE.InstancedMesh(kg, new THREE.MeshStandardMaterial({ map: kelT, alphaTest: .35, side: THREE.DoubleSide, roughness: .9 }), NKE), KD = [];
  for (let i = 0; i < NKE; i++) { const x = -40 + rnd() * 660, z = (rnd() < .5 ? -1 : 1) * (25 + rnd() * 110); KD.push({ x, y: nSOL(x, z) - .3, z, ry: rnd() * 6.3, s: .7 + rnd() * 1.1, ph: rnd() * 6.3 }); } G.add(KEL); KEL.frustumCulled = false;
  // ---------- (10.390) la baleine à bosse, bleu ardoise : le dos sombre tacheté, le ventre clair aux longs plis, les nodosités de la tête, les immenses nageoires pâles, la queue large
  const BAL = new THREE.Group(); { const LGB = 17, pr = []; for (let i = 0; i <= 34; i++) { const u = i / 34, r = Math.max(.02, 2.4 * Math.pow(Math.sin(Math.PI * Math.pow(u, .55)), .8) * (1 - .8 * Math.pow(u, 1.5))); pr.push(new THREE.Vector2(r, (u - .5) * LGB)); }
    const co = new THREE.LatheGeometry(pr, 40); co.rotateZ(Math.PI / 2); { const P = co.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i); let yy = y * (y > 0 ? .82 : 1.0); if (x > 2.5 && y < 0) yy *= 1 + .18 * nSm(2.5, 6, x); P.setY(i, yy); P.setZ(i, P.getZ(i) * .9); } co.computeVertexNormals(); }
    const balT = new THREE.CanvasTexture(toile(512, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, w, 0); g.addColorStop(0, "#3a5070"); g.addColorStop(.25, "#1c2a40"); g.addColorStop(.5, "#3a5070"); g.addColorStop(.62, "#7890a8"); g.addColorStop(.75, "#dfe8f0"); g.addColorStop(.88, "#7890a8"); g.addColorStop(1, "#3a5070"); c.fillStyle = g; c.fillRect(0, 0, w, h);
      for (let i = 0; i < 260; i++) { const x = Math.random() * w, y = Math.random() * h, bas = Math.abs(x / w - .75) < .12; c.fillStyle = bas ? "rgba(60,80,100,.25)" : `rgba(${Math.random() < .5 ? "200,215,230" : "10,18,30"},${.08 + Math.random() * .18})`; c.beginPath(); c.ellipse(x, y, 2 + Math.random() * 12, 2 + Math.random() * 8, Math.random() * 3, 0, 7); c.fill(); }
      c.strokeStyle = "rgba(40,60,85,.55)"; c.lineWidth = 1.6; for (let x = w * .63; x < w * .87; x += 4.2) { c.beginPath(); c.moveTo(x, h); c.lineTo(x + Math.sin(x) * 2, h * .5); c.stroke(); }   // (les longs plis du ventre, de la gorge jusqu'au milieu)
      c.strokeStyle = "#101820"; c.lineWidth = 3; for (const x of [.56, .94]) { c.beginPath(); c.moveTo(w * x, h); c.quadraticCurveTo(w * (x + (x < .7 ? .02 : -.02)), h * .9, w * x, h * .8); c.stroke(); }   // (la bouche)
      for (let i = 0; i < 60; i++) { c.fillStyle = "rgba(170,185,200,.55)"; c.beginPath(); c.arc(w * (.15 + Math.random() * .2), h * (.86 + Math.random() * .14), 2 + Math.random() * 2.5, 0, 7); c.fill(); } }));   // (les nodosités sur la tête)
    balT.colorSpace = THREE.SRGBColorSpace; BAL.add(new THREE.Mesh(co, std({ map: balT, roughness: .45, metalness: .05 })));
    for (const sz of [-1, 1]) { const oe = new THREE.Mesh(new THREE.SphereGeometry(.17, 12, 8), new THREE.MeshStandardMaterial({ color: 0x080a10, roughness: .1 })); oe.position.set(5.6, -.45, sz * 1.9); BAL.add(oe); }
    const mN = std({ color: 0x8a9cb2, roughness: .45, emissive: 0x0c1420 }), NG = [];
    for (const sz of [-1, 1]) { const s = new THREE.Shape(); s.moveTo(-.9, 0); for (let i = 1; i <= 10; i++) { const u = i / 10; s.lineTo(.5 * Math.sin(u * 2.4) + (i % 2 ? .12 : 0), -5.8 * u); } s.quadraticCurveTo(-.8, -3.2, -1.6, 0); const ge = new THREE.ExtrudeGeometry(s, { depth: .12, bevelEnabled: true, bevelThickness: .1, bevelSize: .12, bevelSegments: 3, curveSegments: 10 }); ge.translate(0, 0, -.06); ge.rotateX(-Math.PI / 2); if (sz < 0) ge.scale(1, 1, -1); ge.computeVertexNormals();
      const n = new THREE.Group(); n.position.set(3.4, -1.3, sz * 1.5); n.add(new THREE.Mesh(ge, mN)); n.userData = { sz }; BAL.add(n); NG.push(n); }
    { const s = new THREE.Shape(); s.moveTo(.9, -.35); s.lineTo(.8, 0); s.quadraticCurveTo(-.2, .4, -.7, .9); s.lineTo(-1.0, -.35); const dg = new THREE.ExtrudeGeometry(s, { depth: .1, bevelEnabled: true, bevelThickness: .08, bevelSize: .08, bevelSegments: 2 }); dg.translate(0, 0, -.05); const d = new THREE.Mesh(dg, std({ color: 0x243450, roughness: .5 })); d.position.set(-3.8, .5, 0); /* (posée sur le dos, sa base enfoncée dans le corps) */ BAL.add(d); }
    const qu = new THREE.Group(); qu.position.x = -8.2; BAL.add(qu); const sq = new THREE.Shape(); sq.moveTo(.4, 0); sq.quadraticCurveTo(-.8, 1.6, -1.6, 3.6); for (let i = 0; i <= 8; i++) { const u = i / 8; sq.lineTo(-2.1 + .5 * Math.sin(u * Math.PI) + (i % 2 ? .12 : 0), 3.6 - 7.2 * u); } sq.quadraticCurveTo(-.8, -1.6, .4, 0);
    const qg = new THREE.ShapeGeometry(sq, 12); qg.rotateX(Math.PI / 2); qu.add(new THREE.Mesh(qg, std({ color: 0x2a3a52, side: THREE.DoubleSide, roughness: .5 }))); BAL.userData = { qu, NG }; BAL.scale.setScalar(1.6); BAL.visible = false; G.add(BAL); }
  S.BAL = BAL;
  // ---------- les raies mantas
  // (10.393) les raies mantas : une seule pièce souple (le corps et les grandes ailes), qui ondule en battant ; le dos noir aux épaules blanches, les deux cornes devant la bouche
  const mantas = []; { const manT = new THREE.CanvasTexture(toile(512, 256, (c, w, h) => { c.fillStyle = "#1a1f2a"; c.fillRect(0, 0, w, h); const g2 = c.createRadialGradient(w * .5, h * .5, 10, w * .5, h * .5, w * .5); g2.addColorStop(0, "rgba(60,70,90,.6)"); g2.addColorStop(1, "rgba(0,0,0,0)"); c.fillStyle = g2; c.fillRect(0, 0, w, h);
      c.fillStyle = "rgba(235,240,245,.9)"; for (const sg of [-1, 1]) { c.beginPath(); c.moveTo(w * .62, h * .5 + sg * h * .08); c.quadraticCurveTo(w * .5, h * .5 + sg * h * .38, w * .3, h * .5 + sg * h * .3); c.quadraticCurveTo(w * .45, h * .5 + sg * h * .2, w * .62, h * .5 + sg * h * .08); c.fill(); }
      for (let k = 0; k < 120; k++) { c.fillStyle = `rgba(200,210,230,${Math.random() * .08})`; c.beginPath(); c.arc(Math.random() * w, Math.random() * h, 2 + Math.random() * 8, 0, 7); c.fill(); } }));
    manT.colorSpace = THREE.SRGBColorSpace;
    const NX = 40, NZ = 30, geo = new THREE.BufferGeometry(), P = [], UV = [], IX = [];
    const demi = (u) => { const x = u; if (x < .18) return .55 * Math.sqrt(x / .18) + .05; return Math.max(0, 3.6 * Math.pow(Math.sin(Math.PI * Math.min(1, (x - .1) / .75)), .7) * (1 - .55 * Math.max(0, x - .55) / .45)); };
    for (let a = 0; a <= NX; a++) { const u = a / NX, x = 1.7 - u * 3.4, wv = Math.max(.12, demi(u)); for (let b = 0; b <= NZ; b++) { const v = b / NZ * 2 - 1, z = v * wv, ep = .32 * (1 - v * v) * Math.sin(Math.PI * Math.min(1, u * 1.15)) * (wv > .5 ? 1 : .4);
        P.push(x, ep * .6 - .2 * Math.abs(v) * Math.abs(v) * wv * .3, z); UV.push(u, b / NZ); } }
    for (let a = 0; a < NX; a++) for (let b = 0; b < NZ; b++) { const i0 = a * (NZ + 1) + b, i1 = i0 + NZ + 1; IX.push(i0, i1, i0 + 1, i1, i1 + 1, i0 + 1); }
    geo.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); geo.setAttribute("uv", new THREE.Float32BufferAttribute(UV, 2)); geo.setIndex(IX); geo.computeVertexNormals();
    for (let k = 0; k < 4; k++) { const g = new THREE.Group(), U = { value: 0 }, mm = new THREE.MeshStandardMaterial({ map: manT, side: THREE.DoubleSide, roughness: .55, metalness: .05, emissive: 0x2a3446, emissiveIntensity: .8, color: 0xb8c4d4 });
      mm.onBeforeCompile = (sh) => { sh.uniforms.uFl = U; sh.vertexShader = "uniform float uFl;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nfloat az = abs(position.z); transformed.y += uFl * az * az * .28 - uFl * .1 * az + sin(az * 1.3 - uFl * 2.0) * .06 * az;"); };
      g.add(new THREE.Mesh(geo, mm)); for (const sz of [-1, 1]) { const co = new THREE.Mesh(new THREE.CapsuleGeometry(.07, .45, 4, 8), mm); co.position.set(1.85, .02, sz * .32); co.rotation.set(sz * .5, 0, Math.PI / 2 - .25); g.add(co); }
      const q = new THREE.Mesh(new THREE.CylinderGeometry(.02, .06, 2.4, 6), mm); q.rotation.z = Math.PI / 2; q.position.x = -2.8; g.add(q);
      g.scale.setScalar(1.6 + k * .35); g.visible = false; G.add(g); mantas.push({ g, U, k, aG: { rotation: {} }, aD: { rotation: {} } }); } }
  // (et leur sillage : des paillettes de couleur qui scintillent, lâchées par le bout des ailes)
  S.mantas = mantas;
  // ---------- les requins-marteaux, qui tournent au-dessus de la cité
  const REQ = []; { const NRQ = PEU ? 7 : 14, MOD = [0, 1, 2].map(() => nRequin());   /* (10.406 : plus nombreux ; un petit banc qui tourne ensemble, et des solitaires) */
    for (let k = 0; k < NRQ; k++) { const md = MOD[k % 3], h = new THREE.Group(), m = md.g.clone(); m.rotation.y = Math.PI / 2; h.add(m); h.scale.setScalar(.85 + ((k * 7) % 5) * .12); G.add(h);
      const banc = k < (PEU ? 4 : 8); REQ.push({ g: h, U: md.U, r: banc ? 92 + (k % 4) * 3.5 + Math.floor(k / 4) * 2 : 70 + k * 13, y: banc ? -30 + (k % 3) * 2.2 : -44 + (k % 4) * 6, ph: banc ? .9 + k * .055 : k * 1.7, v: banc ? .045 : .035 + (k % 3) * .008, o: k * 1.3 }); } }
  S.REQ = REQ;
  // ---------- la baudroie
  const BA = new THREE.Group(); { const peau = new THREE.CanvasTexture(toile(256, 128, (c, w, h) => { c.fillStyle = "#3a3430"; c.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { c.fillStyle = Math.random() < .5 ? "rgba(20,16,14,.6)" : "rgba(110,96,84,.5)"; c.beginPath(); c.arc(Math.random() * w, Math.random() * h, 1 + Math.random() * 5, 0, 7); c.fill(); } }));
    const mp = std({ map: peau, roughness: .9 }), md = new THREE.MeshStandardMaterial({ color: 0xe8e0d0, roughness: .3, emissive: 0x302820 }), mg = new THREE.MeshBasicMaterial({ color: 0x14040a });
    const corps = new THREE.Mesh(new THREE.SphereGeometry(2.2, 24, 16), mp); corps.scale.set(1.25, .95, 1); BA.add(corps); const gu = new THREE.Mesh(new THREE.CircleGeometry(1.7, 20), mg); gu.position.set(-2.55, -.25, 0); gu.rotation.y = -Math.PI / 2; gu.scale.y = .62; BA.add(gu);
    const mach = new THREE.Group(); mach.position.set(-1.2, -.6, 0); BA.add(mach); const mb = new THREE.Mesh(new THREE.SphereGeometry(1.9, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), mp); mb.scale.set(1.15, .7, 1); mb.position.x = -.6; mach.add(mb);
    for (let i = 0; i < 16; i++) { const a = (i / 15 - .5) * 2.6, dh = new THREE.Mesh(new THREE.ConeGeometry(.09, .55 + (i % 3) * .25, 5), md); dh.position.set(-2.55 + Math.abs(Math.sin(a)) * .5, .22, Math.sin(a) * 1.5); dh.rotation.z = Math.PI; BA.add(dh); const db = new THREE.Mesh(new THREE.ConeGeometry(.08, .45 + (i % 2) * .3, 5), md); db.position.set(-1.85 + Math.abs(Math.sin(a)) * .45, -.05, Math.sin(a) * 1.4); mach.add(db); }
    for (const sg of [-1, 1]) { const oe = new THREE.Mesh(new THREE.SphereGeometry(.22, 12, 8), new THREE.MeshStandardMaterial({ color: 0x9ab0c0, roughness: .1, emissive: 0x203040 })); oe.position.set(-1.6, 1.1, sg * 1.05); BA.add(oe); const ne = new THREE.Mesh(new THREE.ConeGeometry(.9, 1.6, 3), mp); ne.scale.z = .15; ne.position.set(.4, -.6, sg * 1.9); ne.rotation.set(sg * 1.2, 0, -1.9); BA.add(ne); }
    const qu = new THREE.Mesh(new THREE.ConeGeometry(1.2, 1.8, 4), mp); qu.scale.z = .2; qu.position.set(3.3, 0, 0); qu.rotation.z = -Math.PI / 2; BA.add(qu);
    const cur = new THREE.QuadraticBezierCurve3(new THREE.Vector3(-1.2, 1.9, 0), new THREE.Vector3(-2.4, 4.2, 0), new THREE.Vector3(-4.4, 2.6, 0)); BA.add(new THREE.Mesh(new THREE.TubeGeometry(cur, 16, .05, 5), mp));
    const lan = new THREE.Mesh(new THREE.SphereGeometry(.26, 12, 8), new THREE.MeshBasicMaterial({ color: 0xc8fff8 })); lan.position.set(-4.4, 2.4, 0); BA.add(lan); BA.userData = { mach, lan }; BA.scale.setScalar(1.6); G.add(BA); }
  S.BA = BA; S.lanP = new THREE.Vector3(); S.lanH = halo(S.lanP, 7, 0x8afff0, 0);
  nAtlantide(G, S, PEU, halo, std);
  nKraken(G, S, halo, std);
  // ---------- les nuages de particules
  const nuage = (n, taille, add = true, att = false) => { const geo = new THREE.BufferGeometry(), pos = new Float32Array(n * 3).fill(-9999), col = new Float32Array(n * 3); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
    const m = new THREE.Points(geo, new THREE.PointsMaterial({ size: att ? taille : taille * Math.min(2, devicePixelRatio || 1), sizeAttenuation: att, map: PT, vertexColors: true, transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, fog: false })); m.frustumCulled = false; G.add(m); return { m, pos, col, geo, n }; };
  S.NEI = nuage(PEU ? 500 : 1200, 2.6); for (let i = 0; i < S.NEI.n; i++) { S.NEI.pos.set([(rnd() - .5) * 80, (rnd() - .5) * 46, (rnd() - .5) * 80], i * 3); S.NEI.col.set([.75, .9, 1], i * 3); }
  S.REV = nuage(PEU ? 500 : 1300, 3.4); for (let i = 0; i < S.REV.n; i++) { S.REV.pos.set([(rnd() - .5) * 90, (rnd() - .5) * 50, (rnd() - .5) * 90], i * 3); }   // (la poussière de rêve : des paillettes de couleur qui scintillent parmi les méduses)
  S.BIO = nuage(PEU ? 400 : 900, 4); for (let i = 0; i < S.BIO.n; i++) { const x = 600 + rnd() * 200, z = (rnd() - .5) * 120; S.BIO.pos.set([x, -40 - rnd() * 60, z], i * 3); S.BIO.col.set([[.3, 1, .9], [.4, .6, 1], [1, .4, .8], [.7, .5, 1]][i % 4], i * 3); }
  // (10.393) les abysses s'illuminent : des créatures de lumière violettes, vertes et rouges, grosses et petites, qui pulsent dans le noir, et trois lueurs colorées qui accompagnent le Nautilus
  const ABC = [[.75, .25, 1], [.2, 1, .45], [1, .18, .3], [.5, .3, 1], [.3, 1, .8]];
  S.ABY = nuage(PEU ? 260 : 600, 2.8, true, true); for (let i = 0; i < S.ABY.n; i++) { const x = 590 + rnd() * 230, z = (rnd() - .5) * 140; S.ABY.pos.set([x, nSOL(x, z) + 2 + rnd() * 70, z], i * 3); }
  S.ABY2 = nuage(PEU ? 40 : 90, 16, true, true); for (let i = 0; i < S.ABY2.n; i++) { const x = 600 + rnd() * 210, z = (rnd() - .5) * 110; S.ABY2.pos.set([x, nSOL(x, z) + 4 + rnd() * 55, z], i * 3); }
  S.ABL = [0x9a40ff, 0x30ff70, 0xff3050].map(c => { const l = new THREE.PointLight(c, 0, 45, 1.2); G.add(l); return l; });
  S.MTR = nuage(PEU ? 240 : 480, .7, true, true); S.MTR.age = new Float32Array(S.MTR.n).fill(9); S.MTR.i = 0;
  S.ENC = nuage(PEU ? 60 : 110, 14, false, true); S.BUL = nuage(PEU ? 140 : 260, 4); S.ETI = nuage(PEU ? 160 : 300, 7);
  const raiT = new THREE.CanvasTexture(toile(64, 256, (x) => { const gr = x.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "rgba(255,255,255,.95)"); gr.addColorStop(.6, "rgba(255,255,255,.35)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 256); const h = x.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,1)"); h.addColorStop(.5, "rgba(0,0,0,0)"); h.addColorStop(1, "rgba(0,0,0,1)"); x.globalCompositeOperation = "destination-out"; x.fillStyle = h; x.fillRect(0, 0, 64, 256); }));
  S.RAIS = []; for (let i = 0; i < (PEU ? 12 : 22); i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(5 + rnd() * 12, 150), new THREE.MeshBasicMaterial({ map: raiT, color: 0xd8fff4, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); m.userData = { a: rnd() * 6.3, r: 15 + rnd() * 120, ph: rnd() * 6 }; m.rotation.set(0, rnd() * 3, .22 + rnd() * .12); G.add(m); S.RAIS.push(m); }

  // ---------- l'animation
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), V = new THREE.Vector3(), V2 = new THREE.Vector3(), S1 = new THREE.Vector3(), CC = new THREE.Color(), mx = new THREE.Matrix4(), mxA = new THREE.Matrix4(), axeA = new THREE.Vector3(), axeB = new THREE.Vector3();
  S.anime = (t, dt, cam, camQ, N, T, P) => {   // N : le Nautilus ; T : sa direction ; P : { rais, cau, neige, reve, bio, surf, soleil }
    ciel.position.copy(cam); S.cau.offset.set(t * .02, t * .013); sol2.material.opacity = P.cau; surf.material.opacity = P.surf; surf.visible = P.surf > .01; surf.position.x = cam.x; surf.position.z = cam.z; S.surfT.offset.set(t * .01, t * .007);
    soleil.position.set(cam.x + 40, cam.y + 150, cam.z - 30); soleil.material.opacity = P.soleil;
    S.RAIS.forEach((m, i) => { const u = m.userData; m.position.set(cam.x + Math.cos(u.a + t * .01) * u.r, Math.max(cam.y + 30, nSOL(cam.x, cam.z) + 60), cam.z + Math.sin(u.a + t * .01) * u.r); m.material.opacity = P.rais * (.1 + .07 * Math.sin(t * .5 + u.ph)); });
    const wrap = (Nn, w, h) => { const A = Nn.pos; for (let i = 0; i < Nn.n; i++) { let x = A[i * 3], y = A[i * 3 + 1], z = A[i * 3 + 2]; if (x - cam.x > w) x -= 2 * w; else if (x - cam.x < -w) x += 2 * w; if (y - cam.y > h) y -= 2 * h; else if (y - cam.y < -h) y += 2 * h; if (z - cam.z > w) z -= 2 * w; else if (z - cam.z < -w) z += 2 * w; A[i * 3] = x; A[i * 3 + 1] = y; A[i * 3 + 2] = z; } Nn.geo.attributes.position.needsUpdate = true; };
    { const A = S.NEI.pos; for (let i = 0; i < S.NEI.n; i++) A[i * 3 + 1] -= dt * .25; wrap(S.NEI, 40, 23); S.NEI.m.material.opacity = P.neige; }
    if (P.reve > .01) { wrap(S.REV, 45, 25); const C2 = S.REV.col; for (let i = 0; i < S.REV.n; i++) { const k = Math.max(0, Math.sin(t * (1.5 + (i % 7) * .4) + i)), h = (i * .137 + t * .02) % 1; CC.setHSL(h, .8, .6); C2[i * 3] = CC.r * k; C2[i * 3 + 1] = CC.g * k; C2[i * 3 + 2] = CC.b * k; } S.REV.geo.attributes.color.needsUpdate = true; } S.REV.m.material.opacity = P.reve; S.REV.m.visible = P.reve > .01;
    S.BIO.m.material.opacity = P.bio * (.7 + .3 * Math.sin(t * 2)); S.BIO.m.visible = P.bio > .01;
    { const on = P.bio > .01; S.ABY.m.visible = S.ABY2.m.visible = on; S.ABL.forEach((l, k) => { l.visible = on; l.intensity = P.bio * (90 + 30 * Math.sin(t * (1.3 + k * .4) + k * 2)); const a2 = t * .35 + k * 2.1; l.position.set(N.x + Math.cos(a2) * 16, N.y + 4 + Math.sin(t * .7 + k) * 5, N.z + Math.sin(a2) * 16); });
      if (on) for (const [Nn, sp] of [[S.ABY, 1], [S.ABY2, .5]]) { const C2 = Nn.col; for (let i = 0; i < Nn.n; i++) { const c = ABC[i % 5], k = P.bio * Math.pow(.5 + .5 * Math.sin(t * sp * (1.2 + (i % 9) * .35) + i * 1.7), 2); C2[i * 3] = c[0] * k; C2[i * 3 + 1] = c[1] * k; C2[i * 3 + 2] = c[2] * k; } Nn.geo.attributes.color.needsUpdate = true; } }
    // les méduses : elles pulsent, changent doucement de couleur, s'illuminent et s'écartent quand le Nautilus passe
    axeA.copy(T).multiplyScalar(13).add(N); axeB.copy(T).multiplyScalar(-13).add(N); let o = 0; const E = ETO;
    MED.forEach((m, i) => { const d = m.b.distanceTo(cam), f = d > 150 ? 0 : 1 - nSm(90, 150, d), pu = Math.sin(t * 1.6 + m.ph), nfil = NF * NS + NBR * NS;
      // s'écarter : la distance au corps du Nautilus (un segment de la poupe à la proue)
      V.subVectors(m.b, axeB); const L2 = 26 * 26, u = Math.max(0, Math.min(1, V.dot(V2.subVectors(axeA, axeB)) / L2)); V2.multiplyScalar(u).add(axeB); V.subVectors(m.p, V2); const dn = V.length(), R = 6 + m.s * 1.3;
      if (dn < R + 6) { V.normalize(); m.d.addScaledVector(V, (R + 6 - dn) * dt * 2.4); } m.d.multiplyScalar(1 - dt * .04); m.eclat += ((dn < R + 14 ? 1 : 0) - m.eclat) * Math.min(1, dt * 1.5);
      m.p.copy(m.b).add(m.d); m.p.y += Math.sin(t * m.v + m.ph) * 1.6 * (m.s > 5 ? 2 : 1); m.p.x += Math.sin(t * .2 + m.ph) * 1.2;
      if (f <= 0) { if (m.f0 > 0) { m4.makeScale(0, 0, 0); capM.setMatrixAt(i, m4); corM.setMatrixAt(i, m4); fC.fill(0, o, o + nfil * 6); } m.f0 = 0; m.h.k = m.h2.k = 0; o += nfil * 6; return; } m.f0 = f;
      m.c2.copy(m.col).offsetHSL(Math.sin(t * .15 + m.ph) * .06, 0, 0); const br = f * (.6 + .3 * (pu * .5 + .5) + m.eclat * 1.1);
      m.h.c.copy(m.c2); m.h.k = br * .55; m.h2.c.copy(m.c2); m.h2.k = br * (m.s > 5 ? .22 : .12);
      CC.copy(m.c2).multiplyScalar(br); S1.set(m.s * (1 + pu * .09), m.s * (.8 - pu * .14), m.s * (1 + pu * .09)); m4.compose(m.p, q.identity(), S1); capM.setMatrixAt(i, m4); capM.setColorAt(i, CC);
      V.copy(m.p); V.y += m.s * .35; S1.setScalar(m.s); m4.compose(V, q, S1); corM.setMatrixAt(i, m4); corM.setColorAt(i, CC.copy(m.c2).lerp(new THREE.Color(1, 1, 1), .5).multiplyScalar(br * 1.2));
      const cr = m.c2.r, cg = m.c2.g, cb = m.c2.b;
      for (let k = 0; k < NF; k++) { const a = k / NF * Math.PI * 2, r0 = m.s * .95; let px = m.p.x + Math.cos(a) * r0, py = m.p.y + m.s * .05, pz = m.p.z + Math.sin(a) * r0;
        for (let j = 0; j < NS; j++) { const w = j + 1, nx = m.p.x + Math.cos(a) * r0 * (1 - w * .05) + Math.sin(t * 1.8 + w * .6 + a) * .1 * w * m.s - m.d.x * .02 * w, ny = py - m.s * .55, nz = m.p.z + Math.sin(a) * r0 * (1 - w * .05) + Math.cos(t * 1.5 + w * .5 + a) * .1 * w * m.s, fa = br * (1 - j / NS) * .75;
          fP.set([px, py, pz, nx, ny, nz], o); fC.set([cr * fa, cg * fa, cb * fa, cr * fa * .85, cg * fa * .85, cb * fa * .85], o); o += 6; px = nx; py = ny; pz = nz; }
        if (E && rnd() < dt * .6 * f) { const ii = (E.i = (E.i + 1) % E.n); E.pos.set([px, py, pz], ii * 3); E.col.set([cr, cg, cb], ii * 3); E.v[ii] = 1; } }
      for (let k = 0; k < NBR; k++) { const a = k / NBR * Math.PI * 2 + .4; let px = m.p.x, py = m.p.y + m.s * .1, pz = m.p.z;
        for (let j = 0; j < NS; j++) { const w = j + 1, rr = m.s * (.18 + .12 * Math.sin(w * 1.3 + t * 2 + k)), nx = m.p.x + Math.cos(a + w * .5) * rr, ny = py - m.s * .32, nz = m.p.z + Math.sin(a + w * .5) * rr, fa = br * (1 - j / NS) * 1.1;
          fP.set([px, py, pz, nx, ny, nz], o); fC.set([.6 * fa + cr * fa * .5, .6 * fa + cg * fa * .5, .6 * fa + cb * fa * .5, cr * fa, cg * fa, cb * fa], o); o += 6; px = nx; py = ny; pz = nz; } } });
    capM.instanceMatrix.needsUpdate = corM.instanceMatrix.needsUpdate = true; capM.instanceColor.needsUpdate = corM.instanceColor.needsUpdate = true; fG.attributes.position.needsUpdate = fG.attributes.color.needsUpdate = true;
    { const A = E.pos, C3 = E.col; for (let i = 0; i < E.n; i++) { if (E.v[i] <= 0) continue; E.v[i] -= dt * .4; A[i * 3 + 1] -= dt * .8; const k = Math.max(0, E.v[i]) * (.6 + .4 * Math.sin(t * 9 + i)); if (E.v[i] <= 0) A[i * 3 + 1] = -9999; C3[i * 3] *= .995; C3[i * 3 + 1] *= .995; C3[i * 3 + 2] *= .995; } E.geo.attributes.position.needsUpdate = E.geo.attributes.color.needsUpdate = true; }
    // les bancs de poissons
    BANCS.forEach(b => { V.set(b.a.x + Math.sin(t * .13 + b.a.x) * 10, b.a.y + Math.sin(t * .2 + b.a.x) * 3, b.a.z + Math.cos(t * .11 + b.a.x) * 12); V2.copy(V).add(b.d).sub(N); const dn = V2.length(); if (dn < 20) b.d.addScaledVector(V2.normalize(), (20 - dn) * dt * 1.2); b.d.multiplyScalar(1 - dt * .12); b.c.copy(V).add(b.d); });
    for (let i = 0; i < NPO; i++) { const d = PD[i], b = BANCS[d.b], F = IMF[d.sp]; if (b.c.distanceTo(cam) > 140) { m4.makeScale(0, 0, 0); F.C.setMatrixAt(d.k, m4); F.Q.setMatrixAt(d.k, m4); continue; } const hb = d.b * 2.4 + .3 * Math.sin(t * .1 + d.b), fr = ((d.ph / 6.3 + t * d.v * .08) % 1 + 1) % 1, al = (fr - .5) * 44, lat = (d.r - 5) * 1.4, sc = b.sc * d.s * Math.min(1, Math.sin(Math.PI * fr) * 4);   /* (10.393 : le banc nage droit devant, tous dans le même sens, la tête la première) */
      V.set(b.c.x + Math.cos(hb) * al + Math.sin(hb) * lat, b.c.y + d.y + Math.sin(t * 1.1 + i) * .3, b.c.z - Math.sin(hb) * al + Math.cos(hb) * lat); e.set(0, hb + Math.sin(t * 2.2 + i) * .08, Math.sin(t * 2 + i) * .06); q.setFromEuler(e); S1.setScalar(sc); m4.compose(V, q, S1); F.C.setMatrixAt(d.k, m4);
      m4.multiply(mxA.makeTranslation(-.88, 0, 0)).multiply(mx.makeRotationY(Math.sin(t * 9 + i) * .45)).multiply(mxA.makeTranslation(.88, 0, 0)); F.Q.setMatrixAt(d.k, m4); }   // (la queue bat autour de sa base)
    for (const F of IMF) F.C.instanceMatrix.needsUpdate = F.Q.instanceMatrix.needsUpdate = true;
    for (let i = 0; i < NKE; i++) { const k = KD[i]; if (Math.abs(k.x - cam.x) > 160) { m4.makeScale(0, 0, 0); KEL.setMatrixAt(i, m4); continue; } e.set(Math.sin(t * .8 + k.ph) * .1, k.ry, Math.sin(t * .6 + k.ph) * .08); q.setFromEuler(e); V.set(k.x, k.y, k.z); S1.setScalar(k.s); m4.compose(V, q, S1); KEL.setMatrixAt(i, m4); } KEL.instanceMatrix.needsUpdate = true;
    REQ.forEach(r => { const a = r.ph + t * r.v; r.g.position.set(nCX + Math.cos(a) * r.r, r.y + Math.sin(t * .3 + r.o) * 2, nCZ + Math.sin(a) * r.r); r.g.rotation.set(0, -a - Math.PI / 2, Math.sin(t * .5 + r.o) * .06 - .12); r.g.visible = cam.x > 700; }); for (let i = 0; i < 3; i++) { const R2 = REQ[i]; if (R2) R2.U.uPh.value = t * 3.4 + i * 2.1; }   /* (la tête dans le sens de la nage, enfin ; le corps qui ondule de côté) */
    if (S.animeVille) S.animeVille(t, dt, cam);
    let nh = 0, cov = 0; const COVMAX = PEU ? 5 : 14; for (const h of HAL) { if (h.k <= .01) continue; const d = h.p.distanceTo(cam); if (d > 260) continue; let f = 1 - nSm(150, 260, d); f *= nSm(h.s * .12, h.s * .55, d); if (f * h.k < .02) continue; const cv = Math.min(4, (h.s / Math.max(d, .5)) ** 2); if (cv > .3 && cov + cv > COVMAX) continue; cov += cv;   /* (10.401 : un halo qu'on traverse s'efface, et l'on borne la surface d'écran couverte : sur téléphone, la carte graphique lâchait dans le royaume des méduses) */ S1.setScalar(h.s); m4.compose(h.p, camQ, S1); halM.setMatrixAt(nh, m4); halM.setColorAt(nh, CC.copy(h.c).multiplyScalar(h.k * f)); if (++nh >= halM.instanceMatrix.count) break; }
    halM.count = nh; halM.instanceMatrix.needsUpdate = true; if (halM.instanceColor) halM.instanceColor.needsUpdate = true; };
  return S; }

/* l'ATLANTIDE : une cité ronde, immense, en marbre bleuté et en or. La porte monumentale, la gardienne au trident,
   le mur d'enceinte et ses tours, l'anneau des temples à frontons, la grande colonnade, la terrasse, les rotondes dorées,
   le grand escalier, l'acropole et la tour de lumière ; des ruines, des arches effondrées, des cristaux et des braseros. */
function nAtlantide(G, S, PEU, halo, std) {
  const rnd = Math.random, CX = nCX, CZ = nCZ, Y0 = -80;
  const marT = new THREE.CanvasTexture(toile(512, 512, (c, w, h) => { c.fillStyle = "#e4ecf0"; c.fillRect(0, 0, w, h); for (let i = 0; i < 2600; i++) { c.fillStyle = `rgba(${150 + rnd() * 60},${170 + rnd() * 50},${190 + rnd() * 40},${.08 + rnd() * .12})`; c.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 8, 2 + rnd() * 8); }
    c.lineCap = "round"; for (let i = 0; i < 26; i++) { c.strokeStyle = `rgba(90,120,150,${.15 + rnd() * .3})`; c.lineWidth = .6 + rnd() * 1.6; c.beginPath(); let x = rnd() * w, y = rnd() * h; c.moveTo(x, y); for (let k = 0; k < 9; k++) { x += (rnd() - .4) * 60; y += (rnd() - .5) * 40; c.lineTo(x, y); } c.stroke(); }
    for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(60,110,90,${.08 + rnd() * .15})`; c.beginPath(); c.ellipse(rnd() * w, rnd() * h, 6 + rnd() * 30, 3 + rnd() * 12, rnd() * 3, 0, 7); c.fill(); } }));
  marT.wrapS = marT.wrapT = THREE.RepeatWrapping; marT.anisotropy = 4;
  const mMar = std({ map: marT, color: 0xa6c0d2, roughness: .5, emissive: 0x06121e, emissiveIntensity: 1 }), mMar2 = std({ map: marT, color: 0x7894a8, roughness: .8, emissive: 0x030a12 });
  const mOr = new THREE.MeshStandardMaterial({ color: 0xffcf6a, metalness: .85, roughness: .26, emissive: 0x8a5a10, emissiveIntensity: .7 });
  const mLum = new THREE.MeshBasicMaterial({ color: 0xffe2a0, fog: false }), mCri = std({ color: 0x8afff4, emissive: 0x30d8e8, emissiveIntensity: 1.6, roughness: .1, transparent: true, opacity: .9 });
  const LM = [], LM2 = [], LO = [], LL = [], COL = [], COLB = [];   // (les morceaux à fusionner : marbre, marbre usé, or, lumière ; les colonnes entières, les colonnes brisées)
  const F = (x, y, z, ry, s = 1) => { const B = nM4(x, y, z, 0, ry, 0, s); return (lx, ly, lz, rx = 0, rY = 0, rz = 0, sx = 1, sy, sz) => B.clone().multiply(nM4(lx, ly, lz, rx, rY, rz, sx, sy, sz)); };
  const box = (L, w, h, d, m) => L.push([new THREE.BoxGeometry(w, h, d), m]);
  // la colonne cannelée (10 m de haut à l'échelle 1)
  const fut = new THREE.CylinderGeometry(.62, .72, 8.4, 24, 6); { const P = fut.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), a = Math.atan2(z, x), k = 1 - .07 * (.5 + .5 * Math.cos(a * 12)); P.setX(i, x * k); P.setZ(i, z * k); } }
  const colG = nFusion([[fut, nM4(0, 4.9, 0)], [new THREE.BoxGeometry(1.8, .5, 1.8), nM4(0, .25, 0)], [new THREE.CylinderGeometry(.86, .9, .25, 20), nM4(0, .62, 0)], [new THREE.CylinderGeometry(.92, .64, .55, 20), nM4(0, 9.3, 0)], [new THREE.BoxGeometry(1.95, .45, 1.95), nM4(0, 9.8, 0)]]);
  const colB = nFusion([[new THREE.CylinderGeometry(.62, .72, 4, 24, 1), nM4(0, 2.6, 0)], [new THREE.BoxGeometry(1.8, .5, 1.8), nM4(0, .25, 0)], [new THREE.CylinderGeometry(.62, .62, .8, 7), nM4(.1, 4.7, 0, .3, 0, .25)]]);
  const colonne = (m4, brisee) => (brisee ? COLB : COL).push(m4);
  // ---------- le temple à fronton (face vers +x local) ; ruine : des colonnes tombées, le toit à moitié effondré
  const temple = (x, z, ry, w, d, s, ruine) => { const y = Math.min(nSOL(x, z), nSOL(x + 8, z), nSOL(x - 8, z)) - .4, f = F(x, y, z, ry, s), H = 10; (S.TEMPLES = S.TEMPLES || []).push({ x, z, y, ry, w, d, s, ruine: !!ruine });
    for (let k = 0; k < 3; k++) LM.push([new THREE.BoxGeometry(d + 6 - k * 1.5, 1.2, w + 6 - k * 1.5), f(0, -1.2 + k * .8 + .6, 0)]);
    const base = 1.6, nx = Math.max(4, Math.round(d / 3.2)), nz = Math.max(4, Math.round(w / 3.2));
    for (let i = 0; i <= nx; i++) for (let j = 0; j <= nz; j++) { if (i && i < nx && j && j < nz) continue; const lx = -d / 2 + d * i / nx, lz = -w / 2 + w * j / nz, br = ruine && rnd() < .35;
      if (ruine && !br && rnd() < .12) continue; colonne(f(lx, base, lz, 0, rnd() * 3, 0, 1, br ? .6 + rnd() * .6 : 1, 1), br); }
    LM2.push([new THREE.BoxGeometry(d * .62, 9, w * .56), f(-d * .06, base + 4.5, 0)]); LL.push([new THREE.PlaneGeometry(2.6, 6), f(d * .25 + .02, base + 3, 0, 0, Math.PI / 2)]);   // (la cella ; sa porte qui brille)
    const ent = f(0, base + H + .7, 0); const sh = new THREE.Shape(); sh.moveTo(-w / 2 - 1, 0); sh.lineTo(w / 2 + 1, 0); sh.lineTo(0, w * .26); sh.closePath(); const fr = new THREE.ExtrudeGeometry(sh, { depth: d + 2, bevelEnabled: false }); fr.translate(0, 0, -(d + 2) / 2); fr.rotateY(Math.PI / 2);
    if (!ruine) { LM.push([new THREE.BoxGeometry(d + 2, 1.4, w + 2), ent]); LM.push([fr, f(0, base + H + 1.4, 0)]); LO.push([new THREE.BoxGeometry(.25, .5, w + 2.2), f(d / 2 + 1.05, base + H + .9, 0)]);
      for (const sx of [-1, 1]) LO.push([new THREE.SphereGeometry(.8, 10, 8), f(sx * (d / 2 + 1), base + H + 1.4 + w * .26, 0)]); }
    else { LM2.push([new THREE.BoxGeometry(d * .55 + 2, 1.4, w + 2), f(d * .22, base + H + .7, 0)]); LM2.push([fr.clone().scale(.5, 1, 1), f(d * .2 + 1, base + H + 1.4, 0, 0, 0, .06)]);   // (la moitié du toit tient encore)
      LM2.push([new THREE.BoxGeometry(d * .5, 1.4, w * .4), f(-d * .3, .3, w * .7, .2, .5, .35)]); for (let k = 0; k < 3; k++) LM2.push([new THREE.CylinderGeometry(.66, .7, 8, 14), f(-d * .4 + k * 4, .2, -w * .8 - k, Math.PI / 2, .3 * k, 0)]); }
    halo(new THREE.Vector3(x, y + (base + 3) * s, z).add(new THREE.Vector3(Math.cos(ry), 0, -Math.sin(ry)).multiplyScalar(d * .25 * s + 2)), 12 * s, 0xffd890, .55); };
  // ---------- la rotonde dorée
  const rotonde = (x, z, s) => { const y = nSOL(x, z) - .3, f = F(x, y, z, 0, s); LM.push([new THREE.CylinderGeometry(7.5, 8.2, 1.6, 28), f(0, .8, 0)]); for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2; colonne(f(Math.cos(a) * 6, 1.6, Math.sin(a) * 6, 0, a, 0, .85), false); }
    LM.push([new THREE.CylinderGeometry(6.8, 6.8, 1, 28), f(0, 10.6, 0)]); LO.push([new THREE.SphereGeometry(6.4, 28, 12, 0, Math.PI * 2, 0, Math.PI / 2), f(0, 11.1, 0)]); LO.push([new THREE.ConeGeometry(.5, 2.4, 8), f(0, 18.6, 0)]);
    LL.push([new THREE.SphereGeometry(1.1, 12, 8), f(0, 5, 0)]); halo(new THREE.Vector3(x, y + 5 * s, z), 16 * s, 0x9af4ff, .7); };
  // ---------- l'arche (debout ou effondrée)
  const archeG = (() => { const s = new THREE.Shape(); s.moveTo(-7, 0); s.lineTo(-4, 0); s.lineTo(-4, 8); s.absarc(0, 8, 4, Math.PI, 0, true); s.lineTo(4, 0); s.lineTo(7, 0); s.lineTo(7, 15); s.lineTo(-7, 15); s.closePath(); const g = new THREE.ExtrudeGeometry(s, { depth: 2.4, bevelEnabled: false }); g.translate(0, 0, -1.2); return g; })();
  const arche = (x, z, ry, s, ruine) => { const y = nSOL(x, z) - .5; LM2.push([archeG, nM4(x, y, z, ruine ? (rnd() - .5) * .25 : 0, ry, ruine ? (rnd() - .5) * .2 : 0, s)]); LM2.push([new THREE.BoxGeometry(15, 1, 3), nM4(x, y + 15.5 * s, z, 0, ry, 0, s)]); };
  // ---------- l'obélisque à pointe d'or ; le brasero ; les cristaux
  const obelisque = (x, z, h) => { const y = nSOL(x, z) - .3; LM.push([new THREE.CylinderGeometry(1.1, 1.6, h, 4, 1), nM4(x, y + h / 2, z, 0, Math.PI / 4, 0)]); LO.push([new THREE.ConeGeometry(1.25, 2.6, 4), nM4(x, y + h + 1.3, z, 0, Math.PI / 4, 0)]); LM.push([new THREE.BoxGeometry(4, 1.5, 4), nM4(x, y + .4, z)]); halo(new THREE.Vector3(x, y + h + 1.5, z), 7, 0xffe0a0, .6); };
  const BRAS = []; const brasero = (x, z, y0, col = 0xffb060) => { const y = (y0 ?? nSOL(x, z)) - .2; LM.push([new THREE.CylinderGeometry(.7, 1, 4, 12), nM4(x, y + 2, z)]); LO.push([new THREE.CylinderGeometry(1.8, .7, 1.2, 16, 1, true), nM4(x, y + 4.6, z)]); LO.push([new THREE.TorusGeometry(1.8, .15, 6, 20), nM4(x, y + 5.2, z, Math.PI / 2)]);
    const p = new THREE.Vector3(x, y + 5.8, z); BRAS.push({ h: halo(p, 7, col, .9), h2: halo(p.clone().setY(p.y + 1.2), 16, col, .25), ph: rnd() * 6 }); };
  const CRI = []; const cristaux = (x, z, n, s) => { const y = nSOL(x, z) - .4; for (let k = 0; k < n; k++) { const a = rnd() * 6.3, r = rnd() * 2.5 * s, h = (2 + rnd() * 4) * s; CRI.push(nM4(x + Math.cos(a) * r, y + h * .4, z + Math.sin(a) * r, (rnd() - .5) * .7, rnd() * 3, (rnd() - .5) * .7, .5 * s, h, .5 * s)); }
    const col = [0x7afff0, 0xb08aff, 0x70c8ff][(rnd() * 3) | 0]; const p = new THREE.Vector3(x, y + 3 * s, z); BRAS.push({ h: halo(p, 14 * s, col, .5), h2: halo(p, 34 * s, col, .12), ph: rnd() * 6, cri: true }); };

  // ========== LA PORTE MONUMENTALE (à l'ouest, là où arrive le Nautilus)
  { const gx = CX - 200, f = F(gx, Y0 - 2, CZ, 0); for (const sz of [-1, 1]) { LM.push([new THREE.BoxGeometry(12, 34, 12), f(0, 17, sz * 18)]); LM.push([new THREE.BoxGeometry(14, 2, 14), f(0, 35, sz * 18)]); LM.push([new THREE.BoxGeometry(15, 3, 15), f(0, 1.5, sz * 18)]);
      for (const dx of [-6.6, 6.6]) for (const dz of [-4, 4]) colonne(f(dx, 3, sz * 18 + dz, 0, 0, 0, 1.6, 3.1, 1.6), false); LO.push([new THREE.ConeGeometry(4, 9, 4), f(0, 40.5, sz * 18, 0, Math.PI / 4)]); brasero(gx, CZ + sz * 18, Y0 + 44, 0xffd070); }
    const s = new THREE.Shape(); s.moveTo(-24, 0); s.lineTo(-12, 0); s.absarc(0, 0, 12, Math.PI, 0, true); s.lineTo(24, 0); s.lineTo(24, 14); s.lineTo(-24, 14); s.closePath(); const ag = new THREE.ExtrudeGeometry(s, { depth: 10, bevelEnabled: false }); ag.translate(0, 0, -5); ag.rotateY(Math.PI / 2);
    LM.push([ag, f(0, 36, 0)]); LO.push([new THREE.BoxGeometry(11, 3.4, 3.2), f(0, 48.5, 0)]); LO.push([new THREE.BoxGeometry(11, 1, 50), f(0, 50.5, 0)]);
    const tri = new THREE.Shape(); tri.moveTo(-25, 0); tri.lineTo(25, 0); tri.lineTo(0, 9); tri.closePath(); const tg = new THREE.ExtrudeGeometry(tri, { depth: 9, bevelEnabled: false }); tg.translate(0, 0, -4.5); tg.rotateY(Math.PI / 2); LM.push([tg, f(0, 51, 0)]); LO.push([new THREE.SphereGeometry(1.6, 12, 8), f(0, 60.5, 0)]);
    halo(new THREE.Vector3(gx, Y0 + 62, CZ), 18, 0xffe0a0, .8); halo(new THREE.Vector3(gx, Y0 + 30, CZ), 60, 0x6ae8ff, .12); }
  // ========== LE MUR D'ENCEINTE (r 200), ses tours ; une brèche au nord-est
  { const R = 200, n = 36; for (let i = 0; i < n; i++) { const a0 = i / n * Math.PI * 2, a1 = (i + 1) / n * Math.PI * 2, am = (a0 + a1) / 2; const dA = Math.abs(((am - Math.PI) + 9 * Math.PI) % (2 * Math.PI) - Math.PI); if (dA < .1) continue;
      const x = CX + Math.cos(am) * R, z = CZ + Math.sin(am) * R, lg = 2 * R * Math.sin(Math.PI / n), br = (i % 11 === 4), h = br ? 6 + rnd() * 5 : 18 + (i % 3) * 2, y = nSOL(x, z) - 2;
      LM2.push([new THREE.BoxGeometry(4, h, lg + .4), nM4(x, y + h / 2, z, 0, -am, 0)]); if (!br) LM.push([new THREE.BoxGeometry(5.5, 1.2, lg + .4), nM4(x, y + h + .6, z, 0, -am, 0)]);
      const tx = CX + Math.cos(a0) * R, tz = CZ + Math.sin(a0) * R, ty = nSOL(tx, tz) - 2, th = (i % 3 === 0 ? 30 : 24) - (br ? 10 : 0); LM.push([new THREE.CylinderGeometry(5, 5.6, th, 16), nM4(tx, ty + th / 2, tz)]); LM.push([new THREE.CylinderGeometry(6.2, 5.2, 2, 16), nM4(tx, ty + th + 1, tz)]);
      if (i % 3 === 0 && !br) { LO.push([new THREE.ConeGeometry(5.6, 9, 16), nM4(tx, ty + th + 6.5, tz)]); halo(new THREE.Vector3(tx, ty + th + 12, tz), 10, 0xffe0a0, .5); } } }
  // ========== LA GARDIENNE AU TRIDENT (55 m) : la robe drapée, le bouclier, la couronne de rayons d'or
  { const gx = CX - 155, gz = CZ + 48, ry = -Math.atan2(-.3, -1) + Math.PI / 2, y = nSOL(gx, gz), f = F(gx, y, gz, ry), mSt = std({ map: marT, color: 0xc4d8e6, roughness: .4, emissive: 0x0e2232, emissiveIntensity: 1 }), LS = [];
    // (10.393) le socle rond à gradins, la robe aux mille plis, le drapé en écharpe, la taille fine, les bras arrondis, la tête coiffée d'un chignon : une vraie statue antique
    LM.push([new THREE.CylinderGeometry(13, 14, 3, 48), f(0, 1.5, 0)]); LM.push([new THREE.CylinderGeometry(10.5, 11.5, 8, 48), f(0, 7, 0)]); LO.push([new THREE.TorusGeometry(10.6, .45, 10, 64), f(0, 10.6, 0, Math.PI / 2)]); LO.push([new THREE.TorusGeometry(11.6, .4, 10, 64), f(0, 3.2, 0, Math.PI / 2)]);
    for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2; LM.push([new THREE.CylinderGeometry(.55, .6, 7, 12), f(Math.cos(a) * 11.2, 7, Math.sin(a) * 11.2)]); }
    const Y = 11; const robe = (() => { const pr = []; for (let i = 0; i <= 40; i++) { const u = i / 40; pr.push(new THREE.Vector2(5.6 - 2.6 * u + 1.6 * Math.pow(1 - u, 6) + .35 * Math.sin(u * Math.PI) , u * 28)); } const g = new THREE.LatheGeometry(pr, 96), P = g.attributes.position;
      for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), yy = P.getY(i), a = Math.atan2(z, x), bas = 1 - yy / 28, k = 1 + (.06 * Math.pow(Math.abs(Math.sin(a * 9 + yy * .05)), .6) + .03 * Math.sin(a * 23 + yy * .2)) * (.35 + bas) + .05 * Math.max(0, Math.cos(a - 1.4)) * bas; P.setX(i, x * k); P.setZ(i, z * k * (1 - .12 * (1 - bas))); } g.computeVertexNormals(); return g; })();
    LS.push([robe, f(0, Y, 0)]);
    { const dr = new THREE.TorusGeometry(5.2, .9, 12, 64, Math.PI * 1.1), Pd = dr.attributes.position; for (let i = 0; i < Pd.count; i++) { const x = Pd.getX(i), yy = Pd.getY(i); Pd.setY(i, yy + .9 * Math.sin(x * 1.3)); } dr.computeVertexNormals(); LS.push([dr, f(0, Y + 24, .4, Math.PI / 2 + .35, 0, .5, 1, 1, 1)]); }   // (le drapé en écharpe, sur la hanche)
    const buste = (() => { const pr = [[3.4, 0], [3.0, 2.2], [3.3, 4.5], [4.2, 7.2], [4.5, 8.6], [4.0, 9.8], [2.6, 10.8], [1.3, 11.4], [1.15, 13.0]].map(([a, b]) => new THREE.Vector2(a, b)); const g = new THREE.LatheGeometry(pr, 48); g.computeVertexNormals(); return g; })(); LS.push([buste, f(0, Y + 27.6, 0, 0, 0, 0, 1, 1, .74)]);
    LO.push([new THREE.TorusGeometry(3.15, .32, 10, 48), f(0, Y + 29.8, 0, Math.PI / 2, 0, 0, 1, .76, 1)]);   // (la ceinture d'or)
    LS.push([new THREE.SphereGeometry(2.45, 40, 30), f(0, Y + 43, .25, 0, 0, 0, .92, 1.18, 1.02)]); LS.push([new THREE.SphereGeometry(2.6, 36, 24, 0, Math.PI * 2, 0, Math.PI * .58), f(0, Y + 43.5, -.25, -.4, 0, 0, 1, 1.12, 1.05)]);   // (la tête, les cheveux)
    LS.push([new THREE.SphereGeometry(1.5, 24, 18), f(0, Y + 44.2, -2.6)]); LS.push([new THREE.SphereGeometry(.75, 12, 10), f(0, Y + 42.3, 2.45, 0, 0, 0, .55, .9, .6)]);   // (le chignon ; le nez, à peine marqué : une statue, sans visage de personne)
    for (const sx of [-1, 1]) LS.push([new THREE.SphereGeometry(2.0, 24, 18), f(sx * 4.1, Y + 37.4, 0, 0, 0, 0, 1, .8, .95)]);   // (les épaules)
    const membre = (A, B, r0, r1) => { const d = new THREE.Vector3().subVectors(B, A), l = d.length(), g = new THREE.CapsuleGeometry((r0 + r1) / 2, l, 8, 20), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize()), m = new THREE.Matrix4().compose(A.clone().add(B).multiplyScalar(.5), q, new THREE.Vector3(1, 1, 1)); LS.push([g, f(0, 0, 0).multiply(m)]); };
    const v = (a, b, c) => new THREE.Vector3(a, b + Y, c); membre(v(4.6, 37.4, 0), v(6.9, 43, .8), 1.45, 1.2); membre(v(6.9, 43, .8), v(7.7, 48.6, 1), 1.15, .95); LS.push([new THREE.SphereGeometry(1.15, 16, 12), f(7.8, Y + 49.2, 1, 0, 0, 0, 1, 1.2, 1)]);   // (le bras levé tient le trident)
    membre(v(-4.6, 37.4, 0), v(-6.8, 31.2, .8), 1.45, 1.2); membre(v(-6.8, 31.2, .8), v(-7.4, 26, 3.0), 1.15, .95);
    LO.push([new THREE.CylinderGeometry(.42, .42, 44, 16), f(7.9, Y + 30, 1)]); LO.push([new THREE.TorusGeometry(.6, .18, 8, 20), f(7.9, Y + 50.5, 1, Math.PI / 2)]); LO.push([new THREE.BoxGeometry(.7, .8, 6.4), f(7.9, Y + 52, 1, 0, Math.PI / 2 - .2)]);
    for (const dz of [-2.8, 0, 2.8]) LO.push([new THREE.ConeGeometry(.55, dz ? 5 : 6.5, 12), f(7.9 + Math.sin(.2) * dz, Y + 55 + (dz ? 0 : .7), 1 + Math.cos(.2) * dz)]);
    LO.push([new THREE.CylinderGeometry(6.4, 6.4, .9, 64), f(-8.6, Y + 25, 4.2, Math.PI / 2 - .2, 0, -.35)]); LS.push([new THREE.CylinderGeometry(5.7, 5.7, 1.1, 64), f(-8.5, Y + 25, 4.35, Math.PI / 2 - .2, 0, -.35)]); LO.push([new THREE.TorusGeometry(2.4, .4, 10, 40), f(-8.3, Y + 25, 4.95, -.2, 0, -.35)]); LO.push([new THREE.TorusGeometry(4.6, .25, 8, 48), f(-8.25, Y + 25, 4.9, -.2, 0, -.35)]);
    for (let k = 0; k < 11; k++) { const a = -1.25 + k * .25; LO.push([new THREE.ConeGeometry(.36, 4.6 + (k % 2) * 1.2, 8), f(Math.sin(a) * 4.2, Y + 44.4 + Math.cos(a) * 4.2, -.3, 0, 0, -a)]); } LO.push([new THREE.TorusGeometry(2.6, .3, 10, 40), f(0, Y + 44.6, -.1, Math.PI / 2 + .15)]);
    G.add(new THREE.Mesh(nFusion(LS), mSt)); const wp = (lx, ly, lz) => new THREE.Vector3(lx, ly, lz).applyMatrix4(f(0, 0, 0));
    S.DEESSE = { p: wp(0, Y + 30, 0), tete: wp(0, Y + 43, 0), base: wp(0, 0, 0), yeux: [wp(-.85, Y + 43.4, 3.05), wp(.85, Y + 43.4, 3.05)], face: wp(0, Y + 43, 12) }; halo(wp(0, Y + 46, 0), 34, 0xffe2a0, .55); halo(wp(0, Y + 46, 0), 90, 0xffd080, .12);
    for (const p of [wp(7.9, Y + 58, 1)]) { halo(p, 12, 0x9afcff, .9); halo(p, 40, 0x5ae8ff, .2); } brasero(gx - 15, gz - 13, null, 0x9afcff); brasero(gx - 15, gz + 13, null, 0x9afcff); }
  // ========== L'ANNEAU DES TEMPLES (r 140 à 190)
  [[.05, 18, 28, 1.5, 0], [.75, 16, 24, 1.3, 0], [1.45, 20, 30, 1.45, 1], [2.25, 15, 22, 1.25, 0], [3.95, 18, 26, 1.4, 0], [4.55, 14, 22, 1.2, 1], [5.55, 18, 28, 1.5, 0], [6.1, 14, 20, 1.2, 0]].forEach(([a, w, d, s, ru], i) => {
    const r = 165 + (i % 2) * 14, x = CX + Math.cos(a) * r, z = CZ + Math.sin(a) * r; temple(x, z, Math.atan2(z - CZ, -(x - CX)) + 0 * Math.PI, w, d, s, !!ru); });
  // ========== LA FAÇADE AUX ARCADES (au sud) : deux étages d'arcs, comme un grand théâtre
  { const a = 4.95, r = 168, x = CX + Math.cos(a) * r, z = CZ + Math.sin(a) * r, y = nSOL(x, z) - 1, ry = Math.atan2(z - CZ, -(x - CX)), f = F(x, y, z, ry);
    const s = new THREE.Shape(); s.moveTo(-40, 0); s.lineTo(40, 0); s.lineTo(40, 34); s.lineTo(-40, 34); s.closePath();
    for (let et = 0; et < 2; et++) for (let k = 0; k < 8; k++) { const cx = -35 + k * 10, y0 = 2 + et * 16, h = new THREE.Path(); h.moveTo(cx - 3.4, y0); h.lineTo(cx + 3.4, y0); h.lineTo(cx + 3.4, y0 + 8); h.absarc(cx, y0 + 8, 3.4, 0, Math.PI, false); h.lineTo(cx - 3.4, y0); s.holes.push(h); }
    const fg2 = new THREE.ExtrudeGeometry(s, { depth: 4, bevelEnabled: false }); fg2.rotateY(Math.PI / 2); LM.push([fg2, f(0, 0, 0)]); LM.push([new THREE.BoxGeometry(6, 1.4, 82), f(2, 34.7, 0)]); LM.push([new THREE.BoxGeometry(6, 1, 82), f(2, 16.5, 0)]);
    for (let k = 0; k < 9; k++) for (let et = 0; et < 2; et++) colonne(f(4.6, 1 + et * 16, -40 + k * 10, 0, 0, 0, .7, 1.45, .7), false);
    for (let k = 0; k < 8; k++) for (let et = 0; et < 2; et++) LL.push([new THREE.PlaneGeometry(6, 10), f(.5, 6 + et * 16, -35 + k * 10, 0, -Math.PI / 2)]);
    halo(new THREE.Vector3(x, y + 18, z), 70, 0xffd8a0, .16); }
  // ========== LA GRANDE COLONNADE (r 130) et LA TERRASSE (r 75)
  { const R = 130, n = 84; let prev = null; for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2, dA = Math.abs(((a - Math.PI) + 9 * Math.PI) % (2 * Math.PI) - Math.PI); if (dA < .09) { prev = null; continue; }
      const x = CX + Math.cos(a) * R, z = CZ + Math.sin(a) * R, y = nSOL(x, z) - .3, br = (i % 13 === 5 || i % 17 === 3); if (i < n) colonne(nM4(x, y, z, 0, -a, 0, 1.25, br ? .5 + rnd() * .3 : 1.25, 1.25), br); else continue;
      if (prev && !br && !prev.br) { const mx = (x + prev.x) / 2, mz = (z + prev.z) / 2, lg = Math.hypot(x - prev.x, z - prev.z); LM.push([new THREE.BoxGeometry(2.8, 1.6, lg + 2.4), nM4(mx, Math.max(y, prev.y) + 13.3, mz, 0, -(a - Math.PI / n), 0)]); } prev = { x, z, y, br }; } }
  { const R = 75, f = F(CX, Y0, CZ, 0); LM.push([new THREE.CylinderGeometry(R, R + 2, 5, 96, 1, true), f(0, 1, 0)]); LM.push([new THREE.RingGeometry(R - 3, R + 2.2, 96, 1).rotateX(-Math.PI / 2), f(0, 3.5, 0)]);
    for (let k = 0; k < 24; k++) { const a = k / 24 * Math.PI * 2; if (Math.abs(((a - Math.PI) + 9 * Math.PI) % (2 * Math.PI) - Math.PI) < .15) continue; LM.push([new THREE.BoxGeometry(2, 2.4, 2), nM4(CX + Math.cos(a) * R, Y0 + 4.7, CZ + Math.sin(a) * R)]); if (k % 3 === 0) brasero(CX + Math.cos(a) * (R + 6), CZ + Math.sin(a) * (R + 6), null, k % 2 ? 0xffb060 : 0x8afcff); } }
  for (const [a, r, s] of [[.6, 102, 1], [1.9, 104, 1.1], [3.6, 102, .95], [5.1, 105, 1.05], [2.75, 150, .9]]) rotonde(CX + Math.cos(a) * r, CZ + Math.sin(a) * r, s);
  for (const [a, r, h] of [[2.85, 92, 24], [3.43, 92, 24], [1.2, 88, 18], [4.4, 88, 18], [.1, 90, 20], [5.6, 95, 16]]) obelisque(CX + Math.cos(a) * r, CZ + Math.sin(a) * r, h);
  // ========== L'ACROPOLE, LE GRAND ESCALIER, LA TOUR DE LUMIÈRE
  { const f = F(CX, Y0, CZ, 0); LM.push([new THREE.CylinderGeometry(28, 31, 25, 64), f(0, 10.5, 0)]); LO.push([new THREE.TorusGeometry(28.2, .5, 6, 64), f(0, 23, 0, Math.PI / 2)]);
    for (let i = 0; i < 18; i++) { const r = 62 - i * 1.9, h = 1.5 + i * 1.25; LM.push([new THREE.BoxGeometry(2, h, 26 - i * .3), nM4(CX - r, Y0 - 1 + h / 2, CZ)]); }
    for (const sz of [-1, 1]) { LM.push([new THREE.BoxGeometry(36, 4, 3), nM4(CX - 44, Y0 + 9, CZ + sz * 14.6, 0, 0, sz * 0 + .6 * 1)]); for (let k = 0; k < 4; k++) { const x = CX - 60 + k * 10, h = 1.5 + (60 - (CX - x - 0)) * 0; brasero(x + 2, CZ + sz * 15.5, Y0 + Math.max(1, (62 - (CX - x - 2)) * .66 + 2), 0xffc070); } }
    const T = [[16, 17, 10, 23], [11, 12, 12, 33], [7.5, 8.2, 10, 45], [4.5, 5, 8, 55]]; T.forEach(([r0, r1, h, y], k) => { LM.push([new THREE.CylinderGeometry(r0, r1, h, 40), f(0, y + h / 2, 0)]); LO.push([new THREE.TorusGeometry(r0 + .4, .45, 8, 48), f(0, y + h, 0, Math.PI / 2)]); LM.push([new THREE.CylinderGeometry(r0 + 1.4, r0 + 1.4, 1, 40), f(0, y + h + .2, 0)]);
      if (k < 2) { const nc = k ? 14 : 20; for (let i = 0; i < nc; i++) { const a = i / nc * Math.PI * 2; colonne(f(Math.cos(a) * (r1 + 2), y, Math.sin(a) * (r1 + 2), 0, -a, 0, k ? .9 : 1, h / 10, k ? .9 : 1), false); } }
      for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2 + k * .3; LL.push([new THREE.PlaneGeometry(1.4, h * .45), f(Math.cos(a) * (r0 + .05), y + h * .5, Math.sin(a) * (r0 + .05), 0, Math.PI / 2 - a)]); } });
    LO.push([new THREE.ConeGeometry(3.6, 12, 24), f(0, 69, 0)]); LO.push([new THREE.SphereGeometry(4.4, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), f(0, 63, 0)]);
    const cri = new THREE.Mesh(new THREE.OctahedronGeometry(2.4, 0), mCri); cri.position.set(CX, Y0 + 78, CZ); cri.scale.y = 1.8; G.add(cri); S.criT = cri;
    S.TOUR = { x: CX, z: CZ, sommet: new THREE.Vector3(CX, Y0 + 78, CZ) }; S.criH = [halo(S.TOUR.sommet, 30, 0x9afcff, .9), halo(S.TOUR.sommet, 120, 0x5ae8ff, .25), halo(new THREE.Vector3(CX, Y0 + 50, CZ), 90, 0xffd890, .14)]; }
  // ========== LES RUINES : des arches, des colonnes couchées ; et, dans la plaine, avant l'abîme, les premiers signes
  for (const [x, z, ry, s, ru] of [[CX - 120, CZ - 150, .4, 1.2, 1], [CX + 60, CZ - 175, 1.2, 1.1, 0], [CX + 150, CZ + 60, 2.1, 1.2, 1], [CX - 60, CZ + 160, -.3, 1.3, 0], [CX + 175, CZ - 40, 1.6, 1, 1], [CX - 175, CZ - 80, .9, 1.1, 1], [590, 26, .3, 1, 1], [612, -34, -.5, .9, 1]]) arche(x, z, ry, s, ru);
  for (let i = 0; i < 70; i++) { const pl = i < 24, a = rnd() * 6.3, r = 85 + rnd() * 105, x = pl ? 540 + rnd() * 95 : CX + Math.cos(a) * r, z = pl ? (rnd() - .5) * 120 : CZ + Math.sin(a) * r, y = nSOL(x, z);
    if (rnd() < .5) colonne(nM4(x, y - .3, z, 0, rnd() * 3, 0, 1, .4 + rnd() * .7, 1), true); else LM2.push([new THREE.CylinderGeometry(.66, .72, 6 + rnd() * 4, 14), nM4(x, y + .4, z, Math.PI / 2, rnd() * 3, 0)]); }
  for (let i = 0; i < (PEU ? 14 : 26); i++) { const a = rnd() * 6.3, r = 40 + rnd() * 170, x = CX + Math.cos(a) * r, z = CZ + Math.sin(a) * r; cristaux(x, z, 5 + (rnd() * 5 | 0), .8 + rnd() * .9); }
  for (let i = 0; i < 6; i++) cristaux(720 + rnd() * 50, (rnd() - .5) * 80, 6, 1.2);   // (au fond de l'abîme, des cristaux)
  // ---------- tout assembler
  const add = (L, m) => { if (L.length) { const me = new THREE.Mesh(nFusion(L), m); me.frustumCulled = false; G.add(me); } }; add(LM, mMar); add(LM2, mMar2); add(LO, mOr); add(LL, mLum);
  for (const [L, g] of [[COL, colG], [COLB, colB]]) { const IM = new THREE.InstancedMesh(g, mMar, L.length); L.forEach((m, i) => IM.setMatrixAt(i, m)); G.add(IM); }
  if (CRI.length) { const IM = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), mCri, CRI.length); CRI.forEach((m, i) => IM.setMatrixAt(i, m)); G.add(IM); }
  // la lumière d'en haut sur la cité : de grands rais qui tombent du ciel de l'eau
  const raiT = new THREE.CanvasTexture(toile(64, 256, (x) => { const gr = x.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "rgba(255,255,255,.9)"); gr.addColorStop(.7, "rgba(255,255,255,.3)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 256); const h = x.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,1)"); h.addColorStop(.5, "rgba(0,0,0,0)"); h.addColorStop(1, "rgba(0,0,0,1)"); x.globalCompositeOperation = "destination-out"; x.fillStyle = h; x.fillRect(0, 0, 64, 256); }));
  S.RAIV = []; for (let i = 0; i < (PEU ? 10 : 18); i++) { const a = rnd() * 6.3, r = rnd() * 170, m = new THREE.Mesh(new THREE.PlaneGeometry(10 + rnd() * 22, 150), new THREE.MeshBasicMaterial({ map: raiT, color: i % 3 ? 0xd8fff4 : 0xffeec0, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }));
    m.position.set(CX + Math.cos(a) * r, Y0 + 70, CZ + Math.sin(a) * r); m.rotation.set(0, rnd() * 3, .18 + rnd() * .1); m.userData.ph = rnd() * 6; G.add(m); S.RAIV.push(m); }
  // (10.393) la lumière merveilleuse de l'Atlantide : des milliers de lucioles d'or, de turquoise et de rose qui montent doucement de la cité, et de grands voiles de lumière qui tournent au-dessus d'elle
  const LUC = (() => { const n = PEU ? 500 : 1400, geo = new THREE.BufferGeometry(), pos = new Float32Array(n * 3), col = new Float32Array(n * 3), b = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const a = Math.random() * Math.PI * 2, r = 20 + Math.pow(Math.random(), .7) * 200; b.set([CX + Math.cos(a) * r, CZ + Math.sin(a) * r, Math.random(), .3 + Math.random() * .7], i * 4); }
    geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3)); const m = new THREE.Points(geo, new THREE.PointsMaterial({ size: 1.1, sizeAttenuation: true, map: nTexPt(), vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); m.frustumCulled = false; G.add(m); return { m, pos, col, b, n, geo }; })();
  const LCOL = [new THREE.Color(0xffd880), new THREE.Color(0x70fff0), new THREE.Color(0xff80d0), new THREE.Color(0xa890ff), new THREE.Color(0xfff4d0)];
  const VOI = []; { const vt = new THREE.CanvasTexture(toile(64, 256, (c, w, h) => { const g2 = c.createLinearGradient(0, 0, 0, h); g2.addColorStop(0, "rgba(255,255,255,0)"); g2.addColorStop(.3, "rgba(255,255,255,.5)"); g2.addColorStop(.75, "rgba(255,255,255,.25)"); g2.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = g2; c.fillRect(0, 0, w, h); const g3 = c.createLinearGradient(0, 0, w, 0); g3.addColorStop(0, "rgba(0,0,0,1)"); g3.addColorStop(.5, "rgba(0,0,0,0)"); g3.addColorStop(1, "rgba(0,0,0,1)"); c.globalCompositeOperation = "destination-out"; c.fillStyle = g3; c.fillRect(0, 0, w, h); }));
    for (let k = 0; k < (PEU ? 5 : 9); k++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(26, 150), new THREE.MeshBasicMaterial({ map: vt, color: LCOL[k % 5], transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); m.userData = { a: k / 9 * Math.PI * 2, r: 60 + (k % 3) * 45, ph: k * 1.7 }; G.add(m); VOI.push(m); } }
  const animeLum = (t, dt, cam, vis) => { LUC.m.visible = vis; VOI.forEach(m => { m.visible = vis; }); if (!vis) return; const A = LUC.pos, C = LUC.col, B = LUC.b;
    for (let i = 0; i < LUC.n; i++) { const h = (B[i * 4 + 2] + t * .012 * B[i * 4 + 3]) % 1, x = B[i * 4] + Math.sin(t * .3 + i) * 2, z = B[i * 4 + 1] + Math.cos(t * .27 + i) * 2, y0 = nSOL(B[i * 4], B[i * 4 + 1]); A[i * 3] = x; A[i * 3 + 1] = y0 + 2 + h * 90; A[i * 3 + 2] = z;
      const k = Math.sin(Math.PI * h) * (.55 + .45 * Math.sin(t * (2 + (i % 5)) + i)), c = LCOL[i % 5]; C[i * 3] = c.r * k; C[i * 3 + 1] = c.g * k; C[i * 3 + 2] = c.b * k; }
    LUC.geo.attributes.position.needsUpdate = LUC.geo.attributes.color.needsUpdate = true;
    VOI.forEach(m => { const u = m.userData, a = u.a + t * .03; m.position.set(CX + Math.cos(a) * u.r, nSOL(CX, CZ) + 70 + Math.sin(t * .2 + u.ph) * 6, CZ + Math.sin(a) * u.r); m.rotation.set(Math.sin(t * .15 + u.ph) * .15, -a, Math.sin(t * .1 + u.ph) * .2); m.material.opacity = .16 + .1 * Math.sin(t * .4 + u.ph); }); };
  S.animeVille = (t, dt, cam) => { const vis = cam.x > 520; animeLum(t, dt, cam, vis); for (const b of BRAS) { const k = b.cri ? .75 + .25 * Math.sin(t * 1.3 + b.ph) : .8 + .15 * Math.sin(t * 9 + b.ph) + .1 * Math.sin(t * 23 + b.ph * 3); b.h.k = (b.cri ? .5 : .9) * k * (vis ? 1 : 0); b.h2.k = (b.cri ? .12 : .25) * k * (vis ? 1 : 0); }
    S.criT.rotation.y = t * .4; S.criH[0].k = .8 + .2 * Math.sin(t * 2); S.criH[1].k = (.22 + .06 * Math.sin(t * 1.3)) * (S.villeK ?? 1); S.RAIV.forEach(m => { m.material.opacity = (S.raiV || 0) * (.09 + .06 * Math.sin(t * .4 + m.userData.ph)); m.lookAt(cam.x, m.position.y, cam.z); m.rotateZ(.2); }); };
}

/* le KRAKEN : un calmar géant des légendes. Un long manteau aux nageoires, des yeux d'or à la pupille en fente avec des paupières,
   des taches qui s'allument comme des étoiles, huit bras couverts de ventouses et deux longs tentacules en massue. Il peut s'enrouler autour de la tour. */
function nKraken(G, S, halo, std) {
  const KR = new THREE.Group(); G.add(KR);
  const kT = new THREE.CanvasTexture(toile(512, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#2a0418"); g.addColorStop(.5, "#5a1030"); g.addColorStop(1, "#8a3040"); c.fillStyle = g; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 700; i++) { c.fillStyle = Math.random() < .6 ? `rgba(170,50,70,${.15 + Math.random() * .35})` : "rgba(20,0,12,.4)"; c.beginPath(); c.ellipse(Math.random() * w, Math.random() * h, 1 + Math.random() * 8, 1 + Math.random() * 5, Math.random() * 3, 0, 7); c.fill(); }
    c.strokeStyle = "rgba(20,0,10,.35)"; for (let i = 0; i < 60; i++) { c.lineWidth = .5 + Math.random() * 1.5; c.beginPath(); c.moveTo(Math.random() * w, Math.random() * h); c.bezierCurveTo(Math.random() * w, Math.random() * h, Math.random() * w, Math.random() * h, Math.random() * w, Math.random() * h); c.stroke(); } }));
  const eT = new THREE.CanvasTexture(toile(512, 256, (c, w, h) => { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { const x = Math.random() * w, y = Math.random() * h, r = .8 + Math.random() * 2.6, g = c.createRadialGradient(x, y, 0, x, y, r * 2.4); g.addColorStop(0, Math.random() < .7 ? "#9afcff" : "#ff9ae8"); g.addColorStop(1, "rgba(0,0,0,0)"); c.fillStyle = g; c.fillRect(x - r * 3, y - r * 3, r * 6, r * 6); } }));
  const mK = std({ map: kT, roughness: .32, metalness: .1, emissive: 0xffffff, emissiveMap: eT, emissiveIntensity: .9 }); const mV = std({ color: 0xf0c0c0, roughness: .45, emissive: 0x401020 });
  const man = new THREE.Mesh((() => { const pr = []; for (let i = 0; i <= 20; i++) { const u = i / 20; pr.push(new THREE.Vector2(Math.max(.02, 5.6 * Math.sin(Math.PI * Math.pow(u, .75)) * (1 - .35 * u)), u * 22)); } return new THREE.LatheGeometry(pr, 32); })(), mK); man.position.set(3, 2.4, 0); man.rotation.z = -.5; KR.add(man);
  for (const sg of [-1, 1]) { const s = new THREE.Shape(); s.moveTo(0, 0); s.quadraticCurveTo(sg * 7, 3, sg * 6.5, 9); s.quadraticCurveTo(sg * 2, 8, 0, 9.5); s.closePath(); const fi = new THREE.Mesh(new THREE.ShapeGeometry(s, 12), std({ map: kT, side: THREE.DoubleSide, roughness: .5, transparent: true, opacity: .92 })); fi.position.set(0, 13, 0); man.add(fi); fi.rotation.y = Math.PI / 2 * (sg > 0 ? 0 : 0); fi.userData.sg = sg; (KR.userData.FIN = KR.userData.FIN || []).push(fi); }
  const te = new THREE.Mesh(new THREE.SphereGeometry(4.9, 30, 20), mK); te.scale.set(1.05, .86, 1.3); KR.add(te);
  const iris = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { const g = c.createRadialGradient(64, 128, 4, 64, 128, 128); g.addColorStop(0, "#fff6b0"); g.addColorStop(.25, "#ffc030"); g.addColorStop(.6, "#d86a08"); g.addColorStop(.85, "#5a1a04"); g.addColorStop(1, "#1a0404"); c.fillStyle = g; c.fillRect(0, 0, w, h);
    c.strokeStyle = "rgba(90,30,0,.5)"; for (let i = 0; i < 70; i++) { const a = Math.random() * 6.3; c.lineWidth = .5 + Math.random(); c.beginPath(); c.moveTo(64 + Math.cos(a) * 20, 128 + Math.sin(a) * 20); c.lineTo(64 + Math.cos(a) * 110, 128 + Math.sin(a) * 110); c.stroke(); } }));
  const mY = new THREE.MeshStandardMaterial({ map: iris, color: 0xffffff, emissive: 0xff7a10, emissiveMap: iris, emissiveIntensity: 1.2, roughness: .08, metalness: .1 }), mPu = new THREE.MeshBasicMaterial({ color: 0x060002 }), YE2 = [], PAU = [];
  for (const sg of [-1, 1]) { const oe = new THREE.Mesh(new THREE.SphereGeometry(1.45, 24, 16), mY); oe.position.set(-3.6, 1.1, sg * 2.9); oe.rotation.y = -Math.PI / 2 + sg * .5; KR.add(oe); const pu = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), mPu); pu.scale.set(.1, .09, .62); pu.position.set(-4.9, 1.1, sg * 3.5); pu.rotation.y = sg * .5; KR.add(pu);
    const gl = new THREE.Group(); gl.position.copy(oe.position); gl.rotation.y = sg * .5; KR.add(gl); const capG = new THREE.SphereGeometry(1.62, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), pu1 = new THREE.Mesh(capG, mK), pd1 = new THREE.Mesh(capG, mK); gl.add(pu1); gl.add(pd1); PAU.push({ u: pu1, d: pd1 });
    const p = new THREE.Vector3(); YE2.push({ oe, p, h: halo(p, 7, 0xff9a20, 0), h2: halo(p.clone(), 24, 0xff7a10, 0) }); }
  const NB = 10, NJ = 20, J = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 12, 8), mK, NB * NJ), SG = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1, 1, 12, 1, true), mK, NB * (NJ - 1)), VE = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, .75, .35, 10), mV, NB * (NJ - 1) * 2);
  J.frustumCulled = SG.frustumCulled = VE.frustumCulled = false; KR.add(J); KR.add(SG); KR.add(VE);
  const BR = []; for (let k = 0; k < NB; k++) { const ten = k >= 8, a = ten ? Math.PI + (k === 8 ? -.25 : .25) : (k + .5) / 8 * Math.PI * 2; BR.push({ k, ten, a, b: new THREE.Vector3(Math.cos(a) * 3, -3.2, Math.sin(a) * 3), pts: Array.from({ length: NJ }, () => new THREE.Vector3()), ph: k * 1.7, L: ten ? 52 : 34, r: ten ? .8 : 1.3 }); }
  KR.userData = { BR, J, SG, VE, NJ, YE2, man, PAU, te }; KR.visible = false; S.KR = KR;
  const m4b = new THREE.Matrix4(), up = new THREE.Vector3(0, 1, 0), Y = new THREE.Vector3(0, 1, 0), dir = new THREE.Vector3(), cot = new THREE.Vector3(), des = new THREE.Vector3(), mil = new THREE.Vector3(), Q = new THREE.Quaternion(), SS = new THREE.Vector3(), V = new THREE.Vector3(), Cn = new THREE.Vector3(), E1 = new THREE.Vector3(), E2 = new THREE.Vector3();
  // P : { enr (0..1, enroulé autour de la tour), axe (l'axe de la tour, dans son repère), rh (rayon), att[k] (0..1, le bras attaque), tgt (la cible), recul, ouvre (les yeux, 0..1) }
  S.animeKraken = (t, P) => { const U = KR.userData; let ij = 0, is = 0, iv = 0;
    U.PAU.forEach(pa => { const f = -1.3 * (P.ouvre ?? 1); pa.u.rotation.set(0, 0, f); pa.d.rotation.set(Math.PI, 0, f); });
    U.FIN && U.FIN.forEach(fi => { fi.rotation.y = fi.userData.sg * (.2 + .25 * Math.sin(t * 1.8)); });
    U.BR.forEach((b, k) => { const out = V.set(Math.cos(b.a), 0, Math.sin(b.a)).clone(), side = new THREE.Vector3(-Math.sin(b.a), 0, Math.cos(b.a)), at = (P.att && P.att[k]) || 0, Lb = b.L * (1 - (P.recul || 0) * .3), en = b.ten ? (P.enr || 0) * .35 : (P.enr || 0);
      for (let j = 0; j < U.NJ; j++) { const s = j / (U.NJ - 1), Pt = b.pts[j];
        Pt.copy(b.b).addScaledVector(out, Lb * s * .8).addScaledVector(up, -Lb * .3 * s + Math.sin(s * 3.4 + t * .9 + b.ph) * 3.4 * s + (P.recul || 0) * 7 * s * s).addScaledVector(side, Math.sin(t * 1.3 + s * 4 + b.ph) * 3.2 * s);
        if (en > 0 && P.axe) { const sg = k % 2 ? 1 : -1, th = Math.PI + (k - 3.5) * .2 + sg * s * (1.15 + (k % 4) * .22) * Math.PI + Math.sin(t * .7 + k) * .05, rh = P.rh * (1 + .4 * s), yy = b.b.y - s * 15 + Math.sin(t * .8 + k + s * 5) * .3;
          Cn.set(P.axe.x + Math.cos(th) * rh, yy, P.axe.z + Math.sin(th) * rh); const m = Math.min(1, s * 6); Cn.lerp(b.b, 1 - m); Pt.lerp(Cn, en); }
        if (at > 0) { const s0 = .48, OFFA = { 8: -5.5, 9: 2.5, 3: -1.5, 4: 5.2 }, oa = OFFA[k] ?? 0, th0 = k * 1.7 + t * .15;
          if (P.nAxe) { E1.crossVectors(up, P.nAxe); if (E1.lengthSq() < 1e-4) E1.set(1, 0, 0); E1.normalize(); E2.crossVectors(P.nAxe, E1).normalize(); }
          const rW = (P.nR || 1.1) + b.r * (1 - s * .84) * (b.ten && s > .8 ? 1 + 1.6 * Math.sin((s - .8) / .2 * Math.PI) : 1) * .9;
          if (P.nAxe && s >= s0) { const u = (s - s0) / (1 - s0), th = th0 + u * Math.PI * 2 * 1.35; V.copy(P.tgt).addScaledVector(P.nAxe, oa + (u - .5) * 4.2).addScaledVector(E1, Math.cos(th) * rW).addScaledVector(E2, Math.sin(th) * rW); Pt.lerp(V, at); }   // (le bout du bras s'enroule autour de la coque)
          else { const e0 = Cn.copy(P.tgt); if (P.nAxe) e0.addScaledVector(P.nAxe, oa - 2.1).addScaledVector(E1, Math.cos(th0) * rW * 1.4).addScaledVector(E2, Math.sin(th0) * rW * 1.4); const u = s / s0; V.copy(b.b).lerp(e0, u); V.addScaledVector(side, Math.sin(t * 3 + s * 6 + b.ph) * 1.5 * u * (1 - u)); V.addScaledVector(up, Math.sin(u * Math.PI) * 5); Pt.lerp(V, at * Math.min(1, s * 2.5)); } } }
      for (let j = 0; j < U.NJ; j++) { const s = j / (U.NJ - 1), club = b.ten && s > .8 ? 1 + 1.6 * Math.sin((s - .8) / .2 * Math.PI) : 1, r = b.r * (1 - s * .84) * club; SS.setScalar(r); m4b.compose(b.pts[j], Q.identity(), SS); U.J.setMatrixAt(ij++, m4b);
        if (j < U.NJ - 1) { const A2 = b.pts[j], B2 = b.pts[j + 1]; dir.subVectors(B2, A2); const l = dir.length(); dir.normalize(); mil.addVectors(A2, B2).multiplyScalar(.5); Q.setFromUnitVectors(Y, dir); const r2 = b.r * (1 - (s + .5 / (U.NJ - 1)) * .84) * club; SS.set(r2, l, r2); m4b.compose(mil, Q, SS); U.SG.setMatrixAt(is++, m4b);
          cot.crossVectors(dir, up).normalize(); des.crossVectors(dir, cot).normalize(); if (des.y > 0) des.negate(); const ve = !b.ten || s > .78;
          for (const sg of [-1, 1]) { V.copy(mil).addScaledVector(des, r2 * .8).addScaledVector(cot, sg * r2 * .42); Q.setFromUnitVectors(Y, des); SS.set(ve ? r2 * .36 : 0, r2 * .5, ve ? r2 * .36 : 0); m4b.compose(V, Q, SS); U.VE.setMatrixAt(iv++, m4b); } } } });
    U.J.instanceMatrix.needsUpdate = U.SG.instanceMatrix.needsUpdate = U.VE.instanceMatrix.needsUpdate = true; };
}

/* les petits sons : la perle (un carillon), l'éclair (un craquement électrique) */
let nAC = null; const nSon = (type) => { try { nAC = nAC || new (window.AudioContext || window.webkitAudioContext)(); const a = nAC, t = a.currentTime, out = a.createGain(); out.gain.value = .35 * (M ? M.volumeGeneral ?? 1 : 1); out.connect(a.destination);
  if (type === "perle") { [1568, 2093, 2637].forEach((f, i) => { const o = a.createOscillator(), g = a.createGain(); o.type = "sine"; o.frequency.value = f; g.gain.setValueAtTime(0, t + i * .06); g.gain.linearRampToValueAtTime(.5, t + i * .06 + .01); g.gain.exponentialRampToValueAtTime(.001, t + i * .06 + .7); o.connect(g).connect(out); o.start(t + i * .06); o.stop(t + 1); }); }
  else { const n = a.sampleRate * .8, b = a.createBuffer(1, n, a.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 2) * (Math.random() < .08 ? 3 : 1); const s = a.createBufferSource(); s.buffer = b; const f = a.createBiquadFilter(); f.type = "bandpass"; f.frequency.value = 1800; f.Q.value = .7; s.connect(f).connect(out); s.start(t);
    const o = a.createOscillator(), g = a.createGain(); o.type = "sawtooth"; o.frequency.setValueAtTime(90, t); o.frequency.exponentialRampToValueAtTime(40, t + .6); g.gain.setValueAtTime(.5, t); g.gain.exponentialRampToValueAtTime(.001, t + .7); o.connect(g).connect(out); o.start(t); o.stop(t + .8); } } catch (e) {} };

/* (10.389) LA TRAVERSÉE — un vrai film, sur « Le chant des profondeurs » (3 minutes) : on regarde, Nemo raconte.
   0 s la haute mer ; 10 s le royaume des méduses (elles s'écartent devant nous) et la baleine ; 47 s le grand récif, les raies mantas, la forêt d'algues ;
   70 s les premières ruines ; 78 s les abysses, le fanal, la baudroie ; 92 s la lumière d'or : l'Atlantide, sa porte, la gardienne au trident ;
   111 s la cité ; 124 s le Kraken, enroulé autour de la tour, se réveille ; 133 s le Nautilus l'électrise trois fois ; 143 s il fuit ; 150 s la paix revient, on remonte. */
function fondsNautilus(L, o) {
  if (!M) return; const p = M.gens.get(M.moiNum); if (!p) return; L.cineNaut = true;
  const PEU = PETIT || MOBILE || GPU_MODESTE, SC = M.scene, c = M.camera, C0 = M.ctx.conteneur || document.body, sm = nSm, OFF2 = new THREE.Vector3(-20000, -4000, -20000);
  const voile = document.createElement("div"); voile.style.cssText = "position:absolute;inset:0;background:radial-gradient(circle, #bff4ff, #0a6aa0);opacity:1;transition:opacity 1.6s;pointer-events:none;z-index:40"; C0.appendChild(voile);
  const bande = (h) => { const b = document.createElement("div"); b.style.cssText = `position:absolute;left:0;right:0;${h}:0;height:11vh;background:#000;transition:height 1.6s ease;z-index:39;pointer-events:none`; C0.appendChild(b); return b; }, B1 = bande("top"), B2 = bande("bottom");
  const ui = (css, html) => { const d = document.createElement("div"); d.style.cssText = "position:absolute;z-index:42;pointer-events:none;opacity:0;transition:opacity 1.6s;" + css; d.innerHTML = html; C0.appendChild(d); return d; };
  const chap = ui("left:0;right:0;top:36%;text-align:center;font:italic 400 clamp(18px,3.4vw,38px)/1.4 Georgia,serif;letter-spacing:.18em;color:#f3d27a;text-shadow:0 0 18px rgba(255,200,90,.6),0 3px 8px #000", "Les merveilles des profondeurs");
  const atl = ui("left:0;right:0;top:24%;text-align:center;font:700 clamp(34px,8vw,92px)/1 Georgia,serif;letter-spacing:.3em;color:#ffd77a;text-shadow:0 0 24px rgba(255,200,90,.8),0 0 70px rgba(60,220,210,.5),0 4px 10px #000;transition:opacity 2.4s", "ATLANTIDE<div style='font:italic 400 clamp(14px,2.4vw,24px)/1.8 Georgia,serif;letter-spacing:.3em;color:#bfeee8'>la cité engloutie</div>");
  const flash = document.createElement("div"); flash.style.cssText = "position:absolute;inset:0;background:radial-gradient(circle,rgba(220,250,255,.9),rgba(60,180,255,.35));opacity:0;transition:opacity .45s;pointer-events:none;z-index:38"; C0.appendChild(flash);
  // le monde, le Nautilus, les lumières (toutes ajoutées maintenant, derrière l'écran)
  const W = fondsMonde(PEU); W.G.position.copy(OFF2); SC.add(W.G); const NA = nautilus3D(), U = NA.userData; NA.rotation.order = "YZX"; W.G.add(NA); U.vitre.emissiveIntensity = 1.4; NA.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  const hemi = new THREE.HemisphereLight(0xa8f0ff, 0x18303a, 1.5); W.G.add(hemi); const sun = new THREE.DirectionalLight(0xd8f8ff, 1.8), sunT = new THREE.Object3D(); sun.position.set(30, 100, 20); W.G.add(sun); W.G.add(sunT); sun.target = sunT;
  const spot = new THREE.SpotLight(0xfff0d0, 0, 90, .42, .55, 1); spot.position.set(13.6, .6, 0); NA.add(spot); spot.target.position.set(45, -4, 0); NA.add(spot.target);
  const fais = new THREE.Mesh(new THREE.ConeGeometry(5, 32, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff0c0, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); fais.rotation.z = Math.PI / 2; fais.position.set(13.6 + 16, .3, 0); NA.add(fais);
  const ATL = [[800, -40, 0, 0xffd890, 90], [W.DEESSE.tete.x, W.DEESSE.tete.y, W.DEESSE.tete.z + 8, 0x9afcff, 90], [nCX, -12, nCZ, 0xffd890, 150], [nCX - 40, -50, nCZ + 120, 0xb08aff, 90], [nCX + 40, -50, nCZ - 110, 0x7afff0, 90]].map(([x, y, z, col, d]) => { const l = new THREE.PointLight(col, 0, d, 1); l.position.set(x, y, z); W.G.add(l); return l; });
  const fog0 = SC.fog, far0 = c.far, near0 = c.near, sob0 = SC.onBeforeRender, FOG = new THREE.Fog(0x1a86b8, 6, 130), fogC = new THREE.Color(0x1a86b8);
  const CACH = SC.children.filter(ob => ob !== W.G && ob.visible && !ob.isLight); CACH.forEach(ob => { ob.visible = false; });   // (Paris disparaît pendant le voyage : l'eau de la Seine, avec ses reflets de nuages, passait au-dessus des fonds)
  SC.fog = FOG; SC.onBeforeRender = function (...a) { FOG.color.copy(fogC); if (sob0) sob0.apply(this, a); }; c.far = 900; c.near = .1; c.updateProjectionMatrix(); p.g.visible = false;
  try { M.rendu.compile(SC, c); } catch (e) {}
  // la musique, l'horloge
  nVoixPrime(); const mus = new Audio("sons/nautilus-retour.mp3"); nMusFondu(mus, 2200); mus.play().catch(() => {}); let t0 = performance.now(); mus.addEventListener("playing", () => { const d = (performance.now() - t0) / 1000 - mus.currentTime; if (d > 0 && d < 3) t0 += d * 1000; }, { once: true });
  setTimeout(() => { voile.style.opacity = "0"; }, 150);
  const dits = new Set(), dire = (k, t, txt, ms) => { if (t >= k && !dits.has(k)) { dits.add(k); stFilm(txt, ms, "Capitaine Nemo"); nVoix(txt, mus); } };
  // l'eau : sa couleur, sa clarté, ses lumières, selon l'endroit
  const FOGK = [[0, 0x1f8fbf], [10, 0x135e92], [20, 0x0c3e72], [44, 0x0f4a7c], [50, 0x1a8ab8], [72, 0x146a92], [80, 0x041a30], [84, 0x020a18], [92, 0x031628], [98, 0x0a3a58], [104, 0x0e4c6c], [124, 0x0a3454], [128, 0x1a0a2c], [144, 0x1a0a2c], [151, 0x0f4a6a], [165, 0x1a7aa8], [177, 0x5ac8ec]];
  const FARK = [[0, 140], [10, 150], [48, 160], [74, 120], [80, 70], [84, 55], [92, 90], [98, 280], [104, 340], [124, 280], [128, 200], [146, 220], [151, 320], [165, 240], [177, 160]];
  const HEMK = [[0, 1.6], [10, .9], [44, .9], [50, 1.6], [74, 1.2], [81, .15], [93, .2], [100, 1.1], [124, 1.0], [128, .55], [146, .6], [152, 1.2], [177, 2.0]], SUNK = [[0, 2], [10, .8], [44, .8], [50, 1.8], [76, 1], [82, 0], [94, 0], [100, 1.1], [128, .4], [150, 1.2], [177, 2.4]];
  const RAIK = [[0, .8], [10, .6], [50, .8], [78, 0], [100, 0], [106, .35], [177, 1]], RVK = [[0, 0], [96, 0], [102, 1], [126, .6], [130, .25], [148, .4], [153, 1], [177, 1]], CAUK = [[0, .2], [50, .25], [76, 0], [100, 0], [104, .1], [177, .1]];
  const BIOK = [[0, 0], [78, 0], [83, 1], [93, 1], [99, 0]], SURK = [[0, 0], [168, 0], [177, .5]], SOLK = [[0, .5], [10, .25], [50, .5], [76, 0], [152, 0], [166, .4], [177, .8]], REVK = [[0, 0], [11, 0], [15, 1], [44, 1], [50, .15], [100, .15], [106, .75], [124, .5], [128, .05], [148, .1], [153, .7], [177, .4]];
  const N = new THREE.Vector3(), T = new THREE.Vector3(1, 0, 0), Td = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), SI = new THREE.Vector3(), cam = new THREE.Vector3(), vue = new THREE.Vector3(), Wv = new THREE.Vector3(), Wv2 = new THREE.Vector3(), Q = new THREE.Quaternion(), M4 = new THREE.Matrix4(), Np = new THREE.Vector3(), Nn = new THREE.Vector3();
  let tPrec = 0, fini = false, hits = 0, tHit = -9, tFuite = 0, roul = 0, yawP = 0, KF = null; const CMT = new THREE.Color();
  const KR = W.KR, KU = KR.userData, BA = W.BA, BAL = W.BAL, tgt = new THREE.Vector3(), nAx = new THREE.Vector3(), Q2 = new THREE.Quaternion(), att = new Array(10).fill(0), sK = 2.2, KD = new THREE.Vector3(1032 - nCX, 0, -44 - nCZ).normalize(), K0 = new THREE.Vector3(nCX + KD.x * 12, -23, nCZ + KD.z * 12), axe = new THREE.Vector3(12 / sK, 0, 0), BA0 = nPos(89.5, new THREE.Vector3()).add(new THREE.Vector3(1, -7, 4));
  /* (10.405) la foudre sur le Kraken, plus vraie : des éclairs fourchus (le trait se brise, se ramifie), un cœur blanc dans une gaine bleue, qui claquent par saccades ;
     puis le courant qui court le long des tentacules, les arcs qui dansent sur la coque, les gerbes d'étincelles et l'éclat bleu aux points d'impact */
  const FD = (() => { const MAXQ = 2600, pos = new Float32Array(MAXQ * 12), uv = new Float32Array(MAXQ * 8), col = new Float32Array(MAXQ * 12), idx = new Uint32Array(MAXQ * 6);
    for (let q = 0; q < MAXQ; q++) { idx.set([q * 4, q * 4 + 1, q * 4 + 2, q * 4, q * 4 + 2, q * 4 + 3], q * 6); uv.set([0, 0, 0, 1, 1, 1, 1, 0], q * 8); }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.setIndex(new THREE.BufferAttribute(idx, 1)); g.setDrawRange(0, 0);
    const tx = new THREE.CanvasTexture(toile(4, 64, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(.3, "rgba(255,255,255,.25)"); gr.addColorStop(.5, "rgba(255,255,255,1)"); gr.addColorStop(.7, "rgba(255,255,255,.25)"); gr.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = gr; c.fillRect(0, 0, w, h); }));
    const me = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: tx, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false })); me.frustumCulled = false; me.renderOrder = 9; W.G.add(me);
    const NS = 260, sp = new Float32Array(NS * 3), sc = new Float32Array(NS * 3), sv = [], sg = new THREE.BufferGeometry(); sg.setAttribute("position", new THREE.BufferAttribute(sp, 3)); sg.setAttribute("color", new THREE.BufferAttribute(sc, 3));
    for (let i = 0; i < NS; i++) { sv.push({ v: new THREE.Vector3(), l: 0 }); sp[i * 3 + 1] = -1e5; }
    const pts = new THREE.Points(sg, new THREE.PointsMaterial({ size: .22, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, toneMapped: false })); pts.frustumCulled = false; W.G.add(pts); let si = 0;
    const halT = new THREE.CanvasTexture(toile(64, 64, (c, w, h) => { const gr = c.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(.25, "rgba(170,220,255,.55)"); gr.addColorStop(1, "rgba(60,120,255,0)"); c.fillStyle = gr; c.fillRect(0, 0, w, h); }));
    const HAL = Array.from({ length: 5 }, () => { const s2 = new THREE.Sprite(new THREE.SpriteMaterial({ map: halT, color: 0xbfe6ff, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, opacity: 0 })); s2.renderOrder = 10; W.G.add(s2); return s2; });
    let nq = 0; const CL = new THREE.Vector3(), d = new THREE.Vector3(), vw = new THREE.Vector3(), pr = new THREE.Vector3(), mid = new THREE.Vector3(), tmp = new THREE.Vector3(), tmp2 = new THREE.Vector3();
    const quad = (a, b, w, r, gg, bb) => { if (nq >= MAXQ) return; d.subVectors(b, a); mid.addVectors(a, b).multiplyScalar(.5); vw.subVectors(CL, mid); pr.crossVectors(d, vw); const l = pr.length(); if (l < 1e-6) return; pr.multiplyScalar(w / 2 / l);
      pos.set([a.x - pr.x, a.y - pr.y, a.z - pr.z, a.x + pr.x, a.y + pr.y, a.z + pr.z, b.x + pr.x, b.y + pr.y, b.z + pr.z, b.x - pr.x, b.y - pr.y, b.z - pr.z], nq * 12); col.set([r, gg, bb, r, gg, bb, r, gg, bb, r, gg, bb], nq * 12); nq++; };
    const seg = (a, b, w, k) => { quad(a, b, w * 7, .12 * k, .3 * k, .9 * k); quad(a, b, w * 2.2, .35 * k, .6 * k, 1 * k); quad(a, b, w, k, k, k); };   /* (la gaine bleue, le halo, le cœur blanc) */
    const perp = (v, out) => { out.set(Math.random() - .5, Math.random() - .5, Math.random() - .5); out.addScaledVector(v, -out.dot(v) / Math.max(1e-6, v.lengthSq())); return out.normalize(); };
    const bolt = (A, B, w, k, gen, br) => { const L2 = []; L2.push(A.clone(), B.clone()); const len = A.distanceTo(B); let amp = len * .22;
      for (let gq = 0; gq < gen; gq++) { for (let i = L2.length - 1; i > 0; i--) { const p0 = L2[i - 1], p1 = L2[i], m = p0.clone().add(p1).multiplyScalar(.5); tmp.subVectors(p1, p0); m.addScaledVector(perp(tmp, tmp2), (Math.random() - .5) * 2 * amp); L2.splice(i, 0, m); } amp *= .52; }
      for (let i = 1; i < L2.length; i++) { const u = i / L2.length; seg(L2[i - 1], L2[i], w * (1 - .45 * u), k); }
      if (br > 0) for (let i = 2; i < L2.length - 2; i++) if (Math.random() < .09 * br) { const o = L2[i]; tmp.subVectors(B, A).normalize(); const fin = o.clone().addScaledVector(tmp, len * (.12 + Math.random() * .22)).addScaledVector(perp(tmp, tmp2), len * (.08 + Math.random() * .16)); bolt(o, fin, w * .5, k * .8, Math.max(2, gen - 2), br - 1); }
      return L2; };
    const etinc = (P, n, f = 1) => { for (let i = 0; i < n; i++) { const S2 = sv[si]; S2.l = .35 + Math.random() * .5; S2.v.set(Math.random() - .5, Math.random() - .2, Math.random() - .5).normalize().multiplyScalar((3 + Math.random() * 9) * f); sp.set([P.x, P.y, P.z], si * 3); si = (si + 1) % NS; } };
    let tCh = -1, ih = 0;
    return { maj(t, dt, tH, A0, cibles, hull, tent) { W.G.updateMatrixWorld(); CL.copy(c.position); W.G.worldToLocal(CL); nq = 0; const k = t - tH;
        /* (les saccades : la décharge claque trois, quatre fois, puis le courant court encore le long des bras et s'éteint) */
        const fl = k < 0 || k > 1.6 ? 0 : k < .09 ? 1 : k < .15 ? .15 : k < .27 ? 1 : k < .33 ? .1 : k < .46 ? .9 : k < .52 ? .2 : k < .62 ? .7 : 0, cr = k < 0 || k > 1.6 ? 0 : (1 - sm(.4, 1.6, k)) * (.6 + .4 * Math.random());
        if (fl > .05 && (t - tCh > .045 || tCh > t)) tCh = t;
        if (fl > .05) for (let i = 0; i < cibles.length; i++) { const B = cibles[i], A = A0[i % A0.length]; bolt(A, B, .2 + .1 * (i === 0), fl * (.85 + .3 * Math.random()), 6, 2); if (Math.random() < .5) etinc(B, 6, 1.3); }
        if (cr > .02) { for (const T2 of tent) { const n = T2.length, j0 = Math.floor(((t * 9 + T2.o) % 1) * (n - 3)); for (let j = j0; j < Math.min(n - 1, j0 + 5); j++) if (Math.random() < .8) bolt(T2[j], T2[j + 1], .07, cr, 3, 0); if (Math.random() < .3) etinc(T2[Math.min(n - 1, j0 + 2)], 2, .6); }
          for (let i = 0; i < 4; i++) { const a = hull[(Math.random() * hull.length) | 0], b = hull[(Math.random() * hull.length) | 0]; if (a.distanceTo(b) < 9) bolt(a, b, .06, cr * .8, 4, 1); } }
        g.attributes.position.needsUpdate = g.attributes.color.needsUpdate = true; g.setDrawRange(0, nq * 6); me.visible = nq > 0;
        for (let i = 0; i < NS; i++) { const S2 = sv[i]; if (S2.l <= 0) { sc[i * 3] = sc[i * 3 + 1] = sc[i * 3 + 2] = 0; continue; } S2.l -= dt; S2.v.multiplyScalar(1 - dt * 2.2); S2.v.y -= dt * 2; sp[i * 3] += S2.v.x * dt; sp[i * 3 + 1] += S2.v.y * dt; sp[i * 3 + 2] += S2.v.z * dt; const e = Math.max(0, Math.min(1, S2.l * 2.5)); sc[i * 3] = .7 * e; sc[i * 3 + 1] = .9 * e; sc[i * 3 + 2] = e; }
        sg.attributes.position.needsUpdate = sg.attributes.color.needsUpdate = true;
        HAL.forEach((h, i) => { const P = i < cibles.length ? cibles[i] : null, o = P ? Math.max(fl, cr * .35) * (.7 + .3 * Math.random()) : 0; h.material.opacity = o; h.visible = o > .01; if (P) { h.position.copy(P); h.scale.setScalar((i === 0 ? 16 : 9) * (.8 + .4 * Math.random())); } });
        return fl; },
      fin() { for (const o of [me, pts, ...HAL]) W.G.remove(o); } }; })();
  const CHB = { a: null, fin: false };
  const fin = (suite = true) => { if (fini) return; fini = true; if (CHB.a) { try { CHB.a.pause(); } catch (e) {} CHB.fin = true; } const v0 = mus.volume, ta = performance.now(); const fo = () => { const k = (performance.now() - ta) / 2400; if (k >= 1) { try { mus.pause(); } catch (e) {} return; } mus.volume = v0 * (1 - k); requestAnimationFrame(fo); }; fo();
    voile.style.transition = "opacity .9s"; voile.style.opacity = "1"; for (const d of [chap, atl, flash]) d.remove(); if (M.passerBtn) { M.passerBtn.remove(); M.passerBtn = null; }
    setTimeout(() => { const X = { W, NA, spot, fais, hemi, sun, ATL, fog0, far0, near0, sob0, FOG, fogC, voile, B1, B2, CACH }; FD.fin(); if (suite === "prom") nPromenade(L, o, X); else if (suite) retourNautilus(L, o, X); else nautFinTout(L, o, X, p); }, 950); };
  M.passerBtn = boutonPasser(() => fin(true));
  // les plans du film : [début, (t, u) => [caméra, regard], fov paysage, fov portrait]
  const R = (a, b, cc) => Wv.copy(N).addScaledVector(T, a).addScaledVector(UP, b).addScaledVector(SI, cc).clone(), V = (x, y, z) => new THREE.Vector3(x, y, z), oeil = () => KU.YE2[0].oe.getWorldPosition(Wv2).sub(OFF2).clone();
  const SH = [
    [0, (t) => [V(-38, -11, -16), N.clone()], 50],
    [6, (t) => [R(3 - (t - 6) * .4, .6, 9), R(6, 0, 0)], 42],
    [12, (t) => [nPos(19.5, new THREE.Vector3()).add(V(4, 3, -12)), N.clone()], 52],
    [19, (t) => [R(10, -6, 7), R(0, 3, 0)], 62],
    [25, (t) => [R(-6, 13, 4), R(8, 0, 0)], 50],
    [31, (t) => [R(-16, 3, -18), N.clone().lerp(BAL.position, .5)], 55],
    [38, (t) => [BAL.position.clone().add(V(4, -14, 7)), BAL.position.clone()], 62],
    [44, (t) => [R(6, 1, -6), R(22, 0, 0)], 48],
    [47, (t) => [R(24 - (t - 47) * 2, 12 - (t - 47) * 1.4, 16), N.clone()], 52],
    [54, (t) => [R(-13, 2.5, 9), R(5, 0, 0)], 50],
    [59.5, (t) => [R(4 - (t - 59.5) * .8, 4, 26), R(12, 8, 11)], 48],   // (les mantas de près, leur sillage de paillettes)
    [63, (t) => [R(5, -2.5, -13), N.clone()], 52],
    [66, (t) => [R(-20, 4.5, 0), R(25, 0, 0)], 55],
    [72, (t) => [V(585, nSOL(585, 18) + 3, 16), N.clone()], 50],
    [78, (t) => [V(655, -8, 18), N.clone()], 55],
    [84, (t) => [R(14, -1, 4), N.clone()], 48],
    [87, (t) => [BA.position.clone().add(V(-8 + (t - 87) * 1.2, 2.2, 15)), BA.position.clone().lerp(N, .35)], 48],
    [92, (t) => [R(-12, -7, 6), R(30, 12, 0)], 55],
    [98, (t) => [V(760 + (t - 98) * 3, -46, -16 + (t - 98)), V(880, -48, 25)], 58],
    [105, (t) => [W.DEESSE.base.clone().add(V(-30 + (t - 105) * .6, 10 + (t - 105) * 1.2, -6)), W.DEESSE.p.clone().add(V(0, 4, 0))], 58],
    [111, (t) => [V(905 + (t - 111) * 4, -8, -175 + (t - 111) * 2), V(nCX, -55, -10)], 55],
    [117, (t) => [R(-8, 2, -11), V(nCX, -40, nCZ)], 52],
    [122, (t) => [R(-14, 3, 4), V(nCX, -35, nCZ)], 50],
    [126, (t) => [oeil().add(KD.clone().multiplyScalar(17)).add(V(0, 2, 0)), oeil()], 35],
    [129, (t) => [V(1075, -30, -5), N.clone().lerp(KR.position, .5)], 58],
    [133, (t) => [R(-14, 4, -6), KR.position.clone()], 55],
    [136.5, (t) => [V(1010, -58, -55), N.clone().lerp(KR.position, .5).add(V(0, 8, 0))], 60],
    [140, (t) => [R(8, 2, 9), N.clone()], 50],
    [143, (t) => [R(-10, 6, 10), (KF || KR.position).clone()], 58],   // (la caméra ne le suit pas : il quitte le cadre)
    [150, (t) => { const a = -.9 + (t - 150) * .05; return [V(nCX + Math.cos(a) * 120, -28 + (t - 150) * .3, nCZ + Math.sin(a) * 120), V(nCX, -45, nCZ)]; }, 55],
    [158, (t) => [R(-6, -12, 5), R(0, 10, 0)], 60],
    [166, (t) => [V(1060, -42, -50), N.clone()], 52]];
  M.cine = { gel: true, fov: [56, 66], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, t = window.__nautForceT2 != null ? window.__nautForceT2 : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now; window.__nautT2 = t;
      if (t > 161.2 && !window.__nautSansProm) { fin("prom"); return; } if (t > 177.2 || (window.__nautForceT2 == null && tr > 200) || !M || M.L !== L) { fin(true); return; }
      for (const ob of CACH) ob.visible = false; nCielMer(SC);   // (Notre-Dame, à chaque image, rallume certaines choses : on les garde éteintes)
      // l'eau
      nKc(FOGK, t, fogC); FOG.color.copy(fogC); FOG.far = nK(FARK, t); FOG.near = Math.min(10, FOG.far * .08); W.ciel.material.color.copy(fogC).multiplyScalar(1.6); hemi.intensity = nK(HEMK, t); sun.intensity = nK(SUNK, t); hemi.color.copy(fogC).lerp(new THREE.Color(0xffffff), .6); W.raiV = nK(RVK, t);
      // le Nautilus avance tout seul sur son chemin
      nPos(t, N); nPos(t - .4, Np); nPos(t + .4, Nn); Td.subVectors(Nn, Np); const vit = Td.length() / .8; if (vit > .6) Td.normalize(); else Td.set(nCX - N.x, 0, nCZ - N.z).normalize();
      T.lerp(Td, Math.min(1, dt * 2)).normalize(); SI.crossVectors(T, UP).normalize(); const yaw = Math.atan2(-T.z, T.x); let dy = yaw - yawP; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); yawP = yaw; roul += (Math.max(-.35, Math.min(.35, -dy / Math.max(dt, .001) * .6)) - roul) * Math.min(1, dt * 1.5);
      const sec = (t > 130 && t < 143 ? .12 : 0) + (t - tHit < .5 ? .25 : 0); NA.position.copy(N).add(Wv.set((Math.random() - .5) * sec, Math.sin(t * .9) * .12 + (Math.random() - .5) * sec, (Math.random() - .5) * sec)); NA.rotation.set(roul + Math.sin(t * .6) * .02, yaw, Math.asin(Math.max(-.6, Math.min(.6, T.y)))); U.anime(t * (1 + vit * .1));
      // le fanal dans les abysses ; les lumières de la cité
      const fa = sm(80, 82, t) * (1 - sm(97, 101, t)); spot.intensity = fa * 110; fais.material.opacity = fa * .05; ATL.forEach((l, i) => { l.intensity = sm(94 + i * 1.5, 99 + i * 1.5, t) * (i === 2 ? 140 : 70) * (t > 128 && t < 146 && i === 2 ? .4 : 1); });
      // les bulles du Nautilus
      { const B = W.BUL; B.v = B.v || new Float32Array(B.n); for (let k = 0; k < 3; k++) { const i = (B.i = ((B.i || 0) + 1) % B.n); Wv.set(-13.2, (Math.random() - .5) * 1.2, (Math.random() - .5) * 1.2).applyEuler(NA.rotation).add(N); B.pos.set([Wv.x, Wv.y, Wv.z], i * 3); B.col.set([.8, .95, 1], i * 3); }
        for (let i = 0; i < B.n; i++) B.pos[i * 3 + 1] += dt * 1.6; B.geo.attributes.position.needsUpdate = true; B.geo.attributes.color.needsUpdate = true; }
      // la baleine qui nous dépasse
      { const on = t > 28 && t < 48; BAL.visible = on; if (on) { const a = sm(28, 48, t); BAL.position.copy(N).addScaledVector(T, -55 + 120 * a).addScaledVector(UP, 13 - 3 * a).addScaledVector(SI, 30 - 12 * a); BAL.userData.NG.forEach(n => { n.rotation.x = n.userData.sz * (.45 + .25 * Math.sin(t * .8)); n.rotation.y = -n.userData.sz * .35; }); BAL.rotation.set(Math.sin(t * .4) * .04, yaw - .15, Math.sin(t * .65) * .06); BAL.userData.qu.rotation.z = Math.sin(t * 1.3) * .32; } }
      // les raies mantas
      W.mantas.forEach((m, k) => { const on = t > 49 && t < 72; m.g.visible = on; if (!on) return; const e1 = 1 - sm(49, 56, t), e2 = sm(66, 72, t), off = [[6, 6, -13], [16, 8, 11], [-2, 10, 17], [24, 3, -4]][k];
        m.g.position.copy(N).addScaledVector(T, off[0] + 60 * e1 + Math.sin(t * .4 + k) * 2).addScaledVector(UP, off[1] + 30 * e2 + Math.sin(t * .7 + k) * 1.2).addScaledVector(SI, off[2] + Math.cos(t * .3 + k) * 2); m.g.rotation.set(Math.sin(t * .5 + k) * .1, yaw, .15 * e2); const f = Math.sin(t * 1.2 + k * 2) * .42; m.U.value = f; m.g.updateMatrixWorld();
        for (const sz of [-1, 1]) for (let r = 0; r < 2; r++) { const Mt = W.MTR, i = Mt.i; Mt.i = (Mt.i + 1) % Mt.n; Wv.set(-.4 - Math.random() * .6, f * 2.9, sz * (3.3 + Math.random() * .3)); m.g.localToWorld(Wv); Wv.sub(OFF2); Mt.pos[i * 3] = Wv.x; Mt.pos[i * 3 + 1] = Wv.y; Mt.pos[i * 3 + 2] = Wv.z; Mt.age[i] = 0; } });
      { const Mt = W.MTR, on = t > 49 && t < 74; Mt.m.visible = on; if (on) { for (let i = 0; i < Mt.n; i++) { const ag = (Mt.age[i] += dt), k = ag > 3 ? 0 : (1 - ag / 3) * (.5 + .5 * Math.sin(t * 14 + i * 2.3)); Mt.pos[i * 3 + 1] -= dt * .3; CMT.setHSL((i * .071 + t * .05) % 1, .9, .62); Mt.col[i * 3] = CMT.r * k; Mt.col[i * 3 + 1] = CMT.g * k; Mt.col[i * 3 + 2] = CMT.b * k; } Mt.geo.attributes.position.needsUpdate = Mt.geo.attributes.color.needsUpdate = true; } }
      // la baudroie
      { const on = t > 82 && t < 98; BA.visible = on; if (on) { const fu = sm(91, 96, t); BA.position.copy(BA0).add(Wv.set(fu * 6, -fu * 14, 0)); BA.rotation.set(0, Math.PI + Math.sin(t * .5) * .15, Math.sin(t * .8) * .05 - fu * .4); BA.userData.mach.rotation.z = .6 * sm(88.8, 89.4, t) * (1 - sm(90.6, 91.2, t)) + .05 * Math.sin(t * 2);
        BA.updateMatrix(); W.lanP.copy(BA.userData.lan.position); W.lanP.y += Math.sin(t * 1.7) * .15; W.lanP.applyMatrix4(BA.matrix); W.lanH.k = sm(84, 86, t) * (.8 + .3 * Math.sin(t * 5)) * (1 - fu); } else W.lanH.k = 0; }
      // le KRAKEN : il dort, enroulé autour de la tour ; il ouvre les yeux ; il se déroule et attaque ; l'éclair, trois fois ; il fuit
      const hitsT = [133.5, 137.5, 141.5]; while (hits < 3 && t >= hitsT[hits]) { hits++; tHit = hitsT[hits - 1]; if (t - tHit < .3) { nSon("eclair"); flash.style.transition = "none"; flash.style.opacity = ".75"; requestAnimationFrame(() => { flash.style.transition = "opacity .5s"; flash.style.opacity = "0"; }); } } if (hits >= 3) tFuite = 143;
      const vKr = t > 100 && t < 158; KR.visible = vKr; if (vKr) { const fu = tFuite && t > tFuite ? sm(tFuite, tFuite + 7, t) : 0, fv = tFuite && t > tFuite ? Math.pow(Math.min(1, (t - tFuite) / 9), 1.6) : 0, rec = t - tHit < 1.6 ? 1 - (t - tHit) / 1.6 : 0, lev = sm(128, 131, t) * (1 - fu);
        KR.scale.setScalar(sK); KR.position.copy(K0).add(Wv.set(KD.x * (4 * lev + rec * 3 + 10 * fu + 60 * fv) - KD.z * 260 * fv, 3 * lev + 18 * fu + 70 * fv + Math.sin(t * .5) * .4, KD.z * (4 * lev + rec * 3 + 10 * fu + 60 * fv) + KD.x * 260 * fv)); if (fu > 0 && !KF) KF = KR.position.clone().add(Wv.set(0, 8, 0));   // (il s'éloigne pour de bon, de plus en plus vite, et sort de l'image avant de disparaître dans le noir) KR.rotation.set(0, Math.atan2(KD.z, -KD.x), Math.sin(t * .5) * .03 - rec * .2 + .25 * lev - 1.2 * fu);   // (quand il fuit, il s'élance vers le haut, la tête la première, loin au-dessus de la cité)
        KR.updateMatrix(); tgt.copy(N).applyMatrix4(M4.copy(KR.matrix).invert()); for (let k = 0; k < 10; k++) { const devant = k >= 8 || k === 3 || k === 4; att[k] = devant ? sm(129.5 + (k % 4) * .4, 132 + (k % 4) * .4, t) * (1 - Math.max(rec * .8, fu)) * (k >= 8 ? .97 : .8) : 0; }
        nAx.copy(T).applyQuaternion(Q2.copy(KR.quaternion).invert()).normalize(); W.animeKraken(t, { enr: (1 - .45 * lev) * (1 - fu), axe, rh: 13.8 / sK, att, tgt, nAxe: nAx, nR: 2.5 / sK, recul: Math.max(rec * .5, fu * .8), ouvre: sm(126.4, 126.9, t) });
        KU.man.scale.set(1 + Math.sin(t * 1.2) * .04, 1 + Math.sin(t * 1.2 + 1) * .05, 1.05); KU.YE2.forEach(y => { y.oe.getWorldPosition(y.p); y.p.sub(OFF2); y.h2.p.copy(y.p); const k = sm(126.5, 127.2, t) * (1 - fu); y.h.s = 9; y.h.k = k * (1.1 + .3 * Math.sin(t * 3)) + rec * 1.5; y.h2.k = k * .35; }); } else KU.YE2.forEach(y => { y.h.k = y.h2.k = 0; });
      { const k = t - tHit, actif = k >= 0 && k < 1.6 && KR.visible; let fl = 0; if (actif) { const R2 = (x, y, z) => Wv.set(x, y, z).applyEuler(NA.rotation).add(N).clone();
          const A0 = [R2(-9, 1.6, 2.4), R2(-3, 2.5, -2), R2(4, 2.2, 2.1), R2(9, 1.4, -1.8)], ci = [8, 9, 3, 4], cibles = [KR.position.clone()].concat(ci.map(j => KU.BR[j].pts[8 + ((Math.random() * 10) | 0)].clone().applyMatrix4(KR.matrix)));
          const hull = []; for (let i = 0; i < 14; i++) { const x = -11 + i * 1.7, a = (i * 2.4) % 6.28; hull.push(R2(x, Math.cos(a) * 2.35, Math.sin(a) * 2.35)); }
          const tent = ci.map((j, n) => { const L3 = KU.BR[j].pts.map(p => p.clone().applyMatrix4(KR.matrix)); L3.o = n * .27; return L3; });
          fl = FD.maj(t, dt, tHit, A0, cibles, hull, tent); } else FD.maj(t, dt, -99, [], [], [], []); const ecl = fl > .05; U.vitre.emissiveIntensity = ecl ? 3.2 : 1.4; }
      if (tFuite && t > tFuite) { const E = W.ENC; E.v = E.v || []; if (!E.lance) { E.lance = true; for (let i = 0; i < E.n; i++) { E.pos.set([KR.position.x + (Math.random() - .5) * 8, KR.position.y + (Math.random() - .5) * 8, KR.position.z + (Math.random() - .5) * 8], i * 3); E.col.set([.08, .02, .1], i * 3); E.v[i] = [(Math.random() - .5) * 10, (Math.random() - .5) * 10, (Math.random() - .5) * 10]; } }
        for (let i = 0; i < E.n; i++) { const v = E.v[i]; E.pos[i * 3] += v[0] * dt; E.pos[i * 3 + 1] += v[1] * dt; E.pos[i * 3 + 2] += v[2] * dt; v[0] *= .97; v[1] *= .97; v[2] *= .97; } E.geo.attributes.position.needsUpdate = true; E.geo.attributes.color.needsUpdate = true; E.m.material.opacity = .85 * (1 - sm(tFuite + 4, tFuite + 9, t)); E.m.material.size = 12 + 18 * sm(tFuite, tFuite + 4, t); }
      // les paroles
      dire(3, t, "Regardez bien, mon ami… Peu d'hommes ont vu ce que vous allez voir.", 4800);
      dire(14, t, "Le royaume des méduses… Voyez : elles s'écartent pour nous laisser passer.", 5200);
      dire(23, t, "On les dirait faites de lumière… et de rêve.", 4600);
      /* (10.399) le chant de la baleine, juste après « Écoutez » : la musique se fait plus discrète le temps du chant */
      if (t >= 35.4 && !CHB.a && t < 40) { CHB.a = new Audio("sons/baleine.mp3"); CHB.a.volume = Math.min(1, (M.volumeGeneral ?? 1) * .95); CHB.a.play().catch(() => {}); CHB.a.onended = () => { CHB.fin = true; mus.volume = M.volumeGeneral ?? 1; }; }
      if (CHB.a && !CHB.fin) mus.volume = Math.min(mus.volume, (M.volumeGeneral ?? 1) * .42);
      dire(33, t, "Une baleine… Elle chante pour les siens. Écoutez.", 4600);
      dire(51, t, "Le grand récif. Des milliers de couleurs que le soleil ne voit jamais.", 5000);
      dire(57, t, "Des raies mantas… Elles nous font une escorte d'honneur.", 4400);
      dire(73, t, "Ces colonnes… Nous approchons.", 3600);
      dire(80.5, t, "Les abysses. J'allume le fanal.", 3600);
      dire(87.5, t, "Là… cette petite lumière… Une baudroie. Gardons nos distances.", 4600);
      dire(95, t, "Voici ce que la mer cache depuis dix mille ans…", 4800);
      dire(106, t, "La gardienne au trident veille encore sur sa cité.", 4600);
      dire(112, t, "Ses temples, ses jardins de pierre… Tout est resté comme les Atlantes l'ont laissé.", 5400);
      dire(119, t, "Arrêtez les machines… Regardez la tour.", 4000);
      dire(127, t, "Le Kraken !", 2400);
      dire(131, t, "Tenez-vous bien… J'électrise la coque !", 2600);
      dire(135.5, t, "Encore !", 1800); dire(139.5, t, "Une dernière fois !", 2000);
      dire(145, t, "Il s'enfuit vers le large… Paris est sauvé.", 4600);
      dire(150.5, t, "L'Atlantide retrouve sa paix. Gardons son secret, voulez-vous ?", 5600);
      dire(155.6, t, "Voulez-vous marcher dans ses rues ? Les scaphandres sont prêts.", 4600);   /* (10.396 : Nemo propose la promenade en scaphandre) */
      // les titres
      chap.style.opacity = t > 2 && t < 8 ? "1" : "0"; atl.style.opacity = t > 100.5 && t < 107 ? "1" : "0"; if (t > 175.4) { voile.style.transition = "opacity 1.8s"; voile.style.opacity = "1"; }
      // la caméra : le plan du moment ; un léger mouvement d'épaule, comme une vraie caméra
      let i = 0; while (i < SH.length - 1 && t >= SH[i + 1][0]) i++; const S2 = SH[i], tb = i < SH.length - 1 ? SH[i + 1][0] : 177.2, [A2, V2] = S2[1](t, (t - S2[0]) / (tb - S2[0]));
      const so = nSOL(A2.x, A2.z) + 1.5; if (A2.y < so) A2.y = so; const ep = .25 + (t > 130 && t < 143 ? .25 : 0); cam.copy(A2).add(Wv.set(Math.sin(t * .7) * ep, Math.sin(t * .9 + 1) * ep * .6, Math.cos(t * .6) * ep)); vue.copy(V2);
      if (t - tHit < .5) cam.add(Wv.set((Math.random() - .5) * .5, (Math.random() - .5) * .5, 0));
      c.position.copy(cam).add(OFF2); c.lookAt(vue.x + OFF2.x, vue.y + OFF2.y, vue.z + OFF2.z); M.cine.fov = [S2[2], S2[2] + 10]; c.getWorldQuaternion(Q);
      W.anime(t, dt, cam, Q, N, T, { rais: nK(RAIK, t), cau: nK(CAUK, t), neige: .5, reve: nK(REVK, t), bio: nK(BIOK, t), surf: nK(SURK, t), soleil: nK(SOLK, t) }); } };
}

/* la fin de toute l'aventure (ou quand on la passe) : on range tout, on rend Paris tel qu'il était */
function nautFinTout(L, o, X, p) {
  const SC = M.scene, c = M.camera; try { if (X.W && X.W.G.parent) SC.remove(X.W.G); if (X.NA && X.NA.parent) X.NA.parent.remove(X.NA); if (X.IN && X.IN.parent) SC.remove(X.IN); if (X.G3 && X.G3.parent) SC.remove(X.G3); } catch (e) {}
  nCielRend(SC); SC.fog = X.fog0; SC.onBeforeRender = X.sob0 || function () {}; c.far = X.far0; c.near = X.near0; c.updateProjectionMatrix(); if (X.CACH) { X.CACH.forEach(ob => { ob.visible = true; }); X.CACH = null; }
  for (const d of [X.B1, X.B2, X.titre, X.titre2]) if (d) d.remove(); finCine(); if (p) { p.g.visible = true; if (X.p0) p.g.position.copy(X.p0); } placerCamera(true); L.cineNaut = false;
  { const A2 = window.__valseND; if (A2) { A2._attente = false; A2._essai = false; A2._ecoute = false; A2.volume = 0; if (A2.paused) A2.play().catch(() => { A2._attente = true; }); } }   /* (10.399 : la musique des quais reprend après le Nautilus) */
  if (X.voile) { X.voile.style.transition = "opacity 1.4s"; X.voile.style.opacity = "0"; setTimeout(() => X.voile.remove(), 1500); }
  setTimeout(() => stFilm("🌊 Fin de l'aventure du Nautilus", 5000), 1200); }

/* (10.388) LE RETOUR — sur « Beneath the marble pillars ». 0 s : on remonte dans la lumière ; 14 s : dans le salon, devant la baie, Nemo parle ;
   40 s : la Seine s'allume devant Notre-Dame, le Nautilus revient ; 62 s : la trappe, on descend la passerelle ; 76 s : les adieux — « Ce n'est pas un adieu… c'est un au revoir. Non… plutôt un à bientôt. » ;
   130 s : Nemo redescend, la trappe se ferme, le fanal clignote trois fois ; le Nautilus s'enfonce, sa lueur s'en va le long du fleuve ; 156 s : la caméra monte vers Notre-Dame et le ciel — « À bientôt… » */
const nWarpK = [[0, 0], [12, 14], [36, 40], [56, 62], [69, 76], [112.5, 109.5], [124, 121.5], [127, 126], [131, 131.5], [136.5, 137], [140, 142], [145, 149], [148, 156], [155, 172], [156, 177], [200, 221]];
const nWarp = (t) => { let i = 0; while (i < nWarpK.length - 2 && t >= nWarpK[i + 1][0]) i++; const a = nWarpK[i], b = nWarpK[i + 1]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]); };   // (la fin suit la musique de 156 s : on garde la mise en scène, on règle son tempo)
/* (10.396) LA PROMENADE EN SCAPHANDRE — après le Kraken, Nemo propose de marcher dans l'Atlantide.
   Le Nautilus se pose au-dessus de la place ; une trappe ovale s'ouvre sous sa coque ; on descend en scaphandre de cuivre
   (casque à trois hublots, corselet boulonné, réservoir Rouquayrol dans le dos, semelles de plomb, comme dans le roman).
   Puis on joue : on avance à petits bonds, dans des bulles, entre les temples, parmi les méduses et les dauphins ;
   le manomètre baisse avec la musique ; on remonte en revenant sous la trappe, ou quand l'air s'épuise. */
function nScaphandre(o = {}) {
  const g = new THREE.Group(), S = (c, x) => new THREE.MeshStandardMaterial({ color: c, roughness: .8, ...x });
  const tTo = toile(128, 128, (c, w, h) => { c.fillStyle = "#fff"; c.fillRect(0, 0, w, h); for (let i = 0; i < w; i += 2) { c.fillStyle = "rgba(0,0,0,.07)"; c.fillRect(i, 0, 1, h); c.fillRect(0, i, w, 1); }
    for (let k = 0; k < 14; k++) { const x = Math.random() * w, y = Math.random() * h, r = 6 + Math.random() * 18, gr = c.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, "rgba(90,70,40,.22)"); gr.addColorStop(1, "rgba(90,70,40,0)"); c.fillStyle = gr; c.fillRect(0, 0, w, h); } });
  const tx = new THREE.CanvasTexture(tTo); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(2, 2); tx.colorSpace = THREE.SRGBColorSpace;
  const mT = S(o.toile ?? 0xd9c9a0, { map: tx, roughness: .95 }), mCu = S(o.cuivre ?? 0xc8743a, { metalness: .85, roughness: .3 }), mLa = S(0xdcb04a, { metalness: .9, roughness: .25 }),
    mVe = S(0x0b1a20, { metalness: .4, roughness: .05, emissive: 0x0a3a44, emissiveIntensity: .35 }), mCuir = S(0x5a3a22, { roughness: .7 }), mPl = S(0x585e62, { metalness: .6, roughness: .45 }), mPe = S(o.peau ?? 0xd9ab86), mRe = S(o.reservoir ?? 0x4e6050, { metalness: .4, roughness: .5 });
  const O = (geo, m, par, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) => { const e = new THREE.Mesh(geo, m); e.position.set(x, y, z); e.rotation.set(rx, ry, rz); e.scale.set(sx, sy, sz); par.add(e); return e; };
  const P = (par, x, y, z) => { const q = new THREE.Group(); q.position.set(x, y, z); par.add(q); return q; };
  const H = P(g, 0, .98, 0), T = P(H, 0, 0, 0);
  // les jambes, les bottes à semelle de plomb et bout de laiton
  const legs = [-1, 1].map(s => { const hip = P(H, s * .11, 0, 0); O(new THREE.CapsuleGeometry(.088, .34, 4, 12), mT, hip, 0, -.22, 0); const knee = P(hip, 0, -.45, 0); O(new THREE.SphereGeometry(.09, 12, 8), mT, knee);
    O(new THREE.CapsuleGeometry(.078, .3, 4, 12), mT, knee, 0, -.2, 0); const ft = P(knee, 0, -.44, 0); O(new THREE.CylinderGeometry(.085, .09, .1, 14), mCuir, ft, 0, .04, 0); O(new THREE.BoxGeometry(.16, .1, .3), mCuir, ft, 0, -.02, .05);
    O(new THREE.SphereGeometry(.085, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), mLa, ft, 0, -.06, .17, Math.PI / 2, 0, 0, .95, .8, .7); O(new THREE.BoxGeometry(.19, .05, .36), mPl, ft, 0, -.085, .04); O(new THREE.TorusGeometry(.088, .012, 6, 16), mLa, ft, 0, .06, 0, Math.PI / 2);
    return { hip, knee, ft }; });
  // le corps de toile, la ceinture, le réservoir Rouquayrol dans le dos
  O(new THREE.CapsuleGeometry(.2, .36, 6, 16), mT, T, 0, .33, 0, 0, 0, 0, 1.12, 1, .82); O(new THREE.CylinderGeometry(.215, .215, .07, 20), mCuir, T, 0, .06, 0, 0, 0, 0, 1.12, 1, .84); O(new THREE.BoxGeometry(.07, .06, .03), mLa, T, 0, .06, .18);
  O(new THREE.BoxGeometry(.3, .38, .13), mRe, T, 0, .42, -.25); for (const y of [.26, .58]) O(new THREE.BoxGeometry(.31, .025, .14), mLa, T, 0, y, -.25); O(new THREE.CylinderGeometry(.03, .03, .08, 10), mLa, T, .1, .64, -.25);
  { const cu = new THREE.CatmullRomCurve3([new THREE.Vector3(.1, .66, -.25), new THREE.Vector3(.2, .78, -.22), new THREE.Vector3(.2, .9, -.08)]); O(new THREE.TubeGeometry(cu, 12, .018, 6), S(0x2a2420), T); }
  if (o.nemo) for (let k = 0; k < 3; k++) O(new THREE.SphereGeometry(.022, 8, 6), mLa, T, -.08 + k * .08, .18, .18);
  // le corselet de cuivre, boulonné
  { const pr = [[.12, .78], [.17, .74], [.25, .66], [.31, .56], [.32, .52]].map(([r, y]) => new THREE.Vector2(r, y)); O(new THREE.LatheGeometry(pr, 28), mCu, T, 0, 0, 0, 0, 0, 0, 1.08, 1, .86);
    for (let k = 0; k < 10; k++) { const a = k / 10 * Math.PI * 2; O(new THREE.SphereGeometry(.024, 8, 6), mLa, T, Math.sin(a) * .335, .54, Math.cos(a) * .28); }
    O(new THREE.BoxGeometry(.11, .05, .01), mLa, T, 0, .6, .25, -.6); if (o.nemo) { const c = toile(64, 64, (x) => { x.fillStyle = "#d8b048"; x.fillRect(0, 0, 64, 64); x.fillStyle = "#3a2810"; x.font = "bold 50px Georgia"; x.textAlign = "center"; x.fillText("N", 32, 52); }); const t2 = new THREE.CanvasTexture(c); t2.colorSpace = THREE.SRGBColorSpace; O(new THREE.CircleGeometry(.065, 20), S(0xffffff, { map: t2, metalness: .6, roughness: .35 }), T, 0, .64, .262, -.62); } }
  // le casque : la sphère de cuivre, le hublot de face, les deux hublots de côté, celui du dessus, la soupape
  const K = P(T, 0, .9, 0); O(new THREE.SphereGeometry(.205, 28, 20), mCu, K, 0, 0, 0, 0, 0, 0, 1, 1.04, 1); O(new THREE.CylinderGeometry(.16, .17, .08, 24), mLa, K, 0, -.17, 0); O(new THREE.TorusGeometry(.162, .02, 8, 28), mLa, K, 0, -.13, 0, Math.PI / 2);
  const hub = (r, x, y, z, rx, ry) => { const q = P(K, x, y, z); q.rotation.set(rx, ry, 0); O(new THREE.TorusGeometry(r, .022, 10, 26), mLa, q); O(new THREE.CylinderGeometry(r + .012, r + .012, .045, 26), mLa, q, 0, 0, -.02, Math.PI / 2); O(new THREE.CircleGeometry(r * .92, 24), mVe, q, 0, 0, .012);
    for (let k = 0; k < 4; k++) { const a = k / 4 * Math.PI * 2 + .78; O(new THREE.SphereGeometry(.014, 6, 5), mLa, q, Math.cos(a) * (r + .028), Math.sin(a) * (r + .028), .01); } };
  hub(.085, 0, .01, .2, 0, 0); hub(.058, .2, .02, .02, 0, Math.PI / 2); hub(.058, -.2, .02, .02, 0, -Math.PI / 2); hub(.045, 0, .17, .1, -1.0, 0);
  O(new THREE.CylinderGeometry(.03, .035, .07, 10), mLa, K, .06, .19, -.09, -.4); O(new THREE.TorusGeometry(.05, .012, 6, 14, Math.PI), mLa, K, 0, .2, -.02, 0, Math.PI / 2, 0);
  const valve = P(K, .06, .24, -.12);
  // les bras, les manchettes de cuir, les mains nues
  const arms = [-1, 1].map(s => { const sh = P(T, s * .29, .62, 0); O(new THREE.SphereGeometry(.09, 12, 8), mT, sh); O(new THREE.CapsuleGeometry(.075, .24, 4, 12), mT, sh, 0, -.17, 0); const el = P(sh, 0, -.34, 0);
    O(new THREE.CapsuleGeometry(.066, .2, 4, 12), mT, el, 0, -.13, 0); O(new THREE.CylinderGeometry(.075, .07, .09, 14), mCuir, el, 0, -.26, 0); O(new THREE.SphereGeometry(.055, 12, 10), mPe, el, 0, -.35, .01, 0, 0, 0, .85, 1.25, .7); return { sh, el }; });
  g.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  return { g, H, T, K, legs, arms, valve };
}
// la pose : bond (0 au sol, 1 en l'air), allure (0 arrêt, 1 marche), suspendu (descente du sas)
function nPoseScaph(D, air, allure, susp, t) {
  const L = D.legs, A = D.arms, br = Math.sin(t * 1.3) * .04;
  if (susp) { for (const [i, l] of L.entries()) { l.hip.rotation.x = .1 + .08 * Math.sin(t * 2 + i); l.knee.rotation.x = .25; } for (const [i, a] of A.entries()) { a.sh.rotation.set(-.4, 0, (i ? -1 : 1) * .5); a.el.rotation.x = -.5; } D.T.rotation.x = 0; D.H.position.y = .98; return; }
  const cr = (1 - air) * allure;   // (l'accroupi de l'atterrissage)
  for (const [i, l] of L.entries()) { const s = i ? 1 : -1; l.hip.rotation.x = -(.35 * air + .5 * cr) * allure + s * .05 * allure; l.knee.rotation.x = (.55 * air + .95 * cr) * allure + .05; l.ft.rotation.x = -.25 * cr * allure; }
  D.H.position.y = .98 - .13 * cr;
  D.T.rotation.x = (.14 + .1 * cr) * allure + br * .3;
  for (const [i, a] of A.entries()) { const s = i ? -1 : 1; a.sh.rotation.set(-.25 * allure - .35 * air * allure + br, 0, s * (.32 + .3 * air * allure)); a.el.rotation.x = -.45 - .2 * allure; }
}
// un grand dauphin (d'après les photos) : le melon arrondi, le bec court bien marqué, le sourire, l'œil ; le dos gris sombre, les flancs gris clair, le ventre blanc ;
// l'aileron en faucille, les nageoires pectorales, la caudale échancrée ; le corps ondule tout entier (dans le shader), de la tête à la queue
/* (10.406) le requin-marteau, d'après les photos : le céphalofoil large et plat, les yeux au bout, la bouche dessous, les cinq fentes des branchies ;
   le grand aileron en faucille, la deuxième dorsale, les pectorales effilées, la caudale au long lobe supérieur ; le dos gris bronze, le ventre blanc ; il ondule de côté */
function nRequin() {
  const g = new THREE.Group(), LG = 4.5, NS = 56, NR = 28, K = [[0, .05, .1, 0], [.04, .1, .15, 0], [.1, .2, .21, 0], [.2, .31, .27, .01], [.3, .36, .29, .02], [.42, .35, .27, .02], [.55, .29, .21, .02], [.68, .2, .14, .02], [.8, .11, .08, .03], [.9, .07, .05, .04], [1, .045, .03, .05]];
  const prof = (s) => { let i = 0; while (i < K.length - 2 && K[i + 1][0] < s) i++; const a = K[i], b = K[i + 1], u = (s - a[0]) / (b[0] - a[0]), e = u * u * (3 - 2 * u); return [a[1] + (b[1] - a[1]) * e, a[2] + (b[2] - a[2]) * e, a[3] + (b[3] - a[3]) * e]; };
  const DOS = new THREE.Color(0x3a4a5a), FL = new THREE.Color(0x6a7c8a), VE = new THREE.Color(0xc8d6de), C = new THREE.Color();
  const vs = [], cs = [], ix = []; for (let i = 0; i <= NS; i++) { const s = i / NS, [h, w, c] = prof(s), z = LG / 2 - s * LG;
    for (let j = 0; j <= NR; j++) { const th = j / NR * Math.PI * 2, sy = Math.sin(th), sx = Math.cos(th); vs.push(w * sx, c + h * sy * (sy < 0 ? .85 : 1), z);
      if (sy > .2) C.copy(DOS); else if (sy > -.15) C.copy(FL).lerp(DOS, (sy + .15) / .35); else if (sy > -.45) C.copy(VE).lerp(FL, (sy + .45) / .3); else C.copy(VE); cs.push(C.r, C.g, C.b); } }
  for (let i = 0; i < NS; i++) for (let j = 0; j < NR; j++) { const a = i * (NR + 1) + j, b = a + NR + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.Float32BufferAttribute(vs, 3)); geo.setAttribute("color", new THREE.Float32BufferAttribute(cs, 3)); geo.setIndex(ix); geo.computeVertexNormals();
  const U = { uPh: { value: 0 }, uA: { value: .22 } };
  const mat = (o) => { const m = new THREE.MeshStandardMaterial({ roughness: .45, metalness: .05, ...o }); m.onBeforeCompile = (sh) => { sh.uniforms.uPh = U.uPh; sh.uniforms.uA = U.uA;
    sh.vertexShader = "uniform float uPh; uniform float uA;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\n float zn = clamp((1.2 - position.z) / 3.6, 0.0, 1.0); transformed.x += uA * (pow(zn, 1.6) * sin(uPh - zn * 3.2) - 0.08 * sin(uPh));"); }; return m; };
  const mC = mat({ vertexColors: true }), mF = mat({ color: 0x3c4a58, side: THREE.DoubleSide }), mV = mat({ color: 0xa4b4c0, side: THREE.DoubleSide }); g.add(new THREE.Mesh(geo, mC));
  const pose = (ge, x, y, z, rx, ry, rz) => { ge.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(1, 1, 1))); ge.computeVertexNormals(); return ge; };
  const ext = (sh, d) => { const ge = new THREE.ExtrudeGeometry(sh, { depth: d, bevelEnabled: true, bevelThickness: d * .45, bevelSize: d * .45, bevelSegments: 2, curveSegments: 12 }); ge.translate(0, 0, -d / 2); return ge; };
  const forme = (pts) => { const sh = new THREE.Shape(); sh.moveTo(pts[0][0], pts[0][1]); sh.splineThru(pts.slice(1).map(p => new THREE.Vector2(p[0], p[1]))); sh.closePath(); return sh; };
  const zH = LG / 2 - .1;
  // le marteau : vu de dessus, l'avant presque droit avec son échancrure au milieu, les bouts arrondis où sont les yeux, l'arrière qui rejoint le cou
  { const R = [[0, .085], [.1, .1], [.3, .094], [.48, .078], [.58, .045], [.6, -.005], [.575, -.05], [.46, -.065], [.26, -.075], [.14, -.13]], P = [...R, ...R.slice(1).reverse().map(([x, y]) => [-x, y])];
    const ge = ext(forme(P), .07); ge.rotateX(Math.PI / 2); const hm = new THREE.Mesh(pose(ge, 0, .02, zH, 0, 0, 0), mC);
    const cH = ge.attributes.position, col = new Float32Array(cH.count * 3); for (let i = 0; i < cH.count; i++) { const k = cH.getY(i) > .02 ? DOS : VE; col.set([k.r, k.g, k.b], i * 3); } ge.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.add(hm); }
  // les yeux, au bout du marteau
  const mN = new THREE.MeshStandardMaterial({ color: 0x0c0c0c, roughness: .1 }); for (const sx of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.035, 10, 8), mN); e.position.set(sx * .6, .02, zH - .005); g.add(e); }
  const mGi = new THREE.MeshStandardMaterial({ color: 0x3a4146, roughness: .6 });
  // la bouche, en croissant sous la tête ; les fentes des branchies
  { const pts = []; for (let k = 0; k <= 12; k++) { const a = (k / 12 - .5) * 2.2; pts.push(new THREE.Vector3(Math.sin(a) * .13, -.12 + (1 - Math.cos(a)) * .01, zH - .2 - (1 - Math.cos(a)) * .07)); } g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 14, .014, 5), new THREE.MeshStandardMaterial({ color: 0x2a1414, roughness: .6 }))); }
  for (const sx of [-1, 1]) for (let k = 0; k < 5; k++) { const s = .14 + k * .022, [h, w, c] = prof(s), z = LG / 2 - s * LG, pts = []; for (let j = 0; j <= 4; j++) { const th = -.55 + j * .2; pts.push(new THREE.Vector3(sx * w * Math.cos(th) * 1.01, c + h * Math.sin(th), z)); } g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 6, .005, 4), mGi)); }
  // la première dorsale, haute et en faucille ; la deuxième, petite ; l'anale
  { const [h, , c] = prof(.3); g.add(new THREE.Mesh(pose(ext(forme([[.32, 0], [.2, .38], [.02, .78], [-.22, .95], [-.12, .55], [-.18, .18], [-.3, .02]]), .035), 0, c + h - .04, LG / 2 - .32 * LG, 0, -Math.PI / 2, 0), mF)); }
  { const [h, , c] = prof(.72); g.add(new THREE.Mesh(pose(ext(forme([[.12, 0], [.04, .14], [-.06, .24], [-.04, .1], [-.14, .02]]), .02), 0, c + h - .02, LG / 2 - .72 * LG, 0, -Math.PI / 2, 0), mF)); }
  { const [h, , c] = prof(.7); g.add(new THREE.Mesh(pose(ext(forme([[.12, 0], [.04, -.12], [-.08, -.22], [-.05, -.08], [-.14, -.02]]), .02), 0, c - h * .85 + .02, LG / 2 - .7 * LG, 0, -Math.PI / 2, 0), mV)); }
  // les pectorales, longues et effilées, tirées vers l'arrière ; les pelviennes
  for (const sx of [-1, 1]) { const [h, w, c] = prof(.24); const ge = ext(forme([[.18, .02], [0, .03], [-.3, -.12], [-.62, -.3], [-.45, -.14], [-.1, -.06], [.12, -.03]]), .025); pose(ge, 0, 0, 0, 0, sx > 0 ? -Math.PI / 2 + .45 : Math.PI / 2 - .45, 0); ge.rotateZ(sx * 1.15); ge.translate(sx * w * .8, c - h * .55, LG / 2 - .24 * LG); ge.computeVertexNormals(); g.add(new THREE.Mesh(ge, mV));
    const [h2, w2, c2] = prof(.58); const gp = pose(ext(forme([[.08, 0], [-.04, -.06], [-.18, -.14], [-.1, -.03]]), .015), 0, 0, 0, 0, sx > 0 ? -Math.PI / 2 + .3 : Math.PI / 2 - .3, 0); gp.rotateZ(sx * .9); gp.translate(sx * w2 * .6, c2 - h2 * .75, LG / 2 - .58 * LG); gp.computeVertexNormals(); g.add(new THREE.Mesh(gp, mV)); }
  // la caudale : le grand lobe du haut, l'encoche sous la pointe, le petit lobe du bas
  { const [, , c] = prof(1); g.add(new THREE.Mesh(pose(ext(forme([[.06, .06], [-.25, .3], [-.62, .62], [-.98, .82], [-.9, .62], [-.72, .4], [-.62, .2], [-.52, .1], [-.5, .02], [-.42, -.2], [-.38, -.42], [-.22, -.22], [.04, -.05]]), .025), 0, c, -LG / 2 + .08, 0, -Math.PI / 2, 0), mF)); }
  g.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  return { g, U };
}
function nDauphin() {
  const g = new THREE.Group(), LG = 2.3, NS = 64, NR = 32, K = [[0, .012, .012, -.03], [.03, .034, .038, -.032], [.065, .044, .05, -.03], [.085, .075, .08, -.012], [.11, .14, .13, .03], [.15, .19, .17, .045],
    [.22, .25, .22, .04], [.32, .29, .255, .03], [.44, .3, .26, .02], [.56, .28, .23, .02], [.68, .23, .17, .02], [.78, .17, .11, .02], [.87, .125, .07, .015], [.94, .09, .045, .005], [1, .05, .03, 0]];
  const prof = (s) => { let i = 0; while (i < K.length - 2 && K[i + 1][0] < s) i++; const a = K[i], b = K[i + 1], u = (s - a[0]) / (b[0] - a[0]), e = u * u * (3 - 2 * u); return [a[1] + (b[1] - a[1]) * e, a[2] + (b[2] - a[2]) * e, a[3] + (b[3] - a[3]) * e]; };
  const DOS = new THREE.Color(0x4e5964), FL = new THREE.Color(0x8f9aa4), VE = new THREE.Color(0xe4e7ea), C = new THREE.Color();
  const vs = [], cs = [], ix = []; for (let i = 0; i <= NS; i++) { const s = Math.pow(i / NS, 1.15), [h, w, c] = prof(s), z = LG / 2 - s * LG;
    for (let j = 0; j <= NR; j++) { const th = j / NR * Math.PI * 2, sy = Math.sin(th), sx = Math.cos(th); let y = c + h * sy * (sy < 0 ? .92 : 1), x = w * sx; vs.push(x, y, z);
      const ca = .12 + .08 * Math.sin(s * 10) - (s > .25 && s < .55 ? .1 * Math.sin((s - .25) / .3 * Math.PI) : 0); if (sy > ca + .25) C.copy(DOS); else if (sy > ca - .1) C.copy(FL).lerp(DOS, (sy - (ca - .1)) / .35); else if (sy > -.55) C.copy(VE).lerp(FL, (sy + .55) / (ca + .45)); else C.copy(VE);
      if (s < .075) C.lerp(FL, .5); cs.push(C.r, C.g, C.b); } }
  for (let i = 0; i < NS; i++) for (let j = 0; j < NR; j++) { const a = i * (NR + 1) + j, b = a + NR + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.Float32BufferAttribute(vs, 3)); geo.setAttribute("color", new THREE.Float32BufferAttribute(cs, 3)); geo.setIndex(ix); geo.computeVertexNormals();
  const U = { uPh: { value: 0 }, uA: { value: .13 } };
  const mat = (o) => { const m = new THREE.MeshStandardMaterial({ roughness: .3, metalness: .05, ...o }); m.onBeforeCompile = (sh) => { sh.uniforms.uPh = U.uPh; sh.uniforms.uA = U.uA;
    sh.vertexShader = "uniform float uPh; uniform float uA;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\n float zn = clamp((0.35 - position.z) / 1.6, 0.0, 1.0); transformed.y += uA * (pow(zn, 1.7) * sin(uPh - zn * 2.6) - 0.12 * sin(uPh + 1.2) * clamp((position.z - 0.5) / 0.75, 0.0, 1.0));"); }; return m; };
  const mC = mat({ vertexColors: true }), mF = mat({ color: 0x4a5560, side: THREE.DoubleSide }); g.add(new THREE.Mesh(geo, mC));
  const pose = (ge, x, y, z, rx, ry, rz) => { ge.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(1, 1, 1))); ge.computeVertexNormals(); return ge; };
  const ext = (sh, d) => new THREE.ExtrudeGeometry(sh, { depth: d, bevelEnabled: true, bevelThickness: d * .45, bevelSize: d * .45, bevelSegments: 3, curveSegments: 14 });
  // l'aileron, en faucille, couché vers l'arrière
  { const s = new THREE.Shape(); s.moveTo(.16, 0); s.bezierCurveTo(.1, .12, .02, .27, -.12, .34); s.bezierCurveTo(-.09, .24, -.12, .12, -.24, 0); s.closePath(); const ge = ext(s, .018); ge.translate(0, 0, -.009); g.add(new THREE.Mesh(pose(ge, 0, .27, -.02, 0, -Math.PI / 2, 0), mF)); }
  // les nageoires pectorales, larges, au bout arrondi
  for (const sx of [-1, 1]) { const s = new THREE.Shape(); s.moveTo(0, .05); s.bezierCurveTo(-.08, .06, -.22, .0, -.3, -.07); s.bezierCurveTo(-.26, -.1, -.14, -.08, 0, -.04); s.closePath(); const ge = ext(s, .012); ge.translate(0, 0, -.006);
    g.add(new THREE.Mesh(pose(ge, sx * .17, -.11, .58, -.15, sx > 0 ? -Math.PI / 2 + .35 : Math.PI / 2 - .35, sx * -.55), mF)); }
  // la caudale : deux lobes en croissant, l'échancrure au milieu
  { const s = new THREE.Shape(); s.moveTo(0, .02); s.bezierCurveTo(.12, .04, .3, -.02, .4, -.16); s.bezierCurveTo(.3, -.13, .14, -.12, .02, -.2); s.lineTo(0, -.15); s.lineTo(-.02, -.2); s.bezierCurveTo(-.14, -.12, -.3, -.13, -.4, -.16); s.bezierCurveTo(-.3, -.02, -.12, .04, 0, .02);
    const ge = ext(s, .016); ge.translate(0, 0, -.008); ge.scale(1.25, 1.25, 1); g.add(new THREE.Mesh(pose(ge, 0, 0, -LG / 2 + .06, Math.PI / 2, 0, 0), mF)); }
  // les yeux, le sourire
  const mN = new THREE.MeshStandardMaterial({ color: 0x0c0c0e, roughness: .15 }), mB = new THREE.MeshBasicMaterial({ color: 0xffffff });
  for (const sx of [-1, 1]) { const [h, w, c] = prof(.13), z = LG / 2 - .13 * LG; const e = new THREE.Mesh(new THREE.SphereGeometry(.02, 10, 8), mN); e.position.set(sx * w * .9, c + .005, z); g.add(e); const r = new THREE.Mesh(new THREE.SphereGeometry(.006, 6, 4), mB); r.position.set(sx * w * .9 + sx * .015, c + .012, z + .008); g.add(r);
    const pts = []; for (let k = 0; k <= 10; k++) { const s = .005 + k / 10 * .1, [h2, w2, c2] = prof(s), up = k > 7 ? (k - 7) * .006 : 0; pts.push(new THREE.Vector3(sx * w2 * 1.0, c2 - h2 * .25 + up, LG / 2 - s * LG)); }
    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 16, .0045, 5), mN)); }
  g.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  return { g, U };
}
// une méduse de lumière : la cloche, le cœur, les filaments
function nMeduse(col) {
  const g = new THREE.Group(), C = new THREE.Color(col), mB = new THREE.MeshBasicMaterial({ color: C, transparent: true, opacity: .42, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false });
  const cl = new THREE.Mesh(new THREE.SphereGeometry(.6, 22, 12, 0, Math.PI * 2, 0, Math.PI / 2), mB); cl.scale.y = .75; g.add(cl);
  const co = new THREE.Mesh(new THREE.SphereGeometry(.26, 14, 10), new THREE.MeshBasicMaterial({ color: C.clone().lerp(new THREE.Color(0xffffff), .5), transparent: true, opacity: .75, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); co.position.y = .12; g.add(co);
  const NF = 8, NP = 10, pos = new Float32Array(NF * (NP - 1) * 2 * 3), geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  const fil = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: C, transparent: true, opacity: .55, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); fil.frustumCulled = false; g.add(fil);
  const maj = (t) => { const pu = 1 + .12 * Math.sin(t * 2.2); cl.scale.set(pu, .75 / pu, pu); let k = 0;
    for (let f = 0; f < NF; f++) { const a = f / NF * Math.PI * 2, r = .45; let px = Math.cos(a) * r, pz = Math.sin(a) * r, py = 0;
      for (let i = 1; i < NP; i++) { const nx = Math.cos(a) * r * (1 - i * .05) + Math.sin(t * 1.6 + i * .7 + f) * .06 * i, nz = Math.sin(a) * r * (1 - i * .05) + Math.cos(t * 1.3 + i * .6 + f) * .06 * i, ny = -i * .22;
        pos[k++] = px; pos[k++] = py; pos[k++] = pz; pos[k++] = nx; pos[k++] = ny; pos[k++] = nz; px = nx; py = ny; pz = nz; } } geo.attributes.position.needsUpdate = true; };
  return { g, maj };
}
/* (10.407) la trappe ouverte sous le Nautilus et son puits éclairé : pour la promenade en scaphandre, et pour la sortie du robot devant le Titanic */
function nSasOuvert(NA) {
    const U = NA.userData; if (U.sasB) U.sasB.visible = false; const TR = new THREE.Group(); TR.position.set(1.2, -2.18, 0); NA.add(TR); const mLa = new THREE.MeshStandardMaterial({ color: 0xd8ac48, metalness: .9, roughness: .28 });
    { const an = new THREE.Mesh(new THREE.TorusGeometry(.95, .09, 10, 40), mLa); an.rotation.x = Math.PI / 2; an.scale.set(1.35, 1, 1); TR.add(an);
      /* (10.405) le puits du sas : la coque, la quille et le cerclage sont vraiment ouverts au-dessus de la trappe ; dedans, un puits de tôle rivetée, éclairé, avec son échelle et son plafond */
      const HP = 2.3, AX = 1.24, AZ = .92, mPu = new THREE.MeshStandardMaterial({ color: 0xb08860, metalness: .5, roughness: .55, emissive: 0x4a2c12, emissiveIntensity: .55, side: THREE.BackSide });
      const pu = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, HP, 36, 1, true), mPu); pu.scale.set(AX, 1, AZ); pu.position.y = HP / 2 - .12; TR.add(pu);
      const pla = new THREE.Mesh(new THREE.CircleGeometry(1, 36), new THREE.MeshStandardMaterial({ color: 0x8a6440, metalness: .5, roughness: .5, emissive: 0x3a220e, emissiveIntensity: .6 })); pla.rotation.x = Math.PI / 2; pla.scale.set(AX, AZ, 1); pla.position.y = HP - .12; TR.add(pla);
      const lp = new THREE.Mesh(new THREE.SphereGeometry(.16, 14, 10), new THREE.MeshBasicMaterial({ color: 0xffd890, fog: false })); lp.position.y = HP - .22; TR.add(lp); const cg = new THREE.Mesh(new THREE.TorusGeometry(.19, .025, 6, 16), mLa); cg.rotation.x = Math.PI / 2; cg.position.y = HP - .2; TR.add(cg);
      for (const y of [.35, 1.05, 1.75]) { const ce = new THREE.Mesh(new THREE.TorusGeometry(1, .035, 6, 40), mLa); ce.rotation.x = Math.PI / 2; ce.scale.set(AX - .03, AZ - .03, 1); ce.position.y = y; TR.add(ce); }
      for (const sx of [-.24, .24]) { const mo = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, HP, 6), mLa); mo.position.set(sx, HP / 2 - .3, -AZ + .1); TR.add(mo); }
      for (let k = 0; k < 7; k++) { const ba = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, .48, 6), mLa); ba.rotation.z = Math.PI / 2; ba.position.set(0, -.1 + k * .32, -AZ + .1); TR.add(ba); } }
    /* la découpe : un octogone inscrit dans l'ovale de la trappe (le bord est caché sous l'anneau de laiton) ; tous les matériaux du Nautilus, sauf ceux du sas */
    const CLM = new Set(); NA.traverse(o => { if (o.isMesh && !TR.getObjectById(o.id) && o !== TR) for (const m of [].concat(o.material)) CLM.add(m); });
    const CLP = []; for (let k = 0; k < 8; k++) CLP.push(new THREE.Plane()); CLP.push(new THREE.Plane(), new THREE.Plane()); const CLl = [];
    for (let k = 0; k < 8; k++) { const ph = (k + .5) / 8 * Math.PI * 2, n = new THREE.Vector3(Math.cos(ph) / 1.24, 0, Math.sin(ph) / .92), l = n.length(); CLl.push(new THREE.Plane(n.divideScalar(l), -Math.cos(Math.PI / 8) / l)); }
    CLl.push(new THREE.Plane(new THREE.Vector3(0, -1, 0), -.75), new THREE.Plane(new THREE.Vector3(0, 1, 0), -.9));
    const majClip = () => { TR.updateWorldMatrix(true, false); for (let k = 0; k < CLl.length; k++) CLP[k].copy(CLl[k]).applyMatrix4(TR.matrixWorld); };
    const clip0 = M.rendu.localClippingEnabled; M.rendu.localClippingEnabled = true; majClip(); for (const m of CLM) { m.clippingPlanes = CLP; m.clipIntersection = true; m.needsUpdate = true; }
    const sansClip = () => { M.rendu.localClippingEnabled = clip0; for (const m of CLM) { m.clippingPlanes = null; m.clipIntersection = false; m.needsUpdate = true; } };
    const PT = new THREE.Group(); PT.position.set(-1.25, -.02, 0); TR.add(PT); { const ge = new THREE.CircleGeometry(.92, 36); ge.scale(1.35, 1, 1); ge.translate(1.25, 0, 0); const d = new THREE.Mesh(ge, new THREE.MeshStandardMaterial({ color: 0x6a4a30, metalness: .7, roughness: .4, side: THREE.DoubleSide })); d.rotation.x = Math.PI / 2; PT.add(d);
      for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2, b = new THREE.Mesh(new THREE.SphereGeometry(.05, 6, 5), mLa); b.position.set(1.25 + Math.cos(a) * 1.15, -.03, Math.sin(a) * .8); PT.add(b); } const vo = new THREE.Mesh(new THREE.TorusGeometry(.3, .04, 8, 20), mLa); vo.position.set(1.25, -.06, 0); vo.rotation.x = Math.PI / 2; PT.add(vo); }
    const LT = new THREE.PointLight(0xffc070, 0, 14, 1.6); LT.position.set(0, -1, 0); TR.add(LT);
  return { TR, PT, LT, majClip, sansClip: () => { sansClip(); if (U.sasB) U.sasB.visible = true; } }; }
function nPromenade(L, o, X) {
  if (!M) return; const p = M.gens.get(M.moiNum); if (!p) { retourNautilus(L, o, X); return; } L.cineNaut = true;
  const PEU = PETIT || MOBILE || GPU_MODESTE, SC = M.scene, c = M.camera, C0 = M.ctx.conteneur || document.body, sm = nSm, W = X.W, NA = X.NA, U = NA.userData, OFF2 = W.G.position.clone(), voile = X.voile;
  const R0 = 85, R1 = 125, CX = nCX, CZ = nCZ, gnd = (x, z) => W.solM ? W.solM(x, z) : nSOL(x, z), V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const COLL = [...[[.6, 102, 1], [1.9, 104, 1.1], [3.6, 102, .95], [5.1, 105, 1.05]].map(([a, r, s]) => [CX + Math.cos(a) * r, CZ + Math.sin(a) * r, 8.6 * s]), ...[[2.85, 92], [3.43, 92], [1.2, 88], [4.4, 88], [.1, 90], [5.6, 95]].map(([a, r]) => [CX + Math.cos(a) * r, CZ + Math.sin(a) * r, 3.2])];
  // (10.399) les obstacles de la cité, pour que les dauphins les contournent : l'acropole et sa tour, la terrasse, la colonnade, les temples, les rotondes, les obélisques, la gardienne ;
  // une hauteur « à survoler » aux bords adoucis (ils glissent par-dessus au lieu de traverser), et les méduses qu'ils évitent
  const Y0c = -80, OBS = [...[[.6, 102, 1], [1.9, 104, 1.1], [3.6, 102, .95], [5.1, 105, 1.05]].map(([a, r, s]) => [CX + Math.cos(a) * r, CZ + Math.sin(a) * r, 8.8 * s, 19 * s]), ...[[2.85, 92, 24], [3.43, 92, 24], [1.2, 88, 18], [4.4, 88, 18], [.1, 90, 20], [5.6, 95, 16]].map(([a, r, h]) => [CX + Math.cos(a) * r, CZ + Math.sin(a) * r, 3, h + 3]), [845, 48, 11, 58], [CX + Math.cos(2.75) * 150, CZ + Math.sin(2.75) * 150, 8.8 * .9, 19 * .9]];   /* (10.405 : les rotondes avec leur dôme, jusqu'à la flèche ; et la cinquième, au-delà de la colonnade) */
  const hObs = (x, z, sansT) => { const r = Math.hypot(x - CX, z - CZ), g0 = nSOL(x, z); let h = g0; const bord = (re, top, lg = 6) => { const w = sm(re + lg, re, r); if (w > 0) h = Math.max(h, g0 + (top - g0) * w); };
    bord(31, Y0c + 24); bord(17.4, Y0c + 34.5); bord(12.4, Y0c + 46.5); bord(8.4, Y0c + 56.5); bord(5, Y0c + 80); bord(78, Y0c + 6, 3);
    if (r > 76) { const wc = sm(8, 3, Math.abs(r - 130)); if (wc > 0) h = Math.max(h, g0 + 16 * wc); const wt = sm(132, 140, r) * (1 - sm(196, 204, r)); if (wt > 0 && !sansT) h = Math.max(h, g0 + 25 * wt); }
    for (const [ox, oz, rr, top] of OBS) { const d = Math.hypot(x - ox, z - oz); if (d < rr + 6) { const w = sm(rr + 6, rr, d); h = Math.max(h, nSOL(ox, oz) + top * w); } } return h; };
  const nC = new THREE.Vector3(); const naPush = (v, marge) => { if (!NA.visible) return; NA.getWorldPosition(nC).sub(OFF2); const ry = NA.rotation.y, ax = Math.cos(ry), az = -Math.sin(ry), ex = v.x - nC.x, ey = v.y - nC.y - .4, ez = v.z - nC.z, l = Math.max(-12.5, Math.min(12.5, ex * ax + ez * az)), qx = ex - ax * l, qz = ez - az * l, d = Math.hypot(qx, ey, qz), rr = (2.6 + marge) * (Math.abs(l) > 9 ? 1 - (Math.abs(l) - 9) / 7 : 1);
    if (d < rr && d > 1e-3) { const k = (rr - d) / d; v.x += qx * k; v.y += ey * k; v.z += qz * k; } };
  const eviter = (v, marge, anneau, meduses) => { if (anneau) { const dx = v.x - CX, dz = v.z - CZ, r = Math.hypot(dx, dz) || 1; const rr = Math.max(82, Math.min(125, r)); if (rr !== r) { v.x = CX + dx / r * rr; v.z = CZ + dz / r * rr; } }
    if (meduses) for (const L2 of meduses) for (const m of L2) { const mp = m.me.g.position, ex = v.x - mp.x, ey = v.y - (mp.y - .6), ez = v.z - mp.z, d = Math.hypot(ex, ey, ez), rr = 2.2 * m.me.g.scale.x + .8; if (d < rr && d > 1e-3) { const k = (rr - d) / d; v.x += ex * k; v.y += ey * k; v.z += ez * k; } }
    naPush(v, marge);   /* (10.405 : la coque du Nautilus, que les dauphins contournent au lieu de la traverser) */
    const h = hObs(v.x, v.z) + marge; if (v.y < h) v.y = h; return v; };
  // ce qu'on change, pour le rendre après
  const sv = { np: NA.position.clone(), nr: NA.rotation.clone(), nv: NA.visible, far: c.far, near: c.near, fog: SC.fog, bg: SC.background, kv: W.KR ? W.KR.visible : false, B1: X.B1 && X.B1.style.height, B2: X.B2 && X.B2.style.height };
  if (W.KR) W.KR.visible = false; if (X.B1) X.B1.style.height = "0"; if (X.B2) X.B2.style.height = "0";
  const FOG = new THREE.Fog(0x0e5272, 3, 120); SC.fog = FOG; SC.background = new THREE.Color(0x0e5272); c.near = .05; c.far = 700; c.updateProjectionMatrix(); if (X.fais) X.fais.material.opacity = 0; if (X.spot) X.spot.intensity = 0; if (X.hemi) X.hemi.intensity = 1.25; if (X.sun) X.sun.intensity = 1.2;
  const G = new THREE.Group(); W.G.add(G);
  // le Nautilus posé au-dessus de la place ; la trappe ovale sous sa coque
  const thN = -.62, rN = 104, nx = CX + Math.cos(thN) * rN, nz = CZ + Math.sin(thN) * rN, ny = gnd(nx, nz) + 8.2; NA.visible = true; NA.rotation.set(0, -(thN + Math.PI / 2), 0); NA.position.set(nx, ny, nz);
  const SAS = nSasOuvert(NA), TR = SAS.TR, PT = SAS.PT, LT = SAS.LT, majClip = SAS.majClip, sansClip = SAS.sansClip; W.G.updateMatrixWorld(true);
  const sas = TR.getWorldPosition(new THREE.Vector3()).sub(OFF2), sol0 = gnd(sas.x, sas.z); const sasP = TR.localToWorld(V3(-.42, 0, 0)).sub(OFF2), sasN = TR.localToWorld(V3(.42, 0, 0)).sub(OFF2), yH = sas.y + .5;   /* (10.405 : les deux plongeurs sortent du puits, l'un derrière l'autre) */
  // les deux scaphandriers
  const inf = p.info || {}, pe = inf.peau || "#d9ab86";
  const D = nScaphandre({ peau: pe }), DN = nScaphandre({ nemo: true, toile: 0x56606a, cuivre: 0xd08a48, reservoir: 0x3a4436 }); G.add(D.g); G.add(DN.g);
  const P = V3(sas.x, sas.y, sas.z), PN = V3(sas.x + .9, sas.y, sas.z + .4); let hd = Math.atan2(CX - sas.x, CZ - sas.z), hdN = hd, ph = 0, phN = 0, airP = 0, allP = 0, allN = 0, cy = hd;
  // les méduses, les dauphins
  const MED = [], COLS = [0xff7ad8, 0x7ad8ff, 0xb08aff, 0x8afff0, 0xffb070];
  for (let i = 0; i < (PEU ? 10 : 16); i++) { const a = thN + (i / 16) * Math.PI * 2 + Math.random() * .2, r = R0 + 4 + Math.random() * (R1 - R0 - 8), x = CX + Math.cos(a) * r, z = CZ + Math.sin(a) * r, me = nMeduse(COLS[i % COLS.length]), s = .7 + Math.random() * .9; me.g.scale.setScalar(s); G.add(me.g);
    MED.push({ me, x, z, y0: gnd(x, z) + 3 + Math.random() * 5, ph: Math.random() * 9, vx: (Math.random() - .5) * .35, vz: (Math.random() - .5) * .35 }); }
  const MEDP = Array.from({ length: PEU ? 4 : 6 }, (_, i) => { const me = nMeduse(COLS[(i * 2 + 1) % COLS.length]); me.g.scale.setScalar(.45 + Math.random() * .35); G.add(me.g); return { me, a: i / 6 * Math.PI * 2, r: 2.6 + Math.random() * 3.5, h: 1.6 + Math.random() * 2.6, w: (Math.random() < .5 ? -1 : 1) * (.08 + Math.random() * .1), ph: Math.random() * 9, p: V3(P.x, P.y + 3, P.z) }; });
  const DAU = Array.from({ length: 4 }, (_, i) => { const d = nDauphin(); d.g.scale.setScalar(1.15 + i * .07); G.add(d.g); d.g.visible = false; return { d, a: i * .5, r: 12 + i * 3, o: i * 1.7, prev: V3(0, 0, 0) }; }); let tD = null; const PC = V3(P.x, 0, P.z);
  // les bulles (et le sable soulevé aux atterrissages)
  const NB = 320, bp = new Float32Array(NB * 3), bc = new Float32Array(NB * 3), BL = Array.from({ length: NB }, () => ({ v: 0, x: 0, y: 0, z: 0, vy: 0, vx: 0, vz: 0, s: 0, ph: 0 })); let bi = 0;
  const bgeo = new THREE.BufferGeometry(); bgeo.setAttribute("position", new THREE.BufferAttribute(bp, 3)); bgeo.setAttribute("color", new THREE.BufferAttribute(bc, 3));
  const btx = new THREE.CanvasTexture(toile(64, 64, (x) => { const gr = x.createRadialGradient(32, 32, 4, 32, 32, 30); gr.addColorStop(0, "rgba(255,255,255,.05)"); gr.addColorStop(.7, "rgba(255,255,255,.35)"); gr.addColorStop(.85, "rgba(255,255,255,1)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); }));
  const BU = new THREE.Points(bgeo, new THREE.PointsMaterial({ size: .16, map: btx, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); BU.frustumCulled = false; G.add(BU);
  const bulle = (x, y, z, sable) => { const b = BL[bi = (bi + 1) % NB]; b.v = 1; b.x = x; b.y = y; b.z = z; b.s = sable ? 1 : 0; b.ph = Math.random() * 9; if (sable) { const a = Math.random() * 6.3, v = .6 + Math.random() * .9; b.vx = Math.cos(a) * v; b.vz = Math.sin(a) * v; b.vy = .25 + Math.random() * .3; } else { b.vx = (Math.random() - .5) * .1; b.vz = (Math.random() - .5) * .1; b.vy = .7 + Math.random() * .5; } };
  const majBulles = (dt) => { for (let i = 0; i < NB; i++) { const b = BL[i]; if (b.v > 0) { b.v -= dt * (b.s ? .7 : .22); b.ph += dt * 5; if (b.s) { b.vx *= 1 - dt * 1.8; b.vz *= 1 - dt * 1.8; b.vy -= dt * .25; } b.x += (b.vx + (b.s ? 0 : Math.sin(b.ph) * .12)) * dt; b.y += b.vy * dt; b.z += b.vz * dt; }
    const k = Math.max(0, b.v); bp[i * 3] = b.x; bp[i * 3 + 1] = b.v > 0 ? b.y : -9999; bp[i * 3 + 2] = b.z; const cc = b.s ? [.34, .3, .22] : [.75, .95, 1]; bc[i * 3] = cc[0] * k; bc[i * 3 + 1] = cc[1] * k; bc[i * 3 + 2] = cc[2] * k; } bgeo.attributes.position.needsUpdate = true; bgeo.attributes.color.needsUpdate = true; };
  const Vt = new THREE.Vector3(), Vc = new THREE.Vector3(), Vl = new THREE.Vector3(), ang = (a) => Math.atan2(Math.sin(a), Math.cos(a));
  // (10.398) les paillettes arc-en-ciel : les traînées magiques des dauphins, des anneaux, de la balade
  const NP2 = PEU ? 360 : 700, pp = new Float32Array(NP2 * 3), pc = new Float32Array(NP2 * 3), PL = Array.from({ length: NP2 }, () => ({ v: 0, x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0, r: 1, g: 1, b: 1 })); let pi2 = 0;
  const pgeo = new THREE.BufferGeometry(); pgeo.setAttribute("position", new THREE.BufferAttribute(pp, 3)); pgeo.setAttribute("color", new THREE.BufferAttribute(pc, 3));
  const ptx = new THREE.CanvasTexture(toile(64, 64, (x) => { const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(.2, "rgba(255,255,255,.85)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); x.fillStyle = "rgba(255,255,255,.9)"; x.fillRect(30, 4, 4, 56); x.fillRect(4, 30, 56, 4); }));
  const PAI = new THREE.Points(pgeo, new THREE.PointsMaterial({ size: .2, map: ptx, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); PAI.frustumCulled = false; G.add(PAI);
  const CPA = new THREE.Color(); const paillette = (x, y, z, f = 1, h) => { const q = PL[pi2 = (pi2 + 1) % NP2]; q.v = 1; q.x = x + (Math.random() - .5) * .3; q.y = y + (Math.random() - .5) * .3; q.z = z + (Math.random() - .5) * .3; q.vx = (Math.random() - .5) * .4 * f; q.vy = (Math.random() - .3) * .4 * f; q.vz = (Math.random() - .5) * .4 * f;
    CPA.setHSL(h ?? Math.random(), .9, .65); q.r = CPA.r; q.g = CPA.g; q.b = CPA.b; };
  const majPai = (dt, t) => { for (let i = 0; i < NP2; i++) { const q = PL[i]; if (q.v > 0) { q.v -= dt * .42; q.x += q.vx * dt; q.y += q.vy * dt; q.z += q.vz * dt; q.vx *= 1 - dt; q.vy *= 1 - dt; q.vz *= 1 - dt; }
    const k = Math.max(0, q.v) * (.6 + .4 * Math.sin(t * 14 + i)); pp[i * 3] = q.x; pp[i * 3 + 1] = q.v > 0 ? q.y : -9999; pp[i * 3 + 2] = q.z; pc[i * 3] = q.r * k; pc[i * 3 + 1] = q.g * k; pc[i * 3 + 2] = q.b * k; } pgeo.attributes.position.needsUpdate = true; pgeo.attributes.color.needsUpdate = true; };
  // (10.398) orienter un dauphin selon sa route : le cap, le tangage, et il s'incline dans les virages
  const orienter = (q, dt) => { Vl.subVectors(q.d.g.position, q.prev); if (Vl.lengthSq() < 1e-7) return; const yaw = Math.atan2(Vl.x, Vl.z), pit = -Math.atan2(Vl.y, Math.hypot(Vl.x, Vl.z)), dy = q.yaw == null ? 0 : ang(yaw - q.yaw); q.yaw = yaw;
    q.roll = (q.roll || 0) + (Math.max(-.8, Math.min(.8, -dy / Math.max(dt, .005) * .45)) - (q.roll || 0)) * Math.min(1, dt * 2.5); q.d.g.rotation.set(pit, yaw, q.roll, "YXZ"); };
  // l'écran : le manomètre, le joystick, l'aide
  const ui = (css, html) => { const d = document.createElement("div"); d.style.cssText = "position:absolute;z-index:44;transition:opacity .8s;" + css; d.innerHTML = html || ""; C0.appendChild(d); return d; };
  const mano = ui("right:14px;top:14px;width:96px;height:96px;opacity:0;pointer-events:none"); const mcv = document.createElement("canvas"); mcv.width = mcv.height = 192; mcv.style.cssText = "width:96px;height:96px"; mano.appendChild(mcv); const mx = mcv.getContext("2d");
  const dessMano = (k) => { mx.clearRect(0, 0, 192, 192); const g2 = mx.createRadialGradient(80, 70, 10, 96, 96, 96); g2.addColorStop(0, "#f7e2a0"); g2.addColorStop(1, "#8a6420"); mx.fillStyle = g2; mx.beginPath(); mx.arc(96, 96, 92, 0, 7); mx.fill(); mx.fillStyle = "#f4ecd8"; mx.beginPath(); mx.arc(96, 96, 74, 0, 7); mx.fill();
    mx.lineWidth = 10; mx.strokeStyle = "#c0392b"; mx.beginPath(); mx.arc(96, 96, 62, Math.PI * .75, Math.PI * .95); mx.stroke(); mx.strokeStyle = "#2a2016"; mx.lineWidth = 3; for (let i = 0; i <= 10; i++) { const a = Math.PI * .75 + i / 10 * Math.PI * 1.5; mx.beginPath(); mx.moveTo(96 + Math.cos(a) * 66, 96 + Math.sin(a) * 66); mx.lineTo(96 + Math.cos(a) * 56, 96 + Math.sin(a) * 56); mx.stroke(); }
    mx.fillStyle = "#2a2016"; mx.font = "bold 20px Georgia"; mx.textAlign = "center"; mx.fillText("AIR", 96, 140); const a = Math.PI * .75 + Math.max(0, Math.min(1, k)) * Math.PI * 1.5; mx.strokeStyle = "#1a1410"; mx.lineWidth = 6; mx.beginPath(); mx.moveTo(96, 96); mx.lineTo(96 + Math.cos(a) * 58, 96 + Math.sin(a) * 58); mx.stroke(); mx.fillStyle = "#b08a30"; mx.beginPath(); mx.arc(96, 96, 10, 0, 7); mx.fill(); };
  const aide = ui("left:0;right:0;top:12px;text-align:center;font:600 clamp(12px,1.8vw,16px)/1.4 Lato,Arial,sans-serif;color:#fff;text-shadow:0 1px 4px #000;opacity:0;pointer-events:none", "🕹️ Joystick, Z Q S D ou les flèches pour avancer à petits bonds · reviens sous la trappe du Nautilus pour remonter");
  const btn = ui("left:50%;transform:translateX(-50%);bottom:calc(max(8vh,64px) + 96px);opacity:0;pointer-events:none;padding:12px 22px;border-radius:99px;background:linear-gradient(#ffe7a6,#d39a32);color:#3a2408;font:800 clamp(15px,2.2vw,20px) Lato,Arial,sans-serif;box-shadow:0 0 22px rgba(120,230,255,.75),0 3px 10px #0008;cursor:pointer;white-space:nowrap", "🐬 S'accrocher au dauphin");
  btn.addEventListener("pointerdown", e => { e.stopPropagation(); e.preventDefault(); demande = true; });
  const tact = matchMedia("(pointer:coarse)").matches || "ontouchstart" in window;
  const joy = ui("left:22px;bottom:22px;width:124px;height:124px;border-radius:50%;background:rgba(255,230,170,.16);border:2px solid rgba(255,220,150,.55);touch-action:none;opacity:0;pointer-events:auto;display:" + (tact ? "block" : "none"), "<div style='position:absolute;left:37px;top:37px;width:50px;height:50px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ffe6a8,#b07a28);box-shadow:0 2px 8px #0008'></div>");
  const knob = joy.firstChild, JS = { x: 0, y: 0, id: null };
  const jm = (e) => { const r = joy.getBoundingClientRect(); let dx = e.clientX - r.left - 62, dy = e.clientY - r.top - 62; const l = Math.hypot(dx, dy); if (l > 50) { dx *= 50 / l; dy *= 50 / l; } JS.x = dx / 50; JS.y = dy / 50; knob.style.transform = `translate(${dx}px,${dy}px)`; };
  joy.addEventListener("pointerdown", e => { JS.id = e.pointerId; joy.setPointerCapture(e.pointerId); jm(e); e.preventDefault(); e.stopPropagation(); });
  joy.addEventListener("pointermove", e => { if (e.pointerId === JS.id) { jm(e); e.stopPropagation(); } });
  const jup = e => { if (e.pointerId === JS.id) { JS.id = null; JS.x = JS.y = 0; knob.style.transform = ""; } }; joy.addEventListener("pointerup", jup); joy.addEventListener("pointercancel", jup);
  // tourner la vue : glisser sur l'écran (ou le joystick droit de la manette)
  const DR = { id: null, x: 0, y: 0, v: 0, vy: 0, t: -1e9 }, cv = M.rendu.domElement; let cp = .2;   // (10.397 : la vue tourne tout autour, et monte ou descend)
  const dDn = e => { if (JS.id === e.pointerId || joy.contains(e.target) || (e.target && e.target.closest && e.target.closest("button"))) return; DR.id = e.pointerId; DR.x = e.clientX; DR.y = e.clientY; }, dMv = e => { if (e.pointerId === DR.id) { DR.v -= (e.clientX - DR.x) * .007; DR.vy += (e.clientY - DR.y) * .005; DR.x = e.clientX; DR.y = e.clientY; DR.t = performance.now(); } }, dUp = e => { if (e.pointerId === DR.id) DR.id = null; };
  addEventListener("pointerdown", dDn, true); addEventListener("pointermove", dMv, true); addEventListener("pointerup", dUp, true);
  if (typeof ecouterClavier === "function") ecouterClavier();
  const entree = () => { let lx = JS.x, ly = JS.y, rx = 0, ry = 0; const K = (typeof CLAV !== "undefined") ? CLAV : {};
    lx += (K.KeyD || K.ArrowRight ? 1 : 0) - (K.KeyA || K.KeyQ || K.ArrowLeft ? 1 : 0); ly += (K.KeyS || K.ArrowDown ? 1 : 0) - (K.KeyW || K.KeyZ || K.ArrowUp ? 1 : 0);
    try { for (const gp of (navigator.getGamepads ? navigator.getGamepads() : [])) if (gp && gp.axes && gp.axes.length >= 2) { const f = v => Math.abs(v) < .2 ? 0 : v; lx += f(gp.axes[0]); ly += f(gp.axes[1]); if (gp.axes.length >= 4) { rx += f(gp.axes[2]); ry += f(gp.axes[3]); } break; } } catch (e) {}
    if (window.__promIn) { lx = window.__promIn[0]; ly = window.__promIn[1]; } const l = Math.hypot(lx, ly); if (l > 1) { lx /= l; ly /= l; } return [lx, ly, rx, ry]; };
  // les paroles : une à la fois, jamais l'une sur l'autre
  let occupe = 0; const dits = new Set(), FILE = [];
  const dire = (cle, txt, ms) => { if (dits.has(cle)) return; dits.add(cle); FILE.push([txt, ms]); };
  const parler = (now) => { if (FILE.length && now > occupe) { const [txt, ms] = FILE.shift(); occupe = now + ms + 700; stFilm(txt, ms, "Capitaine Nemo"); nVoix(txt, mus); } };
  // la musique, l'horloge
  nVoixPrime(); const mus = new Audio("sons/nautilus-scaphandre.mp3"); nMusFondu(mus, 2200); mus.play().catch(() => {}); let DUR = 177.8; mus.addEventListener("loadedmetadata", () => { if (isFinite(mus.duration) && mus.duration > 60) DUR = mus.duration; });
  const t0 = performance.now(); let tAmi = null, tB = null, tA = null, demande = false, BAL = null, tPrec = 0, fini = false, tRet = null, tSous = 0, parti = false, phase = "intro", hop0 = 0;
  for (const q of DAU) q.d.g.visible = true; try { M.rendu.compile(SC, c); } catch (e) {} for (const q of DAU) q.d.g.visible = false;   /* (10.397 : tout est compilé avant d'ouvrir : pas d'à-coup à l'arrivée des dauphins) */
  setTimeout(() => { voile.style.transition = "opacity 1.4s"; voile.style.opacity = "0"; }, 120);
  const TJ = 10.5;   // (la main au joueur)
  const finir = (vite) => { if (fini) return; fini = true; const v0 = mus.volume, ta = performance.now(); const fo = () => { const k = (performance.now() - ta) / 2400; if (k >= 1) { try { mus.pause(); } catch (e) {} return; } mus.volume = v0 * (1 - k); requestAnimationFrame(fo); }; fo();
    voile.style.transition = "opacity .9s"; voile.style.opacity = "1"; if (M.passerBtn) { M.passerBtn.remove(); M.passerBtn = null; }
    setTimeout(() => { for (const d of [mano, aide, joy, btn]) d.remove(); removeEventListener("pointerdown", dDn, true); removeEventListener("pointermove", dMv, true); removeEventListener("pointerup", dUp, true);
      W.G.remove(G); NA.remove(TR); sansClip(); NA.position.copy(sv.np); NA.rotation.copy(sv.nr); NA.visible = sv.nv; SC.fog = sv.fog; SC.background = sv.bg; c.far = sv.far; c.near = sv.near; c.updateProjectionMatrix(); if (W.KR) W.KR.visible = sv.kv; if (X.B1) X.B1.style.height = sv.B1; if (X.B2) X.B2.style.height = sv.B2;
      window.__promFin = true; retourNautilus(L, o, X); }, vite ? 950 : 1000); };
  M.passerBtn = boutonPasser(() => finir(true));
  // (10.398) la balade à dos de dauphin : le tour de l'Atlantide — la ronde, la tour de lumière en spirale, le cristal, la gardienne, retour près de Nemo
  /* (10.403) LA BALADE DES MERVEILLES — sans anneaux, lente, jusqu'à ce que l'air manque ; en chemin : le jardin de coraux qui s'allume, le banc de poissons qui s'ouvre
     comme un rideau, la galerie d'un temple (ses fresques et ses colonnes s'allument une à une), la baleine qui passe au-dessus, le cristal de la tour et ses rayons
     arc-en-ciel, les yeux de la gardienne ; le dauphin ralentit à chaque merveille */
  const gtx = new THREE.CanvasTexture(toile(64, 64, (x) => { const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(.25, "rgba(255,255,255,.5)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); }));
  const lueur = (col, sc, nor) => { const s2 = new THREE.Sprite(new THREE.SpriteMaterial({ map: gtx, color: col, transparent: true, opacity: 0, blending: nor ? THREE.NormalBlending : THREE.AdditiveBlending, depthWrite: false, fog: false })); s2.scale.setScalar(sc); return s2; };
  const Vc2 = new THREE.Color(), Vw2 = new THREE.Vector3();
  const matLum = (k, o = {}) => { const m = new THREE.MeshLambertMaterial(Object.assign({ color: 0xffffff }, o)); m.onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\n totalEmissiveRadiance += diffuseColor.rgb * " + k.toFixed(2) + ";"); }; m.customProgramCacheKey = () => "lum" + k; return m; };
  const preparerBalade = (RD) => { const rnd = Math.random, thP = Math.atan2(P.z - CZ, P.x - CX), yg = gnd(P.x, P.z), T0 = W.TOUR ? W.TOUR.sommet : V3(CX, yg + 100, CZ), DE = W.DEESSE, Gt = DE ? DE.tete : V3(845, yg + 43, 48);
    const dv = (a, r, dy) => { const x = CX + Math.cos(a) * r, z = CZ + Math.sin(a) * r; return V3(x, gnd(x, z) + dy, z); }, dvA = (a, r, y) => V3(CX + Math.cos(a) * r, y, CZ + Math.sin(a) * r), fw = V3(Math.sin(hd), 0, Math.cos(hd)), UP = V3(0, 1, 0);
    const p0 = V3(P.x, yg + 1.25, P.z).addScaledVector(fw, 1.1);
    // --- le temple : le plus proche, devant nous, qui ne soit pas en ruine ; on longe sa galerie, entre les colonnes et le mur peint de la cella
    const TL = (W.TEMPLES || []).filter(q => !q.ruine && Math.hypot(q.x - CX, q.z - CZ) > 150); let Tm = TL[0] || null, best = 1e9;
    for (const q of TL) { let da = Math.atan2(q.z - CZ, q.x - CX) - thP; while (da < 0) da += Math.PI * 2; const sc = Math.abs(da - 1.9); if (da > 1.25 && da < 3.3 && sc < best) { best = sc; Tm = q; } }
    const TM4 = Tm ? nM4(Tm.x, Tm.y, Tm.z, 0, Tm.ry, 0, Tm.s) : new THREE.Matrix4(), TMi = TM4.clone().invert(), tl = (lx, ly, lz) => V3(lx, ly, lz).applyMatrix4(TM4);
    const aT = Tm ? Math.atan2(Tm.z - CZ, Tm.x - CX) : thP + 1.9, zs = Tm && (Math.sin(Tm.ry) * Math.sin(aT) - Math.cos(Tm.ry) * Math.cos(aT)) < 0 ? -1 : 1, lzA = Tm ? zs * .39 * Tm.w : 0, toitL = Tm ? 13.7 + Tm.w * .26 : 20;
    const dansT = (v, mx = 4, mz = 2) => { if (!Tm) return 0; const l = Vl.copy(v).applyMatrix4(TMi); return sm(Tm.d / 2 + mx + 3, Tm.d / 2 + mx, Math.abs(l.x)) * sm(Tm.w / 2 + mz + 3, Tm.w / 2 + mz, Math.abs(l.z)); };
    const couloir = (v) => { if (!Tm) return false; const l = Vl.copy(v).applyMatrix4(TMi); return Math.abs(l.z) < Tm.w / 2 + 3 && l.x > -Tm.d / 2 - 12 && l.x < Tm.d / 2 + 24; };
    const pts = [], K = {}; const pt = (nom, v) => { if (nom) K[nom] = v; pts.push(v); };
    pt(null, p0); pt(null, p0.clone().addScaledVector(fw, 7).add(V3(0, 2.2, 0)));
    pt("c0", dv(thP + .28, 112, 4)); pt(null, dv(thP + .5, 110, 2.4)); pt(null, dv(thP + .72, 108, 2.2)); pt("c1", dv(thP + .92, 110, 2.8));
    pt("f", dv(thP + 1.14, 110, 5.2)); pt("f1", dv(thP + 1.32, 114, 7));
    let aCur = thP + 1.32; while (aT - aCur > .7) { aCur += .55; if (aT - aCur > .3) pt(null, dv(aCur, 117, 8)); }
    if (Tm) { const A = tl(Tm.d / 2, 0, lzA), dC = tl(Tm.d / 2 + 1, 0, lzA).sub(A).setY(0).normalize(), rA = Math.hypot(A.x - CX, A.z - CZ), Qc = A.clone().addScaledVector(dC, rA - 129); Qc.y = gnd(Qc.x, Qc.z) + 19;
      pt("tc", Qc); const nzT = Math.max(4, Math.round(Tm.w / 3.2)), lzE = zs * (.5 - .5 / nzT) * Tm.w, lzI = zs * (.28 * Tm.w + Tm.w / 2 - .72) / 2;   /* (10.406 : on passe juste au milieu de l'entrecolonnement, puis à mi-chemin des colonnes et du mur peint) */
      pt("t0", tl(Tm.d / 2 + 6, 6.4, lzE)); pt(null, tl(Tm.d / 2 + 1.5, 6, lzE)); pt(null, tl(Tm.d / 2 - 1.5, 5.8, lzE)); pt(null, tl(Tm.d * .3, 5.5, lzI)); pt(null, tl(0, 5.4, lzI)); pt(null, tl(-Tm.d * .38, 5.5, lzI)); pt(null, tl(-Tm.d / 2 + 1.5, 5.8, lzE)); pt(null, tl(-Tm.d / 2 - 1.5, 6, lzE)); pt("t1", tl(-Tm.d / 2 - 7, 6.4, lzE));
      pt("w0", tl(-Tm.d / 2 - 16, toitL + 4, lzA * .5)); pt(null, tl(0, toitL + 8, 0)); pt("w1", tl(Tm.d / 2 + 20, toitL + 6, 0)); }
    const aS = aT; pt("r0", dvA(aS + .25, 44, T0.y - 46)); pt(null, dvA(aS + 1.1, 36, T0.y - 32)); pt(null, dvA(aS + 2.0, 31, T0.y - 18)); pt("k0", dvA(aS + 2.8, 22, T0.y - 5)); pt("k", V3(T0.x + Math.cos(aS + 3.5) * 7, T0.y + 10, T0.z + Math.sin(aS + 3.5) * 7)); pt("k1", dvA(aS + 4.1, 26, T0.y + 2));
    const fd = DE && DE.face ? DE.face.clone().sub(DE.tete).setY(0).normalize() : V3(CX - Gt.x, 0, CZ - Gt.z).normalize(), gs = V3(-fd.z, 0, fd.x), thG = Math.atan2(Gt.z - CZ, Gt.x - CX);
    pt("g0", Gt.clone().addScaledVector(fd, 32).addScaledVector(gs, 18).add(V3(0, 8, 0))); pt(null, Gt.clone().addScaledVector(fd, 19).addScaledVector(gs, 7).add(V3(0, .5, 0))); pt("g1", Gt.clone().addScaledVector(fd, 19).addScaledVector(gs, -9).add(V3(0, -3, 0)));   // (devant ses yeux, à distance de la statue)
    const dA = ang(thP - thG); pt(null, dv(thG + dA * .3, 114, 9)); pt(null, dv(thG + dA * .65, 116, 5)); pt(null, dv(thP - Math.sign(dA || 1) * .35, 104, 3.5));
    pt(null, V3(PN.x, gnd(PN.x, PN.z) + 1.4, PN.z).add(V3(Math.cos(thP + 1.8) * 2.6, 0, Math.sin(thP + 1.8) * 2.6)));
    // --- la route : au-dessus des obstacles (sauf dans la galerie du temple), loin des méduses, lissée
    const cu0 = new THREE.CatmullRomCurve3(pts, false, "centripetal"), NE2 = 540, ech = cu0.getSpacedPoints(NE2), ex = ech.map(v => dansT(v) > .5), co = ech.map(v => couloir(v));
    for (let i = 1; i < ech.length - 1; i++) naPush(ech[i], 2.4);   /* (10.406 : la route elle-même contourne la coque du Nautilus) */
    for (let i = 4; i < ech.length - 3; i++) { const v = ech[i]; if (ex[i]) { v.y = Math.max(v.y, gnd(v.x, v.z) + 2); continue; } v.y = Math.max(v.y, hObs(v.x, v.z, co[i]) + 2.6); for (const m of MED) { const mp = m.me.g.position, d = Math.hypot(v.x - mp.x, v.y - mp.y, v.z - mp.z); if (d < 3.5) v.y = Math.max(v.y, mp.y + 3.5); } }
    for (let pass = 0; pass < 3; pass++) for (let i = 4; i < ech.length - 3; i++) { if (ex[i] || ex[i - 1] || ex[i + 1]) continue; const a = ech[i - 1].y, b = ech[i + 1].y; ech[i].y = Math.max(ech[i].y, (a + ech[i].y * 2 + b) / 4, hObs(ech[i].x, ech[i].z, co[i]) + 2.6); }
    for (let i = 1; i < ech.length - 1; i++) naPush(ech[i], 2.2);
    const cu = new THREE.CatmullRomCurve3(ech.filter((_, i) => i % 3 === 0 || i === ech.length - 1), false, "centripetal"), LEN = cu.getLength();
    const NU = 700, US = cu.getSpacedPoints(NU), uDe = (v) => { let bi = 0, bd = 1e18; for (let i = 0; i <= NU; i++) { const d = US[i].distanceToSquared(v); if (d < bd) { bd = d; bi = i; } } return bi / NU; };
    const seg = {}, z2 = (a, b, m0 = 0, m1 = 0) => [Math.max(0, (K[a] ? uDe(K[a]) : 0) - m0), Math.min(1, (K[b] ? uDe(K[b]) : 0) + m1)];
    seg.cor = z2("c0", "c1"); seg.poi = z2("f", "f", .03, .025); seg.tem = Tm ? z2("t0", "t1") : [2, 2]; seg.bal = Tm ? z2("w0", "w1") : z2("r0", "r0", 0, .06); seg.tou = z2("r0", "k0"); seg.cri = z2("k0", "k1"); seg.gar = z2("g0", "g1");
    // --- la vitesse : lente devant chaque merveille ; l'horloge de la balade (le temps donné → la position sur la route)
    const LENT = [seg.cor, seg.poi, seg.tem, seg.bal, seg.cri, seg.gar], vit = (u) => { let f = 1; for (const [a, b] of LENT) f = Math.min(f, 1 - .6 * sm(a - .03, a, u) * (1 - sm(b, b + .03, u))); return f * (.5 + .5 * sm(0, .04, u)) * (.55 + .45 * (1 - sm(.94, 1, u))); };
    const CT = new Float32Array(NU + 1); for (let i = 1; i <= NU; i++) CT[i] = CT[i - 1] + 1 / vit((i - .5) / NU); for (let i = 1; i <= NU; i++) CT[i] /= CT[NU];
    const uDeT = (k) => { if (k <= 0) return 0; if (k >= 1) return 1; let a = 0, b = NU; while (b - a > 1) { const m = (a + b) >> 1; if (CT[m] < k) a = m; else b = m; } return (a + (k - CT[a]) / Math.max(1e-6, CT[b] - CT[a])) / NU; };
    const OB = new THREE.Group(); G.add(OB); const glo = [];
    // --- 1. le jardin de coraux : des branches, des éventails, des coraux-cerveaux, des tubes ; ils s'allument en couleurs quand on passe
    const cor = []; { const L1 = [], br = (x, y, z, dx, dy, dz, l, r, n) => { const d = V3(dx, dy, dz).normalize(), e = V3(x, y, z).addScaledVector(d, l), q = new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), d);
          L1.push([new THREE.CylinderGeometry(r * .7, r, l, 6), new THREE.Matrix4().compose(V3(x, y, z).addScaledVector(d, l / 2), q, V3(1, 1, 1))]); if (n <= 0) { L1.push([new THREE.SphereGeometry(r * 1.1, 6, 5), nM4(e.x, e.y, e.z)]); return; }
          for (let k = 0; k < 3; k++) { const a = k * 2.1 + n * .7; br(e.x, e.y, e.z, d.x + Math.cos(a) * .7, d.y + .35, d.z + Math.sin(a) * .7, l * .72, r * .68, n - 1); } };
      br(0, 0, 0, 0, 1, 0, .6, .13, 2); const gB = nFusion(L1);
      const fanT = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.strokeStyle = "#fff"; c.lineCap = "round"; const f = (x, y, a, l, lw, d) => { if (d > 7 || l < 5) return; const x2 = x + Math.cos(a) * l, y2 = y - Math.sin(a) * l; c.lineWidth = lw; c.beginPath(); c.moveTo(x, y); c.lineTo(x2, y2); c.stroke(); for (let k = 0; k < 2; k++) f(x2, y2, a + (k ? .32 : -.32) + (Math.random() - .5) * .2, l * .8, Math.max(1.4, lw * .72), d + 1); };
        f(128, 250, Math.PI / 2, 52, 9, 0); c.lineWidth = 1.4; for (let r = 40; r < 240; r += 13) { c.beginPath(); c.arc(128, 250, r, Math.PI * 1.08, Math.PI * 1.92); c.stroke(); } }));
      const gF = new THREE.PlaneGeometry(1.9, 1.9, 6, 6); { const Pf = gF.attributes.position; for (let i = 0; i < Pf.count; i++) Pf.setZ(i, .16 * Math.sin(Pf.getX(i) * 2.2) + .08 * Pf.getY(i) * Pf.getY(i)); gF.translate(0, .95, 0); gF.computeVertexNormals(); }
      const gC = new THREE.SphereGeometry(.62, 28, 18); { const Pc = gC.attributes.position; for (let i = 0; i < Pc.count; i++) { const x = Pc.getX(i), y = Pc.getY(i), z = Pc.getZ(i), n = 1 + .07 * Math.sin(x * 14 + Math.sin(z * 9) * 2.5) * Math.cos(z * 13 + y * 6); Pc.setXYZ(i, x * n, Math.max(-.1, y) * .62 * n, z * n); } gC.computeVertexNormals(); }
      const L4 = []; for (let k = 0; k < 7; k++) { const a = k * 1.1, r = k ? .2 + (k % 2) * .08 : 0, h = .6 + (k % 3) * .32; L4.push([new THREE.CylinderGeometry(.1, .08, h, 9, 1, true), nM4(Math.cos(a) * r, h / 2, Math.sin(a) * r, Math.cos(a) * .12, 0, -Math.sin(a) * .12)]); L4.push([new THREE.TorusGeometry(.095, .025, 5, 10), nM4(Math.cos(a) * r, h, Math.sin(a) * r, Math.PI / 2)]); } const gT = nFusion(L4);
      const TY = [[gB, matLum(.4)], [gF, matLum(.4, { side: THREE.DoubleSide, map: fanT, alphaTest: .35 })], [gC, matLum(.32)], [gT, matLum(.4, { side: THREE.DoubleSide })]], NC = PEU ? 64 : 130, L = TY.map(() => []);
      for (let i = 0, n = 0; i < NC * 4 && n < NC; i++) { const a = thP + .22 + rnd() * .78, r = 95 + rnd() * 27, x = CX + Math.cos(a) * r, z = CZ + Math.sin(a) * r; if (Math.hypot(x - P.x, z - P.z) < 5 || Math.hypot(x - PN.x, z - PN.z) < 4) continue; if (COLL.some(([ox, oz, rr]) => Math.hypot(x - ox, z - oz) < rr + 1.5)) continue; let pres = false; for (let k = Math.floor(seg.cor[0] * NU) - 20; k <= seg.cor[1] * NU + 20; k++) { const v = US[Math.max(0, Math.min(NU, k))]; if (Math.hypot(v.x - x, v.z - z) < 3.6) { pres = true; break; } } if (pres) continue; n++;   // (pas sur la route du dauphin)
        L[n % 4].push({ x, y: gnd(x, z) - .05, z, ry: rnd() * 6.3, s: .8 + rnd() * 1.3, c: new THREE.Color().setHSL([.93, .05, .55, .78, .12, .47, .85][n % 7] + (rnd() - .5) * .04, .85, .5), lit: 0, ph: rnd() * 6 }); }
      TY.forEach(([g, m], j) => { const IM = new THREE.InstancedMesh(g, m, Math.max(1, L[j].length)); IM.count = L[j].length; L[j].forEach((q, i) => { IM.setMatrixAt(i, nM4(q.x, q.y, q.z, 0, q.ry, 0, q.s)); IM.setColorAt(i, Vc2.copy(q.c).multiplyScalar(.32)); }); IM.frustumCulled = false; OB.add(IM); cor.push({ IM, L: L[j] }); }); }
    // --- 2. le banc de poissons multicolores : une boule vivante qui s'ouvre comme un rideau devant le dauphin
    const poi = { C: K.f ? K.f.clone().add(V3(0, 1.5, 0)) : p0.clone(), F: [] }; { const gP = nFusion([[new THREE.SphereGeometry(.2, 8, 6), nM4(0, 0, 0, 0, 0, 0, .55, 1.15, 2.1)], [new THREE.ConeGeometry(.24, .42, 4), nM4(0, 0, -.56, -Math.PI / 2, 0, 0)]]), NF = PEU ? 150 : 300;
      poi.IM = new THREE.InstancedMesh(gP, matLum(.22), NF); poi.IM.frustumCulled = false; OB.add(poi.IM); const sg = rnd() < .5 ? 1 : -1;
      for (let i = 0; i < NF; i++) { const q = { a: rnd() * 6.3, r: 3 + Math.sqrt(rnd()) * 8, h: (rnd() - .5) * 7, w: sg * (.35 + rnd() * .3), ph: rnd() * 6, d: V3(0, 0, 0) }; poi.F.push(q); poi.IM.setColorAt(i, Vc2.setHSL([.02, .09, .14, .52, .58, .83, .95][i % 7] + (Math.random() - .5) * .03, 1, .5)); } }
    // --- 3. la galerie du temple : la frise peinte sur le mur de la cella, des anneaux d'or autour des colonnes
    const tem = { on: 0, R: [] }; if (Tm) { const TG = new THREE.Group(); TG.position.set(Tm.x, Tm.y, Tm.z); TG.rotation.y = Tm.ry; TG.scale.setScalar(Tm.s); OB.add(TG); tem.TG = TG;
      const frT = new THREE.CanvasTexture(toile(1024, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#0e2a34"); g.addColorStop(.5, "#173c48"); g.addColorStop(1, "#0e2a34"); c.fillStyle = g; c.fillRect(0, 0, w, h); c.strokeStyle = "#f2cc6a"; c.fillStyle = "#f2cc6a"; c.lineWidth = 4; c.lineCap = "round";
        for (const y of [14, h - 14]) { c.beginPath(); for (let x = 0; x < w; x += 24) { c.moveTo(x, y - 8); c.lineTo(x, y + 8); c.lineTo(x + 16, y + 8); c.lineTo(x + 16, y - 2); c.lineTo(x + 8, y - 2); } c.stroke(); }
        for (let k = 0; k < 8; k++) { const cx = 64 + k * 128, cy = h / 2; c.beginPath(); if (k % 4 === 0) { for (let a = 0; a < 18; a += .2) { const r = 4 + a * 2.6; c.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r * .8); } }
          else if (k % 4 === 1) { c.moveTo(cx - 48, cy + 20); c.bezierCurveTo(cx - 20, cy - 40, cx + 30, cy - 36, cx + 46, cy - 4); c.bezierCurveTo(cx + 20, cy + 8, cx - 10, cy + 10, cx - 48, cy + 20); c.moveTo(cx - 4, cy - 30); c.lineTo(cx + 6, cy - 50); c.lineTo(cx + 14, cy - 28); c.moveTo(cx - 44, cy + 18); c.lineTo(cx - 58, cy + 4); c.moveTo(cx - 44, cy + 18); c.lineTo(cx - 56, cy + 34); }
          else if (k % 4 === 2) { c.arc(cx, cy, 22, 0, 7); for (let r = 0; r < 12; r++) { const a = r / 12 * 6.28; c.moveTo(cx + Math.cos(a) * 30, cy + Math.sin(a) * 30); c.lineTo(cx + Math.cos(a) * 46, cy + Math.sin(a) * 46); } }
          else { c.moveTo(cx, cy + 56); c.lineTo(cx, cy - 40); for (const dx of [-18, 0, 18]) { c.moveTo(cx + dx, cy - 20); c.lineTo(cx + dx, cy - 52); } c.moveTo(cx - 18, cy - 20); c.quadraticCurveTo(cx, cy - 6, cx + 18, cy - 20); }
          c.stroke(); } }));
      frT.colorSpace = THREE.SRGBColorSpace; tem.fr = new THREE.Mesh(new THREE.PlaneGeometry(Tm.d * .58, 6.2), new THREE.MeshBasicMaterial({ map: frT, color: 0x202020 })); tem.fr.position.set(-Tm.d * .06, 1.6 + 4.6, zs * (Tm.w * .28 + .08)); if (zs < 0) tem.fr.rotation.y = Math.PI; TG.add(tem.fr);
      const nx = Math.max(4, Math.round(Tm.d / 3.2)), mR = () => new THREE.MeshBasicMaterial({ color: 0xffc23a, transparent: true, opacity: 0, depthWrite: false, fog: false }), gR = new THREE.TorusGeometry(.98, .17, 8, 32);   /* (de l'or plein : sur la pierre claire, une lueur additive disparaissait) */
      for (let i = 0; i <= nx; i++) { const lx = -Tm.d / 2 + Tm.d * i / nx, R = { lx, m: [], on: 0 }; for (const hy of [3.4, 7.8]) { const an = new THREE.Mesh(gR, mR()); an.rotation.x = Math.PI / 2; an.position.set(lx, 1.6 + hy, zs * Tm.w / 2); TG.add(an); R.m.push(an); } R.l = lueur(0xffc850, 4.5, true); R.l.position.set(lx, 1.6 + 5.6, zs * Tm.w / 2); TG.add(R.l); tem.R.push(R); } }
    // --- 4. la baleine (celle du voyage) qui passe au-dessus de nous ; son chant
    const bal = { t0: null, a: null };
    // --- 5. le cristal de la tour : des rayons arc-en-ciel dans l'eau
    const cri = { k: 0, G: new THREE.Group(), R: [] }; cri.G.position.copy(T0); OB.add(cri.G); { const nR = PEU ? 6 : 9, gR = new THREE.ConeGeometry(3.6, 55, 14, 1, true); gR.translate(0, -27.5, 0);
      for (let i = 0; i < nR; i++) { const a = i / nR * Math.PI * 2, d = V3(Math.cos(a), .12 + .3 * Math.sin(i * 2.3), Math.sin(a)).normalize(), m = new THREE.Mesh(gR, new THREE.MeshBasicMaterial({ color: new THREE.Color().setHSL(i / nR, .95, .6), transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false })); m.quaternion.setFromUnitVectors(V3(0, -1, 0), d); cri.G.add(m); cri.R.push(m); }
      cri.l = lueur(0xe8fdff, 16); cri.G.add(cri.l); }
    // --- 6. les yeux de la gardienne
    const gar = { k: 0, Y: [] }; if (DE && DE.yeux) { for (const e of DE.yeux) { const l = lueur(0x0088ff, 2.4, true); l.position.copy(e); l.renderOrder = 20; l.material.depthTest = false; OB.add(l); gar.Y.push(l); const l2 = lueur(0x2ad8ff, 4, true); l2.position.copy(e); l2.renderOrder = 19; l2.material.depthTest = false; OB.add(l2); gar.Y.push(l2); }   /* (un cœur bleu bien visible sur le marbre blanc, et sa lueur) */ gar.l = lueur(0xffe2a0, 10); gar.l.position.copy(DE.tete).addScaledVector(fd, 2); OB.add(gar.l); }
    try { M.rendu.compile(SC, c); } catch (e) {}
    const maj = (t, dt, u, Ap) => {
      // les coraux
      for (const { IM, L } of cor) { for (let i = 0; i < L.length; i++) { const q = L[i], d = Math.hypot(Ap.x - q.x, Ap.y - q.y, Ap.z - q.z); if (d < 16 && q.lit < 1) { if (q.lit === 0) for (let j = 0; j < 3; j++) paillette(q.x, q.y + 1.4 * q.s, q.z, 1.2, (i * .13) % 1); q.lit = Math.min(1, q.lit + dt * 2.5); } else if (q.lit > .6 && d >= 16) q.lit = Math.max(.6, q.lit - dt * .12);
        IM.setColorAt(i, Vc2.copy(q.c).multiplyScalar(.32 + 1.5 * q.lit * (.82 + .18 * Math.sin(t * 2.2 + q.ph)))); } if (IM.instanceColor) IM.instanceColor.needsUpdate = true; }
      // les poissons
      { const Tf = BAL.cu.getTangentAt(Math.max(0, Math.min(1, u))), m4 = new THREE.Matrix4(), qq = new THREE.Quaternion(), S1 = V3(1, 1, 1), F = V3(0, 0, 0), V = V3(0, 0, 0); let i = 0;
        for (const q of poi.F) { q.a += q.w * dt; F.set(poi.C.x + Math.cos(q.a) * q.r, poi.C.y + q.h + .6 * Math.sin(t * 1.3 + q.ph), poi.C.z + Math.sin(q.a) * q.r * .85); Vt.subVectors(F, Ap); const al = Vt.dot(Tf); Vt.addScaledVector(Tf, -al); const dp = Vt.length() || .01, pu = sm(26, 6, Math.abs(al)) * Math.max(0, 9 - dp);
          V.copy(Vt).multiplyScalar(pu / dp); q.d.lerp(V, Math.min(1, dt * 3)); F.add(q.d); V.set(-Math.sin(q.a) * Math.sign(q.w), 0, Math.cos(q.a) * Math.sign(q.w) * .85).normalize(); qq.setFromUnitVectors(V3(0, 0, 1), V); m4.compose(F, qq, S1); poi.IM.setMatrixAt(i++, m4); } poi.IM.instanceMatrix.needsUpdate = true; }
      // le temple
      if (Tm) { const l = Vl.copy(Ap).applyMatrix4(TMi), dedans = u > seg.tem[0] - .01 && u < seg.tem[1] + .02; if (dedans) tem.on = Math.min(1, tem.on + dt * .7); tem.fr.material.color.setScalar(.13 + .95 * tem.on * (.9 + .1 * Math.sin(t * 2)));
        for (const R of tem.R) { if (dedans && !R.on && l.x < R.lx + 11 && Math.abs(l.z) < Tm.w) { R.on = t; for (let j = 0; j < 8; j++) { const w2 = Vw2.copy(R.l.position).applyMatrix4(TM4); paillette(w2.x, w2.y, w2.z, 2.5, .1 + (j % 3) * .03); } } const k2 = R.on ? Math.min(1, (t - R.on) * 2.5) : 0; R.m.forEach((m, j) => { m.material.opacity = k2 * (.7 + .25 * Math.sin(t * 3 + R.lx + j)); }); R.l.material.opacity = k2 * .4; } }
      // la baleine
      if (W.BAL && u >= seg.bal[0] && bal.t0 == null) { bal.t0 = t; const T2 = BAL.cu.getTangentAt(u); bal.D = V3(T2.z, 0, -T2.x).normalize(); bal.C = Ap.clone().add(V3(0, 17, 0)).addScaledVector(T2, 22); try { bal.a = new Audio("sons/baleine.mp3"); bal.a.volume = Math.min(1, (M.volumeGeneral ?? 1) * .9); bal.a.play().catch(() => {}); } catch (e) {} }
      if (bal.t0 != null && W.BAL) { const k = t - bal.t0, B = W.BAL, on = k < 19; B.visible = on; if (on) { B.position.copy(bal.C).addScaledVector(bal.D, -40 + 4.4 * k).add(V3(0, Math.sin(k * .4) * 1.2, 0)); B.rotation.set(Math.sin(t * .4) * .04, Math.atan2(-bal.D.z, bal.D.x), Math.sin(t * .6) * .05); const U2 = B.userData; if (U2.NG) U2.NG.forEach(n => { n.rotation.x = n.userData.sz * (.45 + .25 * Math.sin(t * .8)); n.rotation.y = -n.userData.sz * .35; }); if (U2.qu) U2.qu.rotation.z = .28 * Math.sin(t * 1.1); }
        if (bal.a && !bal.a.paused && !bal.a.ended) mus.volume = Math.min(mus.volume, (M.volumeGeneral ?? 1) * .45); }
      // le cristal
      { const d = Ap.distanceTo(T0); cri.k = Math.max(cri.k, sm(50, 22, d)); cri.G.rotation.y += dt * .25; cri.R.forEach((m, i) => { m.material.opacity = cri.k * (.16 + .08 * Math.sin(t * 1.7 + i * 1.3)); }); cri.l.material.opacity = cri.k * .9; cri.l.scale.setScalar(16 + 3 * Math.sin(t * 2)); }
      // la gardienne
      if (gar.l) { gar.k = Math.max(gar.k, sm(60, 28, Ap.distanceTo(Gt))); const devant = Vw2.copy(camS).sub(Gt).dot(fd) > 2;   /* (dessinés par-dessus tout : on les cache quand on est derrière elle) */ gar.Y.forEach((l, i) => { const co = i % 2 === 0; l.material.opacity = devant ? gar.k * (co ? 1 : .55) : 0; l.scale.setScalar((co ? 2.4 : 5) * (1 + .15 * Math.sin(t * 2.4 + i))); }); gar.l.material.opacity = gar.k * .15; } };
    const fin = () => { if (W.BAL) W.BAL.visible = false; if (bal.a) { const a = bal.a, v0 = a.volume, ta = performance.now(); const fo = () => { const k = (performance.now() - ta) / 2000; if (k >= 1) { try { a.pause(); } catch (e) {} return; } a.volume = v0 * (1 - k); requestAnimationFrame(fo); }; fo(); } };
    return { cu, LEN, uDeT, seg, maj, fin, dansT, Tm, TM4, toit: Tm ? tl(0, toitL, 0).y : -1e9, p0, RD, Gt, fd, gs, T0, aS, mont: false, u: 0, plan: -1, fix: null }; };
  const camS = new THREE.Vector3(), lookS = new THREE.Vector3(); let camInit = false, plan = false;
  const pousse = (Q) => { const dx = Q.x - CX, dz = Q.z - CZ, r = Math.hypot(dx, dz); if (r < R0) { Q.x = CX + dx / r * R0; Q.z = CZ + dz / r * R0; } if (r > R1) { Q.x = CX + dx / r * R1; Q.z = CZ + dz / r * R1; }
    for (const [x, z, rr] of COLL) { const ex = Q.x - x, ez = Q.z - z, d = Math.hypot(ex, ez); if (d < rr && d > 1e-4) { Q.x = x + ex / d * rr; Q.z = z + ez / d * rr; } } };
  M.cine = { gel: true, fov: [58, 70], maj: () => { if (fini) return; majClip(); const now = performance.now(), tr = (now - t0) / 1000, t = window.__promForceT != null ? window.__promForceT : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now;
      if (!M || M.L !== L) { finir(true); return; } if (X.CACH) { for (const ob of X.CACH) ob.visible = false; for (const ob of SC.children) if (ob !== W.G && !ob.isLight && ob.visible && !X.CACH.includes(ob)) { ob.visible = false; X.CACH.push(ob); } } nCielMer(SC);   /* (10.403 : ce que Paris ajoute en route — des nuages — reste caché aussi) */   // (Notre-Dame rallume son ciel à chaque image : on le garde sous l'eau)
      const tFin = DUR - 9;   // (l'air s'épuise ; on remonte)
      // --- la trappe s'ouvre, puis se referme derrière nous ; sa lumière
      const ouv = sm(1, 3, t) * (1 - sm(9.5, 11, t)) + (tRet != null ? sm(tRet, tRet + 1.2, t) : 0); PT.rotation.z = -1.9 * Math.min(1, ouv); LT.intensity = 6 * Math.min(1, ouv);
      // --- la descente du sas
      if (phase === "intro") { if (t > 1.2) dire(44, "Le sas s'ouvre. Respirez lentement… et suivez-moi.", 4700); const u = sm(3.2, 8.6, t), y = yH - (yH - gnd(sasP.x, sasP.z)) * u; P.set(sasP.x, y, sasP.z); PN.set(sasN.x, yH - (yH - gnd(sasN.x, sasN.z)) * sm(4.2, 9.4, t), sasN.z);
        D.g.visible = t > 3.1; DN.g.visible = t > 4.1; P.y = Math.max(P.y, gnd(P.x, P.z)); PN.y = Math.max(PN.y, gnd(PN.x, PN.z));
        nPoseScaph(D, 0, 0, u < .98, t); nPoseScaph(DN, 0, 0, sm(4.2, 9.4, t) < .98, t + 1); if (u > .98 && !hop0) { hop0 = 1; for (let i = 0; i < 14; i++) bulle(P.x, P.y + .05, P.z, true); }
        if (t > 3.1 && Math.random() < .5) bulle(P.x + (Math.random() - .5) * .3, P.y + 1.9, P.z, false); if (t > 4.1 && Math.random() < .5) bulle(PN.x, PN.y + 1.9, PN.z, false);
        if (t >= TJ) { phase = "jeu"; mano.style.opacity = "1"; aide.style.opacity = "1"; joy.style.opacity = "1"; setTimeout(() => { aide.style.opacity = "0"; }, 9000); } }
      else if (phase === "jeu") {
        const [lx, ly, rx, ry] = entree(); cy += DR.v - rx * dt * 2.4; cp = Math.max(-.45, Math.min(1.2, cp + DR.vy + ry * dt * 1.6)); if (rx || ry) DR.t = now; DR.v = DR.vy = 0; const libre = now - DR.t < 3000;
        const fx = Math.sin(cy), fz = Math.cos(cy), vx = fx * -ly + -fz * -lx * -1 * 1, vz = fz * -ly + fx * lx;
        const mv = Math.hypot(lx, ly), vit = 2.7;
        allP += ((mv > .1 ? 1 : 0) - allP) * Math.min(1, dt * 5);
        if (mv > .1) { const hdT = Math.atan2(vx, vz); hd += ang(hdT - hd) * Math.min(1, dt * 7); P.x += vx * vit * dt; P.z += vz * vit * dt; pousse(P); if (ly < .3 && !libre) cy += ang(hd - cy) * Math.min(1, dt * .9); }
        const phA = ph; if (allP > .05 || Math.sin(ph) > .05) ph += dt * 3.1 * Math.max(allP, .6); const saut = Math.abs(Math.sin(ph)); if (Math.floor(phA / Math.PI) !== Math.floor(ph / Math.PI)) { for (let i = 0; i < 7; i++) bulle(P.x, gnd(P.x, P.z) + .05, P.z, true); for (let i = 0; i < 2; i++) bulle(P.x, P.y + .4, P.z, false); }
        if (allP < .05 && saut < .05) ph = Math.round(ph / Math.PI) * Math.PI;
        airP = saut * Math.min(1, allP * 1.5); P.y = gnd(P.x, P.z) + .55 * airP;
        nPoseScaph(D, airP, Math.min(1, allP * 1.3), false, t);
        // Nemo suit, un peu de côté
        Vt.set(P.x + Math.sin(hd) * .4 - Math.cos(hd) * 1.9, 0, P.z + Math.cos(hd) * .4 + Math.sin(hd) * 1.9); const dx = Vt.x - PN.x, dz = Vt.z - PN.z, dN = Math.hypot(dx, dz);
        const mvN = dN > .6; allN += ((mvN ? 1 : 0) - allN) * Math.min(1, dt * 4); if (mvN) { const s = Math.min(dN, (dN > 5 ? 4.2 : 2.6) * dt); PN.x += dx / dN * s; PN.z += dz / dN * s; hdN += ang(Math.atan2(dx, dz) - hdN) * Math.min(1, dt * 5); pousse(PN); } else hdN += ang(Math.atan2(P.x - PN.x, P.z - PN.z) - hdN) * Math.min(1, dt * 2);
        const pnA = phN; if (allN > .05 || Math.sin(phN) > .05) phN += dt * 3.1 * Math.max(allN, .6); if (allN < .05 && Math.abs(Math.sin(phN)) < .05) phN = Math.round(phN / Math.PI) * Math.PI; if (Math.floor(pnA / Math.PI) !== Math.floor(phN / Math.PI)) for (let i = 0; i < 6; i++) bulle(PN.x, gnd(PN.x, PN.z) + .05, PN.z, true);
        const airN = Math.abs(Math.sin(phN)) * Math.min(1, allN * 1.5); PN.y = gnd(PN.x, PN.z) + .55 * airN; nPoseScaph(DN, airN, Math.min(1, allN * 1.3), false, t + 2);
        if (Math.random() < dt * 2.6) bulle(P.x + Math.sin(hd + 3.1) * .12, P.y + 2.0, P.z + Math.cos(hd + 3.1) * .12, false); if (Math.random() < dt * 2.2) bulle(PN.x, PN.y + 2.0, PN.z, false);
        // les paroles de la promenade
        const tj = t - TJ, dS = Math.hypot(P.x - sas.x, P.z - sas.z);
        if (tj > 3) dire(45, "Ici, les Atlantes célébraient la mer. Chaque pierre raconte une histoire.", 6200);
        if (tj > 24 && tD == null && t < tFin - 30) { tD = t; phase = "dauphins"; joy.style.opacity = ".35"; }
        if (tj > 16) dire(47, "Doucement près des méduses… Elles sont belles, mais elles piquent.", 4700); if (tj > 10) for (const m of MED) if (Math.hypot(m.x - P.x, m.z - P.z) < 6) dire(47, "Doucement près des méduses… Elles sont belles, mais elles piquent.", 4700);
        if (Math.hypot(P.x - 845, P.z - 48) < 80) dire(48, "La gardienne vous regarde… Je crois qu'elle vous remercie.", 4400);
        if (tj > 12 && dS > 75) dire(49, "Ne vous éloignez pas trop, mon ami.", 2800);
        if (tAmi != null && t > tAmi + 1.5) dire(51, "Celui-ci vous a pris en amitié… Accrochez-vous à son aileron : il veut vous montrer la cité !", 6400);
        const offre = tAmi != null && t > tAmi + 3.5 && t < tFin - 75 && tB == null; btn.style.opacity = offre ? "1" : "0"; btn.style.pointerEvents = offre ? "auto" : "none";
        if (offre) { const K = (typeof CLAV !== "undefined") ? CLAV : {}; let gpA = false; try { for (const gp of (navigator.getGamepads ? navigator.getGamepads() : [])) if (gp && gp.buttons && gp.buttons[0] && gp.buttons[0].pressed) gpA = true; } catch (e) {}
          if (demande || K.Enter || K.KeyE || gpA || window.__promBalade) { demande = false; tB = t; phase = "balade"; btn.style.opacity = "0"; btn.style.pointerEvents = "none"; joy.style.opacity = "0"; joy.style.pointerEvents = "none"; JS.x = JS.y = 0; BAL = preparerBalade(Math.max(55, DUR - 18 - t)); } }
        if (t > tFin - 16) dire(50, "Notre air s'épuise. Retournons au Nautilus.", 3800);
        // remonter : sous la trappe (un instant), ou quand l'air manque
        if (dS > 10) parti = true; if (parti && tj > 20 && dS < 3.2) tSous += dt; else tSous = 0;   // (il faut d'abord s'être éloigné : on ne remonte pas sans avoir marché)
        if (tSous > 1.2 || t > tFin) { phase = "retour"; tRet = t; JS.x = JS.y = 0; joy.style.opacity = "0"; joy.style.pointerEvents = "none"; aide.style.opacity = "0"; R3.p = P.clone(); R3.n = PN.clone(); }
        mano.style.opacity = "1"; dessMano(1 - (t - TJ) / Math.max(20, tFin - TJ)); }
      else if (phase === "dauphins") { const k = t - tD; if (k > 3.5) dire(46, "Des dauphins ! Ils viennent saluer les gardiens de la cité.", 4200);
        const cg = V3(0, 0, 0); for (const q of DAU) cg.add(q.d.g.position); cg.multiplyScalar(1 / DAU.length); const hv = Math.atan2(cg.x - P.x, cg.z - P.z);
        hd += ang(hv - hd) * Math.min(1, dt * 2); hdN += ang(Math.atan2(cg.x - PN.x, cg.z - PN.z) - hdN) * Math.min(1, dt * 2); allP *= 1 - Math.min(1, dt * 4); allN = allP;
        ph = Math.round(ph / Math.PI) * Math.PI; phN = Math.round(phN / Math.PI) * Math.PI; P.y = gnd(P.x, P.z); PN.y = gnd(PN.x, PN.z); nPoseScaph(D, 0, 0, false, t); nPoseScaph(DN, 0, 0, false, t + 2);
        const lv = sm(4, 5.5, k) * (1 - sm(11, 12.5, k)); DN.arms[1].sh.rotation.x = -.25 - 2.4 * lv; DN.arms[1].el.rotation.x = -.45 + .3 * lv; D.K.rotation.x = -.35 * sm(.5, 2, k) * (1 - sm(12.5, 13.5, k));
        if (Math.random() < dt * 2.6) bulle(P.x, P.y + 2.0, P.z, false);
        if (k > 14) { phase = "jeu"; joy.style.opacity = "1"; cy = hd; D.K.rotation.x = 0; if (tAmi == null) tAmi = t; } mano.style.opacity = "1"; dessMano(1 - (t - TJ) / Math.max(20, tFin - TJ)); }
      else if (phase === "balade") { const k = t - tB, A = DAU[0], Ap = A.d.g.position;
        if (k < 1.3) { hd += ang(Math.atan2(Ap.x - P.x, Ap.z - P.z) - hd) * Math.min(1, dt * 4); nPoseScaph(D, .3 * sm(.4, 1.2, k), .4, false, t); D.arms.forEach(a => { a.sh.rotation.x = -.3 - 2.2 * sm(.3, 1.2, k); }); }
        else if (!BAL.mont) { BAL.mont = true; for (let i = 0; i < 40; i++) paillette(P.x, P.y + 1.2, P.z, 2.5); A.d.g.add(D.g); D.g.position.set(0, .5, -1.92); D.g.rotation.set(Math.PI / 2, 0, 0); D.g.scale.setScalar(1 / A.d.g.scale.x); D.T.rotation.x = 0; D.H.position.y = .98; }
        if (BAL.mont) { D.arms.forEach((a, i) => { a.sh.rotation.set(-2.95, 0, i ? -.16 : .16); a.el.rotation.x = -.1; }); D.legs.forEach((l, i) => { l.hip.rotation.x = .22 * Math.sin(t * 6 + i * Math.PI) + .1; l.knee.rotation.x = .25 + .15 * Math.sin(t * 6 + i * Math.PI + 1); l.ft.rotation.x = .5; }); D.K.rotation.x = -.5; }
        const lv = sm(.5, 1.5, k) * (1 - sm(4, 5, k)); DN.arms[1].sh.rotation.x = -.25 - 2.4 * lv; DN.arms[1].el.rotation.x = -.45 + .3 * lv + .4 * Math.sin(t * 8) * lv;
        if (k > BAL.RD) { phase = "apres"; tA = t; G.add(D.g); D.g.scale.setScalar(1); P.copy(Ap); P.y -= .4; hd = A.yaw ?? hd; for (let i = 0; i < 50; i++) paillette(P.x, P.y + .5, P.z, 2.5); BAL.fin(); [DAU[1], DAU[2]].forEach(q => { q.libre = false; q.bl = { p: q.d.g.position.clone(), t0: t }; }); }
        mano.style.opacity = "1"; dessMano(1 - (t - TJ) / Math.max(20, tFin - TJ)); }
      else if (phase === "apres") { const k = t - tA, e = sm(0, 1.6, k); P.y += (gnd(P.x, P.z) - P.y) * Math.min(1, dt * 3); D.g.rotation.set(Math.PI / 2 * (1 - e), hd, 0); nPoseScaph(D, 0, 0, false, t);
        hdN += ang(Math.atan2(P.x - PN.x, P.z - PN.z) - hdN) * Math.min(1, dt * 2); hd += ang(Math.atan2(PN.x - P.x, PN.z - P.z) - hd) * Math.min(1, dt * 1.5 * e);
        if (k > 1.2) dire(52, "Quelle promenade ! Mais l'air commence à manquer… Il est temps de rentrer au Nautilus.", 6200); if (Math.random() < dt * 2.6) bulle(P.x, P.y + 2.0, P.z, false);
        if (k > 8) { phase = "retour"; tRet = t; R3.p = P.clone(); R3.n = PN.clone(); }
        mano.style.opacity = "1"; dessMano(1 - (t - TJ) / Math.max(20, tFin - TJ)); }
      else if (phase === "retour") { const u = sm(tRet + .6, tRet + 3.2, t), v = sm(tRet + 3.2, tRet + 8, t), vN = sm(tRet + 2.6, tRet + 7.4, t);
        P.x = R3.p.x + (sasP.x - R3.p.x) * u; P.z = R3.p.z + (sasP.z - R3.p.z) * u; P.y = gnd(P.x, P.z) + .5 * Math.abs(Math.sin(u * Math.PI * 3)) * (1 - v) + (yH - gnd(P.x, P.z)) * v;
        PN.x = R3.n.x + (sasN.x - R3.n.x) * u; PN.z = R3.n.z + (sasN.z - R3.n.z) * u; PN.y = gnd(PN.x, PN.z) + .5 * Math.abs(Math.sin(u * Math.PI * 3)) * (1 - vN) + (yH - gnd(PN.x, PN.z)) * vN;
        nPoseScaph(D, Math.abs(Math.sin(u * Math.PI * 3)), u < 1 ? 1 : 0, v > .02, t); nPoseScaph(DN, Math.abs(Math.sin(u * Math.PI * 3 + 1)), u < 1 ? 1 : 0, vN > .02, t + 1);
        D.g.visible = v < .97; DN.g.visible = vN < .97; if (Math.random() < .5) bulle(P.x, P.y + 1.9, P.z, false); if (t > tRet + 8.4) { finir(false); return; } }
      // --- les méduses dérivent et pulsent ; les dauphins tournent autour de nous
      for (const m of MED) { m.x += m.vx * dt; m.z += m.vz * dt; const r = Math.hypot(m.x - CX, m.z - CZ); if (r < R0 || r > R1) { m.vx *= -1; m.vz *= -1; } m.me.g.position.set(m.x, m.y0 + Math.sin(t * .6 + m.ph) * .8, m.z); m.me.maj(t + m.ph); }
      for (const m of MEDP) { m.a += m.w * dt; const tx = P.x + Math.cos(m.a) * m.r, tz = P.z + Math.sin(m.a) * m.r, ty = gnd(tx, tz) + m.h + Math.sin(t * .7 + m.ph) * .5, k = Math.min(1, dt * .35); m.p.x += (tx - m.p.x) * k; m.p.y += (ty - m.p.y) * k; m.p.z += (tz - m.p.z) * k; m.me.g.position.copy(m.p); m.me.g.visible = phase !== "intro" || t > 8; m.me.maj(t * 1.1 + m.ph); }
      PC.x += (P.x - PC.x) * Math.min(1, dt * .25); PC.z += (P.z - PC.z) * Math.min(1, dt * .25);
      for (const q of DAU) { if (tD == null) break; const s = Math.min(1, Math.max(0, (t - tD - q.o * .3) / 10.5)), e = 1 - Math.pow(1 - s, 2.2); q.d.g.visible = s > 0;   /* (10.403 : ils arrivent de loin, en douceur, et ralentissent en approchant) */
        q.a += dt * (.42 + .04 * q.o) * (.28 + .72 * e); let kc = sm(tD + 12, tD + 17, t), r = ((q.r + 7 * Math.sin(t * .23 + q.o)) * kc + (4.5 + q.o * .9) * (1 - kc)) * e + 42 * (1 - e), x = PC.x + Math.cos(q.a) * r, z = PC.z + Math.sin(q.a) * r, y = gnd(x, z) + ((4.2 + 2.4 * Math.sin(t * .5 + q.o)) * kc + (2.7 + 1.3 * Math.sin(t * .8 + q.o * 2)) * (1 - kc) + .5 * Math.sin(t * 2.2 + q.o)) * e + 11 * (1 - e) + 3 * Math.sin(s * Math.PI) * (q.o % 2 ? 1 : -.4);
        if (q.bl) { const kb = sm(q.bl.t0, q.bl.t0 + 3.5, t); x = q.bl.p.x + (x - q.bl.p.x) * kb; y = q.bl.p.y + (y - q.bl.p.y) * kb; z = q.bl.p.z + (z - q.bl.p.z) * kb; if (kb >= 1) q.bl = null; }
        if (s > 0 && s < 1 && Math.random() < .6) bulle(x, y, z, false);
        if (q.libre) continue; q.prev.copy(q.d.g.position); eviter(Vt.set(x, y, z), 1.7, true, [MED, MEDP]); q.ys = q.ys == null || Vt.y > q.ys ? Vt.y : q.ys + (Vt.y - q.ys) * Math.min(1, dt * 2.5); q.d.g.position.set(Vt.x, q.ys, Vt.z); orienter(q, dt); q.d.U.uPh.value = t * 5.5 + q.o; if (s > 0 && s < 1 && Math.random() < .9) paillette(x, y, z, .6); }
      if (tAmi != null) { const A = DAU[0]; A.libre = true; A.prev.copy(A.d.g.position);
        if (phase === "balade") { const k = t - tB;
          if (k < 2.4) { const kk = sm(0, 2.2, k); Vt.copy(BAL.p0); A.d.g.position.lerp(Vt, Math.min(1, dt * (1.5 + 4 * kk))); }
          else { const k2 = Math.min(1, (k - 2.4) / (BAL.RD - 2.4)), u = BAL.uDeT(k2); BAL.u = u; A.d.g.position.copy(BAL.cu.getPointAt(u));
            const Tg = BAL.cu.getTangentAt(u), sd = Vc.crossVectors(Tg, Vt.set(0, 1, 0)).normalize();
            [DAU[1], DAU[2]].forEach((q, i) => { q.libre = true; q.prev.copy(q.d.g.position); const u2 = Math.max(0, u - .008 - i * .004), pt = BAL.cu.getPointAt(u2); const wT = BAL.dansT(pt, 8, 6); q.d.g.position.copy(pt).addScaledVector(sd, (i ? -1 : 1) * (3.2 + .6 * Math.sin(t * .9 + i)) * (1 - wT)).add(Vt.set(0, 1.2 * Math.sin(t * 1.1 + i * 2), 0)); if (wT > 0) q.d.g.position.y += Math.max(0, BAL.toit + 3 + i * 2 - q.d.g.position.y) * wT; eviter(q.d.g.position, 1.8, false, [MED]); orienter(q, dt); q.d.U.uPh.value = t * 7 + i; for (let j = 0; j < 2; j++) paillette(q.d.g.position.x, q.d.g.position.y, q.d.g.position.z, .5, (t * .15 + i * .3) % 1); });
            BAL.maj(t, dt, u, A.d.g.position); }
          for (let j = 0; j < 4; j++) paillette(A.d.g.position.x, A.d.g.position.y + .1, A.d.g.position.z, .8, (t * .2 + j * .07) % 1); }
        else { A.a2 = (A.a2 ?? 0) + dt * .75; const ka = sm(tAmi, tAmi + 3, t), cx = phase === "apres" ? (P.x + PN.x) / 2 : P.x, cz = phase === "apres" ? (P.z + PN.z) / 2 : P.z; Vt.set(cx + Math.cos(A.a2) * 3.4, gnd(cx, cz) + 1.7 + .5 * Math.sin(t * 1.3), cz + Math.sin(A.a2) * 3.4);
          eviter(Vt, 1.4, true, [MED, MEDP]); A.d.g.position.lerp(Vt, Math.min(1, dt * (.4 + 1.6 * ka))); eviter(A.d.g.position, 1.2, false, null); if (Math.random() < .35) paillette(A.d.g.position.x, A.d.g.position.y, A.d.g.position.z, .4); }
        orienter(A, dt); A.d.U.uPh.value = t * (phase === "balade" ? 8 : 5.5); }
      majBulles(dt); majPai(dt, t); parler(now);
      if (!(BAL && BAL.mont && phase === "balade")) { D.g.position.copy(P); if (phase !== "apres") D.g.rotation.y = hd; } DN.g.position.copy(PN); DN.g.rotation.y = hdN;
      // --- la caméra
      let cam, look;
      if (phase === "intro") { const k = sm(6.5, TJ, t); const A = V3(sas.x + Math.cos(thN) * 9 - 3, sol0 + 2.4, sas.z + Math.sin(thN) * 9 + 2), Bv = V3(sas.x, sas.y - 1.2 - 3.4 * sm(3, 8.6, t), sas.z);
        const Cb = V3(P.x - Math.sin(cy) * 5.4, P.y + 2.3, P.z - Math.cos(cy) * 5.4), Lb = V3(P.x + Math.sin(cy) * 2, P.y + 1.2, P.z + Math.cos(cy) * 2); cam = A.lerp(Cb, k); look = Bv.lerp(Lb, k); }
      else if (phase === "dauphins") { const k = t - tD, a = hd + Math.PI + .55 + k * .025, cg = V3(0, 0, 0); for (const q of DAU) cg.add(q.d.g.position); cg.multiplyScalar(1 / DAU.length);   /* (10.403 : un plan large et tranquille ; on les regarde venir, sans leur courir après) */
        cam = V3(P.x + Math.sin(a) * 7, gnd(P.x, P.z) + 1.5, P.z + Math.cos(a) * 7); const Lp = V3((P.x + PN.x) / 2, P.y + 1.8, (P.z + PN.z) / 2); look = Lp.lerp(cg, .3 * sm(1, 5, k) * (1 - sm(11.5, 14, k))); }
      else if (phase === "balade") { const k = t - tB, A = DAU[0].d.g, Ap = A.position, fw = Vl.set(0, 0, 1).applyQuaternion(A.quaternion).clone(), up = V3(0, 1, 0), sd = V3().crossVectors(fw, up).normalize(), u = BAL.u, S2 = BAL.seg, dans = (z) => u >= z[0] && u <= z[1];
        const sh = k < 2.4 ? 0 : k > BAL.RD - 3.2 ? 6 : (u >= S2.tem[0] && u < S2.bal[0]) ? 7 : dans(S2.gar) ? 5 : dans(S2.bal) ? 8 : dans(S2.cri) ? 9 : dans(S2.cor) ? 10 : dans(S2.poi) ? 1 : [1, 3, 4][Math.floor(k / 8) % 3];
        if (sh !== BAL.plan) { BAL.plan = sh; camInit = false; if (sh === 5) BAL.fix = BAL.Gt.clone().addScaledVector(BAL.fd, 30).addScaledVector(BAL.gs, 9).add(V3(0, -3, 0)); if (sh === 9) BAL.fix = V3(BAL.T0.x + Math.cos(BAL.aS + 2.3) * 36, BAL.T0.y + 3, BAL.T0.z + Math.sin(BAL.aS + 2.3) * 36); if (sh === 6) BAL.fix = V3(PN.x, gnd(PN.x, PN.z) + 1.6, PN.z).addScaledVector(V3(PN.x - CX, 0, PN.z - CZ).normalize(), 6); }
        if (sh === 0) { const mid = V3((P.x + Ap.x) / 2, P.y + 1.1, (P.z + Ap.z) / 2), sdp = V3(Math.cos(hd), 0, -Math.sin(hd)); cam = mid.clone().addScaledVector(sdp, 4.2).add(V3(0, .6, 0)); look = mid; }
        else if (sh === 1) { cam = Ap.clone().addScaledVector(fw, -6).addScaledVector(up, 1.6).addScaledVector(sd, 1.8); look = Ap.clone().addScaledVector(fw, 6); }
        else if (sh === 3) { cam = Ap.clone().addScaledVector(fw, 4.6).addScaledVector(up, .9).addScaledVector(sd, 1.1); look = Ap.clone().addScaledVector(up, .6).addScaledVector(fw, -.6); }
        else if (sh === 4) { cam = Ap.clone().addScaledVector(fw, -2.6).addScaledVector(up, 2.6).addScaledVector(sd, 1.6); look = Ap.clone().addScaledVector(fw, 9).addScaledVector(up, -2); }
        else if (sh === 7) { cam = BAL.cu.getPointAt(Math.max(0, u - 3.6 / BAL.LEN)).add(V3(0, 1.0, 0)); look = Ap.clone().addScaledVector(fw, 6).add(V3(0, .3, 0)); }
        else if (sh === 8) { const Bp = W.BAL && W.BAL.visible ? W.BAL.position : Ap.clone().add(V3(0, 15, 0)); cam = Ap.clone().addScaledVector(fw, -5).addScaledVector(up, .2).addScaledVector(sd, 1.6); look = Ap.clone().lerp(Bp, .38); }
        else if (sh === 10) { cam = Ap.clone().addScaledVector(fw, -4.2).addScaledVector(sd, 4.2).addScaledVector(up, 2.2); look = Ap.clone().addScaledVector(fw, 3).addScaledVector(up, -1.2); }
        else if (sh === 9) { cam = BAL.fix.clone(); look = Ap.clone().lerp(BAL.T0, .35); }
        else if (sh === 5) { cam = BAL.fix.clone(); look = BAL.Gt.clone().lerp(Ap, .5); }
        else { cam = BAL.fix.clone(); look = Ap.clone(); } }
      else if (phase === "apres") { const mid = V3((P.x + PN.x) / 2, P.y + 1.3, (P.z + PN.z) / 2), sdp = V3(P.z - PN.z, 0, PN.x - P.x).normalize(); cam = mid.clone().addScaledVector(sdp, 4.6).add(V3(0, .5, 0)); look = mid; }
      else if (phase === "retour" && t > tRet + 2.4) { cam = V3(sas.x + Math.cos(thN) * 7 - 2, sol0 + 1.8, sas.z + Math.sin(thN) * 7 + 2); look = V3(sas.x, P.y + 1, sas.z); }
      else { const yb = P.y * .3 + gnd(P.x, P.z) * .7 + 1.3, dc = 5.4, cc = Math.cos(cp); look = V3(P.x + Math.sin(cy) * 1.2 * cc, yb, P.z + Math.cos(cy) * 1.2 * cc); cam = V3(P.x - Math.sin(cy) * dc * cc, yb + Math.sin(cp) * dc, P.z - Math.cos(cy) * dc * cc); if (cp < 0) look.y += -cp * 2.5; }
      cam.y = Math.max(cam.y, gnd(cam.x, cam.z) + .45); if (!camInit || window.__promForceT != null) { camS.copy(cam); lookS.copy(look); camInit = true; } else { const k = phase === "balade" && BAL && [1, 3, 4, 7, 8, 10].includes(BAL.plan) ? 1 : Math.min(1, dt * 4); camS.lerp(cam, k); lookS.lerp(look, k); }
      c.position.copy(camS).add(OFF2); Vc.copy(lookS).add(OFF2); c.lookAt(Vc); M.cine.fov = phase === "balade" ? [66, 76] : [58, 70];
      if (W.anime) try { c.getWorldQuaternion(QW); W.anime(150 + t, dt, camS, QW, NA.position, TNA, { rais: .75, cau: .1, neige: .5, reve: .45, bio: 0, surf: 0, soleil: .2 }); } catch (e) {} } };
  const QW = new THREE.Quaternion(), TNA = new THREE.Vector3(1, 0, 0);
  const R3 = { p: null, n: null }; window.__promDbg = () => ({ sas, off: OFF2, B: BAL, NA, phase, u: BAL && +BAL.u.toFixed(3), plan: BAL && BAL.plan, seg: BAL && BAL.seg, RD: BAL && BAL.RD, tB });
}
/* (10.407) L'ÉPAVE DU TITANIC, d'après les photos : la proue, ses rambardes et ses rusticles, les ancres, la coque rivetée et ses hublots, le gaillard d'avant (cabestans, bittes, chaînes),
   le mât couché vers la passerelle, la colonne du télémoteur, le puits du grand escalier, la galerie du pont A et ses fenêtres, les cabines aux lits de fer, la cassure et le champ de débris.
   Repère : la proue en x = 0, la cassure en x = 140, le sédiment vers y = 0 ; bâbord du côté des z positifs. */
function nEpave(PEU) {
  const G = new THREE.Group(), XB = 140, W0 = 14, rnd = (a, b) => a + Math.random() * (b - a), V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const M1912 = new Set(), TBL = [];   /* (10.410) ce que le flash de 1912 cache, et les tables de la salle à manger */
  const yPont = x => x < 38 ? 14 + 1.7 * Math.pow(Math.max(0, 1 - x / 38), 2) : x < 58 ? 11 : 14;   // (le pont : le gaillard qui se relève vers l'étrave, le puits avant plus bas)
  const yBord = x => x < 38 ? yPont(x) : x < 58 ? 12.3 : 14;
  const demi = (x, y) => { if (x < 0) return .12; const f = x < 46 ? 1 - Math.pow(1 - x / 46, 2.3) : 1, fl = x < 34 ? 1 - .16 * (1 - x / 34) * (1 - Math.min(1, Math.max(0, (y + 4) / 19))) : 1; return Math.max(.12, W0 * f * fl); };
  const sol = (x, z) => { const az = Math.abs(z), w = demi(Math.max(0, Math.min(XB, x)), 0); let h = .35 * Math.sin(x * .09 + z * .05) * Math.sin(z * .11 - x * .03) + .18 * Math.sin(x * .31 + 1.3) * Math.sin(z * .27);
    if (x > -12 && x < XB + 8) { const k = (x < 0 ? Math.max(0, 1 + x / 12) : x > XB ? Math.max(0, 1 - (x - XB) / 8) : 1) * (x < 80 ? 1.8 + 1.8 * (1 - Math.max(0, x) / 80) : 1.8 - (Math.min(XB, x) - 80) / 60 * .6); h += k * Math.exp(-Math.pow(Math.max(0, az - w), 2) / 30); }   // (le bourrelet de vase que la proue a soulevé)
    return h; };
  // ---------- les textures
  const tex = (cv) => { const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const tache = (c, w, h, n, cols, r0, r1) => { for (let i = 0; i < n; i++) { const [r, g, b, a] = cols[(Math.random() * cols.length) | 0], rr = r0 + Math.random() * (r1 - r0); c.fillStyle = `rgba(${r},${g},${b},${a * Math.random()})`; c.beginPath(); c.ellipse(Math.random() * w, Math.random() * h, rr, rr * (.4 + Math.random() * .6), Math.random() * 3, 0, 7); c.fill(); } };
  const coulures = (c, w, h, n, col, l0, l1) => { for (let i = 0; i < n; i++) { const x = Math.random() * w, y = Math.random() * h, l = l0 + Math.random() * (l1 - l0), lw = 2 + Math.random() * 9, gr = c.createLinearGradient(0, y, 0, y + l); gr.addColorStop(0, `rgba(${col},${.25 + Math.random() * .45})`); gr.addColorStop(1, `rgba(${col},0)`); c.fillStyle = gr; c.fillRect(x - lw / 2, y, lw, l); } };
  const cvC = toile(1024, 1024, (c, w, h) => { c.fillStyle = "#22160f"; c.fillRect(0, 0, w, h);   // (la coque : 16 m par 16 m ; des virures de 2 m, rivetées)
    tache(c, w, h, 900, [[12, 8, 5, .8], [92, 40, 16, .6], [120, 58, 26, .5], [60, 30, 16, .7], [140, 120, 100, .2]], 6, 60);
    for (let r = 0; r < 8; r++) { const y = r * 128; c.fillStyle = "rgba(6,4,2,.85)"; c.fillRect(0, y, w, 3); const o = (r % 2) * 224; for (let x = o; x < w + 448; x += 448) c.fillRect(x % w, y, 3, 128);
      for (let x = 0; x < w; x += 9) for (const yy of [y + 7, y + 14]) { c.fillStyle = "rgba(170,110,60,.5)"; c.beginPath(); c.arc(x, yy, 1.8, 0, 7); c.fill(); c.fillStyle = "rgba(10,6,4,.7)"; c.beginPath(); c.arc(x + .9, yy + .9, 1.2, 0, 7); c.fill(); } }
    coulures(c, w, h, 280, "150,62,22", 40, 380); coulures(c, w, h, 90, "190,110,50", 20, 140); coulures(c, w, h, 60, "8,5,3", 30, 260); tache(c, w, h, 300, [[170, 150, 120, .18], [200, 190, 170, .12]], 1, 5); });
  const cvR = toile(512, 512, (c, w, h) => { c.fillStyle = "#4a2614"; c.fillRect(0, 0, w, h); tache(c, w, h, 700, [[110, 50, 20, .7], [70, 34, 16, .8], [150, 80, 36, .5], [30, 16, 8, .7], [160, 140, 110, .2]], 3, 30); coulures(c, w, h, 120, "140,60,22", 20, 200); coulures(c, w, h, 40, "20,10,6", 20, 160); tache(c, w, h, 200, [[190, 170, 140, .2]], 1, 3); });
  const cvP = toile(512, 512, (c, w, h) => { c.fillStyle = "#3e2a1c"; c.fillRect(0, 0, w, h);   // (le pont : les bordages de bois mangés, l'acier dessous)
    for (let y = 0; y < h; y += 16) { const k = Math.random(); c.fillStyle = k < .55 ? `rgb(${60 + Math.random() * 25},${50 + Math.random() * 18},${42 + Math.random() * 14})` : k < .8 ? "#5a2c14" : "#1a0e08"; c.fillRect(0, y + 1, w, 14); c.fillStyle = "rgba(10,6,4,.8)"; c.fillRect(0, y, w, 2); }
    for (let i = 0; i < 160; i++) { c.fillStyle = "rgba(8,5,3,.7)"; c.fillRect(Math.random() * w, ((Math.random() * 32) | 0) * 16, 2, 16); } tache(c, w, h, 400, [[110, 52, 22, .5], [20, 12, 8, .6], [150, 135, 110, .2]], 4, 40); });
  const cvS = toile(512, 512, (c, w, h) => { c.fillStyle = "#57524a"; c.fillRect(0, 0, w, h); tache(c, w, h, 1400, [[80, 76, 66, .5], [110, 104, 92, .4], [50, 46, 40, .5], [130, 120, 100, .3]], 2, 26); tache(c, w, h, 500, [[170, 165, 150, .5]], .5, 1.5); });
  const cvF = toile(256, 192, (c, w, h) => { c.drawImage(cvR, 0, 0, 512, 384, 0, 0, w, h); c.fillStyle = "rgba(6,4,3,.96)"; c.fillRect(78, 46, 100, 84); c.strokeStyle = "#6a3a1c"; c.lineWidth = 6; c.strokeRect(78, 46, 100, 84); c.lineWidth = 3; c.beginPath(); c.moveTo(128, 46); c.lineTo(128, 130); c.stroke(); coulures(c, w, h, 14, "140,60,22", 10, 60); });
  const cvB = toile(256, 256, (c, w, h) => { c.drawImage(cvR, 0, 0, w, h); c.fillStyle = "rgba(5,3,2,.95)"; for (const [x, y, r] of [[128, 150, 46], [70, 92, 34], [186, 92, 34]]) { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }   // (le fond d'une chaudière : ses foyers)
    c.strokeStyle = "rgba(150,80,30,.7)"; c.lineWidth = 5; c.beginPath(); c.arc(128, 128, 120, 0, 7); c.stroke(); for (let a = 0; a < 6.28; a += .16) { c.fillStyle = "#a06030"; c.beginPath(); c.arc(128 + Math.cos(a) * 112, 128 + Math.sin(a) * 112, 3, 0, 7); c.fill(); } });
  const tC = tex(cvC), tR = tex(cvR), tP = tex(cvP), tS = tex(cvS), tF = tex(cvF), tB = tex(cvB);
  const mC = new THREE.MeshStandardMaterial({ map: tC, bumpMap: tC, bumpScale: 2, roughness: .9, metalness: .2, side: THREE.DoubleSide }), mR = new THREE.MeshStandardMaterial({ map: tR, bumpMap: tR, bumpScale: 2, roughness: .95, metalness: .15 });
  const mP = new THREE.MeshStandardMaterial({ map: tP, bumpMap: tP, bumpScale: 2, roughness: .95, metalness: .05 }), mS = new THREE.MeshStandardMaterial({ map: tS, roughness: 1, metalness: 0 }), mF = new THREE.MeshStandardMaterial({ map: tF, roughness: .95, metalness: .15 });
  const mFer = new THREE.MeshStandardMaterial({ color: 0x5a3220, roughness: .8, metalness: .45 }), mBr = new THREE.MeshStandardMaterial({ color: 0x7a7046, roughness: .45, metalness: .8 }), mNoir = new THREE.MeshStandardMaterial({ color: 0x0a0604, roughness: 1 });
  const mPorc = new THREE.MeshStandardMaterial({ color: 0xcfc6b4, roughness: .4 }), mChd = new THREE.MeshStandardMaterial({ map: tB, roughness: .95, metalness: .1 });
  // ---------- les morceaux : tout est cuit en un seul maillage par matière ; les boîtes pleines servent aussi aux collisions
  const GEO = new Map(), COL = [], VID = [], RIS = [];
  const ajG = (m, g) => { if (!GEO.has(m)) GEO.set(m, []); GEO.get(m).push(g); };
  const uvM = (g, s, y0 = 0, sy) => { const p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv; if (!uv || !n) return g; for (let i = 0; i < p.count; i++) { const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i)), az = Math.abs(n.getZ(i)); let u, v;
      if (ay >= ax && ay >= az) { u = p.getX(i); v = p.getZ(i); } else if (ax >= az) { u = p.getZ(i); v = p.getY(i) - y0; } else { u = p.getX(i); v = p.getY(i) - y0; } uv.setXY(i, u / s, v / (sy || s)); } return g; };
  const boite = (m, x0, x1, y0, y1, z0, z1, solide = true, s = 4, y0u, syu) => { const a = Math.min(x0, x1), b = Math.max(x0, x1), za = Math.min(z0, z1), zb = Math.max(z0, z1); if (b - a < 1e-3 || y1 - y0 < 1e-3 || zb - za < 1e-3) return;
    const g = new THREE.BoxGeometry(b - a, y1 - y0, zb - za); g.translate((a + b) / 2, (y0 + y1) / 2, (za + zb) / 2); uvM(g, s, y0u, syu); ajG(m, g); if (solide) COL.push([a, b, y0, y1, za, zb]); };
  const Qt = new THREE.Quaternion(), Yv = V3(0, 1, 0);
  const mFerP = mFer.clone(); M1912.add(mFerP);   /* (10.418) les rambardes et les bossoirs du pont des embarcations s'effacent au souvenir de 1912 */
  const barre = (m, a, b, r, r2, seg = 7, ouvert = false) => { const d = b.clone().sub(a), l = d.length(); if (l < 1e-4) return; const g = new THREE.CylinderGeometry(r2 ?? r, r, l, seg, 1, ouvert); Qt.setFromUnitVectors(Yv, d.normalize()); g.applyMatrix4(new THREE.Matrix4().compose(a.clone().add(b).multiplyScalar(.5), Qt, V3(1, 1, 1))); uvM(g, 2); ajG(m, g); };
  const colLigne = (a, b, r) => { const l = a.distanceTo(b), n = Math.max(1, Math.ceil(l / Math.max(.3, r * 1.5))); for (let i = 0; i <= n; i++) { const p = a.clone().lerp(b, i / n); COL.push([p.x - r, p.x + r, p.y - r, p.y + r, p.z - r, p.z + r]); } };
  const cuire = (o) => { o.updateMatrixWorld(true); o.traverse(m => { if (m.isMesh) { const g = m.geometry.clone().applyMatrix4(m.matrixWorld); uvM(g, m.userData.s || 2); ajG(m.material, g); } }); };
  const mk = (g, m, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, par) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); if (par) par.add(o); return o; };
  const pente = (x, y) => (demi(x + .1, y) - demi(x - .1, y)) / .2;
  // ---------- la coque : les deux flancs, du bulbe de vase jusqu'au plat-bord
  { const XS = []; for (let x = 0; x < 12; x += x < 2 ? .5 : 1) XS.push(x); for (let x = 12; x <= XB; x += 2) XS.push(x); XS.push(37.9, 38.1, 57.9, 58.1); XS.sort((a, b) => a - b);
    const NJ = 16, P = [], UV = [], I = [];
    for (const s of [1, -1]) { const b0 = P.length / 3; for (const x of XS) { const yt = yBord(x); for (let j = 0; j <= NJ; j++) { const y = -4 + (yt + 4) * j / NJ; P.push(x, y, s * demi(x, y)); UV.push(x / 16, (y + 4) / 16); } }
      for (let i = 0; i < XS.length - 1; i++) for (let j = 0; j < NJ; j++) { const a = b0 + i * (NJ + 1) + j, b = a + NJ + 1; if (s > 0) I.push(a, b, b + 1, a, b + 1, a + 1); else I.push(a, b + 1, b, a, a + 1, b + 1); } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(UV, 2)); g.setIndex(I); g.computeVertexNormals(); ajG(mC, g);
    barre(mC, V3(.02, -4, 0), V3(.02, yPont(0) + .05, 0), .16, .16, 8);   // (l'étrave)
    // les ponts : le gaillard, le puits avant, le pont C sous les superstructures
    /* (10.411) le pont est percé à l'écoutille avant (19.66-22.84, ±1.84) : on voit le puits, et le robot y descend par un vrai trou */
    const pont = (x0, x1, dx, yf, ins, trou) => { const P2 = [], U2 = [], I2 = [], xs = []; for (let x = x0; x < x1 - 1e-6; x += dx) xs.push(x); xs.push(x1); const NZ = 10;
      if (trou) { xs.push(trou[0], trou[1]); xs.sort((a, b) => a - b); }
      xs.forEach(x => { const y = yf(x), w = Math.max(.05, demi(x, y) - ins); const zs = []; if (trou && w > trou[2] + .4) { for (let k = 0; k <= 4; k++) zs.push(-w + (w - trou[2]) * k / 4); zs.push(0); for (let k = 4; k >= 0; k--) zs.push(w - (w - trou[2]) * k / 4); } else for (let k = 0; k <= NZ; k++) zs.push((k / NZ * 2 - 1) * w);
        for (const z of zs) { const u = z / w; P2.push(x, y + .2 * (1 - u * u), z); U2.push(x / 4, z / 4); } });
      for (let i = 0; i < xs.length - 1; i++) for (let k = 0; k < NZ; k++) { const a = i * (NZ + 1) + k, b = a + NZ + 1; if (trou) { const xm = (xs[i] + xs[i + 1]) / 2, zm = (P2[a * 3 + 2] + P2[(a + 1) * 3 + 2]) / 2; if (xm > trou[0] && xm < trou[1] && Math.abs(zm) < trou[2]) continue; } I2.push(a, a + 1, b + 1, a, b + 1, b); }
      const g2 = new THREE.BufferGeometry(); g2.setAttribute("position", new THREE.Float32BufferAttribute(P2, 3)); g2.setAttribute("uv", new THREE.Float32BufferAttribute(U2, 2)); g2.setIndex(I2); g2.computeVertexNormals(); ajG(mP, g2); };
    pont(0, 38, .5, yPont, .04, [19.66, 22.84, 1.84]); pont(38, 58, 2, () => 11, .3); pont(58, XB, 4, () => 14, .02); }
  // les cloisons du puits avant, ses pavois
  boite(mR, 37.8, 38.1, 11, 14.1, -demi(38, 11) + .1, demi(38, 11) - .1); boite(mR, 57.9, 58.2, 11, 14.05, -13.9, 13.9);
  for (const s of [1, -1]) { boite(mNoir, 38.1, 38.13, 11, 13, s * 3, s * 4.2, false); boite(mNoir, 57.87, 57.9, 11, 13, s * 3.4, s * 4.6, false); boite(mR, 38, 46, 11, 12.3, s * 13.45, s * 13.8); boite(mR, 46, 58, 11, 12.3, s * 13.7, s * 14); }
  // ---------- les rambardes : trois lisses, des chandeliers ; à tribord, une travée tordue
  const rambarde = (pts, h, sag, mF = mFer) => { for (const [k, r] of [[1, .045], [.66, .026], [.33, .026]]) { const Q = pts.map(p => V3(p.x, p.y + h * k - (sag ? sag(p) * k : 0), p.z)), cv = new THREE.CatmullRomCurve3(Q);
      const g = new THREE.TubeGeometry(cv, Math.max(8, Q.length * 3), r, 5, false); uvM(g, 1); ajG(mF, g); Q.forEach((q, i) => { if (i % 2 === 0 && Math.random() < .55) RIS.push([q.x, q.y - r, q.z, k > .9 ? rnd(.2, .7) : rnd(.1, .4)]); }); }
    pts.forEach((p, i) => { const sg = sag ? sag(p) : 0; if (i % 2 === 0 && sg < .05) barre(mF, p, V3(p.x, p.y + h, p.z), .032, .028, 5); else if (i % 2 === 0 && Math.random() < .4) barre(mF, p, V3(p.x + .3, p.y + h - sg, p.z + Math.sign(p.z) * .35), .032, .028, 5);
      COL.push([p.x - .12, p.x + .12, p.y, p.y + h - sg, p.z - .12, p.z + .12]); }); };
  { const P1 = []; for (let x = 38; x > .7; x -= .7) P1.push(V3(x, yPont(x) + .02, demi(x, yPont(x)) - .2)); P1.push(V3(.35, yPont(.35) + .02, 0)); const P2 = P1.slice(0, -1).reverse().map(p => V3(p.x, p.y, -p.z)), PP = [...P1, ...P2];
    rambarde(PP, 1.12, p => (p.z < 0 && p.x > 19 && p.x < 27) ? .6 * Math.sin((p.x - 19) / 8 * Math.PI) : 0, mFerP);
    for (const s of [1, -1]) { const Q = []; for (let x = 38.3; x < 57.8; x += .7) Q.push(V3(x, 12.3, s * 13.75)); rambarde(Q, .9); }
    for (const s of [1, -1]) { let Q = []; for (let x = 60.4; x < 128; x += .7) { if ((x > 79 && x < 84) || (x > 103 && x < 107.5)) { if (Q.length > 2) rambarde(Q, 1.0, null, mFerP); Q = []; continue; } Q.push(V3(x, 20.4, s * 13.2)); } if (Q.length > 2) rambarde(Q, 1.0, null, mFerP); }
    const Q = []; for (let z = -15.2; z <= 15.21; z += .7) Q.push(V3(60.25, 20.4, z)); rambarde(Q, 1.05, null, mFerP); }
  // ---------- les hublots (des anneaux de laiton, le verre noir), le nom sur l'étrave
  const HUB = []; const ligneHub = (y, x0, x1, pas, motif) => { let k = 0; for (let x = x0; x < x1; x += pas, k++) if (motif(k)) for (const s of [1, -1]) { const w = demi(x, y); HUB.push([x, y, s * (w + .02), Math.atan2(-pente(x, y), s)]); if (Math.random() < .35) RIS.push([x, y - .22, s * (w + .05), rnd(.15, .5)]); } };
  ligneHub(12.6, 3, 36, 1.6, k => k % 5 !== 2); ligneHub(12.6, 60, XB - 1, 1.4, k => k % 6 !== 5); ligneHub(10.3, 5, XB - 1, 1.5, k => k % 7 !== 3); ligneHub(8, 9, XB - 1, 1.6, k => k % 4 !== 1); ligneHub(5.7, 16, XB - 1, 1.8, k => k % 5 !== 0);
  { const gA = new THREE.TorusGeometry(.2, .045, 6, 14), gV = new THREE.CircleGeometry(.19, 14), mA = new THREE.MeshStandardMaterial({ color: 0x6a5634, roughness: .5, metalness: .75 }), mV = new THREE.MeshStandardMaterial({ color: 0x050707, roughness: .15, metalness: .7 });
    const IA = new THREE.InstancedMesh(gA, mA, HUB.length), IV = new THREE.InstancedMesh(gV, mV, HUB.length), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), one = V3(1, 1, 1);
    HUB.forEach(([x, y, z, th], i) => { q.setFromEuler(e.set(0, th, 0)); m4.compose(V3(x, y, z), q, one); IA.setMatrixAt(i, m4); m4.compose(V3(x - Math.sin(th) * .01, y, z - Math.cos(th) * .01), q, one); IV.setMatrixAt(i, m4); }); G.add(IA); G.add(IV); }
  { const LET = {}; for (const ch of "TIANC") LET[ch] = new THREE.MeshStandardMaterial({ map: new THREE.CanvasTexture(toile(96, 96, (c, w, h) => { c.font = "bold 80px Georgia,serif"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = "rgba(196,160,104,.62)"; c.fillText(ch, 48, 52); c.globalCompositeOperation = "destination-out"; tache(c, w, h, 60, [[0, 0, 0, .9]], 2, 9); })), transparent: true, roughness: .9, depthWrite: false });
    const gL = new THREE.PlaneGeometry(.78, .78); for (const s of [1, -1]) [..."TITANIC"].forEach((ch, i) => { const x = s > 0 ? 4.4 + i * .95 : 10.1 - i * .95, y = 13.55, th = Math.atan2(-pente(x, y), s), w = demi(x, y) + .03; const me = new THREE.Mesh(gL, LET[ch]); me.position.set(x, y, s * w); me.rotation.y = th; G.add(me); }); }
  // ---------- les ancres, au ras des écubiers
  for (const s of [1, -1]) { const x = 8.2, y = 9.6, w = demi(x, y), A = new THREE.Group(); A.position.set(x, y, s * (w + .26)); A.rotation.y = Math.atan2(-pente(x, y), s); G.add(A);
    mk(new THREE.BoxGeometry(.34, 3.1, .28), mFer, 0, -1.05, 0, 0, 0, 0, A); mk(new THREE.BoxGeometry(1.9, .55, .44), mFer, 0, -2.5, 0, 0, 0, 0, A);
    for (const k of [-1, 1]) { mk(new THREE.CylinderGeometry(.08, .3, 1.55, 4), mFer, k * .78, -1.75, .03, 0, Math.PI / 4, k * .42, A); }
    mk(new THREE.TorusGeometry(.56, .12, 8, 20), mFer, 0, .62, -.12, 0, 0, 0, A); mk(new THREE.CircleGeometry(.48, 18), mNoir, 0, .62, -.16, 0, 0, 0, A); mk(new THREE.TorusGeometry(.22, .06, 6, 12), mFer, 0, .45, 0, 0, Math.PI / 2, 0, A);
    cuire(A); G.remove(A); COL.push([x - 1.2, x + 1.2, y - 3, y + .9, s > 0 ? w - .2 : -w - .7, s > 0 ? w + .7 : -w + .2]); for (let i = 0; i < 8; i++) RIS.push([x + rnd(-.9, .9), y - rnd(.5, 2.8), s * (w + .5), rnd(.15, .6)]); }
  // ---------- le gaillard d'avant : écubiers de pont, chaînes, guindeaux, cabestans, bittes, écoutille, grues, le pied du mât
  { const yp = yPont, cloche = (r0, r1, h) => new THREE.LatheGeometry([[r0 * .95, 0], [r0, .08], [r1, h * .5], [r1 * .92, h * .75], [r0 * .9, h * .92], [r0 * .4, h], [0, h + .02]].map(([a, b]) => new THREE.Vector2(a, b)), 18);
    const GR = new THREE.Group(); G.add(GR);
    for (const s of [1, -1]) { mk(new THREE.CylinderGeometry(.48, .5, .14, 16), mFerP, 5, yp(5) + .07, s * 2.9, 0, 0, 0, GR); mk(cloche(.5, .62, .75), mFerP, 11, yp(11), s * 2.1, 0, 0, 0, GR); mk(cloche(.48, .36, .9), mFerP, 16, yp(16), s * 4.8, 0, 0, 0, GR); mk(cloche(.42, .32, .8), mFerP, 31, yp(31), s * 5.6, 0, 0, 0, GR);
      for (const xb of [6.5, 18, 29.5]) { const z = s * (demi(xb, yp(xb)) - 1.2), y = yp(xb); mk(new THREE.BoxGeometry(1.5, .12, .62), mFerP, xb, y + .06, z, 0, 0, 0, GR); for (const k of [-1, 1]) { mk(new THREE.CylinderGeometry(.22, .24, .72, 12), mFerP, xb + k * .42, y + .42, z, 0, 0, 0, GR); mk(new THREE.CylinderGeometry(.29, .29, .08, 12), mFerP, xb + k * .42, y + .8, z, 0, 0, 0, GR); }
        COL.push([xb - .8, xb + .8, y, y + .85, z - .35, z + .35]); }
      COL.push([10.4, 11.6, yp(11), yp(11) + .8, s * 2.1 - .65, s * 2.1 + .65], [15.5, 16.5, yp(16), yp(16) + .9, s * 4.8 - .5, s * 4.8 + .5], [30.6, 31.4, yp(31), yp(31) + .8, s * 5.6 - .45, s * 5.6 + .45]); }
    mk(cloche(.5, .6, .7), mFerP, 12.6, yp(12.6), 0, 0, 0, 0, GR); COL.push([12, 13.2, yp(12.6), yp(12.6) + .75, -.6, .6]);
    // les écoutilles : un surbau, un trou noir
    const ecout = (x0, x1, hw, y, trou) => { for (const [a, b, c2, d] of [[x0, x1, -hw, -hw + .16], [x0, x1, hw - .16, hw], [x0, x0 + .16, -hw, hw], [x1 - .16, x1, -hw, hw]]) boite(mR, a, b, y, y + .62, c2, d); if (!trou) boite(mNoir, x0 + .16, x1 - .16, y + .26, y + .28, -hw + .16, hw - .16, false); };
    ecout(19.5, 23, 2, yp(23) - .02, true); ecout(42, 45.5, 2.2, 11); ecout(50.5, 54, 2.2, 11);
    // les grues de charge
    const grue = (x, z, y, ry) => { const g2 = new THREE.Group(); g2.position.set(x, y, z); g2.rotation.y = ry; GR.add(g2); mk(new THREE.CylinderGeometry(.32, .4, 2.1, 12), mFerP, 0, 1.05, 0, 0, 0, 0, g2); mk(new THREE.BoxGeometry(1.1, .9, .9), mR, 0, 2.4, 0, 0, 0, 0, g2); mk(new THREE.BoxGeometry(.22, .26, 5.2), mFerP, 0, 3.3, 2.3, -.42, 0, 0, g2); COL.push([x - .6, x + .6, y, y + 2.9, z - .6, z + .6]); };
    grue(33, 3.6, yp(33), -.6); grue(33, -3.6, yp(33), .9 + Math.PI); grue(55, 3.5, 11, .2); grue(55, -3.5, 11, Math.PI - .3);
    cuire(GR); G.remove(GR); }
  // le mât de misaine, tombé vers la passerelle, avec son nid-de-pie
  { const A = V3(35.6, 14.3, .3), B = V3(61.4, 22.6, 1.6); barre(mFer, A, B, .48, .3, 10); colLigne(A, B, .45); const N2 = A.clone().lerp(B, .55), d = B.clone().sub(A).normalize(); barre(mR, N2.clone().addScaledVector(d, -.6), N2.clone().addScaledVector(d, .6), .78, .78, 14, true); colLigne(N2.clone().addScaledVector(d, -.6), N2.clone().addScaledVector(d, .6), .8);
    mk(new THREE.CylinderGeometry(.7, .75, .2, 12), mFer); barre(mFer, V3(35.2, 14.05, .3), V3(35.2, 14.5, .3), .7, .62, 12);
    for (let u = .05; u < .95; u += .04) { const q = A.clone().lerp(B, u); RIS.push([q.x, q.y - .4, q.z + rnd(-.2, .2), rnd(.2, .8)]); } for (let i = 0; i < 10; i++) { const a = i / 10 * 6.28; RIS.push([N2.x + Math.cos(a) * .7 * .4, N2.y - .7, N2.z + Math.sin(a) * .7, rnd(.3, 1)]); } }
  // ---------- les superstructures : pont B fermé (fenêtres), pont A (la galerie et les cabines), pont des embarcations
  const ZO = 13.4, murLong = (m, x0, x1, zA, zB, y0, y1, trous) => { let x = x0; for (const [a, b, ya, yb] of trous) { if (a > x) boite(m, x, a, y0, y1, zA, zB); if (ya > y0) boite(m, a, b, y0, ya, zA, zB); if (yb < y1) boite(m, a, b, yb, y1, zA, zB); x = b; } if (x < x1) boite(m, x, x1, y0, y1, zA, zB); };
  const murTrav = (m, xA, xB, z0, z1, y0, y1, trous) => { let z = z0; for (const [a, b, ya, yb] of trous) { if (a > z) boite(m, xA, xB, y0, y1, z, a); if (ya > y0) boite(m, xA, xB, y0, ya, a, b); if (yb < y1) boite(m, xA, xB, yb, y1, a, b); z = b; } if (z < z1) boite(m, xA, xB, y0, y1, z, z1); };
  { const bloc = (x0, x1, z0, z1) => boite(mF, x0, x1, 14, 17, z0, z1, true, 4, 14, 3);
    bloc(60, 76, -ZO, ZO); bloc(76, 81, 2.6, ZO); bloc(76, 81, -ZO, -2.6); bloc(81, 87, -ZO, ZO); bloc(87, 92, 3.2, ZO); bloc(87, 92, -ZO, -3.2); bloc(92, 134, -ZO, ZO); }
  // pont A : le mur des fenêtres de la galerie, le mur des cabines, le cœur (les tambours des cheminées), les cloisons
  for (const s of [1, -1]) { const zo = [s * 13, s * ZO], T = []; for (let x = 61.2; x < 132; x += 3.2) T.push([x, x + 2.4, 17.9, 19.4]); murLong(mR, 60.4, 134, ...zo, 17, 20, T);
    T.forEach(([a, b]) => { for (let x = a + .2; x < b; x += .35) if (Math.random() < .6) RIS.push([x, 19.38, s * rnd(13, ZO), rnd(.1, .45)]); });
    const T2 = []; for (let x0 = 62; x0 < 132; x0 += 5) { if (x0 === 87) T2.push([87.4, 91.6, 17, 19.6]); else T2.push([x0 + 1.4, x0 + 2.8, 17, 19.3], [x0 + 3.4, x0 + 4.5, 17.9, 19.2]); } murLong(mR, 60.4, 132.2, s * 9.2, s * 9.6, 17, 20, T2);
    for (let x0 = 62; x0 <= 132; x0 += 5) boite(mR, x0 - .1, x0 + .1, 17, 20, s * 3.2, s * 9.2); boite(mR, 76, 81, 17, 20, s * 2.6, s * 3.2); }
  murTrav(mR, 60, 60.4, -ZO, ZO, 17, 20, [[-11, -8.6, 17.9, 19.4], [-5.5, -3.1, 17.9, 19.4], [3.1, 5.5, 17.9, 19.4], [8.6, 11, 17.9, 19.4]]); boite(mR, 60.4, 62, 17, 20, -9.6, 9.6);
  boite(mR, 62, 76, 17, 20, -3.2, 3.2); boite(mR, 81, 87, 17, 20, -3.2, 3.2); boite(mR, 92, 132.2, 17, 20, -3.2, 3.2); boite(mR, 132.2, 134, 17, 20, -13, 13);
  // le pont des embarcations, troué par la cheminée et par la verrière de l'escalier
  { const pl = (x0, x1, z0, z1) => boite(mP, x0, x1, 20, 20.4, z0, z1);
    pl(60, 76, -ZO, ZO); pl(76, 81, 2.6, ZO); pl(76, 81, -ZO, -2.6); pl(81, 87, -ZO, ZO); pl(87, 92, 3.2, ZO); pl(87, 92, -ZO, -3.2); pl(92, 126, -ZO, ZO);
    { const g = new THREE.BoxGeometry(8, .4, 2 * ZO); g.applyMatrix4(nM4(130, 19.3, 0, .05, 0, -.22)); uvM(g, 4); ajG(mP, g); COL.push([126, 134, 18.2, 20.4, -ZO, ZO]); }   // (l'arrière, affaissé)
    for (const [x0, x1, hw] of [[76, 81, 2.6], [87, 92, 3.2]]) for (const [a, b, c2, d] of [[x0, x1, -hw - .2, -hw], [x0, x1, hw, hw + .2], [x0 - .2, x0, -hw - .2, hw + .2], [x1, x1 + .2, -hw - .2, hw + .2]]) boite(mFer, a, b, 20.4, 20.75, c2, d);
    for (const s of [1, -1]) for (let x = 60.5; x < 126; x += .45) if (Math.random() < .5) RIS.push([x, 19.98, s * (ZO + .02), rnd(.2, 1.1)]); }
  // les vides : le puits de la cheminée (noir de suie) et celui du grand escalier, jusqu'au pont D
  VID.push([76, 81, 10.9, 21, -2.6, 2.6], [87, 92, 8.1, 21, -3.2, 3.2]);
  boite(mNoir, 76, 81, 10.6, 11, -2.6, 2.6); for (const s of [1, -1]) boite(mNoir, 76, 81, 11, 14, s * 2.6, s * 2.8); boite(mNoir, 75.8, 76, 11, 14, -2.8, 2.8); boite(mNoir, 81, 81.2, 11, 14, -2.8, 2.8);
  for (const s of [1, -1]) boite(mR, 87, 92, 11, 14, s * 3.2, s * 3.4); boite(mR, 86.8, 87, 11, 14, -3.4, 3.4); boite(mR, 92, 92.2, 11, 14, -3.4, 3.4);
  { // ce qui reste de l'escalier : les limons, des bouts de rampe, les arcs de la verrière, le lustre
    for (const z of [-1.6, 1.6]) { barre(mFer, V3(87.4, 11, z), V3(91.4, 14.2, z), .1, .1, 6); colLigne(V3(87.4, 11, z), V3(91.4, 14.2, z), .15); }
    barre(mFer, V3(87.4, 14, -1.6), V3(89.4, 11.6, -1.4), .08, .08, 6);
    for (const s of [1, -1]) { const cv = new THREE.CatmullRomCurve3([V3(87.3, 17.95, s * 3.1), V3(88.6, 17.95, s * 2.6), V3(89.5, 17.92, s * 2.45), V3(90.4, 17.6, s * 2.7)]); const g = new THREE.TubeGeometry(cv, 20, .035, 5, false); uvM(g, 1); ajG(mFer, g); }
    for (const [x, a0, ar] of [[87.8, .3, 1.1], [89.5, .2, .8], [91.2, .5, 1.3]]) { const g = new THREE.TorusGeometry(3.2, .07, 5, 18, ar); g.applyMatrix4(nM4(x, 20.6, 0, 0, Math.PI / 2, a0)); uvM(g, 1); ajG(mFer, g); }
    barre(mFer, V3(89.5, 20, 0), V3(89.5, 17.7, 0), .03, .03, 5); const LU = new THREE.Group(); LU.position.set(89.5, 17.55, 0); G.add(LU); mk(new THREE.TorusGeometry(.42, .05, 6, 18), mBr, 0, 0, 0, Math.PI / 2, 0, 0, LU); mk(new THREE.SphereGeometry(.16, 10, 8), mBr, 0, -.08, 0, 0, 0, 0, LU);
    for (let k = 0; k < 6; k++) { const a = k / 6 * 6.28; mk(new THREE.CylinderGeometry(.02, .02, .45, 4), mBr, Math.cos(a) * .22, -.04, Math.sin(a) * .22, 0, -a, Math.PI / 2, LU); mk(new THREE.SphereGeometry(.06, 6, 5), mBr, Math.cos(a) * .44, .04, Math.sin(a) * .44, 0, 0, 0, LU); RIS.push([89.5 + Math.cos(a) * .42, 17.5, Math.sin(a) * .42, rnd(.2, .5)]); }
    cuire(LU); G.remove(LU); }
  // les cabines : un lit de fer (montants, barreaux, sommier), une table de toilette et sa cuvette
  { const LT = new THREE.Group(); G.add(LT); const tub = (a, b, r = .028) => { const d = b.clone().sub(a), l = d.length(), m = mk(new THREE.CylinderGeometry(r, r, l, 5), mFer); m.position.copy(a).add(b).multiplyScalar(.5); m.quaternion.setFromUnitVectors(Yv, d.normalize()); return m; };
    for (const s of [1, -1]) for (let x0 = 62; x0 < 132; x0 += 5) { if (x0 === 87) continue; const lit = new THREE.Group(); lit.position.set(x0 + .82, 17, s * 4.6); lit.rotation.y = rnd(-.06, .06); lit.rotation.z = rnd(-.04, .04); LT.add(lit);
      const xa = -.45, xb = .45, za = -1, zb = 1, zt = s > 0 ? za : zb, zp = s > 0 ? zb : za;   // (la tête contre le mur du fond)
      for (const [x, z, h] of [[xa, zt, 1.15], [xb, zt, 1.15], [xa, zp, .85], [xb, zp, .85]]) lit.add(tub(V3(x, 0, z), V3(x, h, z), .035));
      for (const x of [xa, xb]) lit.add(tub(V3(x, .42, za), V3(x, .42, zb)));
      for (const [z, h] of [[zt, 1.15], [zp, .85]]) { lit.add(tub(V3(xa, h, z), V3(xb, h, z), .032)); lit.add(tub(V3(xa, .55, z), V3(xb, .55, z))); for (let k = 1; k < 6; k++) { const x = xa + (xb - xa) * k / 6; lit.add(tub(V3(x, .55, z), V3(x, h, z), .018)); } }
      for (let k = 1; k < 5; k++) { const z = za + (zb - za) * k / 5; lit.add(tub(V3(xa, .42 - (k === 2 || k === 3 ? .08 : 0), z), V3(xb, .42 - (k === 2 || k === 3 ? .08 : 0), z), .02)); }
      COL.push([x0 + .3, x0 + 1.35, 17, 17.75, s * 4.6 - 1.05, s * 4.6 + 1.05].map((v, i) => i >= 4 ? v : v)); const lo = COL[COL.length - 1]; if (lo[4] > lo[5]) [lo[4], lo[5]] = [lo[5], lo[4]];
      boite(mR, x0 + 3.9, x0 + 4.6, 17, 17.8, s * 3.25, s * 3.75); const cu = mk(new THREE.CylinderGeometry(.2, .14, .12, 14), mPorc, x0 + 4.25, 17.86, s * 3.5); LT.add(cu); RIS.push([x0 + 4.25, 17.78, s * 3.78, rnd(.1, .3)]); }
    cuire(LT); G.remove(LT); }
  // la maison des officiers, sur le pont des embarcations ; à tribord, sa paroi effondrée découvre la baignoire du commandant
  { const y0 = 20.4, y1 = 23.2, F = (a) => [a, a + 1, 21.3, 22.4];
    murTrav(mR, 63, 63.3, -5.5, 5.5, y0, y1, [[-4, -3, 21.3, 22.4], [-1.6, -.6, 21.3, 22.4], [.6, 1.6, 21.3, 22.4], [3, 4, 21.3, 22.4]]);
    murLong(mR, 63, 75, 5.2, 5.5, y0, y1, [F(64), F(66.5), F(69), F(71.5), [73.4, 74.2, 21.3, 22.4]]); murLong(mR, 63, 75, -5.5, -5.2, y0, y1, [F(64), [66.6, 71.2, y0, y1], F(72.4)]); boite(mR, 74.7, 75, y0, y1, -5.5, 5.5);
    boite(mR, 63, 66.6, y1, y1 + .25, -5.5, 5.5); boite(mR, 66.6, 71.2, y1, y1 + .25, -2, 5.5); boite(mR, 71.2, 75, y1, y1 + .25, -5.5, 5.5);
    for (const [x, a] of [[67.6, .5], [69.9, -.4]]) { const g = new THREE.BoxGeometry(1.9, 2.4, .1); g.applyMatrix4(nM4(x, 21.3, -6.2, a, .2, .15)); uvM(g, 2); ajG(mR, g); }
    const BA = new THREE.Group(); BA.position.set(69, y0, -3.6); BA.rotation.y = .08; G.add(BA); for (const [w, h, d, x, y, z] of [[1.7, .08, .72, 0, .04, 0], [1.7, .62, .07, 0, .31, -.33], [1.7, .62, .07, 0, .31, .33], [.07, .62, .72, -.82, .31, 0], [.07, .62, .72, .82, .31, 0]]) mk(new THREE.BoxGeometry(w, h, d), mPorc, x, y, z, 0, 0, 0, BA);
    for (const z of [-.15, .15]) mk(new THREE.CylinderGeometry(.03, .03, .9, 6), mFer, -.9, .9, z, 0, 0, 0, BA); cuire(BA); G.remove(BA); COL.push([68.1, 69.9, y0, y0 + .65, -4, -3.2]); for (let i = 0; i < 9; i++) RIS.push([68.2 + i * .2, y0 + .6, -3.25 - (i % 2) * .7, rnd(.1, .3)]);
    // la passerelle : ses ailes au-dessus de la mer, et, seule debout, la colonne du télémoteur
    for (const s of [1, -1]) boite(mP, 60.4, 62, 20.15, 20.4, s * ZO, s * 15.4);
    const TM = new THREE.Group(); TM.position.set(61.6, y0, 0); G.add(TM); mk(new THREE.CylinderGeometry(.34, .38, .12, 16), mBr, 0, .06, 0, 0, 0, 0, TM); mk(new THREE.CylinderGeometry(.16, .21, 1.05, 16), mBr, 0, .64, 0, 0, 0, 0, TM); mk(new THREE.CylinderGeometry(.24, .2, .14, 16), mBr, 0, 1.2, 0, 0, 0, 0, TM);
    mk(new THREE.BoxGeometry(.3, .32, .36), mBr, 0, 1.42, 0, 0, 0, 0, TM); mk(new THREE.CylinderGeometry(.08, .08, .2, 10), mBr, -.22, 1.42, 0, 0, 0, Math.PI / 2, TM); mk(new THREE.CylinderGeometry(.11, .11, .03, 14), mBr, 0, 1.6, 0, 0, 0, 0, TM); cuire(TM); G.remove(TM); COL.push([61.25, 61.95, y0, y0 + 1.65, -.35, .35]); }
  // les bossoirs, vides, le long du pont des embarcations
  { const BO = new THREE.Group(); G.add(BO); for (const x of [65, 69.5, 94, 98.5, 103, 108, 112.5, 117, 121.5]) for (const s of [1, -1]) { if (x === 103 && s < 0) continue; const b = new THREE.Group(); b.position.set(x, 20.4, s * 12.5); BO.add(b); mk(new THREE.BoxGeometry(.5, .45, .55), mFerP, 0, .22, 0, 0, 0, 0, b);
      const cv = new THREE.CatmullRomCurve3([V3(0, .3, 0), V3(0, 1.9, -s * .1), V3(0, 2.7, s * .45), V3(0, 2.75, s * 1.05), V3(0, 2.35, s * 1.35)]); mk(new THREE.TubeGeometry(cv, 14, .09, 6, false), mFerP, 0, 0, 0, 0, 0, 0, b);
      colLigne(V3(x, 20.6, s * 12.5), V3(x, 23, s * 12.6), .3); RIS.push([x, 23.05, s * 13.4, rnd(.2, .6)], [x, 22.6, s * 13.8, rnd(.2, .5)]); }
    cuire(BO); G.remove(BO); }
  // ---------- la cassure : le bout déchiré, les ponts qui dépassent, les poutres tordues, des tôles arrachées
  { murTrav(mNoir, 139.6, 139.85, -13.8, 13.8, -4, 14, [[4.5, 7, 5.2, 7.8]]); boite(mNoir, 133.8, 134, 14, 20, -13, 13);
    for (const y of [2.4, 5, 7.6, 10.2, 12.4]) for (let z = -12; z < 12; z += rnd(1.5, 4)) { const l = rnd(.3, 2.2), wz = rnd(1, 3), g = new THREE.BoxGeometry(l, .12, wz); g.applyMatrix4(nM4(139.8 + l / 2, y + rnd(-.3, .3), z, rnd(-.15, .15), 0, rnd(-.35, .2))); uvM(g, 2); ajG(mR, g); RIS.push([139.8 + l, y - .1, z, rnd(.3, 1.2)]); }
    for (let i = 0; i < 26; i++) { const s = Math.random() < .5 ? 1 : -1, cote = Math.random() < .7, y = cote ? rnd(-1, 13.6) : 14, z = cote ? s * 13.9 : rnd(-13, 13), l = rnd(.8, 2.6), g = new THREE.BoxGeometry(l, rnd(.8, 2.5), .08); g.applyMatrix4(nM4(140 + l * .4, y, z, rnd(-.3, .3), cote ? s * rnd(.2, .8) : Math.PI / 2 + rnd(-.4, .4), rnd(-.4, .4))); uvM(g, 2); ajG(Math.random() < .6 ? mC : mR, g); }
    for (let i = 0; i < 14; i++) { const a = V3(139.8, rnd(0, 14), rnd(-12, 12)), b = a.clone().add(V3(rnd(1, 4.5), rnd(-2.2, 1.6), rnd(-2, 2))); barre(mFer, a, b, .12, .09, 5); RIS.push([b.x, b.y - .1, b.z, rnd(.3, 1)]); }
    for (let i = 0; i < 8; i++) { const g = new THREE.BoxGeometry(rnd(1.5, 3), .1, rnd(1.5, 4)); g.applyMatrix4(nM4(rnd(128, 134), rnd(20.6, 22.5), rnd(-12, 12), rnd(-.6, .6), rnd(0, 3), rnd(-.6, .6))); uvM(g, 2); ajG(mR, g); }
    for (let z = -13.5; z < 13.5; z += .3) if (Math.random() < .7) RIS.push([139.9, 14 - rnd(0, .3), z, rnd(.4, 2)]); for (let y = 0; y < 14; y += .35) for (const s of [1, -1]) if (Math.random() < .6) RIS.push([139.95, y, s * rnd(12.5, 14), rnd(.3, 1.5)]); }
  /* (10.407) L'INTÉRIEUR, qu'on traverse : la cale avant sous l'écoutille, le grand couloir du pont E jusqu'à la cassure, l'escalier de service,
     la salle à manger des premières classes au pont D, sous le puits du grand escalier. (Les vides percent la coque ; leurs parois sont des boîtes pleines.) */
  { const mRi = mR.clone(), mPi = mP.clone(), mFi = mFer.clone(); for (const m of [mRi, mPi]) m.color.setHex(0x8a8a8a);
    const cvV = toile(128, 320, (c, w, h) => { c.fillStyle = "#1c1810"; c.fillRect(0, 0, w, h);
      for (let y = 8; y < h - 8; y += 9) for (let x = 30; x < w - 30; x += 9) { const k = Math.random(); c.fillStyle = k < .6 ? `rgb(${170 + Math.random() * 40},${205 + Math.random() * 30},${225 + Math.random() * 25})` : k < .85 ? "#8ab8d8" : "#e8eef0"; c.fillRect(x, y, 8, 8); }
      for (const x0 of [6, w - 28]) { c.fillStyle = "#1a3a7a"; c.fillRect(x0, 6, 22, h - 12); for (let y = 20; y < h - 12; y += 30) { c.fillStyle = "#d8a838"; c.beginPath(); c.arc(x0 + 11, y, 9, 0, 7); c.fill(); c.fillStyle = "#c86a28"; c.beginPath(); c.arc(x0 + 11, y, 4.5, 0, 7); c.fill(); c.strokeStyle = "#e8d8a0"; c.lineWidth = 1.5; c.beginPath(); c.arc(x0 + 11, y, 9, 0, 7); c.stroke(); } }
      c.strokeStyle = "#2a1a0c"; c.lineWidth = 5; c.strokeRect(3, 3, w - 6, h - 6); c.beginPath(); c.moveTo(28, 0); c.lineTo(28, h); c.moveTo(w - 28, 0); c.lineTo(w - 28, h); c.stroke();
      tache(c, w, h, 90, [[50, 26, 10, .55], [20, 14, 8, .5]], 3, 16); coulures(c, w, h, 20, "70,34,12", 20, 120); });
    const tV = new THREE.CanvasTexture(cvV); tV.colorSpace = THREE.SRGBColorSpace; const mVit = new THREE.MeshStandardMaterial({ map: tV, emissiveMap: tV, emissive: 0xffffff, emissiveIntensity: .55, roughness: .4, metalness: .2 });
    // une salle : son sol, son plafond, ses parois, avec des trous ; et le vide correspondant
    const salle = (x0, x1, y0, y1, z0, z1, T, mS2 = mRi, mSol = mPi) => { VID.push([x0, x1, y0, y1, z0, z1]); const e = .22;
      const plaque = (yA, yB, tr) => { const xs = [x0 - e, x1 + e]; let x = xs[0]; const L2 = (tr || []).slice().sort((a, b) => a[0] - b[0]);
        for (const [a, b, za, zb] of L2) { if (a > x) boite(mSol, x, a, yA, yB, z0 - e, z1 + e); boite(mSol, a, b, yA, yB, z0 - e, za); boite(mSol, a, b, yA, yB, zb, z1 + e); x = b; } if (x < xs[1]) boite(mSol, x, xs[1], yA, yB, z0 - e, z1 + e); };
      plaque(y0 - e, y0, T.sol); plaque(y1, y1 + e, T.haut);
      murLong(mS2, x0, x1, z0 - e, z0, y0, y1, (T.zm || []).slice().sort((a, b) => a[0] - b[0])); murLong(mS2, x0, x1, z1, z1 + e, y0, y1, (T.zp || []).slice().sort((a, b) => a[0] - b[0]));
      murTrav(mS2, x0 - e, x0, z0, z1, y0, y1, (T.xm || []).slice().sort((a, b) => a[0] - b[0])); murTrav(mS2, x1, x1 + e, z0, z1, y0, y1, (T.xp || []).slice().sort((a, b) => a[0] - b[0])); };
    // la cale avant : on y descend par l'écoutille ; au fond, la porte du couloir
    salle(12, 36.2, 5.2, 13.7, -5, 5, { haut: [[19.66, 22.84, -1.84, 1.84]], zp: [[30, 36.2, 5.2, 7.8]] });
    VID.push([19.66, 22.84, 13.5, 15.6, -1.84, 1.84]); for (const s of [1, -1]) boite(mRi, 19.66, 22.84, 13.9, yPont(22) - .02, s * 1.84, s * 2.04); boite(mRi, 19.46, 19.66, 13.9, yPont(20) - .02, -2.04, 2.04); boite(mRi, 22.84, 23.04, 13.9, yPont(23) - .02, -2.04, 2.04);
    for (let x = 13; x < 36; x += 1.2) for (const s of [1, -1]) boite(mFi, x, x + .18, 5.2, 13.7, s * 4.75, s * 5, false);
    for (const x of [16, 25.5, 31]) for (const z of [-2.6, 2.6]) { barre(mFi, V3(x, 5.2, z), V3(x, 13.7, z), .16, .16, 8); colLigne(V3(x, 5.6, z), V3(x, 13.3, z), .2); }
    for (const [x, z, w, h, d, r] of [[14.5, -3.2, 1.6, 1.2, 1.4, .2], [15.6, -3.6, 1.2, .9, 1.1, -.3], [28, 3.4, 2, 1.4, 1.5, .1], [33.5, -3.4, 1.5, 1, 1.3, .5], [24, -3.9, 1.2, .8, 1, .9]]) { const g = new THREE.BoxGeometry(w, h, d); g.applyMatrix4(nM4(x, 5.2 + h / 2 - .1, z, 0, r, .06)); uvM(g, 1.5); ajG(mRi, g); COL.push([x - w / 2, x + w / 2, 5.2, 5.2 + h, z - d / 2, z + d / 2]); }
    for (let i = 0; i < 40; i++) RIS.push([rnd(12.5, 36), 13.68, rnd(-4.8, 4.8), rnd(.2, .9)]);
    // le grand couloir du pont E, de la cale jusqu'à la cassure, ses portes de cabines, ses tuyaux
    salle(30, 140.2, 5.2, 7.8, 4.5, 7, { zm: [[29.9, 36.3, 5.2, 7.8]], xp: [[4.5, 7, 5.2, 7.8]], haut: [[108, 111, 4.5, 7]] });
    for (let x = 38; x < 139; x += 2.6) for (const [z0, z1] of [[4.5, 4.52], [6.98, 7]]) if (Math.random() < .85) boite(Math.random() < .3 ? mNoir : mFi, x, x + .9, 5.2, 7.2, z0, z1, false);
    for (const [z, y, r] of [[6.75, 7.55, .09], [6.45, 7.6, .06], [4.8, 7.6, .05]]) { const g = new THREE.CylinderGeometry(r, r, 104, 6); g.applyMatrix4(nM4(88, y, z, 0, 0, Math.PI / 2)); uvM(g, 1); ajG(mFi, g); }
    for (let x = 40; x < 139; x += 6) { mk; const g = new THREE.SphereGeometry(.12, 8, 6); g.translate(x, 7.7, 5.75); uvM(g, 1); ajG(mBr, g); }
    for (let i = 0; i < (PEU ? 60 : 130); i++) RIS.push([rnd(36.5, 139.5), 7.78, rnd(4.6, 6.9), rnd(.15, .7)]);
    for (let i = 0; i < 10; i++) { const x = rnd(40, 136), g = new THREE.BoxGeometry(rnd(.6, 1.4), .06, rnd(.4, 1)); g.applyMatrix4(nM4(x, 5.25, rnd(4.9, 6.6), rnd(-.2, .2), rnd(0, 3), rnd(-.2, .2))); uvM(g, 1); ajG(mRi, g); }
    // l'escalier de service, du couloir à la salle à manger
    salle(108, 111, 7.8, 8.2, 4.5, 7, { sol: [[108, 111, 4.5, 7]], haut: [[108, 111, 4.5, 7]] }); VID.push([108, 111, 5.2, 10.8, 4.5, 7]);
    for (const z of [4.7, 6.8]) barre(mFi, V3(108.2, 5.2, z), V3(110.8, 8.2, z), .06, .06, 5); for (let k = 0; k < 9; k++) boite(mFi, 108.2 + k * .29, 108.5 + k * .29, 5.2 + k * .33, 5.28 + k * .33, 4.75, 6.75, false);
    // la salle à manger des premières classes : colonnes, vitraux, pieds de tables, le lustre tombé
    salle(82, 112, 8.2, 10.8, -11, 11, { haut: [[87, 92, -3.2, 3.2]], sol: [[108, 111, 4.5, 7]] });
    for (let x = 83.5; x < 111; x += 3) for (const s of [1, -1]) { const g = new THREE.PlaneGeometry(1.25, 2.25); g.applyMatrix4(nM4(x, 9.5, s * 10.97, 0, s > 0 ? Math.PI : 0, 0)); ajG(mVit, g); }
    for (const x of [85, 94.5, 99, 103.5, 107]) for (const z of [-8, -4.4, 4.4, 8]) { if (x > 106 && z > 4 && z < 8) continue; barre(mFi, V3(x, 8.2, z), V3(x, 10.8, z), .22, .2, 10); barre(mRi, V3(x, 10.4, z), V3(x, 10.8, z), .22, .42, 10); for (let k = 0; k < 3; k++) RIS.push([x + rnd(-.3, .3), 10.4, z + rnd(-.3, .3), rnd(.3, 1.2)]); colLigne(V3(x, 8.6, z), V3(x, 10.4, z), .25); }
    for (let i = 0; i < 18; i++) { const x = 84 + (i % 6) * 4.2 + rnd(-.4, .4), z = [-6.2, 0, 6.2][(i / 6) | 0] + rnd(-.5, .5); if (x > 86 && x < 93 && Math.abs(z) < 3.4) continue; if (x > 107 && z > 4) continue; barre(mFi, V3(x, 8.2, z), V3(x, 8.95, z), .22, .07, 8); barre(mFi, V3(x, 8.95, z), V3(x, 9.0, z), .32, .32, 10); COL.push([x - .35, x + .35, 8.2, 9, z - .35, z + .35]); TBL.push([x, z]); }
    /* (10.409) la vaisselle, restée sur les tables ou tombée dans la vase : assiettes, tasses, saucières, carafes, bouteilles, couverts ; des chaises de fer renversées */
    { const VA = new THREE.Group(), mPorc = new THREE.MeshStandardMaterial({ color: 0x8e8674, roughness: .7 }), mVe = new THREE.MeshStandardMaterial({ color: 0x3a5a40, roughness: .25, metalness: .2 }), mAr = new THREE.MeshStandardMaterial({ color: 0x8a8a80, roughness: .45, metalness: .7 }); M1912.add(mPorc).add(mVe).add(mAr);
      const assiette = (x, y, z, rx = 0, rz = 0) => mk(new THREE.CylinderGeometry(.12, .085, .018, 16), mPorc, x, y + .009, z, rx, rnd(0, 6), rz, VA);
      const tasse = (x, y, z, cou) => { const t2 = new THREE.Group(); t2.position.set(x, y, z); t2.rotation.set(cou ? 1.5 : 0, rnd(0, 6), 0); VA.add(t2); mk(new THREE.CylinderGeometry(.045, .035, .06, 12, 1, true), mPorc, 0, .03, 0, 0, 0, 0, t2); mk(new THREE.TorusGeometry(.022, .006, 4, 10), mPorc, .05, .03, 0, 0, 0, 0, t2); mk(new THREE.CylinderGeometry(.07, .05, .01, 12), mPorc, 0, .005, 0, 0, 0, 0, t2); };
      const bout = (x, y, z, cou) => { const b = new THREE.Group(); b.position.set(x, y, z); b.rotation.set(cou ? Math.PI / 2 : 0, rnd(0, 6), 0); VA.add(b); mk(new THREE.CylinderGeometry(.04, .04, .2, 10), mVe, 0, .1, 0, 0, 0, 0, b); mk(new THREE.CylinderGeometry(.015, .035, .09, 10), mVe, 0, .245, 0, 0, 0, 0, b); };
      const couvert = (x, y, z) => mk(new THREE.BoxGeometry(.012, .005, .2), mAr, x, y + .003, z, 0, rnd(0, 6), 0, VA);
      for (const [x, z] of TBL) { const yT = 9.0; for (let k = 0; k < 4; k++) { if (Math.random() < .3) continue; const a = k / 4 * 6.28 + rnd(-.3, .3); assiette(x + Math.cos(a) * .2, yT, z + Math.sin(a) * .2); if (Math.random() < .5) couvert(x + Math.cos(a) * .27, yT, z + Math.sin(a) * .27); }
        if (Math.random() < .6) tasse(x + rnd(-.1, .1), yT, z + rnd(-.1, .1), Math.random() < .4); if (Math.random() < .5) bout(x + rnd(-.12, .12), yT, z + rnd(-.12, .12), Math.random() < .5);
        for (let k = 0; k < 3; k++) { const a = rnd(0, 6.28), r = rnd(.5, 1.3); assiette(x + Math.cos(a) * r, 8.2 + rnd(-.01, .03), z + Math.sin(a) * r, rnd(-.4, .4), rnd(-.4, .4)); }
        if (Math.random() < .5) tasse(x + rnd(-1, 1), 8.21, z + rnd(-1, 1), true); if (Math.random() < .35) bout(x + rnd(-1, 1), 8.24, z + rnd(-1, 1), true); }
      for (let i = 0; i < (PEU ? 40 : 90); i++) { const x = rnd(82.6, 111.4), z = rnd(-10.6, 10.6); if (x > 86.8 && x < 92.9 && Math.abs(z) < 3.3) continue; const r = Math.random(); if (r < .55) assiette(x, 8.2 + rnd(-.01, .02), z, rnd(-.5, .5), rnd(-.5, .5)); else if (r < .75) tasse(x, 8.21, z, true); else if (r < .9) bout(x, 8.24, z, true); else couvert(x, 8.2, z); }
      for (let i = 0; i < (PEU ? 8 : 16); i++) { const x = rnd(83, 111), z = rnd(-10, 10); if (x > 86.8 && x < 92.9 && Math.abs(z) < 3.3) continue; const ch = new THREE.Group(); ch.position.set(x, 8.2, z); ch.rotation.set(Math.random() < .6 ? Math.PI / 2 : 0, rnd(0, 6.28), 0); if (ch.rotation.x) ch.position.y += .23; VA.add(ch);
        mk(new THREE.BoxGeometry(.42, .04, .4), mFi, 0, .45, 0, 0, 0, 0, ch); mk(new THREE.BoxGeometry(.42, .45, .03), mFi, 0, .7, -.19, 0, 0, 0, ch); for (const [px, pz] of [[-.18, -.17], [.18, -.17], [-.18, .17], [.18, .17]]) mk(new THREE.CylinderGeometry(.016, .016, .45, 5), mFi, px, .225, pz, 0, 0, 0, ch); }
      // dans le couloir et la cale : des malles, des valises, des caisses éventrées, un chariot de service
      for (let i = 0; i < (PEU ? 10 : 22); i++) { const inC = Math.random() < .45, x = inC ? rnd(13, 35) : rnd(37, 138), z = inC ? rnd(-4.4, 4.4) : rnd(4.8, 6.7), y = 5.2, w = rnd(.4, .9), h = rnd(.2, .45), d = rnd(.3, .55); const m = new THREE.Group(); m.position.set(x, y, z); m.rotation.set(rnd(-.15, .15), rnd(0, 6.28), rnd(-.15, .15)); VA.add(m);
        mk(new THREE.BoxGeometry(w, h, d), Math.random() < .5 ? mFi : mRi, 0, h / 2, 0, 0, 0, 0, m); for (const sx of [-.3, .3]) mk(new THREE.BoxGeometry(.03, h + .01, d + .01), mBr, sx * w, h / 2, 0, 0, 0, 0, m); if (Math.random() < .4) assiette(x + rnd(-.6, .6), 5.2, z + rnd(-.4, .4), rnd(-.4, .4), rnd(-.4, .4)); }
      cuire(VA); G.remove(VA); }
    { const LU = new THREE.Group(); LU.position.set(100.5, 8.3, -1.6); LU.rotation.set(.5, .4, .3); G.add(LU); mk(new THREE.TorusGeometry(.6, .06, 6, 20), mBr, 0, 0, 0, Math.PI / 2, 0, 0, LU); for (let k = 0; k < 8; k++) { const a = k / 8 * 6.28; mk(new THREE.SphereGeometry(.07, 6, 5), mPorc, Math.cos(a) * .6, -.05, Math.sin(a) * .6, 0, 0, 0, LU); } cuire(LU); G.remove(LU); }
    for (let i = 0; i < (PEU ? 50 : 110); i++) RIS.push([rnd(82.5, 111.5), 10.78, rnd(-10.8, 10.8), Math.random() < .25 ? rnd(1, 2.1) : rnd(.15, .8)]);
    for (let x = 82.8; x < 111.5; x += 3) for (const s of [1, -1]) boite(mFi, x - .2, x + .2, 8.2, 10.8, s * 10.75, s * 11, false);   // (les pilastres entre les vitraux)
    // la vase entrée par les brèches : des dunes molles sur les sols
    const mVa = mS.clone(); mVa.color.setHex(0x9a9080); M1912.add(mVa); const dune = (x, y, z, rx, ry, rz) => { const g = new THREE.SphereGeometry(1, 14, 7, 0, Math.PI * 2, 0, Math.PI / 2); g.scale(rx, ry, rz); g.translate(x, y - .02, z); uvM(g, 3); ajG(mVa, g); };
    for (let i = 0; i < 14; i++) dune(rnd(83, 111), 8.2, rnd(-10, 10), rnd(1.2, 3.5), rnd(.15, .5), rnd(1, 3));
    for (let i = 0; i < 22; i++) dune(rnd(37, 139), 5.2, rnd(4.8, 6.7), rnd(.8, 2.4), rnd(.08, .25), rnd(.5, 1.2)); for (let i = 0; i < 8; i++) dune(rnd(13, 35), 5.2, rnd(-4, 4), rnd(1.5, 3.5), rnd(.2, .6), rnd(1.2, 3));
    for (let i = 0; i < (PEU ? 30 : 70); i++) RIS.push([rnd(12.5, 36), 13.68, rnd(-4.8, 4.8), Math.random() < .3 ? rnd(1.2, 2.6) : rnd(.3, 1)]);
    // la rampe du grand escalier : fer forgé, volutes, médaillons dorés, autour du puits au pont A et au pont D
    const mOr = new THREE.MeshStandardMaterial({ color: 0xc8a048, metalness: .9, roughness: .35 }), BAL = new THREE.Group(); G.add(BAL);
    const rampe = (a, b, y) => { const d = b.clone().sub(a), l = d.length(), n = Math.max(1, Math.round(l / .9)), dir = d.clone().normalize(), ry = Math.atan2(dir.x, dir.z) + Math.PI / 2;
      for (let k = 0; k < n; k++) { if (Math.random() < .18) continue; const p = a.clone().addScaledVector(dir, (k + .5) * l / n), pn = new THREE.Group(); pn.position.set(p.x, y, p.z); pn.rotation.y = ry; BAL.add(pn);
        mk(new THREE.BoxGeometry(.82, .04, .04), mFi, 0, .85, 0, 0, 0, 0, pn); mk(new THREE.BoxGeometry(.82, .04, .04), mFi, 0, .08, 0, 0, 0, 0, pn); for (const x of [-.41, .41]) mk(new THREE.BoxGeometry(.04, .8, .04), mFi, x, .46, 0, 0, 0, 0, pn);
        for (const [x, yy, r] of [[-.22, .3, .12], [.22, .3, .12], [-.22, .62, .12], [.22, .62, .12]]) mk(new THREE.TorusGeometry(r, .012, 4, 14), mFi, x, yy, 0, 0, 0, 0, pn);
        mk(new THREE.CylinderGeometry(.09, .09, .02, 14), mOr, 0, .46, 0, Math.PI / 2, 0, 0, pn); mk(new THREE.TorusGeometry(.13, .018, 5, 16), mOr, 0, .46, 0, 0, 0, 0, pn); } };
    for (const s of [1, -1]) { rampe(V3(87.2, 0, s * 3.1), V3(91.8, 0, s * 3.1), 17); rampe(V3(87.2, 0, s * 3.1), V3(91.8, 0, s * 3.1), 11.05); } rampe(V3(91.9, 0, -3.1), V3(91.9, 0, 3.1), 17); rampe(V3(91.9, 0, -3.1), V3(91.9, 0, 3.1), 11.05);
    // le bas du grand escalier, au pont D : deux volées de marches qui s'ouvrent, et le palier où se tenait la statue au flambeau
    /* (10.409) le grand escalier monte vraiment : une large volée du pont D au palier du pont C, puis deux volées en retour, de part et d'autre du puits, jusqu'au pont A (le robot passe à côté) */
    const vol = (xa, ya, xb, yb, z0, z1, plein) => { const n = Math.round((yb - ya) / .175), dx = (xb - xa) / n, dy = (yb - ya) / n;
      for (let k = 0; k < n; k++) { const x0 = xa + dx * k, x1 = x0 + dx, y1 = ya + dy * (k + 1); boite(mPi, x0, x1, plein ? ya : y1 - .32, y1, z0, z1, true); }
      const L2 = Math.hypot(xb - xa, yb - ya), ang = Math.atan2(yb - ya, xb - xa);   // les rampes : main courante dorée, balustres de fer
      for (const z of [z0 + .05, z1 - .05]) { const mx = (xa + xb) / 2, my = (ya + yb) / 2 + .9; mk(new THREE.BoxGeometry(L2, .05, .06), mOr, mx, my, z, 0, 0, ang, BAL); mk(new THREE.BoxGeometry(L2, .03, .03), mFi, mx, my - .78, z, 0, 0, ang, BAL);
        for (let u = .06; u < 1; u += .09) { const bx = xa + (xb - xa) * u, by = ya + (yb - ya) * u; mk(new THREE.CylinderGeometry(.014, .014, .82, 5), mFi, bx, by + .45, z, 0, 0, 0, BAL); if (Math.random() < .3) mk(new THREE.TorusGeometry(.07, .01, 4, 12), mFi, bx, by + .5, z, 0, Math.PI / 2, 0, BAL); } } };
    vol(92.7, 8.2, 88.45, 11.02, -1.6, 1.6, true); boite(mPi, 87.05, 88.45, 10.7, 11.02, -3.15, 3.15, true);   // la grande volée et le palier du pont C
    vol(88.45, 11.02, 91.15, 14.0, 1.7, 3.15, false); boite(mPi, 91.15, 91.95, 13.68, 14.0, -3.15, 3.15, true);   // à droite, jusqu'au palier du pont B
    vol(91.15, 14.0, 88.45, 17.0, -3.15, -1.7, false); boite(mPi, 87.05, 88.45, 16.68, 17.0, -3.15, 3.15, true);   // à gauche, jusqu'au pont A
    for (const z of [-1.62, 1.62]) { mk(new THREE.CylinderGeometry(.07, .09, 1.1, 10), mOr, 92.6, 8.75, z, 0, 0, 0, BAL); mk(new THREE.SphereGeometry(.12, 10, 8), mOr, 92.6, 9.38, z, 0, 0, 0, BAL); }   // les pilastres du bas
    cuire(BAL); G.remove(BAL); }
  // ---------- les rusticles du plat-bord (de longues coulées de rouille pendues au bord de la coque)
  for (let x = .5; x < XB; x += .24) for (const s of [1, -1]) if (Math.random() < (x < 40 ? .85 : .65)) { const y = yBord(x) - .03; RIS.push([x, y, s * (demi(x, y) + .04), Math.random() < .12 ? rnd(1.2, 2.6) : rnd(.25, 1.1)]); }
  for (let y = 1; y < 15; y += .4) if (Math.random() < .7) RIS.push([-.1, y, rnd(-.1, .1), rnd(.2, .9)]);
  // ---------- le champ de débris : les chaudières, des tôles, des poutres, une grue renversée, du charbon, de la vaisselle
  { for (const [x, z, ry, y] of [[158, 9, .3, 1.5], [168, -7, 1.4, 1.7], [178, 15, 2.2, 1.2]]) { const g = new THREE.CylinderGeometry(2.4, 2.4, 5.6, 28, 1, true); const m4 = nM4(x, y, z, 0, ry, Math.PI / 2); g.applyMatrix4(m4); uvM(g, 3); ajG(mR, g);
      for (const k of [-1, 1]) { const g2 = new THREE.CircleGeometry(2.4, 28); g2.applyMatrix4(new THREE.Matrix4().multiplyMatrices(m4, nM4(0, k * 2.8, 0, -k * Math.PI / 2, 0, 0))); ajG(mChd, g2); }
      const d = V3(Math.cos(ry), 0, -Math.sin(ry)); colLigne(V3(x, y, z).addScaledVector(d, -2), V3(x, y, z).addScaledVector(d, 2), 2.2); for (let i = 0; i < 16; i++) { const u = rnd(-2.6, 2.6); RIS.push([x + d.x * u, y + 2.35, z + d.z * u + rnd(-.8, .8), rnd(.1, .4)]); } }
    for (let i = 0; i < (PEU ? 12 : 20); i++) { const g = new THREE.BoxGeometry(rnd(2, 6), .12, rnd(1.5, 3.5)), x = rnd(145, 198), z = rnd(-30, 30); g.applyMatrix4(nM4(x, sol(x, z) + rnd(.1, .7), z, rnd(-.5, .5), rnd(0, 3.1), rnd(-.5, .5))); uvM(g, 2); ajG(Math.random() < .5 ? mC : mR, g); }
    for (let i = 0; i < 12; i++) { const x = rnd(144, 196), z = rnd(-28, 28), a = V3(x, sol(x, z) + .2, z), b = a.clone().add(V3(rnd(-6, 6), rnd(.3, 2.5), rnd(-6, 6))); barre(mFer, a, b, .18, .14, 5); }
    { const GG = new THREE.Group(); GG.position.set(186, sol(186, -14) + .5, -14); GG.rotation.set(0, .7, 1.45); G.add(GG); mk(new THREE.CylinderGeometry(.32, .4, 2.1, 12), mFer, 0, 1.05, 0, 0, 0, 0, GG); mk(new THREE.BoxGeometry(1.1, .9, .9), mR, 0, 2.4, 0, 0, 0, 0, GG); mk(new THREE.BoxGeometry(.22, .26, 5.2), mFer, 0, 3.3, 2.3, -.42, 0, 0, GG); cuire(GG); G.remove(GG); }
    const n1 = PEU ? 120 : 260, IC = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(.22, 0), new THREE.MeshStandardMaterial({ color: 0x141210, roughness: .7, metalness: .1 }), n1), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
    for (let i = 0; i < n1; i++) { const cx = [158, 168, 178][i % 3], cz = [9, -7, 15][i % 3], x = cx + rnd(-6, 6), z = cz + rnd(-6, 6), s = rnd(.5, 1.6); m4.compose(V3(x, sol(x, z) + .05, z), q.setFromEuler(e.set(rnd(0, 3), rnd(0, 3), rnd(0, 3))), V3(s, s * .7, s)); IC.setMatrixAt(i, m4); } G.add(IC);
    const n2 = 44, IV = new THREE.InstancedMesh(new THREE.CylinderGeometry(.13, .09, .03, 16), mPorc, n2); for (let i = 0; i < n2; i++) { const x = rnd(146, 172), z = rnd(-16, 16); m4.compose(V3(x, sol(x, z) + .03, z), q.setFromEuler(e.set(rnd(-.4, .4), rnd(0, 3), rnd(-.4, .4))), V3(1, 1, 1)); IV.setMatrixAt(i, m4); } G.add(IV); }
  // ---------- tout assembler
  const fusionUV = (list) => { let n = 0; const L2 = list.map(g => { const q = g.index ? g.toNonIndexed() : g; if (!q.attributes.normal) q.computeVertexNormals(); n += q.attributes.position.count; return q; }); const P = new Float32Array(n * 3), N = new Float32Array(n * 3), U = new Float32Array(n * 2); let o = 0;
    for (const q of L2) { P.set(q.attributes.position.array, o * 3); N.set(q.attributes.normal.array, o * 3); if (q.attributes.uv) U.set(q.attributes.uv.array, o * 2); o += q.attributes.position.count; }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(P, 3)); g.setAttribute("normal", new THREE.BufferAttribute(N, 3)); g.setAttribute("uv", new THREE.BufferAttribute(U, 2)); g.computeBoundingSphere(); return g; };
  for (const [m, L2] of GEO) G.add(new THREE.Mesh(fusionUV(L2), m));
  { const g = new THREE.PlaneGeometry(760, 520, 190, 130); g.rotateX(-Math.PI / 2); g.translate(85, 0, 0); const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { p.setY(i, sol(p.getX(i), p.getZ(i))); uv.setXY(i, p.getX(i) / 8, p.getZ(i) / 8); } g.computeVertexNormals(); G.add(new THREE.Mesh(g, mS)); }
  // les rusticles : de petits cônes pendants, de la rouille vivante
  /* (10.411) les rusticles, d'après les photos : des grappes de coulées de rouille poreuses, une boule bosselée accrochée au fer, une longue coulée tordue
     qui s'affine en pointe, et des coulées plus petites qui s'en détachent ; brun sombre en haut, orange ocre au milieu, jaune pâle au bout */
  { const NMAX = PEU ? 900 : 2000, L2 = RIS.length > NMAX ? RIS.sort(() => Math.random() - .5).slice(0, NMAX) : RIS;
    const tx = document.createElement("canvas"); tx.width = tx.height = 128; { const c2 = tx.getContext("2d"); c2.fillStyle = "#f2ebe0"; c2.fillRect(0, 0, 128, 128); for (let i = 0; i < 2600; i++) { const x = Math.random() * 128, y = Math.random() * 128, r = Math.random() * 1.1 + .3, l = Math.random(); c2.fillStyle = l < .6 ? "rgba(70,30,10," + (.12 + Math.random() * .25) + ")" : "rgba(255,240,210," + (.15 + Math.random() * .3) + ")"; c2.beginPath(); c2.ellipse(x, y, r, r * (1 + Math.random() * 1.8), 0, 0, 6.29); c2.fill(); } }
    const tR2 = new THREE.CanvasTexture(tx); tR2.wrapS = tR2.wrapT = THREE.RepeatWrapping; tR2.colorSpace = THREE.SRGBColorSpace;
    const C1 = new THREE.Color(0x6a2c10), C2 = new THREE.Color(0xd8701e), C3 = new THREE.Color(0xf4b860), Ct = new THREE.Color();
    const coul = (v) => v < .45 ? Ct.copy(C1).lerp(C2, v / .45) : Ct.copy(C2).lerp(C3, (v - .45) / .55);
    // une coulée : un tube le long d'une courbe, au rayon bosselé, qui s'affine
    const coulee = (P, Pos, Nor, Col, UV, Idx, x0, y0, z0, L, R0, v0, seg = 12, rad = 7) => { const base = Pos.length / 3, dx = rnd(-.12, .12), dz = rnd(-.12, .12), ph = rnd(0, 6);
      for (let i = 0; i <= seg; i++) { const u = i / seg, cx = x0 + dx * u * u * L + Math.sin(u * 5 + ph) * .012 * L, cz = z0 + dz * u * u * L + Math.cos(u * 4 + ph) * .012 * L, cy = y0 - u * L, rr = R0 * Math.pow(1 - u, 1.35) * (1 + .28 * Math.sin(u * 17 + ph) * (1 - u)) + .002;
        for (let k = 0; k <= rad; k++) { const a = k / rad * Math.PI * 2, b = 1 + .18 * Math.sin(a * 3 + u * 9 + ph); Pos.push(cx + Math.cos(a) * rr * b, cy, cz + Math.sin(a) * rr * b); Nor.push(Math.cos(a), .25, Math.sin(a)); coul(v0 + (1 - v0) * u); Col.push(Ct.r, Ct.g, Ct.b); UV.push(k / rad, (y0 - cy) * 3); } }
      for (let i = 0; i < seg; i++) for (let k = 0; k < rad; k++) { const a = base + i * (rad + 1) + k, b = a + rad + 1; Idx.push(a, b, a + 1, a + 1, b, b + 1); } };
    const VAR = []; for (let vI = 0; vI < 6; vI++) { const Pos = [], Nor = [], Col = [], UV = [], Idx = [];
      // la boule bosselée, accrochée en haut
      { const bg = new THREE.IcosahedronGeometry(.06, 2), p = bg.attributes.position, base = Pos.length / 3; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), n = 1 + .25 * Math.sin(x * 90 + vI) * Math.cos(z * 80 + y * 60), sy = y > 0 ? .6 : 1.3; Pos.push(x * n, y * n * sy - .03, z * n); const l = Math.hypot(x, y, z) || 1; Nor.push(x / l, y / l, z / l); coul(.08 + Math.max(0, -y) * 2.5); Col.push(Ct.r, Ct.g, Ct.b); UV.push(x * 4 + .5, z * 4 + .5); }
        const ix = bg.index ? bg.index.array : [...Array(p.count).keys()]; for (const j of ix) Idx.push(base + j); }
      coulee(null, Pos, Nor, Col, UV, Idx, rnd(-.02, .02), -.05, rnd(-.02, .02), .95, .06, .2, 16, 10);
      const nS = 2 + (vI % 3); for (let j = 0; j < nS; j++) { const h = rnd(.05, .4), a = rnd(0, 6.28), d = .05 + h * .04; coulee(null, Pos, Nor, Col, UV, Idx, Math.cos(a) * d, -.04 - h * .5, Math.sin(a) * d, rnd(.25, .6) * (1 - h * .6), rnd(.03, .05), .3, 8, 6); }
      const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(Pos, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(Col, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(UV, 2)); g.setIndex(Idx); g.computeVertexNormals(); VAR.push(g); }
    const mRu = new THREE.MeshStandardMaterial({ vertexColors: true, map: tR2, bumpMap: tR2, bumpScale: 1.5, roughness: .95, metalness: 0 }); M1912.add(mRu);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), C = new THREE.Color(), PAR = VAR.map(() => []); L2.forEach((r) => PAR[Math.floor(Math.random() * VAR.length)].push(r));
    VAR.forEach((g, vI) => { const L3 = PAR[vI]; if (!L3.length) return; const IR = new THREE.InstancedMesh(g, mRu, L3.length);
      L3.forEach(([x, y, z, l], i) => { const r = 1.6 + Math.random() * 2.2 * Math.min(1, l + .3), l2 = l * 1.35; m4.compose(V3(x, y + .03, z), q.setFromEuler(e.set(rnd(-.1, .1), rnd(0, 6.28), rnd(-.1, .1))), V3(r, l2, r)); IR.setMatrixAt(i, m4); IR.setColorAt(i, C.setHSL(rnd(.0, .03), rnd(.0, .25), rnd(.82, 1))); });
      IR.instanceColor.needsUpdate = true; G.add(IR); }); }
  /* (10.412) LE FLASH : le salon des premières classes tel qu'il était en avril 1912, d'après les photographies — boiseries de chêne miel sculptées
     façon Louis XV, pilastres, fauteuils bergères et fauteuils à oreilles en velours damassé vert, tables d'acajou au dessus vert, tapis brun à motifs,
     plafond crème à caissons dorés, renfoncement ovale et lustres de cristal, fenêtres lumineuses à vitraux ovales, miroirs ovales, appliques dorées,
     bibliothèque vitrée et pendule dorée. Caché ; on l'allume le temps d'un souvenir. Tout est fusionné par matière (une poignée de maillages). */
  const H1912 = []; G.traverse(m => { if ((m.isMesh || m.isInstancedMesh) && M1912.has(m.material)) H1912.push(m); });
  const S19 = new THREE.Group(); S19.visible = false; G.add(S19); const S12 = new THREE.Group(), SPR = new THREE.Group(), SPT = new THREE.Group(), SPQ = new THREE.Group(); S12.visible = SPR.visible = SPT.visible = SPQ.visible = false; G.add(S12); G.add(SPR); G.add(SPT); G.add(SPQ);
  { const tex = (w, h, f, rx, ry) => { const t = new THREE.CanvasTexture(toile(w, h, f)); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 4; return t; };
    const GM = new Map(), Mt = new THREE.Matrix4(), Qt = new THREE.Quaternion(), Et = new THREE.Euler();
    const ad = (m, g, x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1, par = null) => { g.applyMatrix4(Mt.compose(V3(x, y, z), Qt.setFromEuler(Et.set(rx, ry, rz)), V3(sx, sy, sz))); if (par) g.applyMatrix4(par); if (!GM.has(m)) GM.set(m, []); GM.get(m).push(g); };
    const bx = (m, w, h, d, x, y, z, ry = 0, par = null) => ad(m, new THREE.BoxGeometry(w, h, d), x, y, z, 0, ry, 0, 1, 1, 1, par);
    // --- les toiles peintes
    const grain = (c, x0, y0, w, h, base, n) => { c.fillStyle = base; c.fillRect(x0, y0, w, h); for (let i = 0; i < n; i++) { const x = x0 + Math.random() * w; c.strokeStyle = Math.random() < .5 ? "rgba(90,50,15,.18)" : "rgba(235,190,120,.14)"; c.lineWidth = .6 + Math.random() * 1.4; c.beginPath(); c.moveTo(x, y0); c.bezierCurveTo(x + rnd(-3, 3), y0 + h * .3, x + rnd(-3, 3), y0 + h * .7, x + rnd(-2, 2), y0 + h); c.stroke(); } };
    const moul = (c, f) => { c.strokeStyle = "#6a3e14"; c.lineWidth = 3; c.save(); c.translate(1.5, 1.5); f(); c.stroke(); c.restore(); c.strokeStyle = "#f0c27a"; c.lineWidth = 2; f(); c.stroke(); };
    const volute = (c, x, y, s, sens) => { c.beginPath(); for (let a = 0; a < 9; a += .25) { const r = s * (1 - a / 10); c.lineTo(x + sens * Math.cos(a) * r, y + Math.sin(a) * r); } };
    // un pan de boiserie (3 m de large × 2,52 m) : pilastre sculpté à gauche, frise, grand panneau à cartouche chantourné, cimaise, soubassement ; ou une fenêtre lumineuse à vitrail ovale
    const pan = (fen, em) => (c, w, h) => { const X0 = 34, Y1 = 22, YC = 178, YB = 196;
      if (em) { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); }
      else { grain(c, 0, 0, w, h, "#b07a3c", 120); const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "rgba(255,220,150,.12)"); g.addColorStop(1, "rgba(60,30,5,.18)"); c.fillStyle = g; c.fillRect(0, 0, w, h);
        // le pilastre : plus clair, une gorge, une guirlande de feuilles sculptées, un chapiteau
        grain(c, 0, 0, X0, h, "#c48c48", 20); c.fillStyle = "rgba(70,35,8,.35)"; c.fillRect(X0 - 3, 0, 3, h); c.fillStyle = "rgba(255,225,160,.35)"; c.fillRect(0, 0, 2, h);
        c.fillStyle = "rgba(90,50,15,.35)"; c.fillRect(10, 30, 14, 150); for (let y = 36; y < 176; y += 11) { c.fillStyle = "#d8a45c"; c.beginPath(); c.ellipse(17, y, 5, 6, (y / 11 % 2 ? .5 : -.5), 0, 6.3); c.fill(); c.fillStyle = "#7a4818"; c.beginPath(); c.ellipse(18, y + 2, 2, 3, 0, 0, 6.3); c.fill(); }
        c.fillStyle = "#c89a48"; c.fillRect(2, 22, X0 - 6, 8); volute(c, 8, 26, 5, 1); c.strokeStyle = "#5a3410"; c.lineWidth = 1.5; c.stroke(); volute(c, X0 - 9, 26, 5, -1); c.stroke();
        // la frise du haut (oves) et la corniche
        c.fillStyle = "#8a5420"; c.fillRect(0, 0, w, 10); c.fillStyle = "#c08a44"; c.fillRect(0, 10, w, Y1 - 10); for (let x = 2; x < w; x += 9) { c.fillStyle = "#7a4818"; c.beginPath(); c.ellipse(x + 4, 16, 3, 4, 0, 0, 6.3); c.fill(); c.fillStyle = "#e4b46a"; c.beginPath(); c.ellipse(x + 3.4, 15, 1.5, 2.2, 0, 0, 6.3); c.fill(); }
        // la cimaise et le soubassement
        c.fillStyle = "#7a4818"; c.fillRect(X0, YC, w - X0, 5); c.fillStyle = "#e0ae64"; c.fillRect(X0, YC, w - X0, 2); c.fillStyle = "#6a3c12"; c.fillRect(0, h - 8, w, 8);
        moul(c, () => { c.beginPath(); c.rect(X0 + 12, YB, w - X0 - 24, h - YB - 16); }); }
      const cx = (X0 + w) / 2;
      if (fen) { // la fenêtre : grande baie cintrée à petits carreaux, un vitrail ovale en haut ; la lumière du jour derrière
        const fx0 = cx - 46, fx1 = cx + 46, fy0 = 52, fy1 = 172, arc = () => { c.beginPath(); c.moveTo(fx0, fy1); c.lineTo(fx0, fy0); c.quadraticCurveTo(cx, fy0 - 34, fx1, fy0); c.lineTo(fx1, fy1); c.closePath(); };
        const g = c.createLinearGradient(0, 20, 0, fy1); g.addColorStop(0, "#fffaf0"); g.addColorStop(.6, "#fdf0d0"); g.addColorStop(1, "#f2dca8"); c.fillStyle = g; arc(); c.fill();
        c.save(); arc(); c.clip(); c.strokeStyle = em ? "#2a1a08" : "#8a6a3a"; c.lineWidth = 1.5; for (let x = fx0 + 15; x < fx1; x += 15.3) { c.beginPath(); c.moveTo(x, 20); c.lineTo(x, fy1); c.stroke(); } for (let y = 82; y < fy1; y += 18) { c.beginPath(); c.moveTo(fx0, y); c.lineTo(fx1, y); c.stroke(); }
        c.fillStyle = em ? "#ffe9b0" : "#f8e2a8"; c.beginPath(); c.ellipse(cx, 52, 28, 19, 0, 0, 6.3); c.fill(); c.strokeStyle = em ? "#2a1a08" : "#6a4a20"; c.lineWidth = 2.5; c.stroke();
        for (let k = 0; k < 8; k++) { const a = k / 8 * 6.28; c.fillStyle = ["#d89a3a", "#8fb070", "#e0a8a0", "#f0d070"][k % 4]; c.beginPath(); c.moveTo(cx, 52); c.ellipse(cx, 52, 24, 15, 0, a, a + .7); c.closePath(); c.fill(); }
        c.fillStyle = "#fff4d0"; c.beginPath(); c.ellipse(cx, 52, 8, 6, 0, 0, 6.3); c.fill(); c.restore();
        if (!em) { c.strokeStyle = "#6a3c12"; c.lineWidth = 7; arc(); c.stroke(); c.strokeStyle = "#e8b870"; c.lineWidth = 2; arc(); c.stroke(); } }
      else if (!em) { // le grand panneau à cartouche chantourné, avec ses rocailles d'angle
        const px0 = X0 + 14, px1 = w - 14, py0 = 36, py1 = YC - 12;
        moul(c, () => { c.beginPath(); c.moveTo(px0, py1); c.lineTo(px0, py0 + 12); c.quadraticCurveTo(px0, py0, px0 + 14, py0); c.lineTo(cx - 30, py0); c.bezierCurveTo(cx - 18, py0, cx - 12, py0 - 14, cx, py0 - 14); c.bezierCurveTo(cx + 12, py0 - 14, cx + 18, py0, cx + 30, py0); c.lineTo(px1 - 14, py0); c.quadraticCurveTo(px1, py0, px1, py0 + 12); c.lineTo(px1, py1); c.closePath(); });
        moul(c, () => { c.beginPath(); c.rect(px0 + 12, py0 + 14, px1 - px0 - 24, py1 - py0 - 26); });
        c.strokeStyle = "#e8b468"; c.lineWidth = 2; for (const [x, y, s] of [[px0 + 6, py0 + 6, 1], [px1 - 6, py0 + 6, -1]]) { volute(c, x, y, 7, s); c.stroke(); }
        c.fillStyle = "#d8a458"; c.beginPath(); c.ellipse(cx, py0 - 4, 9, 6, 0, 0, 6.3); c.fill(); c.strokeStyle = "#6a3c12"; c.lineWidth = 1.5; c.stroke(); for (const s of [1, -1]) { volute(c, cx + s * 16, py0 - 4, 6, s); c.stroke(); } } };
    const tPanF = tex(256, 256, pan(true, false), 1, 1), tPanFe = tex(256, 256, pan(true, true), 1, 1), tPanP = tex(256, 256, pan(false, false), 1, 1);
    tPanF.repeat.set(29.76 / 3, 1); tPanFe.repeat.copy(tPanF.repeat); tPanF.offset.x = tPanFe.offset.x = .04; tPanP.repeat.set(21.76 / 2.72, 1);
    // le tapis brun à motifs (treillis ocre, rosaces, fleurons)
    const tTapis = tex(256, 256, (c, w, h) => { c.fillStyle = "#4a2a18"; c.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(${Math.random() < .5 ? "30,14,6" : "110,70,40"},.18)`; c.fillRect(Math.random() * w, Math.random() * h, 2, 2); }
        c.strokeStyle = "#8a5a2c"; c.lineWidth = 3; for (let k = -4; k < 8; k++) { c.beginPath(); c.moveTo(k * 64, 0); c.lineTo(k * 64 + 256, 256); c.stroke(); c.beginPath(); c.moveTo(k * 64 + 256, 0); c.lineTo(k * 64, 256); c.stroke(); }
        for (let y = 0; y <= h; y += 64) for (let x = 0; x <= w; x += 64) { c.fillStyle = "#a07038"; c.beginPath(); c.arc(x, y, 9, 0, 6.3); c.fill(); c.fillStyle = "#3e4a28"; c.beginPath(); c.arc(x, y, 5, 0, 6.3); c.fill();
          const mx = x + 32, my = y + 32; c.fillStyle = "#6e2a18"; for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2; c.beginPath(); c.ellipse(mx + Math.cos(a) * 7, my + Math.sin(a) * 7, 6, 3, a, 0, 6.3); c.fill(); } c.fillStyle = "#c08a48"; c.beginPath(); c.arc(mx, my, 3, 0, 6.3); c.fill(); } }, 24, 18);
    // le plafond crème à caissons dorés, une rosace dans chacun
    const tPlaf = tex(256, 256, (c, w, h) => { c.fillStyle = "#efe4c8"; c.fillRect(0, 0, w, h); c.fillStyle = "#e2d4b0"; c.fillRect(0, 0, w, 22); c.fillRect(0, 0, 22, h);
        for (const [o, col, lw] of [[22, "#a8802c", 4], [26, "#e8c470", 2], [44, "#b8902e", 3], [48, "#f0d080", 1.5]]) { c.strokeStyle = col; c.lineWidth = lw; c.strokeRect(o, o, w - 2 * o + 22, h - 2 * o + 22); }
        const cx = 139, cy = 139; for (let k = 0; k < 12; k++) { const a = k / 12 * 6.28; c.fillStyle = k % 2 ? "#c89a3a" : "#e8c068"; c.beginPath(); c.ellipse(cx + Math.cos(a) * 16, cy + Math.sin(a) * 16, 11, 5, a, 0, 6.3); c.fill(); }
        c.fillStyle = "#f4d890"; c.beginPath(); c.arc(cx, cy, 8, 0, 6.3); c.fill(); c.strokeStyle = "#a8802c"; c.lineWidth = 1.5; c.beginPath(); c.arc(cx, cy, 30, 0, 6.3); c.stroke();
        for (let x = 30; x < w; x += 14) { c.fillStyle = "#c8a048"; c.beginPath(); c.arc(x, 11, 3, 0, 6.3); c.fill(); c.beginPath(); c.arc(11, x, 3, 0, 6.3); c.fill(); } }, 15, 11);
    // le velours damassé vert
    const tVel = tex(128, 128, (c, w, h) => { c.fillStyle = "#2f5226"; c.fillRect(0, 0, w, h); const g = c.createRadialGradient(64, 64, 10, 64, 64, 90); g.addColorStop(0, "rgba(120,170,90,.25)"); g.addColorStop(1, "rgba(0,0,0,.2)"); c.fillStyle = g; c.fillRect(0, 0, w, h);
        c.fillStyle = "#44703a"; for (const s of [1, -1]) { c.beginPath(); c.moveTo(64, 14); c.bezierCurveTo(64 + s * 40, 30, 64 + s * 20, 60, 64 + s * 34, 78); c.bezierCurveTo(64 + s * 44, 92, 64 + s * 14, 110, 64, 116); c.closePath(); c.fill(); }
        c.fillStyle = "#2f5226"; c.beginPath(); c.ellipse(64, 66, 9, 26, 0, 0, 6.3); c.fill(); c.fillStyle = "#3c6432"; for (const [x, y] of [[0, 0], [128, 0], [0, 128], [128, 128]]) { c.beginPath(); c.arc(x, y, 18, 0, 6.3); c.fill(); }
        for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(${Math.random() < .5 ? "0,0,0" : "150,200,120"},.07)`; c.fillRect(Math.random() * w, Math.random() * h, 1, 3); } }, 2, 2);
    // les dos des livres derrière les vitres
    const tLiv = tex(128, 64, (c, w, h) => { c.fillStyle = "#1a0c06"; c.fillRect(0, 0, w, h); for (const y0 of [0, 32]) { let x = 2; while (x < w - 2) { const bw = 3 + Math.random() * 5, bh = 20 + Math.random() * 9; c.fillStyle = ["#5a1a14", "#2a3a22", "#6a4a20", "#3a2a40", "#7a5a30", "#20304a"][(Math.random() * 6) | 0]; c.fillRect(x, y0 + 31 - bh, bw, bh); c.fillStyle = "rgba(220,180,90,.6)"; c.fillRect(x, y0 + 34 - bh, bw, 1); x += bw + .6; } } }, 3, 2);
    // la pendule
    const tCad = tex(64, 64, (c) => { c.fillStyle = "#f4ecd8"; c.beginPath(); c.arc(32, 32, 30, 0, 6.3); c.fill(); c.strokeStyle = "#2a1a08"; c.lineWidth = 1.5; for (let k = 0; k < 12; k++) { const a = k / 12 * 6.28; c.beginPath(); c.moveTo(32 + Math.cos(a) * 24, 32 + Math.sin(a) * 24); c.lineTo(32 + Math.cos(a) * 28, 32 + Math.sin(a) * 28); c.stroke(); } c.lineWidth = 2.5; c.beginPath(); c.moveTo(32, 32); c.lineTo(32, 14); c.moveTo(32, 32); c.lineTo(45, 38); c.stroke(); }, 1, 1);
    // --- les matières
    const S = (o) => new THREE.MeshStandardMaterial({ roughness: .7, ...o });
    const mT = S({ map: tTapis, roughness: .95 }), mPF = S({ map: tPanF, color: 0xd0c0a8, roughness: .55, emissive: 0xffffff, emissiveMap: tPanFe, emissiveIntensity: .85 }), mPP = S({ map: tPanP, color: 0xd0c0a8, roughness: .55, emissive: 0x1a1006, emissiveMap: tPanP });
    const mPl = S({ map: tPlaf, color: 0xd8ceb8, roughness: .8, emissive: 0x16120a, emissiveMap: tPlaf, side: THREE.DoubleSide }), mChe = S({ color: 0xa8743a, roughness: .5 }), mDo = S({ color: 0xc89a40, metalness: .85, roughness: .32, emissive: 0x2a1a04 });
    const mVel = S({ map: tVel, roughness: .92, color: 0xd8e8d0 }), mAc = S({ color: 0x4e1c10, roughness: .38 }), mDes = S({ color: 0x35532a, roughness: .9 }), mCr = S({ color: 0xece2c6, roughness: .8, emissive: 0x1a160e });
    const mMir = S({ color: 0x9aa8ac, metalness: .6, roughness: .12, emissive: 0x2a3034 }), mCri = S({ color: 0xfff6e0, roughness: .05, metalness: .3, emissive: 0xffe6b0, emissiveIntensity: .9 }), mLu = new THREE.MeshBasicMaterial({ color: 0xfff0c8 });
    const mVit = S({ color: 0xc8dce0, roughness: .05, transparent: true, opacity: .25, depthWrite: false }), mLiv = S({ map: tLiv, roughness: .8 }), mCad = S({ map: tCad, roughness: .5 }), mRec = S({ color: 0xf8efd8, roughness: .9, emissive: 0x3a3426 });
    // --- la salle : le tapis, les boiseries, le plafond, la corniche, la cimaise
    const tapis = (x0, x1, z0, z1) => { const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, (x0 + u.getX(i) * (x1 - x0) - 82.12) / 29.76, (-(z0 + (1 - u.getY(i)) * (z1 - z0)) + 10.88) / 21.76); ad(mT, g, (x0 + x1) / 2, 8.245, (z0 + z1) / 2, -Math.PI / 2); };
    tapis(82.12, 108, -10.88, 10.88); tapis(108, 111.88, -10.88, 4.5); tapis(108, 111.88, 7, 10.88); tapis(111, 111.88, 4.5, 7);   /* (le jour de l'escalier de service, et sa balustrade d'acajou) */
    for (const [a, b, c2, d] of [[108, 111, 4.45, 4.55], [108, 111, 6.95, 7.05], [107.95, 108.05, 4.5, 7]]) { const L3 = Math.max(b - a, d - c2), lx = b - a > d - c2; bx(mAc, b - a, .07, d - c2, (a + b) / 2, 9.15, (c2 + d) / 2); bx(mDo, lx ? L3 : .06, .02, lx ? .06 : L3, (a + b) / 2, 8.3, (c2 + d) / 2);
      for (let u = .1; u < L3; u += .22) bx(mAc, .035, .85, .035, lx ? a + u : (a + b) / 2, 8.67, lx ? (c2 + d) / 2 : c2 + u); }
    for (const sz of [1, -1]) ad(mPF, new THREE.PlaneGeometry(29.76, 2.52), 97, 9.5, sz * 10.73, 0, sz > 0 ? Math.PI : 0);
    for (const sx of [1, -1]) ad(mPP, new THREE.PlaneGeometry(21.76, 2.52), sx > 0 ? 111.86 : 82.14, 9.5, 0, 0, sx > 0 ? -Math.PI / 2 : Math.PI / 2);
    for (const [x0, x1, z0, z1] of [[82, 87, -11, 11], [92, 112, -11, 11], [87, 92, -11, -3.2], [87, 92, 3.2, 11]]) { const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, (x0 + u.getX(i) * (x1 - x0) - 82) / 30, (z0 + u.getY(i) * (z1 - z0) + 11) / 22); ad(mPl, g, (x0 + x1) / 2, 10.76, (z0 + z1) / 2, Math.PI / 2); }
    for (const s of [1, -1]) { bx(mChe, 29.76, .16, .14, 97, 10.68, s * 10.67); bx(mDo, 29.76, .03, .15, 97, 10.58, s * 10.66); bx(mChe, 29.76, .05, .05, 97, 8.24 + 1.03, s * 10.71); bx(mChe, 29.76, .12, .04, 97, 8.3, s * 10.71);
      bx(mChe, .14, .16, 21.76, s > 0 ? 111.8 : 82.2, 10.68, 0); bx(mDo, .15, .03, 21.76, s > 0 ? 111.79 : 82.21, 10.58, 0); bx(mChe, .05, .05, 21.76, s > 0 ? 111.84 : 82.16, 9.27, 0); bx(mChe, .04, .12, 21.76, s > 0 ? 111.84 : 82.16, 8.3, 0); }
    // les pilastres en relief et leurs chapiteaux dorés, entre les fenêtres ; une applique dorée à deux tulipes sur chacun
    for (const s of [1, -1]) for (let x = 85; x < 111; x += 3) { const z = s * 10.67; bx(mChe, .26, 2.3, .08, x, 9.39, z); bx(mDo, .32, .1, .11, x, 10.46, z); bx(mDo, .3, .04, .1, x, 8.42, z);
      bx(mDo, .03, .18, .2, x, 9.72, z - s * .1); ad(mDo, new THREE.TorusGeometry(.12, .012, 6, 14, Math.PI), x, 9.72, z - s * .2, 0, 0, Math.PI);
      for (const d of [-.12, .12]) { ad(mDo, new THREE.CylinderGeometry(.012, .012, .1, 6), x + d, 9.77, z - s * .2); ad(mLu, new THREE.CylinderGeometry(.06, .025, .1, 10, 1, true), x + d, 9.87, z - s * .2); } }
    // les poutres du plafond (caissons en relief), crème bordé d'or
    for (let x = 84.5; x < 111; x += 3) { if (x > 86 && x < 93) { for (const s of [1, -1]) { bx(mCr, .2, .1, 7.6, x, 10.7, s * 7.1); for (const e of [-.1, .1]) bx(mDo, .02, .02, 7.6, x + e, 10.645, s * 7.1); } continue; } bx(mCr, .2, .1, 21.6, x, 10.7, 0); for (const e of [-.1, .1]) bx(mDo, .02, .02, 21.6, x + e, 10.645, 0); }
    for (const z of [-7.5, -3.6, 3.6, 7.5]) for (const [a, b] of [[82.2, 87], [92, 111.8]]) { bx(mCr, b - a, .1, .2, (a + b) / 2, 10.7, z); for (const e of [-.1, .1]) bx(mDo, b - a, .02, .02, (a + b) / 2, 10.645, z + e); }
    // le renfoncement ovale au-dessus du milieu du salon, et ses moulures dorées
    { const x = 101.5; ad(mRec, new THREE.CircleGeometry(1, 40), x, 10.74, 0, Math.PI / 2, 0, 0, 3.1, 2.1, 1); for (const [r, t] of [[1, .045], [.94, .02], [1.08, .03]]) ad(mDo, new THREE.TorusGeometry(r, t, 6, 48), x, 10.7, 0, Math.PI / 2, 0, 0, 3.1, 2.1, 1);
      for (let k = 0; k < 16; k++) { const a = k / 16 * 6.28; ad(mDo, new THREE.SphereGeometry(.05, 6, 4), x + Math.cos(a) * 3.35, 10.7, Math.sin(a) * 2.27); } }
    // les lustres de cristal : couronne dorée, pampilles en cascade, une goutte au bout
    const lustre = (x, z, R, H, y = 10.62) => { ad(mDo, new THREE.CylinderGeometry(.015, .015, .14, 6), x, y + .05, z); ad(mDo, new THREE.TorusGeometry(R, .02, 6, 24), x, y - .05, z, Math.PI / 2); ad(mDo, new THREE.TorusGeometry(R * .6, .015, 6, 18), x, y - H * .55, z, Math.PI / 2);
      for (let t = 0; t < 4; t++) { const r = R * (1 - t * .22), yy = y - .08 - t * H * .2, n = Math.round(10 + r * 26); for (let k = 0; k < n; k++) { const a = k / n * 6.28 + t * .3; ad(mCri, new THREE.OctahedronGeometry(.032, 0), x + Math.cos(a) * r, yy, z + Math.sin(a) * r, 0, 0, 0, 1, 1.8, 1); } }
      for (let k = 0; k < 8; k++) { const a = k / 8 * 6.28; ad(mLu, new THREE.SphereGeometry(.04, 8, 6), x + Math.cos(a) * R * .8, y - .02, z + Math.sin(a) * R * .8); } ad(mCri, new THREE.OctahedronGeometry(.07, 0), x, y - H, z, 0, 0, 0, 1, 2, 1); };
    lustre(101.5, 0, .55, .62); for (const [x, z] of [[84.6, -6.5], [84.6, 6.5], [96.5, -6.5], [96.5, 6.5], [106.5, -6.5], [106.5, 6.5]]) lustre(x, z, .3, .4);
    // les colonnes de la salle, habillées de chêne cannelé à chapiteau doré
    for (const x of [85, 94.5, 99, 103.5, 107]) for (const z of [-8, -4.4, 4.4, 8]) { if (x > 106 && z > 4 && z < 8) continue; bx(mChe, .5, 2.2, .5, x, 9.42, z); bx(mChe, .6, .2, .6, x, 8.34, z); bx(mDo, .58, .08, .58, x, 8.48, z); bx(mDo, .62, .14, .62, x, 10.44, z); bx(mChe, .66, .16, .66, x, 10.6, z);
      for (const [dx, dz] of [[.252, 0], [-.252, 0], [0, .252], [0, -.252]]) for (const o of [-.12, 0, .12]) bx(mAc, dz ? .035 : .012, 1.9, dx ? .035 : .012, x + dx + (dz ? o : 0), 9.45, z + dz + (dx ? o : 0)); }
    // les miroirs ovales, dans leur cadre doré, aux deux bouts du salon
    for (const sx of [1, -1]) for (const z of [-7.6, -2.6, 2.6, 7.6]) { const x = sx > 0 ? 111.83 : 82.17, ry = sx > 0 ? -Math.PI / 2 : Math.PI / 2; if (sx > 0 && Math.abs(z) < 3) continue; ad(mMir, new THREE.CircleGeometry(.5, 32), x - sx * .01, 9.55, z, 0, ry, 0, .62, 1, 1); ad(mDo, new THREE.TorusGeometry(.5, .04, 6, 32), x - sx * .02, 9.55, z, 0, ry, 0, .62, 1, 1); ad(mDo, new THREE.SphereGeometry(.07, 8, 6), x - sx * .03, 10.1, z, 0, 0, 0, 1.4, 1, .6); }
    // la bibliothèque vitrée en acajou, et la pendule dorée dessus
    { const x = 111.6, z = 0; bx(mAc, .44, 1.9, 2.8, x, 9.2, z); bx(mAc, .5, .08, 2.9, x, 10.18, z); ad(mLiv, new THREE.PlaneGeometry(2.5, 1.55), x - .2, 9.3, z, 0, -Math.PI / 2); ad(mVit, new THREE.PlaneGeometry(2.6, 1.6), x - .25, 9.3, z, 0, -Math.PI / 2);
      for (const dz of [-1.3, -.43, .43, 1.3]) bx(mAc, .04, 1.62, .05, x - .25, 9.3, z + dz); for (const y of [8.5, 9.3, 10.1]) bx(mAc, .04, .05, 2.62, x - .25, y, z); bx(mDo, .05, .03, 2.7, x - .26, 8.55, z);
      bx(mDo, .22, .32, .36, x, 10.38, z); ad(mDo, new THREE.SphereGeometry(.09, 10, 6, 0, 6.3, 0, Math.PI / 2), x, 10.54, z); ad(mCad, new THREE.CircleGeometry(.11, 20), x - .115, 10.39, z, 0, -Math.PI / 2); }
    // les tables d'acajou au dessus vert, et autour, les bergères et les fauteuils à oreilles en velours damassé
    const TAB0 = [96.6, -6.2], TBL2 = [TAB0, ...TBL.filter(([x, z]) => Math.hypot(x - TAB0[0], z - TAB0[1]) > 2.2)];   /* (la table des trois dîneurs fantômes, à sa vraie place) */
    TBL2.forEach(([x, z], i) => { const carre = i % 3 === 1;
      ad(mAc, new THREE.CylinderGeometry(.08, .1, .66, 10), x, 8.6, z); for (let k = 0; k < 3; k++) { const a = k / 3 * 6.28; bx(mAc, .34, .05, .07, x + Math.cos(a) * .17, 8.28, z + Math.sin(a) * .17, -a); }
      if (carre) { bx(mAc, 1.0, .06, 1.0, x, 9.0, z); bx(mDes, .88, .012, .88, x, 9.036, z); bx(mDo, 1.02, .015, 1.02, x, 8.965, z); }
      else { ad(mAc, new THREE.CylinderGeometry(.52, .5, .06, 28), x, 9.0, z); ad(mDes, new THREE.CylinderGeometry(.45, .45, .012, 28), x, 9.036, z); ad(mDo, new THREE.TorusGeometry(.515, .008, 4, 28), x, 8.985, z, Math.PI / 2); }
      ad(mVit, new THREE.CylinderGeometry(.025, .02, .12, 8), x + .2, 9.1, z + .1); ad(mDo, new THREE.CylinderGeometry(.06, .04, .02, 10), x - .15, 9.05, z - .12);
      const n = i ? 3 + (i % 2) : 3; for (let k = 0; k < n; k++) { const a = i ? k / n * 6.28 + (i * .7) % 1 : Math.PI / 2 - (k / 3 * Math.PI * 2 + .4), R = i ? 1.0 : 1.05, cx = x + Math.cos(a) * R, cz = z + Math.sin(a) * R, ry = Math.atan2(x - cx, z - cz), oreil = (i + k) % 4 === 0;
        const P = new THREE.Matrix4().compose(V3(cx, 8.24, cz), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)), V3(1, 1, 1));
        for (const [lx, lz] of [[-.25, .22], [.25, .22], [-.25, -.22], [.25, -.22]]) ad(mAc, new THREE.CylinderGeometry(.025, .018, .3, 6), lx, .15, lz, lz > 0 ? .18 : -.12, 0, lx > 0 ? -.1 : .1, 1, 1, 1, P);
        bx(mAc, .64, .09, .58, 0, .33, 0, 0, P); bx(mDo, .66, .015, .6, 0, .29, 0, 0, P); bx(mVel, .58, .13, .54, 0, .43, .02, 0, P);
        if (oreil) { bx(mVel, .62, .78, .14, 0, .82, -.26, 0, P); ad(mVel, new THREE.CylinderGeometry(.31, .31, .14, 16, 1, false, 0, Math.PI), 0, 1.21, -.26, Math.PI / 2, 0, Math.PI / 2, 1, 1, 1, P);
          for (const s of [1, -1]) { bx(mVel, .1, .42, .3, s * .31, .98, -.12, s * -.25, P); bx(mVel, .1, .2, .5, s * .3, .56, -.02, 0, P); ad(mAc, new THREE.CylinderGeometry(.05, .05, .5, 8), s * .3, .67, 0, Math.PI / 2, 0, 0, 1, 1, 1, P); } }
        else { ad(mVel, new THREE.CylinderGeometry(.33, .31, .46, 18, 1, true, Math.PI * .6, Math.PI * .8), 0, .72, .04, 0, Math.PI, 0, 1, 1, 1, P); ad(mAc, new THREE.TorusGeometry(.33, .022, 5, 18, Math.PI * .8), 0, .95, .04, Math.PI / 2, 0, Math.PI * 1.1 + Math.PI, 1, 1, 1, P);
          for (const s of [1, -1]) { bx(mVel, .08, .16, .44, s * .29, .56, 0, 0, P); ad(mAc, new THREE.CylinderGeometry(.04, .04, .46, 8), s * .29, .65, .01, Math.PI / 2, 0, 0, 1, 1, 1, P); ad(mDo, new THREE.SphereGeometry(.04, 8, 6), s * .29, .66, .24, 0, 0, 0, 1, 1, 1, P); } } } });
    for (const [m, L] of GM) { const o = new THREE.Mesh(fusionUV(L), m); o.frustumCulled = false; S19.add(o); }
    /* (10.412) LE GRAND ESCALIER DE 1912, d'après les photographies : volées de chêne, rampes de fer forgé noir à volutes et médaillons dorés,
       le chérubin de bronze doré au flambeau sur le pilastre du bas, les murs de chêne à panneaux, l'horloge sculptée sous son arc au palier,
       la grande verrière en dôme blanc à ferronnerie noire et son lustre de cristal, le sol de carreaux crème à frise noire */
    GM.clear();
    { const mChe2 = S({ color: 0x9c6a34, roughness: .45 }), tPE = tPanP.clone(); tPE.needsUpdate = true; tPE.repeat.set(2.4, 3); const tPZ = tPanP.clone(); tPZ.needsUpdate = true; tPZ.repeat.set(1.9, 3);
      const mPE = S({ map: tPE, color: 0xd6c4a8, roughness: .55, emissive: 0x2a1a0a, emissiveMap: tPE }), mPZ = S({ map: tPZ, color: 0xd6c4a8, roughness: .55, emissive: 0x2a1a0a, emissiveMap: tPZ });
      const tFer = tex(128, 128, (c, w, h) => { c.clearRect(0, 0, w, h); c.strokeStyle = "#141210"; c.lineWidth = 5; c.strokeRect(2, 2, w - 4, h - 4); c.lineWidth = 4;
          for (const [x, y, s] of [[32, 40, 1], [96, 40, -1], [32, 92, 1], [96, 92, -1]]) { c.beginPath(); for (let a = 0; a < 10; a += .2) { const r = 22 * (1 - a / 11); c.lineTo(x + s * Math.cos(a) * r, y + Math.sin(a) * r); } c.stroke(); }
          c.beginPath(); c.moveTo(64, 4); c.lineTo(64, 124); c.stroke(); c.fillStyle = "#d8a840"; c.beginPath(); c.arc(64, 64, 14, 0, 6.3); c.fill(); c.strokeStyle = "#7a5a18"; c.lineWidth = 2; c.stroke(); c.fillStyle = "#f4d278"; c.beginPath(); c.arc(61, 61, 5, 0, 6.3); c.fill();
          c.fillStyle = "#d8a840"; for (const [x, y] of [[20, 20], [108, 20], [20, 108], [108, 108]]) { c.beginPath(); c.arc(x, y, 5, 0, 6.3); c.fill(); } }, 1, 1);
      const mFer2 = S({ map: tFer, alphaTest: .4, transparent: false, side: THREE.DoubleSide, roughness: .5, metalness: .4 });
      const tCar = tex(128, 128, (c, w, h) => { c.fillStyle = "#e8dcc0"; c.fillRect(0, 0, w, h); c.strokeStyle = "#b8a888"; c.lineWidth = 1; for (let k = 0; k <= 128; k += 32) { c.beginPath(); c.moveTo(k, 0); c.lineTo(k, h); c.stroke(); c.beginPath(); c.moveTo(0, k); c.lineTo(w, k); c.stroke(); }
          c.fillStyle = "#1a1612"; for (let y = 0; y < h; y += 32) for (let x = 0; x < w; x += 32) { c.beginPath(); c.moveTo(x + 16, y + 10); c.lineTo(x + 22, y + 16); c.lineTo(x + 16, y + 22); c.lineTo(x + 10, y + 16); c.fill(); } }, 1, 1);
      const mCar = S({ map: tCar, roughness: .35, emissive: 0x1a160e, emissiveMap: tCar }), tCarR = tCar.clone(); tCarR.needsUpdate = true; tCarR.repeat.set(4, 4);
      const tDome = tex(256, 128, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#ffffff"); g.addColorStop(1, "#f2ead6"); c.fillStyle = g; c.fillRect(0, 0, w, h); c.strokeStyle = "#1c1a18"; c.lineWidth = 3;
          for (let x = 0; x <= w; x += 16) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } for (let y = 12; y < h; y += 20) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); } c.lineWidth = 1.5; for (let x = 8; x < w; x += 16) for (let y = 22; y < h; y += 20) { c.beginPath(); c.arc(x, y, 4, 0, 6.3); c.stroke(); } }, 1, 1);
      const mDome = new THREE.MeshBasicMaterial({ map: tDome, side: THREE.DoubleSide, color: 0xfff8ec, transparent: true }); S12.userData.mDome = mDome;   /* (10.417) vue d'en haut : la verrière laisse voir le puits de l'escalier */
      // les murs de chêne du puits, en trois étages (ponts C, B, A)
      ad(mPE, new THREE.PlaneGeometry(6.4, 9), 87.02, 15.52, 0, 0, Math.PI / 2); ad(mPE, new THREE.PlaneGeometry(6.4, 9), 91.98, 15.52, 0, 0, -Math.PI / 2);
      for (const s of [1, -1]) ad(mPZ, new THREE.PlaneGeometry(5, 9), 89.5, 15.52, s * 3.18, 0, s > 0 ? Math.PI : 0);
      for (const y of [14.02, 17.02, 20.02]) { for (const s of [1, -1]) { bx(mChe2, 5, .14, .12, 89.5, y - .08, s * 3.12); bx(mDo, 5, .025, .13, 89.5, y - .17, s * 3.11); } bx(mChe2, .12, .14, 6.4, 87.08, y - .08, 0); bx(mChe2, .12, .14, 6.4, 91.92, y - .08, 0); }
      // l'horloge sculptée, sous son arc, au palier du pont C (et sa sœur au pont A)
      for (const y0 of [11.02, 17.02]) { const x = 87.1; bx(mChe2, .08, 2.4, 2.3, x, y0 + 1.3, 0); ad(mDo, new THREE.TorusGeometry(1.05, .05, 6, 28, Math.PI), x + .05, y0 + 1.7, 0, 0, Math.PI / 2, 0); ad(mDo, new THREE.TorusGeometry(.9, .025, 6, 28, Math.PI), x + .05, y0 + 1.7, 0, 0, Math.PI / 2, 0);
        ad(mCad, new THREE.CircleGeometry(.28, 28), x + .07, y0 + 1.75, 0, 0, Math.PI / 2); ad(mDo, new THREE.TorusGeometry(.3, .04, 6, 28), x + .07, y0 + 1.75, 0, 0, Math.PI / 2);
        for (const s of [1, -1]) { ad(mDo, new THREE.CylinderGeometry(.09, .13, .55, 10), x + .12, y0 + 1.45, s * .62, 0, 0, s * .5); ad(mDo, new THREE.SphereGeometry(.08, 10, 8), x + .12, y0 + 1.82, s * .5); ad(mDo, new THREE.BoxGeometry(.06, .05, .5), x + .14, y0 + 1.65, s * .4, s * .7, 0, 0); }
        bx(mDo, .1, .06, 2.0, x + .06, y0 + .95, 0); bx(mChe2, .12, .1, 2.4, x + .02, y0 + 2.55, 0); }
      // les marches de chêne, par-dessus celles de l'épave ; les paliers de carreaux crème
      const vol2 = (xa, ya, xb, yb, z0, z1, plein) => { const n = Math.round((yb - ya) / .175), dx = (xb - xa) / n, dy = (yb - ya) / n;
        for (let k = 0; k < n; k++) { const x0 = xa + dx * k, x1 = x0 + dx, y1 = ya + dy * (k + 1), y0 = plein ? ya : y1 - .32; bx(mChe2, Math.abs(x1 - x0) + .012, y1 - y0 + .012, z1 - z0 + .02, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); bx(mChe, Math.abs(x1 - x0) + .03, .025, z1 - z0 + .03, (x0 + x1) / 2 + (dx > 0 ? .01 : -.01), y1 + .005, (z0 + z1) / 2); }
        const L2 = Math.hypot(xb - xa, yb - ya), ang = Math.atan2(yb - ya, xb - xa), mx = (xa + xb) / 2, my = (ya + yb) / 2;
        for (const z of [z0 + .05, z1 - .05]) { ad(mChe2, new THREE.BoxGeometry(L2, .07, .09), mx, my + .92, z, 0, 0, ang);
          const g = new THREE.PlaneGeometry(L2, .8), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setX(i, u.getX(i) * L2 / .8); g.applyMatrix4(new THREE.Matrix4().makeRotationZ(ang)); ad(mFer2, g, mx, my + .48, z); } };
      vol2(92.7, 8.2, 88.45, 11.02, -1.6, 1.6, true); vol2(88.45, 11.02, 91.15, 14.0, 1.7, 3.15, false); vol2(91.15, 14.0, 88.45, 17.0, -3.15, -1.7, false);
      for (const [x0, x1, y] of [[87.05, 88.45, 11.02], [91.15, 91.95, 14.0], [87.05, 88.45, 17.0]]) { bx(mChe2, x1 - x0 + .02, .33, 6.32, (x0 + x1) / 2, y - .16, 0); ad(mCar, new THREE.PlaneGeometry(x1 - x0, 6.3), (x0 + x1) / 2, y + .006, 0, -Math.PI / 2); }
      { const g = new THREE.PlaneGeometry(6.8, 6.4), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * 6.8 / 1.2, u.getY(i) * 6.4 / 1.2); ad(mCar, g, 90.4, 8.252, 0, -Math.PI / 2); for (const s of [1, -1]) bx(mAc, 6.8, .006, .16, 90.4, 8.254, s * 3.1); bx(mAc, .16, .006, 6.4, 93.72, 8.254, 0); }
      // les rampes autour du puits, aux ponts C et A : main courante de chêne, fer forgé à médaillons
      const rampe2 = (xa, za, xb, zb, y) => { const L2 = Math.hypot(xb - xa, zb - za), ry = -Math.atan2(zb - za, xb - xa), mx = (xa + xb) / 2, mz = (za + zb) / 2; ad(mChe2, new THREE.BoxGeometry(L2, .07, .1), mx, y + .92, mz, 0, ry, 0); const g = new THREE.PlaneGeometry(L2, .82), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setX(i, u.getX(i) * L2 / .82); ad(mFer2, g, mx, y + .47, mz, 0, ry, 0); };
      for (const y of [11.05, 17.02]) { for (const s of [1, -1]) rampe2(88.5, s * 1.65, 91.9, s * 1.65, y); rampe2(91.9, -1.65, 91.9, 1.65, y); }
      // les pilastres du bas, le chérubin de bronze doré qui lève son flambeau
      for (const z of [-1.62, 1.62]) { bx(mChe2, .26, 1.0, .26, 92.62, 8.7, z); bx(mDo, .32, .06, .32, 92.62, 9.23, z); bx(mChe2, .3, .1, .3, 92.62, 8.25, z);
        const x = 92.62, y = 9.26; ad(mDo, new THREE.CylinderGeometry(.06, .08, .06, 10), x, y + .03, z); ad(mDo, new THREE.CapsuleGeometry(.065, .14, 4, 10), x, y + .2, z); ad(mDo, new THREE.SphereGeometry(.06, 12, 10), x, y + .39, z);
        for (const s of [1, -1]) { ad(mDo, new THREE.CapsuleGeometry(.025, .12, 3, 6), x, y + .13, z + s * .04, 0, 0, s * .15); ad(mDo, new THREE.BoxGeometry(.02, .16, .1), x - .05, y + .28, z + s * .09, s * .5, 0, .3); }
        ad(mDo, new THREE.CapsuleGeometry(.02, .16, 3, 6), x, y + .38, z - .08, -.35, 0, 0); ad(mDo, new THREE.CylinderGeometry(.018, .012, .16, 6), x, y + .53, z - .12); ad(mDo, new THREE.CylinderGeometry(.04, .02, .05, 8), x, y + .62, z - .12); ad(mLu, new THREE.SphereGeometry(.045, 10, 8), x, y + .67, z - .12); }
      // la verrière en dôme et son lustre de cristal
      ad(mDome, new THREE.SphereGeometry(1, 32, 10, 0, Math.PI * 2, 0, Math.PI / 2), 89.5, 20.3, 0, 0, 0, 0, 2.45, 1.1, 3.15); ad(mDo, new THREE.TorusGeometry(1, .03, 6, 40), 89.5, 20.3, 0, Math.PI / 2, 0, 0, 2.48, 3.18, 1); bx(mChe2, 5, .3, .2, 89.5, 20.15, 3.2); bx(mChe2, 5, .3, .2, 89.5, 20.15, -3.2); bx(mChe2, .2, .3, 6.4, 87, 20.15, 0); bx(mChe2, .2, .3, 6.4, 92, 20.15, 0);
      lustre(89.5, 0, .5, .7, 20.9);
      for (const [m, L] of GM) { const o = new THREE.Mesh(fusionUV(L), m); o.frustumCulled = false; S12.add(o); } }
    /* (10.412) LE PONT PROMENADE DE 1912, d'après les photographies : plancher de teck, chaises longues repliées le long de la paroi, paroi blanche
       à fenêtres cintrées et portes à hublot, plafond à poutres et gros tuyaux blancs, poteaux, bastingage plein côté mer, et la lumière du jour */
    GM.clear();
    { const tTeck = tex(256, 64, (c, w, h) => { c.fillStyle = "#b8865a"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 8) { c.fillStyle = `rgb(${170 + rnd(-14, 14)},${124 + rnd(-12, 12)},${80 + rnd(-10, 10)})`; c.fillRect(0, y, w, 7); c.fillStyle = "#3a2410"; c.fillRect(0, y + 7, w, 1); const j = (y * 37) % w; c.fillRect(j, y, 1, 7); }
          for (let i = 0; i < 300; i++) { c.fillStyle = "rgba(90,50,20,.12)"; c.fillRect(Math.random() * w, Math.random() * h, 6 + Math.random() * 20, 1); } }, 1, 1);
      const mTeck = S({ map: tTeck, roughness: .7, emissive: 0x1a1208, emissiveMap: tTeck });
      const tParoi = tex(256, 160, (c, w, h) => { c.fillStyle = "#f2efe6"; c.fillRect(0, 0, w, h); c.fillStyle = "#e2ddd0"; c.fillRect(0, h - 10, w, 10); c.fillStyle = "#ddd8ca"; for (let x = 0; x < w; x += 26) c.fillRect(x, 0, 2, h);
          const dx0 = 1.4 / 5 * w, dx1 = 2.8 / 5 * w, dy = h - (19.3 - 17) / 3 * h; c.fillStyle = "#b8865a"; c.fillRect(dx0, dy, dx1 - dx0, h - dy - 2); c.strokeStyle = "#7a5430"; c.lineWidth = 2; c.strokeRect(dx0 + 4, dy + 4, dx1 - dx0 - 8, h - dy - 12); c.fillStyle = "#e8eef0"; c.beginPath(); c.arc((dx0 + dx1) / 2, dy + 22, 9, 0, 6.3); c.fill(); c.strokeStyle = "#c8a048"; c.lineWidth = 3; c.stroke();
          const fx0 = 3.4 / 5 * w, fx1 = 4.5 / 5 * w, fy0 = h - (19.2 - 17) / 3 * h, fy1 = h - (17.9 - 17) / 3 * h; c.fillStyle = "#cfe2ec"; c.beginPath(); c.moveTo(fx0, fy1); c.lineTo(fx0, fy0 + 10); c.quadraticCurveTo((fx0 + fx1) / 2, fy0 - 8, fx1, fy0 + 10); c.lineTo(fx1, fy1); c.fill(); c.strokeStyle = "#ffffff"; c.lineWidth = 4; c.stroke(); c.strokeStyle = "#9ab0bc"; c.lineWidth = 1.5; c.beginPath(); c.moveTo((fx0 + fx1) / 2, fy0); c.lineTo((fx0 + fx1) / 2, fy1); c.moveTo(fx0, (fy0 + fy1) / 2 + 4); c.lineTo(fx1, (fy0 + fy1) / 2 + 4); c.stroke(); }, 1, 1);
      tParoi.repeat.set(71.8 / 5, 1); tParoi.offset.x = (60.4 - 62) / 5;
      const mParoi = S({ map: tParoi, roughness: .6, emissive: 0x2a2a26, emissiveMap: tParoi, side: THREE.DoubleSide }), mBlanc = S({ color: 0xf0ede4, roughness: .55, emissive: 0x24221e }), mTk = S({ color: 0x9a6a3c, roughness: .6 });
      const tMer = tex(64, 128, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#b8d4e4"); g.addColorStop(.52, "#e4eef0"); g.addColorStop(.54, "#6a8ea4"); g.addColorStop(1, "#3e6a86"); c.fillStyle = g; c.fillRect(0, 0, w, h); c.fillStyle = "rgba(255,255,255,.25)"; for (let i = 0; i < 40; i++) c.fillRect(Math.random() * w, 70 + Math.random() * 58, 6, 1); }, 1, 1);
      const mMer = new THREE.MeshBasicMaterial({ map: tMer, fog: false });
      for (const s of [1, -1]) { const zi = s * 9.62, zo = s * 12.97, zm = (zi + zo) / 2, W2 = Math.abs(zo - zi);
        ad(mTeck, (() => { const g = new THREE.PlaneGeometry(71.8, W2), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * 71.8 / 4, u.getY(i) * W2 / 1); return g; })(), 96.3, 17.012, zm, -Math.PI / 2);
        ad(mParoi, new THREE.PlaneGeometry(71.8, 3), 96.3, 18.5, zi, 0, s > 0 ? 0 : Math.PI, 0, s > 0 ? 1 : -1, 1, 1);
        ad(mBlanc, new THREE.PlaneGeometry(71.8, W2), 96.3, 19.97, zm, Math.PI / 2);
        for (let x = 61.2; x < 132; x += 1.6) bx(mBlanc, .1, .16, W2, x, 19.89, zm);
        for (const [r, dz, dy] of [[.11, .3, .2], [.07, .58, .14], [.05, .78, .1]]) ad(mBlanc, new THREE.CylinderGeometry(r, r, 71.6, 12), 96.3, 19.97 - dy - r, zi + s * dz, 0, 0, Math.PI / 2);
        bx(mBlanc, 71.8, 1.1, .16, 96.3, 17.55, zo - s * .07); bx(mTk, 71.8, .07, .26, 96.3, 18.13, zo - s * .1);
        ad(mMer, new THREE.PlaneGeometry(71.8, 3.2), 96.3, 18.5, s * 12.99, 0, s > 0 ? Math.PI : 0, 0);
        for (let x = 61.2; x < 132; x += 3.2) { bx(mBlanc, .2, 3, .2, x + 2.8, 18.5, zo - s * .12); bx(mBlanc, .26, .12, .26, x + 2.8, 19.9, zo - s * .12); ad(mLu, new THREE.SphereGeometry(.08, 10, 8), x + 1.2, 19.72, zm); bx(mBlanc, .03, .1, .03, x + 1.2, 19.83, zm); }
        // les chaises longues, repliées contre la paroi, deux par deux
        for (let x = 63; x < 131; x += 2.5) { if (x > 86.6 && x < 92.4) continue; for (const d of [0, .62]) { const P2 = new THREE.Matrix4().compose(V3(x + d, 17, zi + s * .28), new THREE.Quaternion().setFromEuler(new THREE.Euler(s * .26, 0, 0)), V3(1, 1, 1));
            for (const lx of [-.25, .25]) bx(mTk, .05, 1.35, .05, lx, .66, 0, 0, P2); for (let y = .12; y < 1.3; y += .085) bx(mTk, .5, .05, .018, 0, y, .01, 0, P2); bx(mTk, .56, .05, .05, 0, 1.33, 0, 0, P2); } } }
      for (const [m, L] of GM) { const o = new THREE.Mesh(fusionUV(L), m); o.frustumCulled = false; SPR.add(o); } }
    /* (10.418) LE PONT DES EMBARCATIONS DE 1912, d'après les images : le teck clair, les roufs blancs à fenêtres cintrées, les quatre cheminées chamois
       coiffées de noir et leurs haubans, les canots blancs sous leurs bossoirs, les bancs de bois, les manches à air, le ciel nuageux et la mer */
    GM.clear();
    { const tPl = tex(256, 64, (c, w, h) => { c.fillStyle = "#c8a47c"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 8) { c.fillStyle = `rgb(${200 + rnd(-14, 14)},${166 + rnd(-12, 12)},${126 + rnd(-10, 10)})`; c.fillRect(0, y, w, 7); c.fillStyle = "#7a5e44"; c.fillRect(0, y + 7, w, 1); const j = (y * 41) % w; c.fillRect(j, y, 1, 7); }
          for (let i = 0; i < 260; i++) { c.fillStyle = "rgba(110,80,50,.1)"; c.fillRect(Math.random() * w, Math.random() * h, 6 + Math.random() * 20, 1); } }, 1, 1);
      const mPl = S({ map: tPl, roughness: .75, emissive: 0x3a3024, emissiveMap: tPl });
      const tRouf = tex(256, 128, (c, w, h) => { c.fillStyle = "#f4f2ec"; c.fillRect(0, 0, w, h); c.fillStyle = "#dedbd2"; c.fillRect(0, h - 8, w, 8); c.fillRect(0, 0, w, 5); c.fillStyle = "#e6e3dc"; for (let x = 0; x < w; x += 32) c.fillRect(x, 5, 2, h - 13);
          c.fillStyle = "#ebe9e3"; c.fillRect(20, 30, 46, h - 38); c.strokeStyle = "#b4b0a6"; c.lineWidth = 2; c.strokeRect(20, 30, 46, h - 38); c.fillStyle = "#c8a048"; c.fillRect(58, 76, 4, 4);
          for (const x0 of [112, 176]) { c.fillStyle = "#5a4030"; c.beginPath(); c.moveTo(x0, 102); c.lineTo(x0, 54); c.arc(x0 + 16, 54, 16, Math.PI, 0); c.lineTo(x0 + 32, 102); c.fill(); c.fillStyle = "#8aa6b4"; c.beginPath(); c.moveTo(x0 + 3, 99); c.lineTo(x0 + 3, 54); c.arc(x0 + 16, 54, 13, Math.PI, 0); c.lineTo(x0 + 29, 99); c.fill();
            c.strokeStyle = "#5a4030"; c.lineWidth = 2; c.beginPath(); c.moveTo(x0 + 16, 41); c.lineTo(x0 + 16, 99); for (const y of [62, 76, 90]) { c.moveTo(x0 + 3, y); c.lineTo(x0 + 29, y); } c.stroke(); }
          c.fillStyle = "#c8a048"; c.beginPath(); c.arc(92, 44, 7, 0, 6.3); c.fill(); c.fillStyle = "#9ab8c4"; c.beginPath(); c.arc(92, 44, 5, 0, 6.3); c.fill(); }, 1, 1);
      const tCiel = tex(512, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#7ea6cc"); g.addColorStop(.42, "#c4d6e4"); g.addColorStop(.5, "#eef1f2"); g.addColorStop(.51, "#7a98a8"); g.addColorStop(1, "#4a6a7c"); c.fillStyle = g; c.fillRect(0, 0, w, h);
          for (let i = 0; i < 70; i++) { const x = Math.random() * w, y = 18 + Math.random() * 100, r = 14 + Math.random() * 34; const rg = c.createRadialGradient(x, y, 1, x, y, r); rg.addColorStop(0, "rgba(255,255,255,.85)"); rg.addColorStop(.6, "rgba(240,242,246,.45)"); rg.addColorStop(1, "rgba(230,236,242,0)"); c.fillStyle = rg; c.beginPath(); c.ellipse(x, y, r * 1.8, r * .7, 0, 0, 6.3); c.fill(); } }, 1, 1);
      const mRouf = S({ map: tRouf, roughness: .6, emissive: 0x3a3a36, emissiveMap: tRouf, side: THREE.DoubleSide }), mBl = S({ color: 0xf2f0ea, roughness: .55, emissive: 0x3a3834 }), mBois = S({ color: 0x7a4a2a, roughness: .6, emissive: 0x24160c }),
        mNo = S({ color: 0x1c1c1c, roughness: .6, emissive: 0x0c0c0c }), mCham = S({ color: 0xd8a868, roughness: .6, emissive: 0x4a3620 }), mCab = S({ color: 0x5a5c5e, roughness: .5, emissive: 0x1c1c1e }),
        mCiel = new THREE.MeshBasicMaterial({ map: tCiel, side: THREE.BackSide, fog: false }), mMer2 = new THREE.MeshBasicMaterial({ color: 0x5a7c8c, fog: false });
      const fil = (m, a, b, r) => { const d = b.clone().sub(a), l = d.length(), g = new THREE.CylinderGeometry(r, r, l, 5); g.applyMatrix4(new THREE.Matrix4().compose(a.clone().add(b).multiplyScalar(.5), new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), d.normalize()), V3(1, 1, 1))); if (!GM.has(m)) GM.set(m, []); GM.get(m).push(g); };
      const pU = (L, H, ru) => { const g = new THREE.PlaneGeometry(L, H), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setX(i, u.getX(i) * L / ru); return g; };
      const X0 = 58, X1 = 168, XM = (X0 + X1) / 2, LX = X1 - X0, ZB = 13.35, Y = 20.42, HR = 2.6;
      // le ciel et la mer
      ad(mCiel, new THREE.SphereGeometry(300, 32, 16), XM, Y, 0); ad(mMer2, new THREE.PlaneGeometry(1400, 1400), XM, 2, 0, -Math.PI / 2);
      // le pont de teck, son liston, son bastingage
      ad(mPl, (() => { const g = new THREE.PlaneGeometry(LX, 2 * ZB), u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * LX / 4, u.getY(i) * 2 * ZB); return g; })(), XM, Y, 0, -Math.PI / 2);
      bx(mBl, 3, 3, 2 * ZB, X0 - 1.5, Y + .3, 0);
      for (const s of [1, -1]) { const z = s * (ZB - .05); bx(mBl, LX, .16, .2, XM, Y + .08, z);
        for (let x = X0 + .4; x < X1; x += 1.6) bx(mBl, .07, 1.1, .07, x, Y + .55, z);
        for (const y of [.55, 1.08]) ad(mBl, new THREE.CylinderGeometry(.04, .04, LX, 6), XM, Y + y, z, 0, 0, Math.PI / 2); }
      // les roufs : murs blancs à portes et fenêtres cintrées, toit bordé d'une rambarde
      /* (10.418) à l'avant, les quartiers des officiers : fenêtres carrées à cadre d'acajou, une bande noire, et la barrière « Notice » */
      const tOff = tex(256, 128, (c, w, h) => { c.fillStyle = "#f4f2ec"; c.fillRect(0, 0, w, h); c.fillStyle = "#dedbd2"; c.fillRect(0, h - 8, w, 8); c.fillRect(0, 0, w, 5);
          for (const x0 of [30, 92]) { c.fillStyle = "#7a4424"; c.fillRect(x0, 30, 42, 52); c.beginPath(); c.arc(x0 + 21, 84, 8, 0, Math.PI); c.fill(); c.fillStyle = "#2a3438"; c.fillRect(x0 + 5, 35, 32, 42); c.fillStyle = "rgba(160,190,200,.35)"; c.fillRect(x0 + 7, 37, 12, 38); c.fillStyle = "#7a4424"; c.fillRect(x0 + 5, 55, 32, 3); }
          c.fillStyle = "#2c2a28"; c.fillRect(170, 0, 16, h - 8); c.fillStyle = "#c8a048"; c.beginPath(); c.arc(216, 40, 7, 0, 6.3); c.fill(); c.fillStyle = "#e8e0c0"; c.beginPath(); c.arc(216, 40, 5, 0, 6.3); c.fill(); c.fillStyle = "#1a1a1a"; c.beginPath(); c.arc(230, 104, 7, 0, 6.3); c.fill(); }, 1, 1);
      const mOff = S({ map: tOff, roughness: .6, emissive: 0x3a3a36, emissiveMap: tOff, side: THREE.DoubleSide });
      const tNot = tex(128, 96, (c, w, h) => { c.fillStyle = "#d8b890"; c.fillRect(0, 0, w, h); c.strokeStyle = "#5a3a20"; c.lineWidth = 4; c.strokeRect(3, 3, w - 6, h - 6); c.fillStyle = "#5a2a18"; c.textAlign = "center"; c.font = "italic bold 20px Georgia,serif"; c.fillText("Notice", w / 2, 28); c.font = "bold 13px Georgia,serif"; c.fillText("PASSENGERS ARE", w / 2, 50); c.fillText("NOT ALLOWED", w / 2, 66); c.fillText("FORWARD OF THIS", w / 2, 82); }, 1, 1);
      const mNot = S({ map: tNot, roughness: .7, emissive: 0x3a3028, emissiveMap: tNot });
      for (const s of [1, -1]) { const za = s * 4.75, zb = s * 13.1; bx(mBois, .16, .14, Math.abs(zb - za), 77.2, Y + 1.05, (za + zb) / 2); for (const z of [za + s * .3, (za + zb) / 2, zb - s * .3]) { bx(mBl, .07, 1.05, .07, 77.2, Y + .52, z); } bx(mBl, .05, .05, Math.abs(zb - za), 77.2, Y + .5, (za + zb) / 2);
        ad(mNot, new THREE.PlaneGeometry(.75, .56), 77.3, Y + .7, s * 7.2, 0, Math.PI / 2); ad(mNot, new THREE.PlaneGeometry(.75, .56), 77.1, Y + .7, s * 7.2, 0, -Math.PI / 2); }
      const RF = [[62.8, 75.3], [83, 86.6], [92.6, 124], [131, 146], [155, 163]];
      for (const [a, b] of RF) { const L = b - a, xm = (a + b) / 2, OF = a < 70, WR = OF ? 5.7 : 4.6, HR = OF ? 3.2 : 2.6;
        for (const s of [1, -1]) { ad(OF ? mOff : mRouf, pU(L, HR, OF ? 6.5 : 6), xm, Y + HR / 2, s * WR, 0, s > 0 ? 0 : Math.PI, 0);
          for (let x = a + .2; x < b; x += 1.5) bx(mBl, .05, .9, .05, x, Y + HR + .45, s * (WR - .1)); ad(mBl, new THREE.CylinderGeometry(.035, .035, L, 6), xm, Y + HR + .9, s * (WR - .1), 0, 0, Math.PI / 2); }
        for (const x of [a, b]) ad(OF ? mOff : mBl, OF ? pU(2 * WR, HR, 6.5) : new THREE.PlaneGeometry(2 * WR, HR), x, Y + HR / 2, 0, 0, Math.PI / 2);
        bx(mBl, L + .2, .14, 2 * WR + .2, xm, Y + HR + .07, 0); bx(mBl, L + .3, .2, 2 * WR + .3, xm, Y + .1, 0); }
      const WR = 4.6;
      // la verrière du grand escalier (au-dessus du puits)
      ad(mBl, new THREE.SphereGeometry(1, 24, 8, 0, Math.PI * 2, 0, Math.PI / 2), 89.5, Y + .3, 0, 0, 0, 0, 2.5, 1.1, 3.2); bx(mBl, 5.4, .6, 6.8, 89.5, Y + .3, 0);
      // les quatre cheminées, chamois coiffées de noir, un peu inclinées vers l'arrière, leurs tuyaux et leurs haubans
      const RK = .07;
      for (const fx of [78.5, 102.5, 126.5, 150.5]) { const at = (h) => V3(fx + Math.sin(RK) * h, Y + h, 0);
        { const p = at(8); ad(mCham, new THREE.CylinderGeometry(1, 1, 16, 32), p.x, p.y, 0, 0, 0, -RK, 3.6, 1, 2.9); }
        { const p = at(18.3); ad(mNo, new THREE.CylinderGeometry(1, 1, 4.6, 32), p.x, p.y, 0, 0, 0, -RK, 3.62, 1, 2.92); }
        { const p = at(15.9); ad(mNo, new THREE.CylinderGeometry(1, 1, .25, 32), p.x, p.y, 0, 0, 0, -RK, 3.66, 1, 2.96); }
        for (const dz of [-1.1, 1.1]) fil(mCham, V3(fx + 3.75, Y, dz), V3(fx + 3.75 + Math.sin(RK) * 17, Y + 17, dz * .9), .16);
        for (const s of [1, -1]) for (const d of [-9, -3.5, 3, 8.5]) fil(mCab, at(14.5).add(V3(d * .1, 0, s * 2.6)), V3(fx + d, Y + .7, s * (ZB - .3)), .035); }
      // les canots, blancs, sur leurs cales, sous leurs bossoirs, avec leurs garants
      for (const s of [1, -1]) for (const cx of [64, 73.5, 110, 119.5, 136, 145.5]) { const g = new THREE.BoxGeometry(8.4, 1.2, 2.3, 24, 3, 6), p = g.attributes.position;
        for (let i = 0; i < p.count; i++) { const t = p.getX(i) / 4.2, y = p.getY(i), w = Math.max(.08, 1 - Math.pow(Math.abs(t), 3)), f = .4 + .6 * (y + .6) / 1.2; p.setZ(i, p.getZ(i) * w * f); p.setY(i, y + (y > 0 ? .14 * t * t : 0)); }
        g.computeVertexNormals(); const zc = s * 11.5; ad(mBl, g, cx, Y + 1.45, zc); bx(mBl, 7.4, .08, 1.7, cx, Y + 2.08, zc);
        for (const d of [-2.4, 2.4]) bx(mBois, .3, .85, 1.1, cx + d, Y + .42, zc);
        for (const e of [-4.7, 4.7]) { bx(mBl, .7, .5, .8, cx + e, Y + .25, s * 12.6); fil(mBl, V3(cx + e, Y + .4, s * 12.7), V3(cx + e, Y + 3.6, s * 12.4), .16); fil(mBl, V3(cx + e, Y + 3.6, s * 12.4), V3(cx + e * .93, Y + 3.9, s * 11.4), .13);
          ad(mBl, new THREE.CylinderGeometry(.22, .22, .12, 12), cx + e * .93, Y + 3.7, s * 11.45, Math.PI / 2); fil(mCab, V3(cx + e * .93, Y + 3.7, s * 11.45), V3(cx + e * .86, Y + 2.15, zc), .025); fil(mCab, V3(cx + e * .93, Y + 3.9, s * 11.4), V3(cx + e * .5, Y + 3.95, s * 12.6), .02); } }
      // les bancs de bois (pieds de fonte noire), le long des roufs
      for (const s of [1, -1]) for (const x of [79.5, 96, 99.5, 105, 114, 118, 135, 140, 158]) { const z = s * (WR + .45);
        bx(mBois, 1.9, .06, .45, x, Y + .45, z); for (const dy of [.62, .78, .94]) bx(mBois, 1.9, .1, .03, x, Y + dy, s * (WR + .2)); for (const d of [-.85, .85]) { bx(mNo, .06, .45, .45, x + d, Y + .22, z); bx(mNo, .06, .55, .05, x + d, Y + .78, s * (WR + .2)); } }
      // les manches à air : un fût blanc et sa coiffe tournée vers l'avant
      for (const s of [1, -1]) for (const [x, z] of [[80.5, 6.2], [97.5, 6.3], [122, 5.6], [141, 5.8], [88, 3.9]]) { ad(mBl, new THREE.CylinderGeometry(.28, .3, 1.9, 12), x, Y + .95, s * z); ad(mBl, new THREE.SphereGeometry(.5, 14, 8, 0, Math.PI * 2, 0, Math.PI * .6), x - .15, Y + 2.05, s * z, 0, 0, Math.PI / 2); }
      for (const [m, L] of GM) { const o = new THREE.Mesh(fusionUV(L), m); o.frustumCulled = false; SPT.add(o); }
      /* (10.418) LA PROUE DE 1912, d'après l'image : le teck du gaillard d'avant, la rambarde blanche qui se rejoint à l'étrave, le puits noir de l'ancre
         centrale et sa grande ancre, les guindeaux et les cabestans noirs, leurs chaînes, les bittes, l'écoutille, le mât de misaine debout */
      GM.clear(); const yp = yPont, ED = (x) => demi(x, yp(x)) - .12;
      ad(mCiel, new THREE.SphereGeometry(300, 32, 16), 20, 14, 0); ad(mMer2, new THREE.PlaneGeometry(1400, 1400), 20, 5, 0, -Math.PI / 2);
      { const g = new THREE.PlaneGeometry(1, 1, 60, 16), p = g.attributes.position, u = g.attributes.uv; for (let i = 0; i < p.count; i++) { const x = .35 + (p.getX(i) + .5) * 37.5, z = -p.getY(i) * 2 * ED(x); const uq = z / (ED(x) + .12); p.setXYZ(i, x, yp(x) + .05 + .2 * (1 - uq * uq), z); u.setXY(i, x / 4, z); } g.computeVertexNormals(); const mPlD = mPl.clone(); mPlD.side = THREE.DoubleSide; ad(mPlD, g, 0, 0, 0); }
      // la rambarde blanche : trois lisses, des chandeliers
      { const E2 = []; for (let x = 37.6; x > .5; x -= .7) E2.push(V3(x, yp(x), ED(x) + .02)); E2.push(V3(.3, yp(.3), 0)); const PP = [...E2, ...E2.slice(0, -1).reverse().map(p => V3(p.x, p.y, -p.z))];
        for (const k of [.36, .72, 1.08]) for (let i = 0; i < PP.length - 1; i++) fil(mBl, PP[i].clone().setY(PP[i].y + k), PP[i + 1].clone().setY(PP[i + 1].y + k), k > 1 ? .035 : .022);
        PP.forEach((p, i) => { if (i % 2 === 0) fil(mBl, p, p.clone().setY(p.y + 1.1), .03); });
        for (let i = 0; i < PP.length - 1; i++) if (PP[i].x < 4.5) { const a = PP[i], b = PP[i + 1], m = a.clone().add(b).multiplyScalar(.5), L = a.distanceTo(b); ad(mBl, new THREE.BoxGeometry(L + .02, .75, .08), m.x, m.y + .38, m.z, 0, -Math.atan2(b.z - a.z, b.x - a.x), 0); } }
      // le puits de l'ancre centrale, noir, sa grille, la grande ancre couchée et sa grue
      { const y0 = yp(4.5); bx(mNo, 4.6, .06, 3.1, 4.6, y0 + .03, 0); for (let x = 2.6; x < 6.9; x += .22) bx(mCab, .06, .04, 3.0, x, y0 + .07, 0); bx(mNo, 4.2, .28, .5, 3.4, y0 + .2, .6, -.12); ad(mNo, new THREE.BoxGeometry(2.6, .32, .9), 5.4, y0 + .25, -.3, 0, .25, 0);
        ad(mNo, new THREE.TorusGeometry(.95, .16, 8, 16, Math.PI), 4.1, y0 + .3, -.5, -Math.PI / 2, 0, .3); ad(mNo, new THREE.TorusGeometry(.22, .06, 6, 12), 6.7, y0 + .35, -.1, Math.PI / 2);
        for (const s of [1, -1]) bx(mBl, 4.8, .5, .14, 4.6, y0 + .25, s * 1.6); bx(mBl, .14, .5, 3.3, 7, y0 + .25, 0);
        ad(mBl, new THREE.CylinderGeometry(.22, .28, 2.6, 12), 8.4, y0 + 1.3, 0); ad(mBl, new THREE.CylinderGeometry(.34, .34, .3, 12), 8.4, y0 + 1.2, 0); }
      // guindeaux et cabestans noirs, leurs chaînes vers les écubiers ; les bittes ; l'écoutille ; le mât de misaine
      const cab = (x, z, r, h) => { const y = yp(x); ad(mNo, new THREE.CylinderGeometry(r * 1.25, r * 1.3, .16, 18), x, y + .08, z); ad(mNo, new THREE.CylinderGeometry(r * .85, r, h, 18), x, y + h / 2 + .1, z); ad(mNo, new THREE.CylinderGeometry(r * 1.05, r * .9, .18, 18), x, y + h + .14, z); };
      for (const s of [1, -1]) { cab(5, s * 2.9, .5, .3); cab(11, s * 2.1, .62, .78); cab(16, s * 4.8, .5, .9); cab(31, s * 5.6, .42, .82);
        for (let u = 0; u < 1; u += .07) { const a = V3(11 - u * 9, yp(11 - u * 9) + .08, s * (2.1 + u * 1.1)); ad(mNo, new THREE.TorusGeometry(.13, .04, 5, 8), a.x, a.y, a.z, Math.PI / 2, 0, u * 40); }
        for (const xb of [6.5, 18, 29.5]) { const z = s * (ED(xb) - 1.1), y = yp(xb); bx(mNo, 1.5, .12, .62, xb, y + .06, z); for (const k of [-1, 1]) ad(mNo, new THREE.CylinderGeometry(.22, .24, .75, 12), xb + k * .42, y + .42, z); } }
      cab(12.6, 0, .5, .7);
      { const y = yp(21); bx(mBl, 3.5, .62, 4, 21.25, y + .31, 0); bx(mCab, 3.3, .06, 3.8, 21.25, y + .64, 0); }
      ad(mCham, new THREE.CylinderGeometry(.32, .5, 30, 14), 35.6, 14 + 15, .3); ad(mBl, new THREE.CylinderGeometry(.9, .8, 1.3, 14), 35.6, 14 + 13, .3);
      for (const s of [1, -1]) for (const d of [-6, 2]) fil(mCab, V3(35.6, 41, .3), V3(35.6 + d, 14.3, s * (ED(35.6 + d) - .1)), .03);
      // le front du gaillard, blanc, au-dessus du puits avant
      ad(mBl, new THREE.PlaneGeometry(2 * ED(37.9), 3.1), 37.95, 12.5, 0, 0, Math.PI / 2);
      for (const [m, L] of GM) { const o = new THREE.Mesh(fusionUV(L), m); o.frustumCulled = false; SPQ.add(o); } }
    /* (10.411) les lumières de 1912 restent dans la scène, éteintes : les allumer ou les cacher ferait tout recompiler (l'image se figerait au flash) */
    const LU = []; for (const [x, z] of [[89, -4], [104, 3]]) { const l = new THREE.PointLight(0xffc98e, 0, 16, 1.3); l.position.set(x, 10.3, z); G.add(l); LU.push([l, 12]); }
    { const h = new THREE.HemisphereLight(0xffe6c0, 0x5a2418, 0); h.position.set(97, 10, 0); G.add(h); LU.push([h, .75]); } S19.userData.lum = (on) => { for (const [l, i] of LU) l.intensity = on ? i : 0; }; S12.userData.lum = SPR.userData.lum = SPT.userData.lum = SPQ.userData.lum = S19.userData.lum; }
  G.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  // ---------- les collisions (une sphère contre le sol, la coque, les boîtes ; rangées par tranches de 4 m)
  const BK = new Map(), bk = x => Math.floor(x / 4); for (const b of COL) for (let k = bk(b[0] - 1); k <= bk(b[1] + 1); k++) { if (!BK.has(k)) BK.set(k, []); BK.get(k).push(b); }
  const dansVide = (x, y, z) => VID.some(v => x > v[0] && x < v[1] && y > v[2] && y < v[3] && z > v[4] && z < v[5]);
  const coque = (x, y, z, r) => { if (x < -r || x > XB + r) return null; const xc = Math.max(0, Math.min(XB, x)), yp = yPont(xc); if (y > yp + r) return null; const w = demi(xc, Math.min(y, 14)); if (Math.abs(z) > w + r) return null; if (dansVide(x, y, z)) return null; return { up: yp + r - y, side: w + r - Math.abs(z), back: XB + r - x }; };
  const pousser = (P, r) => { let hit = false; for (let it = 0; it < 3; it++) { let mv = false; const s0 = sol(P.x, P.z) + r; if (P.y < s0) { P.y = s0; hit = mv = true; }
      const c = coque(P.x, P.y, P.z, r); if (c) { if (c.up <= c.side && c.up <= c.back) P.y += c.up; else if (c.side <= c.back) P.z += Math.sign(P.z || 1) * c.side; else P.x += c.back; hit = mv = true; }
      const L2 = BK.get(bk(P.x)); if (L2) for (const b of L2) { const cx = Math.max(b[0], Math.min(b[1], P.x)), cy = Math.max(b[2], Math.min(b[3], P.y)), cz = Math.max(b[4], Math.min(b[5], P.z)), dx = P.x - cx, dy = P.y - cy, dz = P.z - cz, d2 = dx * dx + dy * dy + dz * dz; if (d2 >= r * r) continue; hit = mv = true;
        if (d2 > 1e-8) { const d = Math.sqrt(d2), k = (r - d) / d; P.x += dx * k; P.y += dy * k; P.z += dz * k; } else { const o = [P.x - b[0] + r, b[1] - P.x + r, P.y - b[2] + r, b[3] - P.y + r, P.z - b[4] + r, b[5] - P.z + r]; let m = 0; for (let i = 1; i < 6; i++) if (o[i] < o[m]) m = i; if (m === 0) P.x -= o[0]; else if (m === 1) P.x += o[1]; else if (m === 2) P.y -= o[2]; else if (m === 3) P.y += o[3]; else if (m === 4) P.z -= o[4]; else P.z += o[5]; } }
      if (!mv) break; } return hit; };
  const solide = (x, y, z, r) => { if (y < sol(x, z) + r) return true; if (coque(x, y, z, r)) return true; const L2 = BK.get(bk(x)); if (L2) for (const b of L2) if (x > b[0] - r && x < b[1] + r && y > b[2] - r && y < b[3] + r && z > b[4] - r && z < b[5] + r) return true; return false; };
  return { G, sol, demi, yPont, pousser, solide, XB, MATS: [mC, mR, mP, mS, mF, mFer, mChd], ANC: V3(8.2, 8.6, demi(8.2, 9.6) + 1), DIN: [82, 112, 8.2, 10.8, -11, 11], COU: [36, 140, 5.2, 7.8, 4.5, 7], CAL: [12, 36, 5.2, 13.7, -5, 5], TEL: V3(61.6, 21.2, 0), ESC: V3(89.5, 18.5, 0), nCol: COL.length, S19, S12, SPR, SPT, SPQ, H1912 };
}
/* (10.407) LES ÂMES DU TITANIC, d'après les fiches de personnages : des figurines rondes, en tenues de 1912, translucides, bordées de lumière bleue,
   qui vivent encore leur traversée, paisibles, pour l'éternité : le commandant, les dîneurs, un couple, une fillette, un steward, l'orchestre. */
function nAmes(G, PEU) {
  /* (10.409) les âmes d'après tes fiches de personnages : des images découpées (de face, de profil), translucides et bleutées comme Jeanne, avec un halo et des paillettes */
  const L = [], V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const vs = `varying vec3 vN; varying vec3 vV; varying float vY; void main() { vec4 mv = modelViewMatrix * vec4(position, 1.); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); vY = position.y; gl_Position = projectionMatrix * mv; }`;
  const fs = `uniform float uA; uniform float uT; uniform vec3 uC; varying vec3 vN; varying vec3 vV; varying float vY; void main() { float r = 1. - abs(dot(normalize(vN), normalize(vV))), f = pow(r, 2.); float w = .8 + .2 * sin(vY * 30. - uT * 2.5); gl_FragColor = vec4(uC * (.3 + f * 1.7) * w * uA, 1.); }`;
  const hT = new THREE.CanvasTexture(toile(64, 64, (x) => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(220,240,255,.9)"); g.addColorStop(1, "rgba(160,210,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); }));
  const VU = { titcmd: [["face", .4033, .496], ["profil", .2816, .621]], titvio: [["face", .5756, .548], ["profil", .301, .477]], tithom: [["face", .3983, .504], ["profil", .3983, .504]],
    titdma: [["face", .3665, .529], ["profil", .3665, .529]], titdmb: [["face", .3327, .481], ["profil", .3327, .481]], titfil: [["face", .3661, .497], ["profil", .2945, .577]] };
  const GAU = { titdmb: true };
  const ame = (nom, HT, x, y, z, ry) => { const N = new THREE.Group(); N.position.set(x, y, z); N.rotation.y = ry || 0; G.add(N); N.visible = false;
    const sp = vuesImage(nom, VU[nom], HT, !!GAU[nom], { fantome: true, alpha: .02, fog: false }); sp.renderOrder = 7; N.add(sp);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: hT, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); halo.position.y = HT * .52; halo.scale.set(HT * .95, HT * 1.35, 1); halo.renderOrder = 6; N.add(halo);
    const NP = 26, pp = new Float32Array(NP * 3), pv = Array.from({ length: NP }, () => [Math.random() * 6.3, .15 + Math.random() * .3, Math.random(), .2 + Math.random() * .3]), pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.BufferAttribute(pp, 3));
    const PS = new THREE.Points(pg, new THREE.PointsMaterial({ size: .06, map: hT, color: 0xbff0ff, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); PS.frustumCulled = false; G.add(PS);
    const A = { N, sp, halo, U: { uA: { value: 0 }, uT: { value: 0 } }, PS, pp, pv, pg, a: 0, T: HT, ph: Math.random() * 6 }; L.push(A); return A; };
  // 0. le commandant, sur la passerelle, face à la mer
  const CMD = ame("titcmd", 1.8, 62.1, 20.4, -1.1, -Math.PI / 2);
  // 1-3. les dîneurs, debout autour de leur table : le jeune homme, les deux dames aux grands chapeaux
  const TAB = V3(96.6, 8.2, -6.2), NAP = new THREE.Group(); NAP.position.copy(TAB); G.add(NAP);
  const DIN = [["tithom", 1.76], ["titdma", 1.72], ["titdmb", 1.74]].map(([n, h], i) => { const a = i / 3 * Math.PI * 2 + .4; return ame(n, h, TAB.x + Math.sin(a) * 1.05, 8.2, TAB.z + Math.cos(a) * 1.05, a + Math.PI); });
  { const U = DIN[0].U, mT = new THREE.ShaderMaterial({ uniforms: { ...U, uC: { value: new THREE.Color(0xe8fbff) } }, vertexShader: vs, fragmentShader: fs, transparent: true, depthWrite: true, blending: THREE.AdditiveBlending, fog: false });
    const T2 = (g, x, y, z, par = NAP) => { const m = new THREE.Mesh(g, mT); m.position.set(x, y, z); m.renderOrder = 7; par.add(m); return m; }; T2(new THREE.CylinderGeometry(.62, .66, .04, 32), 0, .78, 0); T2(new THREE.CylinderGeometry(.66, .7, .22, 32, 1, true), 0, .67, 0);
    for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2 + .4; T2(new THREE.CylinderGeometry(.1, .08, .015, 16), Math.sin(a) * .42, .81, Math.cos(a) * .42); T2(new THREE.CylinderGeometry(.03, .02, .12, 10), Math.sin(a + .4) * .36, .87, Math.cos(a + .4) * .36); }
    T2(new THREE.CylinderGeometry(.015, .04, .35, 8), 0, .97, 0); for (const s2 of [-1, 1]) T2(new THREE.SphereGeometry(.03, 8, 6), s2 * .08, 1.16, 0);
    NAP.visible = false; DIN[0].lie = NAP; }
  // 4-5. un couple qui se promène dans la galerie de bâbord
  const CO = [ame("titdma", 1.72, 66, 17, 11.6), ame("tithom", 1.76, 66, 17, 11.0)];
  CO.forEach((A) => { A.prom = { x0: 66, x1: 84, z: A.N.position.z, y: 17, v: .45 }; });
  // 6. la fillette, sur les marches du grand escalier : elle attend sa maman
  const FI = ame("titfil", 1.15, 91.4, 8.2 + (92.7 - 91.4) / 4.25 * 2.82 + .02, .3, Math.PI / 2 + .3);
  // 7. un passager qui arpente le grand couloir, sans fin
  const ST = ame("tithom", 1.76, 44, 5.2, 5.75); ST.prom = { x0: 44, x1: 104, z: 5.75, y: 5.2, v: .55, bout: true };
  // 8-10. l'orchestre, sur le pont A : trois violonistes devant leurs pupitres
  const ORC = new THREE.Group(); G.add(ORC); const mO = new THREE.ShaderMaterial({ uniforms: { uA: { value: 0 }, uT: { value: 0 }, uC: { value: new THREE.Color(0xd8f6ff) } }, vertexShader: vs, fragmentShader: fs, transparent: true, depthWrite: true, blending: THREE.AdditiveBlending, fog: false });
  const pupitre = (x, z, ry) => { const p = new THREE.Group(); p.position.set(x, 20.4, z); p.rotation.y = ry; ORC.add(p); const D2 = (g, X, Y, Z, rx = 0) => { const m = new THREE.Mesh(g, mO); m.position.set(X, Y, Z); m.rotation.x = rx; m.renderOrder = 7; p.add(m); }; D2(new THREE.CylinderGeometry(.012, .012, 1.05, 5), 0, .52, 0); D2(new THREE.BoxGeometry(.48, .34, .01), 0, 1.12, -.02, -.5); for (const k of [-1, 1]) D2(new THREE.CylinderGeometry(.008, .008, .3, 4), k * .12, .06, 0, k * .6); };
  [[95.2, 3.6], [95.5, 6.2], [95.2, 8.8]].forEach(([x, z], i) => { const A = ame("titvio", 1.72, x, 20.4, z, -Math.PI / 2 + (z - 6.2) * .08); if (i === 0) A.lie = ORC; pupitre(x - .8, z, Math.PI / 2 + (z - 6.2) * .08); });
  L.mO = mO;
  return L; }
/* (10.407) LE TITANIC — la descente dans la nuit de l'Atlantique, la proue qui sort de l'ombre sous le phare du Nautilus, la trappe ; puis le robot, qu'on pilote dans l'épave */
/* (10.418) le nombre de lumières visibles, par sorte : quand il ne change pas d'un chapitre à l'autre, la carte graphique réutilise ce qu'elle a déjà compilé */
const nCptLum = (SC) => { const n = {}; SC.traverseVisible(o => { if (o.isLight) { const k = o.type + (o.castShadow ? "*" : "") + (o.map ? "m" : ""); n[k] = (n[k] || 0) + 1; } }); return n; };
const nPadLum = (SC, cible, G) => { if (!cible) return; const n = nCptLum(SC); for (const k in cible) for (let i = n[k] || 0; i < cible[k]; i++) { const T = k.replace(/[*m]/g, ""), l = T === "PointLight" ? new THREE.PointLight(0, 0, 1) : T === "SpotLight" ? new THREE.SpotLight(0, 0, 1) : T === "HemisphereLight" ? new THREE.HemisphereLight(0, 0, 0) : T === "DirectionalLight" ? new THREE.DirectionalLight(0, 0) : T === "AmbientLight" ? new THREE.AmbientLight(0, 0) : null; if (!l || k.includes("*") || k.includes("m")) continue; G.add(l); } };
/* (10.407) les reflets du soleil qui ondulent sur l'épave et le sable (sorti de fondsTitanic en 10.418 : on l'applique aussi à la préparation) */
function nCaustique(MATS, uTc) {
  for (const m of MATS) { m.onBeforeCompile = (sh) => { sh.uniforms.uTc = uTc; sh.vertexShader = "varying vec3 vWPc; varying vec3 vNc;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\n vWPc = transformed; vNc = objectNormal;");
      sh.fragmentShader = "uniform float uTc; varying vec3 vWPc; varying vec3 vNc;\n" + sh.fragmentShader.replace("#include <emissivemap_fragment>", `#include <emissivemap_fragment>
      { vec2 q = vWPc.xz * .42; float c1 = sin(q.x * 2.1 + uTc * 1.3 + sin(q.y * 1.7 + uTc)), c2 = sin(q.y * 2.3 - uTc * 1.1 + sin(q.x * 1.5 - uTc * .8)), c3 = sin((q.x + q.y) * 1.3 + uTc * .9);
        float ca = pow(max(0., 1. - abs(c1 + c2 + c3) * .42), 5.); totalEmissiveRadiance += vec3(.5, .85, 1.) * ca * .55 * max(normalize(vNc).y, 0.) * clamp(1.6 - vWPc.y * .0, .0, 1.) * (diffuseColor.rgb + .15); }`); }; m.customProgramCacheKey = () => "caustique"; m.needsUpdate = true; } }
/* (10.418) l'épave se prépare pendant le noir du tout début : construite à l'avance, et ses programmes de rendu compilés pour l'éclairage qu'elle aura
   (celui de Notre-Dame et le sien) — la carte graphique les finit pendant la visite du Nautilus : plus de long écran noir à l'arrivée au Titanic */
function nPrepTitanic(PEU) { try { if (!M || !M.rendu) return; const SC = M.scene, c = M.camera;
  const E = nEpave(PEU), NA = nautilus3D(), RB = nRobot(), AMES = nAmes(E.G, PEU), SAS1 = nSasOuvert(NA), uTc = { value: 0 }; nCaustique(E.MATS, uTc); window.__titPre = { E, NA, RB, AMES, SAS1, uTc, PEU };
  const rig = new THREE.Scene(); rig.fog = new THREE.FogExp2(0x125a80, .017); rig.environment = SC.environment || null; const cnt = {};
  const lum = (o) => { const l = o.isHemisphereLight ? new THREE.HemisphereLight() : o.isDirectionalLight ? new THREE.DirectionalLight() : o.isSpotLight ? new THREE.SpotLight() : o.isPointLight ? new THREE.PointLight() : o.isAmbientLight ? new THREE.AmbientLight() : null; if (!l) return; l.intensity = 0; l.castShadow = !!o.castShadow; if (o.map) l.map = o.map; rig.add(l); cnt[l.type] = (cnt[l.type] || 0) + 1; };
  for (const o of SC.children) if (o.isLight && o.visible) lum(o); { const pj = M.gens.get(M.moiNum); if (pj && pj.g && pj.g.parent === SC) pj.g.traverse(o => { if (o.isLight && o.visible) lum(o); }); }   /* (le joueur réapparaît à l'arrivée, avec sa lampe) */ if (c.parent === SC) c.traverseVisible(o => { if (o.isLight) lum(o); });
  for (const o of [new THREE.HemisphereLight(), new THREE.DirectionalLight(), new THREE.SpotLight(), new THREE.PointLight(), new THREE.PointLight(), ...(RB.userData.PRJ || []).map(() => new THREE.SpotLight())]) lum(o);   // (l'éclairage propre à la scène : lueur, soleil, phare, lampe du robot, lueur des âmes, projecteurs du robot)
  { const vis = (o) => { for (let q = o; q && q !== NA; q = q.parent) if (!q.visible) return false; return true; }; NA.traverse(o => { if (o.isLight && !vis(o)) lum(o); }); }   /* (la lanterne du Nautilus, cachée ici, allumée là-bas) */
  const tmp = new THREE.Scene(); tmp.add(E.G); tmp.add(NA); tmp.add(RB);  
  try { M.rendu.compile(tmp, c, rig); } catch (e) { window.__titPreErr = String(e && e.stack || e).slice(0, 400); } tmp.remove(E.G); tmp.remove(NA); tmp.remove(RB); } catch (e) { window.__titPre = null; } }
function fondsTitanic(L, o) {
  let POU_P = null, MOM = null;
  if (!M) return; const p = M.gens.get(M.moiNum); if (!p) return; L.cineNaut = true;
  const PEU = PETIT || MOBILE || GPU_MODESTE, SC = M.scene, c = M.camera, C0 = M.ctx.conteneur || document.body, sm = nSm, OFF3 = new THREE.Vector3(-30000, -4000, 30000), V3 = (x, y, z) => new THREE.Vector3(x, y, z);
  const voile = document.createElement("div"); voile.style.cssText = "position:absolute;inset:0;background:#000;opacity:1;transition:opacity 2s;pointer-events:none;z-index:40"; C0.appendChild(voile);
  const bande = (h) => { const b = document.createElement("div"); b.style.cssText = `position:absolute;left:0;right:0;${h}:0;height:11vh;background:#000;transition:height 1.6s ease;z-index:39;pointer-events:none`; C0.appendChild(b); return b; }, B1 = bande("top"), B2 = bande("bottom");
  const ui = (css, html) => { const d = document.createElement("div"); d.style.cssText = "position:absolute;z-index:44;transition:opacity .8s;" + css; d.innerHTML = html || ""; C0.appendChild(d); return d; };
  const titre = ui("left:0;right:0;top:26%;text-align:center;opacity:0;pointer-events:none;transition:opacity 2.4s;font:700 clamp(34px,8vw,92px)/1 Georgia,serif;letter-spacing:.32em;color:#e8dcc0;text-shadow:0 0 30px rgba(140,190,220,.45),0 4px 10px #000",
    "TITANIC<div style='margin-top:14px;font:italic 400 clamp(14px,2.4vw,24px)/1.8 Georgia,serif;letter-spacing:.24em;color:#9fc8d8'>Atlantique Nord · 3 800 mètres</div>");
  // le monde, le Nautilus, le robot
  const PRE = window.__titPre && window.__titPre.PEU === PEU ? window.__titPre : null; window.__titPre = null;
  const E = PRE ? PRE.E : nEpave(PEU), G = E.G; G.position.copy(OFF3); SC.add(G);
  const NA = PRE ? PRE.NA : nautilus3D(), U = NA.userData; NA.rotation.order = "YZX"; G.add(NA); U.vitre.emissiveIntensity = 1.4; NA.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  const RB = PRE ? PRE.RB : nRobot(), RU = RB.userData; RB.scale.setScalar(.72); RB.rotation.order = "YXZ";   /* (10.409 : un peu plus petit, plus facile à piloter) */ G.add(RB);
  /* (10.411) on ne cache jamais le robot avec visible : ses projecteurs sortiraient de la scène, et le changement du nombre de lumières faisait tout recompiler (l'image se figeait au passage du Nautilus au robot) */
  const rbVis = (v) => { RB.scale.setScalar(v ? .72 : 1e-5); }; rbVis(false);
  // les lumières : une lueur bleue à peine, le phare du Nautilus, les projecteurs du robot
  const hemi = new THREE.HemisphereLight(0xa8f0ff, 0x18303a, .6); G.add(hemi); const sun = new THREE.DirectionalLight(0xd8f8ff, .5);   /* (10.417) plus sombre : ce sont les phares du robot qui éclairent le chemin */ sun.position.set(20, 60, 30); G.add(sun); G.add(sun.target); sun.target.position.set(60, 0, 0);
  const spot = new THREE.SpotLight(0xe8f2ff, 0, 170, .5, .65, 1); spot.position.set(13.6, .6, 0); NA.add(spot); const cibN = new THREE.Object3D(); cibN.position.set(10, 12, 0); G.add(cibN); spot.target = cibN;
  const fais = new THREE.Mesh(new THREE.ConeGeometry(5, 32, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0xe8f4ff, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); fais.rotation.z = Math.PI / 2; fais.position.set(13.6 + 16, .3, 0); NA.add(fais); fais.visible = false;
  const faisceau = (lg, r0, k) => { const g = new THREE.ConeGeometry(r0, lg, 20, 1, true); g.translate(0, -lg / 2, 0); g.rotateX(-Math.PI / 2); const p = g.attributes.position, col = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const f = Math.max(0, 1 - p.getZ(i) / lg) * k; col[i * 3] = f; col[i * 3 + 1] = f * .97; col[i * 3 + 2] = f * .9; } g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); m.renderOrder = 6; return m; };
  const SPR = RU.PRJ.map(P => { const s = new THREE.SpotLight(0xfff0d8, 0, 48, .5, .5, 1.0); s.position.set(0, 0, .12); P.pj.add(s); const t = new THREE.Object3D(); t.position.set(0, -.25, 6); P.pj.add(t); s.target = t; const f = faisceau(8, 1.3, .09); f.position.z = .12; P.pj.add(f); return { s, f }; });
  const lumR = new THREE.PointLight(0xffe8c8, 0, 8, 1.5); lumR.position.set(0, .3, 1.4); RB.add(lumR);
  // l'eau : noire, la neige marine qui tombe
  const fog0 = SC.fog, far0 = c.far, near0 = c.near, sob0 = SC.onBeforeRender, FOG = new THREE.FogExp2(0x125a80, .017), fogC = FOG.color;
  const CACH = SC.children.filter(ob => ob !== G && ob.visible && !ob.isLight); CACH.forEach(ob => { ob.visible = false; });
  SC.fog = FOG; nCielMer(SC); const FC = new THREE.Color(0x125a80); SC.onBeforeRender = function (...a) { if (sob0) sob0.apply(this, a); FOG.color.copy(FC); if (SC.background && SC.background.isColor) SC.background.copy(FC); else SC.background = FC; };   /* (le ciel de Notre-Dame se repeignait à chaque image) */
  const DOME = new THREE.Mesh(new THREE.SphereGeometry(300, 16, 10), new THREE.MeshBasicMaterial({ color: 0x125a80, side: THREE.BackSide, fog: false, depthWrite: false })); DOME.renderOrder = -2; G.add(DOME); c.far = 400; c.near = .05; c.updateProjectionMatrix(); p.g.visible = false;
  const NS = PEU ? 2200 : 4500, sp = new Float32Array(NS * 3), sv = []; for (let i = 0; i < NS; i++) { sv.push([Math.random() * 36, Math.random() * 36, Math.random() * 36, .1 + Math.random() * .3, Math.random() * 6]); }
  const sg = new THREE.BufferGeometry(); sg.setAttribute("position", new THREE.BufferAttribute(sp, 3)); const NEI = new THREE.Points(sg, new THREE.PointsMaterial({ size: .09, map: nTexPt(), color: 0xdde8e4, transparent: true, opacity: .9, depthWrite: false })); NEI.frustumCulled = false; G.add(NEI);
  const majNeige = (dt, t, cam) => { for (let i = 0; i < NS; i++) { const q = sv[i]; q[1] -= q[3] * dt; q[0] += Math.sin(t * .3 + q[4]) * .05 * dt; const m = (v, o) => ((v - o) % 36 + 36) % 36 + o - 18; sp[i * 3] = m(q[0], cam.x); sp[i * 3 + 1] = m(q[1], cam.y); sp[i * 3 + 2] = m(q[2], cam.z); } sg.attributes.position.needsUpdate = true; };
  /* (10.407) la vie sous l'eau, comme dans l'Atlantide : le bleu qui s'éclaircit vers la surface, les rais de soleil qui descendent, les reflets qui ondulent sur l'épave et le sable,
     les bulles des hélices du robot, des bancs de poissons, quelques méduses */
  { const p2 = DOME.geometry.attributes.position, col = new Float32Array(p2.count * 3), cH = new THREE.Color(0x5ec8e8), cM = new THREE.Color(0x125a80), cB = new THREE.Color(0x0a3550), cc = new THREE.Color();
    for (let i = 0; i < p2.count; i++) { const y = p2.getY(i) / 300; if (y > 0) cc.copy(cM).lerp(cH, Math.pow(y, .7)); else cc.copy(cM).lerp(cB, Math.min(1, -y * 2)); col.set([cc.r, cc.g, cc.b], i * 3); } DOME.geometry.setAttribute("color", new THREE.BufferAttribute(col, 3)); DOME.material.vertexColors = true; DOME.material.color.setHex(0xffffff); }
  const uTc = PRE && PRE.uTc ? PRE.uTc : { value: 0 }; if (!(PRE && PRE.uTc)) nCaustique(E.MATS, uTc);
  const raiT = new THREE.CanvasTexture(toile(64, 256, (x, w, h) => { const g1 = x.createLinearGradient(0, 0, w, 0); g1.addColorStop(0, "rgba(255,255,255,0)"); g1.addColorStop(.5, "rgba(255,255,255,1)"); g1.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g1; x.fillRect(0, 0, w, h); x.globalCompositeOperation = "destination-in"; const g2 = x.createLinearGradient(0, 0, 0, h); g2.addColorStop(0, "rgba(0,0,0,1)"); g2.addColorStop(.6, "rgba(0,0,0,.5)"); g2.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g2; x.fillRect(0, 0, w, h); }));
  const RAI = Array.from({ length: PEU ? 8 : 14 }, (_, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: raiT, color: 0xbff0ff, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); m.renderOrder = 3; G.add(m);
    return { m, x: Math.random() * 90, z: Math.random() * 90, w: 2 + Math.random() * 5, ph: Math.random() * 9, v: .15 + Math.random() * .3 }; });
  const NBu = 180, bp = new Float32Array(NBu * 3).fill(-1e5), BUL = Array.from({ length: NBu }, () => ({ l: 0, x: 0, y: 0, z: 0, ph: 0 })); let ib = 0; const bgeo = new THREE.BufferGeometry(); bgeo.setAttribute("position", new THREE.BufferAttribute(bp, 3));
  const BUP = new THREE.Points(bgeo, new THREE.PointsMaterial({ size: .09, map: nTexPt(), color: 0xdff8ff, transparent: true, opacity: .85, depthWrite: false, blending: THREE.AdditiveBlending })); BUP.frustumCulled = false; G.add(BUP);
  const bulle = (v) => { const b = BUL[ib = (ib + 1) % NBu]; b.l = 2.5 + Math.random() * 1.5; b.x = v.x + (Math.random() - .5) * .15; b.y = v.y; b.z = v.z + (Math.random() - .5) * .15; b.ph = Math.random() * 9; };
  const majBulles = (dt) => { for (let i = 0; i < NBu; i++) { const b = BUL[i]; if (b.l > 0) { b.l -= dt; b.ph += dt * 6; b.y += dt * (.9 + .2 * Math.sin(b.ph)); b.x += Math.sin(b.ph) * .2 * dt; } bp[i * 3] = b.x; bp[i * 3 + 1] = b.l > 0 ? b.y : -1e5; bp[i * 3 + 2] = b.z; } bgeo.attributes.position.needsUpdate = true; };
  /* (10.418) de vrais petits poissons : un corps fuselé, la tête ronde devant, la queue en éventail derrière (ils nageaient à reculons) */
  const poisG = (() => { const co = new THREE.SphereGeometry(1, 10, 8).toNonIndexed(); co.scale(.045, .085, .2); const qu = new THREE.ConeGeometry(.085, .13, 4).toNonIndexed(); qu.rotateX(Math.PI / 2); qu.scale(.2, 1, 1); qu.translate(0, 0, -.25);
    const ag = new THREE.CylinderGeometry(0, .05, .08, 3).toNonIndexed(); ag.scale(.15, 1, 1); ag.rotateX(-.5); ag.translate(0, .1, -.02);
    const L = [co, qu, ag], g = new THREE.BufferGeometry(); for (const k of ["position", "normal"]) { const n = L.reduce((s2, q) => s2 + q.attributes[k].array.length, 0), A = new Float32Array(n); let o = 0; for (const q of L) { A.set(q.attributes[k].array, o); o += q.attributes[k].array.length; } g.setAttribute(k, new THREE.BufferAttribute(A, 3)); } return g; })(); const BANCS = [[8, 20, 6, 14], [95, 25, -14, 18], [160, 7, 4, 16], [-10, 12, -20, 12]].slice(0, PEU ? 3 : 4), NPo = PEU ? 18 : 30;
  const POI = new THREE.InstancedMesh(poisG, new THREE.MeshStandardMaterial({ color: 0xbcd8e8, metalness: .6, roughness: .35, emissive: 0x18304a, emissiveIntensity: .4 }), BANCS.length * NPo); POI.frustumCulled = false; G.add(POI);
  const POd = []; BANCS.forEach((B, k) => { for (let i = 0; i < NPo; i++) POd.push({ B, a: Math.random() * 6.3, r: B[3] * (.6 + Math.random() * .5), h: (Math.random() - .5) * 3, v: (.25 + Math.random() * .08) * (k % 2 ? -1 : 1), ph: Math.random() * 9 }); });
  const m4p = new THREE.Matrix4(), qp = new THREE.Quaternion(), ep = new THREE.Euler(), vp = new THREE.Vector3(), sc1 = new THREE.Vector3(1, 1, 1);
  const majPoissons = (t) => { POd.forEach((f, i) => { const a = f.a + t * f.v, B = f.B; vp.set(B[0] + Math.cos(a) * f.r, B[1] + f.h + Math.sin(t * .7 + f.ph) * .6, B[2] + Math.sin(a) * f.r * .7); const dir = Math.atan2(-Math.sin(a) * f.v, Math.cos(a) * .7 * f.v); m4p.compose(vp, qp.setFromEuler(ep.set(0, dir + Math.sin(t * 9 + f.ph) * .12, 0)), sc1); POI.setMatrixAt(i, m4p); }); POI.instanceMatrix.needsUpdate = true; };
  const MEDT = Array.from({ length: PEU ? 4 : 7 }, (_, i) => { const me = nMeduse([0x9ae8ff, 0xc8a0ff, 0x8afff0, 0xffb0e0][i % 4]); me.g.scale.setScalar(.5 + Math.random() * .4); G.add(me.g); return { me, x: -20 + Math.random() * 180, z: (Math.random() - .5) * 50, y: 18 + Math.random() * 14, ph: Math.random() * 9 }; });
  const majVie = (t, dt, cam) => { uTc.value = t; majBulles(dt); majPoissons(t); for (const j of MEDT) { j.me.maj(t + j.ph); j.me.g.position.set(j.x + Math.sin(t * .05 + j.ph) * 4, j.y + Math.sin(t * .4 + j.ph) * 1.2, j.z + Math.cos(t * .06 + j.ph) * 4); }
    for (const R of RAI) { const m = (v, o) => ((v - o) % 90 + 90) % 90 + o - 45; const x = m(R.x + Math.sin(t * .05 + R.ph) * 3, cam.x), z = m(R.z, cam.z), d = Math.hypot(x - cam.x, z - cam.z); R.m.position.set(x, 34, z); R.m.scale.set(R.w, 70, 1); R.m.rotation.set(0, Math.atan2(cam.x - x, cam.z - z), .12);
      R.m.material.opacity = (.05 + .04 * Math.sin(t * R.v + R.ph)) * Math.min(1, d / 10); } };
  const AMES = (window.__titAmes = PRE && PRE.AMES ? PRE.AMES : nAmes(G, PEU)), _rv = AMES[6] && (AMES[6].rv = 7), NAP_ = AMES[1] && AMES[1].lie, lumA = new THREE.PointLight(0x9fe8ff, 0, 7, 1.4); G.add(lumA); let vuAme = false;
  const majAmes = (t, dt, now, R) => { let best = null, bd = 1e9; uTA = t;
    for (const A of AMES) { const N = A.N;
      if (A.prom) { const Pm = A.prom, Lg = Pm.x1 - Pm.x0, u = (t * Pm.v) % (2 * Lg), x = u < Lg ? Pm.x0 + u : Pm.x1 - (u - Lg); if (Pm.bout) { N.position.set(Pm.x0 + (t * Pm.v) % Lg, Pm.y, Pm.z); N.rotation.y = Math.PI / 2; } else { N.position.set(x, Pm.y, Pm.z); N.rotation.y = u < Lg ? Math.PI / 2 : -Math.PI / 2; } }
      const d = N.position.distanceTo(R) - .6; let cible = d < (A.rv || 18) ? 1 : 0; if (d < .7) cible = 0; if (A.prom && A.prom.bout) { const k = ((t * A.prom.v) % (A.prom.x1 - A.prom.x0)) / (A.prom.x1 - A.prom.x0); cible *= Math.min(1, k * 8, (1 - k) * 8); }
      if (A.partA && now > A.partA) { cible = 0; A.parti = (A.parti || 0) + dt; } A.a += (cible - A.a) * Math.min(1, dt * (A.parti ? .55 : cible > A.a ? .8 : 2.2)); const a = A.a * (.78 + .22 * Math.sin(t * 1.3 + N.position.x));
      A.U.uA.value = a; A.U.uT.value = t; N.visible = a > .01; if (A.lie) A.lie.visible = N.visible && !A.lie.userData.cache1912; if (A.lie && A.lie !== NAP_ && AMES.mO) { AMES.mO.uniforms.uA.value = a; AMES.mO.uniforms.uT.value = t; }
      if (N.visible) { if (!A.prom) N.position.y = (A.y0 ??= N.position.y) + Math.sin(t * .8 + N.position.x) * .03 + Math.pow(A.parti || 0, 1.6) * .25; else N.position.y = A.prom.y + Math.abs(Math.sin(t * 3.6 + A.ph)) * .025;
        if (A.sp) { const h = .55 + Math.sin(t * .35 + A.ph) * .06; if (flashOn) { A.sp.material.opacity = Math.min(1, a * 1.1); A.sp.material.color.setRGB(1, 1, 1); A.halo.material.opacity = 0; } else { const mo = MOM && MOM.A === A ? 1.35 : 1; A.sp.material.opacity = Math.min(.72, a * .8) * (.88 + .12 * Math.sin(t * 1.3 + A.ph)); A.sp.material.color.setHSL(.57 + Math.sin(t * .35 + A.ph) * .03, 1, .6 + Math.sin(t * 2.1 + A.ph) * .04); A.halo.material.opacity = Math.min(1, a * (.55 + Math.sin(t * 1.7 + A.ph) * .12) * mo); A.halo.material.color.setHSL(.58, .95, .62); } }
        const Pa = A.Pa; if (Pa) { if (A.salut && d < 9) { Pa.bras[1].e.rotation.set(-2.7, 0, .5); if (Pa.bras[1].c) Pa.bras[1].c.rotation.x = -1.9; }
        if (A.berce) { Pa.bras[0].e.rotation.set(-1.1, 0, .5); Pa.bras[1].e.rotation.set(-1.1, 0, -.5); if (Pa.bras[0].c) Pa.bras[0].c.rotation.x = -.9; if (Pa.bras[1].c) Pa.bras[1].c.rotation.x = -.9; Pa.buste.rotation.z = Math.sin(t * .9) * .06; }
        if (A.joue === "violon") { const ph = t * 2.2 + (A.ph || 0); Pa.bras[0].e.rotation.set(-1.6, 0, .9); if (Pa.bras[0].c) Pa.bras[0].c.rotation.x = -1.4; Pa.bras[1].e.rotation.set(-1.2 + Math.sin(ph) * .35, 0, -.6); if (Pa.bras[1].c) Pa.bras[1].c.rotation.x = -1.2; Pa.tete.rotation.z = .25; Pa.buste.rotation.z = Math.sin(ph * .5) * .04; }
        if (A.joue === "violoncelle") { Pa.bras[0].e.rotation.set(-1.0, 0, .35); if (Pa.bras[0].c) Pa.bras[0].c.rotation.x = -1.2; Pa.bras[1].e.rotation.set(-.6, 0, -.5 + Math.sin(t * 1.6) * .3); if (Pa.bras[1].c) Pa.bras[1].c.rotation.x = -.6; Pa.tete.rotation.y = .3; }
        if (A.joue === "chef") { Pa.bras[1].e.rotation.set(-1.5 + Math.sin(t * 2.6) * .4, 0, -.3 + Math.cos(t * 2.6) * .25); if (Pa.bras[1].c) Pa.bras[1].c.rotation.x = -.8; Pa.bras[0].e.rotation.set(-.9, 0, .2); }
        if (A.lie === NAP_) Pa.bras[0].e.rotation.x = -.9 - .2 * Math.sin(t * .7);
        if (A.braq) { Pa.bras[1].e.rotation.set(-.35, 0, .55); Pa.bras[1].c.rotation.x = -1.1; } if (A.prom && A.prom.z < 11.3 && A.prom.y === 17) { Pa.bras[0].e.rotation.set(-.2, 0, -.15); }
        if (A.plateau) { Pa.bras[1].e.rotation.set(-.3, 0, -.15); Pa.bras[1].c.rotation.x = -1.35; }
        if (A.pose === "assis" && !A.joue) { for (const B of Pa.bras) { B.e.rotation.x = -.55; B.c.rotation.x = -.9; } } }
        for (let i = 0; i < 26; i++) { const q = A.pv[i]; q[2] = (q[2] + dt * q[3] * .35) % 1; A.pp[i * 3] = N.position.x + Math.cos(q[0] + t * .3) * (.25 + q[1]); A.pp[i * 3 + 1] = N.position.y + q[2] * A.T * 1.15; A.pp[i * 3 + 2] = N.position.z + Math.sin(q[0] + t * .3) * (.25 + q[1]); } A.pg.attributes.position.needsUpdate = true; }
      A.PS.material.opacity = a * .8; A.PS.visible = N.visible; if (a > .05 && d < bd) { bd = d; best = A; } }
    if (best) { lumA.position.copy(best.N.position); lumA.position.y += 1.2; lumA.intensity = 2.5 * best.a; } else lumA.intensity = 0; if (best && best.a > .6 && !vuAme) { vuAme = true; dire(78, "Ils sont toujours là… Ils veillent sur leur navire. N'ayez pas peur.", 5400); }
    /* les âmes qui parlent, vite fait, quand le robot s'approche : le commandant et la fillette */
    for (const [A, cle, txt, ms, nom, son] of [[AMES[0], "cmd", "Si seulement je l'avais vue plus tôt… cette montagne de glace, dans la nuit.", 5200, "Le commandant", "ame-commandant"], [AMES[6], "fille", "Vous avez vu ma maman ? Elle m'a dit de l'attendre ici… Elle va revenir, hein ?", 5800, "La petite fille", "ame-fillette"]])
      if (A && A.a > .6 && A.N.position.distanceTo(R) < 4.5 && (dits.has(78) || phase === "visite")) dire(cle, txt, ms, nom, son, (tf) => { A.partA = tf + 900; MOM = { A, t0: performance.now(), t1: tf + 3800 }; });
    /* (10.411) chaque âme a son moment : les dîneurs, le couple, le passager du couloir, l'orchestre — la caméra s'approche, la musique se tait presque,
       ils nous regardent un instant… puis s'élèvent et se dissolvent. Un seul moment à la fois, et jamais pendant que quelqu'un parle. */
    if (!MOM && now > occupe) for (const grp of GRP) { if (grp.fait) continue; const A = grp.m[0]; if (!A) continue; if (grp.m.some(B => B.a > .6 && B.N.position.distanceTo(R) < (grp.r || 5))) { grp.fait = true; const t0 = performance.now(); for (const B of grp.m) B.partA = t0 + 4300; MOM = { A, t0, t1: t0 + 6200, muet: true, fl: grp === GRP[1] ? "prom" : null }; break; } } };
  const GRP = [{ m: [AMES[1], AMES[2], AMES[3]].filter(Boolean) }, { m: [AMES[4], AMES[5]].filter(Boolean), r: 6 }, { m: [AMES[7]].filter(Boolean), r: 6 }, { m: [AMES[8], AMES[9], AMES[10]].filter(Boolean), r: 6 }];
  let uTA = 0;
  /* (10.411) le sas sous le Nautilus est créé dès le départ, trappe fermée : le créer en route (lumière, découpe de la coque) figeait l'image */
  const SAS1 = PRE && PRE.SAS1 ? PRE.SAS1 : nSasOuvert(NA); { const CV2 = []; G.traverse(o => { if (!o.visible) { CV2.push(o); o.visible = true; } }); SC.remove(G); try { M.rendu.compile(G, c, SC); } catch (e) {} SC.add(G); for (const o of CV2) o.visible = false; }   /* (10.418) on ne compile que l'épave (avec l'éclairage de la scène) : pas les matières de Notre-Dame, cachées pendant la plongée */
  // la musique (en attendant celle de l'exploration), l'horloge, les paroles
  nVoixPrime(); const mus = new Audio("sons/titanic-exploration.mp3"); mus.loop = true; mus.addEventListener("error", () => { if (!mus._repli) { mus._repli = true; mus.src = "sons/nautilus-retour.mp3"; mus.play().catch(() => {}); } }, { once: false }); nMusFondu(mus, 3000); mus.play().catch(() => {});
  /* (10.410) la visite guidée sur « The Sunken Ballroom », puis la promenade libre sur « Waltz of the Sunken Giant » */
  const musV = new Audio("sons/titanic-eau.mp3"); musV.loop = false; musV.preload = "auto"; let passeV = 0; musV.addEventListener("ended", () => { if (!musV.loop && passeV < 1) { passeV++; musV.currentTime = 0; musV.play().catch(() => {}); } });   /* (10.417) la musique passe deux fois pendant la visite */   /* (10.413) « Hymn to the Sea », dès la 6e seconde, pour toute l'exploration : la visite guidée, puis l'exploration libre, sans coupure */ let musCur = mus;
  const fondu = (a, ms) => { const v0 = a.volume, ta = performance.now(); const f = () => { const k = (performance.now() - ta) / ms; if (k >= 1) { try { a.pause(); } catch (e) {} return; } a.volume = v0 * (1 - k); requestAnimationFrame(f); }; f(); };
  let t0 = performance.now(); setTimeout(() => { voile.style.opacity = "0"; }, 300);
  let occupe = 0; const dits = new Set(), FILE = []; const dire = (cle, txt, ms, nom, son, fin) => { if (dits.has(cle) || (!nom && (phase === "visite" || finAuto))) return; dits.add(cle); FILE.push([txt, ms, nom, son, fin]); };
  const parler = (now) => { if (MOM && now > MOM.t1 + 500) { MOM = null; if (phase === "jeu" || phase === "visite") rbVis(true); } if (FILE.length && now > occupe && !MOM) { const [txt, ms, nom, son, fin] = FILE.shift(); occupe = now + ms + 600; if (fin) fin(now + ms + 300); stFilm(txt, ms, nom || "Capitaine Nemo");
      if (!son) nVoix(txt, null); else try { const vg = M.volumeGeneral ?? 1, v = new Audio("sons/titanic/" + son + ".mp3"); v.volume = Math.min(1, vg); v.play().catch(() => {}); } catch (e) {} } };   /* (10.415) la musique n'est jamais baissée, ni pour Nemo ni pour les âmes */
  // l'écran du pilote : la batterie, la profondeur, le Nautilus ; le joystick, monter et descendre
  const tab = ui("right:14px;top:14px;opacity:0;pointer-events:none;padding:8px 12px;border-radius:12px;background:rgba(10,18,22,.62);border:1px solid rgba(220,190,120,.5);color:#f1e3bd;font:600 13px/1.5 Lato,Arial,sans-serif;min-width:150px",
    "<div>🔋 <span style='display:inline-block;vertical-align:middle;width:90px;height:10px;border-radius:5px;background:#0008;border:1px solid #d8b060;overflow:hidden'><span id='tiBat' style='display:block;height:100%;width:100%;background:linear-gradient(90deg,#d84a2a,#e8c050,#7ad870)'></span></span></div><div id='tiProf'>⚓ 3 800 m</div><div id='tiNau'></div>");
  const batE = tab.querySelector("#tiBat"), nauE = tab.querySelector("#tiNau");
  const aide = ui("left:0;right:0;top:12px;text-align:center;font:600 clamp(12px,1.8vw,16px)/1.4 Lato,Arial,sans-serif;color:#fff;text-shadow:0 1px 4px #000;opacity:0;pointer-events:none", "🕹️ Joystick, Z Q S D ou les flèches : avancer et tourner · ▲ ▼, Espace ou Maj : monter, descendre<br>Entre dans l'épave par l'écoutille avant, le puits du grand escalier ou la cassure · ramène le robot sous la trappe du Nautilus pour remonter");
  const tact = matchMedia("(pointer:coarse)").matches || "ontouchstart" in window;
  const joy = ui("left:22px;bottom:22px;width:124px;height:124px;border-radius:50%;background:rgba(255,230,170,.16);border:2px solid rgba(255,220,150,.55);touch-action:none;opacity:0;pointer-events:none;display:" + (tact ? "block" : "none"), "<div style='position:absolute;left:37px;top:37px;width:50px;height:50px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ffe6a8,#b07a28);box-shadow:0 2px 8px #0008'></div>");
  const knob = joy.firstChild, JS = { x: 0, y: 0, id: null }, VB = { h: 0, b: 0 };
  const jm = (e) => { const r = joy.getBoundingClientRect(); let dx = e.clientX - r.left - 62, dy = e.clientY - r.top - 62; const l = Math.hypot(dx, dy); if (l > 50) { dx *= 50 / l; dy *= 50 / l; } JS.x = dx / 50; JS.y = dy / 50; knob.style.transform = `translate(${dx}px,${dy}px)`; };
  joy.addEventListener("pointerdown", e => { JS.id = e.pointerId; joy.setPointerCapture(e.pointerId); jm(e); e.preventDefault(); e.stopPropagation(); });
  joy.addEventListener("pointermove", e => { if (e.pointerId === JS.id) { jm(e); e.stopPropagation(); } });
  const jup = e => { if (e.pointerId === JS.id) { JS.id = null; JS.x = JS.y = 0; knob.style.transform = ""; } }; joy.addEventListener("pointerup", jup); joy.addEventListener("pointercancel", jup);
  const bV = (txt, bas, k) => { const b = ui(`right:22px;bottom:${bas}px;width:64px;height:64px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ffe6a8,#b07a28);color:#3a2408;font:900 26px/64px Lato,Arial,sans-serif;text-align:center;opacity:0;pointer-events:none;touch-action:none;user-select:none;box-shadow:0 2px 8px #0008;display:` + (tact ? "block" : "none"), txt);
    b.addEventListener("pointerdown", e => { VB[k] = 1; e.preventDefault(); e.stopPropagation(); }); const up = () => { VB[k] = 0; }; b.addEventListener("pointerup", up); b.addEventListener("pointercancel", up); b.addEventListener("pointerleave", up); return b; };
  const bH = bV("▲", 104, "h"), bB = bV("▼", 30, "b");
  const DR = { id: null, x: 0, y: 0, v: 0, vy: 0, t: -1e9 };
  const dDn = e => { if (JS.id === e.pointerId || joy.contains(e.target) || bH.contains(e.target) || bB.contains(e.target) || (e.target && e.target.closest && e.target.closest("button"))) return; DR.id = e.pointerId; DR.x = e.clientX; DR.y = e.clientY; }, dMv = e => { if (e.pointerId === DR.id) { DR.v -= (e.clientX - DR.x) * .007; DR.vy += (e.clientY - DR.y) * .005; DR.x = e.clientX; DR.y = e.clientY; DR.t = performance.now(); } }, dUp = e => { if (e.pointerId === DR.id) DR.id = null; };
  addEventListener("pointerdown", dDn, true); addEventListener("pointermove", dMv, true); addEventListener("pointerup", dUp, true);
  if (typeof ecouterClavier === "function") ecouterClavier();
  const entree = () => { let lx = JS.x, ly = JS.y, vz = VB.h - VB.b, rx = 0; const K = (typeof CLAV !== "undefined") ? CLAV : {};
    lx += (K.KeyD || K.ArrowRight ? 1 : 0) - (K.KeyA || K.KeyQ || K.ArrowLeft ? 1 : 0); ly += (K.KeyS || K.ArrowDown ? 1 : 0) - (K.KeyW || K.KeyZ || K.ArrowUp ? 1 : 0); vz += (K.Space || K.KeyR || K.PageUp ? 1 : 0) - (K.ShiftLeft || K.ShiftRight || K.KeyF || K.PageDown ? 1 : 0);
    try { for (const gp of (navigator.getGamepads ? navigator.getGamepads() : [])) if (gp && gp.axes && gp.axes.length >= 2) { const f = v => Math.abs(v) < .2 ? 0 : v; lx += f(gp.axes[0]); ly += f(gp.axes[1]); if (gp.axes.length >= 4) { rx += f(gp.axes[2]); vz -= f(gp.axes[3]); } if (gp.buttons) { if (gp.buttons[0] && gp.buttons[0].pressed) vz += 1; if (gp.buttons[1] && gp.buttons[1].pressed) vz -= 1; } break; } } catch (e) {}
    if (window.__titIn) [lx, ly, vz] = window.__titIn; return [Math.max(-1, Math.min(1, lx)), Math.max(-1, Math.min(1, ly)), Math.max(-1, Math.min(1, vz)), rx]; };
  // la mise en scène
  const HN = V3(-26, 27, 6), thN = .2, yawN = Math.PI / 2 + thN, NK = [[0, -78, 78, 30], [12, -50, 47, 17], [20, -31, 30.5, 8.5], [23, HN.x, HN.y, HN.z]];
  const nPosT = (t, out) => { let i = 0; while (i < NK.length - 2 && t >= NK[i + 1][0]) i++; const a = NK[i], b = NK[i + 1], u = sm(a[0], b[0], t); return out.set(a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * u); };
  let SAS = SAS1; const sasW = V3(0, 0, 0), sasL = () => { SAS.TR.getWorldPosition(sasW); return sasW.sub(OFF3); };
  const P = V3(0, 0, 0), Vv = V3(0, 0, 0), fwd = V3(0, 0, 1), Wv = V3(0, 0, 0), Wv2 = V3(0, 0, 0), cam = V3(0, 0, 0), vue = V3(0, 0, 0), avant = V3(0, 0, 0);
  let yaw = yawN, yawV = 0, cp = .28, dS = 4.4, phase = "intro", TJ = 31, tJeu = null, tRet = null, R0 = null, tPrec = 0, fini = false, bat = 1, quitte = false, z65 = null, tAuto = null; const DURB = 180;
  const finir = () => { if (fini) return; fini = true; try { MAL.stop(); VIG.remove(); } catch (e) {} for (const a of [mus, musV]) if (!a.paused) fondu(a, 2000); try { FL.remove(); VT.remove(); } catch (e) {}
    voile.style.transition = "opacity .9s"; voile.style.opacity = "1"; if (M.passerBtn) { M.passerBtn.remove(); M.passerBtn = null; }
    setTimeout(() => { for (const d of [tab, aide, joy, bH, bB, titre]) d.remove(); removeEventListener("pointerdown", dDn, true); removeEventListener("pointermove", dMv, true); removeEventListener("pointerup", dUp, true);
      if (SAS) { NA.remove(SAS.TR); SAS.sansClip(); } G.remove(RB); spot.intensity = 0; window.__titFin = true;
      const X = { W: { G }, NA, spot, fais, hemi, sun, fog0, far0, near0, sob0, FOG, fogC, voile, B1, B2, CACH, titanic: true }; retourNautilus(L, { ...o, mode: "titanic" }, X); }, 950); };
  const passer = () => { if (phase === "visite") { finVisite(); M.passerBtn = boutonPasser(passer); return; } if (phase === "intro") { const now = performance.now(), t = (now - t0) / 1000; if (t < TJ) t0 -= (TJ - t) * 1000; M.passerBtn = boutonPasser(passer); } else finir(); };
  M.passerBtn = boutonPasser(passer);
  const lampes = (k) => { RU.lampes(k); for (const S of SPR) { S.s.intensity = 160 * k; S.f.material.opacity = k; } lumR.intensity = 5 * k; };
  /* (10.409) la poussière, et un léger malaise : la vase en suspension dans les salles, les nuages que soulève le robot au ras du sol ;
     un grondement sourd, des grincements de tôle au loin, les projecteurs qui vacillent parfois, l'image qui s'assombrit sur les bords */
  const rnd = (a, b) => a + Math.random() * (b - a);
  const inW = (p) => (p.x > 12 && p.x < 36.2 && p.y > 5.2 && p.y < 13.7 && Math.abs(p.z) < 5) || (p.x > 30 && p.x < 140.2 && p.y > 5.2 && p.y < 7.8 && p.z > 4.5 && p.z < 7) || (p.x > 82 && p.x < 112 && p.y > 8.2 && p.y < 10.8 && Math.abs(p.z) < 11) || (p.x > 87 && p.x < 92 && p.y > 8 && p.y < 21 && Math.abs(p.z) < 3.2);
  const POU = (() => { const n = PEU ? 500 : 1100, pos = new Float32Array(n * 3), V = []; const zones = [[12, 36, 5.2, 13.7, -5, 5, .2], [30, 140, 5.2, 7.8, 4.5, 7, .3], [82, 112, 8.2, 10.8, -11, 11, .35], [87, 92, 8.2, 21, -3.2, 3.2, .15]];
      for (let i = 0; i < n; i++) { let r = Math.random(), Z = zones[0]; for (const z of zones) { if (r < z[6]) { Z = z; break; } r -= z[6]; } V.push([Z, rnd(Z[0], Z[1]), rnd(Z[2], Z[3]), rnd(Z[4], Z[5]), Math.random() * 6.3, .02 + Math.random() * .05]); }
      const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); const pts = new THREE.Points(g, new THREE.PointsMaterial({ size: .035, color: 0xb8aa90, transparent: true, opacity: .55, depthWrite: false, fog: true })); pts.frustumCulled = false; G.add(pts); POU_P = pts;
      return (t, dt) => { for (let i = 0; i < n; i++) { const q = V[i], Z = q[0]; q[2] -= q[5] * dt * .3; if (q[2] < Z[2]) q[2] = Z[3]; pos[i * 3] = q[1] + Math.sin(t * .2 + q[4]) * .3; pos[i * 3 + 1] = q[2]; pos[i * 3 + 2] = q[3] + Math.cos(t * .17 + q[4]) * .3; } g.attributes.position.needsUpdate = true; }; })();
  const NUA = (() => { const tx = new THREE.CanvasTexture(toile(64, 64, (x) => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(150,135,110,.55)"); g.addColorStop(1, "rgba(120,110,90,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); }));
      const L2 = Array.from({ length: 36 }, () => { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, transparent: true, opacity: 0, depthWrite: false, fog: true })); sp.visible = false; G.add(sp); return { sp, v: 0, age: 9 }; }); let k = 0, tE = 0;
      return (dt, p, vit, haut) => { tE -= dt; if (haut < 1.1 && vit > .4 && tE < 0) { tE = .12; const D = L2[k++ % L2.length]; D.age = 0; D.sp.visible = true; D.sp.position.set(p.x + rnd(-.3, .3), p.y - haut + .15, p.z + rnd(-.3, .3)); D.v = rnd(.15, .35); }
        for (const D of L2) { if (D.age > 4) { D.sp.visible = false; continue; } D.age += dt; const u = D.age / 4; D.sp.scale.setScalar(.4 + u * 2.4); D.sp.position.y += D.v * dt * (1 - u); D.sp.material.opacity = .7 * Math.sin(Math.min(1, u * 4) * Math.PI / 2) * (1 - u); } }; })();
  const VIG = ui("inset:0;pointer-events:none;opacity:0;transition:opacity 2.5s;background:radial-gradient(ellipse at center,rgba(0,0,0,0) 45%,rgba(0,8,14,.75) 100%)", "");
  const MAL = (() => { let ac = null, gM = null, prochain = 6; try { ac = new (window.AudioContext || window.webkitAudioContext)(); gM = ac.createGain(); gM.gain.value = 0; gM.connect(ac.destination);
      for (const f of [38, 38.6, 57]) { const o = ac.createOscillator(), g = ac.createGain(); o.type = "sine"; o.frequency.value = f; g.gain.value = f > 50 ? .12 : .35; o.connect(g).connect(gM); o.start(); }
      const nb = ac.createBuffer(1, ac.sampleRate * 3, ac.sampleRate), d = nb.getChannelData(0); let b = 0; for (let i = 0; i < d.length; i++) { b = (b + .02 * (Math.random() * 2 - 1)) / 1.02; d[i] = b * 3.5; }
      const ns = ac.createBufferSource(); ns.buffer = nb; ns.loop = true; const lp = ac.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 160; const gn = ac.createGain(); gn.gain.value = .5; ns.connect(lp).connect(gn).connect(gM); ns.start(); } catch (e) { ac = null; }
    const grince = () => { if (!ac) return; const tt = ac.currentTime, o = ac.createOscillator(), bp = ac.createBiquadFilter(), g = ac.createGain(), f0 = rnd(70, 140); o.type = "sawtooth"; o.frequency.setValueAtTime(f0, tt); o.frequency.linearRampToValueAtTime(f0 * rnd(.6, .8), tt + 2.2); bp.type = "bandpass"; bp.frequency.value = f0 * 3; bp.Q.value = 9;
      g.gain.setValueAtTime(0, tt); g.gain.linearRampToValueAtTime(.05 * (M.volumeGeneral ?? 1), tt + .5); g.gain.linearRampToValueAtTime(0, tt + 2.4); const pn = ac.createStereoPanner ? ac.createStereoPanner() : null; if (pn) pn.pan.value = rnd(-.8, .8); o.connect(bp).connect(g); (pn ? g.connect(pn) : g).connect(ac.destination); o.start(tt); o.stop(tt + 2.5); };
    return { maj: (dt, dedans) => { if (!ac) return; if (ac.state === "suspended") ac.resume().catch(() => {}); const cible = (dedans ? .16 : .07) * (M.volumeGeneral ?? 1); gM.gain.value += (cible - gM.gain.value) * Math.min(1, dt * .8); prochain -= dt * (dedans ? 1.6 : 1); if (prochain < 0) { prochain = rnd(9, 22); grince(); } },
      stop: () => { try { if (ac) { const g = gM.gain; g.setTargetAtTime(0, ac.currentTime, .4); setTimeout(() => ac.close().catch(() => {}), 1500); } } catch (e) {} } }; })();
  let fliT = 12, fliK = 1;
  /* (10.410) LA VISITE GUIDÉE, calée sur « The Sunken Ballroom » (178 s) : 0-23 l'étrave et l'ancre, dans le calme ; 24-48 l'écoutille, la cale, puis le grand couloir à toute allure ;
     49-53 le silence : on s'arrête dans le noir, les projecteurs vacillent ; 54 LE FLASH : la salle à manger redevient celle d'avril 1912, le temps de la grande vague de musique ;
     102 retour au fond de la mer, la fillette sur les marches ; 108-131 l'apogée : on monte par le puits du grand escalier jusqu'à l'orchestre, puis au commandant ;
     132-178 la fin douce : on s'élève au-dessus de l'épave, et Nemo vous laisse les commandes. */
  let tVis = 0, flashOn = null, flashFait = 0;
  const TVF = 238, VL = TVF / 355.4, tVisite = (t) => (window.__titForceT == null && musV.duration > 0 && (musV.ended || passeV > 0 || (!musV.paused && musV.currentTime > .05))) ? (musV.ended && passeV > 0 ? TVF : (passeV * musV.duration + (musV.ended ? musV.duration : musV.currentTime)) / (2 * musV.duration) * TVF) : (t - tVis) * VL;   /* (10.417) la visite suit la musique : le robot regagne le Nautilus à sa dernière note */   /* (10.415) la visite va doucement : un peu plus de la moitié de son allure d'avant (la musique tourne librement) */
  const BRK = V3(146, 21, 0), TAB = V3(96.6, 9.2, -6.2), FIL = V3(91.4, 9.3, .3), ORCH = V3(95.6, 21.3, 6.2), CMDT = V3(62.1, 21.4, -1.1);
  const KV = [[0, -23.45, 22.03, 5.48], [7, -7, 16, 4], [12, 7.5, 9.6, 9.5], [15, 10, 17.5, 10.5], [18, 15, 18.2, 6], [21, 21.25, 17.2, 0], [25, 21.25, 12.2, 0], [28, 26, 7.5, 0], [30.5, 33, 7.5, 0], [32, 33.2, 7, 4], [33.5, 33.2, 6.5, 5.75],
    [48, 100, 6.5, 5.75], [50, 109.5, 6.5, 5.75], [52.6, 109.5, 6.55, 5.75], [54, 109.5, 9.5, 5.75], [60, 104.5, 9.6, 2.9], [68, 99.5, 9.6, -2.9], [72, 96.6, 9.65, -3.2, TAB], [78, 96.6, 9.65, -3.2, TAB],
    [84, 101, 9.6, -9.4], [90, 85.6, 9.6, -9.4], [92, 83.6, 9.6, -9], [94.5, 83.5, 9.6, -2.5], [96.5, 84.5, 9.6, 3.6], [99.5, 93.6, 9.6, 3.6], [100.5, 93.6, 9.6, 2.6, FIL], [105.8, 93.6, 9.6, 2.6, FIL],
    [106.6, 90, 10.6, 2.4], [107.5, 90, 11.2, 0], [114, 90, 21.8, 0], [118, 92.3, 21.9, 6.2, ORCH], [122.5, 92.3, 21.9, 6.2, ORCH],
    /* (10.415) par l'arrière jusqu'à la cassure, puis on redescend par le puits de l'escalier dans le pont promenade, qu'on longe jusqu'à l'avant */
    [127, 112, 23.5, 6.5], [132, 132, 24, 4], [135, 137, 23.2, 0, BRK], [138, 137, 23.2, 0, BRK], [143, 112, 23, 1.5], [147, 89.5, 21.6, 1.2], [150, 89.6, 18.4, 0], [153, 89.6, 18.4, 6.5], [156, 89.6, 18.4, 11.3], [159, 86.5, 18.4, 11.3], [175, 63, 18.4, 11.3], [178, 61.2, 18.65, 10.3], [180, 58.8, 18.65, 10.3], [183, 58, 22.8, 3],
    [185, 60.5, 23.5, -2.2], [186.5, 59.3, 22.4, -2.2, CMDT], [192, 59.3, 22.4, -2.2, CMDT],
    [201, 52, 26, -6], [213, 30, 28, 10], [223, 14, 22, 12, V3(2, 15, 0)], [227, 14, 22, 12, V3(2, 15, 0)], [233, 0, 23, 9], [238, -24.82, 23.2, 5.76]];   /* (et il regagne la trappe du Nautilus) */
  const CV = new THREE.CatmullRomCurve3(KV.map(k => V3(k[1], k[2], k[3])), false, "centripetal"), NKV = KV.length;
  const segV = (tv) => { let i = 0; while (i < NKV - 2 && tv >= KV[i + 1][0]) i++; let f = Math.max(0, Math.min(1, (tv - KV[i][0]) / (KV[i + 1][0] - KV[i][0])));
    const arret = (j) => j >= 0 && j < NKV - 1 && KV[j][1] === KV[j + 1][1] && KV[j][2] === KV[j + 1][2] && KV[j][3] === KV[j + 1][3]; const a0 = arret(i - 1) || i === 0, a1 = arret(i + 1);
    if (a0 && a1) f = f * f * (3 - 2 * f); else if (a0) f = f * f * (2 - f) * .5 + f * .5; else if (a1) f = f * (1 + (1 - f)) * .5 + f * .5; return [i, f]; };
  /* (10.412) la courbe arrondit les virages, mais ne s'écarte jamais de plus de 20 cm de la ligne droite vérifiée entre deux étapes (elle débordait dans le mur du couloir) */
  const RvL = V3(0, 0, 0), RvD = V3(0, 0, 0);
  const routeV = (tv, out) => { const [i, f] = segV(tv), A = KV[i], B = KV[Math.min(NKV - 1, i + 1)]; RvL.set(A[1] + (B[1] - A[1]) * f, A[2] + (B[2] - A[2]) * f, A[3] + (B[3] - A[3]) * f); CV.getPoint((i + f) / (NKV - 1), out); RvD.subVectors(out, RvL); if (RvD.length() > .2) RvD.setLength(.2); return out.copy(RvL).add(RvD); };
  window.__titRoute = (tv) => routeV(tv, V3(0, 0, 0)).toArray();
  const Rv1 = V3(0, 0, 0), Rv2 = V3(0, 0, 0);
  const lookV = (tv) => { const [i] = segV(tv), K = KV[i], K2 = KV[i + 1]; const cib = (K2 && K2[4] && tv > K2[0] - 1.5) ? K2[4] : K[4]; if (cib) return Math.atan2(cib.x - P.x, cib.z - P.z);
    routeV(tv + .4, Rv1); Rv1.sub(P); Rv1.y = 0; return Rv1.lengthSq() > .004 ? Math.atan2(Rv1.x, Rv1.z) : null; };
  // le flash : un éclair blanc, et la salle d'avant le naufrage ; un second éclair, et l'épave revient
  const FL = ui("inset:0;pointer-events:none;opacity:0;background:#fff8e8;z-index:45", ""), VT = ui("left:14px;top:14px;opacity:0;pointer-events:none;padding:6px 12px;border-radius:12px;background:rgba(10,18,22,.62);border:1px solid rgba(220,190,120,.5);color:#f1e3bd;font:italic 600 13px Georgia,serif", "⚓ Visite guidée du capitaine Nemo");
  const eclair = (k = 1, ms = 1600) => { FL.style.transition = "none"; FL.style.opacity = String(k); void FL.offsetWidth; FL.style.transition = "opacity " + ms + "ms ease-out"; FL.style.opacity = "0"; };
  /* (10.412) trois souvenirs : le salon, le grand escalier, le pont promenade (au jour : brume claire) */
  const FLG = { salle: E.S19, esc: E.S12, prom: E.SPR, pont: E.SPT, proue: E.SPQ }, FLX = { salle: [.006, 0x2a1d14], esc: [.006, 0x2a1d14], prom: [.004, 0x9fbccc], pont: [.0018, 0xdce4ea], proue: [.0018, 0xdce4ea] };
  const fl1912 = (on, k = "salle") => { const key = on ? k : null; if (key === flashOn) return; if (flashOn) FLG[flashOn].visible = false; flashOn = key; eclair(key ? .85 : .5, key ? 450 : 300); if (key) FLG[key].visible = true; E.S19.userData.lum(!!key);
    for (const m of E.H1912) m.visible = !key; NEI.visible = !key; if (POU_P) POU_P.visible = !key; if (AMES[1] && AMES[1].lie) AMES[1].lie.userData.cache1912 = !!key;
    FOG.density = key ? FLX[key][0] : .017; FC.setHex(key ? FLX[key][1] : 0x125a80); }; window.__titFl = fl1912;
  /* (10.411) le souvenir est furtif : trois éclairs sur le grand coup de la musique, la salle de 1912 apparaît… disparaît… réapparaît, puis l'épave revient */
  const VL1 = 238 / 355.4, bur = (t0, L, k) => L.map(([a, b]) => [t0 + a * VL1, t0 + b * VL1, k]), SOUV = [...bur(15.4, [[0, 1.4], [2.0, 2.6], [3.2, 3.5]], "proue"), ...bur(54, [[0, 1.3], [1.9, 2.5], [3.1, 3.4]], "salle"), ...bur(86.5, [[0, 1.2], [1.8, 2.2]], "salle"), ...bur(108.7, [[0, 1.1], [1.6, 1.9]], "esc"), ...bur(147.6, [[0, 1.4], [2.0, 2.6], [3.2, 3.5]], "esc"), ...bur(124.6, [[0, 1.4], [2.0, 2.6], [3.2, 3.5]], "pont"), ...bur(128.6, [[0, 1.2], [1.8, 2.2]], "pont"), ...bur(161, [[0, 1.4], [2.0, 2.6], [3.2, 3.5]], "prom"), ...bur(169.5, [[0, 1.2], [1.8, 2.2]], "prom")];   /* (10.417) plus de souvenirs : le salon une seconde fois, le puits de l'escalier vu d'en haut, le pont promenade */   /* (les éclairs gardent leur durée réelle, furtive) */
  const majFlash = (tv) => { if (flashFait === 2) return; const s2 = SOUV.find(([a, b]) => tv >= a && tv < b), k = s2 ? s2[2] || "salle" : null; if (k !== flashOn) fl1912(!!k, k); };
  /* (10.412) en solo : la première fois qu'on entre dans le salon, dans le puits du grand escalier ou sur le pont promenade (ou quand le couple s'y promène), le souvenir passe — trois éclairs */
  const zVu = new Set(), BUR = [[.2, 1.4], [1.9, 2.5], [3.0, 3.3]]; let zK = null, zT = 0;
  const ZON = [["salle", p => p.x > 82.5 && p.x < 111.5 && p.y > 8.2 && p.y < 10.8 && Math.abs(p.z) < 10.5], ["esc", p => p.x > 87 && p.x < 92 && p.y > 11.4 && p.y < 20 && Math.abs(p.z) < 3.2], ["prom", p => p.x > 61 && p.x < 131 && p.y > 17 && p.y < 20 && Math.abs(p.z) > 9.7 && Math.abs(p.z) < 13], ["proue", p => p.x > 1 && p.x < 36 && p.y > 14.2 && p.y < 18], ["pont", p => p.x > 60 && p.x < 126 && p.y > 20.5 && p.y < 24 && Math.abs(p.z) > 4.8 && Math.abs(p.z) < 13.3]];
  const majZones = (now) => { if (phase === "intro" || (phase === "visite" && !zK && !(MOM && MOM.fl))) return; if (!zK) { if (MOM && MOM.fl && !zVu.has(MOM.fl)) { zVu.add(zK = MOM.fl); zT = MOM.t0 + 1200; } else if (phase === "jeu") for (const [k, f] of ZON) if (!zVu.has(k) && f(P)) { zVu.add(zK = k); zT = now; break; } } if (!zK) return;
    const d = (now - zT) / 1000; if (d < 0) return; const on = BUR.some(([a, b]) => d >= a && d < b); if (on !== !!flashOn) fl1912(on, zK); if (d > 3.5) { if (flashOn) fl1912(false); zK = null; } };
  // les plans de la visite (sinon, la caméra suit le robot)
  const camV = (tv, t) => { const S = (a, b) => tv >= a && tv < b; const vu = (x, y, z, X, Y, Z) => { cam.set(x, y, z); vue.set(X, Y, Z); };
    if (S(7, 13)) { cam.set(1, 12.5, 17.5); vue.copy(P); M.cine.fov = [50, 62]; }
    else if (S(15, 20.5)) { const u = sm(15, 20.5, tv); vu(15.5 - u * 2, 20.6 - u * .6, 6.8 - u * .8, 2, 14.6, 0); M.cine.fov = [54, 66]; }   /* (10.418) la proue, vue de l'arrière et d'en haut */
    else if (S(20.5, 25.5)) { cam.set(24.6, 19.8, 3.6); vue.copy(P); }
    else if (S(49, 54)) { cam.set(105.4, 6.0, 5.3); vue.copy(P); M.cine.fov = [52, 64]; }
    else if (S(54, 62)) { const u = sm(54, 62, tv); vu(110.9 - u * 1.2, 10.45, -10.2 + u * .6, 97 + u * 4, 9.2, 0); M.cine.fov = [62, 74]; }
    else if (S(72, 78)) { const u = sm(72, 78, tv); vu(99.1 - u * .5, 10.05, -6.0 - u * .2, 96.6, 9.2, -6.2); M.cine.fov = [50, 62]; }
    else if (S(100.5, 105.8)) { vu(95.0, 10.2, -.9, 91.8, 9.4, 1.4); M.cine.fov = [50, 62]; }
    else if (S(107.5, 114)) { cam.set(91.7, 9.6, -2.75); vue.copy(P); M.cine.fov = [60, 72]; }
    else if (S(124, 128.3)) { const u = sm(124, 128.3, tv); vu(95 + u * 7, 22.3, 9.2, 165, 26, 5.5); M.cine.fov = [58, 70]; }
    else if (S(128.3, 131)) { const u = sm(128.3, 131, tv); vu(84 - u * 2.5, 22.2, 10.4, 58, 22.6, 6.2); M.cine.fov = [56, 68]; }   /* (vers l'avant : les quartiers des officiers et la barrière) */   /* (10.418) le pont des embarcations, à hauteur d'homme, vers l'arrière */
    else if (S(133.5, 139)) { const u = sm(133.5, 139, tv); vu(133.5 + u * 1.5, 25.6 - u * .6, 7.2 - u * 1.2, 141, 21.5, 0); M.cine.fov = [52, 64]; }   /* (la cassure, vue de l'arrière du pont des embarcations) */
    else if (S(114, 123)) { const a = Math.PI * .95 + (tv - 114) * .32; vu(ORCH.x + Math.cos(a) * 6.2, 23.4 + Math.sin(tv * .4) * .4, ORCH.z + Math.sin(a) * 6.2, ORCH.x - .6, 21.2, ORCH.z); M.cine.fov = [52, 64]; }
    else if (S(84, 99.5)) { const z = P.z < 0 ? 3.6 : -3.6; vu(P.x + 1.2, P.y + .9, P.z + z, P.x - .8, P.y + .2, P.z); M.cine.fov = [56, 68]; }
    else if (S(186.5, 192.5) && AMES[0]) { const q = AMES[0].N.position, u = sm(186.5, 192.5, tv); vu(q.x - 1.5 - u * .4, q.y + 1.5, q.z - 1.5 - u * .3, q.x, q.y + 1.15, q.z); M.cine.fov = [46, 58]; }
    else if (S(192.5, 240)) { const a = -2.3 + (tv - 192.5) * .05, k = sm(192.5, 205, tv); cam.copy(P).add(Rv2.set(Math.cos(a) * (3 + 7 * k), 1 + 4 * k, Math.sin(a) * (3 + 7 * k))); vue.copy(P).lerp(Rv2.set(4, 15, 0), .35 * k); M.cine.fov = [52, 64]; } };
  /* (10.411) les moments poignants : quand le commandant ou la fillette parlent, tout s'arrête — la musique s'efface presque, la caméra s'approche
     doucement de leur visage, leur halo s'avive ; à la fin de leur phrase, ils s'élèvent et se dissolvent dans la lumière, et la caméra les regarde partir */
  const Mq = V3(0, 0, 0), Md = V3(0, 0, 0);
  const camMom = (now) => { if (!MOM) return; const vg = Math.min(1, M.volumeGeneral ?? 1); if (now > MOM.t1) { MOM = null; rbVis(true); VIG.style.transition = "opacity 2.5s"; return; } const A = MOM.A, q = A.N.position, u = Math.min(1, (now - MOM.t0) / (MOM.t1 - MOM.t0)), e = u * u * (3 - 2 * u), T = A.T || 1.7;
    // (des places de caméra choisies à la main, libres de tout mur : de trois quarts face, à hauteur de leur regard)
    const up = (A.parti || 0), f = 1 - e * .25; let L, C;
    if (A === AMES[6]) { L = [q.x, q.y + .7 + up * .15, q.z]; C = [q.x + 2.0, q.y + .84, q.z + 1.5]; }
    else if (A === AMES[0]) { L = [q.x, q.y + 1.15 + up * .15, q.z]; C = [q.x - 1.5, q.y + 1.5, q.z - 1.5]; }
    else if (A === AMES[1]) { L = [96.6, 9.25 + up * .2, -6.2]; C = [99.1, 10.05, -6.0]; }
    else if (A === AMES[4]) { const m = AMES[5] ? AMES[5].N.position : q; L = [(q.x + m.x) / 2, q.y + 1.1 + up * .2, (q.z + m.z) / 2]; C = [L[0] - 3.2, q.y + 1.6, L[2] - .9]; }
    else if (A === AMES[7]) { L = [q.x, q.y + 1.05 + up * .2, q.z]; C = [q.x + 2.8, q.y + 1.3, q.z - .6]; }
    else { L = [95.3, 21.4 + up * .2, 6.2]; C = [96.8, 23.4, .1]; }
    const kIn = Math.min(1, (now - MOM.t0) / 1600, (MOM.t1 - now) / 1300), kk = kIn * kIn * (3 - 2 * kIn); Mq.set(L[0] + (C[0] - L[0]) * f, L[1] + (C[1] - L[1]) * f, L[2] + (C[2] - L[2]) * f);
    cam.lerp(Mq, kk); vue.lerp(Md.set(L[0], L[1], L[2]), kk); rbVis(RB.position.distanceTo(cam) > 1.4 && RB.position.distanceTo(Md) > .9); M.cine.fov = [46, 56]; VIG.style.transition = "opacity .8s"; VIG.style.opacity = "1"; };
  // fin de la visite : la musique change, on prend les commandes
  const finVisite = (muet) => { if (phase !== "visite") return; phase = "jeu"; tJeu = tCur; batAj = 0; if (flashOn) fl1912(false); flashFait = 2; VT.style.opacity = "0";
    for (const d of [tab, aide, joy, bH, bB]) d.style.opacity = "1"; joy.style.pointerEvents = bH.style.pointerEvents = bB.style.pointerEvents = "auto"; setTimeout(() => { aide.style.opacity = "0"; }, 10000);
    musV.loop = true; if (!muet) { if (musV.paused) { musV.currentTime = 0; musV.play().catch(() => {}); } musV.volume = Math.min(1, M.volumeGeneral ?? 1); musCur = musV; dire(81, "À vous, maintenant. Explorez librement… mais surveillez les batteries.", 5200); } };
  let tCur = 0, finAuto = false;
  const plan = (L2, t) => { let i = 0; while (i < L2.length - 1 && t >= L2[i + 1].t) i++; const Pq = L2[i], tb = i < L2.length - 1 ? L2[i + 1].t : TJ, u = Math.min(1, Math.max(0, (t - Pq.t) / (tb - Pq.t))); return [Pq, u * u * (3 - 2 * u)]; };
  const PLI = [   // les plans de la descente (positions dans le repère de l'épave)
    { t: 0, f: (t, e) => [NA.position.clone().add(Wv.set(10 - 3 * e, -3 + 2 * e, 16)), NA.position.clone()], fov: [50, 62] },
    { t: 8, f: (t, e) => [NA.position.clone().add(Wv.set(-15 + 3 * e, 6 - e, -10)), NA.position.clone().add(Wv.set(26, -15, -2))], fov: [52, 64] },
    { t: 14, f: (t, e) => [V3(-17 + 3.5 * e, 5 + 1.5 * e, -12 + 2.5 * e), V3(6, 12.5, 1)], fov: [44, 56] },
    { t: 22, f: (t, e) => { const s = sasL(); return [s.clone().add(Wv.set(-4 + e, -4.6 + .6 * e, 4.6 - .6 * e)), s.clone().add(Wv.set(0, -.6, 0))]; }, fov: [50, 62] },
    { t: 26.5, f: (t, e) => { const r = RB.position; return [r.clone().add(Wv.set(-2.6 + 1.2 * e, -.4 + .6 * e, 2.2 + .6 * e)), r.clone().add(Wv.set(1.5 * e, 0, 0))]; }, fov: [52, 64] }];
  let batAj = 0, tjV = 0; window.__titE = E; window.__titBat = (v) => { batAj = (1 - v) * DURB - tjV; }; window.__titDbg = () => ({ phase, s: sasL().toArray().map(v => +v.toFixed(2)), P: P.toArray().map(v => +v.toFixed(2)), bat: +bat.toFixed(3), yaw: +yaw.toFixed(2), nCol: E.nCol, dits: [...dits], mom: !!MOM });
  M.cine = { gel: true, fov: [50, 62], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, t = window.__titForceT != null ? window.__titForceT : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now; tCur = t; majZones(now);
      if (!M || M.L !== L) { finir(); return; } parler(now);
      if (SAS) SAS.majClip();
      // ---------- I. la descente, la proue, la trappe, le robot qui sort
      if (phase === "intro") {
        if (t < 23) { nPosT(t, NA.position); NA.rotation.set(0, .62 - .42 * sm(4, 22, t), .16 * (1 - sm(14, 23, t))); U.anime(t * 1.6); } else { NA.position.copy(HN); NA.position.y += Math.sin(t * .5) * .12; NA.rotation.set(0, thN, Math.sin(t * .4) * .012); U.anime(t * .5); }
        const sN = sm(13, 16, t); spot.intensity = 220 * sN; fais.visible = sN > .01; fais.material.opacity = .05 * sN; FOG.density = .017 - .003 * sm(12, 18, t);
        titre.style.opacity = t > 3 && t < 10 ? "1" : "0";
        if (t > 2.5) dire(61, "Plus un rayon de soleil… Ce qui tombe autour de nous, c'est la neige marine.", 5600); if (t > 11) dire(62, "Trois mille huit cents mètres. Nous y sommes.", 3200); if (t > 16.5) dire(63, "Regardez… la proue.", 2600); if (t > 23) dire(64, "J'ouvre la trappe. Le robot est à vous.", 3200);
        if (t > 21.5 && !SAS) { SAS = nSasOuvert(NA); }
        if (SAS) { const ouv = sm(23.5, 25.5, t); SAS.PT.rotation.z = -1.9 * ouv; SAS.LT.intensity = 6 * ouv; const s = sasL(); rbVis(t > 23.6); RB.rotation.set(0, yawN, 0);
          const dn = sm(26, 28.4, t), av = sm(29, 31, t); RB.position.set(s.x, s.y + .5 - 3 * dn, s.z); fwd.set(Math.sin(yawN), 0, Math.cos(yawN)); RB.position.addScaledVector(fwd, 1.4 * av); RB.position.y -= .3 * av; RB.rotation.x = .1 * Math.sin(av * Math.PI);
          lampes(sm(28.4, 29.6, t)); for (const h of RU.HEL) h.rotation.z += dt * (dn > 0 && dn < 1 || av > 0 ? 18 : 2); }
        const [Pq, e] = plan(PLI, t), [A, Vq] = Pq.f(t, e); cam.copy(A); vue.copy(Vq); M.cine.fov = Pq.fov;
        if (t >= TJ) { tJeu = t; P.copy(RB.position); yaw = yawN; Vv.set(0, 0, 0); B1.style.height = "0"; B2.style.height = "0"; dS = 3;
          if (window.__titSansVisite) { phase = "visite"; finVisite(true); } else { phase = "visite"; tVis = t; tab.style.opacity = "1"; VT.style.opacity = "1"; fondu(mus, 2500); passeV = 0; musV.currentTime = 0; musV.volume = Math.min(1, M.volumeGeneral ?? 1); musV.play().catch(() => {}); musCur = musV; } } }
      // ---------- II. le pilotage
      else if (phase === "jeu" || phase === "auto" || phase === "visite") { const tj = t - tJeu, vis = phase === "visite", tv = vis ? tVisite(t) : 0; if (vis) { batAj = -tj; if (tv >= KV[KV.length - 1][0]) { finAuto = true; finVisite(true); phase = "rentre"; tRet = t; R0 = P.clone(); bat = 1; FILE.length = 0; }   /* (10.416) la visite finie, le robot rentre au Nautilus, sans un mot */ } NA.position.copy(HN); NA.position.y += Math.sin(t * .5) * .12; NA.rotation.set(0, thN, Math.sin(t * .4) * .012); U.anime(t * .5); spot.intensity = 220; fais.material.opacity = .05;
        tjV = tj; bat = Math.max(0, 1 - (tj + batAj) / DURB); batE.style.width = (bat * 100).toFixed(1) + "%"; const s = sasL();
        { const dedans = inW(P); POU(t, dt); MAL.maj(dt, dedans); VIG.style.opacity = dedans ? "1" : ".45"; NUA(dt, P, Vv.length(), P.y - E.sol(P.x, P.z) > 20 ? 99 : Math.min(P.y - E.sol(P.x, P.z), dedans ? (P.x > 82 && P.x < 112 && P.y < 11 ? P.y - 8.2 : P.x < 36 ? P.y - 5.2 : P.y - 5.2) : 99));
          fliT -= dt * (dedans ? 1.5 : .6); if (fliT < 0) { fliT = rnd(14, 30); fliK = 0; } fliK = Math.min(1, fliK + dt * .9); }
        let [lx, ly, vz, rx] = phase === "auto" ? [0, 0, 0, 0] : entree(); if (MOM && !vis) { lx = ly = vz = 0; Vv.multiplyScalar(Math.max(0, 1 - dt * 3)); } if (vis) { lx = ly = vz = 0; const P0 = Wv2.copy(P); routeV(tv, P); Vv.subVectors(P, P0).divideScalar(Math.max(dt, .001)); const cible = lookV(tv); if (cible != null) { const dy = Math.atan2(Math.sin(cible - yaw), Math.cos(cible - yaw)); yaw += dy * Math.min(1, dt * 1.8); } yawV = 0; fwd.set(Math.sin(yaw), 0, Math.cos(yaw)); majFlash(tv); }
        if (vis) { RB.position.copy(P); RB.rotation.set(0, yaw, 0); for (const h of RU.HEL) h.rotation.z += dt * 18; } else { if (window.__titP) { P.fromArray(window.__titP); yaw = window.__titYaw ?? yaw; window.__titP = null; Vv.set(0, 0, 0); }
        yawV += (-lx * 1.35 - yawV) * Math.min(1, dt * 4); yaw += yawV * dt; const th = -ly; fwd.set(Math.sin(yaw), 0, Math.cos(yaw)); if (vis) { } else {
        Wv.copy(fwd).multiplyScalar(th * (th > 0 ? 3.4 : 1.8)); Wv.y = vz * 1.8; Vv.lerp(Wv, Math.min(1, dt * 1.5)); P.addScaledVector(Vv, dt); Wv2.copy(P);
        if (E.pousser(P, .38)) { Wv2.subVectors(P, Wv2); const l = Wv2.length(); if (l > 1e-6) { Wv2.divideScalar(l); const vn = Vv.dot(Wv2); if (vn < 0) Vv.addScaledVector(Wv2, -vn); } }
        P.x = Math.max(-60, Math.min(205, P.x)); P.z = Math.max(-45, Math.min(45, P.z)); P.y = Math.min(45, P.y); }
        RB.position.copy(P); RB.rotation.set(th * .07 - Vv.y * .08, yaw, -yawV * .22); for (const h of RU.HEL) h.rotation.z += dt * (5 + 24 * Math.abs(th) + 10 * Math.abs(vz) + 8 * Math.abs(lx)); if (Math.random() < (Math.abs(th) + Math.abs(vz) * .6) * dt * 30) { for (const h of RU.HEL) if (Math.random() < .5) { h.getWorldPosition(Wv2); bulle(Wv2.sub(OFF3)); } } } RU.balise.material.color.setHex((t * 1.2) % 1 < .12 ? 0xff4020 : 0x401008);
        if (flashOn || (vis && tv > 49 && tv < 54)) fliK = flashOn ? 1 : Math.min(fliK, .3 + .3 * Math.sin(t * 7)); lampes((phase === "auto" ? Math.max(.25, 1 - (t - tAuto)) : bat < .1 ? .55 + .45 * Math.abs(Math.sin(t * 9)) * (Math.random() < .9 ? 1 : .3) : 1) * (fliK < 1 ? .35 + .65 * Math.abs(Math.sin(fliK * 31)) * (fliK > .6 ? 1 : Math.random() < .5 ? 1 : .2) : 1));
        // le Nautilus : où il est
        const dN = P.distanceTo(s); Wv.subVectors(s, P); const ang = Math.atan2(Wv.x, Wv.z) - (yaw + DR.v); nauE.innerHTML = `<span style="display:inline-block;transform:rotate(${(-ang * 180 / Math.PI).toFixed(0)}deg)">⬆</span> Nautilus ${dN.toFixed(0)} m`;
        if (dN > 6) quitte = true;
        // les paroles, selon l'endroit
        if (P.x < 15 && P.distanceTo(Wv.set(4, 15, 0)) < 15) { dire(65, "La proue… Les rambardes sont encore là, couvertes de rouille.", 5300); if (z65 == null) z65 = t; }
        if ((z65 != null && t > z65 + 9) || (P.x < 60 && Math.abs(Math.abs(P.z) - E.demi(Math.max(0, P.x), P.y)) < 5 && P.y < 14)) dire(66, "Ces stalactites rousses, ce sont des « rusticles » : des bactéries qui dévorent le fer, lentement.", 6900);
        if (P.distanceTo(E.ANC) < 7) dire(67, "L'ancre de bâbord, toujours à sa place depuis plus d'un siècle.", 4600);
        if (P.distanceTo(E.TEL) < 6.5) dire(69, "La passerelle… Il ne reste du gouvernail de commande que cette colonne de bronze.", 5600);
        if (P.distanceTo(E.ESC) < 7.5) dire(68, "Ici s'élevait le grand escalier, sous sa verrière. Il n'en reste qu'un puits ouvert.", 5800);
        if (P.x > 62 && P.x < 132 && P.y > 17 && P.y < 20 && Math.abs(P.z) > 3.2 && Math.abs(P.z) < 9.4) dire(70, "Des cabines. Un lit de fer, des fenêtres… C'était la vie de quelqu'un.", 5700);
        const dans = (B) => P.x > B[0] && P.x < B[1] && P.y > B[2] && P.y < B[3] && P.z > B[4] && P.z < B[5];
        if (dans(E.CAL)) dire(77, "La cale avant… Des caisses, des malles, tout ce que l'on emportait vers l'Amérique.", 5600);
        if (dans(E.COU)) dire(76, "Le grand couloir de l'équipage. Il traversait tout le navire, de l'avant à l'arrière.", 5900);
        if (dans(E.DIN) && !flashOn) dire(75, "La salle à manger des premières classes… Les vitraux ont résisté à tout.", 5200);
        if (P.x > 128 && !dans(E.COU)) dire(71, "Le navire s'est brisé en deux. La poupe repose à six cents mètres d'ici, au milieu des débris.", 6400);
        if (bat < .07 && !finAuto) { dire(72, "Les batteries du robot faiblissent. Ramenez-le vers la trappe.", 4400); aide.innerHTML = "🔋 Batterie faible : ramène le robot sous la trappe du Nautilus"; aide.style.opacity = "1"; }
        if (phase === "jeu" && bat <= 0) { phase = "auto"; tAuto = t; voile.style.transition = "opacity 1s"; voile.style.opacity = "1"; }
        if (phase === "auto" && t > tAuto + 1.2) { P.copy(s).add(Wv.set(0, -3, 0)).addScaledVector(fwd.set(Math.sin(yaw), 0, Math.cos(yaw)), 0); RB.position.copy(P); voile.style.opacity = "0"; phase = "rentre"; tRet = t; R0 = P.clone(); }
        // retour : sous la trappe
        if (phase === "jeu" && quitte && tj > 6 && Math.hypot(P.x - s.x, P.z - s.z) < 1.9 && P.y < s.y && P.y > s.y - 4) { phase = "rentre"; tRet = t; R0 = P.clone(); }
        if (phase === "rentre") { for (const d of [tab, aide, joy, bH, bB]) { d.style.opacity = "0"; d.style.pointerEvents = "none"; } }
        // la caméra : derrière le robot ; on la tourne en glissant ; elle ne traverse pas les murs
        if (DR.id == null && now - DR.t > 2500) DR.v *= 1 - Math.min(1, dt * 1.6); DR.v -= rx * dt * 2; cp = Math.max(-.45, Math.min(1.1, cp + DR.vy)); DR.vy = 0;
        const cy = yaw + DR.v; Wv.set(-Math.sin(cy) * Math.cos(cp), Math.sin(cp), -Math.cos(cy) * Math.cos(cp)); let dm = 3.6; for (let d = .45; d <= 3.6; d += .25) { avant.copy(P).addScaledVector(Wv, d); if (E.solide(avant.x, avant.y + .2, avant.z, .2)) { dm = Math.max(.55, d - .3); break; } }
        dS = dm < dS ? dm : dS + (dm - dS) * Math.min(1, dt * 1.5); cam.copy(P).addScaledVector(Wv, dS); cam.y += .2; vue.copy(P).addScaledVector(fwd, 1.6); vue.y += .1; M.cine.fov = [58, 70]; if (vis) camV(tv, t); camMom(now); }
      // ---------- III. le robot rentre, la trappe se ferme, le Nautilus remonte
      else if (phase === "rentre") { const k = t - tRet, s = sasL(); NA.position.copy(HN); NA.position.y += Math.sin(t * .5) * .12 + 22 * sm(7, 15, k); NA.position.x -= 14 * sm(8, 15, k); NA.rotation.set(0, thN, .1 * sm(7, 10, k)); U.anime(t * (k > 7 ? 2 : .5));
        const B = s.clone().add(Wv.set(0, -1.6, 0)), I = s.clone().add(Wv2.set(0, .5, 0)); if (k < 2) P.lerpVectors(R0, B, sm(0, 2, k)); else P.lerpVectors(B, I, sm(2, 4, k));
        const dy = Math.atan2(Math.sin(yawN - yaw), Math.cos(yawN - yaw)); yaw += dy * Math.min(1, dt * 2.5); RB.position.copy(P); RB.rotation.set(0, yaw, 0); rbVis(k < 4.2); lampes(1 - sm(3, 4, k)); for (const h of RU.HEL) h.rotation.z += dt * 12;
        const ouv = 1 - sm(4.2, 6.2, k); if (SAS) { SAS.PT.rotation.z = -1.9 * ouv; SAS.LT.intensity = 6 * ouv; } if (k > 4.6 && !finAuto) dire(73, "Laissons-les en paix. Remontons.", 3800);
        spot.intensity = 220 * (1 - sm(9, 12, k)); fais.material.opacity = .05 * (1 - sm(9, 12, k)); if (k > 13.5) { voile.style.transition = "opacity 1.2s"; voile.style.opacity = "1"; } if (k > 15) { finir(); return; }
        if (k < 6.5) { cam.copy(s).add(Wv.set(-3.6, -4.4, 4.2)); vue.copy(P); } else { cam.set(4, 17.4, -6); vue.copy(NA.position); } M.cine.fov = [50, 62]; }
      majNeige(dt, t, cam); if (E.S12.visible && E.S12.userData.mDome) E.S12.userData.mDome.opacity = (cam.position || cam).y > 20.9 ? .16 : 1; majVie(t, dt, cam); majAmes(t, dt, now, phase === "intro" ? Wv.set(1e5, 0, 0) : P); DOME.position.copy(cam); for (const ob of SC.children) if (ob !== G && ob !== c && !ob.isLight && ob.visible) { ob.visible = false; if (!CACH.includes(ob)) CACH.push(ob); }   /* (les nuages de Notre-Dame se rallumaient) */ c.position.copy(cam).add(OFF3); c.lookAt(vue.x + OFF3.x, vue.y + OFF3.y, vue.z + OFF3.z); } };
}
function retourNautilus(L, o, X) {
  if (!M) return; const p = M.gens.get(M.moiNum); if (!p) { nautFinTout(L, o, X, null); return; } L.cineNaut = true;
  const PEU = PETIT || MOBILE || GPU_MODESTE, SC = M.scene, c = M.camera, C0 = M.ctx.conteneur || document.body, sm = nSm, W = X.W, NA = X.NA, U = NA.userData, OFF2 = W.G.position.clone(), voile = X.voile;
  const YE = o.YE, YB = o.YB, X0 = -61.6, Z0 = 13.4, YF = YE - .75, XH = X0 + 1.6; X.p0 = new THREE.Vector3(-59.2, YB, 20.3);
  // le salon (pour la remontée), loin de tout ; le capitaine
  const OFF = new THREE.Vector3(20000, 0, 20000), IN = new THREE.Group(); IN.position.copy(OFF); SC.add(IN); X.IN = IN; const SA = salonNautilus(PEU), SU = SA.userData; SU.BARRE.visible = false; SU.IRIS(1); IN.add(SA);
  const MER = merNautilus(PEU); MER.position.set(0, SU.YB2, -SU.LZ); IN.add(MER);
  const LUM = []; for (const x of [-4.8, -1.6, 1.6, 4.8]) { const l = new THREE.PointLight(0xffc888, 4, 9, 1.6); l.position.set(x, 3.6, 0); IN.add(l); LUM.push(l); }
  const lumB = new THREE.PointLight(0x60d0ff, 10, 7, 1.5); lumB.position.set(0, 1.7, -2.2); IN.add(lumB); IN.add(new THREE.HemisphereLight(0xffe0c0, 0x402010, .5));
  const NE = fabNemo(); NE.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } }); IN.add(NE); NE.position.set(-.6, 0, -1.7); NE.rotation.y = Math.PI;
  // les effets de la Seine : la lueur, les cercles, les bulles, l'eau qui ruisselle, les paillettes qui montent
  const G3 = new THREE.Group(); X.G3 = G3; const PT = nTexPt();
  const lueurT = new THREE.CanvasTexture(toile(256, 256, (x) => { const g = x.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, "rgba(180,255,245,1)"); g.addColorStop(.35, "rgba(40,220,210,.75)"); g.addColorStop(.7, "rgba(20,120,170,.3)"); g.addColorStop(1, "rgba(0,40,80,0)"); x.fillStyle = g; x.fillRect(0, 0, 256, 256); }));
  const lueur = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: lueurT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 })); lueur.rotation.x = -Math.PI / 2; lueur.position.set(X0, YE + .04, Z0); lueur.renderOrder = 4; G3.add(lueur);
  const ANN = []; for (let i = 0; i < 5; i++) { const a = new THREE.Mesh(new THREE.RingGeometry(.92, 1, 64), new THREE.MeshBasicMaterial({ color: 0xe8fffc, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending })); a.rotation.x = -Math.PI / 2; a.position.set(X0 + (i - 2) * 3.5, YE + .05, Z0 + (i % 2 ? .7 : -.7)); a.renderOrder = 5; G3.add(a); ANN.push(a); }
  const nuage = (n, taille) => { const geo = new THREE.BufferGeometry(), pos = new Float32Array(n * 3).fill(-999), col = new Float32Array(n * 3); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3)); const m = new THREE.Points(geo, new THREE.PointsMaterial({ size: taille * Math.min(2, devicePixelRatio || 1), sizeAttenuation: false, map: PT, vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); m.frustumCulled = false; G3.add(m); return { m, pos, col, geo, n }; };
  const COUL = [[.3, 1, .95], [1, .82, .35], [.55, .85, 1], [1, .55, .85], [.7, .5, 1]];
  const BU = nuage(PEU ? 200 : 450, 6), buP = []; for (let i = 0; i < BU.n; i++) { const a = Math.random() * 6.3, rr = Math.sqrt(Math.random()); buP.push([Math.cos(a) * rr * 11, Math.sin(a) * rr * 3.4, Math.random(), .6 + Math.random() * 1.2, Math.random()]); BU.col.set(COUL[i % 5], i * 3); }
  const RUI = nRuissel(NA, PEU), RU = nuage(PEU ? 140 : 300, 3), ruV = []; for (let i = 0; i < RU.n; i++) { ruV.push([Math.random() * 24 - 12, Math.random() < .5 ? -1 : 1, Math.random(), Math.random()]); RU.col.set([.75, .92, 1], i * 3); }
  const PA = nuage(PEU ? 160 : 340, 6), paP = []; for (let i = 0; i < PA.n; i++) paP.push([X0 + (Math.random() - .5) * 40, Math.random(), Z0 + 2 + (Math.random() - .5) * 14, Math.random() * 6.3, .3 + Math.random()]);
  const fanH = new THREE.Sprite(new THREE.SpriteMaterial({ map: PT, color: 0xfff0b0, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending })); fanH.scale.setScalar(6); U.fanal.add(fanH); fanH.position.y = 1.2;
  // la passerelle
  const pas = new THREE.Group(); pas.position.set(XH, 0, Z0 + .95); G3.add(pas); pas.scale.z = .001; const lgP = 17.9 - (Z0 + .95);
  { const mL = new THREE.MeshStandardMaterial({ color: 0xc8a050, metalness: .85, roughness: .35 }), mB = new THREE.MeshStandardMaterial({ color: 0x4a3626, roughness: .9 }); const pl = new THREE.Mesh(new THREE.BoxGeometry(1.0, .06, 1), mB); pl.position.z = .5; pas.add(pl);
    for (const sx of [-.5, .5]) { const r = new THREE.Mesh(new THREE.BoxGeometry(.04, .04, 1), mL); r.position.set(sx, .85, .5); pas.add(r); for (let k = 0; k <= 4; k++) { const po = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, .85, 6), mL); po.position.set(sx, .42, k / 4); pas.add(po); } } }
  // les titres
  const titre = document.createElement("div"); titre.style.cssText = "position:absolute;left:0;right:0;top:30%;text-align:center;z-index:41;pointer-events:none;opacity:0;transition:opacity 3s ease, letter-spacing 12s ease;font:italic 700 clamp(36px,8vw,96px)/1 Georgia,'Times New Roman',serif;letter-spacing:.06em;color:#f3d27a;text-shadow:0 0 22px rgba(255,200,90,.7),0 0 70px rgba(60,220,210,.45),0 4px 10px #000"; titre.textContent = "À bientôt…"; C0.appendChild(titre); X.titre = titre;
  const titre2 = document.createElement("div"); titre2.style.cssText = "position:absolute;left:0;right:0;top:calc(30% + clamp(60px,11vw,130px));text-align:center;z-index:41;pointer-events:none;opacity:0;transition:opacity 3s ease;font:italic 400 clamp(15px,2.6vw,28px)/1.6 Georgia,serif;letter-spacing:.3em;color:#bfeee8;text-shadow:0 2px 8px #000"; titre2.textContent = "Le Nautilus reviendra."; C0.appendChild(titre2); X.titre2 = titre2;
  // tout compiler derrière l'écran
  NA.position.set(1100, -30, -72); NA.rotation.set(0, .32, .35); X.spot.intensity = 0; X.fais.material.opacity = 0;
  const fogSalon = X.titanic && window.__nautFogLin ? new THREE.Fog(0, 1e5, 1e6) : null;   /* (un brouillard qui ne se voit pas, de la même sorte qu'au départ : le salon garde ses réglages) */
  if (X.titanic) { W.G.visible = false; SC.fog = fogSalon; try { nPadLum(SC, window.__nautCfgInt, IN); } catch (e) {} SC.remove(IN); try { M.rendu.compile(IN, c, SC); } catch (e) {} SC.add(IN); }   /* (10.418) du Titanic, on revient droit dans le salon : même éclairage qu'au départ, rien à recompiler — et on ne compile que le salon */
  else try { M.rendu.compile(SC, c); } catch (e) {}
  nVoixPrime(); const mus = new Audio("sons/nautilus-fonds.mp3"); nMusFondu(mus, 2200); mus.play().catch(() => {}); let t0 = performance.now(); if (X.titanic) { t0 -= 12000; mus.addEventListener("loadedmetadata", () => { try { mus.currentTime = 12; } catch (e) {} }, { once: true }); }   /* (10.407 : du Titanic, on revient droit au salon : on saute la remontée dans la lumière de l'Atlantide) */ mus.addEventListener("playing", () => { const d = (performance.now() - t0) / 1000 - mus.currentTime; if (d > 0 && d < 3) t0 += d * 1000; }, { once: true });
  voile.style.transition = "opacity 1.8s"; setTimeout(() => { voile.style.opacity = "0"; }, 200);
  /* (10.407) au retour du Titanic, Nemo ne parle pas de la créature */
  const TTX = { "Il est reparti dans les abysses. Il ne reviendra pas de sitôt.": null, "Paris ne saura jamais ce qu'il vous doit… mais moi, je le sais.": null, "Nous voici chez vous.": "Voilà Paris. Le Titanic dort là-bas… et vous l'avez vu de vos yeux.", "Le Nautilus n'oubliera jamais votre courage.": null };
  const dits = new Set(), dire = (k, t, txt, ms, nom) => { if (t >= k && !dits.has(k)) { dits.add(k); if (X.titanic && txt in TTX) { txt = TTX[txt]; if (!txt) return; ms = Math.max(ms, 6200); } stFilm(txt, ms, nom || "Capitaine Nemo"); if (!nom) nVoix(txt, mus); } };
  const FIN = 177, Wv = new THREE.Vector3(), Q = new THREE.Quaternion(), tete = () => { NE.userData.parts.tete.getWorldPosition(Wv); return Wv.clone(); }, moiT = () => p.g.position.clone().add(new THREE.Vector3(0, 1.55, 0));
  const C1 = new THREE.Color(0x0a4a70), C2 = new THREE.Color(0x2aa0d0), C3 = new THREE.Color(0x4a6a48), CC = new THREE.Color(); let tPrec = 0, fini = false, etape = 0, tCur = 0;
  const fin = () => { if (fini) return; fini = true; const v0 = mus.volume, ta = performance.now(); const fo = () => { const k = (performance.now() - ta) / 1500; if (k >= 1) { try { mus.pause(); } catch (e) {} return; } mus.volume = v0 * (1 - k); requestAnimationFrame(fo); }; fo();
    voile.style.transition = "opacity .9s"; voile.style.background = "#000"; voile.style.opacity = "1"; setTimeout(() => { try { U.fanal.remove(fanH); } catch (e) {} nautFinTout(L, o, X, p); p.g.rotation.y = Math.PI; }, 950); };
  M.passerBtn = boutonPasser(fin);
  // les plans
  const PLA = [   // (sous l'eau, dans le monde des fonds : coordonnées de ce monde)
    { t: 0, f: (t, N) => [N.clone().add(Wv.set(7, -17 + t * .4, 8)), N.clone().add(Wv.set(0, 6, 0))], fov: [50, 60] },
    { t: 7, f: (t, N) => [N.clone().add(Wv.set(-5 + (t - 7) * .6, 1, 13)), N.clone().add(Wv.set(6, 2, 0))], fov: [48, 58] }];
  const PLS = [   // (dans le salon)
    { t: 14, a: [.2, 1.5, 2.2], b: [0, 1.7, 2.8], v: [0, 1.6, -3], fov: [54, 64] }, { t: 21, a: [-2.2, 1.45, -1.3], b: [-1.9, 1.5, -1.5], v: tete, fov: [40, 50] },
    { t: 28, a: [-.3, 1.5, -2.35], b: [-.15, 1.5, -2.4], v: [.3, 1.45, .2], fov: [50, 60] }, { t: 34, a: [-5.5, 1.7, .8], b: [-4.5, 1.7, .6], v: [1, 1.4, -1], fov: [52, 62] }];
  const PLN = [   // (à Notre-Dame)
    { t: 40, a: [-80, -4.4, 21.2], b: [-78, -4.2, 21], v: [-50, 1, -14], fov: [48, 60] }, { t: 46, a: [-50, -5.75, 4], b: [-53, -5.6, 5], v: [-62, -6, 12.5], fov: [44, 56] },
    { t: 51.5, a: [-80, -4.9, 4.5], b: [-52, -4.6, 5.5], v: () => [c.position.x + 6, NA.position.y + 1.2, Z0], fov: [44, 56] }, { t: 57, a: [-58.6, -3.5, 21.8], b: [-58.9, -3.4, 21.4], v: [-48, -1, -25], fov: [48, 60] },
    { t: 62, a: [-57.3, -3.0, 10.3], b: [-58.2, -3.25, 11.1], v: () => [XH, NA.position.y + 2.6, Z0], fov: [44, 56] }, { t: 66.5, a: [-62, -4.2, 3], b: [-61, -4.0, 4], v: [XH, -3.8, 15], fov: [46, 58] },
    { t: 70.5, a: [-53.5, -3.6, 21.5], b: [-54.5, -3.7, 21.6], v: [XH - 1, -4.5, 17], fov: [46, 58] }, { t: 76, a: [-55.5, -3.1, 22.2], b: [-56.3, -3.2, 22.1], v: [-48, -1, -25], fov: [54, 66] },
    { t: 82, a: [-59.5, -3.65, 18.9], b: [-59.55, -3.66, 18.5], v: tete, fov: [28, 38] }, { t: 90, a: [XH - .5, -2.55, Z0 - 1.1], b: [XH - .42, -2.6, Z0 - .9], v: moiT, fov: [28, 36] },
    { t: 98, a: [-48, -4.6, 8], b: [-52, -4.4, 9], v: [-60, -3.6, 17], fov: [48, 60] }, { t: 108, a: [-59.4, -3.68, 16.1], b: [-59.6, -3.72, 15.7], v: tete, fov: [32, 42] },
    { t: 114, a: [-59.4, -3.75, 18.2], b: [-59.35, -3.78, 18.5], v: moiT, fov: [40, 50] }, { t: 119.5, a: [-59.6, -3.72, 15.7], b: [-59.85, -3.76, 15.3], v: tete, fov: [28, 38] },
    { t: 126, a: [-54.5, -3.6, 17.8], b: [-54.2, -3.55, 18.1], v: [-59.6, -3.8, 17], fov: [46, 58] }, { t: 130, a: [-57.4, -3.3, 22.2], b: [-57.6, -3.25, 22.4], v: [XH, -3.5, 13.4], fov: [46, 58] },
    { t: 135.5, a: [-76, -5.6, 6], b: [-75, -5.5, 6.6], v: [X0 - 6.6, -3.6, Z0], fov: [40, 52] }, { t: 142, a: [-62, 6, 26], b: [-62, 9, 28.5], v: [X0, -6.4, Z0], fov: [48, 60] },
    { t: 150, a: [-55, -4.6, 18.5], b: [-55.5, -4.5, 18.7], v: [-110, -6, 10], fov: [46, 58] }, { t: 156, a: [-59.2, -3.4, 22.6], b: [-42, 32, 34], v: () => { const u = sm(156, 172, tCur); return [-55 + 45 * u, -2 + 24 * u, 0 - 60 * u]; }, fov: [52, 64] }];
  const plan = (L2, t) => { let i = 0; while (i < L2.length - 1 && t >= L2[i + 1].t) i++; const P = L2[i], tb = i < L2.length - 1 ? L2[i + 1].t : FIN, u = Math.min(1, Math.max(0, (t - P.t) / (tb - P.t))), e = u * u * (3 - 2 * u); return [P, e]; };
  M.cine = { gel: true, fov: [50, 60], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, tN = window.__nautForceT3 != null ? window.__nautForceT3 : tr, t = nWarp(tN), dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now; window.__nautT3 = tN; tCur = t;
      if (t > FIN || (window.__nautForceT3 == null && tr > 185) || !M || M.L !== L) { fin(); return; }
      // ---------- A. on remonte dans la lumière
      if (X.CACH) { for (const ob of X.CACH) ob.visible = false; nCielMer(SC); }
      if (t < 14 && !X.titanic) { const u = sm(0, 14, t), N = Wv.set(1100 + 12 * u, -30 + 27 * u, -72 - 4 * u).clone(); NA.position.copy(N); NA.rotation.set(Math.sin(t * .4) * .03, .32, .3 - .2 * u); W.raiV = 1; U.anime(t * 2);
        CC.copy(C1).lerp(C2, u); X.fogC.copy(CC); X.FOG.color.copy(CC); X.FOG.far = 110; X.FOG.near = 6; W.ciel.material.color.copy(CC).multiplyScalar(1.7); X.hemi.intensity = 1.8 + u; X.sun.intensity = 2.2 + u;
        const [P, e] = plan(PLA, t), [A, V] = P.f(t, N); c.position.copy(A).add(OFF2); c.lookAt(V.x + OFF2.x, V.y + OFF2.y, V.z + OFF2.z); M.cine.fov = P.fov; c.getWorldQuaternion(Q);
        W.anime(t, dt, A, Q, N, new THREE.Vector3(1, 0, 0), { rais: 1, cau: 0, neige: .5, reve: .3, bio: 0, surf: .4 + .6 * u, soleil: .4 + .5 * u }); if (t > 13.2) { voile.style.transition = "opacity .7s"; voile.style.background = "#000"; voile.style.opacity = "1"; } return; }
      // ---------- B. le salon : Nemo devant la baie
      if (t < 40) { if (etape < 1) { etape = 1; W.G.visible = false; voile.style.transition = "opacity 1.4s"; voile.style.opacity = "0"; SC.fog = fogSalon; }
        const k1 = sm(14, 30, t), k2 = sm(33, 39, t); CC.copy(C1).lerp(C2, k1).lerp(C3, k2); MER.userData.anime(t, dt, { couleur: CC, rais: 1 - k2 * .6, bulles: .6 + k2 * .4, meduses: 1 - sm(26, 34, t), poissons: 1 - sm(30, 36, t) * .7, monte: 2 + 6 * k2, plancton: .6 * (1 - k2) });
        lumB.color.copy(CC).lerp(new THREE.Color(0x80e8ff), .5); NE.userData.poser("debout", now); NE.rotation.y = t > 34 ? Math.PI - 2.2 * sm(34, 35.5, t) : Math.PI; p.g.visible = true; p.g.position.set(OFF.x + 1, OFF.y, OFF.z - 1); p.g.rotation.y = Math.PI; p.g.userData.poser && p.g.userData.poser("debout", now);
        const [P, e] = plan(PLS, t), v = typeof P.v === "function" ? P.v() : Wv.set(OFF.x + P.v[0], OFF.y + P.v[1], OFF.z + P.v[2]).clone(); c.position.set(OFF.x + P.a[0] + (P.b[0] - P.a[0]) * e, OFF.y + P.a[1] + (P.b[1] - P.a[1]) * e, OFF.z + P.a[2] + (P.b[2] - P.a[2]) * e); c.lookAt(v); M.cine.fov = P.fov;
        dire(16, t, "Il est reparti dans les abysses. Il ne reviendra pas de sitôt.", 5000); dire(23, t, "Paris ne saura jamais ce qu'il vous doit… mais moi, je le sais.", 5600); dire(30, t, "Vous avez le cœur d'un vrai marin.", 3800); dire(35.5, t, "Remontons. La Seine nous attend.", 3400);
        if (t > 39.2) { voile.style.transition = "opacity .6s"; voile.style.opacity = "1"; } return; }
      // ---------- C à G. à Notre-Dame
      if (etape < 2) { etape = 2; SC.remove(W.G); SC.remove(IN); nCielRend(SC); if (X.CACH) { X.CACH.forEach(ob => { ob.visible = true; }); X.CACH = null; } SC.fog = X.fog0; SC.onBeforeRender = X.sob0 || function () {}; c.far = X.far0; c.near = X.near0; c.updateProjectionMatrix(); SC.add(G3); SC.add(NA); NA.add(NE); if (X.titanic) { try { nLiberer(W.G); } catch (e) {} X.spot.visible = false; }
        NA.position.set(X0, YE - 11, Z0); NA.rotation.set(0, 0, 0); NE.visible = false; NE.position.set(1.6, -1.9, .1); NE.rotation.y = 0; p.g.visible = false; try { M.rendu.compile(SC, c); } catch (e) {} voile.style.transition = "opacity 1.6s"; voile.style.opacity = "0"; }
      const mo = sm(43, 52, t), de = sm(142, 151, t); NA.position.y = YE - 11 + (YF - YE + 11) * mo - 12 * de + (t > 52 && t < 142 ? Math.sin(t * .9) * .03 : 0); NA.position.x = X0 - 3 * (1 - mo); NA.rotation.z = .12 * mo * (1 - sm(50, 55, t)) - .05 * de; U.anime(t); NA.visible = t > 41;
      U.vitre.emissiveIntensity = 1.4 * sm(52, 55, t) * (1 - sm(146, 150, t) * .7); const pul = .8 + .2 * Math.sin(t * 4);
      const vl = sm(40.5, 46, t) * (1 - sm(56, 62, t)) + sm(141, 144, t) * (1 - sm(152, 158, t)); lueur.material.opacity = vl * pul; lueur.scale.set(8 + 18 * vl, 4 + 7 * vl, 1); lueur.position.x = X0 - 60 * sm(149, 158, t); lueur.position.z = Z0 - 4 * sm(149, 158, t);
      ANN.forEach((a, i) => { const ph = (t * .45 + i / 5) % 1; a.scale.setScalar(1 + ph * 10); a.material.opacity = vl * (1 - ph) * .6; a.position.x = lueur.position.x + (i - 2) * 3.5; });
      for (let i = 0; i < BU.n; i++) { const b = buP[i]; b[2] += dt * b[3]; if (b[2] > 1) { b[2] = 0; b[4] = Math.random(); } const on = b[4] < vl * .9; BU.pos[i * 3] = lueur.position.x + b[0]; BU.pos[i * 3 + 1] = on ? YE + .02 + Math.sin(b[2] * Math.PI) * .45 : -999; BU.pos[i * 3 + 2] = lueur.position.z + b[1]; } BU.geo.attributes.position.needsUpdate = true;
      const ru = sm(49, 52, t) * (1 - sm(62, 68, t)); for (let i = 0; i < RU.n; i++) { const r = ruV[i]; r[2] += dt * (1.2 + r[3]); if (r[2] > 1) { r[2] = 0; r[0] = Math.random() * 24 - 12; } const y0 = NA.position.y + 2.2, y = y0 - r[2] * (y0 - YE); RU.pos[i * 3] = X0 + r[0]; RU.pos[i * 3 + 1] = r[3] < ru ? y : -999; RU.pos[i * 3 + 2] = Z0 + r[1] * (2 + r[2] * .5); } RU.geo.attributes.position.needsUpdate = true; RUI.maj(dt, sm(48, 51, t) * (1 - sm(64, 72, t)), YE - NA.position.y);   /* (10.396 : la coque ruisselle) */
      // les paillettes : elles montent doucement pendant les adieux, comme des lucioles
      const pa = sm(96, 104, t) * (1 - sm(150, 160, t)) + sm(118, 124, t) * .5; for (let i = 0; i < PA.n; i++) { const q = paP[i], sc = Math.max(0, Math.sin(t * 2.5 * q[4] + q[3])), h = (q[1] + t * .05 * q[4]) % 1; PA.pos[i * 3] = q[0] + Math.sin(t * .3 + q[3]) * .6; PA.pos[i * 3 + 1] = i / PA.n < pa ? YE + h * 14 : -999; PA.pos[i * 3 + 2] = q[2]; const k = COUL[(i * 7) % 5]; PA.col.set([k[0] * sc, k[1] * sc, k[2] * sc], i * 3); }
      PA.geo.attributes.position.needsUpdate = true; PA.geo.attributes.color.needsUpdate = true;
      // la trappe ; Nemo ; nous
      U.ouvrir(sm(62, 64, t) * (1 - sm(134, 135.5, t))); U.trou.material.emissiveIntensity = 1.4 * sm(62, 63.5, t) * (1 - sm(133, 135, t));
      NE.visible = t > 63.4 && t < 134; NE.position.y = 2.33 - 1.9 * (1 - sm(63.5, 66, t)) - 1.9 * sm(131.5, 134, t); NE.userData.poser("debout", now); const Pn = NE.userData.parts;
      if (t > 100 && t < 104) { Pn.bras[0].e.rotation.x = -.9; Pn.bras[0].e.rotation.z = -.3; } if (t > 126 && t < 130.5) { Pn.bras[1].e.rotation.set(-2.7, 0, .5); if (Pn.bras[1].c) Pn.bras[1].c.rotation.x = -1.9; }   // (il tend la main ; il salue, la main à la casquette)
      const ps = sm(68.5, 70.5, t) * (1 - sm(130, 132, t)), dk = NA.position.y + 2.33; pas.scale.z = Math.max(.001, ps * lgP); pas.position.y = dk; pas.rotation.x = Math.atan2(dk - YB, lgP) * ps; pas.visible = ps > .01;
      { const A = [XH, dk - 1.8, Z0 + .1], A1 = [XH, dk, Z0 + .1], A2 = [XH, dk, Z0 + .95], B = [XH, YB, 17.9], C = [-59.2, YB, 20.3]; let q, marche = false;
        if (t < 66.5) q = null; else if (t < 68.5) q = A.map((a, k) => a + (A1[k] - a) * sm(66.5, 68.5, t)); else if (t < 70.5) q = A1.map((a, k) => a + (A2[k] - a) * sm(69.5, 70.5, t)); else if (t < 73.5) { const u = (t - 70.5) / 3; q = A2.map((a, k) => a + (B[k] - a) * u); q[1] += .045; marche = true; } else if (t < 76) { const u = (t - 73.5) / 2.5; q = B.map((a, k) => a + (C[k] - a) * u); marche = true; } else q = C;
        p.g.visible = !!q; if (q) { const dx = q[0] - p.g.position.x, dz = q[2] - p.g.position.z; if (marche && Math.hypot(dx, dz) > .002) p.g.rotation.y = Math.atan2(dx, dz); p.g.position.set(q[0], q[1], q[2]); p.g.userData.poser && p.g.userData.poser(marche ? "marche" : "debout", now);
          if (t > 76) p.g.rotation.y = Math.atan2(XH - p.g.position.x, Z0 - p.g.position.z); const Pm = p.g.userData.parts; if (Pm && ((t > 127 && t < 131) || (t > 143 && t < 149))) { Pm.bras[0].e.rotation.set(-2.8, 0, -.3 + Math.sin(t * 7) * .3); if (Pm.bras[0].c) Pm.bras[0].c.rotation.x = -.3; } } }
      // le fanal clignote trois fois : au revoir
      const fl = [137, 138.4, 139.8].some(a => t > a && t < a + .55); U.vitre.emissiveIntensity = fl ? 4 : U.vitre.emissiveIntensity; fanH.material.opacity = fl ? 1 : sm(54, 56, t) * (1 - sm(141, 143, t)) * .25; fanH.scale.setScalar(fl ? 9 : 5);
      // les paroles
      dire(78.5, t, "Nous voici chez vous.", 3400); dire(83, t, "Le Nautilus n'oubliera jamais votre courage.", 5000); dire(94.6, t, "Les mers sont immenses… et il me reste tant de merveilles à vous montrer.", 5800); dire(86.5, t, "Vous savez… pendant des années, j'ai fui les hommes.", 5000); dire(91.3, t, "Mais vous m'avez rappelé ce qu'est un ami.", 4800);
      dire(109.5, t, "Ce n'est pas un adieu…", 4000); dire(113, t, "…c'est un au revoir.", 3800); dire(119.5, t, "Non… plutôt un à bientôt.", 5200); dire(124.5, t, "À bientôt, capitaine.", 3600, "Vous");
      if (t > 158 && t < 171) titre.style.opacity = "1", titre.style.letterSpacing = ".16em"; else titre.style.opacity = "0"; if (t > 164.5 && t < 172) titre2.style.opacity = "1"; else titre2.style.opacity = "0";
      if (t > 174.5) { voile.style.transition = "opacity 2s"; voile.style.background = "#000"; voile.style.opacity = "1"; }
      // la caméra
      const [P, e] = plan(PLN, t), v = typeof P.v === "function" ? P.v() : P.v, vv = Array.isArray(v) ? v : [v.x, v.y, v.z]; c.position.set(P.a[0] + (P.b[0] - P.a[0]) * e, P.a[1] + (P.b[1] - P.a[1]) * e, P.a[2] + (P.b[2] - P.a[2]) * e); c.lookAt(vv[0], vv[1], vv[2]); M.cine.fov = P.fov; } };
}

({ sortieNautilus, choixNautilus, fondsNautilus, fondsTitanic, retourNautilus, nautilus3D, fabNemo })
