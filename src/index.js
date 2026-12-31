// Caserne de la Nouvelle France : sert le site (dossier public/) et tient le registre de la caserne :
// numéros de laissez-passer (0001, 0002…), membres et courrier du vaguemestre.
// Le registre est un Durable Object : un seul exemplaire pour toute la caserne, donc deux
// inscriptions simultanées ne reçoivent jamais le même numéro.

import { DurableObject } from "cloudflare:workers";
// la caserne (la Matrice) fermée pour travaux : seul l'administrateur (badge 1) peut y entrer — la même chose dans public/index.html
const CASERNE_TRAVAUX = false;

const DOMAINE = "caserne-nf";
const QUALITES = ["fils du Garde", "fille du Garde", "épouse du Garde", "Gendarme"];

const texte = (v, max) => String(v ?? "").trim().slice(0, max);
const slug = v => texte(v, 40).normalize("NFD").replace(/[̀-ͯ]/g, "")
  .toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
const numero = n => String(n).padStart(4, "0");

// mots de passe et codes provisoires : jamais stockés en clair (PBKDF2, sel aléatoire)
const b64 = buf => btoa(String.fromCharCode(...new Uint8Array(buf)));
async function hacher(secret, sel = crypto.getRandomValues(new Uint8Array(16))) {
  const cle = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), "PBKDF2", false, ["deriveBits"]);
  const bits = await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt: sel, iterations: 100000 }, cle, 256);
  return `pbkdf2$${b64(sel)}$${b64(bits)}`;
}
async function verifier(secret, empreinte) {
  if (!empreinte || !secret) return false;
  const [, sel] = empreinte.split("$");
  return (await hacher(String(secret), Uint8Array.from(atob(sel), c => c.charCodeAt(0)))) === empreinte;
}
const codeProvisoire = () => String(crypto.getRandomValues(new Uint32Array(1))[0] % 1000000).padStart(6, "0");
const ESSAIS_MAX = 5, BLOCAGE_MIN = 15;

// photo d'identité : petite image JPEG réduite par l'appli (quelques dizaines de Ko)
const PHOTO_MAX = 400000;
// images partagées (bibliothèque, anecdotes) : JPEG réduit par l'appli, ≤ 1,5 Mo encodé
const IMAGE_MAX = 1500000;
const imageValide = v => typeof v === "string" && v.startsWith("data:image/jpeg;base64,") && v.length <= IMAGE_MAX ? v : null;
const photoValide = v => typeof v === "string" && v.startsWith("data:image/jpeg;base64,") && v.length <= PHOTO_MAX ? v : null;

// ce qu'on peut commenter ou retirer : type → table
const TABLES = { photo: "photos", anecdote: "anecdotes", publication: "publications" };

// escalier : une lettre de A à Z, sauf Q, T, U, V et W (ces escaliers n'existaient pas à la caserne) ; étage : 0 (rez-de-chaussée) à 7 (7 étages au plus)
const ESCALIERS = "ABCDEFGHIJKLMNOPRSXYZ";
const batValide = v => { const l = String(v || "").trim().toUpperCase(); return l.length === 1 && ESCALIERS.includes(l) ? l : null; };
const etageValide = v => { if (v === null || v === undefined || v === "") return null; const n = Number(v); return Number.isInteger(n) && n >= 0 && n <= 7 ? n : null; };
const LIEUX_MATRICE = ["notredame", "vosges", "champs", "rue", "quartier", "poste", "rex", "jouffroy", "verdeau", "vincent", "tabac", "bistrot", "boulangerie", "freetime", "macdo", "pizzahut", "mouchon", "caves", "dessous", "hante", "nuages", "pigalle", "moulinrouge", "memphis", "lamartine", "grande", "fetes", "cave", "etage", "mess", "z-rue", "z-grande", "z-fetes", "z-etage", "z-mess", "sh-rue", "sh-grande", "sh-fetes", "sh-etage", "sh-mess", "bttf-cour", "hv1955", "gb-cour", "gb-mess", "appart", "santacarla", "kingston", "tertre", "corbier"];
// l'Almanach des sports : les endroits où il peut traîner (jamais deux fois de suite au même)
const ALMANACH_PLACES = [["grande", -7.6, -8], ["grande", -4.6, 10], ["grande", 7.4, -11], ["grande", 1.4, -35], ["grande", 7.4, 7], ["grande", 4.4, -2], ["grande", -1.6, 13], ["grande", -7.6, 1], ["grande", 7.4, -32], ["grande", 10.4, 10]];   // (dans les cours de la caserne seulement : ni dans les bâtiments, ni dans la rue — tout le monde peut les trouver)
const REVEIL_APPART = [2, 3, 4];   // (10.574 : eux aussi se réveillent dans leur chambre)
const APPART_INVITES = [2, 3, 4, 11];   // (les badges invités dans l'appartement de l'escalier Z, en plus de l'administrateur ; la même liste dans index.html)
const universDe = id => id === "santacarla" ? "lb" : id === "kingston" ? "kf" : /^sh-/.test(id || "") ? "sh" : /^gb-/.test(id || "") ? "gb" : id === "bttf-cour" || id === "hv1955" ? "bttf" : null;   // (les univers : une personne à la fois)
/* les notifications (Web Push) : chiffrées pour chaque appareil (RFC 8291), signées par la caserne (VAPID, RFC 8292) — la clé de signature est créée par le registre lui-même et ne quitte jamais sa base */
const b64u = buf => { let t = ""; for (const c of new Uint8Array(buf)) t += String.fromCharCode(c); return btoa(t).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); };
const deB64u = s => { s = String(s).replace(/-/g, "+").replace(/_/g, "/"); s += "=".repeat((4 - s.length % 4) % 4); return Uint8Array.from(atob(s), c => c.charCodeAt(0)); };
const colle = (...a) => { const t = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let o = 0; for (const x of a) { t.set(x, o); o += x.length; } return t; };
// la voix (le micro) : on s'entend entre tous ceux qui l'ont allumé, dans le même monde — la caserne de 1990, ou celle de l'apocalypse (Resident Evil) ; pas dans les univers à une personne (Silent Hill…)
const salleVoix = l => !l ? null : l.startsWith("z-") ? "apo" : universDe(l) ? null : "1990";
const LIEUX_BTTF = ["bttf-cour", "hv1955", "kingston", "gb-cour", "gb-mess", "appart", "santacarla"];   // (et la cour et le mess de S.O.S. Fantômes, rien qu'à soi)   // (z- : la caserne de l'apocalypse)
const DITS_DUREE = 3600e3;   // les messages de la Matrice sont effacés au bout d'une heure
const MUSIQUE_MAX = 50 * 1024 * 1024, VIDEO_MAX = 150 * 1024 * 1024, DISCO_MAX = 2 * 1024 * 1024 * 1024;
const TELE_VIDEO_MAX = 300 * 1024 * 1024, TELE_MAX = 3 * 1024 * 1024 * 1024;   // (la télé du salon de l'appartement)
const PNJ_DEFAUT = {
  // (10.324) les gendarmes du poste de police, en tenue d'été des années 60
  100: { nom: "Cruchot", tenue: "gendarme60", couleur: "#c9b48e", bas: "#c4ae86", pieds: "#141414" }, 101: { nom: "Gerber", tenue: "gendarme60", couleur: "#c9b48e", bas: "#c4ae86", pieds: "#141414" }, 102: { nom: "Merlot", tenue: "gendarme60", couleur: "#c9b48e", bas: "#c4ae86", pieds: "#141414" },
  103: { nom: "Fougasse", tenue: "gendarme60", couleur: "#c9b48e", bas: "#c4ae86", pieds: "#141414" }, 104: { nom: "Berlicot", tenue: "gendarme60", couleur: "#c9b48e", bas: "#c4ae86", pieds: "#141414" }, 105: { nom: "Tricard", tenue: "gendarme60", couleur: "#c9b48e", bas: "#c4ae86", pieds: "#141414" },
  93: { nom: "Michael", tenue: "lbmichael", couleur: "#151312", bas: "#8aa2bc", pieds: "#b8b2a6", reglage: { devant: true } }, 94: { nom: "Michael vampire", tenue: "lbmichael", couleur: "#151312", bas: "#8aa2bc", pieds: "#b8b2a6", reglage: { devant: true } }, 89: { nom: "David vampire", tenue: "lbdavid", couleur: "#141414", bas: "#1a1a1e", pieds: "#0e0e0e", reglage: { devant: true } }, 90: { nom: "Paul vampire", tenue: "lbpaul", couleur: "#3e5070", bas: "#141416", pieds: "#0e0e0e", reglage: { devant: true } }, 91: { nom: "Marko vampire", tenue: "lbmarko", couleur: "#6a3a5a", bas: "#3a4a6a", pieds: "#0e0e0e", reglage: { devant: true } }, 92: { nom: "Dwayne vampire", tenue: "lbdwayne", couleur: "#2a2420", bas: "#1a1a1e", pieds: "#0e0e0e", reglage: { devant: true } }, 88: { nom: "Tim Cappello", tenue: "lbtim", couleur: "#d89a68", bas: "#141416", pieds: "#1a1a1a", reglage: { devant: true } }, 80: { nom: "Maman", tenue: "peignoir", couleur: "#d23c6c", bas: null, pieds: "#1c1c1e" }, 81: { nom: "Sam Emerson", tenue: "lbsam", couleur: "#ecd8a0", bas: "#4a6a9a", pieds: "#f2f2f2" , reglage: { devant: true, k: 1.3, dy: 6 } }, 82: { nom: "Edgar Frog", tenue: "lbedgar", couleur: "#5a6a3a", bas: "#4a4a3a", pieds: "#f2f2f2" , reglage: { devant: true, k: 1.3, dy: 6 } }, 83: { nom: "Alan Frog", tenue: "lbalan", couleur: "#8e8e8a", bas: "#4a6a9a", pieds: "#f2f2f2" , reglage: { devant: true, k: 1.3, dy: 6 } }, 84: { nom: "David", tenue: "lbdavid", couleur: "#141414", bas: "#1a1a1e", pieds: "#0e0e0e" , reglage: { devant: true } }, 85: { nom: "Paul", tenue: "lbpaul", couleur: "#3e5070", bas: "#141416", pieds: "#0e0e0e" , reglage: { devant: true } }, 86: { nom: "Marko", tenue: "lbmarko", couleur: "#6a3a5a", bas: "#3a4a6a", pieds: "#0e0e0e" , reglage: { devant: true } }, 87: { nom: "Dwayne", tenue: "lbdwayne", couleur: "#2a2420", bas: "#1a1a1e", pieds: "#0e0e0e" , reglage: { devant: true } }, 74: { nom: "Pyramid Head", tenue: "civil", couleur: "#555555", bas: null }, 75: { nom: "L'infirmière", tenue: "civil", couleur: "#555555", bas: null }, 76: { nom: "L'infirmière au tuyau", tenue: "civil", couleur: "#555555", bas: null }, 77: { nom: "Le monstre aux longs bras", tenue: "civil", couleur: "#555555", bas: null }, 78: { nom: "Le mannequin", tenue: "civil", couleur: "#555555", bas: null }, 79: { nom: "Le monstre sans bras", tenue: "civil", couleur: "#555555", bas: null }, 69: { nom: "James", tenue: "civil", couleur: "#56603c", bas: "#3a3f4a", pieds: "#2a2018" }, 70: { nom: "Eddie", tenue: "polo", couleur: "#2f5fa8", bas: "#3a3a40", pieds: "#2a2a2a" }, 71: { nom: "Angela", tenue: "civil", couleur: "#b8b2a4", bas: "#3a3530", pieds: "#1e1e1e" }, 72: { nom: "Maria", tenue: "jupe", couleur: "#a3243a", bas: null, pieds: "#1a1a1a" }, 73: { nom: "Lisa", tenue: "robe", couleur: "#ece8de", bas: null, pieds: "#9a1e24" }, 110: { nom: "Heather", tenue: "jupe", couleur: "#e8e2d4", bas: null, pieds: "#7a3e1e" }, 111: { nom: "Alessa", tenue: "jupe", couleur: "#6a3a22", bas: null, pieds: "#3a2e26" }, 68: { nom: "Le professeur de judo", tenue: "judogi", couleur: "#f4f2ec", bas: "#f4f2ec", pieds: null }, 63: { nom: "Le gendarme du porche", tenue: "garde", couleur: "#1c2541", bas: "#26324e", pieds: "#111111" }, 64: { nom: "Gendarme Leclerc", tenue: "garde", couleur: "#1c2541", bas: "#26324e", pieds: "#111111" },
  65: { nom: "Gendarme Moreau", tenue: "garde", couleur: "#1c2541", bas: "#26324e", pieds: "#111111" }, 66: { nom: "Gendarme Fabre", tenue: "garde", couleur: "#1c2541", bas: "#26324e", pieds: "#111111" }, 67: { nom: "Gendarme Girard", tenue: "garde", couleur: "#1c2541", bas: "#26324e", pieds: "#111111" },
  1: { nom: "Le chef de poste", tenue: "garde", couleur: "#1c2541", bas: null }, 2: { nom: "Manu", tenue: "polo", couleur: "#e8e2d6", bas: "#c8b48a" },
  3: { nom: "Mr Miner", tenue: "barman", couleur: "#efe8d2", bas: "#4a4636" },
  // (10.362) les trois sœurs de Sister Act, à Notre-Dame : la soliste, la petite rousse, la sœur du duo (leur tête et leur silhouette sur leur corps en 3D)
  106: { nom: "La soliste", tenue: "nonnesv", couleur: "#141418", bas: "#141418", pieds: "#3a2414" }, 107: { nom: "La petite rousse", tenue: "novice", couleur: "#f4f2ec", bas: "#141418", pieds: "#3a2414" }, 108: { nom: "La sœur du duo", tenue: "nonne", couleur: "#141418", bas: "#141418", pieds: "#3a2414" },
  114: { nom: "Docteur Loomis", tenue: "loomis", couleur: "#c9b07a", bas: "#5a3a22", pieds: "#3a2414" },   // (Halloween)
  115: { nom: "Le chef de poste", tenue: "tshirt", couleur: "#6b7a3a", bas: "#d8c49a", pieds: "#f4f4f2" },   // (10.138 : le chef de poste en vacances, au Corbier)
  112: { nom: "Le serveur Paulo", tenue: "barman", couleur: "#efe8d2", bas: "#4a4636", pieds: "#1a1a1a" }, 113: { nom: "Le serveur Momo", tenue: "barman", couleur: "#efe8d2", bas: "#4a4636", pieds: "#1a1a1a" },   // (les serveurs du mess)
  95: { nom: "Saïd", tenue: "eboueur", couleur: "#1f7a3a", bas: "#1f7a3a", pieds: "#1a1a1a" }, 96: { nom: "Julien", tenue: "eboueur", couleur: "#1f7a3a", bas: "#1f7a3a", pieds: "#1a1a1a" },   // (les éboueurs de la cour)
  98: { nom: "Le monsieur au chien", tenue: "tshirt", couleur: "#2f5fae", bas: "#3a3a40", pieds: "#2a1a12" },   // (rue des Messageries)
  97: { nom: "Le chef de poste", tenue: "barman", couleur: "#ffffff", bas: "#1d1d1f", pieds: "#1a1a1a" },   // (le barman du sous-sol, au bar des Goonies)
  4: { nom: "Le danseur Thriller", tenue: "thriller", couleur: "#c8102e", bas: "#c8102e", pieds: "#111111" },
  5: { nom: "Le zombie", tenue: "zombie", couleur: "#5d6168", bas: "#4a4d52", pieds: "#2a2522" }, 6: { nom: "La mariée", tenue: "mariee", couleur: "#f4f1ea", bas: null, pieds: "#e8e4da" },
  7: { nom: "Mr Hernandez", tenue: "hernandez", couleur: "#161616", bas: "#161616", pieds: "#f2f2f2" },
  8: { nom: "Robin Gibb", tenue: "beegees", couleur: "#c9b27c", bas: "#c9b27c", pieds: "#b89a5a" }, 9: { nom: "Barry Gibb", tenue: "beegees", couleur: "#c9b27c", bas: "#c9b27c", pieds: "#b89a5a" },
  10: { nom: "Maurice Gibb", tenue: "beegees", couleur: "#c9b27c", bas: "#c9b27c", pieds: "#b89a5a" },
  12: { nom: "Le cadavre au bonnet", tenue: "zombie", couleur: "#3b3f52", bas: "#3d3326", pieds: "#2a2522" }, 13: { nom: "L'homme à la chemise", tenue: "zombie", couleur: "#d9cfbd", bas: "#8ea6be", pieds: "#5a5650" },
  14: { nom: "Le policier zombie", tenue: "zombie", couleur: "#a9bfdc", bas: "#3e3a33", pieds: "#1e1e1e" }, 15: { nom: "Le chien zombie", tenue: "civil", couleur: "#555555", bas: null },
  17: { nom: "Nemesis", tenue: "nemesis", couleur: "#1a1a1c", bas: "#1a1a1c", pieds: "#111111" },
  16: { nom: "Robert Smith", tenue: "smith", couleur: "#141414", bas: "#141414", pieds: "#1a1a1a" },
  11: { nom: "John Travolta", tenue: "travolta", couleur: "#f4f1ea", bas: "#f4f1ea", pieds: "#1a1a1a" },
  18: { nom: "La batteuse", tenue: "batteuse", couleur: "#121214", bas: "#141416", pieds: "#1a1a1a" }, 19: { nom: "Le bassiste", tenue: "bassiste", couleur: "#2c2e31", bas: "#151517", pieds: "#1a1a1a" },
  20: { nom: "Le guitariste", tenue: "guitariste", couleur: "#151517", bas: "#151517", pieds: "#0e0e0e" },
  // les héros de Resident Evil (l'apocalypse) : on peut jouer l'un d'eux, ou en prendre deux comme équipiers
  21: { nom: "Claire Redfield", tenue: "rebecca", couleur: "#c8302a", bas: "#3c5a82", pieds: "#8a5a2a" }, 22: { nom: "Hunk", tenue: "leon", couleur: "#1c1d20", bas: "#18191b", pieds: "#0e0e0e" },
  23: { nom: "Barry Burton", tenue: "barry", couleur: "#9a9c8c", bas: "#66665f", pieds: "#5a3a22" }, 24: { nom: "Leon S. Kennedy", tenue: "leon", couleur: "#20242a", bas: "#1c1f24", pieds: "#111111" },
  25: { nom: "Albert Wesker", tenue: "wesker", couleur: "#2a3650", bas: "#141518", pieds: "#0f0f0f" }, 26: { nom: "Chris Redfield", tenue: "chris", couleur: "#c4c4ba", bas: "#56544a", pieds: "#161616" },
  // Depeche Mode : sur scène dès qu'une de leurs chansons passe
  27: { nom: "Martin Gore", tenue: "gore", couleur: "#111113", bas: "#141416", pieds: "#0e0e0e" }, 28: { nom: "Dave Gahan", tenue: "gahan", couleur: "#1a1a1d", bas: "#121214", pieds: "#0e0e0e" },
  29: { nom: "Andy Fletcher", tenue: "fletcher", couleur: "#141416", bas: "#141416", pieds: "#0e0e0e" },
  30: { nom: "Doc", tenue: "doc", couleur: "#f1efe6", bas: "#f1efe6", pieds: "#8a5a34" },
  // les habitants de Hill Valley en 1955
  31: { nom: "Marty McFly", tenue: "marty", couleur: "#5f86b8", bas: "#4a76ad", pieds: "#e2ddd2" }, 32: { nom: "Biff Tannen", tenue: "biff", couleur: "#c8201c", bas: "#1d2433", pieds: "#1a1a1a" },
  33: { nom: "Match", tenue: "skinhead", couleur: "#151517", bas: "#8a7a5a", pieds: "#1a1a1a" }, 34: { nom: "3-D", tenue: "troisd", couleur: "#e2e0d8", bas: "#3a3a3c", pieds: "#1a1a1a" },
  35: { nom: "Skinhead", tenue: "match", couleur: "#d9a520", bas: "#2a2a2e", pieds: "#1a1a1a" }, 36: { nom: "La dame à la robe à pois", tenue: "pois", couleur: "#e0455c", bas: null, pieds: "#f2f0ea" },
  37: { nom: "La dame à la jupe écossaise", tenue: "ecossaise", couleur: "#46543a", bas: null, pieds: "#c9932a" }, 38: { nom: "Le monsieur aux bretelles", tenue: "bretelles", couleur: "#f4f2ec", bas: "#6a5444", pieds: "#4a2414" },
  39: { nom: "Le serveur", tenue: "serveur", couleur: "#f4f2ec", bas: "#f2f2ee", pieds: "#f2f2f2" }, 40: { nom: "La serveuse", tenue: "serveuse", couleur: "#c8202a", bas: null, pieds: "#c8102e" },
  41: { nom: "Le monsieur au gilet", tenue: "gilet", couleur: "#f2f0ea", bas: "#2f3236", pieds: "#3a2414" }, 42: { nom: "Le garçon au blouson", tenue: "varsity", couleur: "#f2f2ee", bas: "#3c5a86", pieds: "#e8e8e8" },
  43: { nom: "Lou", tenue: "lou", couleur: "#ece4d2", bas: "#3a3a3c", pieds: "#1a1a1a" }, 44: { nom: "Goldie Wilson", tenue: "lou", couleur: "#e8e2d4", bas: "#3a3a3c", pieds: "#1a1a1a" },
  45: { nom: "Le pompiste", tenue: "pompiste", couleur: "#f2f0ea", bas: "#f0eee6", pieds: "#4a2c1a" },
  46: { nom: "Lorraine Baines", tenue: "lorraine", couleur: "#8a86c8", bas: null, pieds: "#f4f2ec" }, 47: { nom: "George McFly", tenue: "george", couleur: "#b4aaa4", bas: "#7a7c80", pieds: "#2a1a10" },
  // les héros de Resident Evil revenus en zombies (l'équipier tombé revient)
  48: { nom: "Rebecca zombie", tenue: "rebecca", couleur: "#55534f", bas: "#3d3f37", pieds: "#141414" }, 49: { nom: "Leon zombie", tenue: "leon", couleur: "#2e3b57", bas: "#2b3650", pieds: "#111111" },
  50: { nom: "Barry zombie", tenue: "barry", couleur: "#9a9c8c", bas: "#66665f", pieds: "#5a3a22" }, 51: { nom: "Leon zombie", tenue: "leon", couleur: "#4f7fa6", bas: null, pieds: "#151515" },
  52: { nom: "Wesker zombie", tenue: "wesker", couleur: "#2a3650", bas: "#141518", pieds: "#0f0f0f" }, 53: { nom: "Chris zombie", tenue: "chris", couleur: "#c4c4ba", bas: "#56544a", pieds: "#161616" },
  // Émile et Images, quand passe leur medley : le chanteur au micro, le batteur, le guitariste (qui chante aussi)
  54: { nom: "Le chanteur (Émile et Images)", tenue: "eichant", couleur: "#141416", bas: "#1c1c20", pieds: "#141414" }, 55: { nom: "Le batteur (Émile et Images)", tenue: "eibatterie", couleur: "#f4f4f2", bas: "#2c3240", pieds: "#1a1a1a" },
  56: { nom: "Le guitariste (Émile et Images)", tenue: "eiguitare", couleur: "#141416", bas: "#2a2c34", pieds: "#1a1a1a" },
  // les Village People, sur scène quand passe l'un de leurs tubes (YMCA…)
  57: { nom: "Le cowboy (Village People)", tenue: "vpcowboy", couleur: "#b8202a", bas: "#3d5a80", pieds: "#5a3418" }, 58: { nom: "L'ouvrier (Village People)", tenue: "vpouvrier", couleur: "#9ec0e2", bas: "#8fb0d8", pieds: "#6a4a2a" },
  59: { nom: "L'Indien (Village People)", tenue: "vpindien", couleur: "#b07a54", bas: "#8a5a3a", pieds: "#6a4428" }, 60: { nom: "Le soldat (Village People)", tenue: "vpsoldat", couleur: "#56603e", bas: "#4e5838", pieds: "#1a1a1a" },
  61: { nom: "Le policier (Village People)", tenue: "vpflic", couleur: "#f4f4f2", bas: "#d8ccb0", pieds: "#141414" }, 62: { nom: "Le motard (Village People)", tenue: "vpmotard", couleur: "#141416", bas: "#121214", pieds: "#0e0e0e" } };   // (le groupe de la scène de la salle des fêtes)
