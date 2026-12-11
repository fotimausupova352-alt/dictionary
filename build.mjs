// Builds public/index.html for Firebase Hosting.
// index.html is written as a Claude artifact (page content without <html>/<head>),
// so this wraps it in a full document and moves the title, fonts and styles into <head>.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";

const src = readFileSync(new URL("./index.html", import.meta.url), "utf8");
const cut = src.indexOf("</style>") + "</style>".length;
const head = src.slice(0, cut).trim();
const body = src.slice(cut).trim();

const page = `<!doctype html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Istalgan tildagi so'zni tanlangan tilga tarjima qiladigan lug'at: ma'nolar, misollar, sinonim va antonimlar.">
<meta name="theme-color" content="#06070D">
${head}
</head>
<body>
${body}
</body>
</html>
`;

mkdirSync(new URL("./public/", import.meta.url), { recursive: true });
writeFileSync(new URL("./public/index.html", import.meta.url), page);
console.log("Built public/index.html");
