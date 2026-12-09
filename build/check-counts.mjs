// Fails the publish when a displayed count no longer matches the question data.
//   node build/check-counts.mjs           -> exit 0 if every count matches, exit 1 on drift
//   node build/check-counts.mjs --regen   -> rewrite savant-counts.js from the data, then exit
// Counts every unit through the same rpc/unit_questions call the site uses.
// Needs no account: the RPC is callable with the site's public key.
import fs from "node:fs";
const SUPABASE = "https://podrldtgnxblqfhtvzym.supabase.co";
const KEY = "sb_publishable_KdRGXkDQMREo2NSZL2m2MQ_5mbR1jdv";
const EMAIL = process.env.SAVANT_CHECK_EMAIL;
const PASS = process.env.SAVANT_CHECK_PASS;
const file = new URL("../savant-counts.js", import.meta.url);
const declared = JSON.parse(fs.readFileSync(file, "utf8").replace(/^[^{]*/, "").replace(/;\s*$/, ""));
const regen = process.argv.includes("--regen");

// The count RPC answers anonymous callers with a 4-question sample, so the check needs a
// real session. No password lives in this repo: export SAVANT_CHECK_EMAIL / SAVANT_CHECK_PASS
// from your own test account before running it.
if (!EMAIL || !PASS) {
  console.error("check-counts: FAILED, no check session. Set SAVANT_CHECK_EMAIL and SAVANT_CHECK_PASS");
  console.error("  (a test account's own credentials; never commit them, never use a readable password).");
  process.exit(1);
}
const auth = await fetch(SUPABASE + "/auth/v1/token?grant_type=password", {
  method: "POST",
  headers: { apikey: KEY, "Content-Type": "application/json" },
  body: JSON.stringify({ email: EMAIL, password: PASS }),
});
const session = await auth.json();
if (!session.access_token) {
  console.error("check-counts: FAILED, cannot sign in with the check session");
  process.exit(1);
}

async function count(u) {
  const r = await fetch(SUPABASE + "/rest/v1/rpc/unit_questions", {
    method: "POST",
    headers: { apikey: KEY, "Content-Type": "application/json", Authorization: "Bearer " + session.access_token },
    body: JSON.stringify({ p_unit: u }),
  });
  if (!r.ok) throw new Error(u + ": HTTP " + r.status);
  const rows = await r.json();
  if (!Array.isArray(rows)) throw new Error(u + ": unexpected reply");
  return rows.length;
}

const real = {}, bad = [], empty = [];
for (const u of Object.keys(declared)) {
  const n = await count(u);
  real[u] = n;
  if (n === 0) empty.push(u);
  else if (n !== declared[u]) bad.push([u, declared[u], n]);
}

if (regen) {
  const keys = Object.keys(declared).sort();
  fs.writeFileSync(file, "/* generated from public.questions by build/check-counts.mjs - do not edit by hand */\nwindow.SAVANT_Q_N=" + JSON.stringify(Object.fromEntries(keys.map(k => [k, real[k]]))) + ";\n");
  console.log("check-counts: regenerated savant-counts.js for " + keys.length + " units");
}

if (bad.length) {
  console.error("check-counts: FAILED, " + bad.length + " unit(s) disagree with the data");
  for (const b of bad) console.error("  " + b[0] + ": site says " + b[1] + ", data has " + b[2]);
  process.exit(1);
}
if (empty.length) {
  console.error("check-counts: FAILED, units with no questions: " + empty.join(", "));
  process.exit(1);
}
console.log("check-counts: OK, " + Object.keys(declared).length + " units match the data");
