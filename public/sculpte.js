/* Les morceaux de ville sculptés dans Blender (10.421) : la forme et l'ombre douce sont calculées d'avance (outils/decors/*.py) ; la lumière — soleil, nuit, réverbères — reste celle du jeu */
const SC_tx = {}, SC_img = (n, srgb) => SC_tx[n] = SC_tx[n] || new Promise((ok, non) => new THREE.TextureLoader().load(`decors/matieres/${n}.webp?v=1`, t => { t.wrapS = t.wrapT = THREE.RepeatWrapping; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = PETIT ? 2 : 8; ok(t); }, undefined, non));
const SC_leger = PETIT || MOBILE || GPU_MODESTE, SC_P = {}, SC_M = {}, SC_V = { "montmartre/village": 2, "paris/haussmann": 3, "paris/rue": 2, "paris/mobilier": 2, "montmartre/reperes": 2, "montmartre/sacrecoeur": 2 };
async function SC_charger(chemin) { const r = await fetch(`decors/${chemin}${SC_leger ? "-l" : ""}.bin?v=${SC_V[chemin] || 1}`); if (!r.ok) throw new Error(chemin + " : " + r.status); const buf = await new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
  const n = new DataView(buf).getUint32(0, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), A = (T, d, k) => new T(buf.slice(4 + n + d, 4 + n + d + k * T.BYTES_PER_ELEMENT));
  const noms = new Set(Object.values(H.objets).flatMap(o => o.groupes.map(g => g[0])).filter(Boolean)); await Promise.all([...noms].map(async t => { if (SC_M[t]) return; const [c, nm] = await Promise.all([SC_img(t, true), SC_leger ? null : SC_img(t + "_n", false)]); SC_M[t] = [c, nm]; }));
  const P = {}; for (const [nom, o] of Object.entries(H.objets)) { const k = o.n, p16 = A(Uint16Array, o.pos, k * 4), u16 = A(Uint16Array, o.uv, k * 2), lp = A(Uint8Array, o.lampe, k * 4), jr = A(Uint8Array, o.jour, k * 4), p = new Float32Array(k * 3), uv = new Float32Array(k * 2), cl = new Uint8Array(k * 4), s8 = v => Math.round(255 * Math.min(1, Math.max(0, v)) ** (1 / 2.2));
    for (let i = 0; i < k; i++) { const c = H.mats[lp[i * 4 + 3]].c, j = (jr[i * 4] / 255) ** 2 * H.enc, ao = Math.min(1, .20 + .95 * j / .44); for (let a = 0; a < 3; a++) { p[i * 3 + a] = p16[i * 4 + a] / 65535 * o.pe[a] + o.p0[a]; cl[i * 4 + a] = 255 * Math.min(1, c[a] * ao) + .5; } cl[i * 4 + 3] = 255; for (let a = 0; a < 2; a++) uv[i * 2 + a] = u16[i * 2 + a] / 65535 * o.ue[a] + o.u0[a]; }
    const ix = A(Uint32Array, o.idx, o.i), g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); g.setAttribute("normal", new THREE.BufferAttribute(A(Int8Array, o.nor, k * 4), 4, true)); g.setAttribute("uv", new THREE.BufferAttribute(uv, 2)); g.setAttribute("color", new THREE.BufferAttribute(cl, 4, true)); g.setIndex(new THREE.BufferAttribute(k < 65536 ? new Uint16Array(ix) : ix, 1)); o.groupes.forEach(([, d, q], i) => g.addGroup(d, q, i)); if (H.dedans) { const cT = new Uint8Array(k * 4); for (let i = 0; i < k; i++) { const c = H.mats[lp[i * 4 + 3]].c; for (let a = 0; a < 3; a++) cT[i * 4 + a] = 255 * Math.sqrt(c[a]) + .5; cT[i * 4 + 3] = 255; } g.setAttribute("color", new THREE.BufferAttribute(cT, 4, true)); g.setAttribute("cJ", new THREE.BufferAttribute(jr, 4, true)); g.setAttribute("cL", new THREE.BufferAttribute(lp, 4, true)); }
    g.computeBoundingSphere(); g.computeBoundingBox(); P[nom] = { g, tex: o.groupes.map(q => q[0]), dedans: H.dedans, enc: H.enc }; }
  return SC_P[chemin] = P; }
