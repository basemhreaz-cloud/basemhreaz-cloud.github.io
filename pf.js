(function(){function run(){try{var en=new URLSearchParams(location.search).get('lang')==='en';var A='٠١٢٣٤٥٦٧٨٩';function ad(n){n=String(n);return en?n:n.replace(/[0-9]/g,function(d){return A[+d]})}
var G=window.savantGrade,g=(G&&G.get())||'p1',ids=(G&&G.units(g))||[],tot=0,dn=0,fin=0;
ids.forEach(function(id){var r=(window.SAVANT_UNITS||{})[id]||{},t=r.total||0,d=(window.savantAns&&window.savantAns.stat(id).done)||0;tot+=t;dn+=Math.min(d,t);if(t>0&&d>=t)fin++;});
var term=(G&&G.term&&G.term.has(g)&&G.term.get())||1;
var nm=(G&&G.name&&G.name(g))||'';
var l1=document.getElementById('pfL1'),v1=document.getElementById('pfV1'),v2=document.getElementById('pfV2'),v3=document.getElementById('pfV3');
if(!v1)return;
l1.textContent=en?('Grade '+(+g.slice(1))):nm;
v1.textContent=en?('Term '+term):('ترم '+ad(term));
v2.textContent=en?(fin+' of '+ids.length):(ad(fin)+' من '+ad(ids.length));
v3.textContent=ad(tot?Math.round(dn/tot*100):0)+(en?'%':'٪');
var pl=document.querySelectorAll('#pfTrio .pl');if(en&&pl.length>2){pl[1].textContent='Units finished';pl[2].textContent='Progress';}
var nme=document.querySelector('#profile .pf-nm');if(en&&nme)nme.textContent='Basem';
}catch(e){document.documentElement.setAttribute('data-pferr',String(e&&e.message))}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(run,0)});else setTimeout(run,0);window.addEventListener('load',run);window.savantPfPaint=run;})();
