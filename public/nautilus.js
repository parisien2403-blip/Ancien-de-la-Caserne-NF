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
  const qs = new THREE.Shape(), x0 = -L * .36, x1 = L * .4; qs.moveTo(x0, -rayon(x0) + .25); for (let i = 0; i <= 16; i++) { const x = x0 + i * (x1 - x0) / 16; qs.lineTo(x, -rayon(x) - .3 - (i % 2) * .28); } for (let i = 16; i >= 0; i--) { const x = x0 + i * (x1 - x0) / 16; qs.lineTo(x, -rayon(x) + .25); }
  const quille = new THREE.Mesh(new THREE.ExtrudeGeometry(qs, { depth: .14, bevelEnabled: false }), mFer); quille.position.z = -.07; g.add(quille);
  // --- la plate-forme, sur le dos : un pont de bois avec sa rambarde
  const mBois = new THREE.MeshStandardMaterial({ color: 0x4a3626, roughness: .9 });
  const pont = new THREE.Mesh(new THREE.BoxGeometry(11, .16, 1.9), mBois); pont.position.set(-.5, R - .05, 0); g.add(pont);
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
  g.userData = { trappe: tr, helice: hel, fanal: lent, vitre: mVitre, trou, ouvrir: (u) => { tr.rotation.x = -u * 1.9; }, anime: (t) => { hel.rotation.x = t * 3; } };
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
/* (10.387) la sortie du Nautilus, calée sur la musique (« Iron under the Seine ») :
   0 s le quai, la nuit calme ; 7 s l'eau s'allume, turquoise, des bulles d'or montent ; 14 s elle bouillonne, des cercles d'écume ; 21 s la lumière grandit sous la surface ;
   26 s l'éperon crève l'eau, une gerbe d'écume pailletée ; 34 s toute la coque sort et se pose, l'eau ruisselle ; 38 s les hublots s'allument un à un ; 44 s le fanal ;
   48 s la trappe s'ouvre dans un rai de lumière dorée, le capitaine Nemo monte ; 53 s il parle ; 70 s la passerelle se déploie, on monte à bord, on descend par la trappe */
