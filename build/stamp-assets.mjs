#!/usr/bin/env node
/* ختم الأصول: كل ملف محلي بيحمّل من index.html بياخد ?v=<hash> من محتواه.
   أي ملف بيحمّل من غير hash مطابق = فشل، لأن المتصفح بيسيب النسخة القديمة.
     node build/stamp-assets.mjs          # يكتب الأرقام في index.html
     node build/stamp-assets.mjs --check  # يتحقق بس (exit 1 لو فيه ملف من غير hash مطابق)
*/
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const HTML = resolve(root, 'platform/index.html');
const checkOnly = process.argv.includes('--check');
const ATTR = /(\s(?:src|href)=")([^"]+)(")/g;

const html = readFileSync(HTML, 'utf8');
const seen = new Map();
const problems = [];
let out = html.replace(ATTR, (m, pre, url, post) => {
  if (/^(https?:)?\/\//.test(url) || url.startsWith('data:') || url.startsWith('#') || url.startsWith('mailto:')) return m;
  const [path, query] = url.split('?');
  if (!/\.(js|css)$/i.test(path)) return m;
  const abs = path.startsWith('/') ? resolve(root, path.slice(1)) : resolve(root, 'platform', path);
  if (!existsSync(abs)) { problems.push(`missing file: ${path}`); return m; }
  const hash = createHash('sha1').update(readFileSync(abs)).digest('hex').slice(0, 8);
  const want = `?v=${hash}`;
  const have = query && query.startsWith('v=') ? '?' + query : '';
  if (have !== want) {
    if (checkOnly) problems.push(`stale or missing hash: ${path} has ${have || 'none'}, wants ${want}`);
    seen.set(path, { from: have || 'none', to: want });
    return pre + path + want + post;
  }
  return m;
});

if (problems.length) {
  for (const p of problems) console.error('  x ' + p);
  console.error(checkOnly ? 'asset check failed' : 'stamp failed');
  process.exit(1);
}
if (checkOnly) { console.log('asset check ok'); process.exit(0); }
if (seen.size === 0) { console.log('nothing to stamp'); process.exit(0); }
writeFileSync(HTML, out, 'utf8');
for (const [p, v] of seen) console.log(`  ${p}: ${v.from} -> ${v.to}`);
console.log(`stamped ${seen.size} asset(s)`);