/* poser un morceau : rend son objet (à placer) ; ne se fond pas avec le reste du décor */
const SC_poser = (chemin, nom) => { const P = SC_P[chemin][nom]; if (P.dedans) { const o = new THREE.Mesh(P.g, P.tex.map(t => SC_dedans(t, P.enc, nom.startsWith("verre"), nom.startsWith("or_")))); o.userData.feuillage = true; return o; } const m = new THREE.Mesh(P.g, P.tex.map(t => { const M = SC_M[t] || [], mt = new THREE.MeshStandardMaterial({ vertexColors: true, map: M[0] || null, normalMap: M[1] || null, normalScale: new THREE.Vector2(1.1, 1.1), roughness: .93, side: THREE.DoubleSide }); mt.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\n totalEmissiveRadiance *= vColor.rgb;"); }; mt.customProgramCacheKey = () => "sculpte"; return mt; }));   /* (la lueur de nuit suit les creux de la pierre) */ m.castShadow = m.receiveShadow = true; m.userData.feuillage = m.userData.sculpte = true; return m; };
/* (10.427) l'intérieur de Notre-Dame : sa lumière est entièrement calculée d'avance — celle des vitraux (J) et celle des couronnes de lumière (L) —, dosée selon l'heure ;
   le dallage reflète les fenêtres hautes, les chapelles et, le soir, les lustres */
const SC_U = { wJ: { value: 1 }, wL: { value: 0 }, wV: { value: 1 } };
const SC_VS = `attribute vec4 cJ; attribute vec4 cL; varying vec2 vU; varying vec3 vC, vJ, vL, vN, vW;
void main(){ vU = uv; vC = color.rgb * color.rgb; vJ = cJ.rgb; vL = cL.rgb; mat4 m = modelMatrix;
#ifdef USE_INSTANCING
m = m * instanceMatrix;
#endif
vec4 w = m * vec4(position, 1.); vW = w.xyz; vN = mat3(m) * normal; gl_Position = projectionMatrix * viewMatrix * w; }`;
const SC_FS = `uniform sampler2D tC, tN; uniform float wJ, wL, wV, enc; varying vec2 vU; varying vec3 vC, vJ, vL, vN, vW;
float bosse(float x, float a, float b, float f){ return smoothstep(a - f, a + f, x) * (1. - smoothstep(b - f, b + f, x)); }
float hh(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
vec3 teint(vec2 p){ vec2 i = floor(p), f = smoothstep(.0, 1., fract(p)); vec4 h = vec4(hh(i), hh(i + vec2(1., 0.)), hh(i + vec2(0., 1.)), hh(i + vec2(1., 1.)));
  vec3 A = .5 + .5 * cos(6.283 * (h.x * .55 + vec3(.02, .38, .68))), B = .5 + .5 * cos(6.283 * (h.y * .55 + vec3(.02, .38, .68))), C = .5 + .5 * cos(6.283 * (h.z * .55 + vec3(.02, .38, .68))), D = .5 + .5 * cos(6.283 * (h.w * .55 + vec3(.02, .38, .68))); return mix(mix(A, B, f.x), mix(C, D, f.x), f.y); }
/* le soleil du midi qui traverse les vitraux et pose ses couleurs sur les piles, les murs et le dallage */
vec3 soleil(float u, float h, float y, vec3 N){ vec3 S = normalize(vec3(1., 1.6, .22)); float d = dot(N, S); if (d < .02 || y < 12. || y > 118. || (y > 47.5 && y < 64.)) return vec3(0.); float l = y < 55. ? 5.9 : 6.0444, y0 = y < 55. ? 12.6 : 63.6;
  float sol = step(.8, N.y) * step(h, .3), b = (abs(u) < 7.9 || (sol > .5 && u < 0. && u > -10.5)) ? 1. : 0., t = ((b > .5 ? 6.6 : 15.9) - u) / S.x; if (t < .1 || (b < .5 && (u < 7.9 || h > 9.))) return vec3(0.); float H = h + S.y * t, k = abs(mod(y - S.z * t - y0, l) - l * .5), e = .10 + .012 * t;
  float m = b > .5 ? bosse(H, 21.9, 28.6 - k * 1.1, e * 2.) * (1. - smoothstep(1.75 - e, 1.75 + e, k)) : bosse(H, 3.9, 8.3 - k, e * 2.) * (1. - smoothstep(1.5 - e, 1.5 + e, k)); m *= smoothstep(.02, .02 + e, k); m *= smoothstep(-10.5, -7.5, u); vec3 c = teint(vec2(H * 1.5, (y - S.z * t) * 1.7)); c = c * c * vec3(1.15, .8, 1.05); return mix(vec3(.95, .78, .55), c, .62) * m * d * 1.25; }
void main(){ vec3 N = normalize(vN), V = normalize(cameraPosition - vW); if (dot(N, V) < 0.) N = -N;
#ifdef VERRE
  #ifdef PEINT
  vec3 c = texture2D(tC, vU).rgb; c = (c * 1.15 + c * c * .9) * (.92 + .12 * sin(vW.y * 2.1 + vW.z)) * (.06 + wV * .44); if (false) c =
  #else
  vec3 c =
  #endif
  vC * (.9 + .35 * sin(vW.y * 9. + vW.z * 7.) * sin(vW.x * 8. - vW.y * 5.)) * wV;
#else
  vec3 c = vC, J = vJ * vJ * enc, L = vL * vL * enc;
  #ifdef CARTE
  c *= texture2D(tC, vU).rgb;
  #endif
  #ifdef RELIEF
  { vec3 n = texture2D(tN, vU).xyz * 2. - 1.; vec3 p1 = dFdx(vW), p2 = dFdy(vW); vec2 u1 = dFdx(vU), u2 = dFdy(vU); vec3 q1 = cross(p2, N), q2 = cross(N, p1), T = q1 * u1.x + q2 * u2.x, B = q1 * u1.y + q2 * u2.y; float iv = inversesqrt(max(max(dot(T, T), dot(B, B)), 1e-12));
    vec3 d = normalize(vec3(-sign(vW.x + 1.) * .45, .75, .48)); vec3 Np = normalize(T * iv * n.x + B * iv * n.y + N * n.z); c *= clamp(1. + 1.1 * (dot(Np, d) - dot(N, d)), .45, 1.5); }
  #endif
  J = pow(J, vec3(1.3)) * vec3(1.02, 1., .95); c *= J * wJ + L * wL;
  #ifdef DORE
  /* l'or poli : il renvoie la nef — le sol sombre en bas, la pierre claire, les hautes fenêtres, les lustres */
  { vec3 R = reflect(-V, N); float az = atan(R.x, R.z), h = R.y, A = dot(J * wJ + L * wL, vec3(.4)), f = .10 + .42 * smoothstep(-.55, .45, h) + .95 * bosse(h, .22, .72, .14) * pow(.5 + .5 * cos(az * 8.), 3.) + .75 * bosse(h, -.02, .16, .05) * pow(.5 + .5 * cos(az * 13. + 1.), 5.);
    f += 1.6 * pow(max(dot(R, normalize(vec3(-.45, .75, .5))), 0.), 24.) + .9 * pow(max(dot(R, normalize(vec3(.6, .35, .72))), 0.), 40.); float fr = pow(1. - max(dot(N, V), 0.), 4.); c = vC * vC * (.30 + .35 * vC) * A * 1.2 + mix(vC, vec3(1.), .25 * fr) * vC * A * f * 1.75; }
  #endif
  if (wJ > .2) c += vC * soleil(vW.x + 1., vW.y, -70. - vW.z, N) * wJ;
  #ifdef SOL
  { vec3 R = reflect(-V, N); float u = vW.x + 1., y = -70. - vW.z, F = .035 + .8 * pow(1. - max(dot(N, V), 0.), 4.), sg = R.x < 0. ? -1. : 1., ax = max(abs(R.x), .02); vec3 r = vec3(0.);
    float l = y < 55. ? 5.9 : 6.04, y0 = y < 55. ? 12.6 : 63.6;
    if (abs(u) < 6.6) { float t = (6.6 - sg * u) / ax, h = R.y * t, yy = y - R.z * t, k = abs(mod(yy - y0, l) - l * .5); r += vec3(.55, .62, .95) * bosse(h, 21.8, 29., 1.) * (1. - smoothstep(1.2, 2.3, k)) * 1.6 * step(12., yy); }
    { float t = (15.6 - sg * u) / ax, h = R.y * t, yy = y - R.z * t, k = abs(mod(yy - y0, l) - l * .5), a = (6.8 - sg * u) / ax, k2 = abs(mod(y - R.z * a - y0, l) - l * .5); r += vec3(.75, .55, .8) * bosse(h, 3.7, 8.8, .5) * (1. - smoothstep(1.1, 2., k)) * (abs(u) < 6.6 ? 1. - smoothstep(1.9, 2.5, k2) : 1.) * step(12., yy); }
    r *= wJ; { float t = 5.6 / max(R.y, .05); vec2 q = vec2(abs(u + R.x * t) - 7., abs(mod(y - R.z * t - y0, l) - l * .5)); r += vec3(1., .72, .4) * exp(-dot(q, q) * .9) * wL * 2.2; }
    r *= exp(-length(cameraPosition - vW) * .022); r *= smoothstep(.05, .30, abs(R.x)); c += min(r, vec3(1.2)) * F * (.55 + .6 * vC); }
  #endif
#endif
  gl_FragColor = vec4(c, 1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;
const SC_mat = {}, SC_dedans = (t, enc, verre, or) => { const k = verre ? "verre" + t : or ? "or" : t; if (SC_mat[k]) return SC_mat[k]; const M = SC_M[t] || [], D = verre ? { VERRE: 1, ...(t === "vitrail" && { PEINT: 1 }) } : { ...(M[0] && { CARTE: 1 }), ...(M[1] && { RELIEF: 1 }), ...((t === "dallage" || t === "dallage2") && { SOL: 1 }), ...(or && { DORE: 1 }) };
  return SC_mat[k] = new THREE.ShaderMaterial({ defines: D, uniforms: { ...SC_U, enc: { value: enc }, tC: { value: M[0] || null }, tN: { value: M[1] || null } }, vertexColors: true, side: THREE.DoubleSide, vertexShader: SC_VS, fragmentShader: SC_FS }); };
/* (10.429) les immeubles, travée par travée : chaque morceau (étage, balcon, devanture, boutique…) est répété ; près du regard, la version fine ; plus loin, la version simple ; ceux qui tournent le dos ne sont pas dessinés */
const SC_VITRE = () => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { nuit: { value: 0 }, base: { value: .2 } },
  vertexShader: `varying vec3 vN, vW; varying float vA; void main(){ mat4 m = modelMatrix;
#ifdef USE_INSTANCING
m = m * instanceMatrix;
#endif
vA = 0.;
#ifdef USE_INSTANCING_COLOR
vA = instanceColor.r;
#endif
vec4 w = m * vec4(position, 1.); vW = w.xyz; vN = normalize(mat3(m) * normal); gl_Position = projectionMatrix * viewMatrix * w; }`,
  fragmentShader: `uniform float nuit, base; varying vec3 vN, vW; varying float vA; void main(){ vec3 V = normalize(cameraPosition - vW), N = normalize(vN); if (dot(N, V) < 0.) N = -N; vec3 R = reflect(-V, N); float F = pow(1. - max(dot(N, V), 0.), 3.);
  float toits = .16 + .05 * step(.5, fract((vW.x + vW.z + R.x * 9. + R.z * 9.) * .11)); vec3 ciel = mix(vec3(.78, .80, .80), vec3(.30, .47, .70), smoothstep(.15, .9, R.y)), c = mix(vec3(.34, .31, .27), ciel, smoothstep(toits - .02, toits + .02, R.y)); float a = mix(base, .82, F);
  if (nuit > .5) { float l = step(.5, vA); c = mix(vec3(.05, .07, .13), vec3(1.25, .62, .17) * (.75 + .3 * fract(vA * 7.3)), l); a = mix(mix(base * .7, .7, F), .74, l); }
  gl_FragColor = vec4(c, a);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` });
/* (10.439) l'enduit et le moellon courent d'une travée à l'autre, sans se répéter : l'image suit la place de la pièce dans la rue */
const SC_ECH = { enduit: 3, moellon: 2.6 }, SC_suite = (M, tex) => { M.forEach((m, i) => { const E = SC_ECH[tex[i]]; if (!E || !m.map) return; const f0 = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { f0 && f0(s, r); s.vertexShader = s.vertexShader.replace("#include <uv_vertex>", `#include <uv_vertex>
#ifdef USE_INSTANCING
{ vec3 ax = instanceMatrix[0].xyz; float sx = length(ax), sy = length(instanceMatrix[1].xyz); vec2 dq = vec2(dot(instanceMatrix[3].xyz, ax / sx), instanceMatrix[3].y) / ${E.toFixed(2)};
vMapUv = vMapUv * vec2(sx, sy) + dq;
#ifdef USE_NORMALMAP
vNormalMapUv = vNormalMapUv * vec2(sx, sy) + dq;
#endif
}
#endif`); }; m.customProgramCacheKey = () => "suite" + E; }); return M; };
const SC_bati = (chemin, scene) => { const R = {}, LIBRE = /^(m_|if$|buis|arceau|q_par|q_bo|q_ec|q_es|parasol|passer|anneau|lum_|chem|dome|antenne|terrasson|t_|toit|coin_|r[zt]n?$|verre_l|lm$|ens$|p_|tente|lamb|mat|grille|amp|susp|pe\d|bac\d|pan\d|pliant|boitep|sp$|pm$|lap$|palis|cep|coteau|cour$|moul|abb|voie|gare|buto|verre_[ag])/, GEO = SC_P[chemin], tmp = new THREE.Vector3(), nuit = []; let vus = null, dernier = null;
  const P = (n, T, x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, col = 0xffffff) => { if (!GEO[n]) return; const m = new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)), new THREE.Vector3(sx, sy, sz)); if (T) m.premultiply(T); const e = m.elements, l = Math.hypot(e[8], e[10]) || 1; (R[n] = R[n] || []).push({ m, x: e[12], y: e[13], z: e[14], nx: e[8] / l, nz: e[10] / l, c: new THREE.Color(col) }); if (GEO[n + "o"]) P(n + "o", T, x, y, z, ry, sx, sy, sz); };   /* (« …o » : les dorures, les cuivres, les rideaux, sans la teinte) */
  const mur = o => { const M = SC_M.assise || []; return mur.m = mur.m || new THREE.MeshStandardMaterial({ map: M[0] || null, normalMap: M[1] || null, roughness: .93, color: 0xddd2ba }); };
  const bloc = (T, w, h, d, x, y, z, geo) => { let g = geo; if (!g) { g = new THREE.BoxGeometry(w, h, d); const uv = g.attributes.uv, D = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]]; for (let i = 0; i < 24; i++) uv.setXY(i, uv.getX(i) * D[i >> 2][0] / 2.625, uv.getY(i) * D[i >> 2][1] / 2.625); } const o = new THREE.Mesh(g, mur()); o.position.set(x, y, z); o.applyMatrix4(T); o.castShadow = o.receiveShadow = true; scene.add(o); return o; };
  const fin = () => { vus = []; for (const n in R) { const L = R[n], verre = n.startsWith("verre"), V = [];
      for (const s of ["", "_l"]) { if (!GEO[n + s]) continue; const b = SC_poser(chemin, n + s), mt = verre ? SC_VITRE() : SC_suite(b.material, GEO[n + s].tex), im = new THREE.InstancedMesh(b.geometry, mt, L.length); if (verre) { mt.uniforms.base.value = n === "verre_d" ? .10 : .24; if (n !== "verre_gare") nuit.push(v => { mt.uniforms.nuit.value = v; }); im.renderOrder = 2; }
        if (/^[bi]_/.test(n)) for (const q of mt) { q.emissive.set(0xffffff); if (q.map) q.emissiveMap = q.map; q.emissiveIntensity = .5; nuit.push(v => { q.emissiveIntensity = v ? .78 : .5; }); } else if (n.startsWith("lum")) for (const q of mt) { q.emissive.set(0xffd890); nuit.push(v => { q.emissiveIntensity = v ? 2.2 : .22; }); } else if (!verre) for (const [i, q] of mt.entries()) if (GEO[n + s].tex[i] === "toiles") { q.emissive.set(0xffffff); q.emissiveMap = q.map; nuit.push(v => { q.emissiveIntensity = v ? .16 : .34; }); } else nuit.push(v => { q.emissive.set(v ? 0xffb46a : 0xf2ebdc); q.emissiveIntensity = v ? (chemin === "montmartre/village" ? .05 : .10) : chemin === "paris/quais" ? .30 : .19; });   /* (le jour, la clarté du ciel jusque dans l'ombre) */
        im.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(L.length * 3), 3); im.count = 0; im.frustumCulled = false; im.receiveShadow = !verre; im.castShadow = false; im.userData.dyn = im.userData.feuillage = true; scene.add(im); V.push(im); }
      vus.push([n, L, V, LIBRE.test(n)]); } };
  /* à chaque image : ne refait le tri que si le regard a bougé */
  const maj = cam => { if (!vus || !cam) return; const p = cam.getWorldPosition(tmp).clone(), d = cam.getWorldDirection(new THREE.Vector3()); if (dernier && dernier.p.distanceToSquared(p) < 1 && dernier.d.dot(d) > .985) return; dernier = { p, d }; const RP = SC_leger ? 13 : 25;
    for (const [n, L, V, libre] of vus) { let a = 0, b = 0; const g = V[0].geometry, tri = (g.index ? g.index.count : g.attributes.position.count) / 3, RP2 = (/^(m_(font|metr|morr)|sp$|lap$|moul|abb|gare|voie)/.test(n) ? (SC_leger ? 32 : 48) : RP * (tri > 5000 ? .62 : 1)) ** 2;   /* (les morceaux les plus fouillés : de plus près seulement) */ const petit = n === "geran" || /^m_(banc|corb|ardo|tour|chev|pote)/.test(n) || /^(goutte|jard|gc[ab]|volet|volr|volc|cono|corno|lm|ens|cons|amp|susp|pe\d|bac|pliant|boitep|grille|palis)/.test(n) || n.startsWith("t_") || n === "antenne"; for (const q of L) { const dx = q.x - p.x, dy = q.y + 1.5 - p.y, dz = q.z - p.z, r2 = dx * dx + dy * dy + dz * dz; if (!libre && dx * q.nx + dz * q.nz > 1.2) continue; if (r2 > 200 && dx * d.x + dy * d.y + dz * d.z < .22 * Math.sqrt(r2)) continue; if (petit && r2 > 12000) continue;
        const pres = r2 < RP2 || !V[1]; if (r2 >= RP2 && !V[1] && n.endsWith("o")) continue; const im = V[pres ? 0 : 1], i = pres ? a++ : b++; q.m.toArray(im.instanceMatrix.array, i * 16); q.c.toArray(im.instanceColor.array, i * 3); }
      V.forEach((im, k) => { im.count = k ? b : a; im.visible = im.count > 0; im.instanceMatrix.needsUpdate = im.instanceColor.needsUpdate = true; }); } };
  const vide = () => { if (vus) for (const [, , V] of vus) for (const im of V) im.visible = false; dernier = null; };   /* (10.442 : à l'intérieur d'un monument, la ville n'est plus dessinée) */
  return { P, bloc, fin, maj, vide, nuit: v => nuit.forEach(f => f(v)) }; };