function sortieNautilus(L, o) {
  if (!M || M.cine || L.cineNaut) return; const p = M.gens.get(M.moiNum); if (!p) return; L.cineNaut = true;
  const PEU = PETIT || MOBILE || GPU_MODESTE, YE = o.YE, YB = o.YB, X0 = -61.6, Z0 = 13.4, YF = YE - .75, XH = X0 + 1.6, SC = M.scene, c = M.camera;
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
  const RU = nuage(PEU ? 160 : 360, 3), ruV = []; for (let i = 0; i < RU.n; i++) { ruV.push([Math.random() * 24 - 12, Math.random() < .5 ? -1 : 1, Math.random(), Math.random()]); RU.col.set([.75, .92, 1], i * 3); }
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
  // les bandes noires du cinéma, le titre ; on prépare tout (les matériaux) derrière un noir, pour qu'il n'y ait pas d'à-coup pendant le film
  const C0 = M.ctx.conteneur || document.body, bande = (h) => { const b = document.createElement("div"); b.style.cssText = `position:absolute;left:0;right:0;${h}:0;height:0;background:#000;transition:height 1.6s ease;z-index:39;pointer-events:none`; C0.appendChild(b); return b; }, B1 = bande("top"), B2 = bande("bottom");
  const titre = document.createElement("div"); titre.style.cssText = "position:absolute;left:0;right:0;top:34%;text-align:center;z-index:41;pointer-events:none;opacity:0;transition:opacity 2.2s ease, letter-spacing 9s ease;font:700 clamp(34px,8vw,92px)/1 Georgia,'Times New Roman',serif;letter-spacing:.12em;color:#f3d27a;text-shadow:0 0 18px rgba(255,200,90,.65),0 0 60px rgba(60,220,210,.45),0 4px 10px #000";
  titre.innerHTML = "NAUTILUS<div style='font:italic 400 clamp(14px,2.6vw,26px)/1.6 Georgia,serif;letter-spacing:.3em;color:#bfeee8;margin-top:12px'>les merveilles des profondeurs</div>"; C0.appendChild(titre);
  voile.style.transition = "none"; voile.style.opacity = "1"; NA.visible = NE.visible = true; try { M.rendu.compile(SC, c); } catch (e) {} NA.visible = NE.visible = false;
  setTimeout(() => { voile.style.transition = "opacity 1.6s"; voile.style.opacity = "0"; B1.style.height = B2.style.height = "11vh"; }, 120);
  const mus = new Audio("sons/nautilus-sortie.mp3"); mus.volume = M.volumeGeneral ?? 1; mus.play().catch(() => {});
  const p0 = p.g.position.clone(), r0 = p.g.rotation.y; let t0 = performance.now(); mus.addEventListener("playing", () => { const d = (performance.now() - t0) / 1000 - mus.currentTime; if (d > 0 && d < 3) t0 += d * 1000; }, { once: true });   /* (l'horloge : le temps réel, recalé une fois sur le début de la musique) */ let tPrec = 0, fini = false; const dits = new Set();
  const dire = (k, t, txt, ms) => { if (t >= k && !dits.has(k)) { dits.add(k); stFilm(txt, ms, "Capitaine Nemo"); } };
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
    { t: 70, a: [-51, -3.3, 3.5], b: [-55, -3.0, 5], v: () => [XH, -4.6, 15.5], fov: [44, 56] }], FIN = 80;   // depuis la Seine : la passerelle, on monte à bord   // la passerelle ; on monte à bord
  const fin = () => { if (fini) return; fini = true; try { mus.pause(); } catch (e) {} voile.style.opacity = "1";
    setTimeout(() => { B1.remove(); B2.remove(); titre.remove(); SC.remove(G); G.traverse(q => { if (q.geometry) q.geometry.dispose(); }); finCine(); p.g.position.copy(p0); p.g.rotation.y = r0; p.g.visible = true; placerCamera(true); L.cineNaut = false; voile.style.opacity = "0"; setTimeout(() => voile.remove(), 1000);
      if (window.__nautSuite) window.__nautSuite(); else stFilm("À suivre… La plongée arrive bientôt.", 4000); }, 950); };
  M.passerBtn = boutonPasser(fin);
  M.cine = { gel: true, fov: [48, 60], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, t = window.__nautForceT != null ? window.__nautForceT : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now;
      window.__nautT = t; if (t > FIN || (window.__nautForceT == null && tr > FIN + 30) || !M || M.L !== L) { fin(); return; }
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
      RU.geo.attributes.position.needsUpdate = true;
      // les paillettes magiques, qui scintillent
      const pa = sm(20, 30, t); for (let i = 0; i < PA.n; i++) { const q = paP[i], sc = Math.max(0, Math.sin(t * 3 * q[4] + q[3])); PA.pos[i * 3] = q[0] + Math.sin(t * .3 + q[3]) * .5; PA.pos[i * 3 + 1] = i / PA.n < pa ? q[1] + Math.sin(t * .4 + q[3]) * .4 : -999; PA.pos[i * 3 + 2] = q[2]; const k = COUL[(i * 7) % 5]; PA.geo.attributes.color.setXYZ(i, k[0] * sc, k[1] * sc, k[2] * sc); }
      PA.geo.attributes.position.needsUpdate = true; PA.geo.attributes.color.needsUpdate = true;
      // la trappe, le rai de lumière, Nemo qui monte
      U.ouvrir(sm(48.5, 50.5, t)); U.trou.material.emissiveIntensity = 1.4 * sm(48.5, 50, t); rai.material.opacity = .32 * sm(48.5, 50, t) * (1 - sm(51.5, 53, t) * .85); lumT.intensity = 10 * sm(48.5, 50, t);
      { const de = NA.position.y + 2.33, mt = sm(50, 52.5, t); NE.visible = t > 50; NE.position.set(XH, de - 1.9 * (1 - mt), Z0 + .1); NE.rotation.y = 0; NE.userData.poser && NE.userData.poser("debout", now); const Pb = NE.userData.parts; if (t > 53 && t < 58) Pb.bras[0].e.rotation.x = -1.2 - Math.sin(t * 2) * .1; if (t > 64 && t < 70) { Pb.bras[0].e.rotation.x = -1.9; Pb.bras[0].e.rotation.z = -.4; } }   // (il nous fait signe, puis montre la trappe)
      dire(53.2, t, "Ne craignez rien. Je suis le capitaine Nemo… et voici le Nautilus.", 5000);
      dire(58.6, t, "Une créature s'est éveillée dans les profondeurs. Si elle remonte la Seine, Paris est perdu.", 5200);
      dire(64.2, t, "J'ai besoin de vous. Vite, montez à bord !", 5000);
      // la passerelle, puis on monte à bord
      const ps = sm(69, 71.5, t); pas.scale.z = Math.max(.001, ps * pas.userData.lg); pas.position.y = NA.position.y + 2.33;
      if (t > 71.5) { const w = sm(71.5, 78.5, t), A = [-59.2, YB, 20.3], B = [XH, YB, 17.9], C = [XH, pas.position.y, Z0 + .95], D2 = [XH, pas.position.y, Z0 + .1]; let q;
        if (w < .3) { const u = w / .3; q = A.map((a, k) => a + (B[k] - a) * u); } else if (w < .8) { const u = (w - .3) / .5; q = B.map((a, k) => a + (C[k] - a) * u); } else { const u = (w - .8) / .2; q = C.map((a, k) => a + (D2[k] - a) * u); }
        const dx = q[0] - p.g.position.x, dz = q[2] - p.g.position.z; if (Math.hypot(dx, dz) > .002) p.g.rotation.y = Math.atan2(dx, dz); p.g.position.set(q[0], q[1], q[2]); if (p.g.userData.poser) p.g.userData.poser("marche", now);
        if (w > .99) { p.g.visible = false; } NE.visible = t < 72.5 ? true : t < 74 ? (NE.position.y -= 0, true) : false; }
      if (t > 78.5) voile.style.opacity = "1";
      if (t > 44.5 && t < 51 && titre.style.opacity !== "1") { titre.style.opacity = "1"; titre.style.letterSpacing = ".32em"; } else if (t >= 51 && titre.style.opacity === "1") titre.style.opacity = "0";
      // la caméra
      let i = 0; while (i < PL.length - 1 && t >= PL[i + 1].t) i++; const P = PL[i], tb = i < PL.length - 1 ? PL[i + 1].t : FIN, u = Math.min(1, Math.max(0, (t - P.t) / (tb - P.t))), e = u * u * (3 - 2 * u);
      const v = typeof P.v === "function" ? P.v() : P.v, vv = Array.isArray(v) ? v : [v.x, v.y, v.z], sh = P.sh ? .03 : 0;
      c.position.set(P.a[0] + (P.b[0] - P.a[0]) * e + Math.sin(now / 90) * sh, P.a[1] + (P.b[1] - P.a[1]) * e + Math.sin(now / 70) * sh, P.a[2] + (P.b[2] - P.a[2]) * e); c.lookAt(vv[0], vv[1], vv[2]); M.cine.fov = P.fov; } };
}
({ sortieNautilus, nautilus3D, fabNemo })
