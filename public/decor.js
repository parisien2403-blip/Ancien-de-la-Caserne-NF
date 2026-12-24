/* (10.419) Le nouveau décor de la caserne et des rues autour : ce qui était peint à plat sur les façades devient du vrai volume —
   encadrements de pierre, appuis, corniches à modillons, balcons de fer forgé, bossages du rez-de-chaussée, vitres qui reflètent le ciel —,
   de nouveaux sols (asphalte, trottoirs, caniveaux, plaques de fonte) et les lumières du soir.
   Chargé par la matrice (eval direct). Tout est regroupé : trois ou quatre dessins par immeuble. N'utilise jamais alea() (les tirages du décor restent les mêmes). */
const DC_h = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
const DC_LEGER = () => PETIT || MOBILE || GPU_MODESTE;   // (téléphone, petite carte : mêmes volumes, moins de moulures)
const DC_FIN = () => !PETIT && !GPU_MODESTE;
const DC_c = {}; const DC_coul = (h) => DC_c[h] || (DC_c[h] = new THREE.Color(h));
let DC_M = null;

/* --- les matières --- */
function DC_ciel(nuit) { const c = toile(512, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h * .5);
    if (nuit) { g.addColorStop(0, "#0a1230"); g.addColorStop(1, "#33446e"); } else { g.addColorStop(0, "#5b8ed0"); g.addColorStop(.55, "#b9c8dc"); g.addColorStop(1, "#ffd9b0"); }
    x.fillStyle = g; x.fillRect(0, 0, w, h * .5);
    if (!nuit) for (let i = 0; i < 16; i++) { x.fillStyle = "rgba(255,244,232,.5)"; x.beginPath(); x.ellipse(DC_h(i) * w, h * (.08 + DC_h(i, 2) * .3), 24 + DC_h(i, 3) * 50, 5 + DC_h(i, 4) * 9, 0, 0, 7); x.fill(); }
    for (let i = 0, X = 0; X < w; i++) { const l = 22 + DC_h(i, 5) * 36, t = h * (.06 + DC_h(i, 6) * .16); x.fillStyle = nuit ? "#131722" : ["#c8b48e", "#b9a27c", "#d6c6a4", "#8d8f98"][i % 4]; x.fillRect(X, h * .5 - t, l, t);
      for (let y = h * .5 - t + 5; y < h * .5 - 5; y += 8) for (let q = X + 4; q < X + l - 4; q += 8) { x.fillStyle = nuit ? (DC_h(q, y) < .3 ? "#ffca7a" : "#0b0e16") : "#5a616c"; x.fillRect(q, y, 3, 5); } X += l; }
    const s = x.createLinearGradient(0, h * .5, 0, h); s.addColorStop(0, nuit ? "#1c1c24" : "#6e6458"); s.addColorStop(1, nuit ? "#08080c" : "#3a3530"); x.fillStyle = s; x.fillRect(0, h * .5, w, h * .5); });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.mapping = THREE.EquirectangularReflectionMapping; t.garder = true; return t; }
function DC_grain() { return toile(256, 256, (x, w, h) => { const d = x.createImageData(w, h), p = d.data; for (let i = 0, k = 0; i < p.length; i += 4, k++) { const n = DC_h(k, 9), v = 238 + n * 17 - (n < .02 ? 22 : 0); p[i] = v; p[i + 1] = v - 1; p[i + 2] = v - 4; p[i + 3] = 255; } x.putImageData(d, 0, 0);
    for (let i = 0; i < 40; i++) { const cx = DC_h(i, 11) * w, cy = DC_h(i, 12) * h, r = 14 + DC_h(i, 13) * 40, g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, i % 2 ? "rgba(90,74,50,.06)" : "rgba(255,255,250,.12)"); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(cx - r, cy - r, 2 * r, 2 * r); } }); }
/* le garde-corps de fer forgé : un motif d'un mètre de haut sur 1 m, qui se répète */
function DC_ferT() { const t = tex(toile(256, 256, (x, w, h) => { x.clearRect(0, 0, w, h); x.strokeStyle = x.fillStyle = "#17181b"; x.lineCap = "round";
    x.fillRect(0, 2, w, 15); x.fillRect(0, 40, w, 8); x.fillRect(0, h - 34, w, 8); x.fillRect(0, h - 12, w, 12);
    for (let k = 0; k < 8; k++) { const X = k * 32 + 16; x.fillRect(X - 3.5, 40, 7, h - 60); x.lineWidth = 6; x.beginPath(); x.arc(X, 28, 8, 0, 7); x.stroke(); }
    for (let k = 0; k < 4; k++) { const cx = k * 64 + 32; x.lineWidth = 6; x.beginPath(); x.ellipse(cx, 128, 13, 27, 0, 0, 7); x.stroke(); for (const q of [-1, 1]) { x.beginPath(); x.arc(cx, 128 + q * 44, 9, 0, 7); x.stroke(); } } })); t.anisotropy = 8; return t; }
function DC_asphalte() { return toile(1024, 1024, (x, w, h) => { const d = x.createImageData(w, h), p = d.data;
    for (let i = 0, k = 0; i < p.length; i += 4, k++) { const n = DC_h(k, 21); let v = 74 + (n - .5) * 34; if (n > .965) v += 46; if (n < .04) v -= 26; p[i] = v; p[i + 1] = v; p[i + 2] = v + 3; p[i + 3] = 255; } x.putImageData(d, 0, 0);
    const rond = (cx, cy, r, c) => { for (const ox of [-w, 0, w]) for (const oy of [-h, 0, h]) { const g = x.createRadialGradient(cx + ox, cy + oy, 0, cx + ox, cy + oy, r); g.addColorStop(0, c); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(cx + ox - r, cy + oy - r, 2 * r, 2 * r); } };
    for (let i = 0; i < 26; i++) rond(DC_h(i, 22) * w, DC_h(i, 23) * h, 60 + DC_h(i, 24) * 190, i % 2 ? "rgba(16,16,20,.16)" : "rgba(190,186,176,.09)");
    x.strokeStyle = "rgba(14,14,16,.6)"; for (let i = 0; i < 6; i++) { let X = DC_h(i, 25) * w, Y = DC_h(i, 26) * h, a = DC_h(i, 27) * 6.3; x.lineWidth = 1.4; x.beginPath(); x.moveTo(X, Y); for (let k = 0; k < 16; k++) { a += (DC_h(i * 31 + k, 28) - .5) * 1.1; X += Math.cos(a) * 13; Y += Math.sin(a) * 13; x.lineTo(X, Y); } x.stroke(); } }); }
/* le trottoir parisien : de grandes dalles de granit clair, posées à joints décalés, chacune son gris (4 m par répétition) */
function DC_trottoir() { return toile(1024, 1024, (x, w, h) => { const R = 8, hr = h / R; x.fillStyle = "#5c5a56"; x.fillRect(0, 0, w, h);
    for (let r = 0; r < R; r++) { const n = 4, l = w / n, dec = (r % 2) * l / 2; for (let k = -1; k <= n; k++) { const id = DC_h(((k + n) % n) + r * 17, 31), v = 138 + id * 34; x.fillStyle = `rgb(${v + 3},${v},${v - 6})`; x.fillRect(k * l + dec + 2, r * hr + 2, l - 4, hr - 4);
        x.fillStyle = "rgba(255,255,255,.16)"; x.fillRect(k * l + dec + 2, r * hr + 2, l - 4, 2.5); x.fillStyle = "rgba(0,0,0,.2)"; x.fillRect(k * l + dec + 2, (r + 1) * hr - 5, l - 4, 3); } }
    const d = x.getImageData(0, 0, w, h), p = d.data; for (let i = 0, k = 0; i < p.length; i += 4, k++) { const n = DC_h(k, 32), v = (n - .5) * 30 - (n < .03 ? 30 : 0); p[i] += v; p[i + 1] += v; p[i + 2] += v; } x.putImageData(d, 0, 0);
    for (let i = 0; i < 22; i++) { const cx = DC_h(i, 33) * w, cy = DC_h(i, 34) * h, r = 20 + DC_h(i, 35) * 90, g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, "rgba(40,34,28,.16)"); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(cx - r, cy - r, 2 * r, 2 * r); } }); }
function DC_zinc() { return toile(256, 256, (x, w, h) => { x.fillStyle = "#c9ced4"; x.fillRect(0, 0, w, h); for (let i = 0; i < 60; i++) { x.fillStyle = i % 2 ? "rgba(90,100,112,.10)" : "rgba(255,255,255,.12)"; x.fillRect(DC_h(i, 41) * w, DC_h(i, 42) * h, 10 + DC_h(i, 43) * 80, 4 + DC_h(i, 44) * 22); }
    for (const y of [0, 128]) { x.fillStyle = "#f2f5f8"; x.fillRect(0, y + 4, w, 6); x.fillStyle = "#5c6570"; x.fillRect(0, y + 10, w, 6); x.fillStyle = "rgba(60,68,78,.35)"; x.fillRect(0, y + 16, w, 10); } }); }
function DC_matieres() { if (DC_M) return DC_M; const jour = DC_ciel(false), nuit = DC_ciel(true), fin = DC_FIN(), gr = tex(DC_grain());
  const plein = new THREE.MeshStandardMaterial({ map: gr, vertexColors: true, roughness: .88 }); if (fin) { plein.bumpMap = gr; plein.bumpScale = .22; }
  const verre = new THREE.MeshStandardMaterial({ color: 0x223040, roughness: .06, metalness: .55, envMap: jour, envMapIntensity: 1.15, transparent: true, opacity: .42, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 });
  const fer = new THREE.MeshStandardMaterial({ map: DC_ferT(), alphaTest: .38, side: THREE.DoubleSide, roughness: .5, metalness: .35 });
  return DC_M = { jour, nuit, plein, verre, fer, asph: DC_asphalte(), trot: DC_trottoir(), zinc: DC_zinc() }; }

/* --- le chantier : on y empile des pièces, il en sort trois maillages (pierre et bois ; vitres ; fer forgé) ---
   repère d'un mur : o (un point du pied), u (la largeur), n (vers l'extérieur) */