/* (10.431) un morceau qui bouge (un bateau) : ses parties fines de près, simples de loin ; « i_… » : l'intérieur et les feux, allumés le soir ; « verre_… » : les vitres */
const SC_monter = (chemin, noms, dp = SC_leger ? 26 : 48) => { const G = SC_P[chemin], C = SC_monter.c = SC_monter.c || {}, lod = new THREE.LOD(); for (const s of ["", "_l"]) { const g = new THREE.Group(); for (const n of noms) { if (!G[n + s]) continue; const b = SC_poser(chemin, n + s), k = n.startsWith("verre") ? "v" : n.startsWith("i_") ? "i" : "c" + G[n + s].tex.join(); if (!C[k]) { C[k] = k === "v" ? SC_VITRE() : b.material; if (k === "v") C.v.uniforms.base.value = .10; else for (const q of C[k]) q.emissive.set(0xf2ebdc); }
      b.material = C[k]; b.castShadow = k[0] === "c" && !SC_leger; b.receiveShadow = k !== "v"; if (k === "v") b.renderOrder = 2; g.add(b); } lod.addLevel(g, s ? dp : 0); } SC_monter.nuit(!!SC_monter.v); return lod; };
SC_monter.nuit = v => { SC_monter.v = v; const C = SC_monter.c || {}; for (const k in C) if (k[0] === "c") for (const q of C[k]) { q.emissive.set(v ? 0xffb46a : 0xf2ebdc); q.emissiveIntensity = v ? .07 : .19; } if (C.i) for (const q of C.i) { q.emissive.set(v ? 0xffdca0 : 0xf2ebdc); q.emissiveIntensity = v ? 1.05 : .24; } if (C.v) C.v.uniforms.nuit.value = v ? 1 : 0; };
const SC_LOTS = { rue: ["rue/porche"], notredame: ["notredame/facade", "notredame/corps", "notredame/square", "notredame/interieur", "notredame/meubles", "notredame/croix", "notredame/carrousel", "paris/haussmann", "paris/mobilier", "paris/bateaux", "paris/quais", "notredame/parvis", "notredame/foire", "paris/rue"], tertre: ["montmartre/sacrecoeur", "montmartre/cavaliers", "montmartre/butte", "paris/mobilier", "montmartre/village", "montmartre/tertre", "montmartre/reperes", "notredame/carrousel", "montmartre/funiculaire", "montmartre/plantes", ...(SC_leger ? [] : ["montmartre/sacrecoeur-l"])] }, SC_SOLS = { tertre: ["pave", "dalle", "bitume", "taille", "assise", "enduit"], notredame: ["pave", "dalle", "bitume", "taille", "assise"] };   // (les morceaux de chaque lieu)
({ a: f => !!SC_P[f], tex: n => SC_M[n], poser: SC_poser, bati: SC_bati, monter: SC_monter, charger: async f => { if (!SC_P[f]) await SC_charger(f); return SC_P[f]; }, U: SC_U, lot: async id => { for (const f of SC_LOTS[id]) if (!SC_P[f]) try { await SC_charger(f); } catch (e) { if (!f.endsWith("-l")) throw e; }   /* (la version de loin est un plus) */
  for (const t of SC_SOLS[id] || []) if (!SC_M[t]) SC_M[t] = await Promise.all([SC_img(t, true), SC_leger ? null : SC_img(t + "_n", false)]); } })
