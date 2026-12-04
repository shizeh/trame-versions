// Trame — version web privée.
// Les fichiers de l'appli sont publiés chiffrés (data/*.bin) : ce service worker les
// déchiffre dans le navigateur avec la clé tirée du mot de passe (page /atelier/).
// Rien n'est lisible sans le mot de passe, même en fouillant le site.
const APP = "/atelier/app/";
const DB = "trame-atelier";

function idb() {
  return new Promise((resolve, reject) => {
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => r.result.createObjectStore("k");
    r.onsuccess = () => resolve(r.result);
    r.onerror = () => reject(r.error);
  });
}
// La clé est rangée en octets bruts : Safari ne relit pas toujours un CryptoKey
// enregistré par la page depuis le service worker.
let memo = null;
async function getKey() {
  if (memo) return memo;
  const db = await idb();
  const raw = await new Promise((resolve) => {
    const r = db.transaction("k").objectStore("k").get("raw");
    r.onsuccess = () => resolve(r.result || null);
    r.onerror = () => resolve(null);
  });
  if (!raw) return null;
  memo = await crypto.subtle.importKey("raw", raw, "AES-GCM", false, ["decrypt"]);
  return memo;
}
async function dropKey() {
  memo = null;
  const db = await idb();
  db.transaction("k", "readwrite").objectStore("k").delete("raw");
}

async function decrypt(key, buf) {
  const iv = buf.slice(0, 12);
  const plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv }, key, buf.slice(12));
  const stream = new Blob([plain]).stream().pipeThrough(new DecompressionStream("gzip"));
  return new Response(stream).arrayBuffer();
}

let map = null; // { chemin: fichier chiffré }
let mapAt = 0;
async function getMap(key, fresh) {
  if (map && !fresh && Date.now() - mapAt < 60_000) return map;
  const m = await (await fetch("/atelier/manifest.json", { cache: "no-store" })).json();
  const buf = await (await fetch("/atelier/data/" + m.map)).arrayBuffer();
  map = JSON.parse(new TextDecoder().decode(await decrypt(key, buf)));
  mapAt = Date.now();
  return map;
}

const TYPES = {
  html: "text/html; charset=utf-8", js: "text/javascript", css: "text/css", json: "application/json",
  svg: "image/svg+xml", png: "image/png", gif: "image/gif", webp: "image/webp", jpg: "image/jpeg",
  woff2: "font/woff2", woff: "font/woff", ttf: "font/ttf", wasm: "application/wasm",
};

async function serve(req) {
  const url = new URL(req.url);
  let rel = decodeURIComponent(url.pathname.slice(APP.length));
  if (!rel || rel.endsWith("/") || !rel.includes(".")) rel = "index.html";
  if (typeof DecompressionStream === "undefined") return Response.redirect("/atelier/?e=old", 302);
  let key;
  try {
    key = await getKey();
  } catch {
    key = null;
  }
  if (!key) return Response.redirect("/atelier/?e=nokey", 302);
  let m;
  try {
    m = await getMap(key, req.mode === "navigate");
  } catch {
    // Mot de passe changé : on redemande.
    await dropKey();
    return Response.redirect("/atelier/?e=map", 302);
  }
  const name = m[rel];
  if (!name) return new Response("Introuvable", { status: 404 });
  const res = await fetch("/atelier/data/" + name);
  if (!res.ok) return new Response("Introuvable", { status: 404 });
  const body = await decrypt(key, await res.arrayBuffer());
  const ext = rel.split(".").pop().toLowerCase();
  return new Response(body, {
    headers: { "Content-Type": TYPES[ext] || "application/octet-stream", "Cache-Control": rel === "index.html" ? "no-store" : "private, max-age=3600" },
  });
}

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("message", (e) => {
  if (e.data === "forget") memo = null;
});
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (url.origin === location.origin && url.pathname.startsWith(APP)) e.respondWith(serve(e.request));
});
