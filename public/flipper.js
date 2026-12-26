/* Le flipper « Viking » de la salle des fêtes : une vraie partie, en plein écran, au doigt ou au clavier.
   3 billes ; les bumpers (100), les trois couloirs du haut (25, et 500 quand les trois sont allumés), les cibles du milieu (50).
   À la fin de la partie, le score part au serveur, qui tient le classement affiché au mur, au-dessus du flipper. */
const W = 400, H = 720, R = 9, G = 1100, VMAX = 1700;

export function ouvrirFlipper({ envoyerScore, surFerme }) {
  const fond = document.createElement("div");
  fond.style.cssText = "position:fixed;inset:0;z-index:2600;background:radial-gradient(circle at 50% 30%,#2b1a10,#0a0705 80%);display:flex;flex-direction:column;align-items:center;justify-content:center;touch-action:none;user-select:none;-webkit-user-select:none";
  fond.innerHTML = `<div style="display:flex;gap:14px;align-items:center;color:#f4ecd8;font:700 16px Arial;margin:6px 0">
      <span>🎰 SCORE <b id="fpScore" style="color:#7ef0ff;font-family:'Courier New',monospace;font-size:20px">0</b></span><span id="fpBilles">● ● ●</span></div>
    <canvas id="fpCanvas" width="${W * 2}" height="${H * 2}" style="max-width:96vw;max-height:calc(100vh - 110px);aspect-ratio:${W}/${H};border-radius:14px;box-shadow:0 0 0 6px #b31b1b,0 0 0 9px #c9a227"></canvas>
    <div id="fpAide" style="color:#d8c9a8;font:14px Arial;margin-top:8px;text-align:center">Touche à gauche / à droite pour les batteurs · touche pour lancer la bille<br><small>(clavier : ← → et espace)</small></div>
    <button id="fpQuitter" type="button" aria-label="Quitter le flipper" style="position:fixed;top:calc(14px + env(safe-area-inset-top));right:14px;width:44px;height:44px;border-radius:50%;border:2px solid rgba(255,255,255,.6);background:rgba(0,0,0,.55);color:#fff;font-size:20px">✕</button>
    <div id="fpFin" style="position:fixed;inset:0;display:none;place-items:center;background:rgba(0,0,0,.6)"><div style="background:#1b130d;border:3px solid #c9a227;border-radius:16px;padding:22px 26px;color:#f4ecd8;text-align:center;font:16px Arial;min-width:250px">
      <div style="font:900 26px Impact,Arial Black,sans-serif;color:#ffcf3a">PARTIE TERMINÉE</div><div id="fpFinScore" style="font:700 30px 'Courier New',monospace;color:#7ef0ff;margin:10px 0"></div>
      <div id="fpFinTop" style="text-align:left;margin:10px 0 16px"></div>
      <button id="fpRejouer" type="button" style="font:700 16px Arial;padding:10px 18px;border-radius:999px;border:0;background:#c9a227;color:#1b130d">Rejouer</button>
      <button id="fpFermer" type="button" style="font:700 16px Arial;padding:10px 18px;border-radius:999px;border:0;background:#4a3a2c;color:#f4ecd8;margin-left:8px">Revenir au bar</button></div></div>`;
  (document.fullscreenElement || document.body).appendChild(fond);   // (la Matrice en plein écran : le jeu s'ouvre par-dessus, dans le plein écran)
  const $ = id => fond.querySelector("#" + id), cv = $("fpCanvas"), x = cv.getContext("2d");

  // --- la table : murs (segments), batteurs, bumpers, couloirs, cibles ---
  const murs = [];
  const seg = (ax, ay, bx, by) => murs.push([ax, ay, bx, by]);
  seg(20, H, 20, 170); seg(380, 170, 380, H);
  for (let i = 0; i < 18; i++) { const a0 = Math.PI + i / 18 * Math.PI, a1 = Math.PI + (i + 1) / 18 * Math.PI; seg(200 + Math.cos(a0) * 180, 170 + Math.sin(a0) * 150, 200 + Math.cos(a1) * 180, 170 + Math.sin(a1) * 150); }
  seg(352, 260, 352, H);                         // le couloir du lanceur
  seg(20, 540, 112, 612); seg(352, 540, 288, 612); // les guides vers les batteurs
  seg(60, 430, 60, 500); seg(60, 500, 100, 540);  // les petits triangles (lance-pierres)
  seg(312, 430, 312, 500); seg(312, 500, 272, 540);
  const bat = [{ px: 112, py: 612, s: 1, a: .5, va: 0, haut: false }, { px: 288, py: 612, s: -1, a: .5, va: 0, haut: false }];
  const LB = 66, BAS = .5, HAUT = -.5;
  const bumpers = [[140, 290, 24], [260, 290, 24], [200, 370, 24]].map(([cx, cy, r]) => ({ cx, cy, r, flash: 0 }));
  const couloirs = [150, 200, 250].map(cx => ({ cx, cy: 200, on: false }));
  const cibles = [[95, 330], [305, 330]].map(([cx, cy]) => ({ cx, cy, flash: 0 }));
  let b = null, billes = 3, score = 0, fini = false, enCouloir = true;
  const nouvelleBille = () => { b = { x: 366, y: H - 30, vx: 0, vy: 0 }; enCouloir = true; };
  const majScore = () => { $("fpScore").textContent = score.toLocaleString("fr-FR"); $("fpBilles").textContent = "● ".repeat(billes).trim() || "—"; };
  nouvelleBille(); majScore();
  const lancer = () => { if (!fini && enCouloir && b.x > 352 && b.y > H - 80) { b.vy = -(1500 + Math.random() * 180); enCouloir = false; } };

  // --- les commandes : le doigt (moitié gauche / droite), le clavier ---
  const doigts = new Map();
  const majBatteurs = () => { bat[0].haut = [...doigts.values()].includes(0) || cl.g; bat[1].haut = [...doigts.values()].includes(1) || cl.d; };
  const cl = { g: false, d: false };
  cv.addEventListener("pointerdown", e => { e.preventDefault(); const r = cv.getBoundingClientRect(), cote = e.clientX - r.left < r.width / 2 ? 0 : 1;
    if (enCouloir) lancer(); doigts.set(e.pointerId, cote); majBatteurs(); });
  const fin = e => { doigts.delete(e.pointerId); majBatteurs(); };
  ["pointerup", "pointercancel", "pointerleave"].forEach(t => cv.addEventListener(t, fin));
  const touche = (e, v) => { if (e.key === "ArrowLeft" || e.key === "z" || e.key === "Shift") cl.g = v; else if (e.key === "ArrowRight" || e.key === "m") cl.d = v; else if ((e.key === " " || e.key === "ArrowDown") && v) lancer(); else return; e.preventDefault(); majBatteurs(); };
  const kd = e => touche(e, true), ku = e => touche(e, false);
  addEventListener("keydown", kd); addEventListener("keyup", ku);

  // --- la physique ---
  const rebond = (nx, ny, vsx = 0, vsy = 0, e = .55) => { const rx = b.vx - vsx, ry = b.vy - vsy, vn = rx * nx + ry * ny; if (vn < 0) { b.vx -= (1 + e) * vn * nx; b.vy -= (1 + e) * vn * ny; } };
  const contreSegment = (ax, ay, bx, by, epais, vs) => {
    const dx = bx - ax, dy = by - ay, l2 = dx * dx + dy * dy, t = Math.max(0, Math.min(1, ((b.x - ax) * dx + (b.y - ay) * dy) / l2));
    const px = ax + dx * t, py = ay + dy * t, ex = b.x - px, ey = b.y - py, d = Math.hypot(ex, ey);
    if (d >= R + epais || d === 0) return false;
    const nx = ex / d, ny = ey / d; b.x = px + nx * (R + epais); b.y = py + ny * (R + epais);
    const [vsx, vsy] = vs ? vs(px, py) : [0, 0]; rebond(nx, ny, vsx, vsy, vs ? .3 : .5); return true;
  };
  const pas = dt => {
    for (const f of bat) { const cible = f.haut ? HAUT : BAS, av = f.a; f.a += Math.sign(cible - f.a) * Math.min(Math.abs(cible - f.a), 22 * dt); f.va = (f.a - av) / dt; }
    if (!b) return;
    b.vy += G * dt; b.x += b.vx * dt; b.y += b.vy * dt;
    for (const [ax, ay, bx, by] of murs) contreSegment(ax, ay, bx, by, 2);
    // la bille ne redescend pas dans le couloir du lanceur par le haut
    if (!enCouloir && b.vy > 0 && b.x > 352 && b.y < 262 && b.y > 160) { b.x = Math.min(b.x, 340); b.vx = -Math.abs(b.vx) - 60; }
    if (b.x > 352 && b.y > H - 30) { b.y = H - 30; b.vy = 0; b.vx = 0; enCouloir = true; }
    for (const f of bat) { const ang = f.s > 0 ? f.a : Math.PI - f.a, tx = f.px + Math.cos(ang) * LB, ty = f.py + Math.sin(ang) * LB, w = f.va * f.s;
      contreSegment(f.px, f.py, tx, ty, 7, (px, py) => [-w * (py - f.py), w * (px - f.px)]); }
    for (const u of bumpers) { const ex = b.x - u.cx, ey = b.y - u.cy, d = Math.hypot(ex, ey);
      if (d < u.r + R && d > 0) { const nx = ex / d, ny = ey / d; b.x = u.cx + nx * (u.r + R); b.y = u.cy + ny * (u.r + R); const v = Math.max(650, Math.hypot(b.vx, b.vy)); b.vx = nx * v; b.vy = ny * v; score += 100; u.flash = .15; secousse = 1.6; gagne(u.cx, u.cy, 100, "#ffe27a"); majScore(); } }
    for (const c of cibles) { const d = Math.hypot(b.x - c.cx, b.y - c.cy); if (d < 14 + R && c.flash <= 0) { score += 50; c.flash = .4; gagne(c.cx, c.cy, 50, "#7ef0ff"); majScore(); const nx = (b.x - c.cx) / d, ny = (b.y - c.cy) / d; rebond(nx, ny, 0, 0, .8); } }
    for (const c of couloirs) if (!c.on && Math.hypot(b.x - c.cx, b.y - c.cy) < 16) { c.on = true; score += 25;
      if (couloirs.every(q => q.on)) { score += 500; gagne(200, 215, 500, "#ff9a4a"); setTimeout(() => couloirs.forEach(q => q.on = false), 600); } majScore(); }
    const v = Math.hypot(b.vx, b.vy); if (v > VMAX) { b.vx *= VMAX / v; b.vy *= VMAX / v; }
    // la bille est perdue entre les batteurs
    if (b.y > H + 20) { billes--; majScore(); if (billes > 0) nouvelleBille(); else terminer(); }
  };

  // --- le dessin (10.531) : la table peinte et le relief, une fois pour toutes sur une toile à part ; les lampes, les batteurs et la bille par-dessus ---
  const fondT = peindreTable({ murs, bumpers, couloirs, cibles }), eclats = [], gains = []; let t0 = 0, secousse = 0;
  const gagne = (px, py, v, c) => { gains.push({ x: px, y: py, v, c, t: .9 }); for (let i = 0; i < 9; i++) { const a = Math.random() * 6.28, k = 60 + Math.random() * 170; eclats.push({ x: px, y: py, vx: Math.cos(a) * k, vy: Math.sin(a) * k, t: .45, c }); } };
  const lueur = (cx, cy, R0, c, a) => { x.globalCompositeOperation = "lighter"; x.globalAlpha = a; const g = x.createRadialGradient(cx, cy, 0, cx, cy, R0); g.addColorStop(0, c); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(cx - R0, cy - R0, R0 * 2, R0 * 2); x.globalAlpha = 1; x.globalCompositeOperation = "source-over"; };
  const lampe = (cx, cy, R0, c, on) => { x.fillStyle = "#1c1410"; x.beginPath(); x.arc(cx, cy, R0 + 1.6, 0, 7); x.fill(); const g = x.createRadialGradient(cx - R0 * .3, cy - R0 * .35, 0, cx, cy, R0); g.addColorStop(0, on ? "#fffbe6" : "rgba(255,255,255,.45)"); g.addColorStop(.45, c); g.addColorStop(1, c); x.globalAlpha = on ? 1 : .5; x.fillStyle = g; x.beginPath(); x.arc(cx, cy, R0, 0, 7); x.fill(); x.globalAlpha = 1; if (on) lueur(cx, cy, R0 * 3.4, c, .75); };
  const dessiner = () => { const dt = 1 / 60; t0 += dt; x.setTransform(2, 0, 0, 2, 0, 0); secousse = Math.max(0, secousse - dt * 6); if (secousse) x.translate(Math.sin(t0 * 90) * secousse, Math.cos(t0 * 70) * secousse); x.drawImage(fondT, 0, 0, W, H);
    // les lampes de la table : le chemin des bonus, les runes, qui courent
    for (let k = 0; k < 7; k++) lampe(200, 556 + k * 15, 4.4, ["#ffcf3a", "#ff8a2a", "#ff4a3a"][k % 3], Math.floor(t0 * 7) % 7 === 6 - k);
    for (let k = 0; k < 4; k++) for (const s of [-1, 1]) lampe(186 + s * (134 - k * 4), 366 + k * 15, 4, "#5ad8ff", Math.floor(t0 * 5) % 4 === k);
    for (const c of couloirs) { lampe(c.cx, c.cy, 8.5, "#ffb020", c.on); x.fillStyle = c.on ? "#5a2a00" : "#ffe9b0"; x.font = "bold 10px Georgia"; x.textAlign = "center"; x.fillText("ᚠᚢᚱ"[couloirs.indexOf(c)], c.cx, c.cy + 3.6); }
    // les cibles : de petits boucliers ronds
    for (const c of cibles) { c.flash -= dt; const on = c.flash > 0; bouclier(x, c.cx, c.cy, 14, on ? "#7ef0ff" : "#2f8f5e", "#f3ead2", 6); if (on) lueur(c.cx, c.cy, 46, "#7ef0ff", .9); }
    // les bumpers : la jupe, l'anneau qui tape, le chapeau
    for (const u of bumpers) { u.flash -= dt; const on = u.flash > 0; if (on) lueur(u.cx, u.cy, 88, "#ffb040", 1); x.fillStyle = "rgba(0,0,0,.38)"; x.beginPath(); x.ellipse(u.cx + 5, u.cy + 8, u.r + 2, u.r, 0, 0, 7); x.fill();
      const m = x.createLinearGradient(u.cx - u.r, u.cy - u.r, u.cx + u.r, u.cy + u.r); m.addColorStop(0, "#ffffff"); m.addColorStop(.5, "#8d949c"); m.addColorStop(1, "#e8ecf0"); x.fillStyle = m; x.beginPath(); x.arc(u.cx, u.cy, u.r, 0, 7); x.fill();
      bouclier(x, u.cx, u.cy - 2, u.r - (on ? 5 : 3), on ? "#ffe27a" : "#d8322a", "#fff2cf", 10); x.fillStyle = "#4a0c08"; x.beginPath(); x.arc(u.cx, u.cy - 2, 9.5, 0, 7); x.fill(); x.fillStyle = on ? "#fff" : "#ffd65a"; x.font = "bold 9.5px Arial"; x.textAlign = "center"; x.fillText("100", u.cx, u.cy + 1.4);
      x.fillStyle = "rgba(255,255,255,.34)"; x.beginPath(); x.ellipse(u.cx - 7, u.cy - 12, 8, 4, -.6, 0, 7); x.fill(); }
    // les batteurs : le corps ivoire, son caoutchouc rouge, l'axe
    for (const f of bat) { const ang = f.s > 0 ? f.a : Math.PI - f.a, ex = f.px + Math.cos(ang) * LB, ey = f.py + Math.sin(ang) * LB; const corps = (R0, R1, dx, dy, c) => { const n = [-Math.sin(ang), Math.cos(ang)]; x.fillStyle = c; x.beginPath(); x.arc(f.px + dx, f.py + dy, R0, ang + Math.PI / 2, ang - Math.PI / 2); x.arc(ex + dx, ey + dy, R1, ang - Math.PI / 2, ang + Math.PI / 2); x.closePath(); x.fill(); };
      corps(10, 7, 4, 7, "rgba(0,0,0,.4)"); corps(10, 7, 0, 0, "#c41f1a"); const g = x.createLinearGradient(f.px, f.py - 8, f.px, f.py + 8); g.addColorStop(0, "#fffdf4"); g.addColorStop(1, "#d8c9a4"); corps(7, 4.4, 0, -1, g); x.fillStyle = "#c9a227"; x.beginPath(); x.arc(f.px, f.py - 1, 3.6, 0, 7); x.fill(); x.fillStyle = "#6a4a10"; x.fillRect(f.px - 2.4, f.py - 1.6, 4.8, 1.2); }
    // la tirette du lanceur, son ressort
    { const y = H - 16 + (enCouloir && !fini ? Math.sin(t0 * 3) * 2 : 0); x.strokeStyle = "#cfd4da"; x.lineWidth = 1.6; x.beginPath(); for (let k = 0; k <= 10; k++) x.lineTo(366 + (k % 2 ? 5 : -5), y + k * 1.8); x.stroke(); x.fillStyle = "#e8ecf0"; x.fillRect(359, y - 3, 14, 3); }
    if (enCouloir && !fini) { const k = Math.floor(t0 * 6) % 4; for (let i = 0; i < 4; i++) { x.fillStyle = i === k ? "#ffe27a" : "rgba(255,210,90,.3)"; const y = H - 64 - i * 13; x.beginPath(); x.moveTo(366, y - 7); x.lineTo(373, y + 2); x.lineTo(359, y + 2); x.fill(); } }
    // la bille d'acier : son ombre, le reflet du ciel et de la table
    if (b) { x.fillStyle = "rgba(0,0,0,.42)"; x.beginPath(); x.ellipse(b.x + 4, b.y + 6, R, R * .85, 0, 0, 7); x.fill(); const g = x.createRadialGradient(b.x - 3, b.y - 4, .5, b.x, b.y, R); g.addColorStop(0, "#ffffff"); g.addColorStop(.3, "#dfe5ec"); g.addColorStop(.62, "#7f8791"); g.addColorStop(.85, "#3a3f47"); g.addColorStop(1, "#a7afb8"); x.fillStyle = g; x.beginPath(); x.arc(b.x, b.y, R, 0, 7); x.fill(); x.fillStyle = "rgba(255,150,60,.35)"; x.beginPath(); x.ellipse(b.x + 1, b.y + 4.5, 5, 2.2, 0, 0, 7); x.fill(); }
    for (let i = eclats.length; i--;) { const e = eclats[i]; e.t -= dt; if (e.t <= 0) { eclats.splice(i, 1); continue; } e.x += e.vx * dt; e.y += e.vy * dt; e.vy += 300 * dt; x.globalAlpha = Math.min(1, e.t * 3); x.fillStyle = e.c; x.fillRect(e.x - 1.3, e.y - 1.3, 2.6, 2.6); }
    for (let i = gains.length; i--;) { const e = gains[i]; e.t -= dt; if (e.t <= 0) { gains.splice(i, 1); continue; } x.globalAlpha = Math.min(1, e.t * 2.5); x.font = "900 15px Georgia"; x.textAlign = "center"; x.lineWidth = 3.5; x.strokeStyle = "#2a0a18"; x.strokeText("+" + e.v, e.x, e.y - 26 - (.9 - e.t) * 34); x.fillStyle = e.c; x.fillText("+" + e.v, e.x, e.y - 26 - (.9 - e.t) * 34); }
    x.globalAlpha = 1;
    // la vitre : deux reflets de néon
    x.fillStyle = "rgba(255,255,255,.035)"; x.beginPath(); x.moveTo(60, 0); x.lineTo(130, 0); x.lineTo(20, H); x.lineTo(-50, H); x.fill(); x.beginPath(); x.moveTo(310, 0); x.lineTo(330, 0); x.lineTo(220, H); x.lineTo(200, H); x.fill(); };
  let avant = performance.now(), boucle = 0;
  const tour = t => { const dt = Math.min(.033, (t - avant) / 1000); avant = t; if (!fini) for (let k = 0; k < 8; k++) pas(dt / 8); dessiner(); boucle = requestAnimationFrame(tour); };
  boucle = requestAnimationFrame(tour);

  async function terminer() {
    fini = true; b = null; $("fpFinScore").textContent = score.toLocaleString("fr-FR"); $("fpFinTop").innerHTML = "<small>Enregistrement du score…</small>"; $("fpFin").style.display = "grid";
    try { const r = await envoyerScore(score);
      $("fpFinTop").innerHTML = `<div style="color:#ffcf3a;font-weight:700;margin-bottom:6px">🏆 Le classement au mur</div>` + (r.top || []).map((e, i) => `<div>${["🥇", "🥈", "🥉"][i]} ${e.nom.replace(/[<>&]/g, "")} — <b>${e.score.toLocaleString("fr-FR")}</b></div>`).join("")
        + `<div style="margin-top:8px;color:#d8c9a8">Ton record : <b>${(r.record || 0).toLocaleString("fr-FR")}</b></div>`;
    } catch (e) { $("fpFinTop").textContent = "Le score n'a pas pu être enregistré : " + e.message; }
  }
  const rejouer = () => { billes = 3; score = 0; fini = false; couloirs.forEach(c => c.on = false); nouvelleBille(); majScore(); $("fpFin").style.display = "none"; };
  const fermer = () => { cancelAnimationFrame(boucle); removeEventListener("keydown", kd); removeEventListener("keyup", ku); fond.remove(); surFerme && surFerme(); };
  $("fpRejouer").onclick = rejouer; $("fpFermer").onclick = fermer; $("fpQuitter").onclick = fermer;
  return fermer;
}

