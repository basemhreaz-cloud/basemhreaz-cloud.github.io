// Fails the publish when a displayed count no longer matches the question data.
// Run: node build/check-counts.mjs   (exit 0 = every count matches, exit 1 = drift)
// Reads the counts file the site ships and re-counts every unit through the same
// RPC the app uses (rpc/unit_questions), with a student session.
const SUPABASE="https://podrldtgnxblqfhtvzym.supabase.co";
const KEY="sb_publishable_KdRGXkDQMREo2NSZL2m2MQ_5mbR1jdv";
const EMAIL=process.env.SAVANT_CHECK_EMAIL||"01000000099@students.basemhreaz-cloud.github.io";
const PASS=process.env.SAVANT_CHECK_PASS||"Test12345!";
import fs from "node:fs";
const file=fs.readFileSync(new URL("../savant-counts.js",import.meta.url),"utf8");
const declared=JSON.parse(file.slice(file.indexOf("{"),file.lastIndexOf(";")));
const tok=await (await fetch(SUPABASE+"/auth/v1/token?grant_type=password",{method:"POST",headers:{apikey:KEY,"Content-Type":"application/json"},body:JSON.stringify({email:EMAIL,password:PASS})})).json();
if(!tok.access_token){console.error("check-counts: cannot sign in");process.exit(1);}
const regen=process.argv.includes("--regen");
const real={}; const bad=[],missing=[];
for(const u of Object.keys(declared)){
  const r=await fetch(SUPABASE+"/rest/v1/rpc/unit_questions",{method:"POST",headers:{apikey:KEY,"Content-Type":"application/json",Authorization:"Bearer "+tok.access_token},body:JSON.stringify({p_unit:u})});
  const rows=await r.json();
  if(!Array.isArray(rows)){bad.push([u,declared[u],"error"]);continue;}
  real[u]=rows.length;
  if(rows.length!==declared[u])bad.push([u,declared[u],rows.length]);
  if(rows.length===0)missing.push(u);
}
if(regen){
  const keys=Object.keys(declared).sort();
  fs.writeFileSync(new URL("../savant-counts.js",import.meta.url),"/* generated from public.questions by build/check-counts.mjs - do not edit by hand */\nwindow.SAVANT_Q_N="+JSON.stringify(Object.fromEntries(keys.map(k=>[k,real[k]])),null,0)+";\n");
  console.log("check-counts: regenerated savant-counts.js for "+keys.length+" units");
  process.exit(bad.length?1:0);
}
if(bad.length){console.error("check-counts: FAILED, "+bad.length+" unit(s) disagree with the data");for(const b of bad)console.error("  "+b[0]+": site says "+b[1]+", data has "+b[2]);process.exit(1);}
if(missing.length){console.error("check-counts: FAILED, units with no questions: "+missing.join(", "));process.exit(1);}
console.log("check-counts: OK, "+Object.keys(declared).length+" units match the data");