function DC_chantier() {
  const LG = DC_LEGER(), S = { plein: { P: [], N: [], U: [], C: [] }, verre: { P: [], N: [], U: [] }, fer: { P: [], N: [], U: [] } };
  const quad0 = (s, a, b, c, d, n, uv, col, k = [1, 1, 1, 1]) => { const T = S[s], v = [a, b, c, d]; for (const i of [0, 1, 2, 0, 2, 3]) { T.P.push(...v[i]); T.N.push(...n); T.U.push(...uv[i]); if (T.C) T.C.push(col.r * k[i], col.g * k[i], col.b * k[i]); } };
  const mur = (o, u, n) => {
    const pt = (x, y, z) => [o[0] + u[0] * x + n[0] * z, o[1] + y, o[2] + u[2] * x + n[2] * z], nu = [u[0], 0, u[2]], nm = [-u[0], 0, -u[2]], nn = [n[0], 0, n[2]], g = .45, droit = u[0] * n[2] - u[2] * n[0] > 0;
    const quad = droit ? quad0 : (s, a, b, c, d, nr, uv, col, k = [1, 1, 1, 1]) => quad0(s, d, c, b, a, nr, [uv[3], uv[2], uv[1], uv[0]], col, [k[3], k[2], k[1], k[0]]);   // (un mur vu dans l'autre sens : on retourne les faces)
    /* une pièce posée contre le mur, de z0 à z1 (sans dos) ; ch : le chanfrein de la face avant */
    const piece = (x0, x1, y0, y1, z0, z1, coul, ch = 0) => { const c = DC_coul(coul), a = x0 + ch, b = x1 - ch, e = y0 + ch, f = y1 - ch;
      quad("plein", pt(a, e, z1), pt(b, e, z1), pt(b, f, z1), pt(a, f, z1), nn, [[a * g, e * g], [b * g, e * g], [b * g, f * g], [a * g, f * g]], c);
      const zz = [[z0 * g, 0], [z1 * g, 0]], q = (p1, p2, p3, p4, nr, l0, l1, k) => quad("plein", p1, p2, p3, p4, nr, [[l0 * g, z0 * g], [l1 * g, z0 * g], [l1 * g, z1 * g], [l0 * g, z1 * g]], c, k);
      const t = ch ? .7 : 0, mix = (v, s) => { const r = [v[0] * s + n[0] * t, v[1] * s, v[2] * s + n[2] * t], m = Math.hypot(...r); return r.map(q2 => q2 / m); };
      q(pt(x1, y0, z0), pt(x1, y1, z0), pt(b, f, z1), pt(b, e, z1), mix(nu, 1), y0, y1, [.72, .72, .95, .95]);
      q(pt(x0, y1, z0), pt(x0, y0, z0), pt(a, e, z1), pt(a, f, z1), mix(nm, 1), y1, y0, [.72, .72, .95, .95]);
      q(pt(x1, y1, z0), pt(x0, y1, z0), pt(a, f, z1), pt(b, f, z1), mix([0, 1, 0], 1), x1, x0, [.95, .95, 1.06, 1.06]);
      q(pt(x0, y0, z0), pt(x1, y0, z0), pt(b, e, z1), pt(a, e, z1), mix([0, -1, 0], 1), x0, x1, [.5, .5, .72, .72]); };
    const vitre = (x0, x1, y0, y1, z) => quad("verre", pt(x0, y0, z), pt(x1, y0, z), pt(x1, y1, z), pt(x0, y1, z), nn, [[0, 0], [1, 0], [1, 1], [0, 1]]);
    /* un garde-corps : la face, et ses deux retours vers le mur */
    const balcon = (x0, x1, y0, h, z, za = 0) => { const L = x1 - x0, r = Math.max(1, Math.round(L)), rz = Math.max(.25, Math.round((z - za) * 4) / 4), F = (a, b, nr, l) => quad("fer", [a[0], a[1], a[2]], [b[0], b[1], b[2]], [b[0], b[1] + h, b[2]], [a[0], a[1] + h, a[2]], nr, [[0, 0], [l, 0], [l, 1], [0, 1]]);
      F(pt(x0, y0, z), pt(x1, y0, z), nn, r); if (z - za > .12) { F(pt(x0, y0, za), pt(x0, y0, z), nm, rz); F(pt(x1, y0, z), pt(x1, y0, za), nu, rz); }
      piece(x0 - .02, x1 + .02, y0 + h - .01, y0 + h + .035, z - .025, z + .03, 0x1c1d20); };
    /* la fenêtre : encadrement de pierre, appui sur ses consoles, menuiserie blanche, vitre (o.co : corniche ; o.cle : clé ; o.fer : garde-corps ; o.trav : la traverse) */
    const fenetre = (cx, y0, w, h, p = {}) => { const x0 = cx - w / 2, x1 = cx + w / 2, y1 = y0 + h, c = p.pierre || 0xf1e8d6, l = p.l || .15, d = p.d || .11, b = p.bois || 0xf6f3ec;
      piece(x0 - l, x0, y0, y1, 0, d, c); piece(x1, x1 + l, y0, y1, 0, d, c); piece(x0 - l, x1 + l, y1, y1 + l, 0, d + .015, c);
      if (LG) p = { ...p, sansBois: true, co: false, cons: false, cle: p.cle && l > .16 };
      if (p.co) { piece(x0 - l - .1, x1 + l + .1, y1 + l + .1, y1 + l + .2, 0, d + .17, c); piece(x0 - l - .05, x1 + l + .05, y1 + l, y1 + l + .1, 0, d + .08, c); for (const s of [x0 - l, x1]) piece(s + .01, s + l - .01, y1 - .16, y1 + l, d, d + .1, c); }
      if (p.cle) piece(cx - .12, cx + .12, y1 - .03, y1 + l + .1, 0, d + .09, c, .02);
      piece(x0 - l - .06, x1 + l + .06, y0 - .11, y0, 0, d + .1, c); if (p.cons) for (const s of [x0 - l + .02, x1 + l - .14]) piece(s, s + .12, y0 - .27, y0 - .11, 0, d + .03, c);
      const e = .055, z = .05; if (!p.sansBois) { piece(x0, x0 + e, y0, y1, 0, z, b); piece(x1 - e, x1, y0, y1, 0, z, b); piece(x0 + e, x1 - e, y1 - e, y1, 0, z, b); piece(x0 + e, x1 - e, y0, y0 + e * 1.4, 0, z, b); piece(cx - .035, cx + .035, y0 + e, y1 - e, 0, z + .012, b);
        for (const t of p.trav || [.7]) piece(x0 + e, x1 - e, y0 + h * t - .022, y0 + h * t + .022, 0, z, b); }
      vitre(x0, x1, y0, y1, .012); if (p.fer) balcon(x0 - .05, x1 + .05, y0 + .02, p.fer, d + .05); };
    /* une corniche : trois moulures en surplomb, et ses modillons */
    const corniche = (x0, x1, y, k = 1, c = 0xefe6d4, pas = .42) => { piece(x0, x1, y - .34 * k, y - .22 * k, 0, .1 * k, c); piece(x0 - .06 * k, x1 + .06 * k, y - .06 * k, y + .06 * k, 0, .44 * k, c); piece(x0 - .1 * k, x1 + .1 * k, y + .06 * k, y + .16 * k, 0, .54 * k, c);
      const nb = Math.max(2, Math.round((x1 - x0) / (LG ? pas * 2 : pas))); for (let i = 0; i < nb; i++) { const X = x0 + (i + .5) * (x1 - x0) / nb; piece(X - .07, X + .07, y - .22 * k, y - .06 * k, 0, .34 * k, c); } };
    return { piece, vitre, balcon, fenetre, corniche, quad, pt };
  };
  const finir = (parent, L, ombre = true) => { const M2 = DC_matieres(), out = [];
    for (const s of ["plein", "verre", "fer"]) { const T = S[s]; if (!T.P.length) continue; const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(T.P, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(T.N, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(T.U, 2)); if (T.C) g.setAttribute("color", new THREE.Float32BufferAttribute(T.C, 3));
      const m = new THREE.Mesh(g, M2[s]); m.castShadow = ombre && s !== "verre"; m.receiveShadow = s !== "verre"; if (s === "verre") m.renderOrder = 1; m.userData.decor = true; parent.add(m); out.push(m); }
    return out; };
  return { mur, finir };
}

/* --- un immeuble haussmannien : appelé pendant sa construction --- */
function DC_haussmann(grp, { largeur, etages, H, rdc, teinte, graine: gn }) {
  const C = DC_chantier(), W = C.mur([-largeur / 2, 0, 0], [1, 0, 0], [0, 0, 1]), n = Math.max(3, Math.round(largeur / 3.4)), pas = largeur / n, c0 = new THREE.Color(teinte).lerp(new THREE.Color(0xfff8ea), .5).getHex(), serre = gn === 61;   // (61 : l'immeuble sous échafaudage, ses balcons moins profonds)
  for (let e = 0; e < etages; e++) { const yh = H - e * 3.1, filant = e === etages - 2 || e === 0, noble = e >= etages - 3;
    for (let c = 0; c < n; c++) W.fenetre(c * pas + pas / 2, yh - 2.75, 1.1, 2.2, { pierre: c0, co: noble, cle: !noble && e > 0, trav: [.42, .82], fer: filant ? 0 : .72 });
    W.piece(0, largeur, yh - 3.1 + .03, yh - 3.1 + .2, 0, .12, c0); W.piece(0, largeur, yh - 3.1 - .05, yh - 3.1 + .03, 0, .07, c0);
    if (filant) { const p = serre ? .3 : .62, yb = yh - 2.84; W.piece(.04, largeur - .04, yb - .16, yb, 0, p, c0); W.balcon(.08, largeur - .08, yb, .92, p - .06);
      for (let c = 0; c <= n * 2; c += DC_LEGER() ? 2 : 1) { const X = Math.min(largeur - .14, Math.max(.14, c * pas / 2)); W.piece(X - .09, X + .09, yb - .52, yb - .16, 0, p * .55, c0); W.piece(X - .08, X + .08, yb - .3, yb - .16, 0, p * .85, c0); } } }
  for (let c = 0; c <= n; c++) { const X = Math.min(largeur - .17, Math.max(.17, c * pas)); W.piece(X - .17, X + .17, 4.3, H - .3, 0, .045, c0); }
  // les chaînes d'angle, en pierres alternées
  for (const s of [0, 1]) for (let y = 4.4, k = 0; y < H - .8; y += .42, k++) { const l = k % 2 ? .34 : .52; W.piece(s ? largeur - l : 0, s ? largeur : l, y, y + .39, 0, .075, c0, .015); }
  W.corniche(-.05, largeur + .05, H + .06, 1.15, c0); W.piece(0, largeur, 4.0, 4.2, 0, .2, c0); W.piece(0, largeur, 4.2, 4.28, 0, .28, c0);
  if (!rdc) for (const [t, X, lw, y0] of DC_rdc.splice(0)) { const a = X / 40, l = lw / 40, h = y0;
    if (t === "epicerie" || t === "cafe") { const c = t === "cafe" ? 0x7a1f24 : 0x1f5a36; W.piece(a - .1, a + .06, 0, h - .05, 0, .16, c); W.piece(a + l - .06, a + l + .1, 0, h - .05, 0, .16, c); W.piece(a - .14, a + l + .14, h - .02, h + .1, 0, .24, c); W.piece(a + .06, a + l - .06, 0, .5, 0, .12, c, .03); W.vitre(a + .06, a + l - .06, .5, h - .7, .03); for (let k = 1; k < 4; k++) W.piece(a + k * l / 4 - .03, a + k * l / 4 + .03, .5, h - .7, 0, .08, c); }
    else { W.piece(a - .22, a - .02, 0, h - .2, 0, .14, c0); W.piece(a + l + .02, a + l + .22, 0, h - .2, 0, .14, c0); W.piece(a - .3, a + l + .3, h + .12, h + .26, 0, .3, c0); W.piece(a + l / 2 - .13, a + l / 2 + .13, h - .06, h + .14, 0, .24, c0, .02); } }
  for (const [a, l, bo, bf] of !rdc ? [] : gn === 63 ? [[4.0, 2.1, 0x24463f, 0x1b3630]] : gn === 62 ? [[3.1, 2.3, 0x2a4a78, 0x1f3a62]] : []) {   // (à côté de la boulangerie : la porte cochère, à la place du grand carré noir)
    W.piece(a - .3, a, 0, 3.4, 0, .16, c0); W.piece(a + l, a + l + .3, 0, 3.4, 0, .16, c0); W.piece(a - .36, a + l + .36, 3.4, 3.62, 0, .3, c0); W.piece(a + l / 2 - .15, a + l / 2 + .15, 3.32, 3.74, 0, .34, c0, .03);
    for (const k of [0, 1]) { const x = a + k * l / 2; W.piece(x + .01, x + l / 2 - .01, 0, 2.6, 0, .06, bo); W.piece(x + .12, x + l / 2 - .12, .2, 1.0, .06, .1, bf, .03); W.piece(x + .12, x + l / 2 - .12, 1.15, 2.45, .06, .1, bf, .03); } W.piece(a, a + l, 2.6, 2.72, 0, .12, bo); W.piece(a, a + l, 2.72, 3.4, 0, .03, 0x2a3038); W.vitre(a, a + l, 2.72, 3.4, .04); for (let k = 1; k < 6; k++) W.piece(a + k * l / 6 - .015, a + k * l / 6 + .015, 2.72, 3.4, .03, .06, 0x15161a); W.piece(a + l / 2 + .08, a + l / 2 + .13, 1.05, 1.3, .1, .17, 0xc9a227); }
  if (gn === 62 && rdc) for (const cx of [1.5, 6.6]) { W.piece(cx - .65, cx + .65, 1.25, 3.35, 0, .008, 0x2c3743); W.fenetre(cx, 1.25, 1.3, 2.1, { pierre: c0, cle: true, trav: [.68] }); for (let k = 0; k < 6; k++) W.piece(cx - .55 + k * .22 - .012, cx - .55 + k * .22 + .012, 1.27, 3.33, .1, .124, 0x15161a); for (const y of [1.6, 3.0]) W.piece(cx - .65, cx + .65, y - .015, y + .015, .095, .13, 0x15161a); }   // (le mur nu, à côté de la boulangerie : ses deux fenêtres à barreaux et sa porte)
  DC_rdc.length = 0; C.finir(grp);
}
const DC_rdc = [];

/* --- la façade de la caserne, rue du Faubourg-Poissonnière --- */
function DC_facadeRue(scene, L) { const FZ = -12, C = DC_chantier(), W = C.mur([0, 0, FZ], [1, 0, 0], [0, 0, 1]), ps = 0xeee5d3, COLS = []; for (let k = -7; k <= 7; k++) COLS.push(k * 3.4);
  // ce qui est déjà posé sur le mur (plaques, panneaux) : les pierres s'arrêtent autour
  const trous = [[-3.55, 3.55, 0, 10.4]], b = new THREE.Box3(); scene.updateMatrixWorld(true);
  scene.traverse(o => { if (!o.isMesh || o.userData.decor || !o.visible || o.isInstancedMesh) return; b.setFromObject(o); if (b.min.z > FZ - .02 && b.max.z < FZ + .5 && b.max.x - b.min.x < 5 && b.min.y < 6 && b.max.y - b.min.y < 5) trous.push([b.min.x - .06, b.max.x + .06, b.min.y - .06, b.max.y + .06]); });
  for (const cx of COLS) if (Math.abs(cx) > 6) { trous.push([cx - 1.0, cx + 1.0, .84, 5.02]); trous.push([cx - .26, cx + .26, 5.0, 5.42]); }
  // les bossages : chaque pierre du rez-de-chaussée, en relief, un peu inégale
  const tons = [0xddd2bd, 0xe6dcc8, 0xd3c7b0, 0xe0d6c4, 0xcfc4ae, 0xe9e0cf]; const HR = .55, LB = 1.3;
  for (let r = 0; r < 11; r++) { const y0 = r * HR, y1 = y0 + HR - .035; for (let X = -28 - (r % 2) * LB / 2; X < 28; X += LB) { let segs = [[Math.max(-28, X), Math.min(28, X + LB - .035)]];
      for (const [a, b2, c, d] of trous) if (c < y1 - .03 && d > y0 + .03) segs = segs.flatMap(([p, q]) => b2 <= p || a >= q ? [[p, q]] : [[p, a], [b2, q]]).filter(([p, q]) => q - p > .1);
      for (const [p, q] of segs) W.piece(p, q, y0, y1, 0, .075 + DC_h(X * 7, r) * .055, tons[Math.floor(DC_h(X * 3, r + 5) * 6)], .035); } }
  for (const s of [-1, 1]) { const a = s < 0 ? -28 : 3.9, e = s < 0 ? -3.9 : 28; W.piece(a, e, 6.02, 6.12, 0, .2, ps); W.piece(a, e, 6.32, 6.42, 0, .4, ps); W.piece(a, s < 0 ? -2.7 : 28, 0, .001, 0, .01, ps); }
  // les hautes fenêtres du rez-de-chaussée et leurs barreaux
  for (const cx of COLS) { if (Math.abs(cx) < 6) continue; W.fenetre(cx, 1.1, 1.5, 3.6, { pierre: ps, l: .2, d: .17, cle: true, cons: true, trav: [.7], bois: 0x4f6b57 });
    for (let k = 0; k < 7; k++) { const X = cx - .66 + k * .22; W.piece(X - .014, X + .014, 1.12, 4.68, .1, .13, 0x141518); } for (const y of [1.55, 2.9, 4.25]) W.piece(cx - .75, cx + .75, y - .025, y + .025, .09, .14, 0x141518); }
  // les cinq étages
  for (let f = 0; f < 5; f++) for (const cx of COLS) { const y0 = 6.35 + f * 3; let bb = y0 + .65, t = y0 + 2.55; if (Math.abs(cx) < 4.2) { if (f === 0) continue; if (f === 1) { bb = 10.95; t = 12.3; } }
    W.fenetre(cx, bb, 1.3, t - bb, { pierre: ps, co: f === 1 || f === 0, cle: f > 1, cons: f < 2, trav: [.7], fer: .42 }); }
  for (const y of [12.42, 18.42]) { W.piece(-28, 28, y, y + .16, 0, .14, ps); W.piece(-28, 28, y - .07, y, 0, .08, ps); }
  for (const s of [0, 1]) for (let y = 6.5, k = 0; y < 21; y += .5, k++) { const l = k % 2 ? .5 : .8; W.piece(s ? 28 - l : -28, s ? 28 : -28 + l, y, y + .46, 0, .1, ps, .025); }
  for (const s of [-1, 1]) for (let y = 6.5, k = 0; y < 10.3; y += .5, k++) { const l = k % 2 ? .4 : .62; W.piece(s < 0 ? -3.9 - l : 3.9, s < 0 ? -3.9 : 3.9 + l, y, y + .46, 0, .13, tons[k % 6], .03); }
  W.corniche(-28.1, 28.1, 21.55, 1.7, 0xefe6d4, .62);
  C.finir(scene, L); }

/* --- la cour d'honneur --- */
function DC_cour(scene, L) { const ps = 0xf3ecdf;
  // toutes les façades dessinées dont on connaît les fenêtres : une vraie fenêtre à chaque place
  for (const [fens, cadres] of L.facadesFen || []) for (const c of cadres) { const C = DC_chantier(), W = C.mur([c.o[0], c.o[1] - c.H / 2, c.o[2]], c.ux, c.n); let n = 0;
    for (const [fu, fv, fw, fh] of fens) { const w = fw * c.W, h = fh * c.H; if (w < .5 || h < .6 || w > 2.4) continue; n++; W.fenetre((fu + fw / 2) * c.W - c.W / 2, (1 - fv - fh) * c.H, w, h, { pierre: ps, l: .14, d: .1, cle: h > 1.4, trav: [.62] }); }
    if (n) C.finir(scene, L, !PETIT); }
  // le bâtiment du fond, à l'horloge
  { const C = DC_chantier(), W = C.mur([0, 0, -18], [1, 0, 0], [0, 0, 1]), pas = 44 / 14; let deja = (L.facadesFen || []).some(([, cs]) => cs.some(c => c.n[2] > .9 && Math.abs(c.o[2] + 18) < .1));
    for (let r = 0; r < 7; r++) for (let k = 0; k < 14; k++) { const cx = -22 + (k + .5) * pas, y = 27 - (34 + r * 112 + 74) / 40; if (!deja) W.fenetre(cx, y, 1.5, 1.85, { pierre: ps, l: .15, d: .1, cle: k % 2 === 0, trav: [.62], fer: k % 2 ? 0 : .5 });
      if (k % 2) { W.balcon(cx - 1.13, cx + 1.13, y - .07, .85, .86); W.piece(cx - .85, cx - .65, y - .5, y - .23, 0, .6, 0xf2efe8); W.piece(cx + .65, cx + .85, y - .5, y - .23, 0, .6, 0xf2efe8); } }
    W.corniche(-22, 22, 26.75, 1.4, 0xf3efe6, .7); W.piece(-22, 22, 6.42, 6.6, 0, .34, 0xe6dcc8); W.piece(-22, 22, 6.24, 6.42, 0, .2, 0xe6dcc8);
    for (const s of [0, 1]) for (let y = 6.7, k = 0; y < 26; y += .5, k++) { const l = k % 2 ? .45 : .75; W.piece(s ? 22 - l : -22, s ? 22 : -22 + l, y, y + .46, 0, .09, 0xe9e0cf, .02); }
    // le socle : la pierre en assises, les encadrements des baies et du passage
    for (const s of [-1, 1]) for (const [d, l] of [[124, 66], [220, 110], [400, 110], [580, 110], [760, 110]]) { const x0 = s * d / 40 - (s < 0 ? l / 40 : 0), x1 = x0 + l / 40; W.piece(x0 - .16, x0, .12, 4.5, 0, .13, ps); W.piece(x1, x1 + .16, .12, 4.5, 0, .13, ps); W.piece(x0 - .22, x1 + .22, 4.5, 4.7, 0, .2, ps); W.piece((x0 + x1) / 2 - .14, (x0 + x1) / 2 + .14, 4.44, 4.84, 0, .25, ps, .02);
      W.vitre(x0 + .06, x1 - .06, 1.05, 4.42, .02); const nb = l > 80 ? 3 : 2; for (let k = 0; k <= nb; k++) { const X = x0 + .05 + k * (x1 - x0 - .1) / nb; W.piece(X - .04, X + .04, .95, 4.5, 0, .07, 0xf6f3ec); } W.piece(x0, x1, 3.4, 3.47, 0, .07, 0xf6f3ec); W.piece(x0, x1, .3, 1.0, 0, .08, 0xf2eee4, .03); }
    for (const s of [-1, 1]) for (let y = 0, k = 0; y < 4.4; y += .55, k++) { const l = k % 2 ? .5 : .32; W.piece(s < 0 ? -2.4 - l : 2.4, s < 0 ? -2.4 : 2.4 + l, y, y + .52, 0, .13, 0xe6dcc8, .025); } W.piece(-2.95, 2.95, 4.4, 4.86, 0, .18, 0xe6dcc8, .03); W.piece(-.24, .24, 4.34, 4.98, 0, .27, 0xf1e8d6, .03);
    C.finir(scene, L);
    // l'horloge : son cadre de bronze, en relief
    const M3 = new THREE.MeshStandardMaterial({ color: 0x5a4a2c, roughness: .35, metalness: .7, envMap: DC_matieres().jour, envMapIntensity: .8 }), an = new THREE.Mesh(new THREE.TorusGeometry(.7, .085, 10, 40), M3); an.position.set(0, 5.65, -17.93); an.castShadow = true; an.userData.decor = true; scene.add(an); (L.plusEnv = L.plusEnv || []).push(M3); }
  // les deux bâtiments de plain-pied : les baies vitrées, les pilastres, les arcs des garages, la corniche
  for (const s of [-1, 1]) { const C = DC_chantier(), fx = s * 12.5, W = C.mur([fx, 0, -2], [0, 0, 1], [-s, 0, 0]), VZ = [-12.4, -7.8, -3.2], pi = 0xe9dfcb, zs = [];
    // (dans ce repère, x = z + 2, de -16 à 10)
    for (let i = 0; i < 11; i++) { const X = (90 + i * 142) / 50 - 16, x = s > 0 ? X : -X; if (VZ.some(v => Math.abs(x - v) < 3) || x > 9.6 || x < -15.6) continue; zs.push(x); const ouverte = s > 0 && i === 8;
      W.piece(x - 1.17, x - 1, .6, 5.5, 0, .14, ps); W.piece(x + 1, x + 1.17, .6, 5.5, 0, .14, ps); W.piece(x - 1.26, x + 1.26, 5.5, 5.72, 0, .2, ps); W.piece(x - .15, x + .15, 5.42, 5.9, 0, .27, ps, .025); W.piece(x - 1.2, x + 1.2, .5, .62, 0, .2, ps);
      if (!ouverte) { for (const d of [-.97, -.34, .34, .97]) W.piece(x + d - .035, x + d + .035, .62, 5.5, .05, .1, 0xf7f4ec); for (const y of [.66, 1.7, 3.0, 4.4, 5.46]) W.piece(x - 1, x + 1, y - .03, y + .03, .05, .095, 0xf7f4ec); W.vitre(x - 1, x + 1, .62, 5.5, .062); } }
    zs.sort((a, b) => a - b); for (let i = 0; i + 1 < zs.length; i++) if (zs[i + 1] - zs[i] < 3.4) { const m = (zs[i] + zs[i + 1]) / 2; W.piece(m - .2, m + .2, .5, 5.95, 0, .1, pi, .02); W.piece(m - .27, m + .27, 5.72, 5.95, 0, .17, pi); W.piece(m - .27, m + .27, .0, .5, 0, .17, pi); }
    for (const v of VZ) { const R0 = 1.9, R1 = 2.28, N = 13; for (let k = 0; k < N; k++) { const a = k / N * Math.PI + .012, b = (k + 1) / N * Math.PI - .012, c = DC_coul([0xe9dfcb, 0xdfd4be, 0xf0e7d6][k % 3]), cle = k === 6, r1 = cle ? R1 + .16 : R1, z = cle ? .24 : .15, q = (r, t, zz) => W.pt(v - Math.cos(t) * r, 2.9 + Math.sin(t) * r, zz), nf = [-s, 0, 0], uv = [[0, 0], [.2, 0], [.2, .2], [0, .2]], am = (a + b) / 2;
        W.quad("plein", q(R0, a, z), q(R0, b, z), q(r1, b, z), q(r1, a, z), nf, uv, c); W.quad("plein", q(r1, a, 0), q(r1, b, 0), q(r1, b, z), q(r1, a, z), [0, Math.sin(am), -Math.cos(am)], uv, c, [.8, .8, 1, 1]); W.quad("plein", q(r1, b, 0), q(r1, a, 0), q(r1, a, z), q(r1, b, z), [0, Math.sin(am), -Math.cos(am)], uv, c, [.8, .8, 1, 1]); }
      for (const sg of [-1, 1]) for (let y = 0, k = 0; y < 2.75; y += .48, k++) { const l = k % 2 ? .26 : .38; W.piece(sg < 0 ? v - 1.9 - l : v + 1.9, sg < 0 ? v - 1.9 : v + 1.9 + l, y, y + .455, 0, .13, [0xe9dfcb, 0xdfd4be][k % 2], .02); } }
    for (const x of [-10.1, -5.5]) { W.piece(x - .05, x + .05, 4.72, 5.0, 0, .06, 0x1a1b1e); W.piece(x - .025, x + .025, 4.9, 4.95, 0, .34, 0x1a1b1e); W.piece(x - .15, x + .15, 4.8, 4.86, .2, .5, 0x1a1b1e); W.piece(x - .1, x + .1, 4.44, 4.8, .25, .45, 0xffe2a8, .01); W.piece(x - .13, x + .13, 4.4, 4.45, .22, .48, 0x1a1b1e); }
    W.corniche(-16, 10, 6.72, 1.1, 0xeee5d3, .5); W.piece(-16, 10, 6.05, 6.17, 0, .12, 0xeee5d3); C.finir(scene, L); }
  // l'autre façade (celle du porche) : cinq étages de brique, fenêtres cerclées de pierre blanche
  { const C = DC_chantier(), W = C.mur([0, 0, 15.5], [-1, 0, 0], [0, 0, -1]); for (let f = 0; f < 5; f++) for (const cx of [-6.4, -3.2, 0, 3.2, 6.4]) W.fenetre(cx, 5.15 + f * 3, 1.45, 1.75, { pierre: ps, l: .22, d: .13, cle: true, cons: true, trav: [.62], fer: .42 });
    for (const cx of [-4.6875, 4.6875]) W.fenetre(cx, .9, 1.7, 2.25, { pierre: ps, l: .18, d: .12, cle: true, trav: [.38] });
    W.corniche(-8.6, 8.6, 19.9, 1.3, 0xf3efe6, .55); W.piece(-8.6, 8.6, 4.6, 4.78, 0, .3, 0xe6dcc8); for (let f = 1; f < 5; f++) W.piece(-8.6, 8.6, 4.72 + f * 3, 4.84 + f * 3, 0, .07, 0xe9e0cf);
    for (const s of [-1, 1]) for (let y = 0, k = 0; y < 4.4; y += .55, k++) { const l = k % 2 ? .5 : .32; W.piece(s < 0 ? -2.4 - l : 2.4, s < 0 ? -2.4 : 2.4 + l, y, y + .52, 0, .12, 0xe6dcc8, .025); } W.piece(-2.95, 2.95, 4.4, 4.6, 0, .2, 0xe6dcc8); C.finir(scene, L); }
}

/* --- les sols, et la matière de ce qui est déjà là --- */
function DC_sols(scene, L) { const M2 = DC_matieres(), T = textures(), fin = DC_FIN(), src = (c) => { const t = tex(c); return t.source; }, sB = src(T.bitume), sP = src(T.paves), sT = src(T.trottoir), sG = src(T.granit), sM = src(T.betonClair), gm = tex(DC_grain(), 2, 2), neufs = new Map();
  const env = (m, k) => { m.envMap = M2.jour; m.envMapIntensity = k; (L.plusEnv = L.plusEnv || []).push(m); };
  const sol = (cle, map, w, d, S, o) => { const k = cle + "|" + (w / S).toFixed(2) + "|" + (d / S).toFixed(2); let m = neufs.get(k); if (!m) { const t = tex(map, w / S, d / S); t.anisotropy = GPU_MODESTE ? 2 : 8; m = new THREE.MeshStandardMaterial({ map: t, ...o }); if (fin) { m.bumpMap = t; m.bumpScale = o.bumpScale || 1; } neufs.set(k, m); } return m; };
  const vus = new Set();
  scene.traverse(o => { if (!o.isMesh || o.userData.decor) return; const ms = [].concat(o.material), gp = o.geometry.parameters || {};
    ms.forEach((m, i) => { if (!m || !m.isMeshStandardMaterial) return; const s = m.map && m.map.source;
      if (s === sB && o.geometry.type === "PlaneGeometry" && gp.width) { const clair = m.color.r > .3; const n = clair ? sol("t", M2.trot, gp.width, gp.height, 4, { color: 0xd2cec6, roughness: .82, bumpScale: 1.2 }) : sol("a", M2.asph, gp.width, gp.height, 6, { color: 0xf0f0f4, roughness: .78, bumpScale: 1.1 }); if (Array.isArray(o.material)) o.material[i] = n; else o.material = n; return; }
      if (vus.has(m)) return; vus.add(m);
      if (s === sP) { m.roughness = .7; if (fin) { m.bumpMap = m.map; m.bumpScale = 2; } }
      else if (s === sM) { m.map = gm; m.color.multiply(DC_coul(0xd6cebf)); m.roughness = .85; }   // (les marches : la pierre, au lieu des rayures)
      else if (s === sT || s === sG) { if (fin) { m.bumpMap = m.map; m.bumpScale = .8; } }
      else if (!m.map && !m.transparent && m.metalness >= .2 && m.color.getHex() >= 0x700000 && m.roughness > .4 && o.geometry.type === "ExtrudeGeometry") { const t = tex(M2.zinc, 1, 1 / 1.2); m.map = t; m.color.setHex(0x8b95a1); if (fin) env(m, .55); }   // (les toits de zinc : leurs feuilles et leurs tasseaux)
      else if (fin && !m.map && m.metalness > .35) env(m, .7); }); }); }
/* la rue : caniveaux, plaques de fonte, bouches d'égout, raccords d'asphalte, traces de roues */
function DC_rue(scene, L) { const P = [], U = [], C = [], quad = (x, z, w, d, u, c, y = .016) => { const [a, b, e, f] = u; for (const [i, j] of [[0, 1], [1, 1], [1, 0], [0, 1], [1, 0], [0, 0]]) { P.push(x + (i - .5) * w, y, z + (j - .5) * d); U.push(a + (e - a) * i, 1 - (b + (f - b) * j)); C.push(c, c, c, 1); } };
  // la planche : plaque ronde (0,0), grille (.5,0), raccord (0,.5), trace (.5,.5)
  const pl = tex(toile(512, 512, (x) => { x.clearRect(0, 0, 512, 512); x.fillStyle = "#3c3d40"; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.strokeStyle = "#77797d"; x.lineWidth = 7; x.beginPath(); x.arc(128, 128, 112, 0, 7); x.stroke(); x.save(); x.beginPath(); x.arc(128, 128, 98, 0, 7); x.clip(); for (let i = -8; i < 24; i++) for (let j = 0; j < 14; j++) { x.fillStyle = (i + j) % 2 ? "#6b6d72" : "#2d2e31"; x.fillRect(i * 18, j * 18, 13, 13); } x.restore();
    x.fillStyle = "#303134"; x.fillRect(262, 60, 244, 136); x.fillStyle = "#0b0b0c"; for (let i = 0; i < 9; i++) x.fillRect(276 + i * 25, 74, 13, 108);
    const r = (X, Y, w, h, c) => { x.fillStyle = c; x.fillRect(X, Y, w, h); }; r(12, 270, 232, 230, "rgba(30,30,33,.42)"); x.strokeStyle = "rgba(8,8,9,.8)"; x.lineWidth = 6; x.strokeRect(12, 270, 232, 230); for (let i = 0; i < 1500; i++) r(16 + DC_h(i, 51) * 224, 274 + DC_h(i, 52) * 222, 2, 2, i % 2 ? "rgba(130,130,134,.4)" : "rgba(0,0,0,.4)");
    const g = x.createLinearGradient(0, 262, 0, 506); g.addColorStop(0, "rgba(14,14,16,0)"); g.addColorStop(.5, "rgba(14,14,16,.42)"); g.addColorStop(1, "rgba(14,14,16,0)"); r(256, 262, 256, 244, g); }));
  const pq = [.0, .0, .5, .5], gr = [.51, .11, .99, .39], ra = [.02, .52, .48, .98], tr = [.55, .52, .95, .98];
  for (const z of [-1.95, -.35, 1.1, 2.3]) quad(15.5, z, 72, .62, tr, 1, .0145);
  for (const [x, z, w, d] of [[-18, -1.1, 3.2, 1.5], [6, 1.3, 5.5, 1.1], [23, -.8, 2.2, 2.4], [38, 1.2, 4, 1.3], [-8, 1.9, 1.6, 1.2]]) quad(x, z, w, d, ra, 1, .0165);
  for (const [x, z] of [[-14, .3], [3.6, -.6], [14, .5], [29, -.2], [44, .4]]) quad(x, z, .78, .78, pq, 1, .018);
  for (const x of [-19, -5, 12, 27, 42]) quad(x, -2.95, .75, .38, gr, 1, .019);
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(U, 2)); g.setAttribute("normal", new THREE.Float32BufferAttribute(P.map((_, i) => i % 3 === 1 ? 1 : 0), 3));
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: pl, transparent: true, depthWrite: false, roughness: .6, metalness: .1, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -2 })); m.receiveShadow = true; m.userData.decor = true; scene.add(m);
  // les bordures : les pierres de granit une à une ; le caniveau pavé à leur pied
  const K = DC_chantier(); for (const s of [-1, 1]) { const W = K.mur([0, 0, s * 3.33], [s < 0 ? -1 : 1, 0, 0].map(v => -v), [0, 0, -s]); for (const [a, b] of [[-90, -36], [-28, 90]]) for (let x = a, k = 0; x < b; x += 1.1, k++) { const x0 = s < 0 ? x : -x - 1.1; W.piece(x0 + .008, x0 + 1.092, 0, .135, 0, .26, [0xb9b5ac, 0xaaa69d, 0xc4c0b6, 0xb2aea6][Math.floor(DC_h(k, s + 60) * 4)], .015); } }
  K.finir(scene, L, false);
}
/* le soir : la lumière des boutiques et des lampadaires étalée sur le sol et sur les murs, les halos ; en tout temps, l'ombre douce au pied des murs */
function DC_lueurs(scene, L, taches, halos, pieds, murs = []) {
  const tl = tex(toile(128, 128, (x) => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.35, "rgba(255,255,255,.45)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128); }));
  if (taches.length) { const P = [], U = [], C = []; for (const [x, z, w, d, c, k] of taches) { const q = DC_coul(c); for (const [i, j] of [[0, 1], [1, 1], [1, 0], [0, 1], [1, 0], [0, 0]]) { P.push(x + (i - .5) * w, .032, z + (j - .5) * d); U.push(i, j); C.push(q.r * k, q.g * k, q.b * k); } }
    for (const [x, y, z, nx, nz, w, h, c, k] of murs) { const q = DC_coul(c); for (const [i, j] of [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]]) { P.push(x + nz * (i - .5) * w, y + (j - .5) * h, z - nx * (i - .5) * w); U.push(i, j); C.push(q.r * k, q.g * k, q.b * k); } }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(U, 2)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 3));
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: tl, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); m.visible = false; m.userData.decor = true; scene.add(m); L.nuitObjets.push(m); }
  for (const [x, y, z, t, c, o] of halos) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tl, color: c, transparent: true, opacity: o, blending: THREE.AdditiveBlending, depthWrite: false })); s.position.set(x, y, z); s.scale.set(t, t, 1); s.visible = false; s.userData.pasNuage = true; s.raycast = () => {}; scene.add(s); L.nuitObjets.push(s); }
  if (pieds.length) { const P = [], C = [], q = (a, b, c, d, k) => { for (const [v, o] of [[a, k], [b, k], [c, 0], [a, k], [c, 0], [d, 0]]) { P.push(...v); C.push(0, 0, 0, o); } };
    for (const [x0, z0, x1, z1, nx, nz, y = .022, l = 1.1] of pieds) q([x0, y, z0], [x1, y, z1], [x1 + nx * l, y, z1 + nz * l], [x0 + nx * l, y, z0 + nz * l], .5);
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 4)); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide })); m.userData.decor = true; scene.add(m); }
}

