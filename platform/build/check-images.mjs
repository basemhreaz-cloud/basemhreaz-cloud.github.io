/* Every picture the library says it uploaded must answer 200 on the live site.
   A file that is uploaded and does not appear is worse than a file that was never there:
   we would think the gap is closed.
   usage: node build/check-images.mjs <cards.json> [baseUrl] */
import fs from 'fs';
const file = process.argv[2];
const base = (process.argv[3] || 'https://basemhreaz-cloud.github.io/platform/').replace(/\/?$/, '/');
if (!file) { console.error('usage: node build/check-images.mjs <cards.json> [baseUrl]'); process.exit(2); }
const rows = JSON.parse(fs.readFileSync(file, 'utf8'));
const bad = [], ok = [];
for (const r of rows) {
  const url = base + r.expected_path;
  let status = 0;
  try {
    const res = await fetch(url, { method: 'HEAD', cache: 'no-store' });
    status = res.status;
  } catch (e) { status = -1; }
  (status === 200 ? ok : bad).push({ unit: r.unit_key, word: r.word, path: r.expected_path, status });
}
console.log(JSON.stringify({ checked: rows.length, ok: ok.length, missing: bad.length, failures: bad.slice(0, 50) }, null, 1));
if (bad.length) process.exit(1);
