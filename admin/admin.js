
(function(){
  var SB_URL='https://podrldtgnxblqfhtvzym.supabase.co';
  var SB_KEY='sb_publishable_KdRGXkDQMREo2NSZL2m2MQ_5mbR1jdv';
  var SKEY='savant_admin_session';
  function $(id){return document.getElementById(id);}
  function sess(){try{return JSON.parse(localStorage.getItem(SKEY)||'null');}catch(e){return null;}}
  function setSess(s){if(s)localStorage.setItem(SKEY,JSON.stringify(s));else localStorage.removeItem(SKEY);}
  function save(d){if(!d||!d.access_token)return null;var s={access_token:d.access_token,refresh_token:d.refresh_token,expires_at:Date.now()+((d.expires_in||3600)*1000),user_id:(d.user&&d.user.id)||''};setSess(s);return s;}
  function api(path,o){
    o=o||{};var s=sess();
    var h={'apikey':SB_KEY,'Content-Type':'application/json'};
    if(s&&s.access_token&&!o.noauth)h['Authorization']='Bearer '+s.access_token;
    return fetch(SB_URL+path,{method:o.method||'GET',headers:h,body:o.body?JSON.stringify(o.body):undefined})
      .then(function(r){return r.text().then(function(t){var d=null;try{d=t?JSON.parse(t):null;}catch(e){d=t;}return {ok:r.ok,status:r.status,data:d};});});
  }
  function refresh(){var s=sess();if(!s||!s.refresh_token)return Promise.resolve(null);
    return fetch(SB_URL+'/auth/v1/token?grant_type=refresh_token',{method:'POST',headers:{'apikey':SB_KEY,'Content-Type':'application/json'},body:JSON.stringify({refresh_token:s.refresh_token})})
      .then(function(r){return r.json();}).then(save).catch(function(){return null;});}
  function authed(path,o){var s=sess();if(s&&s.expires_at&&(s.expires_at-Date.now())<60000){return refresh().then(function(){return api(path,o);});}return api(path,o);}
  function err(el,m){if(el)el.textContent=m||'';}
  function fmt(iso){try{return new Date(iso).toLocaleDateString('ar-EG',{day:'numeric',month:'short'});}catch(e){return '';}}
  function copy(t){try{if(navigator.clipboard)navigator.clipboard.writeText(t);}catch(e){}
    try{var ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();}catch(e){}}

  function show(ok){
    var rc=$('recCard'); if(rc&&ok)rc.classList.add('hide');
    $('loginCard').classList.toggle('hide',!!ok);
    $('app').classList.toggle('hide',!ok);
    $('logout').classList.toggle('hide',!ok);
  }
  /* who is asking: the profile row plus whether the database says this account owns the platform.
     The owner runs the place, so ownership opens the panel even when the row says something else. */
  function me(){var s=sess();if(!s||!s.user_id)return Promise.resolve(null);
    var prof=authed('/rest/v1/profiles?id=eq.'+s.user_id+'&select=name,role').then(function(r){return (r.ok&&r.data&&r.data[0])||null;}).catch(function(){return null;});
    var own=authed('/rest/v1/rpc/is_owner',{method:'POST',body:{}}).then(function(r){return !!(r.ok&&r.data===true);}).catch(function(){return false;});
    return Promise.all([prof,own]).then(function(a){var p=a[0];if(p)p.owner=a[1];return p;});}
  function canAdmin(p){return !!(p&&(p.role==='teacher'||p.owner));}

  function esc(v){return String(v==null?'':v).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function loadCodes(){
    return authed('/rest/v1/codes?select=code,seq,days,max_uses,uses,revoked,created_at,issued_at,used_by_name,used_at&order=seq.asc.nullslast&limit=300').then(function(r){
      var tb=$('codesTbl').querySelector('tbody');if(!tb)return;
      if(!r.ok){tb.innerHTML='';err($('mintErr'),'مش قادر أجيب الأكواد.');return;}
      var rows=r.data||[];
      $('codesEmpty').textContent=rows.length?'':'مفيش أكواد.';
      tb.innerHTML=rows.map(function(c){
        /* only an issued code can be redeemed: an unissued row is stock, not a working code */
        var st='<span class="pill ok">متاح</span>';
        if(c.revoked)st='<span class="pill bad">ملغي</span>';
        else if(c.uses>=c.max_uses)st='<span class="pill bad">مستخدم</span>';
        else if(!c.issued_at)st='<span class="pill bad">مش مفعّل</span>';
        var who=c.used_by_name||'—';
        var when=fmt(c.used_at||c.created_at);
        return '<tr><td>'+(c.seq||'—')+'</td><td><span class="code">'+esc(c.code)+'</span></td><td>'+st+'</td>'+
          '<td>'+esc(who)+'</td><td><span class="muted" style="font-size:11.5px">'+when+'</span></td>'+
          '<td>'+(c.issued_at&&!c.revoked&&c.uses<c.max_uses?('<button class="copy" data-c="'+esc(c.code)+'">انسخ</button>'):'<span class="muted">—</span>')+'</td></tr>';
      }).join('');
      [].forEach.call(tb.querySelectorAll('[data-c]'),function(b){b.addEventListener('click',function(){copy(b.getAttribute('data-c'));b.textContent='اتنسخ';});});
    });
  }
  function loadStudents(){
    return Promise.all([
      authed('/rest/v1/rpc/students_overview',{method:'POST',body:{}}),
      authed('/rest/v1/exam_results?select=user_id,score,total&limit=2000')
    ]).then(function(res){
      var r=res[0], tb=$('stuTbl').querySelector('tbody');if(!tb)return;
      if(!r.ok){tb.innerHTML='';err($('mintErr'),'مش قادر أجيب الطلاب.');return;}
      var exr=(res[1]&&res[1].ok&&res[1].data)||[];
      var cnt={}, sum={};
      exr.forEach(function(x){var uid=x.user_id||'';cnt[uid]=(cnt[uid]||0)+1;sum[uid]=(sum[uid]||0)+(x.total?(100*x.score/x.total):0);});
      var rows=r.data||[];
      $('stuEmpty').textContent=rows.length?'':'مفيش طلاب.';
      tb.innerHTML=rows.map(function(u){
        var a=+u.answered||0,k=+u.correct||0,p=a?Math.round(k*100/a):0;
        var uid=u.id||u.user_id||'', ec=cnt[uid]||0, ea=ec?(Math.round(sum[uid]/ec)+'%'):'—';
        return '<tr><td>'+esc(u.name||'—')+'</td><td dir="ltr">'+esc(u.phone||'—')+'</td><td>'+a+'</td><td>'+k+'</td><td>'+p+'%</td>'+
          '<td>'+ec+'</td><td>'+ea+'</td>'+
          '<td>'+(u.code?'<span class="code">'+esc(u.code)+'</span>':'<span class="pill bad">مفيش</span>')+'</td></tr>';
      }).join('');
    });
  }
  function allStudents(){
    var out=[], PAGE=1000;
    function step(from){
      return authed('/rest/v1/profiles?select=id,name,phone&role=eq.student&order=name.asc&limit='+PAGE+'&offset='+from).then(function(r){
        if(!r.ok) return out;
        var rows=r.data||[]; out=out.concat(rows);
        if(rows.length===PAGE) return step(from+PAGE);
        return out;
      }).catch(function(){ return out; });
    }
    return step(0);
  }
  function loadNtf(){
    return Promise.all([
      allStudents().then(function(rows){ return {ok:true,data:rows}; }),
      authed('/rest/v1/notifications?select=id,user_id,body,kind,created_at,read_at&order=created_at.desc&limit=50')
    ]).then(function(res){
      var st=(res[0]&&res[0].ok&&res[0].data)||[], nt=(res[1]&&res[1].ok&&res[1].data)||[];
      var sel=$('ntfTo');
      if(sel && !sel.options.length){
        sel.innerHTML='<option value="">كل الطلاب</option>';
        st.forEach(function(u){
          var o=document.createElement('option'); o.value=u.id;
          o.textContent=(u.name||u.phone||'طالب')+(u.phone?(' · '+u.phone):'');
          sel.appendChild(o);
        });
      }
      var names={}; st.forEach(function(u){names[u.id]=(u.name||u.phone||'طالب');});
      var tb=$('ntfTbl').querySelector('tbody'); if(!tb)return;
      var K={general:'عام',grade:'درجة',fees:'مصروفات'};
      $('ntfEmpty').textContent=nt.length?'':'مفيش إشعارات لسه.';
      tb.innerHTML=nt.map(function(x){
        return '<tr><td style="min-width:140px">'+esc(x.body)+'</td><td>'+(K[x.kind]||'عام')+'</td><td>'+esc(names[x.user_id]||'—')+'</td><td>'+(x.read_at?'اتقرأ':'جديد')+'</td></tr>';
      }).join('');
    }).catch(function(){});
  }
  $('ntfGo').addEventListener('click',function(){
    err($('ntfErr'),''); $('ntfOk').textContent='';
    var body=($('ntfBody').value||'').trim(), kind=$('ntfKind').value||'general', to=$('ntfTo').value||'';
    if(!body){err($('ntfErr'),'اكتب نص الإشعار.');return;}
    var ids = to ? [to] : Array.prototype.map.call($('ntfTo').options,function(o){return o.value;}).filter(Boolean);
    if(!ids.length){err($('ntfErr'),'مفيش طلاب.');return;}
    $('ntfGo').disabled=true;
    var total=ids.length, done=0, okN=0, failed=0, CH=200;
    function chunk(i){
      var part=ids.slice(i,i+CH).map(function(uid){return {user_id:uid, body:body, kind:kind};});
      if(!part.length) return Promise.resolve();
      return authed('/rest/v1/notifications',{method:'POST',body:part}).then(function(r){
        if(r.ok){ okN+=part.length; } else { failed+=part.length; }
        done+=part.length;
        $('ntfOk').textContent='بيبعت… '+done+' من '+total;
        return chunk(i+CH);
      }).catch(function(){ failed+=part.length; done+=part.length; return chunk(i+CH); });
    }
    chunk(0).then(function(){
      $('ntfGo').disabled=false;
      if(okN===0){err($('ntfErr'),'مفيش إشعار اتبعت. اتأكد إنك داخل بحساب الإدارة.');return;}
      $('ntfOk').textContent = failed
        ? ('اتبعت لـ '+okN+' من '+total+' · فشل '+failed)
        : ('اتبعت لـ '+okN+' من '+total+' ✓');
      if(!failed) $('ntfBody').value='';
      setTimeout(function(){$('ntfOk').textContent='';},4000);
      loadNtf();
    });
  });

  function boot(){
    if(_rt){showRec();return;}
    var s=sess();
    if(!s){show(false);return;}
    me().then(function(p){
      if(canAdmin(p)){show(true);loadCodes();loadStudents();}
      else{setSess(null);show(false);}
    });
  }

  $('loginBtn').addEventListener('click',function(){
    var em=($('email').value||'').trim().toLowerCase(),pw=$('pass').value||'';
    err($('loginErr'),'');
    if(!em||pw.length<6){err($('loginErr'),'اكتب الإيميل وكلمة السر.');return;}
    $('loginBtn').disabled=true;
    api('/auth/v1/token?grant_type=password',{method:'POST',noauth:true,body:{email:em,password:pw}}).then(function(r){
      if(!r.ok){$('loginBtn').disabled=false;err($('loginErr'),'الإيميل أو كلمة السر مش صح.');return;}
      save(r.data);
      return me().then(function(p){
        $('loginBtn').disabled=false;
        if(!canAdmin(p)){setSess(null);err($('loginErr'),'الحساب ده مش حساب إدارة.');return;}
        show(true);loadCodes();loadStudents();
      });
    }).catch(function(){$('loginBtn').disabled=false;err($('loginErr'),'حصلت مشكلة، جرّب تاني.');});
  });

  /* ---- password recovery: a link from the email lands here, the student or the teacher sets a new password ---- */
  var REDIR=location.origin+'/admin/?reset=1';
  function recToken(){var h=(location.hash||'').replace(/^#/,'');if(!h||h.indexOf('access_token')<0)return null;
    var q={};h.split('&').forEach(function(kv){var i=kv.indexOf('=');if(i<0)return;q[kv.slice(0,i)]=decodeURIComponent(kv.slice(i+1)||'');});
    return (q.type==='recovery'&&q.access_token)?q:null;}
  function recEmail(){try{return (localStorage.getItem('savant_rec_email')||'').trim().toLowerCase();}catch(e){return '';}}
  function showRec(){
    $('loginCard').classList.add('hide');$('app').classList.add('hide');$('logout').classList.add('hide');
    $('recCard').classList.remove('hide');err($('recErr'),'');
    var who=$('recWho'); if(who)who.textContent=recEmail()?('الحساب: '+recEmail()):'';
    var f=$('np1'); if(f)f.focus();
  }
  var _rt=recToken();
  if(_rt)showRec();

  $('forgotBtn').addEventListener('click',function(){
    var em=($('email').value||'').trim().toLowerCase();
    err($('loginErr'),'');
    if(!em||em.indexOf('@')<0){err($('loginErr'),'اكتب الإيميل اللي بتسجل بيه فوق، وبعدين اضغط «نسيت كلمة السر».');return;}
    $('forgotBtn').disabled=true;
    api('/auth/v1/recover?redirect_to='+encodeURIComponent(REDIR),{method:'POST',noauth:true,body:{email:em}}).then(function(r){
      $('forgotBtn').disabled=false;
      try{localStorage.setItem('savant_rec_email',em);}catch(e){}
      if(!r.ok){err($('loginErr'),'مش قادر أبعت اللينك دلوقتي، جرّب بعد شوية.');return;}
      err($('loginErr'),'بعتنالك لينك على '+em+' — افتحه من الإيميل وهتلاقي مكان تحدد فيه كلمة سر جديدة.');
    }).catch(function(){$('forgotBtn').disabled=false;err($('loginErr'),'حصلت مشكلة، جرّب تاني.');});
  });

  $('savePassBtn').addEventListener('click',function(){
    var tok=recToken();
    if(!tok){err($('recErr'),'اللينك ده مش صالح أو انتهت صلاحيته. اطلب لينك جديد.');return;}
    var p1=$('np1').value||'',p2=$('np2').value||'';
    err($('recErr'),'');
    if(p1.length<8){err($('recErr'),'كلمة السر لازم ٨ حروف على الأقل.');return;}
    if(p1!==p2){err($('recErr'),'الكلمتين مش زي بعض.');return;}
    var em=recEmail()||($('email').value||'').trim().toLowerCase();
    $('savePassBtn').disabled=true;
    fetch(SB_URL+'/auth/v1/user',{method:'PUT',headers:{'apikey':SB_KEY,'Authorization':'Bearer '+tok.access_token,'Content-Type':'application/json'},body:JSON.stringify({password:p1})})
      .then(function(r){return r.text().then(function(t){return {ok:r.ok,data:t};});})
      .then(function(r){
        $('savePassBtn').disabled=false;
        if(!r.ok){err($('recErr'),'مش قادر أحفظ كلمة السر: '+String(r.data).slice(0,90));return;}
        try{history.replaceState(null,'',location.pathname+'?reset=done');}catch(e){}
        if(!em){err($('recErr'),'اتحفظت. ادخل بيها من الشاشة الأولى.');$('recCard').classList.add('hide');$('loginCard').classList.remove('hide');return;}
        return fetch(SB_URL+'/auth/v1/token?grant_type=password',{method:'POST',headers:{'apikey':SB_KEY,'Content-Type':'application/json'},body:JSON.stringify({email:em,password:p1})})
          .then(function(r2){return r2.json();}).then(function(d){
            if(!d||!d.access_token){err($('recErr'),'اتحفظت. ادخل بيها من الشاشة الأولى.');$('recCard').classList.add('hide');$('loginCard').classList.remove('hide');return;}
            save(d);
            return me().then(function(pr){
              if(!canAdmin(pr)){setSess(null);err($('recErr'),'اتحفظت، بس الحساب ده مش حساب إدارة.');$('recCard').classList.add('hide');$('loginCard').classList.remove('hide');return;}
              show(true);loadCodes();loadStudents();
            });
          });
      }).catch(function(){$('savePassBtn').disabled=false;err($('recErr'),'حصلت مشكلة، جرّب تاني.');});
  });

  $('logout').addEventListener('click',function(){setSess(null);show(false);$('pass').value='';});

  $('mintBtn').addEventListener('click',function(){
    var d=parseInt($('days').value||'30',10),u=parseInt($('uses').value||'1',10);
    err($('mintErr'),'');
    if(!(d>0)||!(u>0)){err($('mintErr'),'الأيام وعدد الطلاب لازم أكبر من صفر.');return;}
    $('mintBtn').disabled=true;
    authed('/rest/v1/rpc/mint_code',{method:'POST',body:{p_days:d,p_max_uses:u,p_note:($('note').value||'')}}).then(function(r){
      $('mintBtn').disabled=false;
      if(!r.ok||!r.data){err($('mintErr'),'مش قادر أولّد كود. اتأكد إنك داخل بحساب الإدارة.');return;}
      var code=(typeof r.data==='string')?r.data:(r.data[0]||'');
      $('newCode').classList.remove('hide');$('newCode').textContent=code;
      $('copyNew').classList.remove('hide');
      loadCodes();
    }).catch(function(){$('mintBtn').disabled=false;err($('mintErr'),'حصلت مشكلة، جرّب تاني.');});
  });
  $('copyNew').addEventListener('click',function(){copy($('newCode').textContent||'');$('copyNew').textContent='اتنسخ';});

  [].forEach.call(document.querySelectorAll('.tabs button'),function(b){
    b.addEventListener('click',function(){
      [].forEach.call(document.querySelectorAll('.tabs button'),function(x){x.classList.toggle('on',x===b);});
      var t=b.getAttribute('data-tab');
      $('tab-codes').classList.toggle('hide',t!=='codes');
      $('tab-students').classList.toggle('hide',t!=='students');
      $('tab-dates').classList.toggle('hide',t!=='dates');
      $('tab-hw').classList.toggle('hide',t!=='hw');
      $('tab-exams').classList.toggle('hide',t!=='exams');
      $('tab-content').classList.toggle('hide',t!=='content');
      if(t==='students'){loadStudents();loadNtf();}
      else if(t==='dates')loadTerms();
      else if(t==='hw')loadHw();
      else if(t==='exams')loadExams();
      else if(t==='content')loadContent();
      else loadCodes();
    });
  });

  function loadTerms(){
    return authed('/rest/v1/settings?select=key,value&key=eq.terms').then(function(r){
      if(!r.ok||!r.data||!r.data[0])return;
      var v=r.data[0].value||{};
      $('sYear').value=v.year||'';
      $('sT1').value=v.term1_start||'';
      $('sT2').value=v.term2_start||'';
      if($('sT2o'))$('sT2o').value=v.term2_official||'';
      if($('sYE'))$('sYE').value=v.year_end||'';
      $('sGap').value=v.unit_gap_days||14;
    }).catch(function(){});
  }
  var uo=$('useOfficial');
  if(uo)uo.addEventListener('click',function(){
    if(!$('sT2o')||!$('sT2o').value){err($('termsErr'),'اكتب تاريخ بداية الترم التاني الرسمي الأول.');return;}
    $('sT2').value=$('sT2o').value;
    err($('termsErr'),'');$('termsOk').textContent='التحويل بقى على الرسمي — اضغط حفظ.';
  });
  $('saveTerms').addEventListener('click',function(){
    err($('termsErr'),'');$('termsOk').textContent='';
    var v={year:$('sYear').value.trim(),term1_start:$('sT1').value,term2_start:$('sT2').value,
      term2_official:($('sT2o')?$('sT2o').value:''),year_end:($('sYE')?$('sYE').value:''),
      unit_gap_days:parseInt($('sGap').value||'14',10)};
    if(!v.term1_start||!v.term2_start){err($('termsErr'),'التاريخين مطلوبين.');return;}
    if(!(v.unit_gap_days>0)){err($('termsErr'),'مدة الوحدة لازم أكبر من صفر.');return;}
    $('saveTerms').disabled=true;
    authed('/rest/v1/settings?key=eq.terms',{method:'PATCH',body:{value:v,updated_at:new Date().toISOString()}}).then(function(r){
      $('saveTerms').disabled=false;
      if(!r.ok){err($('termsErr'),'مش قادر أحفظ. اتأكد إنك داخل بحساب الإدارة.');return;}
      $('termsOk').textContent='اتحفظ ✓';setTimeout(function(){$('termsOk').textContent='';},2500);
    }).catch(function(){$('saveTerms').disabled=false;err($('termsErr'),'حصلت مشكلة، جرّب تاني.');});
  });

  var UNITS = {"p1": {"1": ["u1", "u2", "u3", "u4", "u5", "u6"], "2": ["g1t2u1", "g1t2u2", "g1t2u3", "g1t2u4", "g1t2u5", "g1t2u6"]}, "p2": {"1": ["g2t1u1", "g2t1u2", "g2t1u3", "g2t1u4", "g2t1u5", "g2t1u6"], "2": ["g2t2u1", "g2t2u2", "g2t2u3", "g2t2u4", "g2t2u5", "g2t2u6"]}, "p3": {"1": ["g3t1u1", "g3t1u2", "g3t1u3", "g3t1u4", "g3t1u5", "g3t1u6"], "2": ["g3t2u1", "g3t2u2", "g3t2u3", "g3t2u4", "g3t2u5", "g3t2u6"]}, "p4": {"1": [], "2": ["g4t2u1", "g4t2u2", "g4t2u3", "g4t2u4", "g4t2u5", "g4t2u6"]}, "p5": {"1": [], "2": ["g5t2u1", "g5t2u2", "g5t2u3", "g5t2u4", "g5t2u5"]}, "p6": {"1": [], "2": ["g6t2u1", "g6t2u2", "g6t2u3", "g6t2u4", "g6t2u5"]}};
  var GNAME={p1:'أول ابتدائي',p2:'تاني ابتدائي',p3:'تالت ابتدائي',p4:'رابع ابتدائي',p5:'خامس ابتدائي',p6:'سادس ابتدائي'};
  var UTITLE={u1:'Welcome to My School',u2:'The Garden of Colors and Shapes',u3:'I Love My Family',u4:'My Body and My Senses',u5:'On the Farm',u6:'Animals Around Me'};
  var UIX={};
  Object.keys(UNITS).forEach(function(g){[1,2].forEach(function(t){(UNITS[g][String(t)]||[]).forEach(function(id,ix){UIX[id]={g:g,t:t,n:ix+1};});});});
  function ad2(n){return String(n).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[+d];});}
  function unitLabel(id){var m=UIX[id]; if(!m)return id;
    return 'الوحدة '+ad2(m.n)+(UTITLE[id]?(' · '+UTITLE[id]):'')+' · '+GNAME[m.g]+' · الترم '+(m.t===2?'التاني':'الأول');}
  function unitCell(id){var m=UIX[id]; if(!m)return id;
    return '<div style="font-weight:700">الوحدة '+ad2(m.n)+'</div>'
      +(UTITLE[id]?('<div style="font-size:12px;margin-top:2px"><bdi>'+UTITLE[id]+'</bdi></div>'):'')
      +'<div style="font-size:11px;color:var(--muted);margin-top:3px">'+GNAME[m.g]+' · الترم '+(m.t===2?'التاني':'الأول')+'</div>';}
  function fmtAr(iso){try{return new Date(iso).toLocaleDateString('ar-EG',{day:'numeric',month:'long',year:'numeric'});}catch(e){return '';}}
  var MONTHS=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
  function buildDue(){var d=$('hwDueD'),m=$('hwDueM'),y=$('hwDueY'); if(!d||d.options.length)return;
    var h='<option value="">يوم</option>'; for(var i=1;i<=31;i++)h+='<option value="'+i+'">'+ad2(i)+'</option>'; d.innerHTML=h;
    var hm='<option value="">شهر</option>'; MONTHS.forEach(function(x,ix){hm+='<option value="'+(ix+1)+'">'+x+'</option>';}); m.innerHTML=hm;
    var yr=new Date().getFullYear(), hy='<option value="">سنة</option>'; for(var k=0;k<3;k++)hy+='<option value="'+(yr+k)+'">'+ad2(yr+k)+'</option>'; y.innerHTML=hy;}
  function dueVal(){var d=$('hwDueD').value,m=$('hwDueM').value,y=$('hwDueY').value;
    if(!d||!m||!y)return ''; return y+'-'+('0'+m).slice(-2)+'-'+('0'+d).slice(-2);}
  function buildUnits(){
    var sel=$('hwUnit'); if(!sel||sel.options.length)return;
    Object.keys(UNITS).forEach(function(g){
      [1,2].forEach(function(t){
        (UNITS[g][String(t)]||[]).forEach(function(id,ix){
          var o=document.createElement('option');
          o.value=id; o.textContent='الوحدة '+ad2(ix+1)+(UTITLE[id]?(' · '+UTITLE[id]):'')+' · '+GNAME[g]+' · الترم '+(t===2?'التاني':'الأول');
          sel.appendChild(o);
        });
      });
    });
  }
  function loadHw(){
    buildUnits();
    buildDue();
    return Promise.all([
      authed('/rest/v1/homework?select=id,unit,qcount,due_at,created_at&order=created_at.desc&limit=100'),
      authed('/rest/v1/homework_done?select=homework_id,correct&limit=1000')
    ]).then(function(res){
      var tb=$('hwTbl').querySelector('tbody'); if(!tb)return;
      if(!res[0].ok){tb.innerHTML='';err($('hwErr'),'مش قادر أجيب الواجبات.');return;}
      var rows=res[0].data||[], done=(res[1].ok&&res[1].data)||[];
      var byHw={}; done.forEach(function(d){byHw[d.homework_id]=(byHw[d.homework_id]||0)+1;});
      $('hwEmpty').textContent=rows.length?'':'مفيش واجب لسه.';
      tb.innerHTML=rows.map(function(h){
        var d=h.due_at?fmtAr(h.due_at):'—';
        return '<tr><td style="min-width:150px">'+unitCell(h.unit)+'</td><td>'+h.qcount+'</td><td>'+d+'</td><td>'+(byHw[h.id]||0)+'</td></tr>';
      }).join('');
    }).catch(function(){});
  }
  function buildExUnits(){var sel=$('exUnit'); if(!sel||sel.options.length)return;
    Object.keys(UNITS).forEach(function(g){
      [1,2].forEach(function(t){
        (UNITS[g][String(t)]||[]).forEach(function(id,ix){
          var o=document.createElement('option');
          o.value=id;
          o.textContent='الوحدة '+ad2(ix+1)+(UTITLE[id]?(' · '+UTITLE[id]):'')+' · '+GNAME[g]+' · الترم '+(t===2?'التاني':'الأول');
          sel.appendChild(o);
        });
      });
    });
  }
  function loadExams(){
    buildExUnits();
    return Promise.all([
      authed('/rest/v1/exams?select=id,unit,title,qcount,duration_min,published,created_at&order=created_at.desc&limit=100'),
      authed('/rest/v1/exam_results?select=exam_id,score,total&limit=2000')
    ]).then(function(res){
      var tb=$('exTbl').querySelector('tbody'); if(!tb)return;
      if(!res[0].ok){tb.innerHTML='';err($('exErr'),'مش قادر أجيب الامتحانات.');return;}
      var rows=res[0].data||[], done=(res[1].ok&&res[1].data)||[];
      var n={}, sum={};
      done.forEach(function(d){n[d.exam_id]=(n[d.exam_id]||0)+1; sum[d.exam_id]=(sum[d.exam_id]||0)+(d.total?(100*d.score/d.total):0);});
      $('exEmpty').textContent=rows.length?'':'مفيش امتحان لسه.';
      tb.innerHTML=rows.map(function(x){
        var avg=n[x.id]?(Math.round(sum[x.id]/n[x.id])+'%'):'—';
        return '<tr><td style="min-width:150px">'+unitCell(x.unit)
          +(x.title?('<div style="font-size:11.5px;margin-top:3px">'+esc(x.title)+'</div>'):'')
          +(x.published?'':'<div style="font-size:11px;color:var(--muted);margin-top:2px">مش منشور</div>')
          +'</td><td>'+x.qcount+'</td><td>'+(x.duration_min?(x.duration_min+' د'):'مفتوح')+'</td><td>'+(n[x.id]||0)+'</td><td>'+avg+'</td></tr>';
      }).join('');
    }).catch(function(){});
  }
  $('exGo').addEventListener('click',function(){
    err($('exErr'),''); $('exOk').textContent='';
    var unit=$('exUnit').value, q=parseInt($('exQ').value||'10',10),
        mnRaw=($('exMin').value||'').trim(), mn=mnRaw?parseInt(mnRaw,10):null,
        title=($('exTitle').value||'').trim(), pub=$('exPub').checked;
    if(!unit){err($('exErr'),'اختار الوحدة.');return;}
    if(!(q>0&&q<=200)){err($('exErr'),'عدد الأسئلة لازم بين ١ و ٢٠٠.');return;}
    if(mnRaw&&!(mn>=1&&mn<=180)){err($('exErr'),'المدة لازم بين ١ و ١٨٠ دقيقة، أو سيبها فاضية لوقت مفتوح.');return;}
    $('exGo').disabled=true;
    authed('/rest/v1/exams',{method:'POST',body:{unit:unit,title:title||null,qcount:q,duration_min:mn,published:pub}}).then(function(r){
      $('exGo').disabled=false;
      if(!r.ok){err($('exErr'),'مش قادر أنشئ الامتحان. اتأكد إنك داخل بحساب الإدارة.');return;}
      $('exOk').textContent='اتعمل ✓';setTimeout(function(){$('exOk').textContent='';},2500);
      loadExams();
    }).catch(function(){$('exGo').disabled=false;err($('exErr'),'حصلت مشكلة، جرّب تاني.');});
  });

  $('hwGo').addEventListener('click',function(){
    err($('hwErr'),'');$('hwOk').textContent='';
    var unit=$('hwUnit').value, q=parseInt($('hwQ').value||'10',10), due=dueVal();
    if(!unit){err($('hwErr'),'اختار الوحدة.');return;}
    if(!(q>0&&q<=200)){err($('hwErr'),'عدد الأسئلة لازم بين ١ و ٢٠٠.');return;}
    $('hwGo').disabled=true;
    authed('/rest/v1/homework',{method:'POST',body:{unit:unit,qcount:q,due_at:due?new Date(due+'T20:00:00').toISOString():null}}).then(function(r){
      $('hwGo').disabled=false;
      if(!r.ok){err($('hwErr'),'مش قادر أنشئ الواجب. اتأكد إنك داخل بحساب الإدارة.');return;}
      $('hwOk').textContent='اتعمل ✓';setTimeout(function(){$('hwOk').textContent='';},2500);
      loadHw();
    }).catch(function(){$('hwGo').disabled=false;err($('hwErr'),'حصلت مشكلة، جرّب تاني.');});
  });

  /* ---------- content tool: enter one question, preview it as the student sees it, publish ---------- */
  var ctEdit=null;
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function ctPayload(){
    var t=$('ctType').value,q=($('ctQ').value||'').trim(),ans=($('ctAns').value||'').trim();
    var p={t:t,q:q,ans:ans};
    var ar=($('ctAr').value||'').trim(); if(ar)p.ar=ar;
    var lt=($('ctLt').value||'').trim(); if(lt)p.lt=lt;
    var psg=($('ctPsg').value||'').trim(); if(psg)p.passage=psg;
    var im=($('ctImg').value||'').trim(); if(im)p.img=im;
    var opts=($('ctOpts').value||'').split('\n').map(function(x){return x.trim();}).filter(function(x){return x;});
    if(opts.length)p.opts=opts;
    return p;
  }
  function imgUrl(k){
    var u=window.SAVANT_IMAGES&&window.SAVANT_IMAGES[k];
    if(!u)return '';
    return u.charAt(0)==='/'?u:'/'+u.replace(/^\.\//,'');
  }
  function ctImgShow(key){
    var box=$('ctImgPrev'); if(!box)return;
    var u=imgUrl(key);
    box.innerHTML=!key?'':(u?'<img src="'+esc(u)+'" alt="" style="max-width:120px;border-radius:12px;display:block">':'<span class="err">المفتاح ده مش في مكتبة الصور.</span>');
  }
  function ctImgCheck(p,cb){
    if(p.t!=='picq')return cb(true);
    var u=imgUrl(p.img); if(!u)return cb(false);
    var im=new Image(); im.onload=function(){cb(true);}; im.onerror=function(){cb(false);}; im.src=u;
  }
  function ctRender(){
    var p=ctPayload(),h='';
    if(p.img){
      var iu=imgUrl(p.img);
      h+='<div style="margin:0 0 12px;text-align:center">'+(iu?'<img src="'+esc(iu)+'" alt="" style="max-width:100%;max-height:260px;border-radius:16px;display:block;margin:0 auto">':'<div class="err">الصورة «'+esc(p.img)+'» مش في مكتبة الصور.</div>')+'</div>';
    }
    if(p.passage)h+='<details open style="background:rgba(255,255,255,.74);border:1px solid rgba(75,42,140,.14);border-radius:18px;padding:10px 14px 12px;margin:0 0 12px"><summary style="font-size:12px;font-weight:700;color:var(--violet)">القطعة</summary><div style="font-size:14px;line-height:1.9;direction:ltr;text-align:left;margin-top:9px">'+esc(p.passage)+'</div></details>';
    h+='<div style="text-align:center;font-size:12px;font-weight:700;color:var(--muted);margin:6px 0 10px">اختار الإجابة</div>';
    h+='<div style="font-size:18px;font-weight:700;text-align:center;line-height:1.7;direction:ltr">'+esc(p.q).replace(/___/g,'<span style="display:inline-block;min-width:90px;height:20px;vertical-align:-4px;border-bottom:3px solid #7E68B8"></span>')+'</div>';
    if(p.opts&&p.opts.length){
      h+='<div style="margin-top:14px">';
      p.opts.forEach(function(o){
        var right=String(o).toLowerCase()===String(p.ans).toLowerCase();
        h+='<div style="padding:14px;border-radius:16px;margin-bottom:8px;text-align:center;font-weight:700;direction:ltr;'+(right?'background:rgba(75,42,140,.12);border:1.5px solid rgba(75,42,140,.4)':'background:rgba(255,255,255,.9);border:1px solid var(--line)')+'">'+esc(o)+'</div>';
      });
      h+='</div>';
    }else{
      h+='<div style="margin-top:14px;padding:14px;border-radius:16px;background:rgba(255,255,255,.9);border:1px solid var(--line);text-align:center;font-weight:700;direction:ltr">'+esc(p.ans)+'</div>';
    }
    $('ctPrev').innerHTML=h;
    $('ctPrevCard').style.display='';
  }
  function ctReset(){
    ctEdit=null;
    $('ctQ').value='';$('ctOpts').value='';$('ctAns').value='';$('ctAr').value='';$('ctLt').value='';$('ctPsg').value='';$('ctOrd').value='';$('ctImg').value='';ctImgShow('');
    $('ctSave').textContent='انشر السؤال';
    $('ctCancel').classList.add('hide');
    $('ctPrevCard').style.display='none';
    err($('ctErr'),'');
  }
  function ctLoad(unit){
    var tb=$('ctTbl').querySelector('tbody'); tb.innerHTML='';
    $('ctEmpty').textContent='';
    if(!unit){$('ctEmpty').textContent='اكتب رقم الوحدة الأول.';return Promise.resolve();}
    return authed('/rest/v1/rpc/q_list',{method:'POST',body:{p_unit:unit}}).then(function(r){
      if(!r.ok){err($('ctErr'),'مش قادر أقرأ أسئلة الوحدة. اتأكد إنك داخل بحساب المدرس.');return;}
      var rows=Array.isArray(r.data)?r.data:[];
      if(!rows.length){$('ctEmpty').textContent='الوحدة دي مفيهاش أسئلة لسه.';return;}
      rows.forEach(function(row){
        var p=row.payload||{};
        var tr=document.createElement('tr');
        tr.innerHTML='<td>'+ad2(row.ord)+'</td><td>'+esc(p.t||'')+'</td><td style="max-width:170px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap"><bdi>'+esc(p.q||'')+'</bdi></td><td><button class="copy" data-edit="'+row.id+'">تعديل</button></td>';
        tb.appendChild(tr);
      });
      /* the unit's image library, and the «صورة + سؤال» rows that carry no image */
      var man=window.SAVANT_IMAGES||{},keys=Object.keys(man).filter(function(k){return k.indexOf(unit+'.')===0;});
      if(!keys.length)keys=Object.keys(man);
      var dl=$('ctImgList'); if(dl)dl.innerHTML=keys.slice(0,400).map(function(k){return '<option value="'+k+'"></option>';}).join('');
      var miss=rows.filter(function(r){var p=r.payload||{};return p.t==='picq'&&!p.img;});
      var mb=$('ctMiss');
      if(mb){
        if(!miss.length){mb.innerHTML='<div class="ok">مفيش ولا سؤال «صورة + سؤال» ناقص صورة في الوحدة دي.</div>';}
        else{
          mb.innerHTML='<div class="err" style="margin-bottom:8px">'+miss.length+' سؤال «صورة + سؤال» من غير صورة:</div>'+miss.map(function(r){var p=r.payload||{};return '<div style="display:flex;gap:8px;align-items:center;padding:7px 0;border-bottom:1px solid var(--line)"><b style="min-width:34px">'+ad2(r.ord)+'</b><span style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap"><bdi>'+esc(p.q||'')+'</bdi></span><button class="copy" data-fix="'+r.id+'">ظبطها</button></div>';}).join('');
          [].forEach.call(mb.querySelectorAll('[data-fix]'),function(b){b.addEventListener('click',function(){var ed=tb.querySelector('[data-edit="'+b.getAttribute('data-fix')+'"]'); if(ed)ed.click();});});
        }
      }
      [].forEach.call(tb.querySelectorAll('[data-edit]'),function(b){
        b.addEventListener('click',function(){
          var id=b.getAttribute('data-edit');
          var row=rows.filter(function(x){return String(x.id)===String(id);})[0]; if(!row)return;
          var p=row.payload||{};
          ctEdit=row;
          $('ctType').value=p.t||'mcq'; $('ctOrd').value=row.ord; $('ctQ').value=p.q||'';
          $('ctOpts').value=(p.opts||[]).join('\n'); $('ctAns').value=p.ans||'';
          $('ctAr').value=p.ar||''; $('ctLt').value=p.lt||''; $('ctPsg').value=p.passage||'';
          $('ctImg').value=p.img||''; ctImgShow(p.img||'');
          $('ctSave').textContent='احفظ التعديل'; $('ctCancel').classList.remove('hide');
          ctRender();
          window.scrollTo({top:0,behavior:'smooth'});
        });
      });
    }).catch(function(){err($('ctErr'),'حصلت مشكلة في القراءة، جرّب تاني.');});
  }
  function loadContent(){
    var dl=$('ctUnitList');
    if(dl&&!dl.options.length){
      var ids=[];
      Object.keys(UNITS).forEach(function(g){[1,2].forEach(function(t){(UNITS[g][String(t)]||[]).forEach(function(id){ids.push(id);});});});
      ['m1','m2','m3'].forEach(function(g){['t1','t2'].forEach(function(t){for(var i=1;i<=6;i++)ids.push(g+t+'u'+i);});});
      ['g4','g5','g6'].forEach(function(g){for(var i=1;i<=6;i++)ids.push(g+'t1u'+i);});
      dl.innerHTML=ids.map(function(x){return '<option value="'+x+'"></option>';}).join('');
    }
    return ctLoad(($('ctUnit').value||'').trim().toLowerCase());
  }
  $('ctPrevBtn').addEventListener('click',ctRender);
  $('ctImg').addEventListener('input',function(){ctImgShow(($('ctImg').value||'').trim());});
  $('ctType').addEventListener('change',function(){if($('ctType').value==='picq'&&!($('ctImg').value||'').trim())err($('ctErr'),'النوع ده محتاج صورة: اختار مفتاح صورة من القائمة.');else err($('ctErr'),'');});
  $('ctCancel').addEventListener('click',ctReset);
  $('ctUnit').addEventListener('change',function(){ctReset();ctLoad(($('ctUnit').value||'').trim().toLowerCase());});
  $('ctSave').addEventListener('click',function(){
    err($('ctErr'),'');$('ctOk').textContent='';
    var unit=($('ctUnit').value||'').trim().toLowerCase(),p=ctPayload();
    if(!unit){err($('ctErr'),'اكتب رقم الوحدة.');return;}
    if(!p.q){err($('ctErr'),'السؤال فاضي.');return;}
    if((p.t==='mcq'||p.t==='order'||p.t==='picq')&&(!p.opts||p.opts.length<2)){err($('ctErr'),'لازم اختيارين على الأقل.');return;}
    if(!p.ans){err($('ctErr'),'الإجابة الصحيحة فاضية.');return;}
    if(p.t==='picq'){
      if(!p.img){err($('ctErr'),'نوع «صورة + سؤال» ما ينفعش يتحفظ من غير صورة. اختار مفتاح صورة من القائمة.');return;}
      if(!(window.SAVANT_IMAGES&&window.SAVANT_IMAGES[p.img])){err($('ctErr'),'الصورة «'+p.img+'» مش في مكتبة الصور. اختار واحدة من القائمة.');return;}
    }
    var ord=parseInt($('ctOrd').value,10); if(!(ord>0))ord=null;
    $('ctSave').disabled=true;
    ctImgCheck(p,function(ok){
      if(!ok){$('ctSave').disabled=false;err($('ctErr'),'الصورة مش بتفتح. اتأكد من مفتاح الصورة الأول.');return;}
      authed('/rest/v1/rpc/q_save',{method:'POST',body:{p_id:ctEdit?ctEdit.id:null,p_unit:unit,p_ord:ord,p_payload:p}}).then(function(r){
        $('ctSave').disabled=false;
        if(!r.ok){err($('ctErr'),'مش قادر أنشر. اتأكد إنك داخل بحساب المدرس.');return;}
        $('ctOk').textContent='اتنشر ✓';setTimeout(function(){$('ctOk').textContent='';},2500);
        ctReset(); ctLoad(unit);
      }).catch(function(){$('ctSave').disabled=false;err($('ctErr'),'حصلت مشكلة، جرّب تاني.');});
    });
  });

  boot();
})();