/* un bouclier rond, à quartiers peints, son umbo et ses clous */
function bouclier(x, cx, cy, r, c1, c2, n) { for (let k = 0; k < n; k++) { x.fillStyle = k % 2 ? c1 : c2; x.beginPath(); x.moveTo(cx, cy); x.arc(cx, cy, r, k / n * 6.2832, (k + 1) / n * 6.2832); x.fill(); } x.strokeStyle = "#8a6420"; x.lineWidth = Math.max(1.2, r * .12); x.beginPath(); x.arc(cx, cy, r, 0, 7); x.stroke();
  x.fillStyle = "#f4d88a"; for (let k = 0; k < n; k++) { const a = (k + .5) / n * 6.2832; x.beginPath(); x.arc(cx + Math.cos(a) * r, cy + Math.sin(a) * r, Math.max(.6, r * .055), 0, 7); x.fill(); } const g = x.createRadialGradient(cx - r * .08, cy - r * .1, 0, cx, cy, r * .24); g.addColorStop(0, "#fff"); g.addColorStop(1, "#8a7a5a"); x.fillStyle = g; x.beginPath(); x.arc(cx, cy, r * .24, 0, 7); x.fill(); }

/* la table du « Viking », peinte à la main (au double de la taille) : la nuit violette et l'aurore, le soleil de minuit, le fjord, le drakkar, les guides de fil, les plastiques */
function peindreTable({ murs, bumpers, couloirs }) {
  const c = document.createElement("canvas"); c.width = W * 2; c.height = H * 2; const x = c.getContext("2d"); x.scale(2, 2); x.lineCap = x.lineJoin = "round"; let gr = 7; const al = () => (gr = gr * 16807 % 2147483647) / 2147483647, poly = (P, f) => { x.fillStyle = f; x.beginPath(); P.forEach(([a, b], i) => i ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath(); x.fill(); };
  let g = x.createLinearGradient(0, 0, 0, H); for (const [k, v] of [[0, "#1a0f3a"], [.18, "#3d1a66"], [.34, "#8a2a6a"], [.48, "#d8502f"], [.60, "#f7a13a"], [.68, "#ffd98a"]]) g.addColorStop(k, v); x.fillStyle = g; x.fillRect(0, 0, W, H);
  for (let i = 0; i < 130; i++) { x.fillStyle = `rgba(255,245,220,${.25 + al() * .7})`; x.beginPath(); x.arc(al() * W, al() * 230, .3 + al() * .9, 0, 7); x.fill(); }
  // l'aurore boréale
  x.globalCompositeOperation = "lighter"; for (let q = 0; q < 3; q++) for (let X = 0; X < W; X += 1.5) { const y = 90 + q * 34 + Math.sin(X / 38 + q * 2) * 20 + Math.sin(X / 13 + q) * 5, h = 48 + Math.sin(X / 9 + q) * 14, a = x.createLinearGradient(0, y - h, 0, y); a.addColorStop(0, "rgba(40,120,160,0)"); a.addColorStop(1, ["rgba(60,220,170,.16)", "rgba(80,160,255,.13)", "rgba(200,90,255,.12)"][q]); x.fillStyle = a; x.fillRect(X, y - h, 1.6, h); } x.globalCompositeOperation = "source-over";
  // le soleil et ses rayons
  x.save(); x.beginPath(); x.rect(0, 100, W, 392); x.clip(); const rai = ["255,226,140,.34", "216,60,40,.2"].map(q => { const [a, b1, d, o] = q.split(","), h = x.createRadialGradient(200, 490, 60, 200, 490, 330); h.addColorStop(0, `rgba(${a},${b1},${d},${o})`); h.addColorStop(.6, `rgba(${a},${b1},${d},${o * .8})`); h.addColorStop(1, `rgba(${a},${b1},${d},0)`); return h; }); for (let k = 0; k < 36; k++) { const a = Math.PI + k / 36 * Math.PI; x.fillStyle = rai[k % 2 ? 0 : 1]; x.beginPath(); x.moveTo(200, 490); x.arc(200, 490, 330, a, a + Math.PI / 36); x.fill(); } g = x.createRadialGradient(200, 480, 0, 200, 480, 96); g.addColorStop(0, "#fffbe0"); g.addColorStop(.7, "#ffe08a"); g.addColorStop(.98, "#ffb648"); g.addColorStop(1, "rgba(255,170,60,0)"); x.fillStyle = g; x.beginPath(); x.arc(200, 480, 96, 0, 7); x.fill(); x.restore();
  // les montagnes du fjord : deux plans, l'ombre et la neige
  for (const [ba, am, cs, co, n] of [[492, 84, "#6a2f6e", "#4d2160", 5], [496, 60, "#2b2152", "#1b1540", 7]]) for (const s of [-1, 1]) for (let k = 0; k < n; k++) { const cx = 200 + s * (78 + k * (150 / n) + al() * 12), h = am * (.5 + .6 * k / n + al() * .22), l = 26 + al() * 22, so = [cx, ba - h]; poly([[cx - l, ba], so, [cx + l, ba]], cs); poly([so, [cx + l, ba], [cx + l * .1, ba], [cx + 4, ba - h * .5]], co); poly([so, [cx - l * .3, ba - h * .7], [cx - l * .12, ba - h * .76], [cx, ba - h * .64], [cx + l * .14, ba - h * .77], [cx + l * .3, ba - h * .7]], "#f6e9ff"); }
  // la mer : les vagues en écailles
  g = x.createLinearGradient(0, 492, 0, H); g.addColorStop(0, "#2f7f9e"); g.addColorStop(.35, "#174a78"); g.addColorStop(1, "#0b1a3a"); x.fillStyle = g; x.fillRect(0, 492, W, H - 492); for (let r = 0; r < 17; r++) { const y = 496 + r * 13.5, w = 9 + r * 1.5; x.lineWidth = .7 + r * .05; for (let X = (r % 2) * w; X < W + w; X += w * 2) { x.strokeStyle = `rgba(150,225,240,${.5 - r * .018})`; x.beginPath(); x.arc(X, y + w, w, Math.PI * 1.14, Math.PI * 1.86); x.stroke(); x.beginPath(); x.arc(X, y + w + 2.6, w * .66, Math.PI * 1.2, Math.PI * 1.8); x.stroke(); } } for (let i = 0; i < 26; i++) { x.fillStyle = `rgba(255,214,120,${.5 - i * .017})`; const w = 60 - i * 1.6; x.fillRect(200 - w / 2 + (al() - .5) * 16, 495 + i * 4, w, 1.3); }
  // le drakkar : la voile rayée, le mât, la coque à clins, la tête de dragon, les boucliers, les rames
  x.save(); x.translate(186, 520); x.scale(.8, .8); x.translate(-203, -520); { const y = 508; x.strokeStyle = "#4a2410"; x.lineWidth = 3.4; x.beginPath(); x.moveTo(200, y); x.lineTo(200, 404); x.stroke(); x.lineWidth = 2.4; x.beginPath(); x.moveTo(152, 414); x.lineTo(248, 414); x.stroke(); x.lineWidth = .8; x.strokeStyle = "#3a1a0c"; for (const X of [122, 140, 262, 282]) { x.beginPath(); x.moveTo(200, 406); x.lineTo(X, y - 8); x.stroke(); }
    for (let k = 0; k < 8; k++) { const a = 154 + k * 11.5, b1 = a + 11.5, d = q => (q - 200) * .14; x.fillStyle = k % 2 ? "#fff3da" : "#cf2a24"; x.beginPath(); x.moveTo(a, 415); x.quadraticCurveTo(a + d(a) + 5, 446, a + d(a), 478); x.lineTo(b1 + d(b1), 478); x.quadraticCurveTo(b1 + d(b1) + 5, 446, b1, 415); x.fill(); } g = x.createLinearGradient(150, 0, 256, 0); g.addColorStop(0, "rgba(60,10,30,.45)"); g.addColorStop(.45, "rgba(255,240,200,.18)"); g.addColorStop(1, "rgba(60,10,30,.35)"); x.fillStyle = g; x.beginPath(); x.moveTo(154, 415); x.quadraticCurveTo(152, 446, 147.6, 478); x.lineTo(252.4, 478); x.quadraticCurveTo(258, 446, 246, 415); x.fill();
    x.fillStyle = "#1b1540"; x.beginPath(); x.ellipse(200, 447, 9, 13, 0, 0, 7); x.fill(); x.fillStyle = "#ffd65a"; x.font = "bold 19px Georgia"; x.textAlign = "center"; x.fillText("ᚢ", 200, 454);
    const coque = d => { x.beginPath(); x.moveTo(108, y - 24 + d); x.bezierCurveTo(118, y + 8 + d, 142, y + 18, 200, y + 18); x.bezierCurveTo(258, y + 18, 284, y + 8 + d, 294, y - 26 + d); x.bezierCurveTo(276, y - 4 + d, 246, y + d, 200, y + d); x.bezierCurveTo(154, y + d, 124, y - 4 + d, 108, y - 24 + d); }; g = x.createLinearGradient(0, y - 20, 0, y + 20); g.addColorStop(0, "#b4662a"); g.addColorStop(1, "#4a200e"); x.fillStyle = g; coque(0); x.fill(); x.strokeStyle = "rgba(40,14,6,.7)"; x.lineWidth = 1; for (const d of [5, 10, 14]) { x.save(); coque(0); x.clip(); x.beginPath(); x.moveTo(108, y - 24 + d); x.bezierCurveTo(124, y - 4 + d, 154, y + d, 200, y + d); x.bezierCurveTo(246, y + d, 276, y - 4 + d, 294, y - 26 + d); x.stroke(); x.restore(); }
    x.strokeStyle = "#8a4a1c"; x.lineWidth = 6; x.beginPath(); x.moveTo(291, y - 18); x.bezierCurveTo(304, y - 42, 288, y - 54, 300, y - 66); x.stroke(); poly([[295, y - 72], [306, y - 74], [324, y - 65], [312, y - 63], [321, y - 58], [303, y - 58]], "#a65a22"); poly([[300, y - 73], [294, y - 83], [305, y - 75]], "#ffd65a"); x.fillStyle = "#fff"; x.beginPath(); x.arc(306, y - 68.5, 1.7, 0, 7); x.fill(); x.strokeStyle = "#8a4a1c"; x.lineWidth = 4.6; x.beginPath(); x.moveTo(111, y - 17); x.bezierCurveTo(100, y - 34, 108, y - 52, 98, y - 58); x.bezierCurveTo(90, y - 62, 86, y - 53, 92, y - 50); x.stroke();
    for (let k = 0; k < 9; k++) { const X = 140 + k * 15; x.strokeStyle = "#e8c48a"; x.lineWidth = 1.3; x.beginPath(); x.moveTo(X, y + 6); x.lineTo(X - 11, y + 27); x.stroke(); bouclier(x, X, y + 2 - Math.abs(k - 4) * .5, 6.4, ["#cf2a24", "#1f6f9e", "#d89a1e"][k % 3], "#fff3da", 8); } } x.restore();
  // le nom, sur son ruban
  { poly([[108, 258], [92, 252], [100, 244], [92, 236], [116, 238]], "#7a1410"); poly([[292, 258], [308, 252], [300, 244], [308, 236], [284, 238]], "#7a1410"); g = x.createLinearGradient(0, 230, 0, 262); g.addColorStop(0, "#e04a30"); g.addColorStop(1, "#96180f"); x.fillStyle = g; x.beginPath(); x.moveTo(108, 238); x.quadraticCurveTo(200, 222, 292, 238); x.lineTo(292, 260); x.quadraticCurveTo(200, 246, 108, 260); x.closePath(); x.fill(); x.strokeStyle = "#ffd977"; x.lineWidth = 1.3; x.stroke(); x.font = "900 23px Georgia"; x.textAlign = "center"; x.lineWidth = 6; x.strokeStyle = "#2a0a18"; x.strokeText("VIKING", 200, 250); g = x.createLinearGradient(0, 234, 0, 256); g.addColorStop(0, "#fff6c8"); g.addColorStop(.5, "#ffc23a"); g.addColorStop(1, "#d8501e"); x.fillStyle = g; x.fillText("VIKING", 200, 250); }
  // les entrelacs dorés des bords
  for (const X of [32, 340]) for (let k = 0; k < 2; k++) { x.strokeStyle = k ? "#ffd977" : "#5a2a10"; x.lineWidth = k ? 1.6 : 3.6; for (const s of [-1, 1]) { x.beginPath(); for (let y = 270; y <= 418; y += 2) x.lineTo(X + s * Math.sin((y - 270) / 9.4) * 5, y); x.stroke(); } }
  // les étoiles sous les bumpers
  for (const u of bumpers) { for (let k = 0; k < 16; k++) { const a = k / 16 * 6.2832; poly([[u.cx + Math.cos(a - .13) * 25, u.cy + Math.sin(a - .13) * 25], [u.cx + Math.cos(a) * 40, u.cy + Math.sin(a) * 40], [u.cx + Math.cos(a + .13) * 25, u.cy + Math.sin(a + .13) * 25]], k % 2 ? "#ffd65a" : "#fff3da"); } }
  // le bois autour, au-delà des rails
  { x.save(); x.beginPath(); x.rect(0, 0, W, H); x.moveTo(20, H); x.lineTo(20, 170); x.ellipse(200, 170, 180, 150, 0, Math.PI, 2 * Math.PI); x.lineTo(380, H); x.closePath(); x.clip("evenodd"); g = x.createLinearGradient(0, 0, W, 0); g.addColorStop(0, "#6a3618"); g.addColorStop(.5, "#8a4c22"); g.addColorStop(1, "#5a2c12"); x.fillStyle = g; x.fillRect(0, 0, W, H); for (let i = 0; i < 260; i++) { x.strokeStyle = `rgba(${al() < .5 ? "30,10,4" : "220,150,90"},${.08 + al() * .14})`; x.lineWidth = .5 + al(); const X = al() * W, y = al() * H; x.beginPath(); x.moveTo(X, y); x.bezierCurveTo(X + 2, y + 30, X - 2, y + 60, X + 1, y + 90); x.stroke(); } x.restore(); }
  // le couloir du lanceur
  g = x.createLinearGradient(352, 0, 380, 0); g.addColorStop(0, "#1a1430"); g.addColorStop(.5, "#3a2a5c"); g.addColorStop(1, "#140e26"); x.fillStyle = g; x.fillRect(352, 262, 28, H - 262);
  // les plastiques : lance-pierres et tabliers du bas, avec leur ombre
  const plast = (P, a, b1, txt) => { x.save(); x.shadowColor = "rgba(0,0,0,.55)"; x.shadowBlur = 7; x.shadowOffsetX = 4; x.shadowOffsetY = 7; const q = x.createLinearGradient(0, P[0][1], 0, P[2][1]); q.addColorStop(0, a); q.addColorStop(1, b1); poly(P, q); x.restore(); x.strokeStyle = "#ffe6a0"; x.lineWidth = 1.2; x.beginPath(); P.forEach(([u, v], i) => i ? x.lineTo(u, v) : x.moveTo(u, v)); x.closePath(); x.stroke(); };
  plast([[60, 430], [60, 500], [100, 540]], "#e8402e", "#7a120e"); plast([[312, 430], [312, 500], [272, 540]], "#e8402e", "#7a120e"); plast([[20, 540], [112, 612], [112, H + 4], [20, H + 4]], "#3a1f6a", "#160b30"); plast([[352, 540], [288, 612], [288, H + 4], [352, H + 4]], "#3a1f6a", "#160b30");
  for (const [X, m] of [[60, 1], [318, -1]]) { x.save(); x.translate(X, 662); x.scale(m, 1); x.strokeStyle = "#ffd65a"; x.lineWidth = 2.6; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(-15 * s, 32); x.lineTo(13 * s, -14); x.stroke(); x.fillStyle = "#cfd6de"; x.beginPath(); x.moveTo(8 * s, -18); x.quadraticCurveTo(26 * s, -22, 24 * s, 2); x.quadraticCurveTo(17 * s, -5, 11 * s, -6); x.fill(); } bouclier(x, 0, 8, 10, "#cf2a24", "#fff3da", 8); x.restore(); }
  // les vis, puis les guides de fil d'acier et les caoutchoucs
  const vis = (a, b1) => { const q = x.createRadialGradient(a - 1, b1 - 1, 0, a, b1, 4); q.addColorStop(0, "#fff"); q.addColorStop(1, "#6a6f78"); x.fillStyle = q; x.beginPath(); x.arc(a, b1, 3.6, 0, 7); x.fill(); x.strokeStyle = "#33363c"; x.lineWidth = .9; x.beginPath(); x.moveTo(a - 2.2, b1 - 1); x.lineTo(a + 2.2, b1 + 1); x.stroke(); };
  const trait = (w, c1, dx, dy) => { x.strokeStyle = c1; x.lineWidth = w; x.beginPath(); for (const [ax, ay, bx, by] of murs) { x.moveTo(ax + dx, ay + dy); x.lineTo(bx + dx, by + dy); } x.stroke(); }; trait(5, "rgba(0,0,0,.4)", 3, 5); trait(5.4, "#59606a", 0, 0); trait(3.4, "#c5ccd4", 0, -.3); trait(1.1, "#ffffff", -.7, -.9);
  for (const [a, b1] of [[60, 430], [60, 500], [100, 540], [312, 430], [312, 500], [272, 540], [112, 604], [288, 604], [352, 262], [30, 700], [342, 700]]) vis(a, b1);
  for (const X of [125, 175, 225, 275]) { x.strokeStyle = "rgba(0,0,0,.35)"; x.lineWidth = 4; x.beginPath(); x.moveTo(X + 3, 186); x.lineTo(X + 3, 218); x.stroke(); x.strokeStyle = "#e9dcc0"; x.lineWidth = 3.4; x.globalAlpha = .55; x.beginPath(); x.moveTo(X, 182); x.lineTo(X, 214); x.stroke(); x.globalAlpha = 1; }
  // les flèches et les mots de la table
  x.textAlign = "center"; x.font = "bold 8.5px Arial"; x.fillStyle = "#ffe9b0"; x.fillText("LES TROIS RUNES = 500", 200, 172); x.font = "bold 9px Arial"; for (const X of [95, 305]) x.fillText("50", X, 357); g = x.createRadialGradient(200, 360, 150, 200, 360, 460); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(8,2,20,.6)"); x.fillStyle = g; x.fillRect(0, 0, W, H); return c; }
