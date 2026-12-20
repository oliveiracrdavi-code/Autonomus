#!/usr/bin/env node
// Renderiza páginas de amostra (combos de cor, antes × depois) em JPG/PNG.
// Uso (a partir da raiz do repositório):
//   node motion/ferramentas/style-frames/amostras/render-amostras.js \
//     --pagina combo.html --ids C01,C02 --saida motion/assets/estilo-mestre/combos --escala 2 --largura 1620 --altura 960
// Serve a pasta motion/ por HTTP local (fontes e JSON não carregam bem via file://).
const http = require("http");
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const RAIZ = path.resolve(__dirname, "..", "..", "..");
const TIPOS = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".json": "application/json",
  ".woff2": "font/woff2", ".woff": "font/woff", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml" };

function argumentos() {
  const a = process.argv.slice(2), o = {};
  for (let i = 0; i < a.length; i += 2) o[a[i].replace(/^--/, "")] = a[i + 1];
  return {
    pagina: o.pagina || "combo.html",
    ids: (o.ids || "").split(",").filter(Boolean),
    saida: path.resolve(o.saida || "motion/ferramentas/style-frames/saida/amostras"),
    escala: Number(o.escala || 1),
    largura: Number(o.largura || 1620),
    altura: Number(o.altura || 960),
    formato: o.formato || "jpg",
    qualidade: Number(o.qualidade || 88),
  };
}

function servidor() {
  return new Promise((ok) => {
    const s = http.createServer((req, res) => {
      const url = decodeURIComponent(req.url.split("?")[0]);
      const arq = path.join(RAIZ, path.normalize(url));
      if (!arq.startsWith(RAIZ) || !fs.existsSync(arq) || fs.statSync(arq).isDirectory()) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { "Content-Type": TIPOS[path.extname(arq).toLowerCase()] || "application/octet-stream" });
      fs.createReadStream(arq).pipe(res);
    });
    s.listen(0, "127.0.0.1", () => ok(s));
  });
}

(async () => {
  const o = argumentos();
  if (!o.ids.length) { console.error("Informe --ids"); process.exit(1); }
  fs.mkdirSync(o.saida, { recursive: true });
  const s = await servidor();
  const porta = s.address().port;
  const nav = await chromium.launch();
  const pag = await nav.newPage({ viewport: { width: o.largura, height: o.altura }, deviceScaleFactor: o.escala });
  const erros = [];
  pag.on("pageerror", (e) => erros.push(e.message));
  pag.on("console", (m) => { if (m.type() === "error") erros.push(m.text()); });
  for (const id of o.ids) {
    await pag.goto(`http://127.0.0.1:${porta}/ferramentas/style-frames/amostras/${o.pagina}?id=${encodeURIComponent(id)}`);
    await pag.waitForFunction(() => document.body.dataset.pronto === "1", null, { timeout: 20000 });
    await pag.waitForTimeout(250);
    const arq = path.join(o.saida, `${id}.${o.formato}`);
    await pag.screenshot({ path: arq, type: o.formato === "png" ? "png" : "jpeg", quality: o.formato === "png" ? undefined : o.qualidade,
      clip: { x: 0, y: 0, width: o.largura, height: o.altura } });
    const legendas = await pag.evaluate(() => window.LEGENDAS || null);
    if (legendas) fs.writeFileSync(path.join(o.saida, `${id}.json`), JSON.stringify(legendas, null, 1));
    console.log("ok", arq);
  }
  if (erros.length) console.error("ERROS NA PÁGINA:\n" + erros.join("\n"));
  await nav.close();
  s.close();
})();