/* --- les petites voitures des années 90 : une carrosserie lissée d'un seul tenant (sections arrondies, passages de roues), ses vitres, ses joints de portes ; mêmes mesures qu'avant --- */
let DC_autoT = null, DC_autoG = {}, DC_autos = [];
function DC_autoToile() { return DC_autoT || (DC_autoT = tex(toile(1024, 768, (x) => { const X = v => (v + 1.95) / 3.9 * 1024, Y = v => 384 - v / 1.5 * 384, Z = v => 576 + v / 1.8 * 384; x.fillStyle = "#ffffff"; x.fillRect(0, 0, 1024, 768);
    const poly = (pts, c, l = 0, cl) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? "lineTo" : "moveTo"](a, b)); x.closePath(); x.fillStyle = c; x.fill(); if (l) { x.lineWidth = l; x.lineJoin = "round"; x.strokeStyle = cl; x.stroke(); } };
    const g = x.createLinearGradient(0, Y(1.35), 0, Y(.92)); g.addColorStop(0, "#1b2126"); g.addColorStop(1, "#0c0f12");
    // les vitres de côté : l'avant, l'arrière
    poly([[X(.66), Y(.955)], [X(.2), Y(1.27)], [X(-.52), Y(1.3)], [X(-.52), Y(.955)]], g, 9, "#070707"); poly([[X(-.62), Y(.955)], [X(-.62), Y(1.3)], [X(-1.2), Y(1.27)], [X(-1.44), Y(.985)]], g, 9, "#070707");
    // les joints : portes, capot, hayon, la trappe ; le jonc ; le bas de caisse
    x.strokeStyle = "rgba(0,0,0,.75)"; x.lineWidth = 3; x.beginPath(); x.moveTo(X(.76), Y(.93)); x.lineTo(X(.74), Y(.34)); x.lineTo(X(-.56), Y(.34)); x.lineTo(X(-.58), Y(.95)); x.stroke(); x.beginPath(); x.moveTo(X(.82), Y(.88)); x.lineTo(X(1.7), Y(.72)); x.stroke();
    x.fillStyle = "#151515"; x.fillRect(X(-1.75), Y(.6), X(1.72) - X(-1.75), 15); x.fillRect(X(-.5), Y(.86), 38, 11); x.fillStyle = "#1c1c1c"; x.fillRect(0, Y(.29), 1024, 40);
    x.fillStyle = "rgba(0,0,0,.10)"; x.fillRect(0, Y(.45), 1024, 60);
    // vu de dessus : le pare-brise, la lunette, le bord du capot, les gicleurs
    const g2 = x.createLinearGradient(X(.1), 0, X(.86), 0); g2.addColorStop(0, "#1c2329"); g2.addColorStop(1, "#0a0d10"); poly([[X(.8), Z(-.62)], [X(.8), Z(.62)], [X(.2), Z(.52)], [X(.2), Z(-.52)]], g2, 9, "#060606"); poly([[X(-1.32), Z(-.5)], [X(-1.32), Z(.5)], [X(-1.7), Z(.56)], [X(-1.7), Z(-.56)]], "#0f1317", 9, "#060606");
    x.strokeStyle = "rgba(0,0,0,.6)"; x.lineWidth = 3; x.beginPath(); x.moveTo(X(.92), Z(-.66)); x.lineTo(X(1.7), Z(-.56)); x.lineTo(X(1.7), Z(.56)); x.lineTo(X(.92), Z(.66)); x.closePath(); x.stroke();
    x.strokeStyle = "#0a0a0a"; x.lineWidth = 5; for (const s of [-.1, .42]) { x.beginPath(); x.moveTo(X(.8), Z(s)); x.lineTo(X(.62), Z(s - .4)); x.stroke(); } }))); }
