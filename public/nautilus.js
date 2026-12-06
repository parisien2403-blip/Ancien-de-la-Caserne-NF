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
    const s = .5 + rnd() * 1.1, zz = -2 - Math.pow(rnd(), 1.6) * 16; M2.scale.setScalar(s); M2.position.set((rnd() - .5) * (8 - zz * 1.1), (rnd() - .5) * (6 - zz * .7), zz); M2.userData = { cha, coe, fil, hal, ph: rnd() * 6, v: .15 + rnd() * .25, x0: M2.position.x, y0: M2.position.y }; g.add(M2); MED.push(M2); }
  // le plancton qui brille : des voiles de petites lumières de couleur, en profondeur
  const plT = new THREE.CanvasTexture(toile(512, 512, (x) => { for (let i = 0; i < 700; i++) { const px = Math.random() * 512, py = Math.random() * 512, r = .6 + Math.random() * 2.2; x.fillStyle = ["#7af0ff", "#ff9ae0", "#c8a0ff", "#a0ffb0", "#fff0a0"][i % 5]; x.globalAlpha = .4 + Math.random() * .6; x.beginPath(); x.arc(px, py, r, 0, 7); x.fill(); } }));
  const PLA = [0, 1].map(k => { const m = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), new THREE.MeshBasicMaterial({ map: plT, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); m.position.set(0, 0, -6 - k * 7); g.add(m); return m; });
  // les poissons : des bancs argentés et dorés qui tournent
  const NP = PEU ? 70 : 160, PG = nPoissonGeo(), pg = PG.corps, qg = PG.queue;   /* (10.388 : de vrais poissons : corps, nageoires, œil, queue fourchue qui bat) */
  const matP = new THREE.MeshBasicMaterial({ color: 0xffffff, vertexColors: true, fog: false }), POI = new THREE.InstancedMesh(pg, matP, NP), QUE = new THREE.InstancedMesh(qg, new THREE.MeshBasicMaterial({ color: 0xffffff, vertexColors: true, fog: false, side: THREE.DoubleSide }), NP), pd = [];
  for (let i = 0; i < NP; i++) { const ban = i % 4; pd.push({ ban, r: 2 + rnd() * 1.6, ph: rnd() * 6.3, y: (rnd() - .5) * 1.4, v: .4 + rnd() * .2, s: .2 + rnd() * .12, cx: [-6, 5, -2, 8][ban], cy: [1.5, -1, 3, 2][ban], cz: [-7, -9, -12, -6][ban] }); POI.setColorAt(i, new THREE.Color([0xd8e8f8, 0xffc840, 0xff8a40, 0x60b0ff][ban])); QUE.setColorAt(i, new THREE.Color([0xb8c8d8, 0xffa020, 0xff6020, 0xffd040][ban])); }
  POI.frustumCulled = QUE.frustumCulled = false; g.add(POI); g.add(QUE); const m4 = new THREE.Matrix4(), mq = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), V3 = new THREE.Vector3(), S3 = new THREE.Vector3(1, 1, 1);
  const anime = (t, dt, P) => {   // P : { couleur (THREE.Color), rais (0..1), bulles (0..1), meduses (0..1), poissons (0..1), monte (vitesse des bulles), }
    fond.material.color.copy(P.couleur); RAIS.forEach((m, i) => { m.material.opacity = P.rais * (.12 + .08 * Math.sin(t * .6 + i)); });
    for (let i = 0; i < NB; i++) { let y = bp[i * 3 + 1] + dt * (P.monte || 1.2) * (.6 + (i % 5) * .2); if (y > 7) y = -7; bp[i * 3 + 1] = y; } bg.attributes.position.needsUpdate = true; BUL.material.opacity = .8 * P.bulles;
    MED.forEach((m, i) => { const u = m.userData, k = Math.max(0, Math.min(1, P.meduses * 1.6 - (i % 3) * .2)), on = k > .005, pu = Math.sin(t * 1.6 + u.ph); m.visible = on; if (!on) return; u.cha.scale.set(1 + pu * .12, .7 - pu * .14, 1 + pu * .12); m.position.y = u.y0 + Math.sin(t * u.v + u.ph) * 1.2;   /* (10.388 : elles se dévoilent toutes ensemble, en fondu) */ u.cha.material.opacity = .45 * k; u.coe.material.opacity = .6 * k; m.position.x = u.x0 + Math.sin(t * .2 + u.ph) * .8;
      u.hal.material.opacity = (.35 + .25 * (pu * .5 + .5)) * k; u.fil.forEach(l => { l.material.opacity = .55 * k; const p = l.geometry.attributes.position; for (let j = 0; j <= 8; j++) { const a = l.userData.a; p.setXYZ(j, Math.cos(a) * .3 + Math.sin(t * 2 + j * .6 + a) * .06 * j, -j * .28, Math.sin(a) * .3 + Math.cos(t * 1.7 + j * .5) * .06 * j); } p.needsUpdate = true; }); });
    for (let i = 0; i < NP; i++) { const d = pd[i], on = i / NP < P.poissons, a = d.ph + t * d.v; if (!on) { m4.makeScale(0, 0, 0); POI.setMatrixAt(i, m4); QUE.setMatrixAt(i, m4); continue; } V3.set(d.cx + Math.cos(a) * d.r * 1.8, d.cy + d.y + Math.sin(t + i) * .1, d.cz + Math.sin(a) * d.r); e.set(0, -a - Math.PI / 2 + Math.PI, Math.sin(t * 6 + i) * .15); q.setFromEuler(e); S3.setScalar(d.s); m4.compose(V3, q, S3); POI.setMatrixAt(i, m4); mq.makeRotationY(Math.sin(t * 9 + i) * .4); m4.multiply(mq); QUE.setMatrixAt(i, m4); }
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
  const lumC = new THREE.PointLight(0xffd8a0, 0, 6, 1.5); lumC.position.set(0, 2.4, -39.5); IN.add(lumC); const lumCB = new THREE.PointLight(0x60d0ff, 0, 7, 1.5); lumCB.position.set(0, 1.5, -41.4); IN.add(lumCB);   /* (le poste de pilotage) */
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
      try { fondsNautilus(L, o); } catch (e) { console.warn("nautilus fonds", e); } }, 950); };   /* (10.388 : la suite — on pilote le Nautilus) */
  /* (10.387) l'intérieur, sur la suite de la musique : 80 s on descend l'échelle sous la trappe ; 86 s le salon se découvre, Nemo nous précède ; 98 s il nous accueille devant la baie ;
     108 s « Plongée ! » — l'eau de la Seine monte sur la vitre, les bulles ; 122 s le bleu, les rais de lumière, les premiers poissons ; 134 s les premières méduses ;
     144 s la musique éclate : la nuée de méduses, nous deux en ombres devant la baie ; 160 s « Prenez la barre » ; 172 s la barre, et l'on plonge vers la suite */
  const CZ = -40, CAB = cabineNautilus(), CU = CAB.userData; CAB.position.z = CZ; CAB.visible = false; IN.add(CAB); let entre = false, cab = false; const dits2 = new Set(), dire2 = (k, t, txt, ms, nom) => { if (t >= k && !dits2.has(k)) { dits2.add(k); stFilm(txt, ms, nom || "Capitaine Nemo"); } };
  const PL2 = [
    { t: 79.6, a: [-6.3, 4.4, .05], b: [-6.3, 1.75, .05], v: [-2, 1.2, -.3], fov: [56, 66] },   // on descend l'échelle
    { t: 86, a: [-5.6, 1.62, .4], b: [1.2, 1.7, .7], v: [6.5, 1.9, -.2], fov: [52, 62] },   // le salon se découvre : la voûte, la bibliothèque, l'orgue au fond
    { t: 98, a: [1.6, 1.6, 1.4], b: [1.2, 1.62, 1.1], v: () => tete(), fov: [42, 52] },   // Nemo devant la baie
    { t: 108, a: [.6, 1.6, -.9], b: [.3, 1.62, -1.6], v: [0, 1.65, -3.5], fov: [48, 58], sh: 1 },   // la plongée : l'eau monte sur la vitre
    { t: 122, a: [0, 1.66, -1.2], b: [0, 1.66, -2.2], v: [0, 1.66, -6], fov: [50, 60] },   // le bleu, les rais, les poissons : on s'approche de la baie
    { t: 134, a: [-.35, 1.7, -2.35], b: [.35, 1.62, -2.45], v: [0, 1.7, -8], fov: [44, 54] },   // tout contre la vitre : les premières méduses
    { t: 144, a: [.2, 1.5, 2.2], b: [0, 1.75, 2.9], v: [0, 1.6, -3], fov: [54, 64] },   // le grand plan : nous deux en ombres devant la nuée de méduses
    { t: 155, a: [-2.2, 1.4, -1.6], b: [-1.6, 1.55, -1.9], v: () => tete(), fov: [40, 50] },   // Nemo se tourne vers nous
    { t: 157.4, a: [-2.6, 1.7, 1.7], b: [-.8, 1.7, 1.9], v: [6, 1.4, -.4], fov: [50, 60] },   // on le suit vers l'avant du navire
    // (10.388) le poste de pilotage : on s'y assoit, côte à côte, devant la grande vitre
    { t: 159.9, a: [0, 1.95, CZ + 1.3], b: [0, 1.8, CZ + 1.0], v: [0, 1.35, CZ - 7], fov: [52, 62] },   // de derrière les fauteuils : la vitre, la mer
    { t: 163.5, a: [-2.0, 1.35, CZ - .95], b: [-1.9, 1.38, CZ - .7], v: () => tete(), fov: [40, 50] },   // Nemo, assis, de profil
    { t: 167, a: [1.8, 1.5, CZ - .2], b: [1.65, 1.45, CZ - .35], v: [.75, 1.12, CZ - .65], fov: [42, 52] },   // nos mains sur la roue
    { t: 170.5, a: [0, 1.45, CZ + .9], b: [0, 1.38, CZ - .6], v: [0, 1.4, CZ - 12], fov: [54, 64] }];   // on avance vers la vitre… la mer nous appelle
  const salon = (t, dt, now) => {
    if (!entre) { entre = true; SU.BARRE.visible = false; IN.visible = true; G.visible = false; SC.fog = null; hemi.intensity = .5; p.g.visible = true; IN.add(NE); NE.visible = true; NE.position.set(-5.2, 0, -.4); voile.style.opacity = "0"; }
    // la mer, selon la profondeur
    const k1 = sm(108, 124, t), k2 = sm(130, 146, t); CC.copy(C1).lerp(C2, k1).lerp(C3, k2);
    MER.userData.anime(t, dt, { couleur: CC, rais: t < 108 ? .2 : .2 + .8 * k1 * (1 - k2 * .7), bulles: t < 108 ? .2 : 1 - k2 * .6, meduses: sm(134, 150, t), poissons: sm(120, 132, t) * (1 - sm(150, 160, t) * .4), monte: t < 108 ? 1 : 1 + 6 * (1 - sm(112, 124, t)), plancton: sm(128, 146, t) });
    lumB.color.copy(CC).lerp(new THREE.Color(0x60e0ff), .5); lumB.intensity = 6 + 6 * sm(140, 150, t);
    LUM.forEach((l, i) => { l.intensity = t > 108 && t < 112 ? (Math.sin(now / 40 + i * 2) > 0 ? 6 : 1) : t > 144 ? 3.5 : 6; });   // (les lampes vacillent quand on plonge ; plus douces devant les méduses)
    // Nemo : il nous précède jusqu'à la baie, s'y retourne, puis va vers la barre
    const NP = [[79.6, -5.2, -.4], [86, -5.2, -.4], [96, -.6, -1.7], [155.5, -.6, -1.7], [159.5, SU.LX - 1.2, -.3]]; let j = 0; while (j < NP.length - 2 && t >= NP[j + 1][0]) j++; const A0 = NP[j], A1 = NP[j + 1], u = Math.min(1, Math.max(0, (t - A0[0]) / (A1[0] - A0[0])));
    const nx = A0[1] + (A1[1] - A0[1]) * u, nz = A0[2] + (A1[2] - A0[2]) * u, bouge = u > 0 && u < 1 && (A1[1] !== A0[1] || A1[2] !== A0[2]); NE.position.set(nx, 0, nz);
    if (bouge) { NE.rotation.y = Math.atan2(A1[1] - A0[1], A1[2] - A0[2]); NE.userData.poser("marche", now); } else { NE.userData.poser("debout", now); NE.rotation.y = t > 98 && t < 108 ? .9 : t >= 108 && t < 155 ? Math.PI : t >= 155 && t < 163 ? .6 : NE.rotation.y; }
    
    // nous : on descend l'échelle, on suit Nemo jusqu'à la baie, puis jusqu'à la barre
    const MP = [[79.6, -6.3, .1, 3.6], [85, -6.3, .1, 0], [88, -5.4, .3, 0], [99, 1.0, -1.0, 0], [156.5, 1.0, -1.0, 0], [159.8, SU.LX - 1.7, .5, 0]]; let jm = 0; while (jm < MP.length - 2 && t >= MP[jm + 1][0]) jm++; const B0 = MP[jm], B1 = MP[jm + 1], w = Math.min(1, Math.max(0, (t - B0[0]) / (B1[0] - B0[0])));
    const px = B0[1] + (B1[1] - B0[1]) * w, pz = B0[2] + (B1[2] - B0[2]) * w, py = B0[3] + (B1[3] - B0[3]) * w; p.g.position.set(OFF.x + px, OFF.y + py, OFF.z + pz);
    if (w > 0 && w < 1 && (B1[1] !== B0[1] || B1[2] !== B0[2])) { p.g.rotation.y = Math.atan2(B1[1] - B0[1], B1[2] - B0[2]); p.g.userData.poser && p.g.userData.poser("marche", now); } else { p.g.userData.poser && p.g.userData.poser("debout", now); if (t > 99 && t < 160) p.g.rotation.y = Math.PI; }
    // (10.388) le poste de pilotage : la mer passe derrière la grande vitre ; on s'assoit, Nemo à gauche (le télégraphe), nous à droite (la roue)
    if (t >= 159.9) { if (!cab) { cab = true; CAB.visible = true; SA.visible = false; MER.position.set(0, CU.YC + .15, CZ + CU.ZW); for (const l of LUM) l.intensity = 0; lumO.intensity = 0; }
      const assoir = (o, S) => { const hip = o.userData.parts ? o.userData.parts.bassin.position.y : .85; o.position.set(OFF.x + S.x, OFF.y + .5 - hip, OFF.z + CZ + S.z - .04); o.rotation.y = Math.PI; o.userData.poser && o.userData.poser("assis", now); };
      NE.position.set(CU.SIEGES[0].x, .5 - NE.userData.parts.bassin.position.y, CZ + CU.SIEGES[0].z - .04); NE.rotation.y = Math.PI; NE.userData.poser("assis", now); assoir(p.g, CU.SIEGES[1]);
      const Pm = p.g.userData.parts; if (Pm && t > 164.5) for (const b of Pm.bras) { b.e.rotation.x = -1.15; if (b.c) b.c.rotation.x = -.35; }   // (nos mains sur la roue)
      if (t > 167.8) { const Pn = NE.userData.parts; Pn.bras[1].e.rotation.x = -1.0; Pn.bras[1].c && (Pn.bras[1].c.rotation.x = -.6); }   // (Nemo pousse le télégraphe : en avant toute)
      CU.ROUE.rotation.z = t > 166 ? Math.sin((t - 166) * 1.1) * .6 : 0; CU.pTE.rotation.z = -1.1 * sm(168, 169, t) + .3; CU.AIG.forEach((a, k) => { a.rotation.y = -1.8 + 2.4 * sm(165 + k * .4, 171 + k * .3, t) + Math.sin(now / 300 + k) * .04; }); CU.LEV.forEach((l, k) => { l.rotation.x = -.3 + .7 * sm(168 + k * .3, 169 + k * .3, t); });
      lumC.intensity = 3; lumCB.intensity = 5 + 4 * sm(170, 174, t); lumCB.color.copy(CC).lerp(new THREE.Color(0x80e8ff), .6); }
    if (t > 158.2 && t < 159.95) voile.style.opacity = "1"; else if (t >= 159.95 && t < 174 && voile.style.opacity === "1") voile.style.opacity = "0";
    // les paroles (à nous : ni le roman, ni le film — des mots pour ce voyage)
    dire2(99.5, t, "Bienvenue à bord du Nautilus. Ici, sous la mer, nous sommes libres.", 5200);
    dire2(105, t, "Accrochez-vous… Plongée !", 3200);
    dire2(123, t, "La Seine nous a laissés passer. Voici la mer… la vraie.", 5000);
    dire2(146.5, t, "Regardez. Peu d'hommes ont vu ce que vous voyez en ce moment.", 5600);
    dire2(156, t, "La créature se cache au-delà de l'Atlantide. Venez… au poste de pilotage !", 4200);
    dire2(162, t, "Asseyez-vous. Prenez les commandes : le Nautilus vous obéira.", 5200);
    dire2(168, t, "En avant… toute !", 3200);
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
      const ps = sm(69, 71.5, t); pas.scale.z = Math.max(.001, ps * pas.userData.lg); pas.position.y = NA.position.y + 2.33; pas.rotation.x = Math.atan2(pas.position.y - YB, pas.userData.lg) * ps;   /* (10.388 : en pente, posée sur le quai) */
      if (t > 71.5) { const w = sm(71.5, 78.5, t), A = [-59.2, YB, 20.3], B = [XH, YB, 17.9], C = [XH, pas.position.y, Z0 + .95], D2 = [XH, pas.position.y, Z0 + .1]; let q;
        if (w < .3) { const u = w / .3; q = A.map((a, k) => a + (B[k] - a) * u); } else if (w < .8) { const u = (w - .3) / .5; q = B.map((a, k) => a + (C[k] - a) * u); q[1] += .045; } else { const u = (w - .8) / .2; q = C.map((a, k) => a + (D2[k] - a) * u); q[1] += .045 * (1 - u); }   /* (les pieds sur les planches, pas dedans) */
        const dx = q[0] - p.g.position.x, dz = q[2] - p.g.position.z; if (Math.hypot(dx, dz) > .002) p.g.rotation.y = Math.atan2(dx, dz); p.g.position.set(q[0], q[1], q[2]); if (p.g.userData.poser) p.g.userData.poser("marche", now);
        if (w > .99) { p.g.visible = false; } NE.visible = t < 72.5 ? true : t < 74 ? (NE.position.y -= 0, true) : false; }
      if (t > 78.5) voile.style.opacity = "1";
      if (t > 44.5 && t < 51 && titre.style.opacity !== "1") { titre.style.opacity = "1"; titre.style.letterSpacing = ".32em"; } else if (t >= 51 && titre.style.opacity === "1") titre.style.opacity = "0";
      // la caméra
      let i = 0; while (i < PL.length - 1 && t >= PL[i + 1].t) i++; const P = PL[i], tb = i < PL.length - 1 ? PL[i + 1].t : FIN, u = Math.min(1, Math.max(0, (t - P.t) / (tb - P.t))), e = u * u * (3 - 2 * u);
      const v = typeof P.v === "function" ? P.v() : P.v, vv = Array.isArray(v) ? v : [v.x, v.y, v.z], sh = P.sh ? .03 : 0;
      c.position.set(P.a[0] + (P.b[0] - P.a[0]) * e + Math.sin(now / 90) * sh, P.a[1] + (P.b[1] - P.a[1]) * e + Math.sin(now / 70) * sh, P.a[2] + (P.b[2] - P.a[2]) * e); c.lookAt(vv[0], vv[1], vv[2]); M.cine.fov = P.fov; } };
}