const idPNJ = id => (Number.isInteger(id) && id >= 1 && id <= 120) ? id : 1;   // (jusqu'à 120 : Heather, 110)
const TENUES_MATRICE = ["gendarme60", "lbmichael", "lbtim", "lbsam", "lbedgar", "lbalan", "lbdavid", "lbpaul", "lbmarko", "lbdwayne", "peignoir", "vpcowboy", "vpouvrier", "vpindien", "vpsoldat", "vpflic", "vpmotard", "eichant", "eibatterie", "eiguitare", "garde", "civil", "tshirt", "polo", "survet", "robe", "costume", "jupe", "robelongue", "tailleur", "chemisier", "salopette", "soie", "barman", "thriller", "zombie", "mariee", "hernandez", "beegees", "travolta", "smith", "nemesis", "batteuse", "bassiste", "guitariste", "rebecca", "leon", "barry", "jill", "wesker", "chris", "gore", "gahan", "fletcher", "doc", "marty", "biff", "match", "troisd", "skinhead", "pois", "ecossaise", "bretelles", "serveur", "serveuse", "gilet", "varsity", "lou", "pompiste", "lorraine", "george", "loomis"];
const hexa = (v, d) => /^#[0-9a-f]{6}$/i.test(v || "") ? v : d;
const texte_ = (v, max) => String(v ?? "").replace(/\s+/g, " ").trim().slice(0, max);
const MORCEAU = 1024 * 1024, JEU_MAX = 32 * 1024 * 1024;
// image d'une cartouche : une petite image JPEG/PNG/WebP déjà réduite par l'appli (300 Ko maximum)
function jaquette(v) {
  if (v == null || v === "") return null;
  if (typeof v !== "string" || !/^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/.test(v)) throw new Refus("Image invalide");
  if (v.length > 400000) throw new Refus("Image trop lourde");
  return v;
}

class Refus extends Error {
  constructor(message, status = 400) { super(message); this.status = status; }
}