function DC_autoGeo(clio) { const cle = clio ? "c" : "p"; if (DC_autoG[cle]) return DC_autoG[cle]; const N = 46, k = clio ? 1 : .96, prof = [[-1.84, .5], [-1.82, .8], [-1.76, .96], [-1.62, 1.2], [-1.46, 1.33], [-1.1, 1.39], [-.5, 1.41], [0, 1.38], [.16, 1.32], [.45, 1.15], [.8, .935], [1.15, .87], [1.5, .79], [1.72, .7], [1.83, .58], [1.86, .46]];
  const lisse = (x) => { let i = 0; while (i < prof.length - 2 && x > prof[i + 1][0]) i++; const p0 = prof[Math.max(0, i - 1)], p1 = prof[i], p2 = prof[i + 1], p3 = prof[Math.min(prof.length - 1, i + 2)], h = p2[0] - p1[0], t = Math.max(0, Math.min(1, (x - p1[0]) / h)), m1 = (p2[1] - p0[1]) / (p2[0] - p0[0]) * h, m2 = (p3[1] - p1[1]) / (p3[0] - p1[0]) * h, t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * p1[1] + (t3 - 2 * t2 + t) * m1 + (-2 * t3 + 3 * t2) * p2[1] + (t3 - t2) * m2; };
  const roues = [1.2, -1.22], xs = []; for (let i = 0; i <= N; i++) { const t = i / N * 2 - 1; xs.push(Math.sin(t * Math.PI / 2 * .8) / Math.sin(Math.PI / 2 * .8) * 1.85 * .55 + t * 1.85 * .45); }
  const NC = 9, NT = 6, pts = [], uv = [], P = [], U = [], I = [];
  for (const x of xs) { const yT = lisse(x), bout = Math.max(0, Math.abs(x) - 1.42) / .43, w = .81 - bout * bout * .15; let yB = .24; for (const r of roues) { const d = Math.abs(x - r); if (d < .345) yB = Math.max(yB, .29 + Math.sqrt(.345 * .345 - d * d)); } yB = Math.min(yB, yT - .12);
    const zc = (y) => y < .93 ? w - .055 * Math.pow(Math.abs(y - .56) / .37, 2.2) : w - .055 - (y - .93) * .44, r = Math.min(.1, (yT - yB) * .35), S = [];
    for (let j = 0; j < NC; j++) { const y = yB + (yT - r - yB) * j / (NC - 1); S.push([y, zc(y), 0]); } const zr = zc(yT - r);
    for (let j = 1; j <= 3; j++) { const a = j / 3 * Math.PI / 2; S.push([yT - r + Math.sin(a) * r - (j === 3 ? .0 : 0), zr - (1 - Math.cos(a)) * r * 1.3, j > 1 ? 1 : 0]); } const ze = zr - r * 1.3; for (let j = 1; j <= NT - 3; j++) S.push([yT + .018 * Math.sin(j / (NT - 3) * Math.PI / 2), ze * (1 - j / (NT - 3)), 1]);
    pts.push(S); }
  const M3 = pts[0].length, tot = M3 * 2 - 1, id = (i, j) => i * tot + j;
  for (let i = 0; i < pts.length; i++) for (let j = 0; j < tot; j++) { const q = pts[i][j < M3 ? j : tot - 1 - j], s = j < M3 ? 1 : -1; P.push(xs[i] * k, q[0], q[1] * s); }
  const base = P.length / 3; for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < tot - 1; j++) I.push(id(i, j), id(i + 1, j), id(i + 1, j + 1), id(i, j), id(i + 1, j + 1), id(i, j + 1));
  for (const [i, sens] of [[0, 1], [pts.length - 1, -1]]) { const c = P.length / 3; P.push(xs[i] * k, .42, 0); for (let j = 0; j < tot; j++) { const a = id(i, j), b = id(i, (j + 1) % tot); I.push(...(sens > 0 ? [c, a, b] : [c, b, a])); } }
  const g0 = new THREE.BufferGeometry(); g0.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g0.setIndex(I); g0.computeVertexNormals(); const nn = g0.attributes.normal;
  const PP = [], NN = [], UU = []; for (let q = 0; q < I.length; q += 3) { const t = [I[q], I[q + 1], I[q + 2]], ny = t.reduce((a, i) => a + Math.abs(nn.getY(i)), 0), nz = t.reduce((a, i) => a + Math.abs(nn.getZ(i)), 0), haut = ny > nz * 1.0 && q < I.length - tot * 6;
    for (const i of t) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2]; PP.push(x, y, z); NN.push(nn.getX(i), nn.getY(i), nn.getZ(i)); if (q >= I.length - tot * 6) UU.push(.98, 1 - 200 / 768); else UU.push((x / k + 1.95) / 3.9, haut ? 1 - (576 + z / 1.8 * 384) / 768 : 1 - (384 - y / 1.5 * 384) / 768); } }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(PP, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(NN, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(UU, 2)); return DC_autoG[cle] = g; }