/* (10.388) un vrai poisson : le corps en fuseau aplati, le dos sombre et le ventre clair, l'œil noir, les nageoires (dorsale, anale, pectorales) ;
   la queue fourchue à part (elle bat). La tête vers +x ; longueur ≈ 3 (de -1.5 à 1). */
function nPoissonGeo() {
  const prof = []; for (let i = 0; i <= 14; i++) { const u = i / 14; prof.push(new THREE.Vector2(Math.max(.002, .5 * Math.sin(Math.PI * Math.pow(u, .75)) * (1 - .3 * u) + (u < .08 ? .04 : 0)), u * 2 - 1)); }
  const corps = new THREE.LatheGeometry(prof, 18); corps.rotateZ(-Math.PI / 2); corps.scale(1, 1, .42);
  const tri = (pts) => { const s = new THREE.Shape(); s.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) s.lineTo(pts[i], pts[i + 1]); return new THREE.ShapeGeometry(s); };
  const dors = tri([.3, .3, -.5, .22, -.25, .62, .1, .52]), anal = tri([-.15, -.24, -.6, -.16, -.5, -.42]), pec = tri([.45, -.05, .05, -.12, .1, -.36]);
  const oeil = new THREE.SphereGeometry(.07, 10, 8), iris = new THREE.SphereGeometry(.035, 8, 6);
  const parts = [[corps, null, (x, y) => .5 + .62 * Math.min(1, Math.max(0, (.32 - y) / .64))], [dors, null, .8], [anal, null, .85], [pec, nM4(0, 0, .1, -.5, -.3, 0), .9], [pec, nM4(0, 0, -.1, .5, .3, 0), .9],
    [oeil, nM4(.66, .1, .1), 1.6], [oeil, nM4(.66, .1, -.1), 1.6], [iris, nM4(.71, .1, .135), 0], [iris, nM4(.71, .1, -.135), 0]];
  const ps = [], ns = [], cs = []; for (const [g0, m, col] of parts) { const g = g0.index ? g0.toNonIndexed() : g0.clone(); if (m) g.applyMatrix4(m); g.computeVertexNormals(); const P = g.attributes.position; ps.push(P.array); ns.push(g.attributes.normal.array);
    const C = new Float32Array(P.count * 3); for (let i = 0; i < P.count; i++) { const v = typeof col === "function" ? col(P.getX(i), P.getY(i)) : col; C[i * 3] = C[i * 3 + 1] = C[i * 3 + 2] = v; } cs.push(C); }
  const cat = (L) => { const n = L.reduce((a, b) => a + b.length, 0), o = new Float32Array(n); let k = 0; for (const a of L) { o.set(a, k); k += a.length; } return o; };
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(cat(ps), 3)); g.setAttribute("normal", new THREE.BufferAttribute(cat(ns), 3)); g.setAttribute("color", new THREE.BufferAttribute(cat(cs), 3));
  const q = tri([-.92, 0, -1.55, .5, -1.38, .02, -1.55, -.48]); q.setAttribute("color", new THREE.BufferAttribute(new Float32Array(q.attributes.position.count * 3).fill(.85), 3));
  return { corps: g, queue: q }; }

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
  // le télégraphe des machines, devant le fauteuil du capitaine
  const TE = new THREE.Group(); TE.position.set(-.75, .95, zP + .32); g.add(TE); add(new THREE.CylinderGeometry(.05, .07, .32, 12), lai, 0, .16, 0, 0, 0, 0, TE); const tb = add(new THREE.CylinderGeometry(.16, .16, .08, 24), lai, 0, .42, 0, Math.PI / 2, 0, 0, TE);
  add(new THREE.CircleGeometry(.13, 24), mDial, 0, .42, .045, 0, 0, 0, TE); const pTE = new THREE.Group(); pTE.position.set(0, .42, .06); TE.add(pTE); add(new THREE.BoxGeometry(.02, .26, .02), lai, 0, .1, 0, 0, 0, 0, pTE); add(new THREE.SphereGeometry(.03, 8, 6), lai, 0, .23, 0, 0, 0, 0, pTE);
  // la roue du gouvernail, devant le fauteuil du pilote (nous)
  const RO = new THREE.Group(); RO.position.set(.75, 1.12, zP + .5); RO.rotation.x = -.35; g.add(RO); add(new THREE.CylinderGeometry(.04, .05, .55, 10), lai, 0, -.25, -.08, .35, 0, 0, RO);
  const ROUE = new THREE.Group(); RO.add(ROUE); add(new THREE.TorusGeometry(.26, .022, 8, 36), bois, 0, 0, 0, 0, 0, 0, ROUE); add(new THREE.CylinderGeometry(.05, .05, .06, 14), lai, 0, 0, 0, Math.PI / 2, 0, 0, ROUE);
  for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2; add(new THREE.CylinderGeometry(.008, .008, .26, 6), lai, Math.cos(a) * .13, Math.sin(a) * .13, 0, 0, 0, a + Math.PI / 2, ROUE); add(new THREE.CylinderGeometry(.016, .022, .1, 8), bois, Math.cos(a) * .32, Math.sin(a) * .32, 0, 0, 0, a + Math.PI / 2, ROUE); }
  // les deux fauteuils de cuir rouge, sur leur pied de laiton
  const SIEGES = [-.75, .75].map(x => { const s = new THREE.Group(); s.position.set(x, 0, ZW + 1.85); g.add(s); add(new THREE.CylinderGeometry(.06, .2, .3, 14), lai, 0, .15, 0, 0, 0, 0, s); add(new THREE.BoxGeometry(.6, .14, .56), cuir, 0, .38, 0, 0, 0, 0, s);
    add(new THREE.BoxGeometry(.6, .78, .12), cuir, 0, .82, .3, -.12, 0, 0, s); for (const sg of [-1, 1]) add(new THREE.BoxGeometry(.08, .1, .5), cuir, sg * .34, .58, .02, 0, 0, 0, s); for (let k = 0; k < 6; k++) add(new THREE.SphereGeometry(.018, 6, 4), lai, -.22 + (k % 3) * .22, .62 + ((k / 3) | 0) * .3, .235, 0, 0, 0, s); return { x, z: ZW + 1.85, y: .45 }; });
  g.userData = { ZW, YC, ROUE, AIG, LEV, pTE, SIEGES, vit };
  return g; }

/* ====================================================================================================
   (10.388) LA TRAVERSÉE DES FONDS — sur « Until the next tide » : on pilote le Nautilus.
   Le jardin des méduses, le grand récif et ses raies mantas, les abysses et la baudroie, l'Atlantide engloutie, le Kraken.
   Le monde est loin de Paris (OFF2), dans son propre brouillard d'eau ; tout est préparé derrière un écran, puis compilé d'un coup.
   ==================================================================================================== */
