// Service worker : permet d'installer l'appli (Android, iPhone, PC) et de l'ouvrir sans réseau.
// Les pages sont servies « réseau d'abord » (toujours la dernière version), les images « cache d'abord ».
// Le courrier et le registre (/api/) ne sont jamais mis en cache.
const CACHE = "caserne-nf-v1491";
const SHELL = ["/", "/images/garde.jpg", "/images/pierre.jpg", "/images/escaliers/brique.jpg", "/manifest.webmanifest", "/icons/icon-192.png"];

/* (10.577) Les gros fichiers (décors, images, code) restent sur l'appareil d'une mise à jour à l'autre : avant, chaque nouvelle version vidait tout, et tout le monde
   retéléchargeait des dizaines de mégaoctets. /empreintes.json (écrit à chaque publication par outils/empreintes.py) donne l'empreinte de chaque fichier :
   même empreinte → on garde celui de l'appareil ; empreinte changée → on ne redemande que celui-là. */
const GARDE = "caserne-garde";
let EMP = null;
const empreintes = () => EMP = EMP || caches.open(CACHE).then(async c => { let r = await c.match("/empreintes.json"); if (!r) { r = await fetch("/empreintes.json", { cache: "no-store" }); if (r.ok) await c.put("/empreintes.json", r.clone()); } return r.json(); }).catch(() => { setTimeout(() => { EMP = null; }, 15000); return {}; });   // (la liste n'est pas arrivée : on la redemandera)
/* (10.653) petite 4G : un fichier qui n'arrive pas est redemandé tout seul. Plus rien reçu pendant 20 s, ou coupure : on recommence, jusqu'à 5 fois, de plus en plus patiemment.
   Le même fichier demandé deux fois en même temps ne se télécharge qu'une fois. Rend { ok, status, type, b } */
const EN_COURS = new Map(), dodo = ms => new Promise(r => setTimeout(r, ms));
async function unEssai(req) { const ab = new AbortController(); let m = setTimeout(() => ab.abort(), 20000); const encore = () => { clearTimeout(m); m = setTimeout(() => ab.abort(), 20000); };
  try { const r = await fetch(req, { signal: ab.signal }); encore(); const P = []; if (r.body && r.body.getReader) { const l = r.body.getReader(); for (;;) { const { done, value } = await l.read(); if (done) break; P.push(value); encore(); } } else P.push(await r.arrayBuffer());
    return { ok: r.ok, status: r.status, type: r.headers.get("content-type") || "application/octet-stream", b: await new Blob(P).arrayBuffer() }; } finally { clearTimeout(m); } }
function solide(adresse, options) { let p = EN_COURS.get(adresse); if (p) return p;
  p = (async () => { for (let i = 0; ; i++) { try { const r = await unEssai(new Request(adresse, options)); if (r.status < 500 && r.status !== 429 || i >= 4) return r; } catch (e) { if (i >= 4) throw e; } await dodo([700, 2000, 4000, 8000][i] || 8000); } })();
  EN_COURS.set(adresse, p); const fini = () => EN_COURS.delete(adresse); p.then(fini, fini); return p; }
const reponse = r => new Response(r.status === 204 || r.status === 304 ? null : r.b, { status: r.status, headers: { "content-type": r.type, "content-length": String(r.b.byteLength) } });
const cleGarde = (chemin, h) => new Request(self.location.origin + chemin + "?e=" + h);
const empreinteDe = async b => [...new Uint8Array(await crypto.subtle.digest("SHA-256", b))].slice(0, 5).map(v => v.toString(16).padStart(2, "0")).join("");
async function garder(chemin, h, res) {   // (rangé seulement si c'est bien le fichier annoncé : pendant une mise à jour, le réseau peut encore rendre l'ancien)
  try { const b = res.b; if (await empreinteDe(b) !== h) return; await (await caches.open(GARDE)).put(cleGarde(chemin, h), new Response(b, { headers: { "content-type": res.type } })); } catch (e) {} }   // (plus de place sur l'appareil : tant pis, on fera sans)
/* préparer en douceur : la page donne une liste de fichiers (la prochaine carte), on les range un par un, sans gêner ce qui se charge */
let FILE = [], enFile = false;
async function vider() { if (enFile) return; enFile = true; try { const E = await empreintes(), c = await caches.open(GARDE); while (FILE.length) { const ch = FILE.shift(), h = E[ch]; if (!h || await c.match(cleGarde(ch, h))) continue; try { const r = await solide(self.location.origin + encodeURI(ch), { priority: "low" }); if (r.ok) await garder(ch, h, r); } catch (e) { FILE = []; } } } finally { enFile = false; } }
self.addEventListener("message", e => { if (e.data && e.data.t === "prevoir" && Array.isArray(e.data.f)) { FILE.push(...e.data.f.filter(u => typeof u === "string" && u[0] === "/").slice(0, 400)); e.waitUntil(vider()); } });

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all([c.addAll(SHELL), c.add(new Request("/empreintes.json", { cache: "no-store" })).catch(() => {})])).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== CACHE && k !== GARDE && !k.startsWith("caserne-videos")).map(k => caches.delete(k))))   // (les vidéos gardées sur l'appareil survivent aux mises à jour)
    .then(async () => { const E = await empreintes(); if (!Object.keys(E).length) return; const c = await caches.open(GARDE); for (const q of await c.keys()) { const u = new URL(q.url); if (E[u.pathname] !== u.searchParams.get("e")) await c.delete(q); } }).catch(() => {})   // (les fichiers changés ou disparus s'en vont)
    .then(() => self.clients.claim()));
});