function DC_citadine(scene, modele, couleur, x, z, rot) { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; scene.add(g); const clio = modele === "clio", L = clio ? 3.71 : 3.56, k = clio ? 1 : .96, W = 1.62, e = DC_matieres().jour;
  const S = (o) => new THREE.MeshStandardMaterial(o), peint = S({ color: couleur, map: DC_autoToile(), roughness: .2, metalness: .22, envMap: e, envMapIntensity: .95 }), noir = S({ color: 0x141517, roughness: .75 }), gris = S({ color: 0x3e4246, roughness: .6 }), chrome = S({ color: 0xd4d8dc, roughness: .22, metalness: .85, envMap: e, envMapIntensity: 1 }), phare = S({ color: 0xf2f6f8, roughness: .08, metalness: .3, emissive: 0x2a2a28, envMap: e, envMapIntensity: 1 }), feu = S({ color: 0xa31218, roughness: .15, emissive: 0x2a0204, envMap: e, envMapIntensity: .6 }), orange = S({ color: 0xff9a2a, roughness: .2, emissive: 0x3a1800 }), plaque = S({ color: 0xf2f2ee, roughness: .5 });
  DC_autos.push(peint, chrome, phare, feu);
  const add = (geo, m, px, py, pz) => { const o = new THREE.Mesh(geo, m); o.position.set(px, py, pz); o.castShadow = true; o.receiveShadow = true; g.add(o); return o; }, B = (a, b, c) => new THREE.BoxGeometry(a, b, c);
  add(DC_autoGeo(clio).clone(), peint, 0, 0, 0); add(B(2.9 * k, .5, 1.28), noir, 0, .5, 0);
  // les boucliers arrondis, les plaques, la calandre, les phares et les feux
  const bouc = (sx) => { const sh = new THREE.Shape(), l = W / 2 + .015, p = .2; sh.moveTo(-l, 0); sh.quadraticCurveTo(-l, p, -l + .24, p); sh.lineTo(l - .24, p); sh.quadraticCurveTo(l, p, l, 0); sh.lineTo(-l, 0); const o = add(new THREE.ExtrudeGeometry(sh, { depth: .2, bevelEnabled: true, bevelSize: .02, bevelThickness: .03, bevelSegments: 2, curveSegments: 8 }), gris, sx * (L / 2 - .17), .27, 0); o.rotation.set(-Math.PI / 2, 0, -sx * Math.PI / 2); };
  bouc(1); bouc(-1); for (const sx of [1, -1]) add(B(.02, .11, .5), plaque, sx * (L / 2 + .058), .39, 0); add(B(.05, .07, .62), noir, 1.795 * k, .64, 0); add(B(.055, .015, .62), chrome, 1.797 * k, .64, 0);
  for (const s of [-1, 1]) { const p = add(new THREE.SphereGeometry(.2, 14, 10), phare, 1.72 * k, .655, s * .5); p.scale.set(.62, .4, 1); const c = add(new THREE.SphereGeometry(.1, 10, 8), orange, 1.68 * k, .655, s * .69); c.scale.set(.8, .75, .6); const f = add(new THREE.SphereGeometry(.17, 12, 10), feu, -1.765 * k, .79, s * .585); f.scale.set(.32, .82, .56);
    const rt = add(new THREE.SphereGeometry(.1, 10, 8), noir, .62 * k, .99, s * .82); rt.scale.set(.7, .7, 1.1); }
  // les roues : le pneu rond, la jante, les boulons
  for (const sx of [1.2 * k, -1.22 * k]) for (const s of [-1, 1]) { const p = add(new THREE.CylinderGeometry(.29, .29, .17, 24), noir, sx, .29, s * .7); p.rotation.x = Math.PI / 2; const j = add(new THREE.CylinderGeometry(.19, .2, .015, 20), chrome, sx, .29, s * .79); j.rotation.x = s * Math.PI / 2; const c = add(new THREE.SphereGeometry(.055, 8, 6), gris, sx, .29, s * .797); c.scale.z = .3;
    for (let q = 0; q < 6; q++) { const a = q / 6 * Math.PI * 2, t = add(new THREE.CircleGeometry(.03, 8), noir, sx + Math.cos(a) * .125, .29 + Math.sin(a) * .125, s * .8); if (s < 0) t.rotation.y = Math.PI; } }
  add(new THREE.CylinderGeometry(.004, .004, .55, 4), noir, .1, 1.62, -.5).rotation.z = .6;
  return fusionnerParMatiere(g); }

/* le soir : derrière les fenêtres allumées, des rideaux, une lampe, la pièce qu'on devine (au lieu d'un aplat jaune) */
function DC_fenetresAllumees(L) { const T = [0, 1, 2].map(k => tex(toile(128, 192, (x, w, h) => { const g = x.createRadialGradient(w * (.3 + k * .2), h * .38, 6, w * .5, h * .5, h * .75); g.addColorStop(0, "#fff6dc"); g.addColorStop(.35, "#ffdc9a"); g.addColorStop(1, "#a8662a"); x.fillStyle = g; x.fillRect(0, 0, w, h);
    if (k === 1) { x.fillStyle = "rgba(90,50,24,.55)"; x.fillRect(w * .62, h * .3, w * .3, h * .7); x.fillStyle = "rgba(60,30,14,.5)"; for (let i = 0; i < 4; i++) x.fillRect(w * .64, h * (.36 + i * .15), w * .26, 5); }
    if (k === 2) { x.fillStyle = "#5a3418"; x.fillRect(w * .48, h * .2, 3, h * .1); x.fillStyle = "#fffaf0"; x.beginPath(); x.moveTo(w * .4, h * .36); x.lineTo(w * .58, h * .36); x.lineTo(w * .53, h * .29); x.lineTo(w * .45, h * .29); x.fill(); }
    for (const s of [0, 1]) for (let i = 0; i < 6; i++) { const X = s ? w - (i + 1) * 6 : i * 6; x.fillStyle = i % 2 ? "rgba(255,240,214,.8)" : "rgba(214,172,120,.8)"; x.fillRect(X, 0, 6, h); } x.fillStyle = "rgba(70,36,14,.35)"; x.fillRect(0, h * .9, w, h * .1); }))), C = new Map(); let n = 0;
  for (const o of L.nuitObjets) { const m = o.material, p = o.geometry && o.geometry.parameters; if (!o.isMesh || !m || !m.isMeshBasicMaterial || m.map || !m.transparent || m.blending !== THREE.NormalBlending || o.geometry.type !== "PlaneGeometry" || p.width > 1.6 || p.height > 2 || m.color.r < .8 || m.color.b > .75) continue;
    const k = n++ % 3, cle = k; let q = C.get(cle); if (!q) { q = new THREE.MeshBasicMaterial({ map: T[k], transparent: true, opacity: .96 }); C.set(cle, q); } o.material = q; } }