export class Compteur extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    // la Matrice : le « ping » envoyé par chaque appli toutes les 25 s reçoit son « pong » sans réveiller le registre (la connexion ne s'endort pas sur les réseaux mobiles)
    try { ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('{"t":"ping"}', '{"t":"pong"}')); } catch (e) {}
    this.sql = ctx.storage.sql;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS membres (
      numero INTEGER PRIMARY KEY, nom TEXT, prenom TEXT, qualite TEXT, parent TEXT,
      email TEXT UNIQUE, token TEXT UNIQUE, cree TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS messages (
      id INTEGER PRIMARY KEY AUTOINCREMENT, de TEXT, a TEXT, sujet TEXT, texte TEXT,
      envoye TEXT, lu INTEGER DEFAULT 0)`);
    for (const col of ["chiffre TEXT"]) { try { this.sql.exec(`ALTER TABLE messages ADD COLUMN ${col}`); } catch (e) { /* déjà là */ } }
    // les appareils abonnés aux notifications (téléphones, PC) : un membre peut en avoir plusieurs
    this.sql.exec(`CREATE TABLE IF NOT EXISTS push (endpoint TEXT PRIMARY KEY, email TEXT, p256dh TEXT, auth TEXT, cree TEXT)`);
    // colonnes ajoutées avec la connexion (code provisoire puis mot de passe personnel)
    this.sql.exec(`CREATE TABLE IF NOT EXISTS images (id INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS photos (
      id INTEGER PRIMARY KEY AUTOINCREMENT, titre TEXT, theme TEXT, annee TEXT, image INTEGER, auteur TEXT, cree TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS anecdotes (
      id INTEGER PRIMARY KEY AUTOINCREMENT, titre TEXT, texte TEXT, image INTEGER, auteur TEXT, cree TEXT)`);
    // la borne de jeux (salle des fêtes) : fichiers découpés en morceaux de 1 Mo
    this.sql.exec(`CREATE TABLE IF NOT EXISTS jeux (id INTEGER PRIMARY KEY AUTOINCREMENT, titre TEXT, console TEXT, nom_fichier TEXT, taille INTEGER, morceaux INTEGER, complet INTEGER DEFAULT 0, cree TEXT)`);
    // la discothèque du DJ : musiques déposées par les anciens, en morceaux de 1 Mo
    // le flipper de la salle des fêtes : les parties jouées, pour le classement affiché au mur
    // (10.238) la galerie du peintre de Montmartre : le dernier croquis de chacun, accroché à son stand
    this.sql.exec(`CREATE TABLE IF NOT EXISTS portraits (numero INTEGER PRIMARY KEY, nom TEXT, img TEXT, cree TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS flipper_scores (id INTEGER PRIMARY KEY AUTOINCREMENT, numero INTEGER, nom TEXT, score INTEGER, cree TEXT)`);
    try { this.sql.exec("ALTER TABLE flipper_scores ADD COLUMN jeu TEXT DEFAULT 'flipper'"); } catch (e) { /* déjà là */ }   // flipper, flechettes
    this.sql.exec(`CREATE TABLE IF NOT EXISTS musiques (id INTEGER PRIMARY KEY AUTOINCREMENT, titre TEXT, artiste TEXT, auteur INTEGER, auteur_nom TEXT, type TEXT, taille INTEGER, morceaux INTEGER, complet INTEGER DEFAULT 0, duree REAL, cree TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS musiques_morceaux (m INTEGER, n INTEGER, data BLOB, PRIMARY KEY (m, n))`);
    // la télé du salon (l'appartement de l'escalier Z) : les vidéos que l'administrateur y met, une par chaîne, en morceaux de 1 Mo
    this.sql.exec(`CREATE TABLE IF NOT EXISTS reglages (cle TEXT PRIMARY KEY, valeur TEXT)`);   // (de petits réglages : l'appartement ouvert aux invités, son aménagement)
    this.sql.exec(`CREATE TABLE IF NOT EXISTS tele (id INTEGER PRIMARY KEY AUTOINCREMENT, titre TEXT, type TEXT, taille INTEGER, morceaux INTEGER, complet INTEGER DEFAULT 0, cree TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS tele_morceaux (v INTEGER, n INTEGER, data BLOB, PRIMARY KEY (v, n))`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS jeux_morceaux (jeu INTEGER, n INTEGER, data BLOB, PRIMARY KEY (jeu, n))`);
    // l'image collée sur la cartouche (jaquette réduite, en JPEG)
    try { this.sql.exec(`ALTER TABLE jeux ADD COLUMN jaquette TEXT`); } catch (e) { /* déjà là */ }
    // la Matrice : ce qui s'est dit dans chaque lieu (les 50 derniers), et les sanctions de l'administrateur
    this.sql.exec(`CREATE TABLE IF NOT EXISTS matrice_dits (id INTEGER PRIMARY KEY AUTOINCREMENT, lieu TEXT, numero INTEGER, nom TEXT, texte TEXT, cree TEXT)`);
    // le bonhomme du chef de poste (le père de l'administrateur), réglé par l'administrateur
    this.sql.exec(`CREATE TABLE IF NOT EXISTS pnj (id INTEGER PRIMARY KEY, nom TEXT, tenue TEXT, couleur TEXT, reglage TEXT, tete TEXT, v INTEGER DEFAULT 0)`);
    for (const col of ["bas TEXT", "pieds TEXT"]) { try { this.sql.exec(`ALTER TABLE pnj ADD COLUMN ${col}`); } catch (e) { /* déjà là */ } }
    this.sql.exec(`CREATE TABLE IF NOT EXISTS matrice_sanctions (numero INTEGER PRIMARY KEY, muet_jusqua TEXT, exclu_jusqua TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS signalements (
      id INTEGER PRIMARY KEY AUTOINCREMENT, auteur TEXT, categorie TEXT, texte TEXT, appareil TEXT, cree TEXT, lu INTEGER DEFAULT 0, traite INTEGER DEFAULT 0)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS publications (
      id INTEGER PRIMARY KEY AUTOINCREMENT, texte TEXT, image INTEGER, auteur TEXT, cree TEXT)`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS aimes (publication INTEGER, auteur TEXT, PRIMARY KEY (publication, auteur))`);
    this.sql.exec(`CREATE TABLE IF NOT EXISTS commentaires (
      id INTEGER PRIMARY KEY AUTOINCREMENT, cible TEXT, cible_id INTEGER, texte TEXT, auteur TEXT, cree TEXT)`);
    for (const col of ["code_hash TEXT", "mdp_hash TEXT", "setup TEXT", "essais INTEGER DEFAULT 0", "bloque_jusqua TEXT", "admin INTEGER DEFAULT 0", "photo TEXT",
      // chiffrement de bout en bout du courrier : clé publique, clé privée verrouillée par le code de liaison
      "cle_pub TEXT", "cle_privee TEXT", "liaison_hash TEXT",
      // validation des inscriptions par l'administrateur (les comptes déjà là restent validés)
      "statut TEXT DEFAULT 'valide'", "motif TEXT", "decide TEXT",
      // l'escalier (lettre A à Z) et l'étage où l'ancien a vécu ses meilleurs moments
      "bat TEXT", "etage INTEGER",
      // le bonhomme de la Matrice : tenue, couleur, tête détourée (PNG), version (pour le cache)
      "av_tenue TEXT", "av_couleur TEXT", "av_tete TEXT", "av_v INTEGER DEFAULT 0", "av_reglage TEXT", "av_bas TEXT", "av_pieds TEXT",
      // le personnage en vrai 3D : la tenue choisie, ses couleurs, l'écusson (une image) et sa place
      "av3 TEXT",
      // compte créé par l'administrateur, dont le mot de passe n'a pas encore été changé par son titulaire
      "cree_admin INTEGER DEFAULT 0",
      // la dernière fois que l'appli du membre a donné signe de vie (pour « en ce moment à la caserne »)
      "vu TEXT"]) {
      try { this.sql.exec(`ALTER TABLE membres ADD COLUMN ${col}`); } catch (e) { /* déjà là */ }
    }
  }

  /* ----- Administrateur -----
     Un seul administrateur : prénom et nom dans la configuration (ADMIN_PRENOM, ADMIN_NOM),
     mot de passe dans un secret Cloudflare (ADMIN_MOT_DE_PASSE), jamais dans le code. */
  estNomAdmin(prenom, nom) {
    const e = this.env;
    return !!(e.ADMIN_PRENOM && e.ADMIN_NOM && slug(prenom) === slug(e.ADMIN_PRENOM) && slug(nom) === slug(e.ADMIN_NOM));
  }
  async estAdmin(token) {
    if (!token) return false;
    if (((await this.ctx.storage.get("admin_sessions")) || []).includes(token)) return true;
    return !!this.sql.exec("SELECT 1 FROM membres WHERE token = ? AND admin = 1", token).toArray().length;
  }
  async exigerAdmin(token) {
    if (!(await this.estAdmin(token))) throw new Refus("Réservé à l'administrateur", 403);
  }
  async connexionAdmin(secret) {
    const attendu = this.env.ADMIN_MOT_DE_PASSE;
    // secret pas encore créé dans Cloudflare : on le dit, et on ne compte pas l'essai
    if (!attendu) throw new Refus("Connexion administrateur pas encore configurée (secret ADMIN_MOT_DE_PASSE manquant)", 503);
    const bloque = await this.ctx.storage.get("admin_bloque_v2");
    if (bloque && new Date(bloque) > new Date()) throw new Refus(`Trop d'essais : réessayez dans ${BLOCAGE_MIN} minutes`, 429);
    const a = new TextEncoder().encode(String(secret || "")), b = new TextEncoder().encode(String(attendu || ""));
    const ok = !!attendu && a.byteLength === b.byteLength && crypto.subtle.timingSafeEqual(a, b);
    if (!ok) {
      const essais = ((await this.ctx.storage.get("admin_essais_v2")) || 0) + 1;
      if (essais >= ESSAIS_MAX) {
        await this.ctx.storage.put("admin_bloque_v2", new Date(Date.now() + BLOCAGE_MIN * 60000).toISOString());
        await this.ctx.storage.put("admin_essais_v2", 0);
      } else await this.ctx.storage.put("admin_essais_v2", essais);
      throw new Refus("Prénom, nom ou mot de passe incorrect", 401);
    }
    await this.ctx.storage.put("admin_essais_v2", 0);
    // anciens compteurs (avant la v2) : on fait le ménage
    await this.ctx.storage.delete(["admin_bloque", "admin_essais"]);
    const m = this.sql.exec("SELECT * FROM membres WHERE admin = 1").toArray()[0];
    if (m) return { token: m.token, moi: this.public(m) };
    // pas encore de laissez-passer : session d'administrateur, il le fera au poste de police
    const token = "adm-" + crypto.randomUUID();
    const sessions = ((await this.ctx.storage.get("admin_sessions")) || []).slice(-4);
    await this.ctx.storage.put("admin_sessions", [...sessions, token]);
    return { token, moi: { admin: true, prenom: this.env.ADMIN_PRENOM, nom: String(this.env.ADMIN_NOM).toUpperCase(), numero: null, email: null } };
  }

  async supprimer(token, num) {
    await this.exigerAdmin(token);
    const m = this.sql.exec("SELECT * FROM membres WHERE numero = ?", Number(num)).toArray()[0];
    if (!m) throw new Refus("Membre introuvable", 404);
    if (m.admin) throw new Refus("Le compte de l'administrateur ne peut pas être supprimé");
    this.sql.exec("DELETE FROM messages WHERE de = ? OR a = ?", m.email, m.email);
    for (const [type, table] of Object.entries(TABLES)) {
      for (const x of this.sql.exec(`SELECT id, image FROM ${table} WHERE auteur = ?`, m.email).toArray()) {
        if (x.image) this.sql.exec("DELETE FROM images WHERE id = ?", x.image);
        this.sql.exec("DELETE FROM commentaires WHERE cible = ? AND cible_id = ?", type, x.id);
      }
      this.sql.exec(`DELETE FROM ${table} WHERE auteur = ?`, m.email);
    }
    this.sql.exec("DELETE FROM commentaires WHERE auteur = ?", m.email);
    this.sql.exec("DELETE FROM aimes WHERE auteur = ? OR publication NOT IN (SELECT id FROM publications)", m.email);
    this.sql.exec("DELETE FROM portraits WHERE numero = ?", m.numero);   // (son croquis quitte la galerie du peintre)
    this.sql.exec("DELETE FROM membres WHERE numero = ?", m.numero);
    return { ok: true };
  }

  async inscrire(fiche, token) {
    const nom = texte(fiche.nom, 40).toUpperCase(), prenom = texte(fiche.prenom, 40);
    if (!slug(nom) || !slug(prenom)) throw new Refus("Nom et prénom obligatoires");
    const admin = this.estNomAdmin(prenom, nom);
    if (admin && !(await this.estAdmin(token))) throw new Refus("Ce nom est réservé à l'administrateur : connectez-vous d'abord", 403);
    if (admin && this.sql.exec("SELECT 1 FROM membres WHERE admin = 1").toArray().length) throw new Refus("L'administrateur a déjà son laissez-passer");
    const qualite = QUALITES.includes(fiche.qualite) ? fiche.qualite : QUALITES[0];
    const parent = qualite === "Gendarme" ? nom : texte(fiche.parent, 40).toUpperCase() || nom;
    const bat = batValide(fiche.bat), etage = bat ? etageValide(fiche.etage) : null;

    const n = ((await this.ctx.storage.get("dernier")) || 0) + 1;
    await this.ctx.storage.put("dernier", n);

    let email = `${slug(prenom)}.${slug(nom)}@${DOMAINE}`;
    if (this.sql.exec("SELECT 1 FROM membres WHERE email = ?", email).toArray().length) {
      email = `${slug(prenom)}.${slug(nom)}.${numero(n)}@${DOMAINE}`;
    }
    if (admin) {
      // l'administrateur se connecte avec son propre mot de passe : pas de code provisoire
      const jeton = crypto.randomUUID();
      this.sql.exec(`INSERT INTO membres (numero, nom, prenom, qualite, parent, email, token, cree, admin, photo, bat, etage)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?, ?)`, n, nom, prenom, qualite, parent, email, jeton, new Date().toISOString(), photoValide(fiche.photo), bat, etage);
      await this.ctx.storage.delete("admin_sessions");
      return { token: jeton, moi: { numero: numero(n), email, nom, prenom, qualite, parent, bat, etage, admin: true, a_photo: !!photoValide(fiche.photo), cree: new Date().toISOString() } };
    }
    const code = codeProvisoire();
    this.sql.exec(`INSERT INTO membres (numero, nom, prenom, qualite, parent, email, token, cree, code_hash, photo, statut, bat, etage)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'attente', ?, ?)`,
      n, nom, prenom, qualite, parent, email, crypto.randomUUID(), new Date().toISOString(), await hacher(code), photoValide(fiche.photo), bat, etage);
    // le code provisoire n'est donné qu'une fois, ici ; il sert à la première connexion
    return { numero: numero(n), email, code, nom, prenom, qualite, parent, bat, etage, a_photo: !!photoValide(fiche.photo), cree: new Date().toISOString() };
  }

  // Connexion : prénom + nom + mot de passe (ou code provisoire à la première connexion)
  async connexion({ prenom, nom, secret }) {
    if (this.estNomAdmin(prenom, nom)) return this.connexionAdmin(secret);
    const p = slug(prenom), n = slug(nom), maintenant = new Date();
    const candidats = this.sql.exec("SELECT * FROM membres").toArray().filter(m => slug(m.prenom) === p && slug(m.nom) === n);
    for (const m of candidats) {
      if (m.bloque_jusqua && new Date(m.bloque_jusqua) > maintenant) {
        throw new Refus(`Trop d'essais : réessayez dans ${BLOCAGE_MIN} minutes`, 429);
      }
    }
    for (const m of candidats) {
      if (m.mdp_hash && await verifier(secret, m.mdp_hash)) {
        this.sql.exec("UPDATE membres SET essais = 0, bloque_jusqua = NULL WHERE numero = ?", m.numero);
        return { token: m.token, moi: this.public(m) };
      }
      if (!m.mdp_hash && await verifier(secret, m.code_hash)) {
        const setup = crypto.randomUUID();
        this.sql.exec("UPDATE membres SET setup = ?, essais = 0, bloque_jusqua = NULL WHERE numero = ?", setup, m.numero);
        return { etape: "mot-de-passe", setup, prenom: m.prenom };
      }
    }
    for (const m of candidats) {
      const essais = (m.essais || 0) + 1;
      if (essais >= ESSAIS_MAX) {
        this.sql.exec("UPDATE membres SET essais = 0, bloque_jusqua = ? WHERE numero = ?",
          new Date(maintenant.getTime() + BLOCAGE_MIN * 60000).toISOString(), m.numero);
      } else this.sql.exec("UPDATE membres SET essais = ? WHERE numero = ?", essais, m.numero);
    }
    throw new Refus("Prénom, nom ou mot de passe incorrect", 401);
  }

  // Après le code provisoire : chacun choisit SON mot de passe
  async motDePasse({ setup, motdepasse }) {
    const m = setup && this.sql.exec("SELECT * FROM membres WHERE setup = ?", setup).toArray()[0];
    if (!m) throw new Refus("Session expirée : reconnectez-vous avec votre code provisoire", 401);
    const mdp = String(motdepasse || "");
    if (mdp.length < 8) throw new Refus("Le mot de passe doit faire au moins 8 caractères");
    const token = crypto.randomUUID();
    this.sql.exec("UPDATE membres SET mdp_hash = ?, code_hash = NULL, setup = NULL, token = ? WHERE numero = ?",
      await hacher(mdp), token, m.numero);
    return { token, moi: this.public(m) };
  }

  public(m) {
    return { numero: numero(m.numero), nom: m.nom, prenom: m.prenom, qualite: m.qualite, parent: m.parent, email: m.email,
      admin: !!m.admin, cree: m.cree, a_photo: m.a_photo !== undefined ? !!m.a_photo : !!m.photo,
      statut: m.statut || "valide", motif: m.motif || null, bat: m.bat || null, etage: m.etage ?? null, cree_admin: !!m.cree_admin };
  }

  // réservé aux anciens connectés (ou à l'administrateur avant son laissez-passer)
  async verifierAcces(token) {
    if (await this.estAdmin(token)) return;
    this.moi(token);
  }

  async membres(token) {
    await this.verifierAcces(token);
    const fr = new Intl.Collator("fr", { sensitivity: "base" });
    return this.sql.exec("SELECT numero, nom, prenom, qualite, parent, email, cree, admin, photo IS NOT NULL AS a_photo, cle_pub, bat, etage FROM membres WHERE statut IS NULL OR statut = 'valide'")
      .toArray().map(m => ({ ...m, numero: numero(m.numero), admin: !!m.admin, a_photo: !!m.a_photo }))
      .sort((a, b) => fr.compare(a.nom, b.nom) || fr.compare(a.prenom, b.prenom));
  }

  async photo(token, num) {
    // chacun voit sa propre photo, même en attente de validation
    let soi = false; try { soi = Number(this.moi(token, { tous: true }).numero) === Number(num); } catch (e) {}
    if (!soi) await this.verifierAcces(token);
    const m = this.sql.exec("SELECT photo FROM membres WHERE numero = ?", Number(num)).toArray()[0];
    return m && m.photo || null;
  }

  /* ----- La Matrice : le bonhomme ----- */
  // les personnages qui vivent seuls dans la Matrice : 1 = le chef de poste, 2 = Manu, le DJ, 3 = Mr Miner, le barman (réglés par l'administrateur)
  infoPNJ(token, id = 1) {
    this.moi(token); id = idPNJ(id);
    const D = PNJ_DEFAUT[id], p = this.sql.exec("SELECT nom, tenue, couleur, bas, pieds, reglage, tete IS NOT NULL AS a_tete, v FROM pnj WHERE id = ?", id).toArray()[0];
    let reglage = null; try { reglage = p && JSON.parse(p.reglage); } catch (e) {}
    return { id, nom: (p && p.nom) || D.nom, tenue: (p && p.tenue) || D.tenue, couleur: (p && p.couleur) || D.couleur, bas: (p && p.bas) || D.bas, pieds: (p && p.pieds) || D.pieds || null, reglage: reglage || D.reglage || null, tete_v: p && p.a_tete ? p.v : 0 };
  }
  tetePNJ(token, id = 1) { this.moi(token); const p = this.sql.exec("SELECT tete FROM pnj WHERE id = ?", idPNJ(id)).toArray()[0]; return p && p.tete; }
  async changerPNJ(token, x, id = 1) {
    await this.exigerAdmin(token); id = idPNJ(id); const D = PNJ_DEFAUT[id];
    const tenue = TENUES_MATRICE.includes(x.tenue) ? x.tenue : D.tenue, couleur = /^#[0-9a-f]{6}$/i.test(x.couleur || "") ? x.couleur : D.couleur;
    const nom = texte(x.nom, 40) || D.nom;
    const borne = (v, a, b, d) => { const n = Number(v); return Number.isFinite(n) ? Math.max(a, Math.min(b, n)) : d; };
    const R = x.reglage || {}, reglage = JSON.stringify({ k: borne(R.k, .4, 2.5, 1), dx: borne(R.dx, -80, 80, 0), dy: borne(R.dy, -80, 80, 0), r: borne(R.r, -45, 45, 0), l: borne(R.l, id >= 74 ? .5 : .7, 1.6, 1), h: borne(R.h, id >= 74 ? .5 : .75, id >= 74 ? 2 : 1.3, 1), ...(R.devant ? { devant: true } : {}) });   // (les monstres de Silent Hill : de la moitié au double)
    if (!this.sql.exec("SELECT 1 FROM pnj WHERE id = ?", id).toArray().length) this.sql.exec("INSERT INTO pnj (id, v) VALUES (?, 0)", id);
    this.sql.exec("UPDATE pnj SET nom = ?, tenue = ?, couleur = ?, bas = ?, pieds = ?, reglage = ?, v = v + 1 WHERE id = ?", nom, tenue, couleur, hexa(x.bas, null), hexa(x.pieds, null), reglage, id);
    if (x.tete === null) this.sql.exec("UPDATE pnj SET tete = NULL WHERE id = ?", id);
    else if (x.tete !== undefined) {
      if (typeof x.tete !== "string" || !/^data:image\/png;base64,[A-Za-z0-9+/=]+$/.test(x.tete) || x.tete.length > 200000) throw new Refus("Tête invalide ou trop lourde");
      this.sql.exec("UPDATE pnj SET tete = ? WHERE id = ?", x.tete, id);
    }
    const info = this.infoPNJ(token, id), t = JSON.stringify({ t: "pnj", p: info });
    for (const ws of this.ctx.getWebSockets()) { try { ws.send(t); } catch (e) {} }
    return info;
  }

  async changerAvatar(token, x) {
    const moi = this.moi(token);
    const TENUES_MEMBRE = ["garde", "civil", "tshirt", "polo", "survet", "robe", "costume", "jupe", "robelongue", "peignoir", "tailleur", "chemisier", "salopette", "soie"];   // (les tenues des personnages : l'administrateur seul ; on garde celle qu'il a déjà)
    const avant = this.sql.exec("SELECT av_tenue FROM membres WHERE token = ?", token).toArray()[0];
    const tenue = TENUES_MATRICE.includes(x.tenue) && (moi.admin || TENUES_MEMBRE.includes(x.tenue) || (avant && avant.av_tenue === x.tenue)) ? x.tenue : "civil";
    const couleur = /^#[0-9a-f]{6}$/i.test(x.couleur || "") ? x.couleur : "#22324f";
    const borne = (v, a, b, d) => { const n = Number(v); return Number.isFinite(n) ? Math.max(a, Math.min(b, n)) : d; };
    const R = x.reglage || {}, reglage = JSON.stringify({ k: borne(R.k, .4, 2.5, 1), dx: borne(R.dx, -80, 80, 0), dy: borne(R.dy, -80, 80, 0), r: borne(R.r, -45, 45, 0), l: borne(R.l, .7, 1.6, 1), h: borne(R.h, .75, 1.3, 1), ...(R.devant ? { devant: true } : {}) });
    let tete;
    if (x.tete === null) tete = null;
    else if (x.tete !== undefined) {
      if (typeof x.tete !== "string" || !/^data:image\/png;base64,[A-Za-z0-9+/=]+$/.test(x.tete) || x.tete.length > 200000) throw new Refus("Tête invalide ou trop lourde");
      tete = x.tete;
    }
    this.sql.exec("UPDATE membres SET av_bas = ?, av_pieds = ? WHERE email = ?", hexa(x.bas, null), hexa(x.pieds, null), moi.email);
    if (tete === undefined) this.sql.exec("UPDATE membres SET av_tenue = ?, av_couleur = ?, av_reglage = ?, av_v = COALESCE(av_v, 0) + 1 WHERE email = ?", tenue, couleur, reglage, moi.email);
    else this.sql.exec("UPDATE membres SET av_tenue = ?, av_couleur = ?, av_reglage = ?, av_tete = ?, av_v = COALESCE(av_v, 0) + 1 WHERE email = ?", tenue, couleur, reglage, tete, moi.email);
    const p = this.personneMatrice(moi.numero);
    // ceux qui sont dans la Matrice voient tout de suite le nouveau bonhomme
    for (const ws of this.ctx.getWebSockets()) { const a = ws.deserializeAttachment(); if (a && a.numero === p.numero) { Object.assign(a, { tenue: p.tenue, couleur: p.couleur, bas: p.bas, pieds: p.pieds, tete_v: p.tete_v, reglage: p.reglage }); ws.serializeAttachment(a); if (a.lieu) this.diffuser(a.lieu, { t: "avatar", p: this.publicMatrice(a) }); } }
    return { ok: true, tenue: p.tenue, couleur: p.couleur, bas: p.bas, pieds: p.pieds, tete_v: p.tete_v, reglage: p.reglage };
  }
  // le personnage 3D : la tenue (parmi celles préparées pour ce membre), trois couleurs, l'écusson (PNG) sur la poitrine ou le dos
  async changerAv3(token, x) { const moi = this.moi(token);
    if (![1, 2, 3, 4].includes(Number(moi.numero))) throw new Refus("Pas de personnage 3D pour ce laissez-passer", 403);   // (10.568 : 0002, 0003 et 0004 peuvent choisir leur personnage enfant)
    const hx = v => /^#[0-9a-f]{6}$/i.test(v || "") ? v : null, C = x.couleurs || {};
    const nb = (v, a, z) => Number.isInteger(v) && v >= a && v <= z ? v : null;
    const a = { v: 2, t: typeof x.t === "string" && /^[a-z0-9-]{1,30}$/.test(x.t) ? x.t : null, c: { haut: hx(C.haut), bas: hx(C.bas), pieds: hx(C.pieds) }, taille: nb(x.taille, 100, 210), poids: nb(x.poids, 40, 160) };
    this.sql.exec("UPDATE membres SET av3 = ? WHERE email = ?", JSON.stringify(a), moi.email);
    const p = this.personneMatrice(moi.numero);
    for (const ws of this.ctx.getWebSockets()) { const b = ws.deserializeAttachment(); if (b && b.numero === p.numero) { b.av3 = p.av3; ws.serializeAttachment(b); if (b.lieu) this.diffuser(b.lieu, { t: "avatar", p: this.publicMatrice(b) }); } }
    return p.av3; }
  monAvatar(token) { const moi = this.moi(token); const p = this.personneMatrice(moi.numero); return { tenue: p.tenue, couleur: p.couleur, bas: p.bas, pieds: p.pieds, tete_v: p.tete_v, reglage: p.reglage, fait: p.fait, av3: p.av3 }; }
  teteAvatar(token, num) {
    this.moi(token);
    const m = this.sql.exec("SELECT av_tete FROM membres WHERE numero = ?", Number(num)).toArray()[0];
    return m && m.av_tete;
  }
  personneMatrice(num) {
    const m = this.sql.exec("SELECT numero, prenom, nom, admin, av_tenue, av_couleur, av_tete IS NOT NULL AS a_tete, av_v, av_reglage, av_bas, av_pieds, av3 FROM membres WHERE numero = ?", Number(num)).toArray()[0];
    return { numero: m.numero, nom: m.prenom, initiales: ((m.prenom[0] || "") + (m.nom[0] || "")).toUpperCase(), admin: !!m.admin,
      tenue: m.av_tenue || "civil", couleur: m.av_couleur || "#22324f", bas: m.av_bas || null, pieds: m.av_pieds || null, tete_v: m.a_tete ? (m.av_v || 1) : 0, fait: (m.av_v || 0) > 0, reglage: (() => { try { return JSON.parse(m.av_reglage) || null; } catch (e) { return null; } })(),
      av3: (() => { let a = null; try { a = JSON.parse(m.av3) || null; } catch (e) {} return [1, 2, 3, 4].includes(Number(m.numero)) && !(a && a.v >= 2) ? { t: "enfant", c: {} } : a; })() };   // (10.574 : 0001 à 0004 jouent par défaut avec leur personnage enfant ; un choix fait depuis dans « Mon personnage 3D » porte v = 2 et l'emporte)
  }
  publicMatrice(a) { return { av3: a.av3 || null, joue: a.joue || null, absent: !!a.absent, vespa: !!a.vespa, vehic: a.vehic || null, numero: a.numero, nom: a.nom, initiales: a.initiales, admin: a.admin, tenue: a.tenue, couleur: a.couleur, bas: a.bas, pieds: a.pieds, tete_v: a.tete_v, reglage: a.reglage, danse: ["disco", "charleston", "madison", "thriller", "saut"].includes(a.danse) ? a.danse : a.danse ? "balance" : false, perso: a.perso || null, assis: Number.isInteger(a.assis) ? a.assis : null, installe: a.installe || null, slow: a.slow || null, x: a.x, z: a.z }; }
  // le slow à deux : on libère les deux danseurs (départ, changement de lieu, « arrêter »)
  finirSlow(ws, a) {
    if (!a.slow) return; const autre = a.slow, lieu = a.lieu; a.slow = null; try { ws.serializeAttachment(a); } catch (e) {}
    for (const w of this.ctx.getWebSockets()) { const b = w.deserializeAttachment(); if (b && b.numero === autre && b.slow === a.numero) { b.slow = null; w.serializeAttachment(b); } }
    if (lieu) this.diffuser(lieu, { t: "slow_fin", a: a.numero, b: autre });
  }

  /* ----- La Matrice : présence en direct (WebSocket, mise en veille possible) ----- */
  async fetch(request) {
    const url = new URL(request.url);
    if (request.headers.get("Upgrade") !== "websocket") return new Response("WebSocket attendu", { status: 426 });
    let moi;
    try { moi = this.moi(url.searchParams.get("t") || ""); } catch (e) { return new Response(e.message, { status: e.status || 401 }); }
    const s = this.sql.exec("SELECT exclu_jusqua FROM matrice_sanctions WHERE numero = ?", Number(moi.numero)).toArray()[0];
    if (s && s.exclu_jusqua && new Date(s.exclu_jusqua) > new Date()) return new Response("Exclu de la Matrice jusqu'au " + new Date(s.exclu_jusqua).toLocaleString("fr-FR", { timeZone: "Europe/Paris" }), { status: 403 });
    if (CASERNE_TRAVAUX && Number(moi.numero) !== 1 && url.pathname !== "/api/appel") return new Response("En travaux, durée indéterminée : la caserne est fermée pour le moment.", { status: 403 });   // (pendant les travaux : l'administrateur seul ; les appels en hologramme marchent toujours)
    if (url.pathname === "/api/appel") return this.ouvrirAppel(moi);   // (l'appel en hologramme : une ligne à part, qui ne ferme pas la Matrice)
    const p = this.personneMatrice(moi.numero);
    // un seul appareil à la fois dans la Matrice : l'ancien est fermé
    for (const ws of this.ctx.getWebSockets()) { const a = ws.deserializeAttachment(); if (a && !a.appel && a.numero === p.numero) { try { ws.close(4000, "Ouvert sur un autre appareil"); } catch (e) {} } }
    const [client, serveur] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(serveur);
    serveur.serializeAttachment({ ...p, lieu: null, x: 0, z: 0 });
    return new Response(null, { status: 101, webSocket: client });
  }
  /* ----- L'appel en hologramme : quelqu'un appelle depuis l'appli, l'autre décroche sur la page de l'hologramme (holo.html) -----
     Le serveur ne fait que mettre les deux en relation (la sonnerie, le oui ou le non, puis l'échange WebRTC) ; l'image et la voix passent d'un téléphone à l'autre.
     Si la personne appelée n'a pas la page ouverte : une notification « 📞 … t'appelle », et l'appel l'attend une minute. */
  ouvrirAppel(moi) {
    const [client, serveur] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(serveur);
    const a = { appel: true, numero: Number(moi.numero), prenom: moi.prenom, nom: moi.nom, email: moi.email, holo: false, appelle: null };
    serveur.serializeAttachment(a);
    return new Response(null, { status: 101, webSocket: client });
  }
  lignesAppel(numero) { return this.ctx.getWebSockets().filter(w => { const b = w.deserializeAttachment(); return b && b.appel && b.numero === Number(numero); }); }
  envoyerAppel(numero, msg, seulHolo = false) { const t = JSON.stringify(msg); let n = 0;
    for (const w of this.lignesAppel(numero)) { const b = w.deserializeAttachment(); if (seulHolo && !b.holo) continue; try { w.send(t); n++; } catch (e) {} } return n; }
  async messageAppel(ws, a, m) {
    const repondre = o => { try { ws.send(JSON.stringify(o)); } catch (e) {} };
    if (m.t === "a_bonjour") {   // (qui je suis ; la page de l'hologramme dit qu'elle peut recevoir ; la liste des membres à appeler)
      a.holo = !!m.holo; ws.serializeAttachment(a);
      const joignables = new Set(this.ctx.getWebSockets().map(w => w.deserializeAttachment()).filter(b => b && b.appel && b.holo).map(b => b.numero));
      const membres = this.sql.exec("SELECT numero, prenom, nom FROM membres WHERE COALESCE(statut, 'valide') = 'valide' AND numero != ? ORDER BY prenom, nom", a.numero).toArray()
        .map(r => ({ numero: r.numero, nom: (r.prenom || "") + " " + (r.nom || ""), en_ligne: joignables.has(r.numero) }));
      repondre({ t: "a_bonjour", moi: { numero: a.numero, nom: a.prenom + " " + a.nom }, membres });
      // (un appel qui attendait cette personne : il sonne maintenant)
      if (a.holo) for (const w of this.ctx.getWebSockets()) { const b = w.deserializeAttachment(); if (b && b.appel && b.appelle && b.appelle.a === a.numero && Date.now() - b.appelle.t < 60000) repondre({ t: "a_sonne", de: b.numero, nom: b.prenom + " " + b.nom, id: b.appelle.id }); }
      return; }
    if (m.t === "a_appeler") {
      const cible = Number(m.a), id = crypto.randomUUID(); if (!cible || cible === a.numero) return;
      const c = this.sql.exec("SELECT numero, prenom, nom, email FROM membres WHERE numero = ?", cible).toArray()[0]; if (!c) return repondre({ t: "a_etat", etat: "inconnu" });
      a.appelle = { a: cible, id, t: Date.now() }; ws.serializeAttachment(a);
      const n = this.envoyerAppel(cible, { t: "a_sonne", de: a.numero, nom: a.prenom + " " + a.nom, id }, true);
      if (!n && c.email) this.ctx.waitUntil(this.pousser(c.email, { titre: "📞 " + a.prenom + " t'appelle", corps: "Appel en hologramme : touche pour décrocher (sors ta montre !)", tag: "appel-" + id, url: "/holo.html?appel=" + id }));
      return repondre({ t: "a_etat", etat: n ? "sonne" : "notifie", id, nom: c.prenom + " " + c.nom }); }
    if (m.t === "a_repondre") {   // (oui ou non, de la part de l'appelé)
      for (const w of this.ctx.getWebSockets()) { const b = w.deserializeAttachment(); if (b && b.appel && b.appelle && b.appelle.id === m.id && b.appelle.a === a.numero) {
        try { w.send(JSON.stringify({ t: "a_reponse", ok: !!m.ok, de: a.numero, nom: a.prenom + " " + a.nom, id: m.id })); } catch (e) {}
        if (!m.ok) { b.appelle = null; w.serializeAttachment(b); } } }
      if (m.ok) { a.en_appel = Number(m.de) || null; ws.serializeAttachment(a); }
      return; }
    if (m.t === "a_sig") {   // (l'échange WebRTC, transmis tel quel)
      const t = JSON.stringify({ t: "a_sig", de: a.numero, d: m.d }); if (t.length > 60000) return;
      for (const w of this.lignesAppel(m.a)) { try { w.send(t); } catch (e) {} } return; }
    if (m.t === "a_fin") {
      if (a.appelle) { a.appelle = null; ws.serializeAttachment(a); }
      this.envoyerAppel(m.a, { t: "a_fin", de: a.numero, id: m.id }); return; }
  }
  autoPropre(m, lieu) { const c = Number(m.c); return ["a205", "ar5", "a2cv", "ar4", "avan", "a505", "amob", "amot", "avel", "acab", "acou", "adlo", "aecto", "abug"].includes(m.n) && (["quartier", "pigalle", "grande"].includes(lieu) || m.n === "adlo" && ["notredame", "tertre", "champs"].includes(lieu)) ? { n: m.n, c: Number.isInteger(c) && c >= 0 && c <= 0xffffff ? c : 0x8a8f96, g: !!m.g, ...(m.s ? { s: 1 } : {}), ...(Number.isFinite(m.r) ? { r: Math.round(m.r % 6.2832 * 100) / 100 } : {}), ...(Number(m.a) > 0 ? { a: Math.min(90, Math.round(Number(m.a) * 10) / 10) } : {}) } : null; }
  // (10.617) les voitures garées par les joueurs : cinq minutes, vues de tous, et que l'on peut se voler
  async gares() { const t = Date.now(), G = (await this.ctx.storage.get("gares")) || []; return G.filter(g => g.fin > t); }
  gareVue(g) { return { id: g.id, de: g.de, nom: g.nom, lieu: g.lieu, n: g.n, c: g.c, g: g.g, x: g.x, z: g.z, ax: g.ax, reste: Math.max(0, g.fin - Date.now()) }; }
  presents(lieu, sauf) {
    return this.ctx.getWebSockets().map(ws => [ws, ws.deserializeAttachment()]).filter(([ws, a]) => a && a.lieu === lieu && ws !== sauf);
  }
  diffuserVoix(salle, msg, sauf) { const t = JSON.stringify(msg); for (const ws of this.ctx.getWebSockets()) { if (ws === sauf) continue; const b = ws.deserializeAttachment(); if (b && salleVoix(b.lieu) === salle) { try { ws.send(t); } catch (e) {} } } }
  diffuser(lieu, msg, sauf) { const t = JSON.stringify(msg); for (const [ws] of this.presents(lieu, sauf)) { try { ws.send(t); } catch (e) {} } }
  diffuserApo(msg) { const t = JSON.stringify(msg); for (const ws of this.ctx.getWebSockets()) { const b = ws.deserializeAttachment(); if (b && b.lieu && b.lieu.startsWith("z-")) { try { ws.send(t); } catch (e) {} } } }
  comptes() { const c = {}; for (const ws of this.ctx.getWebSockets()) { const a = ws.deserializeAttachment(); if (a && a.lieu) c[a.lieu] = (c[a.lieu] || 0) + 1; } return c; }
  // (et, pour le Video Futur : qui se trouve dans les univers des films — qui a « loué » la cassette)
  qui() { const q = {}; for (const ws of this.ctx.getWebSockets()) { const a = ws.deserializeAttachment(); if (a && a.lieu && (universDe(a.lieu) || a.lieu.startsWith("z-"))) (q[a.lieu] = q[a.lieu] || []).push(String(a.nom || "") || "Quelqu'un"); } return q; }
  diffuserComptes() { const t = JSON.stringify({ t: "comptes", lieux: this.comptes(), qui: this.qui() }); for (const ws of this.ctx.getWebSockets()) { try { ws.send(t); } catch (e) {} } }
  async webSocketMessage(ws, brut) {
    let m; try { m = JSON.parse(brut); } catch (e) { return; }
    const a = ws.deserializeAttachment(); if (!a) return;
    if (a.appel) return this.messageAppel(ws, a, m);
    const nb = v => Math.max(-1500, Math.min(1500, Number(v) || 0));   // (le quartier s'étend sur plus d'un kilomètre, de la gare du Nord au boulevard Montmartre)
    // les univers : une seule personne à la fois (l'apocalypse de Resident Evil se joue à plusieurs) ; quelqu'un y est déjà : on refuse
    if (m.t === "entrer" && universDe(m.lieu) && universDe(a.lieu) !== universDe(m.lieu) && this.ctx.getWebSockets().some(w => { const b = w.deserializeAttachment(); return w !== ws && b && b.numero !== a.numero && universDe(b.lieu) === universDe(m.lieu); })) { ws.send(JSON.stringify({ t: "occupe", lieu: m.lieu })); return; }
    if (m.t === "entrer" && LIEUX_MATRICE.includes(m.lieu) && (m.lieu !== "appart" || a.admin || (APPART_INVITES.includes(Number(a.numero)) && (REVEIL_APPART.includes(Number(a.numero)) || this.appartOuvert())))) {   // (l'appartement de l'escalier Z : l'administrateur, et ses invités)
      const ancien = a.lieu;
      this.finirSlow(ws, a);
      if (a.voix && salleVoix(m.lieu) !== a.salleV) { this.diffuserVoix(a.salleV, { t: "voix", numero: a.numero, on: false }, ws); a.voix = false; a.salleV = null; }   // (on change de monde : le micro se coupe ; on le rallume de l'autre côté)
      Object.assign(a, { lieu: m.lieu, x: nb(m.x), z: nb(m.z), danse: false, assis: null, installe: null, joue: null, vespa: false, vehic: null, absent: false }); ws.serializeAttachment(a);
      if (ancien && ancien !== m.lieu) this.diffuser(ancien, { t: "part", numero: a.numero });
      // les messages ne restent qu'une heure
      this.sql.exec("DELETE FROM matrice_dits WHERE cree < ?", new Date(Date.now() - DITS_DUREE).toISOString());
      const dits = this.sql.exec("SELECT id, numero, nom, texte, cree FROM matrice_dits WHERE lieu = ? ORDER BY id DESC LIMIT 20", m.lieu).toArray().reverse();
      ws.send(JSON.stringify({ t: "etat", lieu: m.lieu, moi: a.numero, gens: this.presents(m.lieu, ws).map(([, b]) => this.publicMatrice(b)), dits }));
      this.diffuser(m.lieu, { t: "arrive", p: this.publicMatrice(a) }, ws);
      { const G = (await this.gares()).filter(g => g.lieu === m.lieu); if (G.length) ws.send(JSON.stringify({ t: "gares", lieu: m.lieu, l: G.map(g => this.gareVue(g)) })); }
      // la caserne de l'apocalypse : l'un des joueurs présents fait vivre les zombies pour tout le monde (le « chef »)
      if (ancien && ancien !== m.lieu && ancien.startsWith("z-")) { this.diffuser(ancien, { t: "z_chef", numero: this.chefDe(ancien) }); if (!m.lieu.startsWith("z-")) await this.videApo(); }
      if (m.lieu.startsWith("z-")) { const c = { t: "z_chef", numero: this.chefDe(m.lieu) }; this.diffuser(m.lieu, c); ws.send(JSON.stringify(c));
        // le fumigène de l'évacuation : une nouvelle cachette à chaque partie (quand personne d'autre n'est déjà à l'apocalypse)
        const autres = this.ctx.getWebSockets().some(w => { if (w === ws) return false; const b = w.deserializeAttachment(); return b && b.lieu && b.lieu.startsWith("z-"); });
        // (n'importe où : la grande cour — la plus vaste —, la salle des fêtes, les étages, le mess, la rue ; une partie trop ancienne est oubliée)
        const dejaLa = !!(ancien && ancien.startsWith("z-"));   // (on passe d'un lieu de l'apocalypse à un autre : la même partie continue — seul, on retrouvait un fumigène tout neuf, et le cercle du H ne s'allumait plus)
        let f = await this.ctx.storage.get("z_fumi"); if (!f || (!autres && !dejaLa && !(f.vide && Date.now() - f.vide < 120000)) || !f.cree || Date.now() - f.cree > 45 * 60000) { const L = ["z-rue"];   /* (le fumigène de Brad Vickers : tombé dans la rue, sa balise GPS le montre) */ f = { lieu: L[Math.floor(Math.random() * L.length)], r: Math.random(), trouve: false, cree: Date.now() }; await this.ctx.storage.put("z_fumi", f); } else if (f.vide) { f.vide = null; await this.ctx.storage.put("z_fumi", f); }
        ws.send(JSON.stringify({ t: "z_fumi", ...f })); }
      ws.send(JSON.stringify({ t: "dj", dj: await this.etatDJ() }));   // la nuit, on entend la fête depuis la cour
      await this.almanachEntrer(ws, a, m.lieu);
      if (!/^(z|sh)-/.test(m.lieu) && !LIEUX_BTTF.includes(m.lieu)) ws.send(JSON.stringify({ t: "radio", r: await this.radio() }));   // (la radio de Silent Hill, posée quelque part)
      if (a.admin && !/^(z|sh)-/.test(m.lieu) && !LIEUX_BTTF.includes(m.lieu)) ws.send(JSON.stringify({ t: "plaqueGB", p: (await this.ctx.storage.get("plaque_gb")) || null }));   // (la plaque ECTO-1 : l'administrateur seul, le temps des essais)
      if (m.lieu === "fetes" || m.lieu === "grande") ws.send(JSON.stringify({ t: "lasers", on: !!(await this.ctx.storage.get("lasers_fetes")) }));
      if (m.lieu === "grande") { const e = (await this.ctx.storage.get("hifi_judo")) || { on: false }, n = await this.ctx.storage.get("hifi_vol"); ws.send(JSON.stringify({ t: "hifi", ...e })); ws.send(JSON.stringify({ t: "hifi_vol", niveau: typeof n === "number" ? n : .6 })); }
      if (m.lieu === "fetes" || m.lieu === "grande") { const n = await this.ctx.storage.get("bruit_fetes"); ws.send(JSON.stringify({ t: "bruit_fete", niveau: typeof n === "number" ? n : .5 })); }
      ws.send(JSON.stringify({ t: "cage", on: !!(await this.ctx.storage.get("cage003")) }));   // (la blague : laissez-passer 003 enfermée dans une cage, dans la cour)
      if (m.lieu === "mess") { const n = await this.ctx.storage.get("mess_vol"); ws.send(JSON.stringify({ t: "mess_vol", niveau: typeof n === "number" ? n : .5 })); }
      if (m.lieu === "quartier" || m.lieu === "rue" || m.lieu === "grande") { const n = await this.ctx.storage.get("rue_vol"); ws.send(JSON.stringify({ t: "rue_vol", niveau: typeof n === "number" ? n : .5 })); }
      if (m.lieu === "fetes" || m.lieu === "grande") { const n = await this.ctx.storage.get("musique_vol"); ws.send(JSON.stringify({ t: "musique_vol", niveau: typeof n === "number" ? n : 1 })); }
      if (m.lieu === "fetes" || m.lieu === "cave") for (const jeu of ["flipper", "flechettes", "babyfoot", "goonies"])   /* (cave : le bar du sous-sol, où sont la borne des Goonies et le baby-foot) */ ws.send(JSON.stringify({ t: "flipper", jeu, top: this.classementFlipper(jeu) }));
      if (m.lieu === "grande") for (const jeu of ["tir", "pingpong"]) ws.send(JSON.stringify({ t: "flipper", jeu, top: this.classementFlipper(jeu) }));
      if (m.lieu === "fetes") { const n = await this.ctx.storage.get("lumiere_fetes"); ws.send(JSON.stringify({ t: "lumiere", niveau: typeof n === "number" ? n : 1 })); }
      if (m.lieu === "mess" || m.lieu === "grande") { const n = await this.ctx.storage.get("lumiere_mess"); ws.send(JSON.stringify({ t: "lumiere", salle: "mess", niveau: typeof n === "number" ? n : 1 })); }
      if (m.lieu === "mess") for (const z of ["messcuisine", "messbas"]) { const n = await this.ctx.storage.get("lumiere_" + z); ws.send(JSON.stringify({ t: "lumiere", salle: z, niveau: typeof n === "number" ? n : 1 })); }
      ws.send(JSON.stringify({ t: "ambiance", mode: (await this.ctx.storage.get("ambiance")) || "auto" }));
      ws.send(JSON.stringify({ t: "hiver", on: !!(await this.ctx.storage.get("hiver")) }));   // (le mode hiver : la neige, la bataille de boules de neige)
      this.diffuserComptes();
    } else if (m.t && m.t.startsWith("dj_") && (a.lieu === "fetes" || ((m.t === "dj_fini" || m.t === "dj_auto") && a.lieu === "grande"))) {
      const dj = await this.etatDJ();
      if (m.t === "dj_etat") { ws.send(JSON.stringify({ t: "dj", dj })); return; }
      if (m.t === "dj_jouer" || m.t === "dj_file") {
        const f = this.ficheDJ(m.id, a.nom); if (!f) return;
        if (m.t === "dj_jouer" || !dj.courant) { dj.courant = { ...f, debut: Date.now() + 1500 }; dj.arret = null; }
        else if (dj.file.length < 30) dj.file.push(f);
      } else if (m.t === "dj_fini") {
        if (!dj.courant || dj.courant.id !== Number(m.id) || Date.now() - dj.courant.debut < 5000) return;   // un seul passe au suivant
        await this.suivantDJ(dj, true);   // (enchaîné tout de suite : chez chacun, le titre suivant est déjà chargé)
      } else if (m.t === "dj_passer") { await this.suivantDJ(dj); }
      else if (m.t === "dj_precedent") {   // revenir au titre d'avant (tout le monde) ; le titre en cours repasse en tête de la file
        const h = (dj.histo || []).pop(); if (!h) return;
        if (dj.courant) { const { debut, ...c } = dj.courant; dj.file.unshift(c); dj.file = dj.file.slice(0, 30); }
        dj.courant = { ...h, debut: Date.now() + 1500 }; dj.arret = null; }
      else if (m.t === "dj_stop") { if (!a.admin) return; dj.courant = null; dj.arret = Date.now(); }   // arrêter la musique : l'administrateur seul
      else if (m.t === "dj_auto") {   // la nuit : si rien ne passe (et que personne ne vient d'arrêter la musique), on relance la discothèque en boucle
        if (dj.courant || (dj.arret && Date.now() - dj.arret < 30 * 60e3)) return;
        await this.suivantDJ(dj); if (!dj.courant) return; dj.courant.par = "la discothèque"; }
      else if (m.t === "dj_retirer") { if (!a.admin) return; dj.file.splice(Number(m.i), 1); }
      else return;
      await this.majDJ(dj);
    } else if (m.t === "hiver" && a.admin) {
      await this.ctx.storage.put("hiver", !!m.on);
      const t = JSON.stringify({ t: "hiver", on: !!m.on }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} }
    } else if (m.t === "ambiance" && a.admin && ["auto", "jour", "nuit"].includes(m.mode)) {
      await this.ctx.storage.put("ambiance", m.mode);
      const t = JSON.stringify({ t: "ambiance", mode: m.mode }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} }
    } else if ((m.t === "z_fumi_pris" || m.t === "z_fumi_fin") && a.lieu && a.lieu.startsWith("z-")) {
      // le fumigène : le premier qui le trouve le ramasse (tous sont prévenus) ; puis, sur le cercle rouge de la terrasse, l'hélicoptère vient chercher les survivants
      const f = await this.ctx.storage.get("z_fumi"); if (!f) return;
      if (m.t === "z_fumi_pris") { if (f.trouve || f.lieu !== a.lieu) return; Object.assign(f, { trouve: true, par: Number(a.numero), nom: a.nom }); await this.ctx.storage.put("z_fumi", f); this.diffuserApo({ t: "z_fumi", ...f }); }
      else { if (!f.trouve || a.lieu !== "z-grande") return; await this.ctx.storage.delete("z_fumi"); this.diffuserApo({ t: "z_evac", par: Number(a.numero), nom: a.nom }); }
    } else if (typeof m.t === "string" && m.t.startsWith("z_") && a.lieu && a.lieu.startsWith("z-")) {
      // la partie de zombies : l'état des zombies (du chef seulement), les tirs, les morsures, les objets ramassés… relayés aux autres joueurs du lieu
      if (m.t === "z_etat" && this.chefDe(a.lieu) !== Number(a.numero)) return;
      if (!["z_etat", "z_tir", "z_mord", "z_zombi", "z_ramasse", "z_equipe"].includes(m.t)) return;
      const t = JSON.stringify({ ...m, de: a.numero }); if (t.length > 30000) return;
      for (const [w] of this.presents(a.lieu, ws)) { try { w.send(t); } catch (e) {} }
    } else if (typeof m.t === "string" && m.t.startsWith("k_") && a.lieu === "grande") {
      // la course de karts de la cour d'honneur : l'annonce d'un départ, les positions, les objets lâchés, les arrivées… relayés aux autres joueurs de la cour
      if (!["k_annonce", "k_rejoint", "k_pos", "k_obj", "k_fin", "k_part"].includes(m.t)) return;
      const t = JSON.stringify({ ...m, de: a.numero }); if (t.length > 2000) return;
      for (const [w] of this.presents(a.lieu, ws)) { try { w.send(t); } catch (e) {} }
    } else if (typeof m.t === "string" && m.t.startsWith("c_") && a.lieu === "caves") {
      // (10.626) le chat-cave à plusieurs : la salle d'attente, les cachettes, le chat, qui est trouvé… relayés à ceux qui sont dans les caves ; l'invitation part aussi dans la cour
      if (m.t === "c_appel") { if (Date.now() - (a.tAppel || 0) < 60000) return; a.tAppel = Date.now(); ws.serializeAttachment(a); this.diffuser("grande", { t: "c_appel", nom: a.nom }); return; }
      if (!["c_salon", "c_rejoint", "c_go", "c_jeu", "c_cache", "c_sort", "c_bruit", "c_cap", "c_chat", "c_dit", "c_ouvre", "c_tr", "c_th", "c_bouge", "c_fin", "c_quitte"].includes(m.t)) return;
      const t = JSON.stringify({ ...m, de: a.numero }); if (t.length > 2000) return;
      for (const [w] of this.presents(a.lieu, ws)) { try { w.send(t); } catch (e) {} }
    } else if (m.t === "radio_prendre") {   // (tout le monde peut la ramasser)
      // la radio rouge : le premier qui la ramasse part seul à Silent Hill ; elle réapparaît aussitôt ailleurs, pour les autres
      const r = await this.radio(); if (r.lieu !== a.lieu) return;
      const n = this.placeRadio(r); await this.ctx.storage.put("radio", n); const t = JSON.stringify({ t: "radio", r: n }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} }
      ws.send(JSON.stringify({ t: "radio_ok" }));
    } else if (m.t === "almanach_prendre") {
      // le premier qui marche dessus le ramasse : il part seul pour 1955 ; l'Almanach n'est plus nulle part ailleurs
      const al = await this.almanach(); if (al.pris || al.lieu !== a.lieu) return;
      al.pris = Number(a.numero); await this.ctx.storage.put("almanach", al); this.diffuserAlmanach(al); ws.send(JSON.stringify({ t: "almanach_ok" }));
    } else if (m.t === "affiche_taille" && a.admin) {   // l'affiche de 1996 au sol, devant les encombrants : sa taille (l'administrateur)
      const v = Math.max(.2, Math.min(2.5, Number(m.v) || .6)); await this.ctx.storage.put("affiche_taille", v); const t = JSON.stringify({ t: "affiche", taille: v }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} }
    } else if ((m.t === "notes_corbier" || m.t === "note_corbier" || m.t === "note_corbier_suppr") && a.admin) {   // (10.100) les notes de l'administrateur, posées au doigt sur Le Corbier : ce qu'il faut y construire
      const notes = (await this.ctx.storage.get("notes_corbier")) || [];
      if (m.t === "note_corbier") { const x = Number(m.x), y = Number(m.y), z = Number(m.z), tx = String(m.texte || "").trim().slice(0, 600); if (!tx || ![x, y, z].every(Number.isFinite)) return; notes.push({ id: Date.now().toString(36) + Math.random().toString(36).slice(2, 6), x: Math.round(x * 10) / 10, y: Math.round(y * 10) / 10, z: Math.round(z * 10) / 10, texte: tx, d: Date.now() }); if (notes.length > 400) notes.shift(); await this.ctx.storage.put("notes_corbier", notes); }
      if (m.t === "note_corbier_suppr") { const k = notes.findIndex(n => n.id === m.id); if (k >= 0) { notes.splice(k, 1); await this.ctx.storage.put("notes_corbier", notes); } }
      const t = JSON.stringify({ t: "notes_corbier", notes }); for (const w of this.ctx.getWebSockets()) { const b = w.deserializeAttachment(); if (b && b.admin) { try { w.send(t); } catch (e) {} } }
    } else if (m.t === "almanach_ici" && a.admin) {
      // l'administrateur fait venir l'Almanach près de lui, dans le lieu où il se trouve (pas en 1955, ni à l'apocalypse)
      if (!a.lieu || LIEUX_BTTF.includes(a.lieu) || /^(z|sh)-/.test(a.lieu)) return;
      const x = Number(m.x), z = Number(m.z); if (!Number.isFinite(x) || !Number.isFinite(z) || Math.abs(x) > 500 || Math.abs(z) > 500) return;
      const al = await this.almanach(); Object.assign(al, { lieu: a.lieu, x, z, r: Math.random() * 6.28, pris: null }); await this.ctx.storage.put("almanach", al); this.diffuserAlmanach(al);
    } else if (m.t === "radio_fin" && a.admin) {   // (Silent Hill fini : la radio est reposée ailleurs, dans les cours)
      const r = this.placeRadio(await this.radio()); await this.ctx.storage.put("radio", r); const t = JSON.stringify({ t: "radio", r }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} }
    } else if (m.t === "plaque_fin" && a.admin) {   // (l'histoire est finie : la plaque disparaît du sol)
      await this.ctx.storage.delete("plaque_gb"); ws.send(JSON.stringify({ t: "plaqueGB", p: null }));
    } else if (m.t === "plaque_ici" && a.admin) {
      // l'administrateur pose la plaque ECTO-1 (S.O.S. Fantômes) au sol, près de lui, dans la vraie caserne ; lui seul la voit, le temps des essais
      if (!a.lieu || LIEUX_BTTF.includes(a.lieu) || /^(z|sh)-/.test(a.lieu)) return;
      const x = Number(m.x), z = Number(m.z); if (!Number.isFinite(x) || !Number.isFinite(z) || Math.abs(x) > 500 || Math.abs(z) > 500) return;
      const pq = { lieu: a.lieu, x, z, r: Math.random() * 6.28 }; await this.ctx.storage.put("plaque_gb", pq); ws.send(JSON.stringify({ t: "plaqueGB", p: pq }));
    } else if (m.t === "radio_ici" && a.admin) {
      // l'administrateur fait venir la radio de Silent Hill près de lui, dans la vraie caserne (pas en 1955, ni à l'apocalypse, ni à Silent Hill)
      if (!a.lieu || LIEUX_BTTF.includes(a.lieu) || /^(z|sh)-/.test(a.lieu)) return;
      const x = Number(m.x), z = Number(m.z); if (!Number.isFinite(x) || !Number.isFinite(z) || Math.abs(x) > 500 || Math.abs(z) > 500) return;
      const r = { lieu: a.lieu, x, z, r: Math.random() * 6.28 }; await this.ctx.storage.put("radio", r); const t = JSON.stringify({ t: "radio", r }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} }
    } else if (m.t === "almanach_taille" && a.admin) {
      const al = await this.almanach(); al.taille = Math.max(.1, Math.min(1.2, Number(m.v) || .3)); await this.ctx.storage.put("almanach", al); this.diffuserAlmanach(al);
    } else if (m.t === "perso") {
      // à l'apocalypse, on joue l'un des héros de Resident Evil (ou soi-même) : les autres le voient avec sa tête et sa tenue
      const id = Number(m.id); a.perso = Number.isInteger(id) && ((id >= 21 && id <= 26) || id === 95) ? id : null; ws.serializeAttachment(a);
      if (a.lieu) this.diffuser(a.lieu, { t: "avatar", p: this.publicMatrice(a) }, ws);
    } else if (m.t === "vespa") {   // (10.95) à Montmartre, il monte sur une Vespa (ou en descend) : les autres le voient
      a.vespa = !!m.on && a.lieu === "tertre"; ws.serializeAttachment(a); if (a.lieu) this.diffuser(a.lieu, { t: "vespa", numero: a.numero, on: a.vespa }, ws);
    } else if (m.t === "auto") {   // (10.601) il prend une voiture ou une moto garée (ou en descend) : les autres le voient rouler
      a.vehic = this.autoPropre(m, a.lieu);
      ws.serializeAttachment(a); if (a.lieu) this.diffuser(a.lieu, { t: "auto", numero: a.numero, v: a.vehic }, ws);
    } else if (m.t === "gare") {   // (10.617) il se gare (ou reprend sa voiture garée, sans m.n) : les autres la voient à sa place
      const id = Number(m.id); if (!Number.isInteger(id) || !a.lieu) return; let G = await this.gares(); const moi = g => String(g.de) === String(a.numero), v = m.n ? this.autoPropre(m, a.lieu) : null, vieux = G.find(g => moi(g) && g.id === id);
      G = G.filter(g => g !== vieux); if (vieux && !v) this.diffuser(vieux.lieu, { t: "gare", de: vieux.de, id, v: null }, ws);
      if (v) { const g = { id, de: a.numero, nom: String(a.nom || "Quelqu'un").slice(0, 40), lieu: a.lieu, n: v.n, c: v.c, g: v.g, x: nb(m.x), z: nb(m.z), ax: Math.max(-1000, Math.min(1000, Number(m.ax) || 0)), fin: Date.now() + 300000 }; G.push(g);
        const M4 = G.filter(moi); if (M4.length > 4) { const o = M4[0]; G = G.filter(q => q !== o); this.diffuser(o.lieu, { t: "gare", de: o.de, id: o.id, v: null }, ws); }
        this.diffuser(a.lieu, { t: "gare", de: a.numero, id, v: this.gareVue(g) }, ws); }
      await this.ctx.storage.put("gares", G.slice(-60));
    } else if (m.t === "voler") {   // (10.617) voler la voiture d'un autre : garée (m.id) ou au volant, à l'arrêt ; le premier arrivé l'emporte
      const non = r => ws.send(JSON.stringify({ t: "volok", v: null, r })), pres = (x, z) => Math.hypot(x - a.x, z - a.z) < 30; if (!a.lieu || a.vehic) return non("loin");
      if (m.id != null) { const G = await this.gares(), g = G.find(q => String(q.de) === String(m.de) && q.id === Number(m.id) && q.lieu === a.lieu); if (!g || !pres(g.x, g.z)) return non("partie");
        await this.ctx.storage.put("gares", G.filter(q => q !== g)); a.volT = Date.now(); ws.serializeAttachment(a); ws.send(JSON.stringify({ t: "volok", v: this.gareVue(g) }));
        const t = JSON.stringify({ t: "gare", de: g.de, id: g.id, v: null, par: a.nom }); for (const w of this.ctx.getWebSockets()) { const b = w.deserializeAttachment(); if (w !== ws && b && !b.appel && (b.lieu === g.lieu || String(b.numero) === String(g.de))) { try { w.send(t); } catch (e) {} } } return; }
      const q = this.presents(a.lieu, ws).find(([, b]) => String(b.numero) === String(m.de)); if (!q || !q[1].vehic || q[1].vehic.a > .3 || !pres(q[1].x, q[1].z)) return non("partie"); const [w, b] = q; if (Date.now() - (b.volT || 0) < 10000) return non("protege");
      const v = b.vehic; b.vehic = null; w.serializeAttachment(b); a.volT = Date.now(); ws.serializeAttachment(a); ws.send(JSON.stringify({ t: "volok", v: { n: v.n, c: v.c, g: v.g }, de: b.numero, nom: b.nom })); w.send(JSON.stringify({ t: "vole", par: a.nom })); this.diffuser(a.lieu, { t: "auto", numero: b.numero, v: null }, w);
    } else if (m.t === "facadeND") {
      // (10.189) les lumières de la façade de Notre-Dame : les mêmes pour tout le monde (choisies au point zéro) ; sans mode, on demande celles du moment
      const MODES = ["dore", "bleuor", "vitraux", "etoile"];
      if (MODES.includes(m.m)) { await this.ctx.storage.put("facadeND", m.m); if (a.lieu) this.diffuser(a.lieu, { t: "facadeND", m: m.m }, ws); }
      else ws.send(JSON.stringify({ t: "facadeND", m: (await this.ctx.storage.get("facadeND")) || "dore" }));
    } else if (m.t === "absent") {
      // (10.184) il vit une aventure (une cinématique, ou il est devenu un petit rat) : les autres ne voient plus son bonhomme
      a.absent = !!m.on; ws.serializeAttachment(a);
      if (a.lieu) this.diffuser(a.lieu, { t: "absent", numero: a.numero, on: a.absent }, ws);
    } else if (m.t === "joue") {
      // il joue à la console, au flipper ou aux fléchettes : les autres le voient (une petite icône au-dessus de lui)
      a.joue = ["console", "arcade", "flipper", "flechettes", "tir", "pingpong", "babyfoot"].includes(m.jeu) ? m.jeu : null; ws.serializeAttachment(a);
      if (a.lieu) this.diffuser(a.lieu, { t: "joue", numero: a.numero, jeu: a.joue }, ws);
    } else if (m.t === "fumee" && a.lieu === "fetes") {
      // un nuage de fumée, au plus un toutes les 8 secondes
      const der = (await this.ctx.storage.get("fumee_fetes")) || 0; if (Date.now() - der < 8000) return;
      await this.ctx.storage.put("fumee_fetes", Date.now()); this.diffuser("fetes", { t: "fumee" });
    } else if (m.t === "lasers" && a.lieu === "fetes" && a.admin) {   // les lasers : l'administrateur seul
      await this.ctx.storage.put("lasers_fetes", !!m.on); for (const l of ["fetes", "grande"]) this.diffuser(l, { t: "lasers", on: !!m.on });   // on les voit aussi de la cour
    } else if (m.t === "hifi" && a.lieu === "grande") {   // la chaîne hi-fi de la salle de judo : chacun peut la mettre en marche ou l'arrêter (pour tout le monde)
      const e = m.on ? { on: true, debut: Date.now() + 600 } : { on: false }; await this.ctx.storage.put("hifi_judo", e); this.diffuser("grande", { t: "hifi", ...e });
    } else if (m.t === "hifi_vol" && a.admin) {   // son volume : l'administrateur seul
      const v = Number(m.niveau), niveau = Math.max(0, Math.min(1, Number.isFinite(v) ? v : .6)); await this.ctx.storage.put("hifi_vol", niveau); this.diffuser("grande", { t: "hifi_vol", niveau });
    } else if (m.t === "bruit_fete" && a.admin) {   // le brouhaha des invités dans la salle des fêtes : l'administrateur seul règle son volume, pour tout le monde
      const v = Number(m.niveau), niveau = Math.max(0, Math.min(1, Number.isFinite(v) ? v : .5));
      await this.ctx.storage.put("bruit_fetes", niveau); for (const l of ["fetes", "grande"]) this.diffuser(l, { t: "bruit_fete", niveau });
    } else if (m.t === "pierre" && a.lieu === "grande") {   // une pierre lancée sur la cage : tous ceux de la cour la voient voler
      const x = Number(m.x), z = Number(m.z); if (Number.isFinite(x) && Number.isFinite(z)) this.diffuser("grande", { t: "pierre", x, z, de: a.numero }, ws);
    } else if (m.t === "cage" && a.admin) {   // l'administrateur enferme (ou libère) le laissez-passer 003 : tout le monde voit la cage
      const on = !!m.on; await this.ctx.storage.put("cage003", on); const t = JSON.stringify({ t: "cage", on }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} }
   // (déjà dans la cour : on la remet dans la cage)
    } else if (m.t === "mess_vol" && a.admin) {   // le brouhaha du mess : l'administrateur seul règle son volume, pour tout le monde
      const v = Number(m.niveau), niveau = Math.max(0, Math.min(1, Number.isFinite(v) ? v : .5));
      await this.ctx.storage.put("mess_vol", niveau); this.diffuser("mess", { t: "mess_vol", niveau });
    } else if (m.t === "rue_vol" && a.admin) {   // le bruit de la ville, dans les rues : l'administrateur seul règle son volume, pour tout le monde
      const v = Number(m.niveau), niveau = Math.max(0, Math.min(1, Number.isFinite(v) ? v : .5));
      await this.ctx.storage.put("rue_vol", niveau); for (const l of ["quartier", "rue", "grande"]) this.diffuser(l, { t: "rue_vol", niveau });
    } else if (m.t === "musique_vol" && a.admin) {   // le volume de la musique de la fête : l'administrateur seul, pour tout le monde
      const v = Number(m.niveau), niveau = Math.max(0, Math.min(1, Number.isFinite(v) ? v : 1));
      await this.ctx.storage.put("musique_vol", niveau); for (const l of ["fetes", "grande"]) this.diffuser(l, { t: "musique_vol", niveau });
    } else if (m.t === "lumiere" && a.admin) {
      // seul l'administrateur règle la luminosité de la salle des fêtes (de 0 %, éteinte, à 100 %), pour tout le monde
      const v = Number(m.niveau), niveau = Math.max(0, Math.min(1, Number.isFinite(v) ? v : 1));
      if (m.salle === "messcuisine" || m.salle === "messbas") { await this.ctx.storage.put("lumiere_" + m.salle, niveau); this.diffuser("mess", { t: "lumiere", salle: m.salle, niveau }); }   // (la cuisine et le sous-sol du mess : chacun sa lumière)
      else if (m.salle === "mess") { await this.ctx.storage.put("lumiere_mess", niveau); for (const l of ["mess", "grande"]) this.diffuser(l, { t: "lumiere", salle: "mess", niveau }); }   // (le mess : on voit sa lumière de la cour)
      else { await this.ctx.storage.put("lumiere_fetes", niveau); this.diffuser("fetes", { t: "lumiere", niveau }); }
    } else if (m.t === "installe" && a.lieu === "appart") {
      // assis ou allongé dans l'appartement (un fauteuil, un lit) : les autres le voient aussi
      const s = m.s, n = v => Number.isFinite(Number(v)) ? Math.round(Number(v) * 1000) / 1000 : 0;
      a.installe = s && (s.sorte === "assis" || s.sorte === "allonge") ? { sorte: s.sorte, x: n(s.x), y: n(s.y), z: n(s.z), h: n(s.h), ry: n(s.ry) } : null; ws.serializeAttachment(a);
      this.diffuser(a.lieu, { t: "installe", numero: a.numero, s: a.installe }, ws);
    } else if (m.t === "assis" && (a.lieu === "fetes" || a.lieu === "cave" || a.lieu === "freetime" || a.lieu === "macdo" || a.lieu === "pizzahut" || a.lieu === "mouchon" || a.lieu === "nuages" || a.lieu === "pigalle" || a.lieu === "moulinrouge" || a.lieu === "corbier" || a.lieu === "tertre" || a.lieu === "quartier" || a.lieu === "rue" || a.lieu === "vosges" || a.lieu === "champs" || a.lieu === "rex" || a.lieu === "grande" || a.lieu === "notredame")) {
      // assis sur un tabouret du bar (son numéro), ou debout (null)
      a.assis = Number.isInteger(m.i) && m.i >= 0 && m.i < (a.lieu === "corbier" || a.lieu === "tertre" || a.lieu === "quartier" || a.lieu === "rue" || a.lieu === "vosges" || a.lieu === "champs" || a.lieu === "pigalle" || a.lieu === "rex" || a.lieu === "grande" || a.lieu === "notredame" ? 400 : a.lieu === "macdo" || a.lieu === "pizzahut" || a.lieu === "mouchon" || a.lieu === "moulinrouge" ? 60 : 20) ? m.i : null; ws.serializeAttachment(a);
      this.diffuser(a.lieu, { t: "assis", numero: a.numero, i: a.assis }, ws);
    } else if (m.t === "slow_demande" && a.lieu && !a.slow) {
      // une invitation à danser un slow, envoyée seulement à la personne choisie
      for (const [w, b] of this.presents(a.lieu)) if (String(b.numero) === String(m.a) && b.numero !== a.numero) { try { w.send(JSON.stringify({ t: "slow_demande", de: a.numero, nom: a.nom })); } catch (e) {} }
    } else if (m.t === "slow_reponse" && a.lieu) {
      const p = this.presents(a.lieu).find(([, b]) => String(b.numero) === String(m.de));
      if (!p) return; const [w, b] = p;
      if (!m.oui || a.slow || b.slow) { try { w.send(JSON.stringify({ t: "slow_refus", nom: a.nom })); } catch (e) {} return; }
      a.slow = b.numero; b.slow = a.numero; a.danse = b.danse = false; a.assis = b.assis = null; ws.serializeAttachment(a); w.serializeAttachment(b);
      this.diffuser(a.lieu, { t: "slow", a: b.numero, b: a.numero, x: ((b.x || 0) + (a.x || 0)) / 2, z: ((b.z || 0) + (a.z || 0)) / 2 });
    } else if (m.t === "slow_fin" && a.lieu) {
      this.finirSlow(ws, a);
    } else if (m.t === "danse" && a.lieu) {
      a.danse = ["disco", "charleston", "madison", "thriller", "saut", ...(a.admin ? ["village", "hiphop", "samba", "soul", "gangnam", "salsa", "moonwalk", "breakdance", "thriller2"] : [])].includes(m.on) ? m.on : m.on ? "balance" : false;   // (les danses de l'administrateur : à lui seul) ws.serializeAttachment(a);
      this.diffuser(a.lieu, { t: "danse", numero: a.numero, on: a.danse }, ws);
    } else if (m.t === "voix") {
      // le micro, allumé ou coupé : les autres du même monde le savent ; à celui qui l'allume, la liste de ceux qui l'ont déjà
      const salle = salleVoix(a.lieu), avant = a.voix ? a.salleV : null; a.voix = !!m.on && !!salle; a.salleV = a.voix ? salle : null; ws.serializeAttachment(a);
      if (avant && avant !== a.salleV) this.diffuserVoix(avant, { t: "voix", numero: a.numero, on: false }, ws);
      if (a.voix) { this.diffuserVoix(salle, { t: "voix", numero: a.numero, on: true }, ws);
        const nums = this.ctx.getWebSockets().filter(w => w !== ws).map(w => w.deserializeAttachment()).filter(b => b && b.voix && b.salleV === salle && b.numero !== a.numero).map(b => b.numero);
        ws.send(JSON.stringify({ t: "voix_liste", nums })); }
    } else if (m.t === "rtc" && a.voix) {
      // la mise en relation de deux micros (WebRTC) : transmise telle quelle à l'autre, s'il a lui aussi le micro allumé, dans le même monde
      const t = JSON.stringify({ t: "rtc", de: a.numero, d: m.d }); if (t.length > 40000) return;
      for (const w of this.ctx.getWebSockets()) { const b = w.deserializeAttachment(); if (w !== ws && b && b.voix && b.salleV === a.salleV && String(b.numero) === String(m.a)) { try { w.send(t); } catch (e) {} } }
    } else if (m.t === "aller" && a.lieu) {
      Object.assign(a, { x: nb(m.x), z: nb(m.z) });
      if (false) { a.x = Math.max(-4.55, Math.min(-3.45, a.x)); a.z = Math.max(9.45, Math.min(10.55, a.z)); }   // (enfermée : elle reste dans la cage, pour tout le monde)
      ws.serializeAttachment(a);
      this.diffuser(a.lieu, { t: "aller", numero: a.numero, x: a.x, z: a.z }, ws);
    } else if (m.t === "dire" && a.lieu) {
      const texte = texte_(m.texte, 140); if (!texte) return;
      const s = this.sql.exec("SELECT muet_jusqua FROM matrice_sanctions WHERE numero = ?", a.numero).toArray()[0];
      if (s && s.muet_jusqua && new Date(s.muet_jusqua) > new Date()) { ws.send(JSON.stringify({ t: "info", texte: "L'administrateur t'a demandé de te taire un moment." })); return; }
      const cree = new Date().toISOString();
      const id = this.sql.exec("INSERT INTO matrice_dits (lieu, numero, nom, texte, cree) VALUES (?, ?, ?, ?, ?) RETURNING id", a.lieu, a.numero, a.nom, texte, cree).one().id;
      this.sql.exec("DELETE FROM matrice_dits WHERE (lieu = ? AND id NOT IN (SELECT id FROM matrice_dits WHERE lieu = ? ORDER BY id DESC LIMIT 20)) OR cree < ?", a.lieu, a.lieu, new Date(Date.now() - DITS_DUREE).toISOString());
      this.diffuser(a.lieu, { t: "dit", id, numero: a.numero, nom: a.nom, texte, cree });
    } else if (m.t === "effacer" && a.lieu) {
      // chacun retire ses propres messages ; l'administrateur peut tout retirer
      if (m.tout && a.admin) { this.sql.exec("DELETE FROM matrice_dits WHERE lieu = ?", a.lieu); this.diffuser(a.lieu, { t: "efface", tout: true }); return; }
      const d = this.sql.exec("SELECT numero FROM matrice_dits WHERE id = ? AND lieu = ?", Number(m.id), a.lieu).toArray()[0];
      if (!d || (d.numero !== a.numero && !a.admin)) return;
      this.sql.exec("DELETE FROM matrice_dits WHERE id = ?", Number(m.id)); this.diffuser(a.lieu, { t: "efface", id: Number(m.id) });
    } else if ((m.t === "taire" || m.t === "exclure") && a.admin) {
      const cible = Number(m.numero); if (!cible || cible === a.numero) return;
      const jusqua = new Date(Date.now() + (m.t === "taire" ? 3600e3 : 24 * 3600e3)).toISOString();
      this.sql.exec(`INSERT INTO matrice_sanctions (numero, ${m.t === "taire" ? "muet_jusqua" : "exclu_jusqua"}) VALUES (?, ?)
        ON CONFLICT(numero) DO UPDATE SET ${m.t === "taire" ? "muet_jusqua" : "exclu_jusqua"} = excluded.${m.t === "taire" ? "muet_jusqua" : "exclu_jusqua"}`, cible, jusqua);
      for (const w of this.ctx.getWebSockets()) { const b = w.deserializeAttachment(); if (b && b.numero === cible) {
        if (m.t === "taire") w.send(JSON.stringify({ t: "info", texte: "L'administrateur t'a demandé de te taire pendant une heure." }));
        else { try { w.close(4003, "Exclu de la Matrice pour 24 heures par l'administrateur"); } catch (e) {} } } }
      ws.send(JSON.stringify({ t: "info", texte: m.t === "taire" ? "C'est fait : il ne peut plus parler pendant une heure." : "C'est fait : il est exclu de la Matrice pour 24 heures." }));
    }
  }
  async webSocketClose(ws) { this.quitter(ws); }
  async webSocketError(ws) { this.quitter(ws); }
  // ---- l'Almanach des sports ----
  // la radio de Silent Hill : comme l'Almanach, posée au sol à un endroit différent à chaque fois
  async radio() { let r = await this.ctx.storage.get("radio"); if (!r || !r.lieu || !ALMANACH_PLACES.some(p => p[0] === r.lieu)) { r = this.placeRadio(null); await this.ctx.storage.put("radio", r); } return r; }   // (toujours quelque part dans les cours, pour tout le monde)
  placeRadio(r) { const libres = ALMANACH_PLACES.filter(p => !(r && p[0] === r.lieu && Math.hypot(p[1] - r.x, p[2] - r.z) < 2)), p = libres[Math.floor(Math.random() * libres.length)];
    return { lieu: p[0], x: p[1] + (Math.random() - .5) * 1.6, z: p[2] + (Math.random() - .5) * 1.6, r: Math.random() * 6.28 }; }
  async almanach() { let al = await this.ctx.storage.get("almanach"); if (!al || (!al.pris && !ALMANACH_PLACES.some(p => p[0] === al.lieu))) { al = this.nouvellePlace(al || { taille: .3 }); await this.ctx.storage.put("almanach", al); } return al; }   // (posé ailleurs — la rue, la salle des fêtes — : il revient dans les cours)
  nouvellePlace(al) { const libres = ALMANACH_PLACES.filter(p => !(al && p[0] === al.lieu && p[1] === al.x && p[2] === al.z)), p = libres[Math.floor(Math.random() * libres.length)];
    return { lieu: p[0], x: p[1] + (Math.random() - .5) * 1.2, z: p[2] + (Math.random() - .5) * 1.2, r: Math.random() * 6.28, taille: (al && al.taille) || .3, pris: null }; }
  publicAlmanach(al) { return { lieu: al.lieu, x: al.x, z: al.z, r: al.r, taille: al.taille, pris: !!al.pris }; }
  diffuserAlmanach(al) { const t = JSON.stringify({ t: "almanach", a: this.publicAlmanach(al) }); for (const w of this.ctx.getWebSockets()) { try { w.send(t); } catch (e) {} } }
  async reposerAlmanach() { const al = this.nouvellePlace(await this.almanach()); await this.ctx.storage.put("almanach", al); this.diffuserAlmanach(al); }
  async almanachEntrer(ws, a, lieu) {
    let al = await this.almanach();
    if (al.pris && al.pris === Number(a.numero) && !LIEUX_BTTF.includes(lieu)) { await this.reposerAlmanach(); return; }   // de retour de 1955 : il est reposé ailleurs
    ws.send(JSON.stringify({ t: "almanach", a: this.publicAlmanach(al) }));
    const ta = await this.ctx.storage.get("affiche_taille"); if (typeof ta === "number") ws.send(JSON.stringify({ t: "affiche", taille: ta }));
  }
  quitter(ws) {
    const a = ws.deserializeAttachment();
    if (a && a.appel) { const autre = a.appelle ? a.appelle.a : a.en_appel; if (autre) this.envoyerAppel(autre, { t: "a_fin", de: a.numero, id: a.appelle && a.appelle.id }); return; }   // (une page d'appel fermée : l'autre est prévenu)
    if (!a || !a.lieu) return;
    if (LIEUX_BTTF.includes(a.lieu)) this.almanach().then(al => { if (al.pris === Number(a.numero)) return this.reposerAlmanach(); }).catch(() => {});
    this.finirSlow(ws, a);
    if (a.voix) { this.diffuserVoix(a.salleV, { t: "voix", numero: a.numero, on: false }, ws); a.voix = false; a.salleV = null; }   // (parti : son micro aussi)
    const lieu = a.lieu; a.lieu = null; try { ws.serializeAttachment(a); } catch (e) {}
    this.diffuser(lieu, { t: "part", numero: a.numero }, ws); this.diffuserComptes();
    if (lieu.startsWith("z-")) { this.diffuser(lieu, { t: "z_chef", numero: this.chefDe(lieu) }, ws); this.videApo().catch(() => {}); }
  }
  // (le chef des zombies d'un lieu le reste tant qu'il est là : un nouvel arrivant ne lui prend pas la main — avant, ses zombies vides effaçaient ceux de tout le monde)
  chefDe(lieu) { const n = this.presents(lieu).map(([, b]) => Number(b.numero)).filter(Number.isFinite); this.chefsZ = this.chefsZ || {};
    if (!n.length) { delete this.chefsZ[lieu]; return null; } if (!n.includes(this.chefsZ[lieu])) this.chefsZ[lieu] = Math.min(...n); return this.chefsZ[lieu]; }
  // (le dernier joueur quitte l'apocalypse : on note l'heure ; s'il revient vite — une connexion qui saute —, la cachette du fumigène ne change pas)
  async videApo() { if (this.ctx.getWebSockets().some(w => { const b = w.deserializeAttachment(); return b && b.lieu && b.lieu.startsWith("z-"); })) return; const f = await this.ctx.storage.get("z_fumi"); if (f) { f.vide = Date.now(); await this.ctx.storage.put("z_fumi", f); } }

  async changerEscalier(token, x) {
    const moi = this.moi(token, { tous: true }), bat = batValide(x.bat), etage = bat ? etageValide(x.etage) : null;
    if (bat && x.etage !== null && x.etage !== undefined && x.etage !== "" && etageValide(x.etage) === null) throw new Refus("L'étage va du rez-de-chaussée au 7e");
    if (x.bat && !bat) throw new Refus("Cet escalier n'existe pas à la caserne (il n'y avait pas de Q, T, U, V ni W)");
    this.sql.exec("UPDATE membres SET bat = ?, etage = ? WHERE email = ?", bat, etage, moi.email);
    return { ok: true, bat, etage };
  }
  // corriger son laissez-passer : nom, prénom, qualité, nom du Garde (le numéro et l'adresse de la caserne ne changent pas)
  async corrigerFiche(token, x) {
    const moi = this.moi(token, { tous: true });
    let nom = texte(x.nom, 40).toUpperCase(), prenom = texte(x.prenom, 40);
    if (!slug(nom) || !slug(prenom)) throw new Refus("Nom et prénom obligatoires");
    if (moi.admin) { nom = moi.nom; prenom = moi.prenom; }   // (l'administrateur garde son nom : c'est lui qui ouvre sa connexion)
    else if (this.estNomAdmin(prenom, nom)) throw new Refus("Ce nom est réservé à l'administrateur", 403);
    const qualite = QUALITES.includes(x.qualite) ? x.qualite : moi.qualite, parent = qualite === "Gendarme" ? nom : texte(x.parent, 40).toUpperCase() || nom;
    this.sql.exec("UPDATE membres SET nom = ?, prenom = ?, qualite = ?, parent = ? WHERE email = ?", nom, prenom, qualite, parent, moi.email);
    return { ok: true, nom, prenom, qualite, parent };
  }
  async changerPhoto(token, photo) {
    const moi = this.moi(token, { tous: true }), ok = photoValide(photo);
    if (!ok) throw new Refus("Photo invalide ou trop lourde");
    this.sql.exec("UPDATE membres SET photo = ? WHERE email = ?", ok, moi.email);
    return { ok: true };
  }

  // tous: true → aussi les comptes en attente ou refusés (pour leur statut, leur photo)
  moi(token, { tous = false } = {}) {
    const m = token && this.sql.exec("SELECT numero, nom, prenom, qualite, parent, email, admin, cree, photo IS NOT NULL AS a_photo, statut, motif, bat, etage, cree_admin FROM membres WHERE token = ?", token).toArray()[0];
    if (!m) {
      if (String(token).startsWith("adm-")) throw new Refus("Fais d'abord ton laissez-passer au poste de police", 403);
      throw new Refus("Laissez-passer inconnu", 401);
    }
    if (!tous && (m.statut || "valide") !== "valide") throw new Refus("Compte en attente de validation", 403);
    return this.public(m);
  }

  /* ----- L'appartement de l'escalier Z : ouvert ou non aux invités ; l'aménagement (où sont les meubles) ----- */
  reglage(cle) { const r = this.sql.exec("SELECT valeur FROM reglages WHERE cle = ?", cle).toArray()[0]; return r ? r.valeur : null; }
  appartOuvert() { return this.reglage("appart_ouvert") === "1"; }   // (fermé tant que l'administrateur ne l'a pas rouvert)
  async appart(token) { const m = this.moi(token); if (!m.admin && !APPART_INVITES.includes(Number(m.numero))) throw new Refus("Réservé", 403);
    let meubles = null; try { meubles = JSON.parse(this.reglage("appart_meubles") || "null"); } catch (e) {}
    return { ouvert: this.appartOuvert(), meubles }; }
  async majAppart(token, x) { await this.exigerAdmin(token);
    if (x && "ouvert" in x) this.sql.exec("INSERT OR REPLACE INTO reglages (cle, valeur) VALUES ('appart_ouvert', ?)", x.ouvert ? "1" : "0");
    if (x && x.meubles && typeof x.meubles === "object") { const j = JSON.stringify(x.meubles); if (j.length > 200000) throw new Refus("Aménagement trop lourd"); this.sql.exec("INSERT OR REPLACE INTO reglages (cle, valeur) VALUES ('appart_meubles', ?)", j); }
    return { ok: true, ouvert: this.appartOuvert() }; }

  /* ----- (10.262) les réglages d'un personnage (Clopin : sa taille, sa tête) : tout le monde les lit, l'administrateur seul les change ----- */
  async reglagePerso(token, cle) { await this.verifierAcces(token); let valeur = null; try { valeur = JSON.parse(this.reglage("perso_" + cle) || "null"); } catch (e) {} return { valeur }; }
  async majReglagePerso(token, cle, x) { await this.exigerAdmin(token); const v = x && x.valeur; if (!v || typeof v !== "object") throw new Refus("Réglage invalide");
    const propre = {}; for (const [k, n] of Object.entries(v)) { if (!/^[a-zA-Z]{1,12}$/.test(k) || typeof n !== "number" || !isFinite(n) || Math.abs(n) > 10) continue; propre[k] = Math.round(n * 1000) / 1000; }
    this.sql.exec("INSERT OR REPLACE INTO reglages (cle, valeur) VALUES (?, ?)", "perso_" + cle, JSON.stringify(propre)); return { ok: true, valeur: propre }; }

  /* ----- (10.273) la boussole de Jules Verne : chaque joueur la reçoit une fois, à son premier voyage en ballon ----- */
  async boussole(token) { const m = this.moi(token), n = Number(m.numero);
    if (await this.estAdmin(token) && this.reglage("boussole_raz1_" + n) !== "1") { this.sql.exec("DELETE FROM reglages WHERE cle = ?", "boussole_" + n); this.sql.exec("INSERT OR REPLACE INTO reglages (cle, valeur) VALUES (?, '1')", "boussole_raz1_" + n); return { a: false, raz: true }; }   /* (10.277 : une seule fois, l'administrateur repart de zéro pour refaire l'aventure) */
    return { a: this.reglage("boussole_" + n) === "1" }; }
  async donnerBoussole(token) { const m = this.moi(token); this.sql.exec("INSERT OR REPLACE INTO reglages (cle, valeur) VALUES (?, '1')", "boussole_" + Number(m.numero)); return { ok: true }; }

  /* ----- La borne de jeux : l'administrateur seul ajoute ou retire ----- */
  // (10.238) la galerie du peintre : les croquis accrochés (les plus récents d'abord) ; on accroche le sien (il remplace le précédent)
  async portraits(token) { await this.verifierAcces(token); return { portraits: this.sql.exec("SELECT numero, nom, img, cree FROM portraits ORDER BY cree DESC LIMIT 24").toArray() }; }
  async accrocherPortrait(token, x) { const moi = this.moi(token), img = x && typeof x.img === "string" && /^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(x.img) && x.img.length <= 120000 ? x.img : null;
    if (!img) throw new Refus("Croquis invalide ou trop lourd");
    this.sql.exec("INSERT INTO portraits (numero, nom, img, cree) VALUES (?, ?, ?, ?) ON CONFLICT(numero) DO UPDATE SET nom = excluded.nom, img = excluded.img, cree = excluded.cree", Number(moi.numero), moi.prenom, img, new Date().toISOString());
    return { ok: true }; }
  async decrocherPortrait(token) { const moi = this.moi(token); this.sql.exec("DELETE FROM portraits WHERE numero = ?", Number(moi.numero)); return { ok: true }; }
  // le classement du flipper : le meilleur score de chacun, les 3 premiers
  classementFlipper(jeu = "flipper") {
    return this.sql.exec("SELECT nom, MAX(score) AS score FROM flipper_scores WHERE COALESCE(jeu, 'flipper') = ? GROUP BY numero ORDER BY score DESC LIMIT ?", jeu, jeu === "goonies" ? 5 : 3).toArray().map(r => ({ nom: r.nom, score: r.score }));
  }
  async scoreFlipper(token, x, jeu = "flipper") {
    jeu = ["flechettes", "tir", "pingpong", "babyfoot", "goonies"].includes(jeu) ? jeu : "flipper";   // (goonies : la borne d'arcade du bar)
    const moi = this.moi(token), score = Math.max(0, Math.min(jeu === "flechettes" ? 540 : jeu === "tir" ? 50 : jeu === "pingpong" || jeu === "babyfoot" ? 99 : 99999999, Math.floor(Number(x && x.score) || 0)));
    if (score > 0) this.sql.exec("INSERT INTO flipper_scores (numero, nom, score, cree, jeu) VALUES (?, ?, ?, ?, ?)", Number(moi.numero), moi.prenom, score, new Date().toISOString(), jeu);
    const top = this.classementFlipper(jeu); for (const l of jeu === "tir" || jeu === "pingpong" ? ["grande"] : ["fetes", "cave"]) this.diffuser(l, { t: "flipper", jeu, top });   // (le stand de tir et le ping-pong sont au sous-sol de la grande cour)
    const record = this.sql.exec("SELECT MAX(score) AS s FROM flipper_scores WHERE numero = ? AND COALESCE(jeu, 'flipper') = ?", Number(moi.numero), jeu).toArray()[0];
    return { top, record: (record && record.s) || 0 };
  }
  async jeux(token) {
    await this.verifierAcces(token);
    return this.sql.exec("SELECT id, titre, console, nom_fichier, taille, cree, jaquette FROM jeux WHERE complet = 1 ORDER BY titre COLLATE NOCASE").toArray();
  }
  async nouveauJeu(token, x) {
    await this.exigerAdmin(token);
    const CONSOLES = ["snes", "nes", "gb", "gba", "segaMD", "segaMS", "segaGG", "n64", "atari2600", "pce"];
    const titre = texte(x.titre, 80), taille = Number(x.taille), morceaux = Math.ceil(taille / MORCEAU);
    if (!titre) throw new Refus("Donne un titre au jeu");
    if (!CONSOLES.includes(x.console)) throw new Refus("Console inconnue");
    if (!(taille > 0 && taille <= JEU_MAX)) throw new Refus("Fichier trop lourd (32 Mo maximum)");
    this.sql.exec("INSERT INTO jeux (titre, console, nom_fichier, taille, morceaux, cree, jaquette) VALUES (?, ?, ?, ?, ?, ?, ?)",
      titre, x.console, texte(x.nom_fichier, 120).replace(/[^\w.\- ]/g, "_") || "jeu.bin", taille, morceaux, new Date().toISOString(), jaquette(x.jaquette));
    return { id: this.sql.exec("SELECT last_insert_rowid() AS id").one().id, morceaux, taille_morceau: MORCEAU };
  }
  async morceauJeu(token, id, n, data) {
    await this.exigerAdmin(token);
    const j = this.sql.exec("SELECT * FROM jeux WHERE id = ?", Number(id)).toArray()[0];
    if (!j) throw new Refus("Jeu introuvable", 404);
    n = Number(n);
    if (!(n >= 0 && n < j.morceaux) || data.byteLength > MORCEAU) throw new Refus("Morceau invalide");
    this.sql.exec("INSERT OR REPLACE INTO jeux_morceaux (jeu, n, data) VALUES (?, ?, ?)", j.id, n, data);
    const recus = this.sql.exec("SELECT COUNT(*) AS c FROM jeux_morceaux WHERE jeu = ?", j.id).one().c;
    if (recus === j.morceaux) this.sql.exec("UPDATE jeux SET complet = 1 WHERE id = ?", j.id);
    return { ok: true, complet: recus === j.morceaux };
  }
  // le fichier d'un jeu est envoyé morceau par morceau (un gros jeu dépasserait la taille d'un message)
  async infoJeu(token, id) {
    await this.verifierAcces(token);
    const j = this.sql.exec("SELECT taille, morceaux, nom_fichier FROM jeux WHERE id = ? AND complet = 1", Number(id)).toArray()[0];
    return j ? { taille: j.taille, morceaux: j.morceaux, nom: j.nom_fichier } : null;
  }
  async morceauFichier(token, id, n) {
    await this.verifierAcces(token);
    const m = this.sql.exec("SELECT data FROM jeux_morceaux WHERE jeu = ? AND n = ?", Number(id), Number(n)).toArray()[0];
    if (!m) throw new Refus("Morceau manquant", 404);
    return m.data;
  }
  async jaquetteJeu(token, id, x) {
    await this.exigerAdmin(token);
    this.sql.exec("UPDATE jeux SET jaquette = ? WHERE id = ?", jaquette(x.jaquette), Number(id));
    return { ok: true };
  }
  /* ----- La discothèque du DJ : tous les anciens validés peuvent déposer ----- */
  musiques(token) {
    this.moi(token);
    return this.sql.exec("SELECT id, titre, artiste, auteur, auteur_nom, taille, duree, cree, type FROM musiques WHERE complet = 1 ORDER BY id DESC").toArray();
  }
  nouvelleMusique(token, x) {
    const moi = this.moi(token);
    const titre = texte(x.titre, 90), artiste = texte(x.artiste, 60), taille = Number(x.taille), type = String(x.type || "");
    if (!titre) throw new Refus("Donne un titre à la musique");
    const video = /^video\/(mp4|webm|quicktime)$/.test(type);   // (un clip vidéo : il passe sur le grand écran de la scène)
    if (!video && !/^audio\/(mpeg|mp3|mp4|x-m4a|aac|ogg|wav|x-wav|webm)$/.test(type)) throw new Refus("Seuls les fichiers audio (MP3, M4A, OGG…) et vidéo (MP4) sont acceptés");
    if (!(taille > 0 && taille <= (video ? VIDEO_MAX : MUSIQUE_MAX))) throw new Refus(video ? "Vidéo trop lourde (150 Mo maximum)" : "Fichier trop lourd (50 Mo maximum par musique)");
    const total = this.sql.exec("SELECT COALESCE(SUM(taille), 0) AS t FROM musiques").one().t;
    if (total + taille > DISCO_MAX) throw new Refus("La discothèque est pleine : demande à l'administrateur de faire de la place");
    const morceaux = Math.ceil(taille / MORCEAU);
    this.sql.exec("INSERT INTO musiques (titre, artiste, auteur, auteur_nom, type, taille, morceaux, duree, cree) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
      titre, artiste, Number(moi.numero), `${moi.prenom} ${moi.nom}`, type, taille, morceaux, Number(x.duree) > 0 ? Math.min(3600, Number(x.duree)) : null, new Date().toISOString());
    return { id: this.sql.exec("SELECT last_insert_rowid() AS id").one().id, morceaux, taille_morceau: MORCEAU };
  }
  morceauMusique(token, id, n, data) {
    const moi = this.moi(token);
    const m = this.sql.exec("SELECT * FROM musiques WHERE id = ?", Number(id)).toArray()[0];
    if (!m) throw new Refus("Musique introuvable", 404);
    if (m.auteur !== Number(moi.numero)) throw new Refus("Ce n'est pas ta musique", 403);
    n = Number(n);
    if (!(n >= 0 && n < m.morceaux) || data.byteLength > MORCEAU) throw new Refus("Morceau invalide");
    this.sql.exec("INSERT OR REPLACE INTO musiques_morceaux (m, n, data) VALUES (?, ?, ?)", m.id, n, data);
    const recus = this.sql.exec("SELECT COUNT(*) AS c FROM musiques_morceaux WHERE m = ?", m.id).one().c;
    if (recus === m.morceaux) this.sql.exec("UPDATE musiques SET complet = 1 WHERE id = ?", m.id);
    return { ok: true, complet: recus === m.morceaux };
  }
  infoMusique(token, id) {
    this.moi(token);
    const m = this.sql.exec("SELECT taille, morceaux, type FROM musiques WHERE id = ? AND complet = 1", Number(id)).toArray()[0];
    return m || null;
  }
  morceauDeMusique(token, id, n) {
    this.moi(token);
    const m = this.sql.exec("SELECT data FROM musiques_morceaux WHERE m = ? AND n = ?", Number(id), Number(n)).toArray()[0];
    if (!m) throw new Refus("Morceau manquant", 404);
    return m.data;
  }
  async retirerMusique(token, id) {
    const moi = this.moi(token), admin = await this.estAdmin(token);
    const m = this.sql.exec("SELECT auteur FROM musiques WHERE id = ?", Number(id)).toArray()[0];
    if (!m) throw new Refus("Musique introuvable", 404);
    if (!admin && m.auteur !== Number(moi.numero)) throw new Refus("Seul celui qui l'a déposée (ou l'administrateur) peut la retirer", 403);
    this.sql.exec("DELETE FROM musiques_morceaux WHERE m = ?", Number(id));
    this.sql.exec("DELETE FROM musiques WHERE id = ?", Number(id));
    const dj = await this.etatDJ();
    if (dj.courant && dj.courant.id === Number(id)) dj.courant = null;
    dj.file = dj.file.filter(f => f.id !== Number(id));
    await this.majDJ(dj);
    return { ok: true };
  }
  /* ----- La télé du salon : l'administrateur seul y met ses vidéos ; chaque vidéo est une chaîne ----- */
  teleListe(token) {
    this.moi(token);
    return this.sql.exec("SELECT id, titre, type, taille, cree FROM tele WHERE complet = 1 ORDER BY id").toArray();
  }
  async nouvelleTele(token, x) {
    if (!(await this.estAdmin(token))) throw new Refus("Réservé à l'administrateur", 403);
    const titre = texte(x.titre, 90) || "Sans titre", taille = Number(x.taille), type = String(x.type || "");
    if (!/^video\/(mp4|webm|quicktime)$/.test(type)) throw new Refus("Seules les vidéos (MP4) sont acceptées");
    if (!(taille > 0 && taille <= TELE_VIDEO_MAX)) throw new Refus("Vidéo trop lourde (300 Mo maximum)");
    const total = this.sql.exec("SELECT COALESCE(SUM(taille), 0) AS t FROM tele").one().t;
    if (total + taille > TELE_MAX) throw new Refus("La bibliothèque de la télé est pleine (3 Go) : retire une vidéo");
    const morceaux = Math.ceil(taille / MORCEAU);
    this.sql.exec("INSERT INTO tele (titre, type, taille, morceaux, cree) VALUES (?, ?, ?, ?, ?)", titre, type, taille, morceaux, new Date().toISOString());
    return { id: this.sql.exec("SELECT last_insert_rowid() AS id").one().id, morceaux, taille_morceau: MORCEAU };
  }
  async morceauTele(token, id, n, data) {
    if (!(await this.estAdmin(token))) throw new Refus("Réservé à l'administrateur", 403);
    const v = this.sql.exec("SELECT * FROM tele WHERE id = ?", Number(id)).toArray()[0];
    if (!v) throw new Refus("Vidéo introuvable", 404);
    n = Number(n);
    if (!(n >= 0 && n < v.morceaux) || data.byteLength > MORCEAU) throw new Refus("Morceau invalide");
    this.sql.exec("INSERT OR REPLACE INTO tele_morceaux (v, n, data) VALUES (?, ?, ?)", v.id, n, data);
    const recus = this.sql.exec("SELECT COUNT(*) AS c FROM tele_morceaux WHERE v = ?", v.id).one().c;
    if (recus === v.morceaux) this.sql.exec("UPDATE tele SET complet = 1 WHERE id = ?", v.id);
    return { ok: true, complet: recus === v.morceaux };
  }
  infoTele(token, id) {
    this.moi(token);
    return this.sql.exec("SELECT taille, morceaux, type FROM tele WHERE id = ? AND complet = 1", Number(id)).toArray()[0] || null;
  }
  morceauDeTele(token, id, n) {
    this.moi(token);
    const m = this.sql.exec("SELECT data FROM tele_morceaux WHERE v = ? AND n = ?", Number(id), Number(n)).toArray()[0];
    if (!m) throw new Refus("Morceau manquant", 404);
    return m.data;
  }
  // la copie d'une vidéo dans son propre « coffre » (un Durable Object par vidéo) : la lecture ne passe plus par le registre, qui sert toute la Matrice
  teleLire(id, n) { const m = this.sql.exec("SELECT data FROM tele_morceaux WHERE v = ? AND n = ?", Number(id), Number(n)).toArray()[0]; return m ? m.data : null; }
  teleEcrire(id, n, data) { this.sql.exec("INSERT OR REPLACE INTO tele_morceaux (v, n, data) VALUES (?, ?, ?)", Number(id), Number(n), data); return true; }
  teleVider(id) { this.sql.exec("DELETE FROM tele_morceaux WHERE v = ?", Number(id)); return true; }
  async retirerTele(token, id) {
    if (!(await this.estAdmin(token))) throw new Refus("Réservé à l'administrateur", 403);
    this.sql.exec("DELETE FROM tele_morceaux WHERE v = ?", Number(id));
    this.sql.exec("DELETE FROM tele WHERE id = ?", Number(id));
    return { ok: true };
  }
  // ce qui passe chez le DJ (pour toute la salle des fêtes), et la file d'attente
  async etatDJ() { return (await this.ctx.storage.get("dj")) || { courant: null, file: [] }; }
  // le titre qui viendra après celui-ci (la file d'attente, sinon la discothèque) : chacun le charge à l'avance
  prochainDJ(dj) { if (!dj.courant) return null; if (dj.file.length) return dj.file[0];
    if (dj.prochain && dj.prochain.par === "la discothèque" && dj.prochain.id !== dj.courant.id) return dj.prochain;   // (déjà tiré au sort : on le garde)
    const m = this.auHasardDJ(dj); return m ? this.ficheDJ(m, "la discothèque") : null; }
  // la discothèque au hasard, musiques et clips mêlés : ni le titre en cours, ni les derniers passés
  auHasardDJ(dj) { const tous = this.sql.exec("SELECT id FROM musiques WHERE complet = 1").toArray().map(r => r.id); if (!tous.length) return null;
    const recents = new Set([dj.courant && dj.courant.id, ...(dj.histo || []).slice(-Math.min(8, Math.floor(tous.length / 2))).map(h => h.id)]), libres = tous.filter(i => !recents.has(i));
    const l = libres.length ? libres : tous.filter(i => !dj.courant || i !== dj.courant.id); return (l.length ? l : tous)[Math.floor(Math.random() * (l.length || tous.length))]; }
  async majDJ(dj) { dj.prochain = this.prochainDJ(dj); await this.ctx.storage.put("dj", dj); for (const l of LIEUX_MATRICE) this.diffuser(l, { t: "dj", dj }); }
  ficheDJ(id, qui) {
    const m = this.sql.exec("SELECT id, titre, artiste, duree, type FROM musiques WHERE id = ? AND complet = 1", Number(id)).toArray()[0];
    return m ? { id: m.id, titre: m.titre, artiste: m.artiste, duree: m.duree, par: qui, ...(/^video\//.test(m.type || "") ? { video: true } : {}) } : null;
  }
  // le titre suivant : celui de la file d'attente ; si elle est vide, on enchaîne sur le titre suivant de la discothèque (et on reboucle)
  async suivantDJ(dj, direct = false) {
    if (dj.courant) { const { debut, ...h } = dj.courant; dj.histo = [...(dj.histo || []), h].slice(-20); }   // (pour revenir au titre d'avant)
    let f = dj.file.shift();
    if (!f) { const p = dj.prochain && dj.prochain.par === "la discothèque" && (!dj.courant || dj.prochain.id !== dj.courant.id) ? dj.prochain.id : this.auHasardDJ(dj);   /* (au hasard — celui annoncé à l'avance, déjà chargé chez chacun) */
      f = p ? this.ficheDJ(p, "la discothèque") : null; }
    dj.courant = f ? { ...f, debut: Date.now() + (direct ? 0 : 1500) } : null;
  }

  async retirerJeu(token, id) {
    await this.exigerAdmin(token);
    this.sql.exec("DELETE FROM jeux_morceaux WHERE jeu = ?", Number(id));
    this.sql.exec("DELETE FROM jeux WHERE id = ?", Number(id));
    return { ok: true };
  }

  /* ----- Validation des inscriptions par l'administrateur ----- */
  statut(token) { return this.moi(token, { tous: true }); }
  async demandes(token) {
    await this.exigerAdmin(token);
    return this.sql.exec("SELECT numero, nom, prenom, qualite, parent, email, cree, photo IS NOT NULL AS a_photo FROM membres WHERE statut = 'attente' AND mdp_hash IS NOT NULL ORDER BY numero")
      .toArray().map(m => ({ ...m, numero: numero(m.numero), a_photo: !!m.a_photo }));
  }
  // l'administrateur crée lui-même un compte (déjà validé, avec le mot de passe qu'il choisit) : il n'a plus qu'à donner prénom, nom et mot de passe
  async creerCompte(token, x) {
    await this.exigerAdmin(token);
    const nom = texte(x.nom, 40).toUpperCase(), prenom = texte(x.prenom, 40);
    if (!slug(nom) || !slug(prenom)) throw new Refus("Nom et prénom obligatoires");
    if (this.estNomAdmin(prenom, nom)) throw new Refus("Ce nom est celui de l'administrateur");
    const mdp = String(x.motdepasse || "");
    if (mdp.length < 8) throw new Refus("Le mot de passe doit faire au moins 8 caractères");
    if (this.sql.exec("SELECT prenom, nom FROM membres").toArray().some(m => slug(m.prenom) === slug(prenom) && slug(m.nom) === slug(nom))) throw new Refus("Il existe déjà un compte à ce prénom et ce nom");
    const qualite = QUALITES.includes(x.qualite) ? x.qualite : QUALITES[0];
    const parent = qualite === "Gendarme" ? nom : texte(x.parent, 40).toUpperCase() || nom;
    const n = ((await this.ctx.storage.get("dernier")) || 0) + 1;
    await this.ctx.storage.put("dernier", n);
    let email = `${slug(prenom)}.${slug(nom)}@${DOMAINE}`;
    if (this.sql.exec("SELECT 1 FROM membres WHERE email = ?", email).toArray().length) email = `${slug(prenom)}.${slug(nom)}.${numero(n)}@${DOMAINE}`;
    const quand = new Date().toISOString();
    this.sql.exec(`INSERT INTO membres (numero, nom, prenom, qualite, parent, email, token, cree, mdp_hash, statut, decide, cree_admin) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'valide', ?, 1)`,
      n, nom, prenom, qualite, parent, email, crypto.randomUUID(), quand, await hacher(mdp), quand);
    return { numero: numero(n), prenom, nom, qualite, email };
  }
  // les comptes créés par l'administrateur, tant que leur titulaire n'a pas choisi son propre mot de passe
  async comptesCrees(token) {
    await this.exigerAdmin(token);
    return this.sql.exec("SELECT numero, nom, prenom, qualite, cree FROM membres WHERE cree_admin = 1 ORDER BY numero DESC").toArray().map(m => ({ ...m, numero: numero(m.numero) }));
  }
  // l'administrateur ouvre un de ces comptes (pour préparer la carte, essayer) ; seulement ceux-là
  async sessionCompte(token, num) {
    await this.exigerAdmin(token);
    const m = this.sql.exec("SELECT * FROM membres WHERE numero = ?", Number(num)).toArray()[0];
    if (!m) throw new Refus("Membre introuvable", 404);
    if (!m.cree_admin) throw new Refus("Seulement les comptes que tu as créés, tant que leur titulaire n'a pas changé son mot de passe", 403);
    return { token: m.token, moi: this.public(m) };
  }
  // changer son mot de passe (réglages)
  async changerMotDePasse(token, x) {
    const moi = this.moi(token); if (moi.admin) throw new Refus("Le mot de passe de l'administrateur se change dans Cloudflare");
    const m = this.sql.exec("SELECT numero, mdp_hash FROM membres WHERE token = ?", token).toArray()[0];
    if (!m || !m.mdp_hash || !(await verifier(String(x.ancien || ""), m.mdp_hash))) throw new Refus("Mot de passe actuel incorrect", 403);
    const mdp = String(x.nouveau || ""); if (mdp.length < 8) throw new Refus("Le nouveau mot de passe doit faire au moins 8 caractères");
    // nouveau jeton : toute autre session ouverte sur ce compte (celle de l'administrateur, par exemple) est fermée
    const jeton = crypto.randomUUID();
    this.sql.exec("UPDATE membres SET mdp_hash = ?, cree_admin = 0, token = ? WHERE numero = ?", await hacher(mdp), jeton, m.numero);
    return { ok: true, token: jeton };
  }
  // « en ce moment à la caserne » : on se signale (toutes les minutes, l'appli ouverte), et l'on reçoit qui est là (vu il y a moins de 3 minutes)
  presence(token) {
    const moi = this.moi(token), maintenant = Date.now();
    this.sql.exec("UPDATE membres SET vu = ? WHERE token = ?", new Date(maintenant).toISOString(), token);
    const seuil = new Date(maintenant - 3 * 60e3).toISOString();
    return this.sql.exec("SELECT numero, nom, prenom, admin, photo IS NOT NULL AS a_photo FROM membres WHERE vu > ? AND (statut IS NULL OR statut = 'valide') ORDER BY prenom", seuil).toArray()
      .map(m => ({ numero: numero(m.numero), nom: m.nom, prenom: m.prenom, admin: !!m.admin, a_photo: !!m.a_photo, moi: m.numero === Number(moi.numero) }));
  }
  async decider(token, num, x) {
    await this.exigerAdmin(token);
    const m = this.sql.exec("SELECT numero, statut FROM membres WHERE numero = ?", Number(num)).toArray()[0];
    if (!m) throw new Refus("Membre introuvable", 404);
    if (x.decision === "valider") this.sql.exec("UPDATE membres SET statut = 'valide', motif = NULL, decide = ? WHERE numero = ?", new Date().toISOString(), m.numero);
    else if (x.decision === "refuser") this.sql.exec("UPDATE membres SET statut = 'refuse', motif = ?, decide = ? WHERE numero = ?", texte(x.motif, 1000) || null, new Date().toISOString(), m.numero);
    else throw new Refus("Décision inconnue");
    return { ok: true };
  }
  // demande refusée : le demandeur peut effacer sa demande pour en refaire une
  async abandonner(token) {
    const moi = this.moi(token, { tous: true });
    if (moi.statut !== "refuse") throw new Refus("Seule une demande refusée peut être retirée");
    this.sql.exec("DELETE FROM membres WHERE email = ?", moi.email);
    return { ok: true };
  }

  async boite(token) {
    const moi = this.moi(token);
    const liste = col => this.sql.exec(`SELECT id, de, a, sujet, texte, envoye, lu, chiffre FROM messages WHERE ${col} = ? ORDER BY id DESC LIMIT 200`, moi.email).toArray();
    return { moi, recus: liste("a"), envoyes: liste("de") };
  }

  // ---- les notifications ----
  async clesVapid() { if (this._vapid) return this._vapid; let k = await this.ctx.storage.get("vapid");
    if (!k) { const p = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]); k = { prive: await crypto.subtle.exportKey("jwk", p.privateKey), pub: b64u(await crypto.subtle.exportKey("raw", p.publicKey)) }; await this.ctx.storage.put("vapid", k); }
    this._vapid = { pub: k.pub, cle: await crypto.subtle.importKey("jwk", k.prive, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]) }; return this._vapid; }
  async pushCle() { return { cle: (await this.clesVapid()).pub }; }
  pushAbonner(token, x) { const moi = this.moi(token), s = (x && x.sub) || {}, k = s.keys || {};
    if (!/^https:\/\//.test(s.endpoint || "") || String(s.endpoint).length > 1000 || typeof k.p256dh !== "string" || typeof k.auth !== "string" || k.p256dh.length > 200 || k.auth.length > 100) throw new Refus("Abonnement invalide");
    this.sql.exec("INSERT OR REPLACE INTO push (endpoint, email, p256dh, auth, cree) VALUES (?, ?, ?, ?, ?)", s.endpoint, moi.email, k.p256dh, k.auth, new Date().toISOString()); return { ok: true }; }
  pushDesabonner(token, x) { const moi = this.moi(token); this.sql.exec("DELETE FROM push WHERE endpoint = ? AND email = ?", String((x && x.endpoint) || ""), moi.email); return { ok: true }; }
  async pushEssai(token) { const moi = this.moi(token); const n = await this.pousser(moi.email, { titre: "🔔 Caserne Nouvelle-France", corps: "Les notifications marchent : tu seras prévenu du courrier et des mises à jour.", tag: "essai" }); return { ok: true, appareils: n }; }
  async pousser(email, d) { let n = 0; for (const s of this.sql.exec("SELECT * FROM push WHERE email = ?", email).toArray()) if (await this.pousserUn(s, d)) n++; return n; }
  async pousserAdmins(d) { const l = this.sql.exec("SELECT email FROM membres WHERE (admin = 1 OR numero = 1) AND email IS NOT NULL").toArray(); let n = 0; for (const e of new Set(l.map(r => r.email))) n += await this.pousser(e, d); return n; }   // (l'administrateur seul — le badge 0001)
  async pousserTous(d) { const l = this.sql.exec("SELECT * FROM push").toArray(); for (let i = 0; i < l.length; i += 20) await Promise.all(l.slice(i, i + 20).map(s => this.pousserUn(s, d))); return l.length; }
  async pousserUn(s, d) {
    try { const V = await this.clesVapid(), enc = new TextEncoder(), now = Math.floor(Date.now() / 1000);
      const h = b64u(enc.encode(JSON.stringify({ typ: "JWT", alg: "ES256" }))), p = b64u(enc.encode(JSON.stringify({ aud: new URL(s.endpoint).origin, exp: now + 12 * 3600, sub: "mailto:vaguemestre@caserne-nouvelle-france.fr" })));
      const jwt = h + "." + p + "." + b64u(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, V.cle, enc.encode(h + "." + p)));
      // le chiffrement (aes128gcm) : une clé éphémère, le secret partagé avec l'appareil, et son secret d'authentification
      const uaPub = deB64u(s.p256dh), auth = deB64u(s.auth), eph = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]);
      const asPub = new Uint8Array(await crypto.subtle.exportKey("raw", eph.publicKey)), ua = await crypto.subtle.importKey("raw", uaPub, { name: "ECDH", namedCurve: "P-256" }, false, []);
      const secret = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: ua }, eph.privateKey, 256));
      const hkdf = async (salt, ikm, info, n) => new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt, info }, await crypto.subtle.importKey("raw", ikm, "HKDF", false, ["deriveBits"]), n * 8));
      const ikm = await hkdf(auth, secret, colle(enc.encode("WebPush: info\0"), uaPub, asPub), 32), sel = crypto.getRandomValues(new Uint8Array(16));
      const cek = await hkdf(sel, ikm, enc.encode("Content-Encoding: aes128gcm\0"), 16), nonce = await hkdf(sel, ikm, enc.encode("Content-Encoding: nonce\0"), 12);
      const ct = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: nonce }, await crypto.subtle.importKey("raw", cek, "AES-GCM", false, ["encrypt"]), colle(enc.encode(JSON.stringify(d)), new Uint8Array([2]))));
      const r = await fetch(s.endpoint, { method: "POST", headers: { "Content-Encoding": "aes128gcm", "Content-Type": "application/octet-stream", TTL: "172800", Urgency: "high", Authorization: `vapid t=${jwt}, k=${V.pub}` }, body: colle(sel, new Uint8Array([0, 0, 16, 0, 65]), asPub, ct) });
      if (r.status === 404 || r.status === 410) this.sql.exec("DELETE FROM push WHERE endpoint = ?", s.endpoint);   // (l'appareil s'est désabonné)
      return r.ok; } catch (e) { return false; } }
  // une nouvelle version est en ligne : on prévient tout le monde, une seule fois
  async verifierVersion(v) { v = String(v || ""); if (!/^[\d.]{1,12}$/.test(v)) return false; const avant = await this.ctx.storage.get("version_annoncee"); if (avant === v) return false;
    await this.ctx.storage.put("version_annoncee", v); if (avant) await this.pousserAdmins({ titre: "🆕 Mise à jour disponible", corps: `La version ${v} de la caserne est arrivée. Ouvre l'appli pour la découvrir !`, tag: "maj" }); return true; }   // (seulement l'administrateur : les autres la voient en ouvrant l'appli — trop de notifications sinon)
  annoncerCourrier(moi, a) { if (a === moi.email) return; this.ctx.waitUntil(this.pousser(a, { titre: "📬 Le vaguemestre", corps: `Du courrier de ${moi.prenom} ${moi.nom} t'attend.`, tag: "courrier" }).catch(() => {})); }   // (le nom de l'expéditeur seulement, jamais le message)
  async envoyer(token, lettre) {
    const moi = this.moi(token);
    const a = texte(lettre.a, 120).toLowerCase();
    if (!this.sql.exec("SELECT 1 FROM membres WHERE email = ?", a).toArray().length) throw new Refus("Destinataire inconnu");
    if (lettre.chiffre) {
      // message chiffré de bout en bout : le serveur ne garde qu'un contenu illisible
      const c = lettre.chiffre;
      if (typeof c.iv !== "string" || typeof c.ct !== "string" || typeof c.cle !== "string" || c.ct.length > 40000) throw new Refus("Message chiffré invalide");
      this.sql.exec("INSERT INTO messages (de, a, sujet, texte, envoye, chiffre) VALUES (?, ?, ?, ?, ?, ?)",
        moi.email, a, "🔒", "", new Date().toISOString(), JSON.stringify({ iv: c.iv, ct: c.ct, cle: c.cle }));
      this.annoncerCourrier(moi, a); return { ok: true };
    }
    const sujet = texte(lettre.sujet, 120) || "(sans objet)", corps = texte(lettre.texte, 5000);
    if (!corps) throw new Refus("Le message est vide");
    this.sql.exec("INSERT INTO messages (de, a, sujet, texte, envoye) VALUES (?, ?, ?, ?, ?)", moi.email, a, sujet, corps, new Date().toISOString()); this.annoncerCourrier(moi, a);
    return { ok: true };
  }

  /* ----- Clés du courrier chiffré et code de liaison (verso de la carte) -----
     Le code de liaison ne quitte jamais l'appareil : le serveur ne reçoit que
     - la clé privée verrouillée par ce code (illisible sans lui),
     - une « preuve » dérivée du code, qu'il garde chiffrée de façon irréversible. */
  async mesCles(token) {
    const moi = this.moi(token);
    const m = this.sql.exec("SELECT cle_pub, cle_privee FROM membres WHERE email = ?", moi.email).toArray()[0];
    return { cle_pub: m.cle_pub || null, cle_privee: m.cle_privee ? JSON.parse(m.cle_privee) : null };
  }
  async enregistrerCles(token, x) {
    const moi = this.moi(token);
    const m = this.sql.exec("SELECT cle_pub FROM membres WHERE email = ?", moi.email).toArray()[0];
    if (m.cle_pub && !x.renouveler) throw new Refus("Les clés de ce compte existent déjà");   // (renouveler : le membre a perdu son code ; son ancien courrier chiffré ne se lira plus)
    const ok = typeof x.cle_pub === "string" && x.cle_pub.length < 2000 && x.cle_privee && typeof x.cle_privee.ct === "string"
      && typeof x.preuve === "string" && /^[0-9a-f]{64}$/.test(x.preuve);
    if (!ok) throw new Refus("Clés invalides");
    this.sql.exec("UPDATE membres SET cle_pub = ?, cle_privee = ?, liaison_hash = ? WHERE email = ?",
      x.cle_pub, JSON.stringify(x.cle_privee), await hacher(x.preuve), moi.email);
    return { ok: true };
  }
  // changer son code de liaison : la même clé privée, reverrouillée avec le nouveau code
  async changerCode(token, x) {
    const moi = this.moi(token);
    const ok = x.cle_privee && typeof x.cle_privee.ct === "string" && typeof x.preuve === "string" && /^[0-9a-f]{64}$/.test(x.preuve);
    if (!ok) throw new Refus("Code invalide");
    if (!this.sql.exec("SELECT 1 FROM membres WHERE email = ? AND cle_pub IS NOT NULL", moi.email).toArray().length) throw new Refus("Pas encore de clés sur ce compte");
    this.sql.exec("UPDATE membres SET cle_privee = ?, liaison_hash = ? WHERE email = ?", JSON.stringify(x.cle_privee), await hacher(x.preuve), moi.email);
    return { ok: true };
  }

  /* ----- Signalements : « un problème ? » → boîte que seul l'administrateur voit ----- */
  async signaler(token, x) {
    const moi = this.moi(token);
    const CATS = ["Connexion", "Laissez-passer", "Courrier", "Photos et publications", "Affichage", "Autre"];
    const t = texte(x.texte, 4000); if (!t) throw new Refus("Décris ton problème");
    this.sql.exec("INSERT INTO signalements (auteur, categorie, texte, appareil, cree) VALUES (?, ?, ?, ?, ?)",
      moi.email, CATS.includes(x.categorie) ? x.categorie : "Autre", t, texte(x.appareil, 300), new Date().toISOString());
    return { ok: true };
  }
  async signalements(token) {
    await this.exigerAdmin(token);
    const qui = this.auteurs();
    return this.sql.exec("SELECT * FROM signalements ORDER BY traite, id DESC LIMIT 300").toArray().map(x => ({ ...x, de: qui(x.auteur) }));
  }
  async majSignalement(token, id, x) {
    await this.exigerAdmin(token);
    if (x.lu) this.sql.exec("UPDATE signalements SET lu = 1 WHERE id = ?", Number(id));
    if (x.traite !== undefined) this.sql.exec("UPDATE signalements SET traite = ?, lu = 1 WHERE id = ?", x.traite ? 1 : 0, Number(id));
    return { ok: true };
  }

  // connexion d'un deuxième écran avec le code du verso (prénom + nom + preuve du code)
  async liaison({ prenom, nom, preuve }) {
    const p = slug(prenom), n = slug(nom), maintenant = new Date();
    const candidats = this.sql.exec("SELECT * FROM membres WHERE liaison_hash IS NOT NULL").toArray().filter(m => slug(m.prenom) === p && slug(m.nom) === n);
    for (const m of candidats) {
      if (m.bloque_jusqua && new Date(m.bloque_jusqua) > maintenant) throw new Refus(`Trop d'essais : réessayez dans ${BLOCAGE_MIN} minutes`, 429);
    }
    for (const m of candidats) {
      if (await verifier(preuve, m.liaison_hash)) {
        this.sql.exec("UPDATE membres SET essais = 0, bloque_jusqua = NULL WHERE numero = ?", m.numero);
        return { token: m.token, moi: this.public(m), cle_privee: JSON.parse(m.cle_privee) };
      }
    }
    for (const m of candidats) {
      const essais = (m.essais || 0) + 1;
      if (essais >= ESSAIS_MAX) this.sql.exec("UPDATE membres SET essais = 0, bloque_jusqua = ? WHERE numero = ?", new Date(maintenant.getTime() + BLOCAGE_MIN * 60000).toISOString(), m.numero);
      else this.sql.exec("UPDATE membres SET essais = ? WHERE numero = ?", essais, m.numero);
    }
    throw new Refus("Prénom, nom ou code de liaison incorrect", 401);
  }

  /* ----- Bibliothèque, anecdotes, commentaires : partagés entre tous les appareils ----- */
  auteurs() {
    const m = {};
    for (const x of this.sql.exec("SELECT email, prenom, nom, numero FROM membres").toArray()) m[x.email] = x;
    return e => { const a = m[e]; return a ? { nom: `${a.prenom} ${a.nom.charAt(0)}.`, ini: (a.prenom[0] + a.nom[0]).toUpperCase(), numero: numero(a.numero) } : { nom: "Ancien membre", ini: "?", numero: null }; };
  }
  commentairesDe(cible, id, qui) {
    return this.sql.exec("SELECT id, texte, auteur, cree FROM commentaires WHERE cible = ? AND cible_id = ? ORDER BY id", cible, id).toArray()
      .map(c => ({ id: c.id, texte: c.texte, cree: c.cree, de: qui(c.auteur) }));
  }
  garderImage(data) {
    const ok = imageValide(data); if (!ok) return null;
    this.sql.exec("INSERT INTO images (data) VALUES (?)", ok);
    return this.sql.exec("SELECT last_insert_rowid() AS id").one().id;
  }
  image(token, id) {
    this.moi(token);
    const x = this.sql.exec("SELECT data FROM images WHERE id = ?", Number(id)).toArray()[0];
    return x ? x.data : null;
  }
  async bibliotheque(token) {
    this.moi(token); const qui = this.auteurs();
    return this.sql.exec("SELECT * FROM photos ORDER BY id DESC").toArray().map(p => ({
      id: p.id, titre: p.titre, theme: p.theme, annee: p.annee, image: p.image, cree: p.cree,
      de: qui(p.auteur), mien: p.auteur, commentaires: this.commentairesDe("photo", p.id, qui) }));
  }
  async deposerPhoto(token, x) {
    const moi = this.moi(token);
    const titre = texte(x.titre, 120), theme = texte(x.theme, 40);
    if (!titre || !theme) throw new Refus("Titre et thème obligatoires");
    const img = this.garderImage(x.image); if (!img) throw new Refus("Photo invalide ou trop lourde");
    this.sql.exec("INSERT INTO photos (titre, theme, annee, image, auteur, cree) VALUES (?, ?, ?, ?, ?, ?)",
      titre, theme.charAt(0).toUpperCase() + theme.slice(1), texte(x.annee, 20), img, moi.email, new Date().toISOString());
    return { ok: true };
  }
  async anecdotes(token) {
    this.moi(token); const qui = this.auteurs();
    return this.sql.exec("SELECT * FROM anecdotes ORDER BY id DESC").toArray().map(a => ({
      id: a.id, titre: a.titre, texte: a.texte, image: a.image, cree: a.cree,
      de: qui(a.auteur), mien: a.auteur, commentaires: this.commentairesDe("anecdote", a.id, qui) }));
  }
  async raconter(token, x) {
    const moi = this.moi(token);
    const titre = texte(x.titre, 120), corps = texte(x.texte, 10000);
    if (!titre || !corps) throw new Refus("Titre et histoire obligatoires");
    const img = x.image ? this.garderImage(x.image) : null;
    if (x.image && !img) throw new Refus("Image invalide ou trop lourde");
    this.sql.exec("INSERT INTO anecdotes (titre, texte, image, auteur, cree) VALUES (?, ?, ?, ?, ?)", titre, corps, img, moi.email, new Date().toISOString());
    return { ok: true };
  }
  async commenter(token, x) {
    const moi = this.moi(token);
    const cible = TABLES[x.cible];
    if (!cible) throw new Refus("Cible inconnue");
    if (!this.sql.exec(`SELECT 1 FROM ${cible} WHERE id = ?`, Number(x.id)).toArray().length) throw new Refus("Introuvable", 404);
    const t = texte(x.texte, 2000); if (!t) throw new Refus("Commentaire vide");
    this.sql.exec("INSERT INTO commentaires (cible, cible_id, texte, auteur, cree) VALUES (?, ?, ?, ?, ?)", x.cible, Number(x.id), t, moi.email, new Date().toISOString());
    return { ok: true };
  }
  // retirer une photo, une anecdote ou une publication : son auteur ou l'administrateur
  async retirer(token, type, id) {
    const moi = this.moi(token), table = TABLES[type];
    if (!table) throw new Refus("Type inconnu");
    const x = this.sql.exec(`SELECT * FROM ${table} WHERE id = ?`, Number(id)).toArray()[0];
    if (!x) throw new Refus("Introuvable", 404);
    if (x.auteur !== moi.email && !moi.admin) throw new Refus("Réservé à l'auteur ou à l'administrateur", 403);
    if (x.image) this.sql.exec("DELETE FROM images WHERE id = ?", x.image);
    this.sql.exec("DELETE FROM commentaires WHERE cible = ? AND cible_id = ?", type, x.id);
    if (type === "publication") this.sql.exec("DELETE FROM aimes WHERE publication = ?", x.id);
    this.sql.exec(`DELETE FROM ${table} WHERE id = ?`, x.id);
    return { ok: true };
  }

  /* ----- Le fil des publications (façon mur) ----- */
  async publications(token) {
    const moi = this.moi(token), qui = this.auteurs();
    const nb = {}, mes = new Set();
    for (const a of this.sql.exec("SELECT publication, auteur FROM aimes").toArray()) {
      nb[a.publication] = (nb[a.publication] || 0) + 1;
      if (a.auteur === moi.email) mes.add(a.publication);
    }
    return this.sql.exec("SELECT * FROM publications ORDER BY id DESC LIMIT 100").toArray().map(p => ({
      id: p.id, texte: p.texte, image: p.image, cree: p.cree, de: qui(p.auteur), mien: p.auteur,
      aimes: nb[p.id] || 0, jaime: mes.has(p.id), commentaires: this.commentairesDe("publication", p.id, qui) }));
  }
  async publier(token, x) {
    const moi = this.moi(token), t = texte(x.texte, 5000);
    const img = x.image ? this.garderImage(x.image) : null;
    if (x.image && !img) throw new Refus("Image invalide ou trop lourde");
    if (!t && !img) throw new Refus("Écris quelque chose ou ajoute une photo");
    this.sql.exec("INSERT INTO publications (texte, image, auteur, cree) VALUES (?, ?, ?, ?)", t, img, moi.email, new Date().toISOString());
    return { ok: true };
  }
  async aimer(token, id) {
    const moi = this.moi(token), n = Number(id);
    if (!this.sql.exec("SELECT 1 FROM publications WHERE id = ?", n).toArray().length) throw new Refus("Introuvable", 404);
    if (this.sql.exec("SELECT 1 FROM aimes WHERE publication = ? AND auteur = ?", n, moi.email).toArray().length)
      this.sql.exec("DELETE FROM aimes WHERE publication = ? AND auteur = ?", n, moi.email);
    else this.sql.exec("INSERT INTO aimes (publication, auteur) VALUES (?, ?)", n, moi.email);
    return { ok: true };
  }

  async marquerLu(token, id) {
    const moi = this.moi(token);
    this.sql.exec("UPDATE messages SET lu = 1 WHERE id = ? AND a = ?", Number(id), moi.email);
    return { ok: true };
  }
}

