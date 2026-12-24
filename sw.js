// Guarda o aplicativo no aparelho para abrir sem internet.
// VERSAO é escrita por gerar-arquivo-unico.py e muda sempre que um arquivo muda.
const VERSAO = "c5f609754d";
const NOME = "fala-comigo-" + VERSAO;
const ARQUIVOS = ["./", "simbolos.js", "voz.js", "voz-audio.js", "app.webmanifest", "icones/icone-192.png", "icones/icone-512.png"];
const FONTES = "fala-comigo-fontes";

// baixa a versão inteira de uma vez: ou entra tudo, ou continua a anterior
self.addEventListener("install", e => e.waitUntil(
  caches.open(NOME).then(c => c.addAll(ARQUIVOS.map(a => new Request(a, { cache: "reload" }))))));

self.addEventListener("message", e => { if (e.data === "atualizar") self.skipWaiting(); });

self.addEventListener("activate", e => e.waitUntil((async () => {
  for (const n of await caches.keys()) if (n.startsWith("fala-comigo-") && n !== NOME && n !== FONTES) await caches.delete(n);
  await self.clients.claim();
})()));

self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET") return;
  if (/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) {
    return e.respondWith(caches.open(FONTES).then(async c =>
      await c.match(e.request) || fetch(e.request).then(r => { if (r.ok || r.type === "opaque") c.put(e.request, r.clone()); return r; })));
  }
  if (u.origin !== location.origin) return;
  const base = new URL("./", location).pathname;
  let nome = u.pathname.startsWith(base) ? u.pathname.slice(base.length) : null;
  if (nome === "" || nome === "index.html") nome = "./";
  if (!ARQUIVOS.includes(nome)) return;
  e.respondWith(caches.open(NOME).then(async c => await c.match(new URL(nome, location).href) || fetch(e.request)));
});