const DC_jour = (hemi, soleil) => { hemi.color.setHex(0xd3def6); hemi.groundColor.setHex(0x8f7d70); hemi.intensity = 1.0; soleil.color.setHex(0xffd3a2); soleil.intensity = 3.0; };
/* tout poser, une fois le lieu construit */
function DC_finir(scene, L, base) { const t0 = performance.now(); L.nuitObjets = L.nuitObjets || []; DC_fenetresAllumees(L); (L.plusEnv = L.plusEnv || []).push(...DC_autos.splice(0));
  if (base === "rue") { DC_facadeRue(scene, L); DC_sols(scene, L); DC_rue(scene, L);
    const cand = [[-10, -2.6], [17, -2.6], [-19, 2.6], [28, 2.6]];
    DC_lueurs(scene, L, [...cand.map(([x, z]) => [x, z, 12, 7, 0xffb45a, .2]), [.4, 4.9, 10, 4.4, 0xffa850, .4], [8.1, 4.9, 6, 4.2, 0xffc890, .3], [19.2, 4.9, 11, 4.4, 0x5a8cff, .34], [-15, 5, 7, 4, 0xffd8a0, .16], [0, -10.5, 6, 6, 0xffbe70, .35]],
      cand.map(([x, z]) => [x, 6.5, z, 3.4, 0xffb95e, .5]), [[-28, -12, -2.6, -12, 0, 1], [2.6, -12, 16, -12, 0, 1], [-28, 6.8, 40, 6.8, 0, -1], [16, -7.5, 34, -7.5, 0, 1]]); }
  if (base === "grande") { DC_cour(scene, L); DC_sols(scene, L);
    DC_lueurs(scene, L, [...[-1, 1].flatMap(s => [-12.1, -7.5].map(z => [s * 10.6, z, 7, 6, 0xffb45e, .42])), [-9.4, 2.5, 7, 13, 0xffd9a0, .3], [0, -16.6, 11, 6, 0xffc070, .3], [0, 13.4, 9, 6, 0xffc070, .26]], [[-2.9, 3.5, -17.3, 1.9, 0xffc880, .45], [2.9, 3.5, -17.3, 1.9, 0xffc880, .45], ...[-1, 1].flatMap(s => [-12.1, -7.5].map(z => [s * 11.95, 4.6, z, 2.2, 0xffbe6a, .7]))],
      [[-22, -18, -2.4, -18, 0, 1, .135], [2.4, -18, 22, -18, 0, 1, .135]], [...[-1, 1].flatMap(s => [-12.1, -7.5].map(z => [s * 12.3, 4.4, z, -s, 0, 5, 5, 0xffb45e, .5])), [-2.9, 3.6, -17.8, 0, 1, 5, 5, 0xffb866, .35], [2.9, 3.6, -17.8, 0, 1, 5, 5, 0xffb866, .35]]); }
  L.plusNuit = (n, hemi, soleil, clair) => { const M2 = DC_matieres(), e = n ? M2.nuit : M2.jour; M2.verre.envMap = e; M2.verre.envMapIntensity = n ? 1.3 : 1.15; for (const m of L.plusEnv || []) m.envMap = e;
    if (L.hiverCiel || L.cielPerso) return;   // (l'hiver garde sa lumière)
    if (!n) DC_jour(hemi, soleil);   // (le même soir doré, mais les ombres prennent le bleu du ciel : la pierre redevient blanche, la brique rouge)
    else { hemi.color.setHex(0x8492c4); hemi.intensity = .62; soleil.intensity = 1.2; clair.intensity = .3; } };
  trace("decor " + base + " " + Math.round(performance.now() - t0) + " ms");
}

/* ================= Le moteur de matières, pour tous les lieux ================= */
function DC_salon() { const c = toile(512, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#8a7a64"); g.addColorStop(.5, "#6a5844"); g.addColorStop(1, "#2e241c"); x.fillStyle = g; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 7; i++) { const X = i * 74 + 10, k = x.createRadialGradient(X + 20, 46, 2, X + 20, 46, 44); k.addColorStop(0, "#fff4da"); k.addColorStop(.3, "rgba(255,224,170,.75)"); k.addColorStop(1, "rgba(255,210,150,0)"); x.fillStyle = k; x.fillRect(X - 30, 0, 100, 96); }
    for (const X of [60, 230, 400]) { x.fillStyle = "#c4d2de"; x.fillRect(X, 78, 44, 56); x.fillStyle = "#4a3a2c"; x.fillRect(X + 20, 78, 4, 56); x.fillRect(X, 102, 44, 3); } });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.mapping = THREE.EquirectangularReflectionMapping; t.garder = true; return t; }
let DC_feuT = null, DC_feuM = null;
function DC_feuillage() { if (DC_feuM) return DC_feuM; DC_feuT = tex(toile(256, 256, (x) => { x.clearRect(0, 0, 256, 256); for (let i = 0; i < 46; i++) { const a = DC_h(i, 71) * 6.28, r = Math.sqrt(DC_h(i, 72)) * 92, X = 128 + Math.cos(a) * r, Y = 128 + Math.sin(a) * r, l = 17 + DC_h(i, 73) * 13, v = 150 + DC_h(i, 74) * 105; x.save(); x.translate(X, Y); x.rotate(DC_h(i, 75) * 6.28); x.fillStyle = `rgb(${v * .93},${v},${v * .8})`; x.beginPath(); x.moveTo(-l, 0); x.quadraticCurveTo(0, -l * .62, l, 0); x.quadraticCurveTo(0, l * .62, -l, 0); x.fill(); x.strokeStyle = "rgba(20,40,10,.4)"; x.lineWidth = 2; x.beginPath(); x.moveTo(-l, 0); x.lineTo(l, 0); x.stroke(); x.restore(); } }));
  return DC_feuM = new THREE.MeshStandardMaterial({ map: DC_feuT, alphaTest: .45, side: THREE.DoubleSide, vertexColors: true, roughness: .8 }); }
/* les buissons, les arbres : autour de chaque boule verte (seule ou en série), des dizaines de feuilles ; elles suivent le groupe de leur boule (cachées l'hiver avec elle) */
function DC_verdure(scene, L) { const B = [], sc = new THREE.Vector3(), I4 = new THREE.Matrix4(), cI = new THREE.Color(); scene.updateMatrixWorld(true);
  const vert = c => c.g > c.r * 1.12 && c.g > c.b * 1.2;
  scene.traverse(o => { if (!o.isMesh || o.userData.feuilles || o.userData.decor || o.userData.perso || !o.geometry || !/^(Icosahedron|Dodecahedron|Sphere)Geometry$/.test(o.geometry.type) || o.geometry.parameters.thetaLength < 1.4) return; const m = o.material, c = m && m.color; if (!c || !m.isMeshStandardMaterial || m.map && !o.isInstancedMesh || m.transparent || m.metalness > .3 || m.roughness < .6) return;
    for (let q = o; q && q !== scene; q = q.parent) if (q.userData.perso || q.userData.anime || (!o.isInstancedMesh && !q.visible)) return; const r0 = o.geometry.parameters.radius || 1;
    if (o.isInstancedMesh) { for (let i = 0; i < o.count; i++) { cI.copy(c); if (o.instanceColor) { o.getColorAt(i, cI); cI.multiply(c); } if (!vert(cI)) continue; o.getMatrixAt(i, I4); sc.setFromMatrixScale(I4); const R = r0 * (sc.x + sc.y + sc.z) / 3; if (R > .2 && R < 7) B.push([o, o, R, cI.clone(), I4.clone(), r0]); } return; }
    if (!vert(c)) return; o.updateMatrix(); sc.setFromMatrixScale(o.matrixWorld); const R = r0 * (sc.x + sc.y + sc.z) / 3; if (R < (PETIT ? .2 : .12) || R > 7 || (/^S/.test(o.geometry.type) && o.parent !== scene && R < .2)) return; B.push([o, o.parent, R, c, o.matrix.clone(), r0]); });
  for (const [x, y, z, r, c] of scene.userData.boulesV || []) B.push([{ userData: { feuilles: true }, geometry: { type: "-" }, parent: scene }, scene, r, new THREE.Color(c), new THREE.Matrix4().makeTranslation(x, y, z).scale(new THREE.Vector3(r, r * .86, r)), 1]); scene.userData.boulesV = null;
  if (!B.length) return 0; const lot = new Map(), dens = PETIT ? .35 : DC_LEGER() ? .6 : 1, NB = R => 34 + 62 * Math.min(R, 2.8), budget = Math.min(1, (PETIT ? 6000 : DC_LEGER() ? 20000 : 34000) / B.reduce((a, q) => a + NB(q[2]), 0)), v = new THREE.Vector3(), nn = new THREE.Vector3(), u = new THREE.Vector3(), w = new THREE.Vector3();
  B.forEach(([o, par, R, c, mx, r0], bi) => { v.setFromMatrixPosition(mx); const racine = par === scene, cle = par.uuid + (racine || par === o ? Math.round(v.x / 40) + "," + Math.round(v.z / 40) : ""), T = lot.get(cle) || lot.set(cle, { par, P: [], N: [], U: [], C: [] }).get(cle), n = Math.max(10, Math.round(NB(R) * dens * budget)), ech = R / Math.max(1e-4, r0 * (sc.setFromMatrixScale(mx), (sc.x + sc.y + sc.z) / 3)), t = Math.max(.07, Math.min(.72, R * .44)) * Math.min(2.3, Math.sqrt(1 / (budget * dens))) / ech;
    for (let i = 0; i < n; i++) { const y = 1 - 2 * (i + .5) / n, a = i * 2.39996 + bi, q = Math.sqrt(1 - y * y), k = r0 * (.88 + DC_h(i, bi) * .2); nn.set(Math.cos(a) * q, y, Math.sin(a) * q); const N = [nn.x, nn.y, nn.z], ct = new THREE.Vector3(nn.x * k, nn.y * k, nn.z * k).applyMatrix4(mx);
      u.set(DC_h(i, 81) - .5, DC_h(i, 82) - .5, DC_h(i, 83) - .5).cross(nn).normalize(); w.crossVectors(nn, u).addScaledVector(nn, (DC_h(i, 84) - .3) * .9).normalize(); const l = t * (.7 + DC_h(i, 85) * .6), jour = .5 + .6 * (y * .5 + .5) + (DC_h(i, 86) - .5) * .35;
      for (const [p, z] of [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]]) { T.P.push(ct.x + (u.x * p + w.x * z) * l, ct.y + (u.y * p + w.y * z) * l, ct.z + (u.z * p + w.z * z) * l); T.N.push(N[0], N[1] * .8 + .25, N[2]); T.U.push(p * .5 + .5, z * .5 + .5); T.C.push(c.r * jour * 2, c.g * jour * 1.8, c.b * jour * 1.4); } }
    if (!o.userData.feuilles) { o.userData.feuilles = true; o.material = DC_sombre(o.material); } });
  for (const T of lot.values()) { const g = new THREE.BufferGeometry(); for (const [k, a, n] of [["position", T.P, 3], ["normal", T.N, 3], ["uv", T.U, 2], ["color", T.C, 3]]) g.setAttribute(k, new THREE.Float32BufferAttribute(a, n)); const m = new THREE.Mesh(g, DC_feuillage()); m.castShadow = !DC_LEGER(); m.receiveShadow = true; m.userData.decor = m.userData.feuillage = true; m.raycast = () => {}; T.par.add(m); }
  if (window.DC_VU) for (const [o, , R, c] of B) window.DC_VU.push([o.geometry.type[0] + (o.isInstancedMesh ? "i" : ""), c.getHexString(), R.toFixed(2), o.parent === scene ? "scene" : "groupe"].join(" "));   /* (essais) */
  return B.length; }
/* la matière des surfaces nues (enduit, bois peint, pierre unie) : un grain et de légères irrégularités, calculés par la carte graphique — aucune image à charger */
const DC_GRAIN_GLSL = `varying vec3 vDC; float dcH(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float dcN(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(dcH(i),dcH(i+vec3(1,0,0)),f.x),mix(dcH(i+vec3(0,1,0)),dcH(i+vec3(1,1,0)),f.x),f.y),mix(mix(dcH(i+vec3(0,0,1)),dcH(i+vec3(1,0,1)),f.x),mix(dcH(i+vec3(0,1,1)),dcH(i+vec3(1,1,1)),f.x),f.y),f.z); }\n`;
function DC_enduit(m, vieux) { if (!vieux) m.defines = { ...m.defines, DC_DOUX: 1 }; else m.defines = { ...m.defines, DC_VIEUX: 1 }; if (m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile) return false;
  m.onBeforeCompile = (sh) => { sh.vertexShader = "varying vec3 vDC;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\n vDC = position;\n#ifdef USE_INSTANCING\n vDC = (instanceMatrix * vec4(position, 1.)).xyz;\n#endif");
    sh.fragmentShader = DC_GRAIN_GLSL + sh.fragmentShader.replace("#include <color_fragment>", "#include <color_fragment>\n float dcD = length(vViewPosition), dcP = smoothstep(14., 2., dcD), dcG = dcN(vDC * 1.7) * .6 + dcN(vDC * 5.3) * .4, dcF = dcN(vDC * 46.); \n#ifdef DC_DOUX\n dcG = .5 + (dcG - .5) * .3; dcF = .5 + (dcF - .5) * .35;\n#endif\n diffuseColor.rgb *= 1. + (dcG - .5) * .2 + (dcF - .5) * .14 * dcP;\n#ifdef DC_VIEUX\n { vec3 fn = normalize(cross(dFdx(vViewPosition), dFdy(vViewPosition))); float mu = 1. - smoothstep(.2, .45, abs(dot(fn, normalize((viewMatrix * vec4(0., 1., 0., 0.)).xyz)))), co = dcN(vec3(vDC.x * 5.3, vDC.y * .3, vDC.z * 5.3)); float sa = smoothstep(.52, .95, co * .75 + dcN(vDC * .45) * .45) * mu; diffuseColor.rgb *= mix(vec3(1.), vec3(.74, .70, .64), sa * .38); }\n#endif")
      .replace("#include <normal_fragment_maps>", "#include <normal_fragment_maps>\n { float hh = dcF * .0022 * dcP + dcG * .006; vec3 px = dFdx(-vViewPosition), py = dFdy(-vViewPosition); vec3 r1 = cross(py, normal), r2 = cross(normal, px); float dt = dot(px, r1); vec3 gr = sign(dt) * (dFdx(hh) * r1 + dFdy(hh) * r2); normal = normalize(abs(dt) * normal - gr); }"); };
  m.customProgramCacheKey = () => "dc-enduit"; m.userData.enduit = true; return true; }