const nSm = (a, b, t) => { const u = Math.min(1, Math.max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u); };
const nK = (K, t) => { let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[i + 1], u = Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))), e = u * u * (3 - 2 * u); return a[1] + (b[1] - a[1]) * e; };
const nKc = (K, t, out) => { let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++; const a = K[i], b = K[i + 1], u = Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))); return out.setHex(a[1]).lerp(new THREE.Color(b[1]), u * u * (3 - 2 * u)); };
const nM4 = (x, y, z, rx = 0, ry = 0, rz = 0, s = 1, sy, sz) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(s, sy ?? s, sz ?? s));
function nFusion(list) { const ps = [], ns = []; let n = 0; for (const [g0, m] of list) { const g = g0.index ? g0.toNonIndexed() : g0.clone(); if (m) g.applyMatrix4(m); g.computeVertexNormals(); ps.push(g.attributes.position.array); ns.push(g.attributes.normal.array); n += g.attributes.position.count; }
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3); let o = 0; ps.forEach((a, i) => { P.set(a, o); N.set(ns[i], o); o += a.length; }); const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(P, 3)); g.setAttribute("normal", new THREE.BufferAttribute(N, 3)); return g; }
const nTexPt = () => new THREE.CanvasTexture(toile(64, 64, (x) => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.22, "rgba(255,255,255,.75)"); g.addColorStop(.55, "rgba(255,255,255,.18)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); }));

// le chemin : z (les méandres) et y (la profondeur) du milieu du couloir, selon x ; le fond marin
const nFZ = (x) => 16 * Math.sin(x / 130) + 6 * Math.sin(x / 47);
const nFY = (x) => -6 * nSm(0, 220, x) - 4 * nSm(240, 330, x) - 26 * nSm(560, 680, x) + 30 * nSm(1060, 1140, x);
const nSOL = (x, z) => { const d = Math.abs(z - nFZ(x)), ab = nSm(575, 640, x) * (1 - nSm(700, 765, x)), kr = nSm(1048, 1075, x);
  return nFY(x) - 9 - 30 * ab - 34 * kr * (1 - nSm(1100, 1140, x)) + Math.max(0, d - 26) * (.8 + 2.2 * ab) + 1.3 * Math.sin(x * .11) * Math.sin(z * .13) + .7 * Math.sin(x * .31 + z * .17) + .4 * Math.sin(z * .7 + x * .05); };

function fondsMonde(PEU) {
  const G = new THREE.Group(), rnd = Math.random, PT = nTexPt(), S = { G };
  const std = (o) => new THREE.MeshStandardMaterial({ roughness: .8, ...o });
  // ---------- le fond : le sable ridé, la roche, plus sombre dans les abysses
  const sab = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#bbb"; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 2) { c.fillStyle = `rgba(255,255,255,${.06 + .06 * Math.sin(y * .35)})`; c.fillRect(0, y, w, 1); } for (let i = 0; i < 900; i++) { c.fillStyle = Math.random() < .5 ? "rgba(90,80,60,.25)" : "rgba(255,250,230,.3)"; c.fillRect(Math.random() * w, Math.random() * h, 2, 2); } }));
  sab.wrapS = sab.wrapT = THREE.RepeatWrapping; sab.repeat.set(160, 24);
  const W0 = 1300, D0 = 190, sx = PEU ? 200 : 330, sz = PEU ? 36 : 56, fg = new THREE.PlaneGeometry(W0, D0, sx, sz); fg.rotateX(-Math.PI / 2); fg.translate(520, 0, 0);
  { const P = fg.attributes.position, C = new Float32Array(P.count * 3), cS = new THREE.Color(0xb8a882), cR = new THREE.Color(0x6a7a70), cA = new THREE.Color(0x1a2230), cT = new THREE.Color(0xa8a090), k = new THREE.Color();
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), y = nSOL(x, z); P.setY(i, y); const ab = nSm(560, 620, x) * (1 - nSm(720, 780, x)), mur = Math.min(1, Math.max(0, (Math.abs(z - nFZ(x)) - 26) / 14));
      k.copy(cS).lerp(cT, nSm(760, 820, x)).lerp(cR, mur * .8).lerp(cA, ab); const n = .85 + .3 * Math.sin(x * 1.7 + z * 2.3) * Math.sin(x * .37); C.set([k.r * n, k.g * n, k.b * n], i * 3); }
    fg.setAttribute("color", new THREE.BufferAttribute(C, 3)); fg.computeVertexNormals(); }
  const sol = new THREE.Mesh(fg, std({ vertexColors: true, map: sab, roughness: 1 })); G.add(sol);
  // les reflets dansants de la surface sur le sable (les caustiques) : le même relief, juste au-dessus, en lumière ajoutée
  const cau = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); c.strokeStyle = "rgba(255,255,255,.9)"; c.lineCap = "round"; for (let i = 0; i < 60; i++) { c.lineWidth = 1 + Math.random() * 3; c.beginPath(); let x = Math.random() * w, y = Math.random() * h; c.moveTo(x, y); for (let k = 0; k < 4; k++) { x += (Math.random() - .5) * 70; y += (Math.random() - .5) * 70; c.quadraticCurveTo(x + (Math.random() - .5) * 40, y + (Math.random() - .5) * 40, x, y); } c.stroke(); } c.filter = "blur(2px)"; c.drawImage(c.canvas, 0, 0); }));
  cau.wrapS = cau.wrapT = THREE.RepeatWrapping; cau.repeat.set(70, 11);
  const sol2 = new THREE.Mesh(fg, new THREE.MeshBasicMaterial({ map: cau, color: 0x6ff0ff, transparent: true, opacity: .25, blending: THREE.AdditiveBlending, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); sol2.position.y = .03; G.add(sol2); S.cau = cau; S.sol2 = sol2;
  // ---------- le ciel de l'eau : une grande bulle autour de la caméra, claire en haut (la surface), sombre en bas
  const cielT = new THREE.CanvasTexture(toile(16, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#ffffff"); g.addColorStop(.3, "#d8d8d8"); g.addColorStop(.5, "#9e9e9e"); g.addColorStop(.62, "#7a7a7a"); g.addColorStop(1, "#262626"); c.fillStyle = g; c.fillRect(0, 0, w, h); }));
  const ciel = new THREE.Mesh(new THREE.SphereGeometry(320, 24, 16), new THREE.MeshBasicMaterial({ map: cielT, side: THREE.BackSide, fog: false, depthWrite: false })); ciel.renderOrder = -10; G.add(ciel); S.ciel = ciel;
  // la surface vue d'en dessous (pour la remontée) : un miroir de lumière qui ondule, et le soleil
  const surfT = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#2a8aa8"; c.fillRect(0, 0, w, h); for (let i = 0; i < 140; i++) { c.fillStyle = `rgba(220,255,255,${.15 + Math.random() * .4})`; c.beginPath(); c.ellipse(Math.random() * w, Math.random() * h, 6 + Math.random() * 20, 3 + Math.random() * 8, Math.random() * 3, 0, 7); c.fill(); } }));
  surfT.wrapS = surfT.wrapT = THREE.RepeatWrapping; surfT.repeat.set(30, 30);
  const surf = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), new THREE.MeshBasicMaterial({ map: surfT, side: THREE.DoubleSide, fog: false, transparent: true, opacity: 0, depthWrite: false })); surf.rotation.x = -Math.PI / 2; surf.position.y = 2; G.add(surf); S.surf = surf; S.surfT = surfT;
  // ---------- les halos : des petits soleils de couleur tournés vers la caméra (méduses, perles, cristaux, la lanterne de la baudroie, les yeux du Kraken)
  const HAL = []; const halM = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: PT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }), PEU ? 420 : 640); halM.frustumCulled = false; halM.count = 0; G.add(halM);
  const halo = (p, s, col, k = 1) => { const h = { p, s, c: new THREE.Color(col), k }; HAL.push(h); return h; }; S.halo = halo;
  // ---------- les méduses : chapeaux et cœurs en instances, filaments en un seul tracé ; elles brillent, pulsent, s'illuminent quand on passe
  const NM = PEU ? 60 : 140, MED = [], capG = new THREE.SphereGeometry(1, 18, 9, 0, Math.PI * 2, 0, Math.PI / 2), corG = new THREE.SphereGeometry(.42, 10, 6);
  const capM = new THREE.InstancedMesh(capG, new THREE.MeshBasicMaterial({ transparent: true, opacity: .55, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false }), NM);
  const corM = new THREE.InstancedMesh(corG, new THREE.MeshBasicMaterial({ transparent: true, opacity: .8, depthWrite: false, blending: THREE.AdditiveBlending, fog: false }), NM); capM.frustumCulled = corM.frustumCulled = false; G.add(capM); G.add(corM);
  const NF = 6, NS = 7, fP = new Float32Array(NM * NF * NS * 6), fC = new Float32Array(NM * NF * NS * 6), fG = new THREE.BufferGeometry(); fG.setAttribute("position", new THREE.BufferAttribute(fP, 3)); fG.setAttribute("color", new THREE.BufferAttribute(fC, 3));
  const fil = new THREE.LineSegments(fG, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); fil.frustumCulled = false; G.add(fil);
  const MCOL = [0x5ac8ff, 0x7af0ff, 0xff7ad0, 0xff3a6a, 0xb07aff, 0x6affd0, 0xffb0f0, 0x4a8aff];
  for (let i = 0; i < NM; i++) { let x, y, z; const r = i / NM;
    if (r < .62) { x = -15 + rnd() * 285; } else if (r < .74) { x = 600 + rnd() * 160; } else if (r < .86) { x = 790 + rnd() * 180; } else { x = 1000 + rnd() * 90; }
    z = nFZ(x) + (rnd() - .5) * 52; y = nFY(x) + (rnd() - .5) * 16 + 1; if (x > 1000) y = -30 + rnd() * 28; y = Math.max(y, nSOL(x, z) + 3);
    const col = new THREE.Color(MCOL[(i * 5) % 8]); if (x > 600 && x < 760) col.setHex([0xff3a6a, 0xb07aff, 0x3affd0][i % 3]);
    const m = { p: new THREE.Vector3(x, y, z), y0: y, x0: x, s: .9 + rnd() * 2.2, col, ph: rnd() * 6.3, v: .3 + rnd() * .3, eclat: 0 }; m.h = halo(m.p, m.s * 4.2, col, .5); MED.push(m); }
  S.MED = MED;
  // ---------- les poissons : bancs colorés qui tournent, s'écartent quand le Nautilus passe
  const pg = new THREE.SphereGeometry(.4, 12, 8); { const P = pg.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i); P.setXYZ(i, x * 2.1, P.getY(i) * (x < 0 ? .78 + x * .5 : .98), P.getZ(i) * .42); } pg.computeVertexNormals(); }
  const qg = new THREE.BufferGeometry(); qg.setAttribute("position", new THREE.Float32BufferAttribute([-.7, 0, 0, -1.35, .42, 0, -1.35, -.42, 0], 3)); qg.computeVertexNormals();
  const ANC = [20, 95, 170, 235, 300, 360, 420, 480, 535, 820, 880, 940, 1030, 1070], PPB = PEU ? 16 : 34, NPO = ANC.length * PPB;
  const POI = new THREE.InstancedMesh(pg, std({ roughness: .45, metalness: .25 }), NPO), QUE = new THREE.InstancedMesh(qg, std({ side: THREE.DoubleSide, roughness: .6 }), NPO); POI.frustumCulled = QUE.frustumCulled = false; G.add(POI); G.add(QUE);
  const BCOL = [[0x2a6aff, 0xffd020], [0xffd020, 0xffb000], [0xff7a20, 0xffffff], [0xc8d8e8, 0x9ab0c0], [0xff70a8, 0xff4080], [0x40e0c0, 0x20b0a0], [0x9a5aff, 0xffd020], [0xff3a3a, 0xffa0a0]];
  const BANCS = ANC.map((ax, b) => ({ ax, c: new THREE.Vector3(ax, nFY(ax) + (b % 3) * 2 - 1, nFZ(ax) + (b % 2 ? 9 : -9)), d: new THREE.Vector3(), sc: .7 + (b % 3) * .25, col: BCOL[b % 8] })); S.BANCS = BANCS;
  const PD = []; for (let i = 0; i < NPO; i++) { const b = (i / PPB) | 0; PD.push({ b, r: 2.5 + rnd() * 3.5, ph: rnd() * 6.3, y: (rnd() - .5) * 3, v: .45 + rnd() * .25, s: .6 + rnd() * .7 }); POI.setColorAt(i, new THREE.Color(BANCS[b].col[0])); QUE.setColorAt(i, new THREE.Color(BANCS[b].col[1])); }
  // ---------- le récif : coraux branchus, cerveaux, tables, éponges en tubes, gorgones, anémones — de toutes les couleurs
  const cy = (r0, r1, h) => new THREE.CylinderGeometry(r0, r1, h, 7, 1);
  const gBr = nFusion([[cy(.12, .18, 1.2), nM4(0, .6, 0)], ...[0, 1, 2, 3, 4, 5].map(k => [cy(.07, .11, 1.1), nM4(Math.cos(k) * .3, 1.4 + (k % 3) * .2, Math.sin(k) * .3, Math.sin(k) * .5, 0, Math.cos(k) * .5)]), ...[0, 1, 2, 3, 4, 5].map(k => [new THREE.SphereGeometry(.1, 6, 4), nM4(Math.cos(k) * .55, 1.9 + (k % 3) * .2, Math.sin(k) * .55)])]);
  const gCe = (() => { const g = new THREE.SphereGeometry(1, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), P = g.attributes.position; for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i), n = 1 + .07 * Math.sin(x * 9 + Math.sin(z * 7) * 2) * Math.sin(z * 8 + y * 5); P.setXYZ(i, x * n, y * n * .75, z * n); } g.computeVertexNormals(); return g; })();
  const gTa = nFusion([[cy(.15, .2, .8), nM4(0, .4, 0)], [new THREE.CylinderGeometry(1.2, .9, .12, 14), nM4(0, .85, 0)], [new THREE.CylinderGeometry(.8, .6, .1, 12), nM4(.6, 1.15, .2)]]);
  const gTu = nFusion([[new THREE.CylinderGeometry(.22, .16, 1.6, 9, 1, true), nM4(0, .8, 0)], [new THREE.CylinderGeometry(.18, .13, 1.1, 9, 1, true), nM4(.35, .55, .1, 0, 0, -.25)], [new THREE.CylinderGeometry(.2, .14, 1.3, 9, 1, true), nM4(-.3, .65, -.15, .2, 0, .2)]]);
  const gAn = nFusion([...Array.from({ length: 22 }, (_, k) => [new THREE.ConeGeometry(.05, .9, 4), nM4(Math.cos(k * 2.4) * .2, .45, Math.sin(k * 2.4) * .2, Math.sin(k * 2.4) * .6, 0, -Math.cos(k * 2.4) * .6)]), [new THREE.CylinderGeometry(.25, .3, .3, 10), nM4(0, .15, 0)]]);
  const fanT = new THREE.CanvasTexture(toile(128, 128, (c, w, h) => { c.strokeStyle = "#fff"; c.lineWidth = 2; const br = (x, y, a, l, d) => { if (d > 6) return; const x2 = x + Math.cos(a) * l, y2 = y - Math.sin(a) * l; c.beginPath(); c.moveTo(x, y); c.lineTo(x2, y2); c.stroke(); br(x2, y2, a + .35, l * .8, d + 1); br(x2, y2, a - .35, l * .8, d + 1); }; br(64, 128, Math.PI / 2, 26, 0); c.lineWidth = .7; for (let i = 0; i < 26; i++) { c.beginPath(); c.arc(64, 128, 20 + i * 4, Math.PI * 1.05, Math.PI * 1.95); c.stroke(); } }));
  const gFa = new THREE.PlaneGeometry(2, 2); gFa.translate(0, 1, 0);
  const PAL = [0xff4a8a, 0xff8a2a, 0xffd23a, 0x9a5aff, 0x3ad0ff, 0xff5a5a, 0x5affb0, 0xff9ae0, 0xffa0ff, 0x60ffff];
  const CORAUX = [[gBr, PEU ? 70 : 150, 1.2, 2.6], [gCe, PEU ? 50 : 100, .7, 1.8], [gTa, PEU ? 30 : 60, 1, 2.2], [gTu, PEU ? 45 : 90, 1, 2.4], [gAn, PEU ? 45 : 100, .9, 2], [gFa, PEU ? 35 : 70, 1.2, 2.6]];
  for (const [geo, n, s0, s1] of CORAUX) { const fan = geo === gFa, mat = fan ? new THREE.MeshStandardMaterial({ map: fanT, alphaTest: .4, side: THREE.DoubleSide, roughness: .8 }) : std({ roughness: .65, emissive: 0x101018 });
    const IM = new THREE.InstancedMesh(geo, mat, n); for (let i = 0; i < n; i++) { let x; const r = rnd(); x = r < .72 ? 240 + rnd() * 330 : r < .85 ? rnd() * 240 : 780 + rnd() * 280; const z = nFZ(x) + (rnd() - .5) * (r < .72 ? 64 : 50) * (rnd() < .5 ? 1 : .6);
      const s = s0 + rnd() * (s1 - s0) * (r < .72 ? 1.4 : 1); IM.setMatrixAt(i, nM4(x, nSOL(x, z) - .15, z, (rnd() - .5) * .2, rnd() * 6.3, (rnd() - .5) * .2, s)); IM.setColorAt(i, new THREE.Color(PAL[(rnd() * PAL.length) | 0]).multiplyScalar(.8 + rnd() * .5)); } G.add(IM); }
  // les rochers
  { const n = PEU ? 120 : 240, IM = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1, 0), std({ roughness: 1, flatShading: true }), n); for (let i = 0; i < n; i++) { const x = -40 + rnd() * 1140, z = nFZ(x) + (rnd() - .5) * 80, s = .6 + rnd() * rnd() * 4; IM.setMatrixAt(i, nM4(x, nSOL(x, z) - s * .3, z, rnd() * 3, rnd() * 3, rnd() * 3, s, s * .6, s)); IM.setColorAt(i, new THREE.Color().setHSL(.08 + rnd() * .06, .15, .25 + rnd() * .2)); } G.add(IM); }
  // les algues géantes, qui ondulent
  const kelT = new THREE.CanvasTexture(toile(64, 256, (c, w, h) => { c.strokeStyle = "#8a9a40"; c.lineWidth = 3; c.beginPath(); c.moveTo(32, h); c.bezierCurveTo(26, h * .6, 38, h * .3, 32, 0); c.stroke(); for (let y = 10; y < h; y += 14) for (const sg of [-1, 1]) { const g = c.createLinearGradient(32, y, 32 + sg * 28, y - 16); g.addColorStop(0, "#6a8a2a"); g.addColorStop(1, "#b8c860"); c.fillStyle = g; c.beginPath(); c.ellipse(32 + sg * 13, y - 4, 14, 5, sg * -.5, 0, 7); c.fill(); } }));
  const kg = new THREE.PlaneGeometry(1.6, 9, 1, 6); kg.translate(0, 4.5, 0); const NKE = PEU ? 90 : 200, KEL = new THREE.InstancedMesh(kg, new THREE.MeshStandardMaterial({ map: kelT, alphaTest: .35, side: THREE.DoubleSide, roughness: .9 }), NKE), KD = [];
  for (let i = 0; i < NKE; i++) { const x = -40 + rnd() * (rnd() < .8 ? 340 : 600), sg = rnd() < .5 ? -1 : 1, z = nFZ(x) + sg * (13 + rnd() * 30); KD.push({ x, y: nSOL(x, z) - .3, z, ry: rnd() * 6.3, s: .8 + rnd() * 1.1, ph: rnd() * 6.3 }); } G.add(KEL); KEL.frustumCulled = false;
  // ---------- les raies mantas
  const mantas = []; { const mm = std({ color: 0x2a3644, side: THREE.DoubleSide, roughness: .7 }), aile = (sg) => { const s = new THREE.Shape(); s.moveTo(1.6, 0); s.quadraticCurveTo(.8, sg * 1.5, -.3, sg * 3.6); s.quadraticCurveTo(-.6, sg * 1.4, -1.5, 0); s.lineTo(1.6, 0); const g = new THREE.ShapeGeometry(s, 10); g.rotateX(Math.PI / 2); return g; };
    for (let k = 0; k < 3; k++) { const g = new THREE.Group(), co = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), mm); co.scale.set(1.7, .32, .8); g.add(co); const aG = new THREE.Mesh(aile(-1), mm), aD = new THREE.Mesh(aile(1), mm); g.add(aG); g.add(aD);
      const q = new THREE.Mesh(new THREE.CylinderGeometry(.03, .08, 4, 5), mm); q.rotation.z = Math.PI / 2; q.position.x = -3.3; g.add(q); for (const sg of [-1, 1]) { const c = new THREE.Mesh(new THREE.BoxGeometry(.6, .06, .18), mm); c.position.set(1.8, 0, sg * .55); c.rotation.y = sg * .3; g.add(c); }
      g.scale.setScalar(1.5 + k * .3); g.visible = false; G.add(g); mantas.push({ g, aG, aD, k }); } }
  S.mantas = mantas;
  // ---------- la baudroie, au fond des abysses : le corps sombre et bosselé, l'énorme gueule hérissée de dents, la petite lanterne qui pend devant
  const BA = new THREE.Group(); { const peau = new THREE.CanvasTexture(toile(256, 128, (c, w, h) => { c.fillStyle = "#3a3430"; c.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { c.fillStyle = Math.random() < .5 ? "rgba(20,16,14,.6)" : "rgba(110,96,84,.5)"; c.beginPath(); c.arc(Math.random() * w, Math.random() * h, 1 + Math.random() * 5, 0, 7); c.fill(); } }));
    const mp = std({ map: peau, roughness: .9 }), md = new THREE.MeshStandardMaterial({ color: 0xe8e0d0, roughness: .3, emissive: 0x302820 }), mg = new THREE.MeshBasicMaterial({ color: 0x14040a });
    const corps = new THREE.Mesh(new THREE.SphereGeometry(2.2, 24, 16), mp); corps.scale.set(1.25, .95, 1); BA.add(corps);
    const gu = new THREE.Mesh(new THREE.CircleGeometry(1.7, 20), mg); gu.position.set(-2.55, -.25, 0); gu.rotation.y = -Math.PI / 2; gu.scale.y = .62; BA.add(gu);
    const mach = new THREE.Group(); mach.position.set(-1.2, -.6, 0); BA.add(mach); const mb = new THREE.Mesh(new THREE.SphereGeometry(1.9, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), mp); mb.scale.set(1.15, .7, 1); mb.position.x = -.6; mach.add(mb);
    for (let i = 0; i < 16; i++) { const a = (i / 15 - .5) * 2.6, dh = new THREE.Mesh(new THREE.ConeGeometry(.09, .55 + (i % 3) * .25, 5), md); dh.position.set(-2.55 + Math.abs(Math.sin(a)) * .5, .22, Math.sin(a) * 1.5); dh.rotation.z = Math.PI; BA.add(dh);
      const db = new THREE.Mesh(new THREE.ConeGeometry(.08, .45 + (i % 2) * .3, 5), md); db.position.set(-1.85 + Math.abs(Math.sin(a)) * .45, -.05, Math.sin(a) * 1.4); mach.add(db); }
    for (const sg of [-1, 1]) { const oe = new THREE.Mesh(new THREE.SphereGeometry(.22, 12, 8), new THREE.MeshStandardMaterial({ color: 0x9ab0c0, roughness: .1, emissive: 0x203040 })); oe.position.set(-1.6, 1.1, sg * 1.05); BA.add(oe);
      const ne = new THREE.Mesh(new THREE.ConeGeometry(.9, 1.6, 3), mp); ne.scale.z = .15; ne.position.set(.4, -.6, sg * 1.9); ne.rotation.set(sg * 1.2, 0, -1.9); BA.add(ne); }
    const qu = new THREE.Mesh(new THREE.ConeGeometry(1.2, 1.8, 4), mp); qu.scale.z = .2; qu.position.set(3.3, 0, 0); qu.rotation.z = -Math.PI / 2; BA.add(qu);
    const cur = new THREE.QuadraticBezierCurve3(new THREE.Vector3(-1.2, 1.9, 0), new THREE.Vector3(-2.4, 4.2, 0), new THREE.Vector3(-4.4, 2.6, 0)); BA.add(new THREE.Mesh(new THREE.TubeGeometry(cur, 16, .05, 5), mp));
    const lan = new THREE.Mesh(new THREE.SphereGeometry(.26, 12, 8), new THREE.MeshBasicMaterial({ color: 0xc8fff8 })); lan.position.set(-4.4, 2.4, 0); BA.add(lan);
    BA.userData = { mach, lan }; BA.scale.setScalar(1.25); G.add(BA); }
  S.BA = BA; S.lanP = new THREE.Vector3(); S.lanH = halo(S.lanP, 5, 0x8afff0, 0);
  // ---------- l'ATLANTIDE : la porte, l'avenue de colonnes, les temples ronds aux coupoles d'or, les obélisques aux signes qui brillent, la pyramide à degrés, les cristaux
  const pierT = new THREE.CanvasTexture(toile(256, 256, (c, w, h) => { c.fillStyle = "#cfc6b2"; c.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { c.fillStyle = `rgba(${Math.random() < .5 ? "80,100,80" : "255,250,235"},${Math.random() * .18})`; c.beginPath(); c.arc(Math.random() * w, Math.random() * h, 2 + Math.random() * 10, 0, 7); c.fill(); } c.fillStyle = "rgba(60,110,80,.35)"; for (let i = 0; i < 40; i++) c.fillRect(Math.random() * w, 0, 2 + Math.random() * 4, Math.random() * h * .5); }));
  const mPi = std({ map: pierT, roughness: .85 }), mOr = new THREE.MeshStandardMaterial({ color: 0xffc040, metalness: .65, roughness: .3, emissive: 0x6a3a00, emissiveIntensity: .7 });
  const glyT = new THREE.CanvasTexture(toile(64, 512, (c, w, h) => { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); c.strokeStyle = "#fff"; c.lineWidth = 3; for (let y = 16; y < h; y += 40) { c.beginPath(); const k = (y / 40) | 0; if (k % 3 === 0) { c.arc(32, y + 10, 10, 0, 7); c.moveTo(22, y + 10); c.lineTo(42, y + 10); } else if (k % 3 === 1) { c.moveTo(18, y + 22); c.lineTo(32, y); c.lineTo(46, y + 22); c.moveTo(32, y); c.lineTo(32, y + 24); } else { c.moveTo(20, y); c.lineTo(44, y); c.moveTo(20, y + 12); c.lineTo(44, y + 12); c.moveTo(32, y); c.lineTo(32, y + 24); } c.stroke(); } }));
  const mGly = new THREE.MeshBasicMaterial({ map: glyT, color: 0x5affe8, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false });
  const COL = []; const colonne = (x, y, z, h, r = .9, casse = 0) => COL.push({ x, y, z, h, r, casse });
  const B = (w, h, d, m, x, y, z, ry = 0) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.rotation.y = ry; G.add(o); return o; };
  // la grande porte
  { const x = 800, z = nFZ(x), y = nSOL(x, z) - .5; for (const sg of [-1, 1]) { B(4, 24, 4, mPi, x, y + 12, z + sg * 11); B(4.4, 1.2, 4.4, mOr, x, y + 23.4, z + sg * 11); B(.2, 18, 2.4, mGly, x - 2.12, y + 12, z + sg * 11).rotation.y = Math.PI / 2; }
    B(5, 3, 27, mPi, x, y + 25.5, z); B(5.2, .8, 27.4, mOr, x, y + 27.3, z); B(.2, 1.6, 22, mGly, x - 2.6, y + 25.5, z); }
  // l'avenue
  for (let x = 812; x <= 985; x += 12) for (const sg of [-1, 1]) { const z = nFZ(x) + sg * 10.5, br = ((x / 12) | 0) % 4 === (sg > 0 ? 1 : 3); colonne(x, nSOL(x, z) - .4, z, br ? 5 + rnd() * 5 : 15, .9, br); }
  // les temples ronds : soubassement à degrés, couronne de colonnes, entablement, coupole d'or, flèche et cristal
  const TEM = [[845, 1, 1], [885, -1, 1.25], [930, 1, 1.1], [968, -1, .9], [1035, 0, 1.8]]; S.TEM = [];
  for (const [tx, sg, s] of TEM) { const z = nFZ(tx) + sg * (24 + 9 * s), y0 = Math.min(nSOL(tx, z), nSOL(tx - 6 * s, z), nSOL(tx + 6 * s, z)) - .3;
    [9, 8, 7].forEach((r, k) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r * s, r * s + .3, 1.1 * s, 32), mPi); o.position.set(tx, y0 + (k + .5) * 1.1 * s, z); G.add(o); });
    const yb = y0 + 3.3 * s, rc = 5.8 * s; for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; colonne(tx + Math.cos(a) * rc, yb, z + Math.sin(a) * rc, 8 * s, .55 * s); }
    const en = new THREE.Mesh(new THREE.CylinderGeometry(rc + .9 * s, rc + .9 * s, 1.2 * s, 32), mPi); en.position.set(tx, yb + 8.6 * s, z); G.add(en); const bo = new THREE.Mesh(new THREE.CylinderGeometry(rc + .95 * s, rc + .95 * s, .3 * s, 32, 1, true), mOr); bo.position.copy(en.position); G.add(bo);
    const dome = new THREE.Mesh(new THREE.SphereGeometry(rc + .7 * s, 32, 14, 0, Math.PI * 2, 0, Math.PI / 2), mOr); dome.position.set(tx, yb + 9.2 * s, z); G.add(dome);
    const fl = new THREE.Mesh(new THREE.ConeGeometry(.5 * s, 4 * s, 8), mOr); fl.position.set(tx, yb + 9.2 * s + rc + 2.4 * s, z); G.add(fl); const cp = new THREE.Vector3(tx, fl.position.y + 2.4 * s, z); halo(cp, 6 * s, 0xffd070, .7);
    S.TEM.push({ x: tx, z, y: yb + 9.2 * s + rc, s }); }
  // le grand escalier qui monte au grand temple
  { const tx = 1035, z = nFZ(tx); for (let k = 0; k < 7; k++) { const x = 1010 + k * 1.6, y = nSOL(x, z); B(1.6, 1 + k * .8, 16, mPi, x, y + (1 + k * .8) / 2 - .4, z); } }
  // les obélisques
  for (const [x, sg] of [[828, 1], [862, -1], [905, 1], [948, -1], [990, 1]]) { const z = nFZ(x) + sg * 17, y = nSOL(x, z) - .4; const o = new THREE.Mesh(new THREE.CylinderGeometry(.9, 1.6, 17, 4), mPi); o.rotation.y = Math.PI / 4; o.position.set(x, y + 8.5, z); G.add(o);
    const pi = new THREE.Mesh(new THREE.ConeGeometry(1.25, 2.4, 4), mOr); pi.rotation.y = Math.PI / 4; pi.position.set(x, y + 18.2, z); G.add(pi); for (const a of [0, Math.PI / 2, Math.PI, -Math.PI / 2]) { const gl = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 13), mGly); gl.position.set(x + Math.cos(a) * 1.28, y + 8.5, z + Math.sin(a) * 1.28); gl.rotation.y = -a + Math.PI / 2; G.add(gl); } }
  // la pyramide à degrés, au loin
  for (let k = 0; k < 6; k++) { const s = 36 - k * 6; B(s, 5, s, mPi, 905, nSOL(905, nFZ(905) - 62) + 2.5 + k * 5, nFZ(905) - 62); } { const x = 905, z = nFZ(905) - 62; B(4, 4, 4, mOr, x, nSOL(x, z) + 32, z); halo(new THREE.Vector3(x, nSOL(x, z) + 35, z), 14, 0xffd070, .8); }
  // les colonnes (en instances) et les tambours tombés
  { const cg = new THREE.CylinderGeometry(1, 1, 1, 16, 1); { const P = cg.attributes.position; for (let i = 0; i < P.count; i++) { const a = Math.atan2(P.getZ(i), P.getX(i)), f = 1 - .05 * Math.max(0, Math.cos(a * 16)); P.setX(i, P.getX(i) * f); P.setZ(i, P.getZ(i) * f); } cg.computeVertexNormals(); }
    const IM = new THREE.InstancedMesh(cg, mPi, COL.length), CA = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), mPi, COL.length * 2), CH = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, .8, 1, 16), mOr, COL.length);
    COL.forEach((c, i) => { IM.setMatrixAt(i, nM4(c.x, c.y + c.h / 2, c.z, 0, 0, c.casse ? (rnd() - .5) * .12 : 0, c.r, c.h, c.r)); CA.setMatrixAt(i * 2, nM4(c.x, c.y + .3 * c.r, c.z, 0, 0, 0, c.r * 2.6, c.r * .6, c.r * 2.6));
      CA.setMatrixAt(i * 2 + 1, c.casse ? nM4(c.x + 2 + rnd() * 3, nSOL(c.x + 3, c.z + 2) + c.r * .9, c.z + 2, Math.PI / 2, rnd() * 3, 0, c.r * .95, 2.5, c.r * .95) : nM4(c.x, c.y + c.h + .35 * c.r, c.z, 0, 0, 0, c.r * 2.6, c.r * .7, c.r * 2.6));
      CH.setMatrixAt(i, c.casse ? nM4(0, -999, 0) : nM4(c.x, c.y + c.h - .1, c.z, 0, 0, 0, c.r * 1.4, c.r * .5, c.r * 1.4)); }); G.add(IM); G.add(CA); G.add(CH); }
  // les cristaux d'orichalque, qui brillent
  { const n = PEU ? 22 : 40, IM = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: 0xffffff }), n); for (let i = 0; i < n; i++) { const x = 790 + rnd() * 270, sg = rnd() < .5 ? -1 : 1, z = nFZ(x) + sg * (12 + rnd() * 30), y = nSOL(x, z) + .6, s = .5 + rnd() * 1.3, col = new THREE.Color([0x5affe8, 0xb07aff, 0x5ac8ff, 0xffd070][i % 4]);
      IM.setMatrixAt(i, nM4(x, y + s, z, rnd() * .4, rnd() * 3, rnd() * .4, s, s * 2, s)); IM.setColorAt(i, col); halo(new THREE.Vector3(x, y + s, z), s * 7, col, .55); } G.add(IM); }
  // ---------- le KRAKEN : le manteau rouge sombre tacheté, la tête, les deux yeux orange, huit bras couverts de ventouses
  const KR = new THREE.Group(); G.add(KR); { const kT = new THREE.CanvasTexture(toile(512, 256, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#3a0618"); g.addColorStop(1, "#6a1428"); c.fillStyle = g; c.fillRect(0, 0, w, h); for (let i = 0; i < 420; i++) { c.fillStyle = Math.random() < .6 ? `rgba(150,40,60,${.2 + Math.random() * .4})` : "rgba(30,0,10,.45)"; c.beginPath(); c.ellipse(Math.random() * w, Math.random() * h, 2 + Math.random() * 9, 2 + Math.random() * 6, Math.random() * 3, 0, 7); c.fill(); } }));
    const mK = std({ map: kT, roughness: .45, metalness: .05, emissive: 0x2a0410 }); const man = new THREE.Mesh(new THREE.SphereGeometry(6, 32, 22), mK); man.scale.set(1, 1.5, 1.05); man.position.set(2.5, 8, 0); man.rotation.z = -.45; KR.add(man);
    const te = new THREE.Mesh(new THREE.SphereGeometry(4.8, 28, 18), mK); te.scale.set(1.05, .85, 1.25); KR.add(te);
    const mY = new THREE.MeshStandardMaterial({ color: 0xffa020, emissive: 0xff7000, emissiveIntensity: 1.3, roughness: .2 }), mPu = new THREE.MeshBasicMaterial({ color: 0x080002 }); const YE2 = [];
    for (const sg of [-1, 1]) { const oe = new THREE.Mesh(new THREE.SphereGeometry(1.25, 20, 14), mY); oe.position.set(-3.7, 1.2, sg * 2.7); KR.add(oe); const pu = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), mPu); pu.scale.set(.12, .2, .62); pu.position.set(-4.78, 1.2, sg * 3.3); pu.rotation.y = sg * .5; KR.add(pu);
      const pa = new THREE.Mesh(new THREE.SphereGeometry(1.5, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2.6), mK); pa.position.set(-3.4, 1.4, sg * 2.7); pa.rotation.set(0, 0, .9); KR.add(pa); const p = new THREE.Vector3(); YE2.push({ oe, p, h: halo(p, 7, 0xff8a10, 0) }); }
    const NB = 8, NJ = 16, J = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 12, 8), mK, NB * NJ), SG = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1, 1, 12, 1, true), mK, NB * (NJ - 1)), VE = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, .8, .3, 10), std({ color: 0xf0b8b8, roughness: .5 }), NB * (NJ - 1) * 2);
    J.frustumCulled = SG.frustumCulled = VE.frustumCulled = false; KR.add(J); KR.add(SG); KR.add(VE); const BR = []; for (let k = 0; k < NB; k++) { const a = (k + .5) / NB * Math.PI * 2; BR.push({ a, b: new THREE.Vector3(Math.cos(a) * 3.2, -3, Math.sin(a) * 3.2), pts: Array.from({ length: NJ }, () => new THREE.Vector3()), at: 0, ph: k * 1.7 }); }
    KR.userData = { BR, J, SG, VE, NJ, YE2, man }; KR.visible = false; }
  S.KR = KR;
  // ---------- les nuages de particules : la neige marine autour de la caméra, la bioluminescence des abysses, l'encre, les bulles du Nautilus, les étincelles
  const nuage = (n, taille, add = true, att = false) => { const geo = new THREE.BufferGeometry(), pos = new Float32Array(n * 3).fill(-9999), col = new Float32Array(n * 3); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
    const m = new THREE.Points(geo, new THREE.PointsMaterial({ size: att ? taille : taille * Math.min(2, devicePixelRatio || 1), sizeAttenuation: att, map: PT, vertexColors: true, transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, fog: false })); m.frustumCulled = false; G.add(m); return { m, pos, col, geo, n }; };
  S.NEI = nuage(PEU ? 500 : 1100, 2.6); for (let i = 0; i < S.NEI.n; i++) { S.NEI.pos.set([(rnd() - .5) * 70, (rnd() - .5) * 40, (rnd() - .5) * 70], i * 3); S.NEI.col.set([.75, .9, 1], i * 3); }
  S.BIO = nuage(PEU ? 400 : 900, 4); for (let i = 0; i < S.BIO.n; i++) { const x = 560 + rnd() * 220, z = nFZ(x) + (rnd() - .5) * 50; S.BIO.pos.set([x, nFY(x) + (rnd() - .5) * 30, z], i * 3); const k = [[.3, 1, .9], [.4, .6, 1], [1, .4, .8], [.7, .5, 1]][i % 4]; S.BIO.col.set(k, i * 3); }
  S.ENC = nuage(PEU ? 50 : 90, 9, false, true); S.BUL = nuage(PEU ? 140 : 260, 4); S.ETI = nuage(PEU ? 160 : 300, 7);
  S.raiT = new THREE.CanvasTexture(toile(64, 256, (x) => { const gr = x.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "rgba(255,255,255,.9)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, 64, 256); const h = x.createLinearGradient(0, 0, 64, 0); h.addColorStop(0, "rgba(0,0,0,1)"); h.addColorStop(.5, "rgba(0,0,0,0)"); h.addColorStop(1, "rgba(0,0,0,1)"); x.globalCompositeOperation = "destination-out"; x.fillStyle = h; x.fillRect(0, 0, 64, 256); }));
  S.RAIS = []; for (let i = 0; i < (PEU ? 8 : 14); i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(3 + rnd() * 5, 70), new THREE.MeshBasicMaterial({ map: S.raiT, color: 0xd8fff4, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); m.userData = { dx: rnd() * 120 - 20, dz: (rnd() - .5) * 70, ph: rnd() * 6 }; m.rotation.set(0, rnd() * 3, .3 + rnd() * .15); G.add(m); S.RAIS.push(m); }

  // ---------- l'animation de tout ce petit monde (cam : la caméra en coordonnées du monde des fonds ; N : la position du Nautilus)
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), V = new THREE.Vector3(), V2 = new THREE.Vector3(), S1 = new THREE.Vector3(), CC = new THREE.Color();
  S.anime = (t, dt, cam, camQ, N, P) => {   // P : { rais, cau, neige (couleur), bio, surf }
    ciel.position.copy(cam); S.cau.offset.set(t * .02, t * .013); sol2.material.opacity = P.cau;
    S.RAIS.forEach((m, i) => { const u = m.userData; let x = cam.x + u.dx; if (x < cam.x - 30) u.dx += 150; if (x > cam.x + 130) u.dx -= 150; m.position.set(cam.x + u.dx, nFY(cam.x + u.dx) + 22, nFZ(cam.x + u.dx) + u.dz); m.material.opacity = P.rais * (.1 + .07 * Math.sin(t * .5 + u.ph)); });
    surf.material.opacity = P.surf; surf.position.x = cam.x; surf.position.z = cam.z; S.surfT.offset.set(t * .01, t * .007);
    // la neige marine : on la garde autour de la caméra
    { const A = S.NEI.pos; for (let i = 0; i < S.NEI.n; i++) { let x = A[i * 3], y = A[i * 3 + 1], z = A[i * 3 + 2]; y -= dt * .25; if (x - cam.x > 35) x -= 70; else if (x - cam.x < -35) x += 70; if (y - cam.y > 20) y -= 40; else if (y - cam.y < -20) y += 40; if (z - cam.z > 35) z -= 70; else if (z - cam.z < -35) z += 70; A[i * 3] = x; A[i * 3 + 1] = y; A[i * 3 + 2] = z; }
      S.NEI.geo.attributes.position.needsUpdate = true; S.NEI.m.material.opacity = P.neige; }
    S.BIO.m.material.opacity = P.bio * (.7 + .3 * Math.sin(t * 2));
    // les méduses
    let o = 0; const mx = new THREE.Matrix4();
    MED.forEach((m, i) => { const d = m.p.distanceTo(cam), f = d > 95 ? 0 : 1 - nSm(55, 95, d), pu = Math.sin(t * 1.7 + m.ph); m.p.y = m.y0 + Math.sin(t * m.v + m.ph) * 1.5; m.p.x = m.x0 + Math.sin(t * .2 + m.ph) * 1.2;
      const dn = N ? m.p.distanceTo(N) : 99; m.eclat += ((dn < 12 ? 1 : 0) - m.eclat) * Math.min(1, dt * 2); const br = f * (.55 + .25 * (pu * .5 + .5) + m.eclat * 1.3);
      m.h.k = br * .6; CC.copy(m.col).multiplyScalar(br); S1.set(m.s * (1 + pu * .1), m.s * (.75 - pu * .15), m.s * (1 + pu * .1)); m4.compose(m.p, q.identity(), S1); capM.setMatrixAt(i, m4); capM.setColorAt(i, CC);
      V.copy(m.p); V.y += m.s * .1; S1.setScalar(m.s); m4.compose(V, q, S1); corM.setMatrixAt(i, m4); corM.setColorAt(i, CC.copy(m.col).lerp(new THREE.Color(1, 1, 1), .4).multiplyScalar(br));
      for (let k = 0; k < NF; k++) { const a = k / NF * Math.PI * 2, r0 = m.s * .7; let px = m.p.x + Math.cos(a) * r0, py = m.p.y, pz = m.p.z + Math.sin(a) * r0;
        for (let j = 0; j < NS; j++) { const nx = m.p.x + Math.cos(a) * r0 * (1 - j * .06) + Math.sin(t * 2 + j * .7 + a) * .12 * j * m.s, ny = py - m.s * .42, nz = m.p.z + Math.sin(a) * r0 * (1 - j * .06) + Math.cos(t * 1.6 + j * .6) * .12 * j * m.s, fa = br * (1 - j / NS) * .8;
          fP.set([px, py, pz, nx, ny, nz], o); fC.set([m.col.r * fa, m.col.g * fa, m.col.b * fa, m.col.r * fa * .8, m.col.g * fa * .8, m.col.b * fa * .8], o); o += 6; px = nx; py = ny; pz = nz; } } });
    capM.instanceMatrix.needsUpdate = corM.instanceMatrix.needsUpdate = true; capM.instanceColor.needsUpdate = corM.instanceColor.needsUpdate = true; fG.attributes.position.needsUpdate = fG.attributes.color.needsUpdate = true;
    // les bancs de poissons
    BANCS.forEach(b => { V.set(b.ax + Math.sin(t * .13 + b.ax) * 10, nFY(b.ax) + 1 + Math.sin(t * .2 + b.ax) * 3, nFZ(b.ax) + Math.cos(t * .11 + b.ax) * 12); if (N) { V2.copy(V).add(b.d).sub(N); const dn = V2.length(); if (dn < 16) b.d.addScaledVector(V2.normalize(), (16 - dn) * dt * 1.2); } b.d.multiplyScalar(1 - dt * .15); b.c.copy(V).add(b.d); });
    for (let i = 0; i < NPO; i++) { const d = PD[i], b = BANCS[d.b], vis = Math.abs(b.c.x - cam.x) < 110; if (!vis) { m4.makeScale(0, 0, 0); POI.setMatrixAt(i, m4); QUE.setMatrixAt(i, m4); continue; } const a = d.ph + t * d.v * (1 + .3 * Math.sin(t * .3 + d.b)), sc = b.sc * d.s;
      V.set(b.c.x + Math.cos(a) * d.r * 1.6, b.c.y + d.y + Math.sin(t * 1.1 + i) * .3, b.c.z + Math.sin(a) * d.r); e.set(0, -a - Math.PI / 2 + Math.PI, Math.sin(t * 8 + i) * .1); q.setFromEuler(e); S1.setScalar(sc); m4.compose(V, q, S1); POI.setMatrixAt(i, m4);
      mx.makeRotationY(Math.sin(t * 9 + i) * .35); m4.multiply(mx); QUE.setMatrixAt(i, m4); }
    POI.instanceMatrix.needsUpdate = QUE.instanceMatrix.needsUpdate = true;
    // les algues
    for (let i = 0; i < NKE; i++) { const k = KD[i]; if (Math.abs(k.x - cam.x) > 120) { m4.makeScale(0, 0, 0); KEL.setMatrixAt(i, m4); continue; } e.set(Math.sin(t * .8 + k.ph) * .12, k.ry, Math.sin(t * .6 + k.ph) * .1); q.setFromEuler(e); V.set(k.x, k.y, k.z); S1.setScalar(k.s); m4.compose(V, q, S1); KEL.setMatrixAt(i, m4); } KEL.instanceMatrix.needsUpdate = true;
    // les halos, tournés vers la caméra
    let nh = 0; for (const h of HAL) { if (h.k <= .01) continue; const d = h.p.distanceTo(cam); if (d > 120) continue; const f = 1 - nSm(70, 120, d); S1.setScalar(h.s); m4.compose(h.p, camQ, S1); halM.setMatrixAt(nh, m4); halM.setColorAt(nh, CC.copy(h.c).multiplyScalar(h.k * f)); if (++nh >= halM.instanceMatrix.count) break; }
    halM.count = nh; halM.instanceMatrix.needsUpdate = true; if (halM.instanceColor) halM.instanceColor.needsUpdate = true;
  };
  // le Kraken : ses bras (a : l'attaque de chaque bras vers la cible, 0..1 ; tgt : la cible dans son repère ; recul 0..1)
  S.animeKraken = (t, A, tgt, recul) => { const U = KR.userData, m4b = new THREE.Matrix4(), up = new THREE.Vector3(0, 1, 0), Y = new THREE.Vector3(0, 1, 0), dir = new THREE.Vector3(), cot = new THREE.Vector3(), des = new THREE.Vector3(), mil = new THREE.Vector3(), Q = new THREE.Quaternion(), SS = new THREE.Vector3();
    let ij = 0, is = 0, iv = 0; U.BR.forEach((b, k) => { const out = new THREE.Vector3(Math.cos(b.a), 0, Math.sin(b.a)), side = new THREE.Vector3(-Math.sin(b.a), 0, Math.cos(b.a)), at = A[k] || 0, Lb = 34 * (1 - recul * .35);
      for (let j = 0; j < U.NJ; j++) { const s = j / (U.NJ - 1), P = b.pts[j];
        // au repos : le bras s'étale, descend, puis la pointe s'enroule ; il ondule
        P.copy(b.b).addScaledVector(out, Lb * s * .85).addScaledVector(up, -Lb * .25 * s + Math.sin(s * 3.4 + t * .9 + b.ph) * 3.2 * s + recul * 6 * s * s).addScaledVector(side, Math.sin(t * 1.3 + s * 4 + b.ph) * 3 * s);
        if (at > 0) { V.copy(b.b).lerp(tgt, s); V.addScaledVector(side, Math.sin(t * 3 + s * 6 + b.ph) * 1.6 * s * (1 - s)); V.addScaledVector(up, Math.sin(s * Math.PI) * 5); P.lerp(V, at * Math.min(1, s * 3)); } }
      for (let j = 0; j < U.NJ; j++) { const s = j / (U.NJ - 1), r = 1.25 * (1 - s * .86); SS.setScalar(r); m4b.compose(b.pts[j], Q.identity(), SS); U.J.setMatrixAt(ij++, m4b);
        if (j < U.NJ - 1) { const A2 = b.pts[j], B2 = b.pts[j + 1]; dir.subVectors(B2, A2); const l = dir.length(); dir.normalize(); mil.addVectors(A2, B2).multiplyScalar(.5); Q.setFromUnitVectors(Y, dir); const r2 = 1.25 * (1 - (s + .5 / (U.NJ - 1)) * .86); SS.set(r2, l, r2); m4b.compose(mil, Q, SS); U.SG.setMatrixAt(is++, m4b);
          cot.crossVectors(dir, up).normalize(); des.crossVectors(dir, cot).normalize(); if (des.y > 0) des.negate();
          for (const sg of [-1, 1]) { V.copy(mil).addScaledVector(des, r2 * .82).addScaledVector(cot, sg * r2 * .42); Q.setFromUnitVectors(Y, des); SS.set(r2 * .34, r2 * .5, r2 * .34); m4b.compose(V, Q, SS); U.VE.setMatrixAt(iv++, m4b); } } } });
    U.J.instanceMatrix.needsUpdate = U.SG.instanceMatrix.needsUpdate = U.VE.instanceMatrix.needsUpdate = true; };
  return S; }


/* les petits sons : la perle (un carillon), l'éclair (un craquement électrique) */
let nAC = null; const nSon = (type) => { try { nAC = nAC || new (window.AudioContext || window.webkitAudioContext)(); const a = nAC, t = a.currentTime, out = a.createGain(); out.gain.value = .35 * (M ? M.volumeGeneral ?? 1 : 1); out.connect(a.destination);
  if (type === "perle") { [1568, 2093, 2637].forEach((f, i) => { const o = a.createOscillator(), g = a.createGain(); o.type = "sine"; o.frequency.value = f; g.gain.setValueAtTime(0, t + i * .06); g.gain.linearRampToValueAtTime(.5, t + i * .06 + .01); g.gain.exponentialRampToValueAtTime(.001, t + i * .06 + .7); o.connect(g).connect(out); o.start(t + i * .06); o.stop(t + 1); }); }
  else { const n = a.sampleRate * .8, b = a.createBuffer(1, n, a.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 2) * (Math.random() < .08 ? 3 : 1); const s = a.createBufferSource(); s.buffer = b; const f = a.createBiquadFilter(); f.type = "bandpass"; f.frequency.value = 1800; f.Q.value = .7; s.connect(f).connect(out); s.start(t);
    const o = a.createOscillator(), g = a.createGain(); o.type = "sawtooth"; o.frequency.setValueAtTime(90, t); o.frequency.exponentialRampToValueAtTime(40, t + .6); g.gain.setValueAtTime(.5, t); g.gain.exponentialRampToValueAtTime(.001, t + .7); o.connect(g).connect(out); o.start(t); o.stop(t + .8); } } catch (e) {} };

function fondsNautilus(L, o) {
  if (!M) return; const p = M.gens.get(M.moiNum); if (!p) return; L.cineNaut = true;
  const PEU = PETIT || MOBILE || GPU_MODESTE, SC = M.scene, c = M.camera, C0 = M.ctx.conteneur || document.body, sm = nSm, OFF2 = new THREE.Vector3(-20000, 200, -20000);
  const voile = document.createElement("div"); voile.style.cssText = "position:absolute;inset:0;background:radial-gradient(circle, #bff4ff, #0a6aa0);opacity:1;transition:opacity 1.6s;pointer-events:none;z-index:40"; C0.appendChild(voile);
  const bande = (h) => { const b = document.createElement("div"); b.style.cssText = `position:absolute;left:0;right:0;${h}:0;height:11vh;background:#000;transition:height 1.6s ease;z-index:39;pointer-events:none`; C0.appendChild(b); return b; }, B1 = bande("top"), B2 = bande("bottom");
  const ui = (css, html) => { const d = document.createElement("div"); d.style.cssText = "position:absolute;z-index:42;pointer-events:none;opacity:0;transition:opacity 1.2s;" + css; d.innerHTML = html; C0.appendChild(d); return d; };
  const chap = ui("left:0;right:0;top:36%;text-align:center;font:italic 400 clamp(18px,3.4vw,38px)/1.4 Georgia,serif;letter-spacing:.18em;color:#f3d27a;text-shadow:0 0 18px rgba(255,200,90,.6),0 3px 8px #000", "Les merveilles des profondeurs");
  const atl = ui("left:0;right:0;top:30%;text-align:center;font:700 clamp(34px,8vw,92px)/1 Georgia,serif;letter-spacing:.3em;color:#ffd77a;text-shadow:0 0 24px rgba(255,200,90,.8),0 0 70px rgba(60,220,210,.5),0 4px 10px #000;transition:opacity 2s", "ATLANTIDE<div style='font:italic 400 clamp(14px,2.4vw,24px)/1.8 Georgia,serif;letter-spacing:.3em;color:#bfeee8'>la cité engloutie</div>");
  const aide = ui("left:50%;top:15vh;transform:translateX(-50%);width:min(90vw,640px);text-align:center;padding:12px 18px;border-radius:14px;background:rgba(4,30,50,.72);border:2px solid #e8c878;font:600 clamp(13px,1.8vw,17px)/1.5 Lato,Arial,sans-serif;color:#fff4dc", "🕹️ <b>Pilotez le Nautilus</b> : flèches ou ZQSD · glissez le doigt sur l'écran · joystick<br>✨ Attrapez les <b>perles de lumière</b> !");
  const cpt = ui("right:max(16px,3vw);top:calc(11vh + 12px);padding:6px 14px;border-radius:20px;background:rgba(4,30,50,.7);border:2px solid #e8c878;font:700 18px Lato,Arial,sans-serif;color:#ffe9a0", "✨ 0 / 36");
  const btnE = document.createElement("button"); btnE.type = "button"; btnE.innerHTML = "⚡<div style='font:800 15px Lato,Arial,sans-serif;letter-spacing:.1em'>ÉCLAIR !</div><div style='font:500 11px Lato,Arial,sans-serif;opacity:.8'>Espace · A</div>";
  btnE.style.cssText = "position:absolute;right:max(18px,4vw);bottom:calc(11vh + 20px);z-index:43;width:118px;height:118px;border-radius:50%;border:3px solid #bff4ff;background:radial-gradient(circle,#4ad8ff,#0a4a8a);color:#fff;font:700 42px/1 Arial;cursor:pointer;box-shadow:0 0 30px #4ad8ff;display:none;animation:nautPulse .7s infinite alternate";
  if (!document.getElementById("styleNaut")) { const st = document.createElement("style"); st.id = "styleNaut"; st.textContent = "@keyframes nautPulse{from{transform:scale(1);box-shadow:0 0 18px #4ad8ff}to{transform:scale(1.08);box-shadow:0 0 44px #bff4ff}}"; document.head.appendChild(st); } C0.appendChild(btnE);
  const flash = document.createElement("div"); flash.style.cssText = "position:absolute;inset:0;background:radial-gradient(circle,rgba(220,250,255,.9),rgba(60,180,255,.35));opacity:0;transition:opacity .45s;pointer-events:none;z-index:38"; C0.appendChild(flash);
  // le monde, le Nautilus, les lumières (toutes ajoutées maintenant, derrière l'écran : rien ne se recalcule pendant le film)
  const W = fondsMonde(PEU); W.G.position.copy(OFF2); SC.add(W.G); const NA = nautilus3D(), U = NA.userData; NA.rotation.order = "YZX"; W.G.add(NA); U.vitre.emissiveIntensity = 1.4; NA.traverse(m => { if (m.isMesh) { m.castShadow = false; m.receiveShadow = false; } });
  const hemi = new THREE.HemisphereLight(0xa8f0ff, 0x18303a, 1.5); W.G.add(hemi); const sun = new THREE.DirectionalLight(0xd8f8ff, 1.8), sunT = new THREE.Object3D(); sun.position.set(30, 100, 20); W.G.add(sun); W.G.add(sunT); sun.target = sunT;
  const spot = new THREE.SpotLight(0xfff0d0, 0, 80, .42, .55, 1); spot.position.set(13.6, .6, 0); NA.add(spot); spot.target.position.set(45, -4, 0); NA.add(spot.target);
  const fais = new THREE.Mesh(new THREE.ConeGeometry(5, 32, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff0c0, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false })); fais.rotation.z = Math.PI / 2; fais.position.set(13.6 + 16, .3, 0); NA.add(fais);
  const ATL = [[880, 0x5affe8], [945, 0xb07aff], [1030, 0xffc860]].map(([x, col]) => { const l = new THREE.PointLight(col, 0, 70, 1); l.position.set(x, nFY(x) + 6, nFZ(x)); W.G.add(l); return l; });
  const fog0 = SC.fog, far0 = c.far, near0 = c.near, sob0 = SC.onBeforeRender, FOG = new THREE.Fog(0x1a86b8, 6, 130), fogC = new THREE.Color(0x1a86b8);
  SC.fog = FOG; SC.onBeforeRender = function (...a) { FOG.color.copy(fogC); if (sob0) sob0.apply(this, a); }; c.far = 450; c.near = .1; c.updateProjectionMatrix(); p.g.visible = false;
  try { M.rendu.compile(SC, c); } catch (e) {}
  // les perles de lumière
  const PER = []; { const xs = []; for (let x = 30; x <= 240; x += 18) xs.push(x); for (let x = 280; x <= 540; x += 20) xs.push(x); for (let x = 812; x <= 966; x += 17) xs.push(x);
    xs.forEach((x, i) => { const pp = new THREE.Vector3(x, nFY(x) + 3.5 * Math.sin(i * .37 + 1), nFZ(x) + 9 * Math.sin(i * .55)); pp.y = Math.max(pp.y, nSOL(x, pp.z) + 2.5); PER.push({ p: pp, y0: pp.y, h: W.halo(pp, 3.4, 0xffe890, .9), pris: false, i }); }); }
  const perM = new THREE.InstancedMesh(new THREE.SphereGeometry(.32, 14, 10), new THREE.MeshBasicMaterial({ color: 0xfff6d0 }), PER.length); W.G.add(perM); let nP = 0;
  // les commandes : le clavier, le doigt (ou la souris) qu'on fait glisser, la manette
  const K = {}, TO = { d: null, x: 0, y: 0 }; let feuDem = false;
  const kd = (e) => { const k = (e.key || "").toLowerCase(); if (/^(arrow(left|right|up|down)|[qadzws]| |enter|e)$/.test(k)) { if (!K[k] && (k === " " || k === "enter" || k === "e")) feuDem = true; K[k] = true; e.preventDefault(); e.stopPropagation(); } };
  const ku = (e) => { const k = (e.key || "").toLowerCase(); if (k in K) { K[k] = false; e.preventDefault(); e.stopPropagation(); } };
  const cv = M.rendu.domElement, pd = (e) => { TO.d = { x: e.clientX, y: e.clientY }; e.stopPropagation(); }, pm = (e) => { if (!TO.d) return; TO.x = Math.max(-1, Math.min(1, (e.clientX - TO.d.x) / 70)); TO.y = Math.max(-1, Math.min(1, -(e.clientY - TO.d.y) / 70)); e.stopPropagation(); }, pu = () => { TO.d = null; TO.x = TO.y = 0; };
  addEventListener("keydown", kd, true); addEventListener("keyup", ku, true); cv.addEventListener("pointerdown", pd, true); addEventListener("pointermove", pm, true); addEventListener("pointerup", pu, true); btnE.addEventListener("pointerdown", (e) => { feuDem = true; e.stopPropagation(); e.preventDefault(); });
  let padB = false; const entree = () => { let x = (K.arrowright || K.d ? 1 : 0) - (K.arrowleft || K.q || K.a ? 1 : 0), y = (K.arrowup || K.z || K.w ? 1 : 0) - (K.arrowdown || K.s ? 1 : 0); x += TO.x; y += TO.y;
    try { for (const g of navigator.getGamepads ? navigator.getGamepads() : []) { if (!g) continue; const ax = g.axes[0] || 0, ay = g.axes[1] || 0; if (Math.abs(ax) > .15) x += ax; if (Math.abs(ay) > .15) y -= ay; const B = g.buttons; if (B[14] && B[14].pressed) x -= 1; if (B[15] && B[15].pressed) x += 1; if (B[12] && B[12].pressed) y += 1; if (B[13] && B[13].pressed) y -= 1;
      const f = [0, 1, 2, 3, 5, 7].some(i => B[i] && B[i].pressed); if (f && !padB) feuDem = true; padB = f; break; } } catch (e) {} if (window.__nautIn) { x += window.__nautIn.x; y += window.__nautIn.y; }
    return [Math.max(-1, Math.min(1, x)), Math.max(-1, Math.min(1, y))]; };
  // la musique, l'horloge
  const mus = new Audio("sons/nautilus-fonds.mp3"); mus.volume = M.volumeGeneral ?? 1; mus.play().catch(() => {}); let t0 = performance.now(); mus.addEventListener("playing", () => { const d = (performance.now() - t0) / 1000 - mus.currentTime; if (d > 0 && d < 3) t0 += d * 1000; }, { once: true });
  setTimeout(() => { voile.style.opacity = "0"; }, 150);
  const dits = new Set(), dire = (k, t, txt, ms) => { if (t >= k && !dits.has(k)) { dits.add(k); stFilm(txt, ms, "Capitaine Nemo"); } };
  // l'avancée du Nautilus, réglée sur la musique : le jardin des méduses, le récif, les abysses, l'Atlantide, le Kraken
  const XK = [[0, -62], [12, -6], [40, 250], [66, 555], [90, 770], [112, 960], [122, 992], [126, 996], [138, 1000], [146, 1008], [156, 1030]];
  const FOGK = [[0, 0x1f8fbf], [12, 0x1a86b8], [40, 0x1e9cc0], [62, 0x1a7aa0], [68, 0x062038], [73, 0x020a1a], [88, 0x020a1a], [93, 0x0b4560], [112, 0x0a3550], [118, 0x1c0a26], [138, 0x240c26], [146, 0x155a80], [156, 0x9ae8ff]];
  const FARK = [[0, 130], [62, 120], [70, 48], [88, 48], [94, 150], [112, 140], [118, 100], [146, 120], [156, 80]], HEMK = [[0, 1.7], [62, 1.4], [70, .16], [88, .16], [95, 1.2], [112, 1.0], [118, .55], [146, 1.4], [156, 2.2]], SUNK = [[0, 2.0], [62, 1.2], [70, 0], [88, 0], [95, .9], [112, .7], [118, .3], [146, 1.6], [156, 2.5]];
  const RAIK = [[0, .8], [62, .5], [69, 0], [91, 0], [97, .45], [112, .3], [118, 0], [146, .6], [156, 1]], CAUK = [[0, .2], [38, .17], [62, .12], [68, 0], [156, 0]], BIOK = [[0, 0], [66, 0], [72, 1], [88, 1], [94, 0]], SURK = [[0, 0], [146, 0], [152, .8], [156, 1]];
  const N = new THREE.Vector3(), T = new THREE.Vector3(), cam = new THREE.Vector3(), vue = new THREE.Vector3(), camV = new THREE.Vector3(), vueV = new THREE.Vector3(), Wv = new THREE.Vector3(), Q = new THREE.Quaternion(), M4 = new THREE.Matrix4();
  let ox = 0, oy = 0, vx = 0, vy = 0, tPrec = 0, fini = false, modeP = "", hits = 0, tHit = -9, tFuite = 0, kraY = -75, kraX = 1052, cri = 0;
  const KR = W.KR, KU = KR.userData, BA = W.BA, A8 = new Array(8).fill(0), tgt = new THREE.Vector3(), aide0 = { on: false };
  const ECL = Array.from({ length: 6 }, () => { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(18 * 3), 3)); const l = new THREE.Line(g, new THREE.LineBasicMaterial({ color: 0xd8f8ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); l.frustumCulled = false; W.G.add(l); return l; });
  const eclair = (A, B, l) => { const P = l.geometry.attributes.position; for (let i = 0; i < 18; i++) { const u = i / 17, j = i && i < 17 ? 1.6 * Math.sin(u * Math.PI) : 0; P.setXYZ(i, A.x + (B.x - A.x) * u + (Math.random() - .5) * j * 2, A.y + (B.y - A.y) * u + (Math.random() - .5) * j * 2, A.z + (B.z - A.z) * u + (Math.random() - .5) * j * 2); } P.needsUpdate = true; };
  const bulles = (x, y, z, n, col, v) => { const E = W.ETI; for (let k = 0; k < n; k++) { const i = (E.i = ((E.i || 0) + 1) % E.n); E.pos.set([x, y, z], i * 3); E.col.set(col, i * 3); (E.v = E.v || [])[i] = [(Math.random() - .5) * v, (Math.random() - .3) * v, (Math.random() - .5) * v, 1]; } };
  const fin = (suite = true) => { if (fini) return; fini = true; const v0 = mus.volume, ta = performance.now(); const fo = () => { const k = (performance.now() - ta) / 1200; if (k >= 1) { try { mus.pause(); } catch (e) {} return; } mus.volume = v0 * (1 - k); requestAnimationFrame(fo); }; fo();
    voile.style.transition = "opacity .9s"; voile.style.opacity = "1"; removeEventListener("keydown", kd, true); removeEventListener("keyup", ku, true); cv.removeEventListener("pointerdown", pd, true); removeEventListener("pointermove", pm, true); removeEventListener("pointerup", pu, true);
    for (const d of [chap, atl, aide, cpt, btnE, flash]) d.remove(); if (M.passerBtn) { M.passerBtn.remove(); M.passerBtn = null; }
    setTimeout(() => { const X = { W, NA, spot, fais, hemi, sun, ATL, fog0, far0, near0, sob0, FOG, fogC, nP, nT: PER.length, voile, B1, B2 }; ECL.forEach(l => W.G.remove(l)); W.G.remove(perM);
      if (suite) retourNautilus(L, o, X); else nautFinTout(L, o, X, p); }, 950); };
  M.passerBtn = boutonPasser(() => fin(true));
  M.cine = { gel: true, fov: [56, 66], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, t = window.__nautForceT2 != null ? window.__nautForceT2 : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now; window.__nautT2 = t;
      if (t > 156.2 || (window.__nautForceT2 == null && tr > 190) || !M || M.L !== L) { fin(true); return; }
      // l'eau : la couleur, le brouillard, les lumières, selon l'endroit
      nKc(FOGK, t, fogC); FOG.color.copy(fogC); FOG.far = nK(FARK, t); FOG.near = Math.min(8, FOG.far * .1); W.ciel.material.color.copy(fogC).multiplyScalar(1.6); hemi.intensity = nK(HEMK, t); sun.intensity = nK(SUNK, t); hemi.color.copy(fogC).lerp(new THREE.Color(0xffffff), .6);
      // le pilotage
      const pil = t > 9.5 && t < 112 && !(t > 80.5 && t < 86.5) && !(t > 90 && t < 96.5); const [ix, iy] = pil ? entree() : [0, 0];
      if (pil) { vx += (ix * 13 - vx) * Math.min(1, dt * 2.5); vy += (iy * 7 - vy) * Math.min(1, dt * 2.5); } else { vx += (-ox * .6 - vx) * Math.min(1, dt * 1.5); vy += (-oy * .6 - vy) * Math.min(1, dt * 1.5); }
      if (pil && !aide0.on && t < 20) { aide0.on = true; aide.style.opacity = "1"; cpt.style.opacity = "1"; } if (t > 19 && aide.style.opacity === "1") aide.style.opacity = "0"; if (t > 112 && cpt.style.opacity === "1") cpt.style.opacity = "0";
      ox = Math.max(-15, Math.min(15, ox + vx * dt)); oy = Math.max(-6, Math.min(8, oy + vy * dt));
      const x = nK(XK, t), spd = Math.max(1, (nK(XK, t + .1) - nK(XK, t - .1)) / .2), dy = (nFY(x + 1) - nFY(x - 1)) / 2, dz = (nFZ(x + 1) - nFZ(x - 1)) / 2;
      const mont = 34 * sm(146, 156, t); N.set(x, nFY(x) + oy + mont, nFZ(x) + ox); const so = nSOL(N.x, N.z) + 3.2; if (N.y < so) { oy += so - N.y; N.y = so; vy = Math.max(0, vy); } if (t > 77 && t < 88) { const m = nFY(x) + 1.5 * sm(77, 80, t); if (N.y < m) { oy += m - N.y; N.y = m; } }
      NA.position.copy(N); NA.rotation.set(-vx * .035, -Math.atan2(dz + vx / spd, 1), Math.atan2(dy + vy / spd, 1) + .5 * sm(144, 148, t) * (1 - sm(153, 156, t))); U.anime(t * (1 + spd * .1)); T.set(1, dy, dz).normalize();
      // le fanal dans les abysses
      const fa = sm(67, 69, t) * (1 - sm(94, 98, t)); spot.intensity = fa * 90; fais.material.opacity = fa * .045;
      ATL.forEach((l, i) => { l.intensity = sm(90 + i * 2, 94 + i * 2, t) * (1 - sm(146, 150, t)) * 40; });
      // les perles
      for (const P of PER) { if (P.pris) continue; P.p.y = P.y0 + Math.sin(t * 2 + P.i) * .3; P.h.k = .7 + .3 * Math.sin(t * 4 + P.i); const ap = Wv.copy(P.p).sub(N), u = Math.max(-13, Math.min(13, ap.dot(T))), d = ap.addScaledVector(T, -u).length();
        if (pil && d < 3.2) { P.pris = true; P.h.k = 0; nP++; cpt.innerHTML = `✨ ${nP} / ${PER.length}`; nSon("perle"); bulles(P.p.x, P.p.y, P.p.z, 30, [1, .9, .5], 6); cpt.animate && cpt.animate([{ transform: "scale(1.3)" }, { transform: "scale(1)" }], { duration: 300 }); } }
      PER.forEach((P, i) => { M4.makeScale(P.pris ? 0 : 1, P.pris ? 0 : 1, P.pris ? 0 : 1).setPosition(P.p); perM.setMatrixAt(i, M4); }); perM.instanceMatrix.needsUpdate = true;
      // les étincelles et les bulles du Nautilus
      { const E = W.ETI; E.v = E.v || []; for (let i = 0; i < E.n; i++) { const v = E.v[i]; if (!v || v[3] <= 0) continue; v[3] -= dt * .9; E.pos[i * 3] += v[0] * dt; E.pos[i * 3 + 1] += v[1] * dt; E.pos[i * 3 + 2] += v[2] * dt; v[0] *= .96; v[1] *= .96; v[2] *= .96; if (v[3] <= 0) E.pos[i * 3 + 1] = -9999; } E.geo.attributes.position.needsUpdate = true; E.geo.attributes.color.needsUpdate = true; }
      { const B = W.BUL; B.v = B.v || new Float32Array(B.n); for (let k = 0; k < 3; k++) { const i = (B.i = ((B.i || 0) + 1) % B.n); Wv.set(-13.2, (Math.random() - .5) * 1.2, (Math.random() - .5) * 1.2).applyEuler(NA.rotation).add(N); B.pos.set([Wv.x, Wv.y, Wv.z], i * 3); B.col.set([.8, .95, 1], i * 3); B.v[i] = 1; }
        for (let i = 0; i < B.n; i++) { B.pos[i * 3 + 1] += dt * 1.6; } B.geo.attributes.position.needsUpdate = true; B.geo.attributes.color.needsUpdate = true; }
      // les raies mantas, qui nous accompagnent sur le récif
      W.mantas.forEach((m, k) => { const on = t > 44 && t < 70; m.g.visible = on; if (!on) return; const e1 = 1 - sm(44, 52, t), e2 = sm(62, 70, t), off = [[6, 6, -13], [16, 8, 11], [-2, 10, 17]][k]; m.g.position.set(N.x + off[0] + 60 * e1 + Math.sin(t * .4 + k) * 2, N.y + off[1] + 30 * e2 + Math.sin(t * .7 + k) * 1.2, N.z + off[2] + Math.cos(t * .3 + k) * 2);
        m.g.rotation.set(Math.sin(t * .5 + k) * .1, -Math.atan2(dz, 1), .15 * e2); const f = Math.sin(t * 1.5 + k * 2) * .55; m.aG.rotation.x = f; m.aD.rotation.x = -f; });
      // la baudroie
      { const bx = 697, on = t > 70 && t < 95; BA.visible = on; if (on) { const fu = sm(86, 92, t); BA.position.set(bx + fu * 6, nFY(bx) - 4.2 - fu * 14, nFZ(bx) + 1.5); BA.rotation.set(0, Math.sin(t * .5) * .15, Math.sin(t * .8) * .05 - fu * .4); BA.userData.mach.rotation.z = .6 * sm(82.3, 82.9, t) * (1 - sm(84.6, 85.2, t)) + .05 * Math.sin(t * 2);
        BA.updateMatrix(); W.lanP.copy(BA.userData.lan.position); W.lanP.y += Math.sin(t * 1.7) * .15; W.lanP.applyMatrix4(BA.matrix); W.lanH.k = sm(75, 77, t) * (.8 + .3 * Math.sin(t * 5)) * (1 - fu); } else W.lanH.k = 0; }
      // le KRAKEN
      if (hits >= 3 && !tFuite) tFuite = Math.max(t + .8, 0); if (!tFuite && t > 138.2) { hits = 3; tFuite = t; }
      const vKr = t > 111 && t < 150; KR.visible = vKr; if (vKr) { const fu = tFuite ? sm(tFuite, tFuite + 7, t) : 0; kraY = -75 + 37 * sm(112, 117, t) + 34 * sm(117.5, 120.5, t) - 70 * fu; kraX = 1068 + 30 * fu - 36 * sm(122, 126.5, t) * (1 - fu); KR.scale.setScalar(1.6);
        const rec = Math.max(0, 1 - (t - tHit) / 1.6) * (t - tHit > 0 ? 1 : 0); KR.position.set(kraX + rec * 4, kraY + Math.sin(t * .8) * .6, nFZ(1052)); KR.rotation.set(Math.sin(t * 1.7) * .03 + rec * .15, 0, Math.sin(t * .6) * .04 - rec * .2);
        tgt.copy(N).sub(KR.position).divideScalar(1.6); for (let k = 0; k < 8; k++) { const devant = Math.cos(KU.BR[k].a) < .2; A8[k] = devant ? sm(122 + k * .3, 125.5 + k * .3, t) * (1 - Math.max(rec, fu)) * .95 : 0; }
        W.animeKraken(t, A8, tgt, Math.max(rec, fu * .8)); KU.man.scale.set(1 + Math.sin(t * 1.2) * .04, 1.5 + Math.sin(t * 1.2 + 1) * .06, 1.05);
        KU.YE2.forEach(y => { y.oe.getWorldPosition(y.p); y.p.sub(OFF2); y.h.s = 11; y.h.k = sm(119.3, 120.3, t) * (1.1 + .3 * Math.sin(t * 3)) * (1 - fu) + rec * 1.5; }); } else KU.YE2.forEach(y => { y.h.k = 0; });
      // l'éclair : on appuie (ou Nemo le lance s'il le faut, pour que l'histoire avance)
      const qte = t > 125.5 && hits < 3 && !tFuite; btnE.style.display = qte ? "block" : "none"; if (!qte) feuDem = false; else entree();
      const auto = [130.5, 134.2, 137.6][hits]; if (qte && ((feuDem && t - tHit > 2.1) || t > auto)) { feuDem = false; hits++; tHit = t; nSon("eclair"); flash.style.transition = "none"; flash.style.opacity = ".75"; requestAnimationFrame(() => { flash.style.transition = "opacity .5s"; flash.style.opacity = "0"; });
        if (hits === 1) stFilm("Encore !", 1800, "Capitaine Nemo"); else if (hits === 2) stFilm("Une dernière fois !", 2000, "Capitaine Nemo"); }
      const ecl = t - tHit < .55; ECL.forEach((l, i) => { l.material.opacity = ecl ? .6 + .4 * Math.random() : 0; if (!ecl) return; const A = Wv.set(-10 + Math.random() * 22, (Math.random() - .3) * 2.4, (Math.random() - .5) * 3).applyEuler(NA.rotation).add(N).clone();
        const b = KU.BR[(i * 3 + ((t * 20) | 0)) % 8], B = i === 5 ? KR.position.clone() : b.pts[4 + ((Math.random() * 10) | 0)].clone().add(KR.position); eclair(A, B, l); });
      if (ecl) U.vitre.emissiveIntensity = 3; else U.vitre.emissiveIntensity = 1.4;
      if (tFuite && t > tFuite) { const E = W.ENC; E.v = E.v || []; if (!E.lance) { E.lance = true; for (let i = 0; i < E.n; i++) { E.pos.set([KR.position.x + (Math.random() - .5) * 6, KR.position.y + (Math.random() - .5) * 6, KR.position.z + (Math.random() - .5) * 6], i * 3); E.col.set([.08, .02, .1], i * 3); E.v[i] = [(Math.random() - .5) * 8, (Math.random() - .5) * 8, (Math.random() - .5) * 8]; } }
        for (let i = 0; i < E.n; i++) { const v = E.v[i]; E.pos[i * 3] += v[0] * dt; E.pos[i * 3 + 1] += v[1] * dt; E.pos[i * 3 + 2] += v[2] * dt; v[0] *= .97; v[1] *= .97; v[2] *= .97; } E.geo.attributes.position.needsUpdate = true; E.geo.attributes.color.needsUpdate = true; E.m.material.opacity = .85 * (1 - sm(tFuite + 4, tFuite + 9, t)); E.m.material.size = 9 + 14 * sm(tFuite, tFuite + 4, t); }
      // les paroles
      dire(3, t, "Le Nautilus est à vous. Doucement… laissez-le glisser.", 4200);
      dire(14.5, t, "Le jardin des méduses… Approchez-vous : elles s'illuminent sur notre passage.", 5200);
      dire(26, t, "Attrapez les perles de lumière ! La mer en cache partout.", 4200);
      dire(41, t, "Le grand récif ! Regardez toutes ces couleurs…", 4200);
      dire(50, t, "Des raies mantas ! Elles nous accompagnent.", 4000);
      dire(66.5, t, "Nous descendons dans les abysses. J'allume le fanal.", 4200);
      dire(77, t, "Chut… Là, devant. Cette petite lumière…", 3800);
      dire(82.3, t, "Une baudroie ! Surtout, ne vous approchez pas de sa bouche !", 4200);
      dire(91.5, t, "L'Atlantide… La cité engloutie. Personne ne l'a vue depuis dix mille ans.", 5600);
      dire(99, t, "Passez entre les colonnes… les perles d'or nous montrent le chemin.", 4600);
      dire(113, t, "Arrêtez les machines… Il est là.", 3600);
      dire(120.2, t, "Le Kraken !", 2400);
      dire(122.6, t, "Le Nautilus est électrique. Envoyez l'éclair !", 3600);
      if (tFuite) dire(Math.max(tFuite + 1.6, 139), t, "Il s'enfuit dans les abysses ! Paris est sauvé !", 4400);
      dire(147.5, t, nP ? `Bravo, mon ami… ${nP} perle${nP > 1 ? "s" : ""} de lumière ! Remontons vers la lumière.` : "Bravo, mon ami. Remontons vers la lumière.", 5000);
      // les titres
      if (t > 2 && t < 7.5) chap.style.opacity = "1"; else chap.style.opacity = "0"; if (t > 92 && t < 97.5) atl.style.opacity = "1"; else atl.style.opacity = "0";
      if (t > 153) { voile.style.transition = "opacity 2.6s"; voile.style.opacity = "1"; }
      // la caméra : des plans de cinéma aux moments forts, sinon derrière le Nautilus
      let mode = "chase", A2 = null, V2 = null, fov = [56, 66];
      if (t < 6.5) { mode = "p0"; A2 = Wv.set(-26, nFY(-26) - 1.2, nFZ(-26) - 11).clone(); V2 = N.clone(); fov = [48, 58]; }
      else if (t < 10) { mode = "p1"; A2 = N.clone().add(Wv.set(3 - (t - 6.5) * 1.5, 1.8, 12)); V2 = N.clone().add(Wv.set(4, 0, 0)); fov = [50, 60]; }
      else if (t > 80.5 && t < 86.5) { mode = "baud"; A2 = BA.position.clone().add(Wv.set(-7 + (t - 80.5) * 1.2, 2.2, 15)); V2 = BA.position.clone().lerp(N, .35); fov = [48, 58]; }
      else if (t > 90 && t < 96.5) { mode = "atl"; const u = sm(90, 96.5, t); A2 = Wv.set(768 + 14 * u, -5 - 8 * u, nFZ(780) - 4).clone(); V2 = Wv.set(900, -37, nFZ(900)).clone(); fov = [54, 64]; }
      else if (t > 112 && t < 115.5) { mode = "k1"; A2 = Wv.set(982, -32, nFZ(982) + 24).clone(); V2 = Wv.set(1035, -28, nFZ(1035)).clone(); fov = [50, 60]; }
      else if (t >= 115.5 && t < 119.5) { mode = "k2"; A2 = Wv.set(1000 + (t - 115.5) * .8, -31, nFZ(1000) + 12).clone(); V2 = Wv.set(1045, -14, nFZ(1045)).clone(); fov = [52, 62]; }
      else if (t >= 119.5 && t < 123) { mode = "k3"; A2 = KR.position.clone().add(Wv.set(-25 + (t - 119.5) * 1.6, 1.5, 7)); V2 = KR.position.clone().add(Wv.set(-6, 2, 0)); fov = [40, 50]; }
      else if (t >= 123 && t < 126) { mode = "k4"; A2 = N.clone().add(Wv.set(-19, -2, 8)); V2 = KR.position.clone().add(Wv.set(0, 4, 0)); fov = [54, 64]; }
      else if (t >= 126 && t < 146) { mode = "k5"; const fu = tFuite ? sm(tFuite, tFuite + 4, t) : 0; A2 = N.clone().add(Wv.set(-15 + 5 * fu, 6 - 3 * fu, -10 + 18 * fu)); V2 = N.clone().lerp(KR.position, .55).add(Wv.set(0, 3, 0)); fov = [56, 66]; }
      else if (t >= 146) { mode = "mont"; A2 = N.clone().add(Wv.set(10, -15 + (t - 146) * .5, 7)); V2 = N.clone().add(Wv.set(0, 5, 0)); fov = [50, 60]; }
      if (mode === "chase") { A2 = N.clone().addScaledVector(T, -16).add(Wv.set(0, 4.6, -vx * .25)); V2 = N.clone().addScaledVector(T, 14).add(Wv.set(0, .6, 0)); }
      if (mode !== modeP || mode !== "chase") { if (mode !== modeP) { camV.copy(A2); vueV.copy(V2); } else { camV.lerp(A2, 1 - Math.exp(-dt * 6)); vueV.lerp(V2, 1 - Math.exp(-dt * 6)); } } else { camV.lerp(A2, 1 - Math.exp(-dt * 3.5)); vueV.lerp(V2, 1 - Math.exp(-dt * 4)); } modeP = mode;
      const sec = (t - tHit < .5 ? .35 : 0) + (t > 117.5 && t < 121 ? .08 : 0); cam.copy(camV).add(Wv.set((Math.random() - .5) * sec, (Math.random() - .5) * sec, 0)); vue.copy(vueV);
      c.position.copy(cam).add(OFF2); c.lookAt(vue.x + OFF2.x, vue.y + OFF2.y, vue.z + OFF2.z); M.cine.fov = fov; c.getWorldQuaternion(Q);
      W.anime(t, dt, cam, Q, N, { rais: nK(RAIK, t), cau: nK(CAUK, t), neige: .55, bio: nK(BIOK, t), surf: nK(SURK, t) }); } };
}

