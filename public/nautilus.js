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
  add(new THREE.PlaneGeometry(3.4, 5.2), M({ map: tapT, roughness: .95 }), .4, .012, 0, -Math.PI / 2, 0, Math.PI / 2);
  // les murs : la baie sur le mur de gauche (z = -LZ) — un mur percé d'un grand trou rond
  const RB = 1.55, YB2 = 1.65; { const sh = new THREE.Shape(); sh.moveTo(-LX, 0); sh.lineTo(LX, 0); sh.lineTo(LX, HM); sh.lineTo(-LX, HM); sh.closePath(); const ho = new THREE.Path(); ho.absarc(0, YB2, RB, 0, Math.PI * 2, true); sh.holes.push(ho);
    const geo = new THREE.ShapeGeometry(sh, 48); const uv = geo.attributes.uv, p = geo.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / 3.5, p.getY(i) / 2.4); add(geo, mTole, 0, 0, -LZ); }
  add(new THREE.PlaneGeometry(LX * 2, HM), mTole, 0, HM / 2, LZ, 0, Math.PI);
  for (const sx of [-1, 1]) add(new THREE.PlaneGeometry(LZ * 2, HM), mTole, sx * LX, HM / 2, 0, 0, -sx * Math.PI / 2);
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
  for (const sz of [-1, 1]) for (let x = -LX + .9; x < LX - .5; x += 1.6) { if (sz < 0 && Math.abs(x) < RB + .5) continue; add(new THREE.BoxGeometry(1.4, .9, .05), bois, x, .45, sz * (LZ - .04)); add(new THREE.BoxGeometry(1.1, .62, .03), bois2, x, .45, sz * (LZ - .07)); }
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
  const BIB = new THREE.Group(); BIB.position.set(-3.6, 0, LZ - .25); g.add(BIB); add(new THREE.BoxGeometry(3.4, 2.2, .04), bois, 0, 1.1, .18, 0, 0, 0, BIB); for (const sx of [-1, 1]) add(new THREE.BoxGeometry(.06, 2.2, .4), bois, sx * 1.68, 1.1, 0, 0, 0, 0, BIB); add(new THREE.BoxGeometry(3.42, .12, .44), bois2, 0, 2.2, 0, 0, 0, 0, BIB);
  { const n = PEU ? 90 : 180, im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), M({ roughness: .6 }), n), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), cl = new THREE.Color(); let k = 0;
    for (let sh2 = 0; sh2 < 5; sh2++) { let x = -1.6; while (x < 1.55 && k < n) { const w = .035 + rnd() * .03, hh = .26 + rnd() * .12; m4.compose(new THREE.Vector3(x + w / 2, .15 + sh2 * .42 + hh / 2, .02), q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), rnd() < .06 ? .2 : 0), new THREE.Vector3(w, hh, .26)); im.setMatrixAt(k, m4); im.setColorAt(k, cl.set(["#b02828", "#2a7a4a", "#3a3a9a", "#9a6a24", "#c8a040", "#7a2020"][k % 6])); x += w + .004; k++; } add(new THREE.BoxGeometry(3.3, .03, .36), bois2, 0, .135 + sh2 * .42, 0, 0, 0, 0, BIB); }
    im.count = k; BIB.add(im); }
  // les vitrines de coquillages et de coraux
  for (const vx of [1.0, 3.6]) { const V = new THREE.Group(); V.position.set(vx, 0, LZ - .55); g.add(V); add(new THREE.BoxGeometry(1.8, .85, .7), bois, 0, .42, 0, 0, 0, 0, V); add(new THREE.BoxGeometry(1.7, .02, .62), M({ color: 0x1a3a2a, roughness: .9 }), 0, .86, 0, 0, 0, 0, V);
    const verre = add(new THREE.BoxGeometry(1.76, .4, .66), new THREE.MeshStandardMaterial({ color: 0xcfefff, transparent: true, opacity: .18, roughness: .05, metalness: .2, depthWrite: false }), 0, 1.07, 0, 0, 0, 0, V);
    for (let k = 0; k < 7; k++) { const col = [0xff7a8a, 0xf4e0c0, 0xffb060, 0xd070ff, 0x60e0d0, 0xfff0e0, 0xff5060][k], x = -.7 + k * .23; if (k % 2) { const s = add(new THREE.SphereGeometry(.07, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), M({ color: col, roughness: .3, emissive: col, emissiveIntensity: .15 }), x, .87, (k % 3 - 1) * .15, 0, 0, 0, V); s.scale.set(1.2, .6, 1); }
      else for (let b = 0; b < 4; b++) add(new THREE.CylinderGeometry(.008, .014, .16 + rnd() * .1, 5), M({ color: col, emissive: col, emissiveIntensity: .25 }), x + (b - 1.5) * .02, .95, (k % 3 - 1) * .15, 0, 0, (b - 1.5) * .3, V); }
    add(new THREE.SphereGeometry(.05, 16, 12), M({ color: 0xfff8f0, roughness: .1, metalness: .3, emissive: 0xfff0e0, emissiveIntensity: .3 }), .55, .92, .1, 0, 0, 0, V); }   // (une perle)
  // les tableaux de marine dans leurs cadres dorés
  const marine = (k) => T(256, 192, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, ["#e8c898", "#9ab8c8", "#e8a878"][k]); gr.addColorStop(.55, ["#6a8aa0", "#4a6a80", "#a86a58"][k]); gr.addColorStop(1, "#1a2a3a"); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.fillStyle = "rgba(255,255,255,.25)"; for (let i = 0; i < 30; i++) c.fillRect(rnd() * w, h * .6 + rnd() * h * .4, 10 + rnd() * 20, 2); c.fillStyle = "#2a1a10"; c.beginPath(); c.moveTo(w * .3, h * .62); c.lineTo(w * .7, h * .62); c.lineTo(w * .65, h * .7); c.lineTo(w * .35, h * .7); c.fill(); c.fillRect(w * .48, h * .2, 4, h * .42); c.fillStyle = "#f4ecd8"; c.beginPath(); c.moveTo(w * .5, h * .22); c.lineTo(w * .66, h * .5); c.lineTo(w * .5, h * .55); c.fill(); });
  [[-6.95, 1.75, -1.3, Math.PI / 2, 0], [-6.95, 1.75, 1.3, Math.PI / 2, 1], [5.2, 1.8, LZ - .03, Math.PI, 2], [-1.2, 1.85, LZ - .03, Math.PI, 0]].forEach(([x, y, z, ry, k]) => { const F = new THREE.Group(); F.position.set(x, y, z); F.rotation.y = ry; g.add(F); add(new THREE.PlaneGeometry(.9, .66), M({ map: marine(k), roughness: .8 }), 0, 0, .03, 0, 0, 0, F); add(new THREE.BoxGeometry(1.04, .8, .04), laiton, 0, 0, 0, 0, 0, 0, F); });
  // l'orgue, au fond : la console de bois sculpté, le clavier, l'éventail de tuyaux dorés, le médaillon
  const ORG = new THREE.Group(); ORG.position.set(LX - .55, 0, 0); ORG.rotation.y = -Math.PI / 2; g.add(ORG);
  add(new THREE.BoxGeometry(2.4, 1.0, .9), bois, 0, .5, 0, 0, 0, 0, ORG); add(new THREE.BoxGeometry(2.0, .06, .3), M({ color: 0xf4f0e4, roughness: .3 }), 0, .88, .38, -.15, 0, 0, ORG); add(new THREE.BoxGeometry(2.0, .05, .25), M({ color: 0xf4f0e4, roughness: .3 }), 0, .98, .3, -.15, 0, 0, ORG);
  { const nT = PEU ? 15 : 23, orT = M({ color: 0xe8be5a, metalness: .9, roughness: .22, emissive: 0x6a4410, emissiveIntensity: .6 }); for (let k = 0; k < nT; k++) { const u = (k - (nT - 1) / 2) / ((nT - 1) / 2), hh = 1.1 + (1 - u * u) * 1.5; add(new THREE.CylinderGeometry(.055, .055, hh, 12), orT, u * 1.15, 1.05 + hh / 2, -.15 - (1 - Math.abs(u)) * .08, 0, 0, 0, ORG); add(new THREE.ConeGeometry(.055, .1, 12), orT, u * 1.15, 1.05 - .05, -.15 - (1 - Math.abs(u)) * .08, Math.PI, 0, 0, ORG); }
    const med = add(new THREE.TorusGeometry(.32, .05, 8, 32), orT, 0, 2.95, .05, 0, 0, 0, ORG); add(new THREE.CircleGeometry(.3, 32), M({ color: 0x14324a, emissive: 0x2080a0, emissiveIntensity: .5 }), 0, 2.95, .04, 0, 0, 0, ORG); }
  // l'entrée : l'échelle de laiton qui descend de la trappe (le rai de lumière du dehors)
  for (const sz of [-.25, .25]) add(new THREE.CylinderGeometry(.025, .025, 3.6, 8), laiton, -LX + .7, 1.8, sz); for (let k = 0; k < 10; k++) add(new THREE.CylinderGeometry(.018, .018, .5, 6), laiton, -LX + .7, .2 + k * .36, 0, Math.PI / 2);
  // les lampes : des globes dorés aux arceaux, la lampe de la table
  const LAMP = []; for (const x of [-4.8, -1.6, 1.6, 4.8]) { const b = add(new THREE.SphereGeometry(.12, 14, 10), new THREE.MeshBasicMaterial({ color: 0xffd8a0 }), x, HM + .6, 0); LAMP.push(b); add(new THREE.CylinderGeometry(.01, .01, .6, 5), laiton, x, HM + .95, 0); }
  // la table de cartes, au milieu, la carte marine dépliée, le globe
  add(new THREE.CylinderGeometry(.55, .55, .05, 24), bois2, -2.0, .78, -.4); add(new THREE.CylinderGeometry(.06, .12, .76, 10), bois, -2.0, .38, -.4);
  add(new THREE.PlaneGeometry(.7, .5), M({ map: T(256, 180, (c, w, h) => { c.fillStyle = "#e8dcb8"; c.fillRect(0, 0, w, h); c.strokeStyle = "#7a5a30"; c.lineWidth = 1.5; for (let i = 0; i < 8; i++) { c.beginPath(); c.moveTo(0, i * 24); c.bezierCurveTo(w * .3, i * 24 + 20, w * .6, i * 24 - 20, w, i * 24 + 6); c.stroke(); } c.fillStyle = "#b0905a"; c.beginPath(); c.ellipse(w * .6, h * .5, 40, 22, .4, 0, 7); c.fill(); c.strokeStyle = "#a02020"; c.setLineDash([4, 4]); c.beginPath(); c.moveTo(20, h - 20); c.bezierCurveTo(80, 60, 150, 140, w * .6, h * .5); c.stroke(); }), roughness: .9 }), -2.0, .81, -.4, -Math.PI / 2, 0, .3);
  add(new THREE.SphereGeometry(.12, 20, 14), M({ color: 0x3a6a8a, roughness: .5, emissive: 0x0a1a2a }), -1.75, .98, -.55); add(new THREE.TorusGeometry(.14, .01, 6, 24), laiton, -1.75, .98, -.55, 0, .5, 0);
  // la barre du Nautilus, près de l'orgue : la grande roue de bois et de laiton sur sa colonne, face à la baie
  const BARRE = new THREE.Group(); BARRE.position.set(LX - 2.3, 0, -1.4); BARRE.rotation.y = Math.PI * .85; g.add(BARRE);
  add(new THREE.CylinderGeometry(.1, .16, 1.1, 14), laiton, 0, .55, 0, 0, 0, 0, BARRE); add(new THREE.CylinderGeometry(.22, .26, .08, 18), laiton, 0, .04, 0, 0, 0, 0, BARRE);
  const ROUE = new THREE.Group(); ROUE.position.set(0, 1.28, .14); BARRE.add(ROUE); add(new THREE.TorusGeometry(.42, .035, 8, 40), bois2, 0, 0, 0, 0, 0, 0, ROUE); add(new THREE.TorusGeometry(.42, .012, 6, 40), laiton, 0, 0, .03, 0, 0, 0, ROUE);
  add(new THREE.CylinderGeometry(.08, .08, .08, 16), laiton, 0, 0, 0, Math.PI / 2, 0, 0, ROUE); for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2, sp = add(new THREE.CylinderGeometry(.016, .016, .66, 6), bois2, Math.cos(a) * .3, Math.sin(a) * .3, 0, 0, 0, a + Math.PI / 2, ROUE); sp.scale.y = .9;
    const po = add(new THREE.CylinderGeometry(.022, .03, .16, 8), bois2, Math.cos(a) * .55, Math.sin(a) * .55, 0, 0, 0, a + Math.PI / 2, ROUE); add(new THREE.SphereGeometry(.03, 8, 6), laiton, Math.cos(a) * .64, Math.sin(a) * .64, 0, 0, 0, 0, ROUE); }
  add(new THREE.CylinderGeometry(.2, .2, .06, 20), M({ color: 0x14243a, emissive: 0x3080c0, emissiveIntensity: .6 }), 0, 1.0, .1, Math.PI / 2 - .5, 0, 0, BARRE);   // (le cadran de profondeur)
  g.userData = { BAIE, vitre, RB, YB2, LX, LZ, LAMP, ORG, BARRE, ROUE };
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
    const s = .5 + rnd() * 1.1, zz = -2 - Math.pow(rnd(), 1.6) * 16; M2.scale.setScalar(s); M2.position.set((rnd() - .5) * (8 - zz * 1.1), (rnd() - .5) * (6 - zz * .7), zz); M2.userData = { cha, fil, hal, ph: rnd() * 6, v: .15 + rnd() * .25, x0: M2.position.x, y0: M2.position.y }; g.add(M2); MED.push(M2); }
  // le plancton qui brille : des voiles de petites lumières de couleur, en profondeur
  const plT = new THREE.CanvasTexture(toile(512, 512, (x) => { for (let i = 0; i < 700; i++) { const px = Math.random() * 512, py = Math.random() * 512, r = .6 + Math.random() * 2.2; x.fillStyle = ["#7af0ff", "#ff9ae0", "#c8a0ff", "#a0ffb0", "#fff0a0"][i % 5]; x.globalAlpha = .4 + Math.random() * .6; x.beginPath(); x.arc(px, py, r, 0, 7); x.fill(); } }));
  const PLA = [0, 1].map(k => { const m = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), new THREE.MeshBasicMaterial({ map: plT, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); m.position.set(0, 0, -6 - k * 7); g.add(m); return m; });
  // les poissons : des bancs argentés et dorés qui tournent
  const NP = PEU ? 70 : 160, pg = new THREE.SphereGeometry(.1, 12, 8); { const P = pg.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i); P.setXYZ(i, x * 2.1, P.getY(i) * (x < 0 ? .75 + x * 2 : .95), P.getZ(i) * .42); } pg.computeVertexNormals(); }   // (un corps de poisson, effilé vers la queue)
  const qg = new THREE.BufferGeometry(); qg.setAttribute("position", new THREE.Float32BufferAttribute([-.18, 0, 0, -.33, .1, 0, -.33, -.1, 0], 3)); qg.computeVertexNormals();
  const matP = new THREE.MeshBasicMaterial({ color: 0xffffff, fog: false }), POI = new THREE.InstancedMesh(pg, matP, NP), QUE = new THREE.InstancedMesh(qg, new THREE.MeshBasicMaterial({ color: 0xffffff, fog: false, side: THREE.DoubleSide }), NP), pd = [];
  for (let i = 0; i < NP; i++) { const ban = i % 4; pd.push({ ban, r: 2 + rnd() * 1.6, ph: rnd() * 6.3, y: (rnd() - .5) * 1.4, v: .4 + rnd() * .2, cx: [-6, 5, -2, 8][ban], cy: [1.5, -1, 3, 2][ban], cz: [-7, -9, -12, -6][ban] }); POI.setColorAt(i, new THREE.Color([0xd8e8f0, 0xffc040, 0xff8040, 0x80e0ff][ban])); QUE.setColorAt(i, new THREE.Color([0xb8c8d0, 0xffa020, 0xff6020, 0x60c0ff][ban])); }
  POI.frustumCulled = QUE.frustumCulled = false; g.add(POI); g.add(QUE); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), V3 = new THREE.Vector3(), S3 = new THREE.Vector3(1, 1, 1);
  const anime = (t, dt, P) => {   // P : { couleur (THREE.Color), rais (0..1), bulles (0..1), meduses (0..1), poissons (0..1), monte (vitesse des bulles), }
    fond.material.color.copy(P.couleur); RAIS.forEach((m, i) => { m.material.opacity = P.rais * (.12 + .08 * Math.sin(t * .6 + i)); });
    for (let i = 0; i < NB; i++) { let y = bp[i * 3 + 1] + dt * (P.monte || 1.2) * (.6 + (i % 5) * .2); if (y > 7) y = -7; bp[i * 3 + 1] = y; } bg.attributes.position.needsUpdate = true; BUL.material.opacity = .8 * P.bulles;
    MED.forEach((m, i) => { const u = m.userData, on = i / MED.length < P.meduses, pu = Math.sin(t * 1.6 + u.ph); m.visible = on; if (!on) return; u.cha.scale.set(1 + pu * .12, .7 - pu * .14, 1 + pu * .12); m.position.y = u.y0 + Math.sin(t * u.v + u.ph) * 1.2 + (t * u.v * .3 % 4); m.position.x = u.x0 + Math.sin(t * .2 + u.ph) * .8;
      u.hal.material.opacity = .35 + .25 * (pu * .5 + .5); u.fil.forEach(l => { const p = l.geometry.attributes.position; for (let j = 0; j <= 8; j++) { const a = l.userData.a; p.setXYZ(j, Math.cos(a) * .3 + Math.sin(t * 2 + j * .6 + a) * .06 * j, -j * .28, Math.sin(a) * .3 + Math.cos(t * 1.7 + j * .5) * .06 * j); } p.needsUpdate = true; }); });
    for (let i = 0; i < NP; i++) { const d = pd[i], on = i / NP < P.poissons, a = d.ph + t * d.v; if (!on) { m4.makeScale(0, 0, 0); POI.setMatrixAt(i, m4); QUE.setMatrixAt(i, m4); continue; } V3.set(d.cx + Math.cos(a) * d.r * 1.8, d.cy + d.y + Math.sin(t + i) * .1, d.cz + Math.sin(a) * d.r); e.set(0, -a - Math.PI / 2 + Math.PI, Math.sin(t * 6 + i) * .15); q.setFromEuler(e); m4.compose(V3, q, S3); POI.setMatrixAt(i, m4); QUE.setMatrixAt(i, m4); }
    POI.instanceMatrix.needsUpdate = QUE.instanceMatrix.needsUpdate = true; PLA.forEach((q2, i) => { q2.material.opacity = P.plancton * (.4 + .4 * Math.sin(t * 2 + i)); q2.rotation.z = t * .02 * (i ? -1 : 1); }); };
  g.userData = { anime, fond, MED, POI };
  return g; }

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
  // l'intérieur : le salon et la mer derrière la baie, loin du quai (les lampes n'éclairent que lui) ; préparé dès le début, derrière le noir
  const OFF = new THREE.Vector3(20000, 0, 20000), IN = new THREE.Group(); IN.position.copy(OFF); IN.visible = false; SC.add(IN); const SA = salonNautilus(PEU), SU = SA.userData; IN.add(SA);
  const MER = merNautilus(PEU); MER.position.set(0, SU.YB2, -SU.LZ); IN.add(MER);
  const LUM = []; for (const x of [-4.8, -1.6, 1.6, 4.8]) { const l = new THREE.PointLight(0xffc888, 6, 9, 1.6); l.position.set(x, 3.6, 0); IN.add(l); LUM.push(l); }
  const lumB = new THREE.PointLight(0x40c0ff, 8, 7, 1.5); lumB.position.set(0, 1.7, -2.2); IN.add(lumB); const lumO = new THREE.PointLight(0xffb050, 5, 5, 1.5); lumO.position.set(5.6, 2.6, 0); IN.add(lumO);
  const hemi = new THREE.HemisphereLight(0xffe0c0, 0x402010, 0); IN.add(hemi);
  const W2 = (x, y, z) => [OFF.x + x, OFF.y + y, OFF.z + z];   // (du salon au monde)
  const C1 = new THREE.Color(0x3a5a3a), C2 = new THREE.Color(0x1a8ab0), C3 = new THREE.Color(0x082a50), CC = new THREE.Color(), fog0 = SC.fog;
  // les bandes noires du cinéma, le titre ; on prépare tout (les matériaux) derrière un noir, pour qu'il n'y ait pas d'à-coup pendant le film
  const C0 = M.ctx.conteneur || document.body, bande = (h) => { const b = document.createElement("div"); b.style.cssText = `position:absolute;left:0;right:0;${h}:0;height:0;background:#000;transition:height 1.6s ease;z-index:39;pointer-events:none`; C0.appendChild(b); return b; }, B1 = bande("top"), B2 = bande("bottom");
  const titre = document.createElement("div"); titre.style.cssText = "position:absolute;left:0;right:0;top:34%;text-align:center;z-index:41;pointer-events:none;opacity:0;transition:opacity 2.2s ease, letter-spacing 9s ease;font:700 clamp(34px,8vw,92px)/1 Georgia,'Times New Roman',serif;letter-spacing:.12em;color:#f3d27a;text-shadow:0 0 18px rgba(255,200,90,.65),0 0 60px rgba(60,220,210,.45),0 4px 10px #000";
  titre.innerHTML = "NAUTILUS<div style='font:italic 400 clamp(14px,2.6vw,26px)/1.6 Georgia,serif;letter-spacing:.3em;color:#bfeee8;margin-top:12px'>les merveilles des profondeurs</div>"; C0.appendChild(titre);
  voile.style.transition = "none"; voile.style.opacity = "1"; NA.visible = NE.visible = IN.visible = true; hemi.intensity = .5; try { M.rendu.compile(SC, c); } catch (e) {} NA.visible = NE.visible = IN.visible = false;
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
    { t: 70, a: [-51, -3.3, 3.5], b: [-55, -3.0, 5], v: () => [XH, -4.6, 15.5], fov: [44, 56] }], FIN = 177;   // depuis la Seine : la passerelle, on monte à bord   // la passerelle ; on monte à bord
  const fin = () => { if (fini) return; fini = true; try { mus.pause(); } catch (e) {} voile.style.opacity = "1";
    setTimeout(() => { B1.remove(); B2.remove(); titre.remove(); SC.remove(IN); SC.fog = fog0; SC.remove(G); G.traverse(q => { if (q.geometry) q.geometry.dispose(); }); finCine(); p.g.position.copy(p0); p.g.rotation.y = r0; p.g.visible = true; placerCamera(true); L.cineNaut = false; voile.style.opacity = "0"; setTimeout(() => voile.remove(), 1000);
      if (window.__nautSuite) window.__nautSuite(); else stFilm("À suivre… La plongée arrive bientôt.", 4000); }, 950); };
  /* (10.387) l'intérieur, sur la suite de la musique : 80 s on descend l'échelle sous la trappe ; 86 s le salon se découvre, Nemo nous précède ; 98 s il nous accueille devant la baie ;
     108 s « Plongée ! » — l'eau de la Seine monte sur la vitre, les bulles ; 122 s le bleu, les rais de lumière, les premiers poissons ; 134 s les premières méduses ;
     144 s la musique éclate : la nuée de méduses, nous deux en ombres devant la baie ; 160 s « Prenez la barre » ; 172 s la barre, et l'on plonge vers la suite */
  let entre = false; const dits2 = new Set(), dire2 = (k, t, txt, ms, nom) => { if (t >= k && !dits2.has(k)) { dits2.add(k); stFilm(txt, ms, nom || "Capitaine Nemo"); } };
  const PL2 = [
    { t: 79.6, a: [-6.3, 4.4, .05], b: [-6.3, 1.75, .05], v: [-2, 1.2, -.3], fov: [56, 66] },   // on descend l'échelle
    { t: 86, a: [-5.6, 1.62, .4], b: [1.2, 1.7, .7], v: [6.5, 1.9, -.2], fov: [52, 62] },   // le salon se découvre : la voûte, la bibliothèque, l'orgue au fond
    { t: 98, a: [1.6, 1.6, 1.4], b: [1.2, 1.62, 1.1], v: () => tete(), fov: [42, 52] },   // Nemo devant la baie
    { t: 108, a: [.6, 1.6, -.9], b: [.3, 1.62, -1.6], v: [0, 1.65, -3.5], fov: [48, 58], sh: 1 },   // la plongée : l'eau monte sur la vitre
    { t: 122, a: [0, 1.66, -1.2], b: [0, 1.66, -2.2], v: [0, 1.66, -6], fov: [50, 60] },   // le bleu, les rais, les poissons : on s'approche de la baie
    { t: 134, a: [-.35, 1.7, -2.35], b: [.35, 1.62, -2.45], v: [0, 1.7, -8], fov: [44, 54] },   // tout contre la vitre : les premières méduses
    { t: 144, a: [.2, 1.5, 2.2], b: [0, 1.75, 2.9], v: [0, 1.6, -3], fov: [54, 64] },   // le grand plan : nous deux en ombres devant la nuée de méduses
    { t: 155, a: [-2.2, 1.4, -1.6], b: [-1.6, 1.55, -1.9], v: () => tete(), fov: [40, 50] },   // Nemo se tourne vers nous
    { t: 163, a: [2.4, 1.95, .6], b: [3.3, 1.75, -.1], v: [SU.LX - 2.3, 1.2, -1.4], fov: [46, 56] }];   // la barre
  const salon = (t, dt, now) => {
    if (!entre) { entre = true; IN.visible = true; G.visible = false; SC.fog = null; hemi.intensity = .5; p.g.visible = true; IN.add(NE); NE.visible = true; NE.position.set(-5.2, 0, -.4); voile.style.opacity = "0"; }
    // la mer, selon la profondeur
    const k1 = sm(108, 124, t), k2 = sm(130, 146, t); CC.copy(C1).lerp(C2, k1).lerp(C3, k2);
    MER.userData.anime(t, dt, { couleur: CC, rais: t < 108 ? .2 : .2 + .8 * k1 * (1 - k2 * .7), bulles: t < 108 ? .2 : 1 - k2 * .6, meduses: sm(134, 150, t), poissons: sm(120, 132, t) * (1 - sm(150, 160, t) * .4), monte: t < 108 ? 1 : 1 + 6 * (1 - sm(112, 124, t)), plancton: sm(128, 146, t) });
    lumB.color.copy(CC).lerp(new THREE.Color(0x60e0ff), .5); lumB.intensity = 6 + 6 * sm(140, 150, t);
    LUM.forEach((l, i) => { l.intensity = t > 108 && t < 112 ? (Math.sin(now / 40 + i * 2) > 0 ? 6 : 1) : t > 144 ? 3.5 : 6; });   // (les lampes vacillent quand on plonge ; plus douces devant les méduses)
    // Nemo : il nous précède jusqu'à la baie, s'y retourne, puis va vers la barre
    const NP = [[79.6, -5.2, -.4], [86, -5.2, -.4], [96, -.6, -1.7], [155, -.6, -1.7], [163, SU.LX - 2.9, -1.2]]; let j = 0; while (j < NP.length - 2 && t >= NP[j + 1][0]) j++; const A0 = NP[j], A1 = NP[j + 1], u = Math.min(1, Math.max(0, (t - A0[0]) / (A1[0] - A0[0])));
    const nx = A0[1] + (A1[1] - A0[1]) * u, nz = A0[2] + (A1[2] - A0[2]) * u, bouge = u > 0 && u < 1 && (A1[1] !== A0[1] || A1[2] !== A0[2]); NE.position.set(nx, 0, nz);
    if (bouge) { NE.rotation.y = Math.atan2(A1[1] - A0[1], A1[2] - A0[2]); NE.userData.poser("marche", now); } else { NE.userData.poser("debout", now); NE.rotation.y = t > 98 && t < 108 ? .9 : t >= 108 && t < 155 ? Math.PI : t >= 155 && t < 163 ? .6 : NE.rotation.y; }
    if (t > 160 && t < 166) { const Pb = NE.userData.parts; Pb.bras[0].e.rotation.x = -1.4; Pb.bras[0].e.rotation.z = -.6; }   // (il montre la barre)
    // nous : on descend l'échelle, on suit Nemo jusqu'à la baie, puis jusqu'à la barre
    const MP = [[79.6, -6.3, .1, 3.6], [85, -6.3, .1, 0], [88, -5.4, .3, 0], [99, 1.0, -1.0, 0], [160, 1.0, -1.0, 0], [168, SU.LX - 2.3, -.75, 0]]; let jm = 0; while (jm < MP.length - 2 && t >= MP[jm + 1][0]) jm++; const B0 = MP[jm], B1 = MP[jm + 1], w = Math.min(1, Math.max(0, (t - B0[0]) / (B1[0] - B0[0])));
    const px = B0[1] + (B1[1] - B0[1]) * w, pz = B0[2] + (B1[2] - B0[2]) * w, py = B0[3] + (B1[3] - B0[3]) * w; p.g.position.set(OFF.x + px, OFF.y + py, OFF.z + pz);
    if (w > 0 && w < 1 && (B1[1] !== B0[1] || B1[2] !== B0[2])) { p.g.rotation.y = Math.atan2(B1[1] - B0[1], B1[2] - B0[2]); p.g.userData.poser && p.g.userData.poser("marche", now); } else { p.g.userData.poser && p.g.userData.poser("debout", now); if (t > 99 && t < 160) p.g.rotation.y = Math.PI; if (t > 168) p.g.rotation.y = Math.PI * .85 + Math.PI; }
    SU.ROUE.rotation.z = t > 168 ? Math.sin((t - 168) * 1.2) * .5 : 0;
    // les paroles (à nous : ni le roman, ni le film — des mots pour ce voyage)
    dire2(99.5, t, "Bienvenue à bord du Nautilus. Ici, sous la mer, nous sommes libres.", 5200);
    dire2(105, t, "Accrochez-vous… Plongée !", 3200);
    dire2(123, t, "La Seine nous a laissés passer. Voici la mer… la vraie.", 5000);
    dire2(146.5, t, "Regardez. Peu d'hommes ont vu ce que vous voyez en ce moment.", 5600);
    dire2(156, t, "La créature se cache plus loin, au-delà de l'Atlantide. Le Nautilus vous obéira.", 5600);
    dire2(162.5, t, "Prenez la barre !", 3600);
    if (t > 174) { voile.style.background = "radial-gradient(circle, #bff4ff, #0a6aa0)"; voile.style.opacity = "1"; }
    // la caméra
    let i = 0; while (i < PL2.length - 1 && t >= PL2[i + 1].t) i++; const P = PL2[i], tb = i < PL2.length - 1 ? PL2[i + 1].t : FIN, uu = Math.min(1, Math.max(0, (t - P.t) / (tb - P.t))), e = uu * uu * (3 - 2 * uu);
    const v = typeof P.v === "function" ? P.v() : W2(...P.v), vv = Array.isArray(v) ? v : [v.x, v.y, v.z], sh = P.sh ? .025 : 0;
    const roulis = t > 108 && t < 122 ? Math.sin(t * 1.3) * .04 * (1 - sm(116, 122, t)) : 0;
    c.position.set(...W2(P.a[0] + (P.b[0] - P.a[0]) * e + Math.sin(now / 90) * sh, P.a[1] + (P.b[1] - P.a[1]) * e + Math.sin(now / 70) * sh, P.a[2] + (P.b[2] - P.a[2]) * e)); c.up.set(Math.sin(roulis), Math.cos(roulis), 0); c.lookAt(vv[0], vv[1], vv[2]); c.up.set(0, 1, 0); M.cine.fov = P.fov; };
  M.passerBtn = boutonPasser(fin);
  M.cine = { gel: true, fov: [48, 60], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, t = window.__nautForceT != null ? window.__nautForceT : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now;
      window.__nautT = t; if (t > FIN || (window.__nautForceT == null && tr > FIN + 30) || !M || M.L !== L) { fin(); return; }
      if (t >= 79.6) { salon(t, dt, now); return; }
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