/* les rameaux d'aiguilles des sapins : une image, posée en éventail sur chaque étage (repère du modèle : hauteur 1) */
/* les grappes de feuilles des grands platanes : des feuilles à lobes, serrées au cœur, éparses au bord */
let DC_plaT = null;
function DC_platane() { return DC_plaT || (DC_plaT = tex(toile(512, 512, (x) => { x.clearRect(0, 0, 512, 512); for (let i = 0; i < 230; i++) { const a = DC_h(i, 21) * 6.28, r = Math.pow(DC_h(i, 22), .62) * 226, X = 256 + Math.cos(a) * r, Y = 256 + Math.sin(a) * r * .9, l = 15 + DC_h(i, 23) * 11, v = 105 + i / 230 * 90 + DC_h(i, 24) * 60; x.save(); x.translate(X, Y); x.rotate(DC_h(i, 25) * 6.28); x.scale(1, .72 + DC_h(i, 26) * .28); x.fillStyle = `rgb(${v * .92},${v},${v * .72})`;
      x.beginPath(); x.moveTo(0, l); for (const [q, d] of [[.62, .5], [.98, .95], [.5, .42], [.3, 1.05], [.16, .5], [0, 1.15], [-.16, .5], [-.3, 1.05], [-.5, .42], [-.98, .95], [-.62, .5]]) x.lineTo(Math.sin(q * 2.2) * l * d, -Math.cos(q * 2.2) * l * d); x.closePath(); x.fill(); x.strokeStyle = "rgba(30,50,15,.35)"; x.lineWidth = 1.4; x.beginPath(); x.moveTo(0, l); x.lineTo(0, -l); x.moveTo(0, l * .2); x.lineTo(l * .6, -l * .3); x.moveTo(0, l * .2); x.lineTo(-l * .6, -l * .3); x.stroke(); x.restore(); } }))); }
/* le rez-de-chaussée d'une maison sans boutique : le soubassement, une porte à imposte, des fenêtres à barreaux */
function DC_rezMaison(g, L, W, teinte) { const C = DC_chantier(), w = C.mur([0, 0, 0], [1, 0, 0], [0, 0, 1]), ps = 0xe6dcc8, n = Math.max(2, Math.round(W / 2.6)), pas = W / n, ip = n >> 1; w.piece(-W / 2, W / 2, 0, .62, 0, .07, 0xb9ae9c, .02); w.piece(-W / 2, W / 2, 3.52, 3.74, 0, .13, ps, .03);
  for (let i = 0; i < n; i++) { const cx = -W / 2 + pas * (i + .5); if (i === ip) { const b = [0x2f4a3c, 0x3a4658, 0x5a2f28][Math.round(W * 3) % 3]; w.piece(cx - .82, cx - .62, 0, 2.95, 0, .16, ps); w.piece(cx + .62, cx + .82, 0, 2.95, 0, .16, ps); w.piece(cx - .92, cx + .92, 2.95, 3.16, 0, .2, ps, .03); w.piece(cx - .62, cx + .62, .08, 2.35, 0, .05, b); w.vitre(cx - .58, cx + .58, 2.42, 2.9, .03); w.piece(cx - .62, cx + .62, 2.35, 2.43, 0, .08, b);
        for (const s of [-1, 1]) for (const [a, e] of [[.25, .95], [1.1, 2.2]]) w.piece(cx + s * .31 - .22, cx + s * .31 + .22, a, e, .05, .08, b, .02); w.piece(cx + .04, cx + .09, 1.12, 1.2, .05, .12, 0xc8a050); w.piece(cx - .8, cx + .8, 0, .1, 0, .36, 0xa8a094, .02); }
    else { w.fenetre(cx, 1.05, .98, 1.75, { pierre: ps, cle: true }); if (!DC_LEGER()) { for (let k = 0; k < 6; k++) { const X = cx - .4 + k * .16; w.piece(X - .011, X + .011, 1.08, 2.76, .13, .155, 0x1c1d20); } for (const y of [1.3, 2.5]) w.piece(cx - .48, cx + .48, y, y + .03, .125, .16, 0x1c1d20); } } }
  for (const m of C.finir(g, L, false)) m.userData.decor = true; }
/* une pièce : la corniche moulurée au plafond, et l'ombre douce qui se dépose dans les angles (plafond, murs, sol) ; r : le rectangle intérieur */
let DC_ombM = null, DC_plaM = null;
function DC_piece(scene, r, y, HT, o = {}) { const { x0, x1, z0, z1 } = r, P = [], C = [], coins = (d) => [[x0 + d, z0 + d], [x1 - d, z0 + d], [x1 - d, z1 - d], [x0 + d, z1 - d]], Q = (a, b, c, d, ka, kb) => { for (const [v, k] of [[a, ka], [b, ka], [c, kb], [a, ka], [c, kb], [d, kb]]) { P.push(...v); C.push(.07, .05, .035, k); } };
  const larg = Math.min(.6, (x1 - x0) / 2.2, (z1 - z0) / 2.2), bande = (ya, d0, d1, yb, k) => { const a = coins(d0), b = coins(d1); for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; Q([a[i][0], ya, a[i][1]], [a[j][0], ya, a[j][1]], [b[j][0], yb, b[j][1]], [b[i][0], yb, b[i][1]], k, 0); } };
  bande(HT - .006, .1, .1 + larg, HT - .006, .34); if (o.sol !== false) bande(y + .009, .0, larg * .8, y + .009, .42); if (o.murs !== false) bande(HT - .14, .006, .007, HT - .14 - .5, .26);
  if (o.angles) { const h0 = y + .1, h1 = HT - .14, w = Math.min(.4, larg); for (const [cx, cz, sx, sz] of [[x0, z0, 1, 1], [x1, z0, -1, 1], [x1, z1, -1, -1], [x0, z1, 1, -1]]) { if (o.angles(cx, cz, "z")) Q([cx + sx * .005, h0, cz], [cx + sx * .005, h1, cz], [cx + sx * .005, h1, cz + sz * w], [cx + sx * .005, h0, cz + sz * w], .24, 0); if (o.angles(cx, cz, "x")) Q([cx, h0, cz + sz * .005], [cx, h1, cz + sz * .005], [cx + sx * w, h1, cz + sz * .005], [cx + sx * w, h0, cz + sz * .005], .24, 0); } }
  DC_ombM = DC_ombM || new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); DC_plaM = DC_plaM || new THREE.MeshStandardMaterial({ color: 0xf4efe4, roughness: .85, side: THREE.DoubleSide });
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(C, 4)); const m = new THREE.Mesh(g, DC_ombM); m.userData.decor = m.userData.feuillage = true; m.raycast = () => {}; scene.add(m);
  if (o.corniche !== false) { const k = o.k || 1, pr = [[0, .17], [.018, .17], [.018, .145], [.034, .13], [.05, .085], [.085, .045], [.12, .032], [.12, .012], [.14, .012], [.14, 0]].map(([d, e]) => [d * k, HT - e * k]), V = []; for (let i = 0; i < pr.length - 1; i++) { const a = coins(pr[i][0]), b = coins(pr[i + 1][0]), ya = pr[i][1], yb = pr[i + 1][1]; for (let s = 0; s < 4; s++) { const j = (s + 1) % 4, q = [[a[s][0], ya, a[s][1]], [b[s][0], yb, b[s][1]], [b[j][0], yb, b[j][1]], [a[j][0], ya, a[j][1]]]; for (const n of [0, 1, 2, 0, 2, 3]) V.push(...q[n]); } }
    const gc = new THREE.BufferGeometry(); gc.setAttribute("position", new THREE.Float32BufferAttribute(V, 3)); gc.computeVertexNormals(); const mc = new THREE.Mesh(gc, DC_plaM); mc.userData.decor = true; mc.raycast = () => {}; scene.add(mc); } }
/* la rosace de plâtre, au plafond, autour d'une lampe */
let DC_rosG = null;
function DC_rosace(scene, x, y, z, k = 1) { DC_plaM = DC_plaM || new THREE.MeshStandardMaterial({ color: 0xf4efe4, roughness: .85, side: THREE.DoubleSide }); if (!DC_rosG) { const p = [[.34, 0], [.34, .014], [.315, .026], [.285, .018], [.27, .012], [.2, .012], [.185, .026], [.16, .034], [.13, .024], [.1, .02], [.06, .036], [.04, .036]].map(q => new THREE.Vector2(...q)), n = DC_LEGER() ? 24 : 72, g = new THREE.LatheGeometry(p, n), a = g.attributes.position; for (let i = 0; i < a.count; i++) { const an = Math.atan2(a.getZ(i), a.getX(i)), r = Math.hypot(a.getX(i), a.getZ(i)); if (r > .15 && r < .3) a.setY(i, a.getY(i) + .008 * Math.abs(Math.cos(an * 6))); } g.computeVertexNormals(); DC_rosG = g; }
  const m = new THREE.Mesh(DC_rosG, DC_plaM); m.rotation.x = Math.PI; m.position.set(x, y, z); m.scale.setScalar(k); m.userData.decor = true; m.raycast = () => {}; scene.add(m); }
