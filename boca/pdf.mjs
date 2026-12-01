// Genera boca/boca.pdf a partir de boca/boca.html (A4, con números de página y marcadores).
import { createRequire } from "node:module";
import { execSync } from "node:child_process";
import { existsSync } from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const globalRoot = execSync("npm root -g").toString().trim();
const { chromium } = createRequire(path.join(globalRoot, "noop.js"))("playwright");

const aqui = path.dirname(new URL(import.meta.url).pathname);
const html = path.join(aqui, "boca.html");
const exe = process.env.CHROMIUM_PATH || (existsSync("/opt/pw-browsers/chromium") ? "/opt/pw-browsers/chromium" : undefined);
const browser = await chromium.launch(exe ? { executablePath: exe } : {});
const page = await browser.newPage();
await page.goto(pathToFileURL(html).href, { waitUntil: "networkidle" });
await page.evaluate(async () => {
  const imgs = [...document.images];
  await Promise.all(imgs.map((i) => (i.complete ? null : new Promise((ok) => { i.onload = i.onerror = ok; }))));
  await document.fonts.ready;
});
await page.emulateMedia({ media: "print" });
await page.pdf({
  path: path.join(aqui, "boca.pdf"),
  format: "A4",
  printBackground: true,
  preferCSSPageSize: true,
  outline: true,
  tagged: true,
  displayHeaderFooter: true,
  headerTemplate: "<span></span>",
  footerTemplate: `<div style="width:100%;font-family:monospace;font-size:7.5pt;color:#8a90a0;padding:0 19mm;display:flex;justify-content:space-between"><span>BOCA · LA HISTORIA COMPLETA</span><span class="pageNumber"></span></div>`,
});
await browser.close();
console.log("PDF listo");