/* la fin de toute l'aventure (ou quand on la passe) : on range tout, on rend Paris tel qu'il était */
function nautFinTout(L, o, X, p) {
  const SC = M.scene, c = M.camera; try { if (X.W && X.W.G.parent) SC.remove(X.W.G); if (X.NA && X.NA.parent) X.NA.parent.remove(X.NA); if (X.IN && X.IN.parent) SC.remove(X.IN); if (X.G3 && X.G3.parent) SC.remove(X.G3); } catch (e) {}
  SC.fog = X.fog0; SC.onBeforeRender = X.sob0 || function () {}; c.far = X.far0; c.near = X.near0; c.updateProjectionMatrix();
  for (const d of [X.B1, X.B2, X.titre, X.titre2]) if (d) d.remove(); finCine(); if (p) { p.g.visible = true; if (X.p0) p.g.position.copy(X.p0); } placerCamera(true); L.cineNaut = false;
  if (X.voile) { X.voile.style.transition = "opacity 1.4s"; X.voile.style.opacity = "0"; setTimeout(() => X.voile.remove(), 1500); }
  setTimeout(() => stFilm(`🌊 Fin de l'aventure du Nautilus — ✨ ${X.nP || 0} perle${(X.nP || 0) > 1 ? "s" : ""} de lumière sur ${X.nT || 36}`, 6000), 1200); }