/* la rue vue au bout d'un passage : les immeubles de pierre, les balcons, les boutiques et leurs stores, les platanes, la chaussée ; titre : l'entrée d'un passage, au milieu */
function DC_toileRue(titre) { return toile(1536, 1152, (x, w, h) => { const sol = h * .76, R = (a, b, c, d, f) => { x.fillStyle = f; x.fillRect(a, b, c, d); }, g = x.createLinearGradient(0, 0, 0, h * .3); g.addColorStop(0, "#a9c2dc"); g.addColorStop(1, "#e6e4dc"); x.fillStyle = g; x.fillRect(0, 0, w, h);
  const B = [[0, 500, "#dccfb4"], [500, 536, "#e6dbc4"], [1036, 500, "#d4c6a8"]]; B.forEach(([X, W, c], bi) => { const top = 96 + bi % 2 * -26; const z = x.createLinearGradient(0, top - 74, 0, top); z.addColorStop(0, "#7d8996"); z.addColorStop(1, "#5c6773"); x.fillStyle = z; x.beginPath(); x.moveTo(X, top); x.lineTo(X + 14, top - 74); x.lineTo(X + W - 14, top - 74); x.lineTo(X + W, top); x.fill(); R(X, top, W, sol - top, c);
    for (let y = top; y < sol; y += 13) for (let i = 0; i < W / 40; i++) { const v = DC_h(y + bi, i); R(X + i * 40 + ((y / 13 | 0) % 2) * 20, y, 39, 12, v < .5 ? `rgba(90,70,40,${v * .12})` : `rgba(255,250,235,${(v - .5) * .2})`); }
    const n = Math.round(W / 88), p = W / n; for (let i = 0; i < n; i++) { const cx = X + (i + .5) * p; R(cx - 20, top - 58, 40, 56, "#d9ccb2"); R(cx - 13, top - 48, 26, 44, "#3c4854"); R(cx - 23, top - 63, 46, 7, "#efe5cf");
      for (let e = 0; e < 4; e++) { const y = top + 34 + e * 128, hh = 88; R(cx - 28, y - 8, 56, hh + 12, "#f1e7d1"); R(cx - 33, y - 16, 66, 9, "#f6eedb"); R(cx - 33, y - 7, 66, 4, "rgba(60,45,25,.35)"); const v = x.createLinearGradient(0, y, 0, y + hh); v.addColorStop(0, "#90a6b6"); v.addColorStop(.5, "#3e4c59"); v.addColorStop(1, "#222a31"); x.fillStyle = v; x.fillRect(cx - 21, y, 42, hh); if (DC_h(i + bi * 7, e) < .6) { R(cx - 20, y + 1, 12, hh, "rgba(240,236,224,.6)"); R(cx + 8, y + 1, 12, hh, "rgba(240,236,224,.6)"); } R(cx - 1.5, y, 3, hh, "#f3efe6"); for (const t of [.33, .66]) R(cx - 21, y + hh * t, 42, 2.5, "#f3efe6"); R(cx - 21, y, 42, 5, "rgba(0,0,0,.35)");
        const fil = e === 1 || e === 3, bx = fil ? cx - p / 2 : cx - 27, bw = fil ? p : 54; if (fil) { R(bx, y + hh + 2, bw, 8, "#efe5cf"); R(bx, y + hh + 10, bw, 6, "rgba(50,35,20,.4)"); } x.strokeStyle = "#17181b"; x.lineWidth = 2.4; x.strokeRect(bx, y + hh - 30, bw, 31); x.lineWidth = 1.3; for (let k = bx + 5; k < bx + bw; k += 6) { x.beginPath(); x.moveTo(k, y + hh - 30); x.lineTo(k, y + hh); x.stroke(); } } }
    R(X, top - 5, W, 11, "#f3ead6"); R(X, top + 6, W, 5, "rgba(50,35,20,.35)"); R(X + W - 2, top, 2, sol - top, "rgba(50,35,20,.35)");
    const nb = 3, q = W / nb; for (let i = 0; i < nb; i++) { const a = X + i * q + 8, c2 = ["#23382c", "#5a1a18", "#1f2b4a", "#3a2a1c"][(i + bi * 2) % 4], yy = sol - 196; if (titre && bi === 1) continue; R(a, yy, q - 16, 196, c2); const v = x.createLinearGradient(0, yy + 50, 0, sol); v.addColorStop(0, "#ffe6b4"); v.addColorStop(1, "#8a6238"); x.fillStyle = v; x.fillRect(a + 10, yy + 56, q - 36, 116); for (let k = 0; k < 26; k++) R(a + 14 + DC_h(k, i) * (q - 52), sol - 62 - (k % 3) * 34, 7, 20, ["#a8322a", "#e8d8b0", "#2a5a8a", "#c8902a", "#3a6a3a"][k % 5]); for (let k = 1; k < 4; k++) R(a + 10 + k * (q - 36) / 4, yy + 56, 4, 116, c2); R(a + 4, yy + 10, q - 24, 22, "rgba(255,240,200,.16)"); const st = ["#a02a24", "#2c5a42", "#c8a060"][(i + bi) % 3]; x.fillStyle = st; x.beginPath(); x.moveTo(a, yy + 40); x.lineTo(a + q - 16, yy + 40); x.lineTo(a + q - 8, yy + 74); x.lineTo(a - 8, yy + 74); x.fill(); for (let k = 0; k < 8; k += 2) R(a - 8 + k * q / 8, yy + 74, q / 8, 11, st); } });
  if (titre) { R(560, sol - 300, 416, 300, "#e9dec6"); R(560, sol - 306, 416, 12, "#f6eedb"); R(590, sol - 286, 356, 46, "#2a3a34"); x.fillStyle = "#e8cc7c"; x.font = "bold 32px Georgia, serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(titre, 768, sol - 262); R(610, sol - 226, 316, 226, "#232528"); const v = x.createRadialGradient(768, sol - 100, 8, 768, sol - 100, 190); v.addColorStop(0, "#fff6dc"); v.addColorStop(.5, "#e0c496"); v.addColorStop(1, "#8a7050"); x.fillStyle = v; x.fillRect(624, sol - 212, 288, 212); for (const s of [-1, 1]) for (let k = 0; k < 5; k++) { x.fillStyle = k % 2 ? "#4a3424" : "#6a4c32"; const a = 144 - k * 24, b = 144 - (k + 1) * 24; x.beginPath(); x.moveTo(768 + s * a, sol); x.lineTo(768 + s * a, sol - 190 + k * 18); x.lineTo(768 + s * b, sol - 172 + k * 18); x.lineTo(768 + s * b, sol - k * 9 - 9); x.fill(); } }
  R(0, sol - 6, w, 46, "#b9b3a6"); R(0, sol + 36, w, 7, "#d8d2c4"); const r = x.createLinearGradient(0, sol + 43, 0, h); r.addColorStop(0, "#56575a"); r.addColorStop(1, "#3d3e42"); x.fillStyle = r; x.fillRect(0, sol + 43, w, h); for (let i = 0; i < 2600; i++) R(DC_h(i, 1) * w, sol + 43 + DC_h(i, 2) * (h - sol), 3, 2, i % 2 ? "rgba(255,255,255,.05)" : "rgba(0,0,0,.10)"); for (let k = 0; k < w; k += 150) R(k, h * .91, 84, 9, "#dedcd2");
  for (const X of titre ? [180, 1370] : [150, 610, 1060, 1450]) { R(X - 9, sol - 190, 18, 200, "#6e6656"); for (let i = 0; i < 1100; i++) { const a = DC_h(i, X) * 6.28, d = Math.sqrt(DC_h(i, X + 1)) * 122, px = X + Math.cos(a) * d, py = sol - 268 + Math.sin(a) * d * .86, v = 62 + DC_h(i, X + 2) * 66 - Math.sin(a) * d * .22; x.fillStyle = `rgb(${v * .8 | 0},${v * 1.12 | 0},${v * .46 | 0})`; x.beginPath(); x.ellipse(px, py, 7, 4, DC_h(i, X + 3) * 3.1, 0, 7); x.fill(); } } }); }
let DC_sapM = null;
function DC_rameaux() { if (DC_sapM) return DC_sapM; const t = tex(toile(256, 256, (x) => { x.clearRect(0, 0, 256, 256); x.lineCap = "round"; const br = (x0, y0, a, l, n) => { const X = x0 + Math.cos(a) * l, Y = y0 + Math.sin(a) * l; x.strokeStyle = "#5a4a34"; x.lineWidth = n ? 3 : 5; x.beginPath(); x.moveTo(x0, y0); x.lineTo(X, Y); x.stroke();
      for (let i = 0; i < l; i += 3) { const px = x0 + Math.cos(a) * i, py = y0 + Math.sin(a) * i, v = 150 + DC_h(i, x0 + n) * 100; x.strokeStyle = `rgb(${v * .86},${v},${v * .84})`; x.lineWidth = 2.6; for (const s of [-1, 1]) { const b = a + s * (.75 + DC_h(i, 7) * .35), q = (n ? 13 : 17) * (1.05 - i / l * .5); x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(b) * q, py + Math.sin(b) * q); x.stroke(); } } };
    br(128, 4, Math.PI / 2, 240, 0); for (let k = 0; k < 7; k++) for (const s of [-1, 1]) br(128, 22 + k * 28, Math.PI / 2 - s * .82, 118 - k * 11, 1); }));
  return DC_sapM = new THREE.MeshStandardMaterial({ map: t, alphaTest: .4, side: THREE.DoubleSide, vertexColors: true, roughness: .9 }); }
function DC_sapin(k0) { const P = [], N = [], U = [], C = [], leger = DC_LEGER(), T = leger ? 9 : 14; for (let t = 0; t < T; t++) { const u = t / T, y = .15 + u * .84, r = Math.pow(1 - u, .92) * .3 + .035, n = Math.max(5, Math.round((leger ? 8 : 13) * (1 - u * .55)));
    for (let k = 0; k < n; k++) { const a = (k + DC_h(t * 31 + k, k0) * .7) / n * 6.283 + t * 1.9 + k0, l = r * (.8 + DC_h(k + t * 17, k0 + 3) * .42), w = Math.max(.03, l * .5), ch = l * (.42 - u * .5 + DC_h(k, t + k0) * .16), ca = Math.cos(a), sa = Math.sin(a), sh = .75 + DC_h(k * 3 + t, k0 + 9) * .5, m = (q, h, c, v) => { P.push(ca * l * q - sa * w * h, y - ch * q * q + (1 - Math.abs(h)) * .012, sa * l * q + ca * w * h); N.push(ca * .55, .8, sa * .55); U.push(h * .5 + .5, 1 - q); C.push(c[0] * sh, c[1] * sh, c[2] * sh); void v; };
      const ci = [.05, .11, .06], ce = [.16, .33, .15]; for (const [q0, q1] of [[0, .55], [.55, 1]]) { const c0 = q0 ? [.1, .22, .1] : ci, c1 = q1 < 1 ? [.1, .22, .1] : ce; m(q0, -1, c0); m(q1, -1, c1); m(q1, 1, c1); m(q0, -1, c0); m(q1, 1, c1); m(q0, 1, c0); } } }
  const g = new THREE.BufferGeometry(); for (const [k, a, n] of [["position", P, 3], ["normal", N, 3], ["uv", U, 2], ["color", C, 3]]) g.setAttribute(k, new THREE.Float32BufferAttribute(a, n)); return g; }
/* la façade d'un pavillon peint à plat : les fenêtres, leurs encadrements, la corniche, en relief (repère de l'image : x de -W/2 à W/2, y depuis le sol) */
function DC_pavillon(G, L, W, H, z, etages, nb, balc) { const C = DC_chantier(), w = C.mur([0, 0, z], [1, 0, 0], [0, 0, 1]); for (let i = 0; i < nb; i++) { const cx = -W / 2 + i * 4 + 2; for (const [y0, hh] of etages) w.fenetre(cx, y0, 1.4, hh, { pierre: 0xe9dcc0, l: .24, d: .16, cle: true, fer: y0 < 7 && balc ? .95 : 0 }); }
  w.piece(-W / 2, W / 2, 5.86, 6.12, 0, .2, 0xe2d4b6, .04); w.corniche(-W / 2, W / 2, H - .75, 1, 0xe9dcc0); const M2 = DC_matieres(); for (const m of C.finir(G, L, !DC_LEGER())) if (m.material === M2.verre) (L.jourObjets = L.jourObjets || []).push(m); }   /* (le soir, le verre s'efface devant les fenêtres allumées de l'image) */
const DC_somb = new Map(); function DC_sombre(m) { let q = DC_somb.get(m); if (!q) { q = m.clone(); q.color.multiplyScalar(.5); q.roughness = 1; DC_somb.set(m, q); } return q; }
/* la matière de tout ce qui est déjà posé : le relief, les reflets */
function DC_generique(scene, L, id) { const t0 = performance.now(), fin = DC_FIN(), dedans = !!L.interieur, M2 = DC_matieres(); if (dedans && !M2.salon) M2.salon = DC_salon(); const env = dedans ? M2.salon : M2.jour, vus = new Set(), P = L.plusEnv = L.plusEnv || []; let nr = 0, ne = 0, na = 0; const deja = new Set(P);
  const v = DC_verdure(scene, L);
  scene.traverse(o => { if (!o.isMesh || o.userData.decor || o.userData.perso || !o.material) return; for (const m of [].concat(o.material)) { if (!m || !m.isMeshStandardMaterial || vus.has(m) || Object.values(M2).includes(m)) continue; vus.add(m);
      if (fin && m.map && !m.bumpMap && !m.normalMap && !m.transparent && m.roughness > .28 && m.metalness < .5) { if (!m.map.isVideoTexture && !m.map.isRenderTargetTexture) { const brique = m.map.image && m.map.image.brique;   /* (la brique : les joints clairs se creusent) */ m.bumpMap = m.map; m.bumpScale = brique ? -1.6 : dedans ? .5 : .9; nr++; } }
      if (fin && !m.transparent && !m.alphaTest && m.metalness < .25 && m.roughness > .45 && !m.normalMap && o.geometry && !(m.map && (m.map.isVideoTexture || m.map.isRenderTargetTexture))) { if (!o.geometry.boundingSphere) o.geometry.computeBoundingSphere(); if (o.geometry.boundingSphere.radius > .55 && !/Sphere|Capsule/.test(o.geometry.type)) DC_enduit(m, !dedans) && na++; }
      if (!m.envMap && !deja.has(m) && !PETIT) { const verre = m.transparent && m.opacity < .8 && m.roughness < .4, brillant = m.roughness <= .36 || m.metalness >= .4; if (brillant && (fin || verre || m.metalness > .5)) { m.envMap = env; m.envMapIntensity = verre ? 1 : m.metalness >= .4 ? .85 : .45; ne++; if (!dedans) P.push(m); } } } });
  if (!dedans && !L.plusNuit) L.plusNuit = (n, hemi, soleil) => { for (const o of L.jourObjets || []) o.visible = !n; const e = n ? M2.nuit : M2.jour; M2.verre.envMap = e; for (const m of P) m.envMap = e; if (!n && !L.hiverCiel && !L.cielPerso && !L.jourNormal && !L.couvert) DC_jour(hemi, soleil); };
  trace("matieres " + id + " relief " + nr + " reflets " + ne + " enduits " + na + " verdure " + v + " " + Math.round(performance.now() - t0) + " ms"); }
({ piece: DC_piece, rosace: DC_rosace, toileRue: DC_toileRue, platane: DC_platane, rezMaison: DC_rezMaison, zinc: () => DC_matieres().zinc, pavillon: DC_pavillon, rameaux: DC_rameaux, sapin: DC_sapin, verdure: DC_verdure, generique: DC_generique, citadine: DC_citadine, haussmann: DC_haussmann, rdc: DC_rdc, finir: DC_finir })
