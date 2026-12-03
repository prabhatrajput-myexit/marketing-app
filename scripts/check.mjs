import { readdir, readFile, stat } from 'node:fs/promises';
import { resolve, relative, extname, dirname } from 'node:path';
const root = resolve(import.meta.dirname, '../site');
async function walk(folder) {
  const entries = await readdir(folder, { withFileTypes: true });
  return (await Promise.all(entries.map(entry => entry.isDirectory() ? walk(resolve(folder, entry.name)) : resolve(folder, entry.name)))).flat();
}
const files = await walk(root);
const errors = [];
let links = 0;
let bytes = 0;
for (const file of files) {
  const name = relative(root, file);
  const content = await readFile(file, 'utf8');
  bytes += Buffer.byteLength(content);
  if (!['.html','.css','.js','.svg','.txt','.xml',''].includes(extname(file))) errors.push(`${name}: forbidden export extension`);
  if (/(wp-config|\.env|\.php|\.sql|\.pem|id_rsa|\.map)(\.|$)/i.test(name)) errors.push(`${name}: sensitive filename`);
  if (/(?:AKIA|ASIA)[A-Z0-9]{16}|-----BEGIN .*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|cms\.myexit\.com|localhost:\d|127\.0\.0\.1/.test(content)) errors.push(`${name}: private address or possible secret`);
  if (/(?:fetch\(|XMLHttpRequest|localStorage|sessionStorage|document\.cookie|googletagmanager|google-analytics)/.test(content)) errors.push(`${name}: unexpected tracking, persistence or network access`);
  if (extname(file) !== '.html') continue;
  for (const required of [/<!doctype html>/i, /<html lang="en">/, /<title>[^<]+<\/title>/, /<meta name="description" content="[^"]+">/, /<meta name="viewport"/, /<meta name="robots" content="noindex, nofollow">/, /<main\b/]) if (!required.test(content)) errors.push(`${name}: missing metadata/landmark ${required}`);
  if (/<(?:script|style)\b[^>]*>\s*[^<\s]/.test(content)) errors.push(`${name}: inline script/style violates CSP`);
  const ids = [...content.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
  if (new Set(ids).size !== ids.length) errors.push(`${name}: duplicate element ID`);
  for (const image of content.matchAll(/<img\b[^>]*>/g)) if (!/\balt="[^"]*"/.test(image[0])) errors.push(`${name}: image missing alt`);
  for (const match of content.matchAll(/\b(?:href|src)="([^"]*)"/g)) {
    const url = match[1];
    if (!url) { errors.push(`${name}: empty link`); continue; }
    if (/^https:\/\//.test(url)) {
      if (!url.startsWith('https://myexit-marketing-preview.yummy-kite-5393.chatgpt.site/')) errors.push(`${name}: unexpected external URL ${url}`);
      continue;
    }
    if (/^(?:data:|javascript:|http:)/.test(url)) { errors.push(`${name}: disallowed URL ${url}`); continue; }
    links++;
    const [pathname, fragment] = url.split('#');
    let target = pathname ? resolve(pathname.startsWith('/') ? root : dirname(file), pathname.startsWith('/') ? '.' + pathname : pathname) : file;
    try {
      if ((await stat(target)).isDirectory()) target = resolve(target, 'index.html');
      const linkedContent = await readFile(target, 'utf8');
      if (fragment && !linkedContent.includes(`id="${fragment}"`)) errors.push(`${name}: missing fragment ${url}`);
    } catch { errors.push(`${name}: missing link/asset ${url}`); }
  }
}
if (bytes > 250_000) errors.push(`Static site exceeds 250 KB budget: ${bytes}`);
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
console.log(`PASS: ${files.length} files, ${links} internal links/assets, ${(bytes/1024).toFixed(1)} KiB total. Metadata, preview indexing, asset references, export boundary and sensitive-pattern checks passed.`);