/* (10.388) LE RETOUR — sur « Beneath the marble pillars ». 0 s : on remonte dans la lumière ; 14 s : dans le salon, devant la baie, Nemo parle ;
   40 s : la Seine s'allume devant Notre-Dame, le Nautilus revient ; 62 s : la trappe, on descend la passerelle ; 76 s : les adieux — « Ce n'est pas un adieu… c'est un au revoir. Non… plutôt un à bientôt. » ;
   130 s : Nemo redescend, la trappe se ferme, le fanal clignote trois fois ; le Nautilus s'enfonce, sa lueur s'en va le long du fleuve ; 156 s : la caméra monte vers Notre-Dame et le ciel — « À bientôt… » */
function retourNautilus(L, o, X) {
  if (!M) return; const p = M.gens.get(M.moiNum); if (!p) { nautFinTout(L, o, X, null); return; } L.cineNaut = true;
  const PEU = PETIT || MOBILE || GPU_MODESTE, SC = M.scene, c = M.camera, C0 = M.ctx.conteneur || document.body, sm = nSm, W = X.W, NA = X.NA, U = NA.userData, OFF2 = W.G.position.clone(), voile = X.voile;
  const YE = o.YE, YB = o.YB, X0 = -61.6, Z0 = 13.4, YF = YE - .75, XH = X0 + 1.6; X.p0 = new THREE.Vector3(-59.2, YB, 20.3);
  // le salon (pour la remontée), loin de tout ; le capitaine
  const OFF = new THREE.Vector3(20000, 0, 20000), IN = new THREE.Group(); IN.position.copy(OFF); SC.add(IN); X.IN = IN; const SA = salonNautilus(PEU), SU = SA.userData; SU.BARRE.visible = false; IN.add(SA);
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
  const RU = nuage(PEU ? 140 : 300, 3), ruV = []; for (let i = 0; i < RU.n; i++) { ruV.push([Math.random() * 24 - 12, Math.random() < .5 ? -1 : 1, Math.random(), Math.random()]); RU.col.set([.75, .92, 1], i * 3); }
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
  NA.position.set(1084, -24, nFZ(1090)); NA.rotation.set(0, -.1, .35); X.spot.intensity = 0; X.fais.material.opacity = 0; try { M.rendu.compile(SC, c); } catch (e) {}
  const mus = new Audio("sons/nautilus-retour.mp3"); mus.volume = M.volumeGeneral ?? 1; mus.play().catch(() => {}); let t0 = performance.now(); mus.addEventListener("playing", () => { const d = (performance.now() - t0) / 1000 - mus.currentTime; if (d > 0 && d < 3) t0 += d * 1000; }, { once: true });
  voile.style.transition = "opacity 1.8s"; setTimeout(() => { voile.style.opacity = "0"; }, 200);
  const dits = new Set(), dire = (k, t, txt, ms, nom) => { if (t >= k && !dits.has(k)) { dits.add(k); stFilm(txt, ms, nom || "Capitaine Nemo"); } };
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
  M.cine = { gel: true, fov: [50, 60], maj: () => { if (fini) return; const now = performance.now(), tr = (now - t0) / 1000, t = window.__nautForceT3 != null ? window.__nautForceT3 : tr, dt = Math.min(.1, tPrec ? (now - tPrec) / 1000 : .016); tPrec = now; window.__nautT3 = t; tCur = t;
      if (t > FIN || (window.__nautForceT3 == null && tr > FIN + 25) || !M || M.L !== L) { fin(); return; }
      // ---------- A. on remonte dans la lumière
      if (t < 14) { const u = sm(0, 14, t), N = Wv.set(1084 + 16 * u, -26 + 24 * u, nFZ(1090)).clone(); NA.position.copy(N); NA.rotation.set(Math.sin(t * .4) * .03, -.1, .3 - .2 * u); U.anime(t * 2);
        CC.copy(C1).lerp(C2, u); X.fogC.copy(CC); X.FOG.color.copy(CC); X.FOG.far = 110; X.FOG.near = 6; W.ciel.material.color.copy(CC).multiplyScalar(1.7); X.hemi.intensity = 1.8 + u; X.sun.intensity = 2.2 + u;
        const [P, e] = plan(PLA, t), [A, V] = P.f(t, N); c.position.copy(A).add(OFF2); c.lookAt(V.x + OFF2.x, V.y + OFF2.y, V.z + OFF2.z); M.cine.fov = P.fov; c.getWorldQuaternion(Q);
        W.anime(t, dt, A, Q, N, { rais: 1, cau: 0, neige: .5, bio: 0, surf: .4 + .6 * u }); if (t > 13.2) { voile.style.transition = "opacity .7s"; voile.style.background = "#000"; voile.style.opacity = "1"; } return; }
      // ---------- B. le salon : Nemo devant la baie
      if (t < 40) { if (etape < 1) { etape = 1; W.G.visible = false; voile.style.transition = "opacity 1.4s"; voile.style.opacity = "0"; SC.fog = null; }
        const k1 = sm(14, 30, t), k2 = sm(33, 39, t); CC.copy(C1).lerp(C2, k1).lerp(C3, k2); MER.userData.anime(t, dt, { couleur: CC, rais: 1 - k2 * .6, bulles: .6 + k2 * .4, meduses: 1 - sm(26, 34, t), poissons: 1 - sm(30, 36, t) * .7, monte: 2 + 6 * k2, plancton: .6 * (1 - k2) });
        lumB.color.copy(CC).lerp(new THREE.Color(0x80e8ff), .5); NE.userData.poser("debout", now); NE.rotation.y = t > 34 ? Math.PI - 2.2 * sm(34, 35.5, t) : Math.PI; p.g.visible = true; p.g.position.set(OFF.x + 1, OFF.y, OFF.z - 1); p.g.rotation.y = Math.PI; p.g.userData.poser && p.g.userData.poser("debout", now);
        const [P, e] = plan(PLS, t), v = typeof P.v === "function" ? P.v() : Wv.set(OFF.x + P.v[0], OFF.y + P.v[1], OFF.z + P.v[2]).clone(); c.position.set(OFF.x + P.a[0] + (P.b[0] - P.a[0]) * e, OFF.y + P.a[1] + (P.b[1] - P.a[1]) * e, OFF.z + P.a[2] + (P.b[2] - P.a[2]) * e); c.lookAt(v); M.cine.fov = P.fov;
        dire(16, t, "Il est reparti dans les abysses. Il ne reviendra pas de sitôt.", 5000); dire(23, t, "Paris ne saura jamais ce qu'il vous doit… mais moi, je le sais.", 5600); dire(30, t, "Vous avez le cœur d'un vrai marin.", 3800); dire(35.5, t, "Remontons. La Seine nous attend.", 3400);
        if (t > 39.2) { voile.style.transition = "opacity .6s"; voile.style.opacity = "1"; } return; }
      // ---------- C à G. à Notre-Dame
      if (etape < 2) { etape = 2; SC.remove(W.G); SC.remove(IN); SC.fog = X.fog0; SC.onBeforeRender = X.sob0 || function () {}; c.far = X.far0; c.near = X.near0; c.updateProjectionMatrix(); SC.add(G3); SC.add(NA); NA.add(NE);
        NA.position.set(X0, YE - 11, Z0); NA.rotation.set(0, 0, 0); NE.visible = false; NE.position.set(1.6, -1.9, .1); NE.rotation.y = 0; p.g.visible = false; try { M.rendu.compile(SC, c); } catch (e) {} voile.style.transition = "opacity 1.6s"; voile.style.opacity = "0"; }
      const mo = sm(43, 52, t), de = sm(142, 151, t); NA.position.y = YE - 11 + (YF - YE + 11) * mo - 12 * de + (t > 52 && t < 142 ? Math.sin(t * .9) * .03 : 0); NA.position.x = X0 - 3 * (1 - mo); NA.rotation.z = .12 * mo * (1 - sm(50, 55, t)) - .05 * de; U.anime(t); NA.visible = t > 41;
      U.vitre.emissiveIntensity = 1.4 * sm(52, 55, t) * (1 - sm(146, 150, t) * .7); const pul = .8 + .2 * Math.sin(t * 4);
      const vl = sm(40.5, 46, t) * (1 - sm(56, 62, t)) + sm(141, 144, t) * (1 - sm(152, 158, t)); lueur.material.opacity = vl * pul; lueur.scale.set(8 + 18 * vl, 4 + 7 * vl, 1); lueur.position.x = X0 - 60 * sm(149, 158, t); lueur.position.z = Z0 - 4 * sm(149, 158, t);
      ANN.forEach((a, i) => { const ph = (t * .45 + i / 5) % 1; a.scale.setScalar(1 + ph * 10); a.material.opacity = vl * (1 - ph) * .6; a.position.x = lueur.position.x + (i - 2) * 3.5; });
      for (let i = 0; i < BU.n; i++) { const b = buP[i]; b[2] += dt * b[3]; if (b[2] > 1) { b[2] = 0; b[4] = Math.random(); } const on = b[4] < vl * .9; BU.pos[i * 3] = lueur.position.x + b[0]; BU.pos[i * 3 + 1] = on ? YE + .02 + Math.sin(b[2] * Math.PI) * .45 : -999; BU.pos[i * 3 + 2] = lueur.position.z + b[1]; } BU.geo.attributes.position.needsUpdate = true;
      const ru = sm(49, 52, t) * (1 - sm(62, 68, t)); for (let i = 0; i < RU.n; i++) { const r = ruV[i]; r[2] += dt * (1.2 + r[3]); if (r[2] > 1) { r[2] = 0; r[0] = Math.random() * 24 - 12; } const y0 = NA.position.y + 2.2, y = y0 - r[2] * (y0 - YE); RU.pos[i * 3] = X0 + r[0]; RU.pos[i * 3 + 1] = r[3] < ru ? y : -999; RU.pos[i * 3 + 2] = Z0 + r[1] * (2 + r[2] * .5); } RU.geo.attributes.position.needsUpdate = true;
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
      dire(78.5, t, "Nous voici chez vous.", 3400); dire(83, t, "Le Nautilus n'oubliera jamais votre courage.", 5000); dire(91, t, "Les mers sont immenses… et il me reste tant de merveilles à vous montrer.", 5800);
      dire(109.5, t, "Ce n'est pas un adieu…", 4000); dire(115.5, t, "…c'est un au revoir.", 3800); dire(121.5, t, "Non… plutôt un à bientôt.", 5200); dire(127.5, t, "À bientôt, capitaine.", 3600, "Vous");
      if (t > 158 && t < 171) titre.style.opacity = "1", titre.style.letterSpacing = ".16em"; else titre.style.opacity = "0"; if (t > 164.5 && t < 172) titre2.style.opacity = "1"; else titre2.style.opacity = "0";
      if (t > 174.5) { voile.style.transition = "opacity 2s"; voile.style.background = "#000"; voile.style.opacity = "1"; }
      // la caméra
      const [P, e] = plan(PLN, t), v = typeof P.v === "function" ? P.v() : P.v, vv = Array.isArray(v) ? v : [v.x, v.y, v.z]; c.position.set(P.a[0] + (P.b[0] - P.a[0]) * e, P.a[1] + (P.b[1] - P.a[1]) * e, P.a[2] + (P.b[2] - P.a[2]) * e); c.lookAt(vv[0], vv[1], vv[2]); M.cine.fov = P.fov; } };
}

({ sortieNautilus, fondsNautilus, retourNautilus, nautilus3D, fabNemo })