self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin || url.pathname.startsWith("/api/") || url.pathname.startsWith("/videos/") || url.pathname === "/version.json" || e.request.headers.has("range") || url.pathname.endsWith(".mp3")) return;   // (les musiques : lues par morceaux par le navigateur, jamais par ici — un gros fichier faisait saccader les téléphones)   // (les vidéos : lues par morceaux, jamais mises en cache)

  if (e.request.mode === "navigate") {
    // seule la page d'accueil est gardée pour l'ouverture hors ligne (pas la page de la borne)
    if (url.pathname !== "/" && url.pathname !== "/index.html") return;
    /* (10.653) le réseau d'abord, mais pas plus de 6 secondes : ensuite la page gardée sur l'appareil s'ouvre (la mise à jour se fera toute seule plus tard) */
    e.respondWith((async () => { const c = await caches.open(CACHE), vue = await c.match("/"), res = fetch(e.request).then(async r => { if (r.ok) { const copie = r.clone(); e.waitUntil(c.put("/", copie).catch(() => {})); } return r; });
      if (!vue) return res.catch(() => caches.match("/").then(r => r || Response.error())); return Promise.race([res.then(r => r.ok ? r : vue).catch(() => vue), dodo(6000).then(() => vue)]); })());
    return;
  }
  if (url.pathname === "/empreintes.json") return;
  e.respondWith((async () => { const E = await empreintes(), h = E[url.pathname], v = url.searchParams.get("v");
    if (h && /^\d+\.\d{3}$/.test(v || "") && v !== E.v) return reponse(await solide(e.request.url));   // (la page est déjà à la nouvelle version, ce service worker pas encore : le code vient du réseau, jamais mélangé)
    if (h) { const c = await caches.open(GARDE).catch(() => null), vu = c && await c.match(cleGarde(url.pathname, h)).catch(() => null); if (vu) return vu;
      const res = await solide(url.origin + url.pathname); if (res.ok && res.status === 200) e.waitUntil(garder(url.pathname, h, res)); return reponse(res); }
    const hit = await caches.match(e.request); if (hit) return hit;
    const res = await fetch(e.request); if (res.ok) { const copie = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copie)).catch(() => {}); } return res; })());
});

// une notification arrive (courrier, mise à jour) : même appli fermée
self.addEventListener("push", e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (er) { d = { corps: e.data && e.data.text() }; }
  const appel = /^appel-/.test(d.tag || "");   // (un appel en hologramme : comme un vrai appel — deux boutons, et la notification reste jusqu'à la réponse)
  e.waitUntil(self.registration.showNotification(d.titre || "Caserne Nouvelle-France", { body: d.corps || "", icon: "/icons/icon-192.png", badge: "/icons/icon-192.png", tag: d.tag || undefined, renotify: !!d.tag, data: { url: d.url || "/" },
    ...(appel ? { requireInteraction: true, vibrate: [500, 250, 500, 250, 500, 250, 500], actions: [{ action: "decrocher", title: "✅ Décrocher" }, { action: "refuser", title: "Refuser" }] } : {}) }));
});
// toucher une notification (courrier du vaguemestre) : ouvre ou ramène l'appli
self.addEventListener("notificationclick", e => {
  e.notification.close();
  if (e.action === "refuser") return;   // (refuser : la notification disparaît ; l'appel s'arrête de lui-même)
  const dec = e.action === "decrocher";
  if (dec && e.notification.data && e.notification.data.url) e.notification.data.url += "&decrocher=1";
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(liste => {
    const ouverte = liste.find(c => new URL(c.url).origin === location.origin);
    const url = (e.notification.data && e.notification.data.url) || "/";
    if (url !== "/") {   // (un appel en hologramme : la page de l'hologramme déjà ouverte revient au premier plan — elle se rebranche et l'appel y sonne ; sinon on l'ouvre)
      const holo = liste.find(c => /\/holo(\.html)?(\?|$)/.test(new URL(c.url).pathname + new URL(c.url).search));
      if (holo) { if (dec) holo.postMessage({ t: "decrocher", id: new URL(url, location.origin).searchParams.get("appel") }); return holo.focus(); }
      return self.clients.openWindow(url); }
    return ouverte ? ouverte.focus() : self.clients.openWindow("/");
  }));
});