let VERSION_VUE = false;
async function annoncerVersion(env, origine) { const r = await env.ASSETS.fetch(new Request(origine + "/version.json")); const j = await r.json(); return env.COMPTEUR.get(env.COMPTEUR.idFromName("caserne")).verifierVersion(j.version); }
export default {
  async scheduled(ev, env, ctx) { ctx.waitUntil(annoncerVersion(env, "https://caserne.invalid").catch(() => {})); },   // (toutes les 15 minutes : même si personne n'ouvre l'appli)
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    // les vidéos du site (l'écran géant du concert…) : servies par morceaux (« Range »), sinon l'iPhone n'affiche pas l'image
    if (url.pathname.startsWith("/videos/") && (request.method === "GET" || request.method === "HEAD")) {
      const r = await env.ASSETS.fetch(new Request(url.toString()));
      if (!r.ok) return r;
      const tout = await r.arrayBuffer(), taille = tout.byteLength;
      let debut = 0, fin = taille - 1, partiel = false;
      const rg = (request.headers.get("Range") || "").match(/^bytes=(\d*)-(\d*)$/);
      if (rg && (rg[1] || rg[2])) {
        partiel = true;
        if (rg[1]) { debut = Number(rg[1]); if (rg[2]) fin = Math.min(fin, Number(rg[2])); } else { debut = Math.max(0, taille - Number(rg[2])); }
        if (debut > fin) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${taille}` } });
      }
      const entetes = { "Content-Type": r.headers.get("Content-Type") || "video/mp4", "Accept-Ranges": "bytes", "Content-Length": String(fin - debut + 1), "Cache-Control": "public, max-age=86400" };
      if (partiel) entetes["Content-Range"] = `bytes ${debut}-${fin}/${taille}`;
      return new Response(request.method === "HEAD" ? null : tout.slice(debut, fin + 1), { status: partiel ? 206 : 200, headers: entetes });
    }
    if (!url.pathname.startsWith("/api/")) return env.ASSETS.fetch(request);

    const registre = env.COMPTEUR.get(env.COMPTEUR.idFromName("caserne"));
    if (!VERSION_VUE) { VERSION_VUE = true; ctx.waitUntil(annoncerVersion(env, url.origin).catch(() => { VERSION_VUE = false; })); }   // (une nouvelle version en ligne : les abonnés sont prévenus)
    const token = (request.headers.get("Authorization") || "").replace(/^Bearer\s+/i, "");
    const corps = async () => { try { return await request.json(); } catch { return {}; } };
    const route = `${request.method} ${url.pathname}`;

    // la Matrice : connexion en direct (WebSocket) vers le registre
    if ((url.pathname === "/api/matrice" || url.pathname === "/api/appel") && request.headers.get("Upgrade") === "websocket") return registre.fetch(request);
    // tête du chef de poste (réglée par l'administrateur)
    if (request.method === "GET" && url.pathname === "/api/pnj/tete") {
      let data; try { data = await registre.tetePNJ(url.searchParams.get("t") || "", Number(url.searchParams.get("id")) || 1); } catch (e) { return new Response("Connexion requise", { status: 401 }); }
      if (!data) return new Response("Pas de tête", { status: 404 });
      return new Response(Uint8Array.from(atob(data.split(",")[1]), c => c.charCodeAt(0)), { headers: { "Content-Type": "image/png", "Cache-Control": "private, max-age=604800" } });
    }
    // tête détourée du bonhomme d'un membre (image PNG)
    if (request.method === "GET" && /^\/api\/avatar\/\d+\/tete$/.test(url.pathname)) {
      let data;
      try { data = await registre.teteAvatar(url.searchParams.get("t") || "", url.pathname.split("/")[3]); }
      catch (e) { return new Response("Connexion requise", { status: 401 }); }
      if (!data) return new Response("Pas de tête", { status: 404 });
      const bin = Uint8Array.from(atob(data.split(",")[1]), c => c.charCodeAt(0));
      return new Response(bin, { headers: { "Content-Type": "image/png", "Cache-Control": "private, max-age=604800" } });
    }

    // photo d'identité d'un membre (image)
    if (request.method === "GET" && /^\/api\/photo\/\d+$/.test(url.pathname)) {
      let data;
      try { data = await registre.photo(url.searchParams.get("t") || "", url.pathname.split("/")[3]); }
      catch (e) { return new Response("Connexion requise", { status: 401 }); }
      if (!data) return new Response("Pas de photo", { status: 404 });
      const bin = Uint8Array.from(atob(data.split(",")[1]), c => c.charCodeAt(0));
      return new Response(bin, { headers: { "Content-Type": "image/jpeg", "Cache-Control": "private, max-age=300" } });
    }

    // image partagée (une balise <img> ne peut pas envoyer d'en-tête : jeton dans l'adresse)
    if (request.method === "GET" && /^\/api\/image\/\d+$/.test(url.pathname)) {
      try {
        const data = await registre.image(url.searchParams.get("t") || "", url.pathname.split("/")[3]);
        if (!data) return new Response("Introuvable", { status: 404 });
        const bin = Uint8Array.from(atob(data.split(",")[1]), c => c.charCodeAt(0));
        return new Response(bin, { headers: { "Content-Type": "image/jpeg", "Cache-Control": "private, max-age=86400" } });
      } catch (e) { return new Response("Connexion requise", { status: 401 }); }
    }

    // météo à la caserne (Open-Meteo, gratuit, sans clé), gardée 15 minutes en cache
    if (route === "GET /api/meteo") {
      const cache = caches.default, cle = new Request("https://caserne-nf/meteo");
      let res = await cache.match(cle);
      if (!res) {
        const r = await fetch("https://api.open-meteo.com/v1/forecast?latitude=48.8767&longitude=2.3488"
          + "&current=temperature_2m,weather_code,wind_speed_10m,apparent_temperature"
          + "&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=Europe%2FParis&forecast_days=4");
        if (!r.ok) return Response.json({ erreur: "Météo indisponible" }, { status: 502 });
        res = new Response(await r.text(), { headers: { "Content-Type": "application/json", "Cache-Control": "public, max-age=900" } });
        await cache.put(cle, res.clone());
      }
      return res;
    }

    // fichier d'un jeu de la borne (réservé aux anciens validés).
    // EmulatorJS demande d'abord la taille (HEAD), puis le fichier (GET), envoyé en flux morceau par morceau.
    // Adresse : /api/jeux/<id>/rom/<id>-<nom du fichier> (l'ancienne /api/jeux/<id>/fichier marche toujours)
    const mJeu = url.pathname.match(/^\/api\/jeux\/(\d+)\/(?:fichier|rom\/[^/]+)$/);
    if ((request.method === "GET" || request.method === "HEAD") && mJeu) {
      const t = url.searchParams.get("t") || "", id = mJeu[1];
      let info;
      try { info = await registre.infoJeu(t, id); } catch (e) { return new Response("Connexion requise", { status: 401 }); }
      if (!info) return new Response("Introuvable", { status: 404 });
      const entetes = { "Content-Type": "application/octet-stream", "Content-Length": String(info.taille), "Cache-Control": "private, max-age=86400",
        "Content-Disposition": `inline; filename="${info.nom}"` };
      if (request.method === "HEAD") return new Response(null, { headers: entetes });
      const { readable, writable } = new FixedLengthStream(info.taille);
      ctx.waitUntil((async () => {
        const w = writable.getWriter();
        try {
          for (let n = 0; n < info.morceaux; n++) await w.write(new Uint8Array(await registre.morceauFichier(t, id, n)));
          await w.close();
        } catch (e) { await w.abort(e).catch(() => {}); }
      })());
      return new Response(readable, { headers: entetes });
    }
    // fichier d'une musique de la discothèque (lecture avec « Range » pour se caler au bon moment)
    const mMus = url.pathname.match(/^\/api\/musiques\/(\d+)\/fichier$/);
    if ((request.method === "GET" || request.method === "HEAD") && mMus) {
      const t = url.searchParams.get("t") || "", id = mMus[1];
      let info;
      try { info = await registre.infoMusique(t, id); } catch (e) { return new Response("Connexion requise", { status: 401 }); }
      if (!info) return new Response("Introuvable", { status: 404 });
      let debut = 0, fin = info.taille - 1, partiel = false;
      const rg = (request.headers.get("Range") || "").match(/^bytes=(\d*)-(\d*)$/);
      if (rg && (rg[1] || rg[2])) {
        partiel = true;
        if (rg[1]) { debut = Number(rg[1]); if (rg[2]) fin = Math.min(fin, Number(rg[2])); } else { debut = Math.max(0, info.taille - Number(rg[2])); }
        if (debut > fin) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${info.taille}` } });
      }
      const L = fin - debut + 1;
      const entetes = { "Content-Type": info.type, "Accept-Ranges": "bytes", "Content-Length": String(L), "Cache-Control": "private, max-age=86400" };
      if (partiel) entetes["Content-Range"] = `bytes ${debut}-${fin}/${info.taille}`;
      if (request.method === "HEAD") return new Response(null, { status: partiel ? 206 : 200, headers: entetes });
      const { readable, writable } = new FixedLengthStream(L);
      ctx.waitUntil((async () => {
        const w = writable.getWriter();
        try {
          // comme la télé : chaque musique (ou clip) a son coffre à elle, et trois morceaux d'avance
          const coffre = env.COMPTEUR.get(env.COMPTEUR.idFromName("mus-" + id));
          const lire = async n => { let d = null; try { d = await coffre.teleLire(id, n); } catch (e) {} if (d) return d; d = await registre.morceauDeMusique(t, id, n); coffre.teleEcrire(id, n, d).catch(() => {}); return d; };
          const n0 = Math.floor(debut / MORCEAU), nMax = Math.floor(fin / MORCEAU), file = new Map(), avance = n => { if (n <= nMax && !file.has(n)) { const p = lire(n); p.catch(() => {}); file.set(n, p); } };
          for (let k = 0; k < 3; k++) avance(n0 + k);
          for (let n = n0; n <= nMax; n++) {
            const b = new Uint8Array(await file.get(n)), d0 = n * MORCEAU; file.delete(n); avance(n + 3);
            await w.write(b.subarray(Math.max(0, debut - d0), Math.min(b.byteLength, fin - d0 + 1)));
          }
          await w.close();
        } catch (e) { await w.abort(e).catch(() => {}); }
      })());
      return new Response(readable, { status: partiel ? 206 : 200, headers: entetes });
    }
    // une vidéo de la télé du salon (lecture avec « Range », pour avancer dans la vidéo)
    const mTel = url.pathname.match(/^\/api\/tele\/(\d+)\/fichier$/);
    if ((request.method === "GET" || request.method === "HEAD") && mTel) {
      const t = url.searchParams.get("t") || "", id = mTel[1];
      let info;
      try { info = await registre.infoTele(t, id); } catch (e) { return new Response("Connexion requise", { status: 401 }); }
      if (!info) return new Response("Introuvable", { status: 404 });
      let debut = 0, fin = info.taille - 1, partiel = false;
      const rg = (request.headers.get("Range") || "").match(/^bytes=(\d*)-(\d*)$/);
      if (rg && (rg[1] || rg[2])) {
        partiel = true;
        if (rg[1]) { debut = Number(rg[1]); if (rg[2]) fin = Math.min(fin, Number(rg[2])); } else { debut = Math.max(0, info.taille - Number(rg[2])); }
        if (debut > fin) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${info.taille}` } });
      }
      const L = fin - debut + 1;
      const entetes = { "Content-Type": info.type, "Accept-Ranges": "bytes", "Content-Length": String(L), "Cache-Control": "private, max-age=86400" };
      if (partiel) entetes["Content-Range"] = `bytes ${debut}-${fin}/${info.taille}`;
      if (request.method === "HEAD") return new Response(null, { status: partiel ? 206 : 200, headers: entetes });
      const { readable, writable } = new FixedLengthStream(L);
      ctx.waitUntil((async () => {
        const w = writable.getWriter();
        try {
          // chaque vidéo a son coffre à elle : on y lit ; ce qui manque encore est pris au registre une fois, puis rangé dans le coffre
          const coffre = env.COMPTEUR.get(env.COMPTEUR.idFromName("tele-" + id));
          const lire = async n => { let d = null; try { d = await coffre.teleLire(id, n); } catch (e) {} if (d) return d; d = await registre.morceauDeTele(t, id, n); coffre.teleEcrire(id, n, d).catch(() => {}); return d; };
          const n0 = Math.floor(debut / MORCEAU), nMax = Math.floor(fin / MORCEAU), file = new Map(), avance = n => { if (n <= nMax && !file.has(n)) { const p = lire(n); p.catch(() => {}); file.set(n, p); } };
          for (let k = 0; k < 3; k++) avance(n0 + k);   // (trois morceaux d'avance : la vidéo ne cale plus)
          for (let n = n0; n <= nMax; n++) {
            const b = new Uint8Array(await file.get(n)), d0 = n * MORCEAU; file.delete(n); avance(n + 3);
            await w.write(b.subarray(Math.max(0, debut - d0), Math.min(b.byteLength, fin - d0 + 1)));
          }
          await w.close();
        } catch (e) { await w.abort(e).catch(() => {}); }
      })());
      return new Response(readable, { status: partiel ? 206 : 200, headers: entetes });
    }
    if (request.method === "PUT" && /^\/api\/tele\/\d+\/morceau\/\d+$/.test(url.pathname)) {
      const [, , , id, , n] = url.pathname.split("/");
      try { return Response.json(await registre.morceauTele(token, id, n, await request.arrayBuffer())); }
      catch (e) { return Response.json({ erreur: e.message }, { status: e.status || 400 }); }
    }
    if (request.method === "PUT" && /^\/api\/musiques\/\d+\/morceau\/\d+$/.test(url.pathname)) {
      const [, , , id, , n] = url.pathname.split("/");
      try { return Response.json(await registre.morceauMusique(token, id, n, await request.arrayBuffer())); }
      catch (e) { return Response.json({ erreur: e.message }, { status: e.status || 400 }); }
    }

    // dépôt d'un morceau de jeu (administrateur)
    if (request.method === "PUT" && /^\/api\/jeux\/\d+\/morceau\/\d+$/.test(url.pathname)) {
      const [, , , id, , n] = url.pathname.split("/");
      try { return Response.json(await registre.morceauJeu(token, id, n, await request.arrayBuffer())); }
      catch (e) { return Response.json({ erreur: e.message }, { status: e.status || (/Réservé/.test(e.message) ? 403 : 400) }); }
    }

    try {
      let r;
      if (route === "POST /api/inscription") r = await registre.inscrire(await corps(), token);
      else if (route === "POST /api/connexion") r = await registre.connexion(await corps());
      else if (route === "POST /api/mot-de-passe") r = await registre.motDePasse(await corps());
      else if (route === "POST /api/liaison") r = await registre.liaison(await corps());
      else if (route === "GET /api/cles") r = await registre.mesCles(token);
      else if (route === "POST /api/cles") r = await registre.enregistrerCles(token, await corps());
      else if (route === "PUT /api/cles/code") r = await registre.changerCode(token, await corps());
      else if (route === "POST /api/signalements") r = await registre.signaler(token, await corps());
      else if (route === "GET /api/signalements") r = await registre.signalements(token);
      else if (route === "GET /api/statut") r = await registre.statut(token);
      else if (route === "GET /api/jeux") r = await registre.jeux(token);
      else if (route === "GET /api/musiques") r = await registre.musiques(token);
      else if (route === "GET /api/tele") r = await registre.teleListe(token);
      else if (route === "GET /api/boussole") r = await registre.boussole(token);
      else if (route === "POST /api/boussole") r = await registre.donnerBoussole(token);
      else if (route === "GET /api/clopin") r = await registre.reglagePerso(token, "clopin");
      else if (route === "POST /api/clopin") r = await registre.majReglagePerso(token, "clopin", await corps());
      else if (route === "GET /api/appart") r = await registre.appart(token);
      else if (route === "POST /api/appart") r = await registre.majAppart(token, await corps());
      else if (route === "POST /api/tele") r = await registre.nouvelleTele(token, await corps());
      else if (request.method === "DELETE" && /^\/api\/tele\/\d+$/.test(url.pathname)) { const idv = url.pathname.split("/")[3]; r = await registre.retirerTele(token, idv); await env.COMPTEUR.get(env.COMPTEUR.idFromName("tele-" + idv)).teleVider(idv).catch(() => {}); }
      else if (route === "POST /api/musiques") r = await registre.nouvelleMusique(token, await corps());
      else if (request.method === "DELETE" && /^\/api\/musiques\/\d+$/.test(url.pathname)) { const idm = url.pathname.split("/")[3]; r = await registre.retirerMusique(token, idm); await env.COMPTEUR.get(env.COMPTEUR.idFromName("mus-" + idm)).teleVider(idm).catch(() => {}); }
      else if (route === "POST /api/jeux") r = await registre.nouveauJeu(token, await corps());
      else if (request.method === "PUT" && /^\/api\/jeux\/\d+\/jaquette$/.test(url.pathname)) r = await registre.jaquetteJeu(token, url.pathname.split("/")[3], await corps());
      else if (request.method === "DELETE" && /^\/api\/jeux\/\d+$/.test(url.pathname)) r = await registre.retirerJeu(token, url.pathname.split("/")[3]);
      else if (route === "GET /api/demandes") r = await registre.demandes(token);
      else if (route === "POST /api/comptes") r = await registre.creerCompte(token, await corps());
      else if (route === "GET /api/comptes") r = await registre.comptesCrees(token);
      else if (route === "POST /api/presence") r = await registre.presence(token);
      else if (route === "PUT /api/moi/mot-de-passe") r = await registre.changerMotDePasse(token, await corps());
      else if (request.method === "POST" && /^\/api\/comptes\/\d+\/session$/.test(url.pathname)) r = await registre.sessionCompte(token, url.pathname.split("/")[3]);
      else if (request.method === "POST" && /^\/api\/demandes\/\d+$/.test(url.pathname)) r = await registre.decider(token, url.pathname.split("/")[3], await corps());
      else if (route === "POST /api/moi/abandon") r = await registre.abandonner(token);
      else if (request.method === "POST" && /^\/api\/signalements\/\d+$/.test(url.pathname)) r = await registre.majSignalement(token, url.pathname.split("/")[3], await corps());
      else if (route === "GET /api/membres") r = await registre.membres(token);
      else if (route === "GET /api/bibliotheque") r = await registre.bibliotheque(token);
      else if (route === "POST /api/bibliotheque") r = await registre.deposerPhoto(token, await corps());
      else if (route === "GET /api/anecdotes") r = await registre.anecdotes(token);
      else if (route === "POST /api/anecdotes") r = await registre.raconter(token, await corps());
      else if (route === "POST /api/commentaires") r = await registre.commenter(token, await corps());
      else if (route === "GET /api/publications") r = await registre.publications(token);
      else if (route === "POST /api/publications") r = await registre.publier(token, await corps());
      else if (request.method === "POST" && /^\/api\/publications\/\d+\/aime$/.test(url.pathname)) r = await registre.aimer(token, url.pathname.split("/")[3]);
      else if (request.method === "DELETE" && /^\/api\/(photo|anecdote|publication)\/\d+$/.test(url.pathname)) {
        const [, , type, id] = url.pathname.split("/"); r = await registre.retirer(token, type, id);
      }
      else if (route === "GET /api/portraits") r = await registre.portraits(token);
      else if (route === "POST /api/portraits") r = await registre.accrocherPortrait(token, await corps());
      else if (route === "DELETE /api/portraits") r = await registre.decrocherPortrait(token);
      else if (route === "GET /api/flipper") { await registre.verifierAcces(token); r = { top: await registre.classementFlipper() }; }
      else if (route === "POST /api/flipper") r = await registre.scoreFlipper(token, await corps(), url.searchParams.get("jeu") || "flipper");
      else if (route === "GET /api/pnj") r = await registre.infoPNJ(token, Number(url.searchParams.get("id")) || 1);
      else if (route === "PUT /api/pnj") r = await registre.changerPNJ(token, await corps(), Number(url.searchParams.get("id")) || 1);
      else if (route === "PUT /api/moi/avatar") r = await registre.changerAvatar(token, await corps());
      else if (route === "GET /api/moi/avatar") r = await registre.monAvatar(token);
      else if (route === "GET /api/push/cle") r = await registre.pushCle();
      else if (route === "POST /api/push") r = await registre.pushAbonner(token, await corps());
      else if (route === "DELETE /api/push") r = await registre.pushDesabonner(token, await corps());
      else if (route === "POST /api/push/essai") r = await registre.pushEssai(token);
      else if (route === "PUT /api/moi/av3") r = await registre.changerAv3(token, await corps());
      else if (route === "PUT /api/moi/escalier") r = await registre.changerEscalier(token, await corps());
      else if (route === "PUT /api/moi/fiche") r = await registre.corrigerFiche(token, await corps());
      else if (route === "PUT /api/moi/photo") r = await registre.changerPhoto(token, (await corps()).photo);
      else if (route === "GET /api/boite") r = await registre.boite(token);
      else if (route === "POST /api/messages") r = await registre.envoyer(token, await corps());
      else if (request.method === "DELETE" && /^\/api\/membres\/\d+$/.test(url.pathname)) r = await registre.supprimer(token, url.pathname.split("/")[3]);
      else if (request.method === "POST" && /^\/api\/messages\/\d+\/lu$/.test(url.pathname)) r = await registre.marquerLu(token, url.pathname.split("/")[3]);
      else return Response.json({ erreur: "Introuvable" }, { status: 404 });
      return Response.json(r);
    } catch (e) {
      // les erreurs traversent le Durable Object sans leur classe : on retrouve le statut par le message
      const m = e.message || "";
      const status = e.status || (/Laissez-passer inconnu|incorrect|Session expirée/.test(m) ? 401
        : /existent déjà/.test(m) ? 409
        : /en attente de validation/.test(m) ? 403
        : /Trop d'essais/.test(m) ? 429 : /réservé|Réservé|Fais d'abord/.test(m) ? 403 : /introuvable/.test(m) ? 404
        : /pas encore configurée/.test(m) ? 503 : 400);
      return Response.json({ erreur: e.message || "Erreur" }, { status });
    }
  },
};
