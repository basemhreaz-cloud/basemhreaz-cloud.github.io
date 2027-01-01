/* ===== ENGLISH SAVANT · app wiring (batch 1: lang, theme, account, profile) ===== */
(function(){
  var QS = new URLSearchParams(location.search);
  var ARD = '\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669';
  function escH(t){ return String(t == null ? '' : t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;'); }

  function isEn(){ return QS.get('lang') === 'en'; }
  function $(id){ return document.getElementById(id); }
  function store(k, v){ try{ localStorage.setItem(k, v); }catch(e){} }
  function read(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } }
  function drop(k){ try{ localStorage.removeItem(k); }catch(e){} }

  function urlFor(sc, extra){
    var u = new URL('?s=' + sc + (extra || '') + (isEn() ? '&lang=en' : ''), location.href);
    return u.toString();
  }
  function go(sc, extra){ location.href = urlFor(sc, extra); }

  /* ---------- language preference ---------- */
  var storedLang = read('savant_lang');
  if(storedLang === 'en' && !isEn()){
    var u0 = new URL(location.href);
    u0.searchParams.set('lang','en');
    location.replace(u0.toString());
    return;
  }

  function paintLang(){
    var segs = document.querySelectorAll('.langseg');
    for(var i=0;i<segs.length;i++){
      var kids = segs[i].children;
      for(var j=0;j<kids.length;j++){
        if(j === 1) kids[j].className = isEn() ? 'on' : '';
        else kids[j].className = isEn() ? '' : 'on';
      }
    }
  }
  paintLang();

  document.addEventListener('click', function(e){
    var t = e.target;
    if(!t || !t.closest) return;
    var seg = t.closest('.langseg');
    if(seg){
      var sp = t.closest('span');
      if(!sp || sp.parentNode !== seg) return;
      e.preventDefault();
      var want = (seg.children[1] === sp) ? 'en' : 'ar';
      store('savant_lang', want);
      var u = new URL(location.href);
      if(want === 'en') u.searchParams.set('lang','en');
      else u.searchParams.delete('lang');
      location.href = u.toString();
      return;
    }
  }, true);

  /* ---------- theme ---------- */
  function themeNow(){
    return document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }
  function applyTheme(t, keep){
    document.documentElement.setAttribute('data-theme', t);
    if(keep) store('savant_theme', t);
    var stg = $('segTheme');
    if(stg){
      for(var i=0;i<stg.children.length;i++){
        stg.children[i].className = ((i === 1) === (t === 'dark')) ? 'on' : '';
      }
    }
    var tb = document.querySelectorAll('[data-theme-name]');
    for(var k=0;k<tb.length;k++) tb[k].textContent = t === 'dark' ? (isEn()?'Dark':'غامق') : (isEn()?'Light':'فاتح');
  }
  applyTheme(themeNow(), false);

  document.addEventListener('click', function(e){
    var t = e.target;
    if(!t || !t.closest) return;
    var sp = t.closest('#segTheme span');
    if(sp){
      e.preventDefault();
      var stg = $('segTheme');
      applyTheme(stg.children[1] === sp ? 'dark' : 'light', true);
    }
  }, true);


  /* ---------- backend (Supabase) ---------- */
  var SB_URL = 'https://podrldtgnxblqfhtvzym.supabase.co';
  var SB_KEY = 'sb_publishable_KdRGXkDQMREo2NSZL2m2MQ_5mbR1jdv';
  var SB_DOMAIN = '@students.basemhreaz-cloud.github.io';

  function sbSess(){ try{ return JSON.parse(read('savant_session') || 'null'); }catch(e){ return null; } }
  function sbSetSess(s){
    var prev=null; try{ prev=JSON.parse(localStorage.getItem('savant_session')||'null'); }catch(e){}
    if(s) store('savant_session', JSON.stringify(s)); else drop('savant_session');
    /* a different user (or a sign-out) must never read the previous user's cached answers */
    try{ if(!s || !prev || prev.user_id!==s.user_id){ _sbDrop(); _codeP=null; } }catch(e){}
  }
  function wipeLocal(){
    ['savant_user','savant_photo','savant_ans','savant_essay','savant_log','savant_ex','savant_hw','savant_hw_done',
     'savant.paid','savant.gl','savant.grade','savant.cache_uid','savant_pending','savant_pending_uid','savant.term_manual','savant.term',
     'savant_sess'].forEach(function(k){ drop(k); });   /* savant_sess: session key left by an older build, still holds a token */
    try{
      var ls = localStorage, kill = [];
      for(var i=0;i<ls.length;i++){ var k = ls.key(i); if(k && (k.indexOf('savant.unit.') === 0 || k.indexOf('savant.qc.') === 0 || k.indexOf('savant.term_manual.') === 0 || k.indexOf('savant.term.') === 0)) kill.push(k); }
      kill.forEach(function(k){ drop(k); });
    }catch(e){}
  }
  window.savantWipeLocal = wipeLocal;
  function sbSaveSession(d){
    if(!d || !d.access_token) return null;
    var prev = sbSess(), nid = (d.user && d.user.id) || '';
    /* حساب تاني على نفس الجهاز: امسح بيانات الحساب القديم قبل ما تدخل.
       الخروج بيسيب الإجابات على الجهاز، فالدخول اللي بعده مالوش «حساب سابق» يقارن بيه:
       من غير مالك محفوظ للكاش، الحساب الجديد كان بيورث إجابات وصف اللي قبله. */
    var owner = read('savant.cache_uid');
    var _stale = !!(nid && ((prev && prev.user_id && prev.user_id !== nid) ||
                             (owner ? owner !== nid : (!prev && !!read('savant_ans')))));
    if(_stale){ try{ wipeLocal(); }catch(e){} }
    var s = { access_token: d.access_token, refresh_token: d.refresh_token,
              expires_at: Date.now() + ((d.expires_in || 3600) * 1000),
              user_id: (d.user && d.user.id) || (sbSess() || {}).user_id || '' };
    sbSetSess(s);
    /* the cache now has a named owner: the next sign-in can tell whose answers these are */
    try{ if(s.user_id) store('savant.cache_uid', s.user_id); }catch(e){}
    try{ dropForeignPending(); }catch(e){}
    return s;
  }
  /* GET responses are reused for the life of the page: several parts of the app ask for the
     same profile/settings/redemptions, and each ask was a separate round trip on mobile */
  var _sbCache = {};
  /* 60 seconds of memory + sessionStorage: every screen change reloads the page, and each reload
     used to re-ask the server for the same profile, entitlement, homework, exams and notices. */
  function _sbGet(key){
    try{
      var raw = sessionStorage.getItem('sbc.' + key);
      if(!raw) return null;
      var o = JSON.parse(raw);
      if(!o || (Date.now() - o.t) > 60000) return null;
      return o.v;
    }catch(e){ return null; }
  }
  function _sbPut(key, v){
    try{ sessionStorage.setItem('sbc.' + key, JSON.stringify({ t: Date.now(), v: v })); }catch(e){}
  }
  function _sbDrop(){
    _sbCache = {};
    try{ var ks=[]; for(var i=0;i<sessionStorage.length;i++){ var k=sessionStorage.key(i); if(k && k.indexOf('sbc.')===0) ks.push(k); } ks.forEach(function(k){ sessionStorage.removeItem(k); }); }catch(e){}
  }
  function sbFetch(path, o){
    o = o || {};
    var _m = (o.method || 'GET').toUpperCase();
    if(_m !== 'GET'){
      /* a write only invalidates its own table: wiping everything made every screen change
         re-ask the server for the profile, homework, exams and notices all over again */
      var _tbl = (path.match(/\/rest\/v1\/([a-z_]+)/) || [])[1] || '';
      if(!_tbl || _tbl === 'rpc'){ _sbDrop(); }
      else {
        for(var _k in _sbCache){ if(_k.indexOf('/rest/v1/' + _tbl) > -1) delete _sbCache[_k]; }
        try{
          var _ks=[]; for(var _i=0;_i<sessionStorage.length;_i++){ var _kk=sessionStorage.key(_i); if(_kk && _kk.indexOf('sbc./rest/v1/' + _tbl) === 0) _ks.push(_kk); }
          _ks.forEach(function(k){ sessionStorage.removeItem(k); });
        }catch(e){}
      }
    }
    else {
      var _key = path.replace(/gt\.[^&)]+/g, 'gt.TS');
    var _hit = _sbCache[_key] || _sbGet(_key);
      if(_hit){ return Promise.resolve(_hit); }
    }
    var s = sbSess();
    var h = { 'apikey': SB_KEY, 'Content-Type': 'application/json' };
    if(s && s.access_token && !o.noauth) h['Authorization'] = 'Bearer ' + s.access_token;
    if(o.headers) for(var k in o.headers) h[k] = o.headers[k];
    return fetch(SB_URL + path, { method: o.method || 'GET', headers: h, body: o.body ? JSON.stringify(o.body) : undefined })
      .then(function(r){
        return r.text().then(function(t){
          var d = null; try{ d = t ? JSON.parse(t) : null; }catch(e){ d = t; }
          var out = { ok: r.ok, status: r.status, data: d };
          if(_m === 'GET' && r.ok){ _sbCache[_key] = out; _sbPut(_key, out); }
          return out;
        });
      });
  }
  /* الجلسة خلصت: امسحها من الجهاز وارجع لصفحة الدخول بدل ما تفضل الصفحة مكسورة */
  function sbSessionDead(){
    var had = !!sbSess();
    /* only the token goes: wiping the device here deleted answers that had not reached the server yet.
       The answers stay, and the different-user check in sbSaveSession still clears them for a new account. */
    try{ sbSetSess(null); }catch(e){}
    try{
      if(!/s=signin/.test(location.search)){
        location.replace('?s=signin&exp=1' + (/lang=en/.test(location.search)?'&lang=en':''));
      }
    }catch(e){}
    return had;
  }
  window.savantSessionDead = sbSessionDead;
  function sbRefresh(){
    var s = sbSess();
    if(!s || !s.refresh_token) return Promise.resolve(null);
    return fetch(SB_URL + '/auth/v1/token?grant_type=refresh_token', {
      method: 'POST', headers: { 'apikey': SB_KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify({ refresh_token: s.refresh_token })
    }).then(function(r){
      if(r && r.ok) return r.json().then(function(d){ return sbSaveSession(d); });
      /* a 429, a 500 or a bad moment on the network is not a closed account. Only the server saying the
         refresh token itself is rejected ends the session; anything else keeps the device as it is and
         the answers still in the queue get another chance on the next try. */
      if(r && (r.status === 400 || r.status === 401 || r.status === 403)){ sbSessionDead(); return null; }
      return null;
    }).catch(function(){ return null; });
  }
  function sbAuthed(path, o){
    var s = sbSess();
    var again = function(){
      return sbFetch(path, o).then(function(r){
        if(r && r.status === 401 && sbSess()){
          return sbRefresh().then(function(x){ return x ? sbFetch(path, o) : r; });
        }
        return r;
      });
    };
    if(s && s.expires_at && (s.expires_at - Date.now()) < 60000){
      return sbRefresh().then(function(x){ return x ? sbFetch(path, o) : { ok:false, status:401, data:null }; });
    }
    return again();
  }
  function sbMsg(r){
    var d = r.data || {};
    var m = d.msg || d.message || d.error_description || d.error || '';
    if(/invalid login|invalid_grant|invalid_credentials/i.test(m)) return isEn() ? 'Wrong phone or password.' : 'الرقم أو كلمة السر مش صح.';
    if(/already registered|user_already_exists/i.test(m)) return isEn() ? 'This number already has an account. Sign in instead.' : 'الرقم ده متسجل قبل كده — سجّل دخول.';
    if(/password/i.test(m) && /least|length|short/i.test(m)) return isEn() ? 'Password is too short.' : 'كلمة السر قصيرة.';
    if(/rate limit/i.test(m)) return isEn() ? 'Too many tries. Wait a minute.' : 'محاولات كتير، استنى دقيقة.';
    return m || (isEn() ? 'Something went wrong. Try again.' : 'حصلت مشكلة، جرّب تاني.');
  }
  function sbSignUp(phone, pass, name){
    return sbFetch('/auth/v1/signup', { method: 'POST', noauth: true,
      body: { email: phone + SB_DOMAIN, password: pass, data: { name: name || '', phone: phone } } })
      .then(function(r){ if(!r.ok) throw new Error(sbMsg(r)); sbSaveSession(r.data); return r.data; });
  }
  function sbSignIn(phone, pass){
    return sbFetch('/auth/v1/token?grant_type=password', { method: 'POST', noauth: true,
      body: { email: phone + SB_DOMAIN, password: pass } })
      .then(function(r){ if(!r.ok) throw new Error(sbMsg(r)); sbSaveSession(r.data); return r.data; });
  }
  /* require a session: no session -> sign-in screen (admin has its own login) */
  (function(){
    try{
      var q0 = new URLSearchParams(location.search);
      var sc0 = q0.get('s') || 'home';
      if(sc0 === 'grade'){ try{ if(localStorage.getItem('savant.gl')){ location.replace(urlFor('home')); return; } }catch(e){} }
      if(sc0 === 'onboard' || sc0 === 'codegate'){ var _nv = document.getElementById('nav'); if(_nv) _nv.style.display = 'none'; }
      if(!sbSess()){ if(sc0 !== 'signin' && sc0 !== 'admin'){ location.replace(urlFor('signin')); } return; }
      if(sc0 === 'signin' || sc0 === 'admin') return;
      syncAccount().then(function(p){
        if(p && !p.grade && sc0 !== 'onboard' && sc0 !== 'codegate' && sc0 !== 'code'){ location.replace(urlFor('onboard')); }
      });
    }catch(e){}
  })();

  function sbGetTerms(){
    var _c = _sbGet('terms');
    if(_c) return Promise.resolve(_c);
    return fetch(SB_URL + '/rest/v1/settings?select=key,value&key=eq.terms', { headers: { 'apikey': SB_KEY } })
      .then(function(r){ return r.json(); })
      .then(function(d){ var v=(d && d[0] && d[0].value) || null; if(v) _sbPut('terms', v); return v; })
      .catch(function(){ return null; });
  }
  function cacheTerms(t){
    if(!t) return;
    try{
      var old = localStorage.getItem('savant.terms') || '';
      var nw = JSON.stringify(t);
      if(old !== nw){ localStorage.setItem('savant.terms', nw); return true; }
    }catch(e){}
    return false;
  }
  /* الترم التاني بيبدأ من يوم آخر امتحانات الترم الأول نفسه (قرار مستر باسم) — يعني term2_start = آخر يوم امتحانات، والقلب بيحصل من أول اليوم ده */
  function autoTermNow(){
    var t = null;
    try{ t = JSON.parse(localStorage.getItem('savant.terms') || 'null'); }catch(e){}
    if(!t || !t.term2_start) return null;
    var d = new Date(t.term2_start + 'T00:00:00');
    if(isNaN(d.getTime())) return null;
    return (Date.now() >= d.getTime()) ? 2 : 1;
  }
  function paintTermSeg(){
    var segT = $('segTerm'); if(!segT || !window.savantGrade) return;
    var g = window.savantGrade.get(), man = termManual(g);
    var mode = (man && (man.t === 1 || man.t === 2)) ? man.t : 0;
    [].forEach.call(segT.querySelectorAll('span[data-t]'), function(sp){
      sp.classList.toggle('on', (+sp.getAttribute('data-t')) === mode);
    });
    var _sd = $('term-sd'), cur = window.savantGrade.term.get(g);
    if(_sd) _sd.textContent = (cur === 2) ? 'الترم الثاني' : 'الترم الأول';
  }
  /* the manual term pick belongs to the grade: picking term 2 in p1 must not follow the
     student into p2, and visiting another grade must not wipe the choice they made */
  function termManual(g){
    var _g = g || (window.savantGrade ? window.savantGrade.get() : '');
    try{
      var v = localStorage.getItem('savant.term_manual.' + _g);
      if(v === '1' || v === '2') return { g: _g, t: +v };
      var old = JSON.parse(localStorage.getItem('savant.term_manual') || 'null');
      if(old && old.g === _g && (old.t === 1 || old.t === 2)){
        localStorage.setItem('savant.term_manual.' + _g, String(old.t));
        localStorage.removeItem('savant.term_manual');
        return { g: _g, t: old.t };
      }
    }catch(e){}
    return null;
  }
  function setTermManual(g, t){
    try{
      if(t === 1 || t === 2) localStorage.setItem('savant.term_manual.' + g, String(t));
      else localStorage.removeItem('savant.term_manual.' + g);
    }catch(e){}
  }
  /* the term the account carries (profiles.term): used when the device has no manual pick */
  var _srvTerm = null;
  function applyTermFromSettings(t){
    if(!window.savantGrade) return;
    var auto = autoTermNow(); if(auto === null) return;
    try{
      var g = window.savantGrade.get(), man = termManual(g);
      /* اختيار الطالب اليدوي بيفضل زي ما هو ومبيتغيرش لوحده لما التاريخ يقلب */
      if(man && (man.t === 1 || man.t === 2)){ window.savantGrade.term.set(man.t); return; }
      var _avT = (window.savantGrade.terms ? window.savantGrade.terms(g) : []);
      if(_srvTerm && (!_avT.length || _avT.indexOf(_srvTerm) > -1)){ window.savantGrade.term.set(_srvTerm); return; }
      window.savantGrade.term.set(auto);
    }catch(e){}
  }
  function syncAccount(){
    if(!sbSess()) return Promise.resolve(null);
    return sbProfile().then(function(p){
      if(p && p.grade && window.savantGrade){
        var curG = window.savantGrade.get(), curT = window.savantGrade.term.get();
        var changed = (curG !== p.grade) || (p.term && curT !== p.term);
        window.savantGrade.set(p.grade);
        /* الترم على السيرفر واحد لكل الصفوف، فمينفعش يتحمّل على الصف الحالي:
           لو الطالب اختار الترم التاني في أولى ابتدائي، الخادم بيرجّع 2 وهو في تانية.
           الاختيار بقى محفوظ للصف نفسه على الجهاز، والسيرفر بيتستخدم في الأونبوردنق بس. */
        if(!termManual(p.grade)){
          /* the account carries the term the student picked at signup: a new device must show it,
             not fall back to the automatic term */
          var _srvT = (p.term === 1 || p.term === 2) ? p.term : null;
          _srvTerm = _srvT;
          var _avT = (window.savantGrade.terms ? window.savantGrade.terms(p.grade) : []);
          if(_srvT && (!_avT.length || _avT.indexOf(_srvT) > -1)){ window.savantGrade.term.set(_srvT); }
          else { var _aT2 = autoTermNow(); if(_aT2) window.savantGrade.term.set(_aT2); }
        }
        /* a grade whose content lives in one term only: force that term */
        var avT = (window.savantGrade.terms ? window.savantGrade.terms(p.grade) : []);
        if(avT.length === 1 && window.savantGrade.term.get() !== avT[0]){
          window.savantGrade.term.set(avT[0]);
        }
        try{ localStorage.setItem('savant.gl','1'); }catch(e){}
        if(changed){
          try{
            var k = 'savant.sync', last = +(sessionStorage.getItem(k) || 0);
            if(Date.now() - last > 5000){ sessionStorage.setItem(k, String(Date.now())); location.replace(location.href); }
          }catch(e){}
        }
        if(p.role === 'teacher' || window.SAVANT_OWNER){ try{ localStorage.setItem('savant.paid','1'); }catch(e){} }
        else { sbHasCode().then(function(paid){ try{ localStorage.setItem('savant.paid', paid ? '1' : '0'); }catch(e){} }); }
      }
      return sbMergeAnswers().then(function(added){
        if(added){
          /* الشاشة بترسم قبل ما إجابات السيرفر توصل، فالطالب اللي بيدخل من جهاز جديد (أو بعد
             تسجيل الدخول) كان بيشوف صفر لحد ما يعمل ريفريش بنفسه: بنرسم تاني بعد الدمج */
          try{
            if(window.savantUnitsRender) window.savantUnitsRender();
            else if(window.paintProgress) window.paintProgress();
            if(window.paintUnitMeta) window.paintUnitMeta();
            if(window.savantPaintBars) window.savantPaintBars();
          }catch(e){}
          try{
            /* الأرقام اللي فوق بتترسم قبل الدمج، فشاشة «تقدمي» بتحتاج رسمة كاملة بعد ما السجل يوصل:
               ريفريش واحد في الجلسة، مرة للإجابات ومرة لسجل النشاط */
            var _needReload = !sessionStorage.getItem('savant.syncAns');
            if(!_needReload && !sessionStorage.getItem('savant.syncLog')){
              var _sp=new URLSearchParams(location.search);
              if((_sp.get('s')||'')==='progress'){ sessionStorage.setItem('savant.syncLog','1'); location.replace(location.href); return p; }
            }
            if(_needReload){ sessionStorage.setItem('savant.syncAns','1'); location.replace(location.href); }
          }catch(e){}
        }
        return p;
      });
    });
  }

  /* الإجابات محفوظة على السيرفر كمان؛ من غير السحب ده الطالب اللي بيدخل من جهاز تاني بيشوف صفر تقدم */
  function sbMergeAnswers(){
    var s = sbSess(); if(!s || !s.user_id) return Promise.resolve(0);
    return sbAuthed('/rest/v1/answers?select=unit,qkey,ok,updated_at&user_id=eq.' + s.user_id + '&limit=5000', {}).then(function(r){
      if(!r || !r.ok || !r.data || !r.data.length) return 0;
      var store = {}; try{ store = JSON.parse(localStorage.getItem('savant_ans') || '{}') || {}; }catch(e){ store = {}; }
      var added = 0, days = {};
      r.data.forEach(function(row){
        var u = row.unit, k = row.qkey; if(!u || !k) return;
        if(!store[u]) store[u] = {};
        if(!(k in store[u])){ store[u][k] = row.ok ? 1 : 0; added++; }
        /* يوم النشاط: السجل المحلي بيتمسح مع الخروج، فمن غير ده الطالب اللي بيرجع من جهاز تاني
           بيقرا «آخر مرة اشتغلت: لسه ما بدأتش» رغم إن إجاباته راجعة */
        if(row.updated_at){
          var d = new Date(row.updated_at);
          if(!isNaN(d.getTime())) days[d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2)] = 1;
        }
      });
      if(added){ try{ localStorage.setItem('savant_ans', JSON.stringify(store)); }catch(e){} }
      if(Object.keys(days).length){
        try{
          var lg = JSON.parse(localStorage.getItem('savant_log') || '[]') || [];
          var have = {}; lg.forEach(function(x){ have[x] = 1; });
          Object.keys(days).forEach(function(k2){ if(!have[k2]) lg.push(k2); });
          lg.sort(); if(lg.length > 400) lg = lg.slice(-400);
          localStorage.setItem('savant_log', JSON.stringify(lg));
        }catch(e){}
      }
      return added;
    }).catch(function(){ return 0; });
  }
  window.savantMergeAnswers = sbMergeAnswers;
  function sbSignInEmail(email, pass){
    return sbFetch('/auth/v1/token?grant_type=password', { method: 'POST', noauth: true,
      body: { email: email, password: pass } })
      .then(function(r){ if(!r.ok) throw new Error(sbMsg(r)); sbSaveSession(r.data); return r.data; });
  }
  /* the owner runs the platform: ask the database once per page and remember the answer */
  window.SAVANT_OWNER=false;
  function sbOwner(){ return sbFetch('/rest/v1/rpc/is_owner',{method:'POST',body:{}})
    .then(function(r){ window.SAVANT_OWNER=!!(r&&r.ok&&r.data===true); return window.SAVANT_OWNER; })
    .catch(function(){ return false; }); }
  if(sbSess()) sbOwner();
  function sbProfile(){
    var s0 = sbSess(); if(!s0 || !s0.user_id) return Promise.resolve(null);
    return sbAuthed('/rest/v1/profiles?id=eq.' + s0.user_id + '&select=name,phone,photo,role,grade,term,onboarded', {}).then(function(r){
      return (r.ok && r.data && r.data[0]) || null;
    }).catch(function(){ return null; });
  }
  function sbPatchProfile(patch){
    var s = sbSess(); if(!s) return Promise.resolve(null);
    return sbAuthed('/rest/v1/profiles?id=eq.' + s.user_id, { method: 'PATCH',
      headers: { 'Prefer': 'return=representation' }, body: patch }).catch(function(){ return null; });
  }
  function sbSaveAnswerP(u, k, ok){
    var s = sbSess(); if(!s) return Promise.reject(new Error('no-session'));
    return sbAuthed('/rest/v1/answers', { method: 'POST',
      headers: { 'Prefer': 'resolution=merge-duplicates' },
      body: { user_id: s.user_id, unit: u, qkey: k, ok: !!ok } });
  }
  /* an answer given while the connection was down used to be lost: the upload was one fire-and-forget
     call. Every answer now waits in a queue in localStorage and leaves it only when the server has
     taken it. The POST upserts on (user_id, unit, qkey), so a resend can never count twice. */
  var PENDING_KEY = 'savant_pending';
  var PENDING_UID = 'savant_pending_uid';
  function readPending(){ try{ return JSON.parse(localStorage.getItem(PENDING_KEY) || '[]') || []; }catch(e){ return []; } }
  function writePending(a){ try{ localStorage.setItem(PENDING_KEY, JSON.stringify(a.slice(-800))); }catch(e){} }
  function queueAnswer(u, k, ok){
    var a = readPending(), key = u + '|' + k;
    /* the queue holds answers that belong to one student: name the owner so a second student
       signing in on the same phone cannot upload them under their own name */
    try{ var s0 = sbSess(); if(s0 && s0.user_id) localStorage.setItem(PENDING_UID, s0.user_id); }catch(e){}
    if(!a.some(function(x){ return x.u + '|' + x.k === key; })){ a.push({ u: u, k: k, ok: ok ? 1 : 0 }); writePending(a); }
  }
  function dropForeignPending(){
    var a = readPending(); if(!a.length) return false;
    var s0 = sbSess(), owner = null;
    try{ owner = localStorage.getItem(PENDING_UID); }catch(e){}
    if(s0 && s0.user_id && owner && owner !== s0.user_id){
      try{ localStorage.removeItem(PENDING_KEY); localStorage.removeItem(PENDING_UID); }catch(e){}
      return true;
    }
    return false;
  }
  var _flushing = false;
  function flushAnswers(){
    if(_flushing) return Promise.resolve();
    if(dropForeignPending()) return Promise.resolve();
    var a = readPending(); if(!a.length || !sbSess()) return Promise.resolve();
    _flushing = true;
    return a.reduce(function(pr, it){
      return pr.then(function(){
        return sbSaveAnswerP(it.u, it.k, !!it.ok).then(function(r){
          /* only a confirmed save leaves the queue: a 400/500 used to count as success and the
             answer was dropped for good */
          if(!r || !r.ok) throw new Error('not-saved');
          writePending(readPending().filter(function(x){ return !(x.u === it.u && x.k === it.k); }));
        }).catch(function(){ /* stays queued for the next try */ });
      });
    }, Promise.resolve()).then(function(){ _flushing = false; }, function(){ _flushing = false; });
  }
  window.savantFlushAnswers = flushAnswers;
  window.addEventListener('online', function(){ try{ flushAnswers(); }catch(e){} });
  setInterval(function(){ try{ if(navigator.onLine !== false) flushAnswers(); }catch(e){} }, 30000);
  function sbSaveAnswer(u, k, ok){
    queueAnswer(u, k, ok);
    sbSaveAnswerP(u, k, ok).then(function(r){
      if(!r || !r.ok) return;   /* rejected: stays queued, the flusher retries */
      writePending(readPending().filter(function(x){ return !(x.u === u && x.k === k); }));
    }).catch(function(){ /* keep it queued */ });
  }
  function sbRedeem(code){
    return sbAuthed('/rest/v1/rpc/redeem_code', { method: 'POST', body: { p_code: code } });
  }
  /* the code screen in index.html asks the server through this, never on its own */
  window.savantRedeemCode = function(code){ return sbRedeem(code); };
  function refreshEntitlement(){
    var s = sbSess(); if(!s) return Promise.resolve(false);
    return sbAuthed('/rest/v1/redemptions?select=code,expires_at,redeemed_at&user_id=eq.' + s.user_id + '&or=(expires_at.is.null,expires_at.gt.' + encodeURIComponent(new Date().toISOString()) + ')&order=redeemed_at.desc&limit=1').then(function(r){
      if(!r || !r.ok) return false;
      var row = (r.data && r.data[0]) || null;
      var u = getUser() || {};
      if(row){
        try{ localStorage.setItem('savant.paid','1'); }catch(e){}
        if(window.savantClearUnitCache) window.savantClearUnitCache();
        if(row.code) u.code = row.code;
      }else{
        try{ localStorage.removeItem('savant.paid'); }catch(e){}
        if(u.code){ delete u.code; }
      }
      setUser(u);
      paintUser();
      return !!row;
    }).catch(function(){ return false; });
  }
  window.savantRefreshEntitlement = refreshEntitlement;
  function sbPullProfile(){
    if(!sbSess()) return;
    sbProfile().then(function(p){
      if(!p) return;
      var u = getUser() || {};
      if(p.name) u.name = p.name;
      if(p.phone) u.phone = p.phone;
      setUser(u);
      if(p.photo) store('savant_photo', p.photo);
      paintUser();
    });
  }

  /* ---------- free tier: paid state + code sheet ---------- */
  var _codeP = null;
  function sbHasCode(){
    if(_codeP) return _codeP;
    var cached = _sbGet('hasCode');
    if(cached !== null && typeof cached === 'boolean') return (_codeP = Promise.resolve(cached));
    return (_codeP = sbHasCodeNow().then(function(v){ _sbPut('hasCode', !!v); return v; }));
  }
  function sbHasCodeNow(){
    var s = sbSess(); if(!s) return Promise.resolve(false);
    /* the server decides access: teacher, live 3-day trial, or a live code. One call, one answer. */
    return sbAuthed('/rest/v1/rpc/my_entitlement', { method: 'POST', body: {} }).then(function(r){
      if(!r || !r.ok || !r.data) return false;
      var e = Array.isArray(r.data) ? r.data[0] : r.data;
      if(!e || typeof e !== 'object') return false;
      try{ localStorage.setItem('savant.ent', JSON.stringify(e)); }catch(_){}
      try{ localStorage.setItem('savant.paid', e.full ? '1' : '0'); }catch(_){}
      return !!e.full;
    }).catch(function(){ return false; });
  }
  window.savantPaid = function(){ try{ return localStorage.getItem('savant.paid') === '1'; }catch(e){ return false; } };
  /* this file loads after index.html and its definition is the one that wins, so the exam exemption
     has to live here: an exam the teacher made is scored on the server and always reaches its result */
  window.savantFreeLocked = function(u, i){
    if(window.savantPaid()) return false;
    try{
      /* ex= in the URL only: an abandoned exam in storage used to keep the code gate off for ever */
      if(new URLSearchParams(location.search).get('ex')) return false;
    }catch(e){}
    return (i >= 4);
  };
  window.savantCodeSheet = function(){
    var en = isEn();
    var d = openSheet(
      '<div class="shhead"><b>' + (en ? 'Enter your code' : 'ادخل الكود') + '</b><button class="sh-x" type="button" aria-label="close">&times;</button></div>' +
      '<p class="shtx">' + (en ? 'The code opens every question in your grade.' : 'الكود بيفتح كل أسئلة صفّك.') + '</p>' +
      '<input id="cd-in" type="text" dir="ltr" autocomplete="off" placeholder="LUU1871234" style="width:100%;padding:14px 16px;border-radius:16px;border:1px solid rgba(75,42,140,.18);background:rgba(255,255,255,.9);font-family:inherit;font-size:16px;letter-spacing:1px;text-align:center">' +
      '<button class="btn" id="cd-go" type="button" style="width:100%;margin-top:10px;padding:14px;border-radius:16px;border:0;background:linear-gradient(180deg,#5A34A6,#4B2A8C);color:#FFF3E8;font-weight:700;font-size:15px;font-family:inherit">' + (en ? 'Unlock' : 'افتح') + '</button>' +
      '<div class="err" id="cd-err" style="color:#B4472B;font-size:13px;margin-top:8px;min-height:18px"></div>'
    );
    var inp = d.querySelector('#cd-in'), btn = d.querySelector('#cd-go'), er = d.querySelector('#cd-err');
    btn.addEventListener('click', function(){
      var code = String((inp && inp.value) || '').replace(/[^0-9A-Za-z]/g, '').toUpperCase();
      if(code.length < 6){ if(er) er.textContent = en ? 'Write the full code.' : 'اكتب الكود كامل.'; return; }
      btn.disabled = true;
      sbRedeem(code).then(function(r){
        btn.disabled = false;
        if(!r || !r.ok || !r.data){
          var msg = '';
          try{ msg = JSON.stringify((r && r.data) || ''); }catch(_){}
          if(/too many/i.test(msg)){ if(er) er.textContent = en ? 'Too many tries. Wait a minute.' : 'جرّبت كتير. استنى دقيقة وجرب تاني.'; return; }
          if(/expired/i.test(msg)){ if(er) er.textContent = en ? 'This code has expired. Message Mr Basem.' : 'الكود ده انتهت مدته، كلّم مستر باسم.'; return; }
          if(/not signed in/i.test(msg)){ if(er) er.textContent = en ? 'Sign in first.' : 'سجّل دخول الأول.'; return; }
          if(er) er.textContent = en ? 'This code is not valid or already used.' : 'الكود مش صح أو مستخدم قبل كده.'; return;
        }
        try{ localStorage.setItem('savant.paid','1'); }catch(_){}
        try{ var u0 = getUser() || {}; u0.code = code; setUser(u0); }catch(_){}
        closeSheet();
        toast(en ? 'Unlocked' : 'اتفتح، يلا كمّل');
        setTimeout(function(){ location.reload(); }, 700);
      }).catch(function(){ btn.disabled = false; if(er) er.textContent = en ? 'Something went wrong.' : 'حصلت مشكلة، جرّب تاني.'; });
    });
  };

  /* ---------- onboarding: grade + term ---------- */
  var obGo = $('ob-go');
  if(obGo){
    var OB_OFF = 'padding:13px 10px;border-radius:16px;border:1px solid rgba(75,42,140,.18);background:rgba(255,255,255,.8);color:#4B2A8C;font-weight:700;font-size:14px;font-family:inherit';
    var OB_ON  = 'padding:13px 10px;border-radius:16px;border:2px solid #4B2A8C;background:#4B2A8C;color:#FFF3E8;font-weight:800;font-size:14px;font-family:inherit;box-shadow:0 10px 20px -14px rgba(26,18,69,.85)';
    var g0 = null, t0 = null;
    var obPaint = function(){
      [].forEach.call(document.querySelectorAll('#ob-grade button'), function(b){ b.setAttribute('style', b.getAttribute('data-g') === g0 ? OB_ON : OB_OFF); });
      var av = (g0 && window.savantGrade && window.savantGrade.terms) ? window.savantGrade.terms(g0) : [1,2];
      if(av.length === 1){ t0 = av[0]; }
      else if(t0 && av.indexOf(t0) < 0){ t0 = null; }
      [].forEach.call(document.querySelectorAll('#ob-term button'), function(b){
        var t = parseInt(b.getAttribute('data-t'), 10);
        var on = av.indexOf(t) > -1;
        b.disabled = !on;
        b.setAttribute('style', (t === t0 ? OB_ON : OB_OFF) + (on ? '' : ';opacity:.38;pointer-events:none'));
      });
      /* a button that looks live and does nothing reads as a broken app: it stays visibly off
         until there is both a grade and a term to save */
      if(obGo){
        var ready = !!(g0 && t0);
        obGo.disabled = !ready;
        obGo.style.opacity = ready ? '' : '.45';
        obGo.style.cursor = ready ? 'pointer' : 'not-allowed';
      }
    };
    /* D12: the picker opens with the student's own grade and term already selected.
       Before this the screen showed eleven identical buttons and no way to tell what was chosen. */
    try{
      if(window.savantGrade){
        g0 = window.savantGrade.get();
        var _av0 = window.savantGrade.terms ? window.savantGrade.terms(g0) : [];
        var _t0 = window.savantGrade.term.get();
        t0 = (_av0.indexOf(_t0) > -1) ? _t0 : (_av0[0] || null);
      }
    }catch(e){}
    /* picking a grade used to clear the term and leave «يلا نبدأ» looking ready while it did nothing.
       the new grade's own first term is chosen for the student, so the button always has a term. */
    [].forEach.call(document.querySelectorAll('#ob-grade button'), function(b){ b.addEventListener('click', function(){
      g0 = b.getAttribute('data-g');
      var _av = (window.savantGrade && window.savantGrade.terms) ? window.savantGrade.terms(g0) : [1,2];
      t0 = _av.length ? _av[0] : null;
      obPaint();
    }); });
    [].forEach.call(document.querySelectorAll('#ob-term button'), function(b){ b.addEventListener('click', function(){ t0 = parseInt(b.getAttribute('data-t'), 10); obPaint(); }); });
    obGo.addEventListener('click', function(){
      var e = $('ob-err'); if(e) e.textContent = '';
      if(!g0){ if(e) e.textContent = isEn() ? 'Pick your grade first.' : 'اختار صفك الأول.'; return; }
      if(!t0){ if(e) e.textContent = isEn() ? 'Pick the term.' : 'اختار الترم.'; return; }
      obGo.disabled = true;
      sbPatchProfile({ grade: g0, term: t0, onboarded: true }).then(function(){
        obGo.disabled = false;
        if(window.savantGrade){ window.savantGrade.set(g0); window.savantGrade.term.set(t0); }
        /* the term picked here used to live only in the PATCH: the next profile sync set the
           automatic term back to 1 and the choice vanished. Keep it for this grade on the device
           as well, so «الترم التاني» survives the reload that follows onboarding. */
        setTermManual(g0, t0);
        go('home');
      }).catch(function(){ obGo.disabled = false; if(e) e.textContent = isEn() ? 'Something went wrong.' : 'حصلت مشكلة، جرّب تاني.'; });
    });
    obPaint();
  }
  sbGetTerms().then(function(t){
    if(!t) return;
    var had = false; try{ had = !!localStorage.getItem('savant.terms'); }catch(e){}
    applyTermFromSettings(t);
    var changed = cacheTerms(t);
    /* a real change of the term dates while a returning student is in the app: repaint once,
       guarded so it can never loop. A first visit has nothing painted from the old dates,
       so it never reloads (that reload used to download the whole app a second time). */
    if(changed && had){
      try{
        var k = 'savant.terms.reload', last = +(sessionStorage.getItem(k) || 0);
        var scr = (new URLSearchParams(location.search).get('s') || 'home');
        if(Date.now() - last > 60000 && /^(home|unit|q|run|practice|path|progress|result|grade|video)$/.test(scr)){
          sessionStorage.setItem(k, String(Date.now()));
          location.replace(location.href);
          return;
        }
      }catch(e){}
    }
    try{ if(window.paintTermSeg) window.paintTermSeg(); }catch(e){}
  });

  /* ---------- teacher admin: moved to /admin/ (the duplicate panel here was removed) ---------- */
  var admRow = $('row-admin');
  if(admRow){
    admRow.addEventListener('click', function(e){ e.preventDefault(); location.href = '/admin/'; });
    if(sbSess()) Promise.all([sbProfile(),sbOwner()]).then(function(a){ var p=a[0]; if(p && (p.role === 'teacher' || a[1])) admRow.style.display = ''; });
  }
  if((new URLSearchParams(location.search).get('s') || '') === 'admin'){ location.replace('/admin/'); }

  /* ---------- account ---------- */
  function getUser(){
    try{ return JSON.parse(read('savant_user') || 'null'); }catch(e){ return null; }
  }
  function setUser(u){ store('savant_user', JSON.stringify(u)); }
  function b64(s){ try{ return btoa(unescape(encodeURIComponent(s))); }catch(e){ return s; } }
  function arNum(n){
    return String(n).replace(/[0-9]/g, function(d){ return ARD[+d]; });
  }
  function digits(s){ return String(s || '').replace(/[^0-9\u0660-\u0669]/g, '').replace(/[\u0660-\u0669]/g, function(d){ return String(ARD.indexOf(d)); }); }

  function paintUser(){
    var u = getUser() || {};
    var nm = (u.name || '').trim();
    var ph = (u.phone || '').trim();
    var code = (u.code || '').trim();
    var photo = read('savant_photo') || '';

    var h = document.querySelector('#home .h');
    if(h) h.textContent = nm ? ((isEn() ? 'Hi ' : 'أهلاً ') + nm) : (isEn() ? 'Welcome' : 'أهلاً بك');
    var av = document.querySelector('#home .av');
    if(av){
      if(photo){ av.textContent=''; av.style.backgroundImage='url(' + photo + ')'; av.style.backgroundSize='cover'; av.style.backgroundPosition='center'; }
      else { av.style.backgroundImage=''; av.textContent = nm ? nm.charAt(0) : '؟'; }
    }

    var pv = $('pf-av');
    if(pv){
      if(photo){ pv.textContent=''; pv.style.backgroundImage='url(' + photo + ')'; pv.style.backgroundSize='cover'; pv.style.backgroundPosition='center'; }
      else { pv.style.backgroundImage=''; pv.textContent = nm ? nm.charAt(0) : '؟'; }
    }
    var pn = $('pf-nm'); if(pn) pn.textContent = nm || (isEn() ? 'Your name' : 'اسمك');
    var pc = $('pf-code'); if(pc) pc.textContent = code ? ((isEn() ? 'Student code ' : 'كود الطالب ') + code) : (isEn() ? 'No code yet' : 'مفيش كود لسه');
    var pp = $('pf-phone');
    if(pp){ pp.textContent = ph ? ph : (isEn() ? 'No phone yet' : 'مفيش رقم لسه'); pp.setAttribute('dir','ltr'); }
    var rt = $('row-term'), segT = $('segTerm');
    if(rt && segT && window.savantGrade){
      var _g = window.savantGrade.get();
      var _av = window.savantGrade.terms ? window.savantGrade.terms(_g) : [];
      var _show = _av.length > 1;
      rt.style.display = _show ? '' : 'none';
      if(_show){ paintTermSeg(); }
    }
    var sbn = $('subcard-name');
    if(sbn) sbn.textContent = code ? (isEn() ? 'Code active' : 'الكود شغال') : (isEn() ? 'No code yet' : 'مفيش كود لسه');
  }
  paintUser();
  sbPullProfile();
  refreshEntitlement();

  /* ---------- sheet ---------- */
  var sheetEl = null;
  function closeSheet(){
    if(sheetEl && sheetEl.parentNode) sheetEl.parentNode.removeChild(sheetEl);
    sheetEl = null;
    document.body.style.overflow = '';
  }
  function openSheet(inner){
    closeSheet();
    var d = document.createElement('div');
    d.className = 'sh';
    d.innerHTML = '<div class="shcard">' + inner + '</div>';
    d.addEventListener('click', function(e){
      if(e.target === d || (e.target.closest && e.target.closest('.sh-x'))) closeSheet();
    });
    document.body.appendChild(d);
    sheetEl = d;
    return d;
  }

  /* ---------- sign in ---------- */
  function err(id, msg){
    var el = $(id);
    if(!el) return;
    el.textContent = msg || '';
    el.style.display = msg ? 'block' : 'none';
  }
  /* وصلت هنا لأن الجلسة خلصت */
  (function(){
    if(!/[?&]ph=1/.test(location.search)) return;
    var en = isEn();
    var el = document.getElementById('si-err');
    var ph0 = ''; try{ ph0 = localStorage.getItem('savant_phone_changed') || ''; }catch(e){}
    if(el){ el.textContent = en ? 'Phone changed. Sign in with your new number.' : ('الرقم اتغير. ادخل بالرقم الجديد' + (ph0 ? ' (' + ph0 + ')' : '') + '.'); el.style.display = 'block'; el.style.color = '#4B2A8C'; }
  })();
  (function(){
    if(!/[?&]exp=1/.test(location.search)) return;
    var en = isEn();
    var el = document.getElementById('si-err');
    if(el){ el.textContent = en ? 'Your session ended. Sign in again.' : 'الجلسة خلصت، ادخل تاني.'; el.style.display = 'block'; el.style.color = '#4B2A8C'; }
  })();

  var siGo = $('si-go');
  if(siGo){
    siGo.addEventListener('click', function(){
      var ph = digits(($('si-phone') || {}).value);
      var pw = ($('si-pass') || {}).value || '';
      var cd = '';
      var en = isEn();
      if(ph.length < 10){ err('si-err', en ? 'Enter your 11-digit phone number.' : 'اكتب رقم الموبايل ١١ رقم.'); return; }
      if(pw.length < 6){ err('si-err', en ? 'Enter your password (6 characters or more).' : 'اكتب كلمة السر (٦ حروف على الأقل).'); return; }
      err('si-err', '');
      siGo.disabled = true;
      sbSignIn(ph, pw).then(function(){
        var step = (cd.length === 6) ? sbRedeem(cd) : Promise.resolve(null);
        return step.then(function(r){
          if(r && !r.ok) throw new Error(en ? 'The code is not valid or used.' : 'الكود مش صح أو مستخدم.');
          return sbProfile();
        }).then(function(p){
          var u = getUser() || {};
          u.phone = ph;
          if(p && p.name) u.name = p.name;
          if(p && p.photo) store('savant_photo', p.photo);
          setUser(u);
          paintUser();
          go('home');
        });
      }).catch(function(e){
        err('si-err', e.message || (en ? 'Sign in failed.' : 'الدخول مش مظبوط.'));
      }).then(function(){ siGo.disabled = false; });
    });
  }

  var suGo = $('su-go');
  if(suGo){
    suGo.addEventListener('click', function(){
      var ph = digits(($('su-phone') || {}).value);
      var nm = (($('su-name') || {}).value || '').trim();
      var pw = ($('su-pass') || {}).value || '';
      var en = isEn();
      if(ph.length < 10){ err('su-err', en ? 'Phone number must be 11 digits.' : 'رقم الموبايل لازم ١١ رقم.'); return; }
      if(!nm){ err('su-err', en ? 'Write the name you want to show.' : 'اكتب الاسم اللي تحب يظهر.'); return; }
      if(pw.length < 8){ err('su-err', en ? 'Password must be 8 characters or more.' : 'كلمة السر ٨ حروف على الأقل.'); return; }

      err('su-err', '');
      suGo.disabled = true;
      sbSignUp(ph, pw, nm).then(function(){
        return sbPatchProfile({ name: nm, phone: ph });
      }).then(function(){
        setUser({ name: nm, phone: ph });
        paintUser();
        /* the code comes before the grade: a student who already has one must be asked
           for it, otherwise a paid code sits unused while the account stays free.
           "تخطي" on that screen sends them to the grade picker. */
        go('codegate');
      }).catch(function(e){
        err('su-err', e.message || (en ? 'Could not create the account.' : 'معرفناش نعمل الحساب.'));
      }).then(function(){ suGo.disabled = false; });
    });
  }

  /* ---------- code gate (first run after signup) ---------- */
  var cgOk = $('cg-ok');
  if(cgOk){
    var cgErr = function(m){ var e = $('cg-err'); if(e) e.textContent = m || ''; };
    var cgEnter = function(){
      var el = $('cg-code');
      var code = String((el && el.value) || '').replace(/[^0-9A-Za-z]/g, '').toUpperCase();
      var en = isEn();
      if(code.length < 6){ cgErr(en ? 'Write the full code.' : 'اكتب الكود كامل.'); return; }
      cgOk.disabled = true;
      sbRedeem(code).then(function(r){
        cgOk.disabled = false;
        /* a code only counts when the server hands back a real expiry: a null body means
           the redemption did not happen, so never show the student a paid account */
        var exp = (r && r.ok && (typeof r.data === 'string' || typeof r.data === 'number')) ? r.data : null;
        if(!exp){
          var msg = (r && r.data && (r.data.message || r.data.hint || r.data.details)) || '';
          if(/not issued/i.test(msg)) cgErr(en ? 'This code has not been activated by the teacher yet.' : 'الكود ده لسه متفعّلش من المدرس.');
          else cgErr(en ? 'This code is not valid or already used.' : 'الكود مش صح أو مستخدم قبل كده.');
          return;
        }
        cgErr('');
        try{ localStorage.setItem('savant.paid','1'); }catch(_){}
        try{ var u0 = getUser() || {}; u0.code = code; setUser(u0); }catch(_){}
        var _g = null; try{ _g = localStorage.getItem('savant.grade'); }catch(_){}
        if(window.savantClearUnitCache){ try{ window.savantClearUnitCache(); }catch(_){} }
        if(window.refreshEntitlement){ try{ window.refreshEntitlement(); }catch(_){} }
        var _route = function(onb){ go(onb ? 'home' : 'onboard'); };
        if(_g){ _route(true); }
        else {
          try{
            var _s2 = sbSess();
            if(_s2 && _s2.user_id){
              sbAuthed('/rest/v1/profiles?id=eq.' + _s2.user_id + '&select=onboarded,grade').then(function(pr){
                var row = (pr && pr.ok && pr.data && pr.data[0]) || null;
                _route(!!(row && (row.onboarded || row.grade)));
              }).catch(function(){ _route(false); });
            } else { _route(false); }
          }catch(_){ _route(false); }
        }
      }).catch(function(){ cgOk.disabled = false; cgErr(en ? 'Something went wrong.' : 'حصلت مشكلة، جرّب تاني.'); });
    };
    cgOk.addEventListener('click', cgEnter);
    var cgCode = $('cg-code');
    if(cgCode) cgCode.addEventListener('keydown', function(e){ if(e.key === 'Enter'){ e.preventDefault(); cgEnter(); } });
    var cgSkip = $('cg-skip');
    if(cgSkip) cgSkip.addEventListener('click', function(){ go('onboard'); });
    var cgBack = $('cg-back');
    if(cgBack) cgBack.addEventListener('click', function(){ go('home'); });
  }

  /* doors */
  var doors = document.querySelectorAll('.door');
  for(var di=0; di<doors.length; di++) doors[di].style.cursor = 'pointer';
  document.addEventListener('click', function(e){
    var t = e.target;
    if(!t || !t.closest) return;
    var d = t.closest('.door');
    if(!d) return;
    e.preventDefault();
    var k = d.getAttribute('data-door');
    for(var i=0;i<doors.length;i++) doors[i].className = 'door' + (doors[i] === d ? ' on' : '');
    var l = $('door-login'), s = $('door-signup');
    if(l) l.style.display = (k === 'login') ? '' : 'none';
    if(s) s.style.display = (k === 'signup') ? '' : 'none';
  });

  /* ---------- profile edit ---------- */
  var pendingPhoto = null;

  function editSheet(){
    var u = getUser() || {};
    var photo = read('savant_photo') || '';
    var en = isEn();
    var d = openSheet(
      '<div class="shhead"><b>' + (en ? 'Edit your data' : 'عدّل بياناتك') + '</b><button class="sh-x" type="button" aria-label="' + (en?'Close':'إغلاق') + '">&times;</button></div>' +
      '<div class="shbody">' +
        '<div class="shava"><span class="shimg" id="shimg"' + (photo ? ' style="background-image:url(' + photo + ')"' : '') + '>' + (photo ? '' : (u.name ? u.name.charAt(0) : '؟')) + '</span>' +
          '<label class="shpick">' + (en ? 'Photo from gallery or camera' : 'صورة من المعرض أو الكاميرا') +
            '<input id="shfile" type="file" accept="image/*" style="display:none"></label>' +
        '</div>' +
        '<div class="frow2"><span class="flab">' + (en ? 'Name' : 'الاسم') + '</span><input class="fval" id="sh-name" type="text" value="' + (u.name || '').replace(/"/g,'&quot;') + '" placeholder="' + (en?'Your name':'اسمك') + '"></div>' +
        '<div class="frow2"><span class="flab">' + (en ? 'Phone' : 'رقم التليفون') + '</span><input class="fval num" id="sh-phone" type="tel" inputmode="numeric" dir="ltr" value="' + (u.phone || '') + '" placeholder="01xxxxxxxxx"></div>' +
        '<div class="frow2"><span class="flab">' + (en ? 'Current password (only if you change the phone)' : 'كلمة السر الحالية (لو هتغيّر الرقم)') + '</span><input class="fval" id="sh-pass" type="password" autocomplete="current-password" placeholder="••••••••"></div>' +
        '<div class="ferr" id="sh-err"></div>' +
      '</div>' +
      '<div class="shfoot"><button class="cta" id="sh-save" type="button">' + (en ? 'Save' : 'حفظ') + '</button></div>'
    );

    var file = d.querySelector('#shfile');
    if(file){
      file.addEventListener('change', function(){
        var f = file.files && file.files[0];
        if(!f) return;
        var fr = new FileReader();
        fr.onload = function(){
          var img = new Image();
          img.onload = function(){
            var side = 240;
            var c = document.createElement('canvas');
            c.width = side; c.height = side;
            var g = c.getContext('2d');
            var sc = Math.max(side / img.width, side / img.height);
            var w = img.width * sc, hh = img.height * sc;
            g.drawImage(img, (side - w) / 2, (side - hh) / 2, w, hh);
            var data = c.toDataURL('image/jpeg', 0.72);
            pendingPhoto = data;
            var im = d.querySelector('#shimg');
            im.textContent = '';
            im.style.backgroundImage = 'url(' + data + ')';
          };
          img.src = fr.result;
        };
        fr.readAsDataURL(f);
      });
    }

    d.querySelector('#sh-save').addEventListener('click', function(){
      var nm = (d.querySelector('#sh-name').value || '').trim();
      var ph = digits(d.querySelector('#sh-phone').value);
      if(!nm){ err('sh-err', en ? 'Name cannot be empty.' : 'الاسم مش فاضي.'); return; }
      if(ph && ph.length < 10){ err('sh-err', en ? 'Phone number must be 11 digits.' : 'رقم الموبايل لازم ١١ رقم.'); return; }
      var u2 = getUser() || {};
      var oldPh = digits(u2.phone || '');
      var pass = (d.querySelector('#sh-pass').value || '');
      /* تغيير رقم الموبايل = تغيير حساب الدخول: بيتعمل على السيرفر والجلسة بتتقفل */
      if(ph && ph !== oldPh){
        if(pass.length < 6){ err('sh-err', en ? 'Enter your current password to change the phone.' : 'اكتب كلمة السر الحالية عشان تغيّر الرقم.'); return; }
        var b0 = d.querySelector('#sh-save'); if(b0){ b0.disabled = true; b0.textContent = en ? 'Saving…' : 'بيحفظ…'; }
        sbAuthed('/rest/v1/rpc/change_phone', { method: 'POST', body: { p_new_phone: ph, p_password: pass } }).then(function(r){
          if(r && r.ok && r.data && r.data.ok){
            try{ sbSetSess(null); wipeLocal(); }catch(e){}
            try{ localStorage.setItem('savant_phone_changed', ph); }catch(e){}
            location.replace('?s=signin&ph=1' + (en ? '&lang=en' : ''));
            return;
          }
          var m = (r && r.data && r.data.message) || '';
          if(/wrong password/i.test(m)) err('sh-err', en ? 'The password is wrong.' : 'كلمة السر مش صح.');
          else if(/phone taken/i.test(m)) err('sh-err', en ? 'This number is used by another account.' : 'الرقم ده مستخدم في حساب تاني.');
          else if(/bad phone/i.test(m)) err('sh-err', en ? 'Enter a correct 11-digit number.' : 'اكتب رقم موبايل ١١ رقم صح.');
          else err('sh-err', en ? 'Could not change the number. Try again.' : 'الرقم ماتغيرش، جرّب تاني.');
          if(b0){ b0.disabled = false; b0.textContent = en ? 'Save' : 'حفظ'; }
        }).catch(function(){ err('sh-err', en ? 'Could not change the number. Try again.' : 'الرقم ماتغيرش، جرّب تاني.'); if(b0){ b0.disabled = false; b0.textContent = en ? 'Save' : 'حفظ'; } });
        return;
      }
      u2.name = nm;
      if(ph) u2.phone = ph;
      setUser(u2);
      if(pendingPhoto){ store('savant_photo', pendingPhoto); pendingPhoto = null; }
      paintUser();
      var patch = { name: nm };
      if(ph) patch.phone = ph;
      var ph2 = read('savant_photo');
      if(ph2) patch.photo = ph2;
      sbPatchProfile(patch).then(function(r){
        if(r && !r.ok) toast(en ? 'Saved on this device only' : 'اتحفظ على الجهاز بس');
      });
      closeSheet();
    });
  }

  var pfEdit = $('pfEdit');
  if(pfEdit) pfEdit.addEventListener('click', editSheet);

  /* ---------- wrong-answer explanation (shared) ---------- */
  window.savantExplain = function(markEl, ans, qText, arText){
    if(!markEl) return;
    var old = markEl.querySelector('.fexp'); if(old && old.parentNode) old.parentNode.removeChild(old);
    var esc = function(t){ return String(t == null ? '' : t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); };
    var en = isEn();
    var a = String(ans == null ? '' : ans);
    var html = '<div class="fexp"><div>' + (en ? 'Answer: ' : 'الإجابة الصح: ') + '<b dir="ltr" lang="en">' + esc(a) + '</b></div>';
    var q = String(qText || '');
    if(q){
      var re = /_{2,}|\u2026|\.{3}/;
      if(re.test(q)) html += '<div class="fq">' + esc(q).replace(re, '<b dir="ltr" lang="en">' + esc(a) + '</b>') + '</div>';
    }
    if(arText) html += '<div class="far">' + (en ? 'Meaning: ' : 'معناها: ') + esc(arText) + '</div>';
    html += '</div>';
    markEl.insertAdjacentHTML('beforeend', html);
  };

  /* ---------- student homework list on home ---------- */
  (function(){
    var qh = new URLSearchParams(location.search);
    if((qh.get('s') || 'home') !== 'home') return;
    if(!sbSess()) return;
    var units = [];
    try{ units = (window.savantGrade && window.savantGrade.units(window.savantGrade.get())) || []; }catch(e){}
    if(!units.length) return;
    sbAuthed('/rest/v1/homework?select=id,unit,qcount,due_at&unit=in.(' + units.join(',') + ')&order=created_at.desc&limit=20').then(function(r){
      if(!r.ok || !r.data || !r.data.length) return;
      var rows = r.data;
      return sbAuthed('/rest/v1/homework_done?select=homework_id,correct,answered').then(function(d){
        var done = {};
        ((d && d.ok && d.data) || []).forEach(function(x){ done[x.homework_id] = x; });
        var host = document.querySelector('#home .body');
        if(!host) return;
        var en = isEn();
        var wrap = document.createElement('div');
        wrap.style.cssText = 'margin:14px 0 6px';
        var html = '<div style="display:flex;align-items:center;justify-content:space-between;margin:0 4px 8px"><b style="font-size:14px;color:#1A1245">' + (en ? 'Homework' : 'الواجب') + '</b><span style="font-size:11.5px;color:#6B5CA5">' + rows.length + '</span></div>';
        rows.forEach(function(h){
          var st = done[h.id];
          var due = h.due_at ? new Date(h.due_at).toLocaleDateString('ar-EG', { day:'numeric', month:'short' }) : '';
          html += '<div style="display:flex;align-items:center;gap:10px;padding:13px 14px;border-radius:18px;background:rgba(255,255,255,.9);border:1px solid rgba(75,42,140,.10);margin-bottom:8px">'
            + '<div style="flex:1;min-width:0"><b style="display:block;font-size:13.5px;color:#1A1245">' + h.qcount + ' ' + (en ? 'questions' : 'أسئلة') + (due ? (' · ' + due) : '') + '</b>'
            + '<span style="font-size:11.5px;color:#6B5CA5">' + (en ? ('Unit ' + (units.indexOf(h.unit) + 1)) : ('الوحدة ' + String(units.indexOf(h.unit) + 1).replace(/[0-9]/g, function(d){ return '٠١٢٣٤٥٦٧٨٩'[+d]; }))) + '</span></div>'
            + (st ? ('<span style="font-size:12px;font-weight:700;color:#4B2A8C">' + st.correct + '/' + h.qcount + '</span>')
                  : ('<a href="?s=run&u=' + h.unit + '&i=0&hw=' + h.id + '" style="padding:9px 16px;border-radius:13px;background:linear-gradient(180deg,#5A34A6,#4B2A8C);color:#FFF3E8;font-weight:700;font-size:12.5px;text-decoration:none">' + (en ? 'Solve' : 'حل') + '</a>'))
            + '</div>';
        });
        wrap.innerHTML = html;
        var anchor = host.querySelector('.sect');
        if(anchor && anchor.parentNode) anchor.parentNode.insertBefore(wrap, anchor);
        else host.appendChild(wrap);
      });
    }).catch(function(){});
  })();

  /* ---------- homework: record the score when the student works through it ---------- */
  (function(){
    var qh = new URLSearchParams(location.search);
    var HWK = 'savant_hw', HWQ = 'savant_hwq';
    function ls(k, v){
      try{
        if(v === undefined) return localStorage.getItem(k) || '';
        if(v === null) localStorage.removeItem(k); else localStorage.setItem(k, v);
      }catch(e){}
      return '';
    }
    var hw = qh.get('hw') || '';
    if(hw) ls(HWK, hw);
    else if(!qh.get('run') && qh.get('s') !== 'q' && qh.get('s') !== 'run') ls(HWK, null);
    if(!ls(HWK) || !sbSess()) return;
    if(qh.get('s') === 'run' && hw){
      sbAuthed('/rest/v1/homework?id=eq.' + encodeURIComponent(hw) + '&select=qcount,question_keys,unit').then(function(r){
        if(r && r.ok && r.data && r.data[0]) ls(HWQ, JSON.stringify(r.data[0]));
      }).catch(function(){});
    }
    function post(){
      var hwid = ls(HWK); if(!hwid) return;
      var s = sbSess(); if(!s || !s.access_token) return;
      var info = {}; try{ info = JSON.parse(ls(HWQ) || '{}'); }catch(e){}
      var unit = qh.get('u') || info.unit || '';
      var all = {}; try{ all = (window.savantAns && window.savantAns.read()[unit]) || {}; }catch(e){}
      var qk = info.question_keys, keys;
      if(qk && qk.length) keys = Object.keys(all).filter(function(k){ return qk.indexOf(k) >= 0; });
      else keys = Object.keys(all).slice(0, info.qcount || 10);
      if(!keys.length) return;
      var correct = keys.filter(function(k){ return all[k]; }).length;
      try{
        fetch(SB_URL + '/rest/v1/homework_done?on_conflict=homework_id,user_id', {
          method: 'POST', keepalive: true,
          headers: { 'apikey': SB_KEY, 'Content-Type': 'application/json',
                     'Prefer': 'resolution=merge-duplicates,return=minimal',
                     'Authorization': 'Bearer ' + s.access_token },
          body: JSON.stringify({ homework_id: hwid, user_id: s.user_id, answered: keys.length,
                                 correct: correct, done_at: new Date().toISOString() })
        }).catch(function(){});
      }catch(e){}
    }
    window.__savantHwRecord = post;
    var t = null;
    function soon(){ if(t) clearTimeout(t); t = setTimeout(function(){ t = null; post(); }, 1200); }
    if(window.savantAns && typeof window.savantAns.rec === 'function'){
      var _r0 = window.savantAns.rec.bind(window.savantAns);
      window.savantAns.rec = function(u, k, ok){ _r0(u, k, ok); try{ soon(); }catch(e){} };
    }
    document.addEventListener('click', function(e){
      var b = e.target.closest && e.target.closest('#qnext');
      if(b) post();
    }, true);
    window.addEventListener('beforeunload', post);
    try{ setInterval(post, 3000); }catch(e){}
  })();


  /* ---------- toast ---------- */
  function toast(msg){
    var d = document.createElement('div');
    d.className = 'toast';
    d.textContent = msg;
    document.body.appendChild(d);
    setTimeout(function(){ if(d.parentNode) d.parentNode.removeChild(d); }, 1800);
  }

  /* ---------- change password ---------- */
  function passSheet(){
    var en = isEn();
    var d = openSheet(
      '<div class="shhead"><b>' + (en ? 'Change password' : 'تغيير كلمة السر') + '</b><button class="sh-x" type="button" aria-label="' + (en?'Close':'إغلاق') + '">&times;</button></div>' +
      '<div class="shbody">' +
        '<div class="frow2"><span class="flab">' + (en ? 'Current password' : 'كلمة السر الحالية') + '</span><input class="fval" id="pw0" type="password" autocomplete="current-password" placeholder="' + (en?'Type your current password':'اكتب كلمة السر الحالية هنا') + '"></div>' +
        '<div class="frow2"><span class="flab">' + (en ? 'New password' : 'كلمة السر الجديدة') + '</span><input class="fval" id="pw1" type="password" autocomplete="new-password" placeholder="' + (en?'8 characters or more':'٨ حروف على الأقل') + '"></div>' +
        '<div class="frow2"><span class="flab">' + (en ? 'Repeat it' : 'كرّرها') + '</span><input class="fval" id="pw2" type="password" autocomplete="new-password"></div>' +
        '<div class="ferr" id="pw-err"></div>' +
      '</div>' +
      '<div class="shfoot"><button class="cta" id="pw-save" type="button">' + (en ? 'Save' : 'حفظ') + '</button></div>'
    );
    d.querySelector('#pw-save').addEventListener('click', function(){
      var cur = d.querySelector('#pw0').value || '';
      var a = d.querySelector('#pw1').value || '', b = d.querySelector('#pw2').value || '';
      /* من غير كلمة السر الحالية أي حد بيفتح الموبايل بيقفل صاحب الحساب بره */
      if(cur.length < 6){ err('pw-err', en ? 'Enter your current password.' : 'اكتب كلمة السر الحالية.'); return; }
      if(a.length < 8){ err('pw-err', en ? 'Password must be 8 characters or more.' : 'كلمة السر ٨ حروف على الأقل.'); return; }
      if(a !== b){ err('pw-err', en ? 'The two passwords are not the same.' : 'كلمتين السر مش زي بعض.'); return; }
      if(a === cur){ err('pw-err', en ? 'The new password is the same as the old one.' : 'كلمة السر الجديدة زي القديمة.'); return; }
      var s0 = sbSess();
      if(!s0 || !s0.access_token){ err('pw-err', en ? 'Sign in again first.' : 'سجّل دخول تاني الأول.'); return; }
      var u0 = getUser() || {}, ph = digits(u0.phone || '');
      if(!ph){ err('pw-err', en ? 'Your number is not on this device. Sign out and in again.' : 'رقمك مش محفوظ على الجهاز. اخرج وادخل تاني.'); return; }
      var btn = d.querySelector('#pw-save'); btn.disabled = true;
      var back = function(msg){ btn.disabled = false; err('pw-err', msg); };
      /* التحقق من كلمة السر الحالية على السيرفر: تسجيل دخول بنفس الرقم وكلمة السر القديمة */
      sbFetch('/auth/v1/token?grant_type=password', { method: 'POST', noauth: true, body: { email: ph + SB_DOMAIN, password: cur } }).then(function(v){
        if(!v || !v.ok){ back(en ? 'The current password is wrong.' : 'كلمة السر الحالية مش صح.'); return; }
        sbSaveSession(v.data);
        return sbFetch('/auth/v1/user', { method: 'PUT', body: { password: a } }).then(function(r){
          btn.disabled = false;
          if(!r.ok){ err('pw-err', sbMsg(r)); return; }
          var u = getUser() || {}; delete u.pass; setUser(u);
          closeSheet();
          toast(en ? 'Password changed' : 'كلمة السر اتغيرت');
        });
      }).catch(function(){ back(en ? 'Something went wrong. Try again.' : 'حصلت مشكلة، جرّب تاني.'); });
    });
  }

  /* ---------- sign out (asks first: one tap must not end a session mid-exam) ---------- */
  function doSignOut(){
    var _ss = sbSess(), _rt = (_ss && _ss.refresh_token) || '';
    if(_rt){ try{ sbFetch('/auth/v1/logout', { method: 'POST', noauth: true, body: { refresh_token: _rt } }).catch(function(){}); }catch(err){} }
    sbSetSess(null);
    wipeLocal();
    go('signin');
  }
  function outSheet(){
    var en = isEn();
    var d = openSheet(
      '<div class="shhead"><b>' + (en ? 'Sign out?' : 'متأكد إنك عايز تخرج؟') + '</b><button class="sh-x" type="button" aria-label="' + (en ? 'Close' : 'إغلاق') + '">&times;</button></div>' +
      '<div class="shbody"><p class="shtx">' + (en ? 'You can sign in again with your phone or your code.' : 'تقدر تدخل تاني برقم موبايلك أو بالكود.') + '</p></div>' +
      '<div class="shfoot" style="display:flex;gap:10px">' +
        '<button class="cta" id="out-go" type="button" style="flex:1;min-width:0;background:#C0392B;color:#fff">' + (en ? 'Sign out' : 'خروج') + '</button>' +
        '<button class="ghostbtn" id="out-back" type="button" style="flex:1;min-width:0;margin:0;height:54px">' + (en ? 'Back' : 'رجوع') + '</button>' +
      '</div>'
    );
    d.querySelector('#out-back').addEventListener('click', function(){ closeSheet(); });
    d.querySelector('#out-go').addEventListener('click', function(){
      var b = d.querySelector('#out-go');
      if(b){ b.disabled = true; b.textContent = en ? 'Signing out…' : 'بيخرج…'; }
      closeSheet();
      doSignOut();
    });
  }

  /* ---------- reset progress ---------- */
  function resetSheet(){
    var en = isEn();
    var d = openSheet(
      '<div class="shhead"><b>' + (en ? 'Reset progress' : 'تصفير التقدم') + '</b><button class="sh-x" type="button" aria-label="' + (en?'Close':'إغلاق') + '">&times;</button></div>' +
      '<div class="shbody"><p class="shtx">' + (en ? 'This deletes every answer saved in all units and starts you over. It cannot be undone.' : 'ده بيمسح كل إجاباتك في كل الوحدات ويرجعك من الأول. مش ممكن ترجعه.') + '</p></div>' +
      '<div class="shfoot"><button class="cta" id="rs-go" type="button" style="background:#C0392B;color:#fff">' + (en ? 'Yes, reset' : 'أيوة، صفّر') + '</button></div>'
    );
    d.querySelector('#rs-go').addEventListener('click', function(){
      var ss = sbSess(), btn = d.querySelector('#rs-go');
      if(btn){ btn.disabled = true; btn.textContent = en ? 'Resetting…' : 'بيصفّر…'; }
      var done = function(){
        drop('savant_ans'); drop('savant_essay'); drop('savant_log');
        closeSheet();
        toast(en ? 'Progress reset' : 'التقدم اتصفّر');
        setTimeout(function(){ location.reload(); }, 800);
      };
      if(ss && ss.user_id){
        sbAuthed('/rest/v1/answers?user_id=eq.' + ss.user_id, { method: 'DELETE', headers: { 'Prefer': 'return=minimal' } })
          .then(done).catch(done);
      } else { done(); }
    });
  }

  /* ---------- subscription ---------- */
  function subSheet(){
    var en = isEn(), u = getUser() || {}, code = (u.code || '').trim();
    var d = openSheet(
      '<div class="shhead"><b>' + (en ? 'Your subscription' : 'اشتراكك') + '</b><button class="sh-x" type="button" aria-label="' + (en?'Close':'إغلاق') + '">&times;</button></div>' +
      '<div class="shbody"><p class="shtx">' + (code
        ? (en ? 'Your code is active. The videos and explanations are open for you.' : 'كودك شغال، والفيديوهات والشرح مفتوحين لك.')
        : (en ? 'Free account: the whole platform is open for 3 days from signup, then the first 4 questions of each unit. If you have a code, enter it here to open everything.' : 'حساب مجاني: المنصة كلها مفتوحة ٣ أيام من أول ما تسجّل، وبعدها أول ٤ أسئلة في كل وحدة. لو معاك كود ادخله هنا وكل حاجة تتفتح.')) + '</p></div>' +
      '<div class="shfoot">' + (code ? '' : '<button class="cta" id="sub-code" type="button" style="margin-bottom:8px">' + (en ? 'Enter my code' : 'ادخل الكود') + '</button>') +
      '<button class="cta" id="sub-ok" type="button">' + (en ? 'OK' : 'تمام') + '</button></div>'
    );
    d.querySelector('#sub-ok').addEventListener('click', closeSheet);
    var sc = d.querySelector('#sub-code');
    if(sc) sc.addEventListener('click', function(){ closeSheet(); window.savantCodeSheet(); });
  }

  document.addEventListener('click', function(e){
    var t = e.target;
    if(!t || !t.closest) return;
    var _tsp = t.closest('#segTerm span[data-t]');
    if(_tsp && window.savantGrade){
      e.preventDefault();
      var _nt = parseInt(_tsp.getAttribute('data-t'), 10);
      if(_nt === 0 || _nt === 1 || _nt === 2){
        var _tg = window.savantGrade.get();
        if(_nt === 0){
          setTermManual(_tg, null);
          var _au = autoTermNow(); if(_au) window.savantGrade.term.set(_au);
          try{ sbPatchProfile({ term: null }); }catch(err){}
        } else {
          window.savantGrade.term.set(_nt);
          setTermManual(_tg, _nt);
          try{ sbPatchProfile({ term: _nt }); }catch(err){}
        }
        paintTermSeg();
        if(window.savantPfPaint){ try{ window.savantPfPaint(); }catch(err){} }
        if(window.paintProgress){ try{ window.paintProgress(); }catch(err){} }
        if(window.savantUnitsRender){ try{ window.savantUnitsRender(); }catch(err){} }
      }
      return;
    }
    if(t.closest('#row-pass')){ e.preventDefault(); passSheet(); return; }
    if(t.closest('#row-reset')){ e.preventDefault(); resetSheet(); return; }
    if(t.closest('#subcard')){ e.preventDefault(); subSheet(); return; }
    if(t.closest('#row-out')){ e.preventDefault(); outSheet(); return; }
  });

  /* ---------- student exams list on home ---------- */
  (function(){
    var qh = new URLSearchParams(location.search);
    if((qh.get('s') || 'home') !== 'home') return;
    if(!sbSess()) return;
    var units = [];
    try{ units = (window.savantGrade && window.savantGrade.units(window.savantGrade.get())) || []; }catch(e){}
    if(!units.length) return;
    sbAuthed('/rest/v1/exams?select=id,unit,title,qcount,duration_min&published=eq.true&unit=in.(' + units.join(',') + ')&order=created_at.desc&limit=20').then(function(r){
      if(!r.ok || !r.data || !r.data.length) return;
      var rows = r.data;
      return sbAuthed('/rest/v1/exam_results?select=exam_id,score,total').then(function(d){
        var done = {};
        ((d && d.ok && d.data) || []).forEach(function(x){ done[x.exam_id] = x; });
        var host = document.querySelector('#home .body'); if(!host) return;
        var en = isEn();
        var wrap = document.createElement('div');
        wrap.style.cssText = 'margin:14px 0 6px';
        var html = '<div style="display:flex;align-items:center;justify-content:space-between;margin:0 4px 8px"><b style="font-size:14px;color:#1A1245">' + (en?'Exams':'الامتحانات') + '</b><span style="font-size:11.5px;color:#6B5CA5">' + rows.length + '</span></div>';
        rows.forEach(function(x){
          var st = done[x.id];
          html += '<div style="display:flex;align-items:center;gap:10px;padding:13px 14px;border-radius:18px;background:rgba(255,255,255,.9);border:1px solid rgba(75,42,140,.10);margin-bottom:8px">'
            + '<div style="flex:1;min-width:0"><b style="display:block;font-size:13.5px;color:#1A1245">' + (x.title || (en?'Exam':'امتحان')) + '</b>'
            + '<span style="font-size:11.5px;color:#6B5CA5">' + (en ? (x.qcount + ' questions · ' + (x.duration_min ? (x.duration_min + ' min') : 'open time')) : (arNum(x.qcount) + ' سؤال · ' + (x.duration_min ? (arNum(x.duration_min) + ' دقيقة') : 'وقت مفتوح'))) + '</span></div>'
            + (st ? ('<span style="font-size:12px;font-weight:700;color:#4B2A8C">' + st.score + '/' + st.total + '</span>')
                  : ('<a href="?s=run&u=' + x.unit + '&i=0&ex=' + x.id + '&lim=' + x.qcount + '&min=' + (x.duration_min||0) + '" style="padding:9px 16px;border-radius:13px;background:linear-gradient(180deg,#5A34A6,#4B2A8C);color:#FFF3E8;font-weight:700;font-size:12.5px;text-decoration:none">' + (en?'Start':'ابدأ') + '</a>'))
            + '</div>';
        });
        wrap.innerHTML = html;
        var anchor = host.querySelector('.sect');
        if(anchor && anchor.parentNode) anchor.parentNode.insertBefore(wrap, anchor);
        else host.appendChild(wrap);
      });
    }).catch(function(){});
  })();

  /* ---------- exam run: countdown + score ---------- */
  (function(){
    var qh = new URLSearchParams(location.search);
    var KEY = 'savant_ex';
    function rd(){ try{ return JSON.parse(localStorage.getItem(KEY)||'null'); }catch(e){ return null; } }
    function wr(v){ try{ if(v===null) localStorage.removeItem(KEY); else localStorage.setItem(KEY, JSON.stringify(v)); }catch(e){} }
    var ex = rd(), exId = qh.get('ex');
    /* the result screen carries ex= too: it must never create an exam state, or a finished exam
       leaves a phantom "exam in progress" behind on the home screen */
    if(exId && qh.get('s') !== 'result' && (!ex || ex.id !== exId)){
      ex = { id: exId, unit: qh.get('u')||'', lim: parseInt(qh.get('lim')||'0',10)||10,
             end: (parseInt(qh.get('min')||'0',10)>0 ? Date.now()+parseInt(qh.get('min'),10)*60000 : 0), ans: 0, ok: 0, posted: false, list: {}, at: Date.now() };
      wr(ex);
    }
    if(!ex || !ex.id) return;
    /* an exam the student walked out of used to stay «in progress» for ever: every practice answer went
       into it, the free-tier lock stopped working and the unit kept the exam's question limit. An exam
       is dropped when its clock ran out a while ago, or it has sat untouched for a day. */
    if(!ex.posted && !qh.get('ex')){
      var _abandoned = (ex.end && Date.now() > ex.end + 3600000) || (ex.at && (Date.now() - ex.at) > 86400000);
      if(_abandoned){ wr(null); ex = null; }
    }
    if(!ex || !ex.id) return;
    /* coming back to a run already in progress: land on the question the student stopped at,
       not back at question one. The clock is not restarted; it keeps running from the same end. */
    if(exId && qh.get('s') !== 'result' && ex.id === exId && !ex.posted){
      try{
        var _cur2 = parseInt(qh.get('i') || '-1', 10);
        var _run2 = parseInt(qh.get('run') || '-1', 10);
        if(_cur2 >= 0){
          if(typeof ex.start !== 'number'){ ex.start = _cur2; wr(ex); }
          var _resume = ex.start + (ex.ans || 0);
          if((ex.ans || 0) > 0 && _run2 === 0 && _cur2 !== _resume && (!ex.lim || (ex.ans || 0) < ex.lim)){
            var _ru = new URL(location.href); _ru.searchParams.set('i', String(_resume));
            /* the counter reads run, so it has to carry how many are already answered or it says «1 of 4» */
            _ru.searchParams.set('run', String(ex.ans || 0));
            location.replace(_ru.toString()); return;
          }
        }
      }catch(eRs){}
    }
    /* an unanswered question must not walk the run past the exam's last question: end it here */
    try{ var _rp = parseInt(qh.get('run')||'-1',10); if(_rp >= 0 && ex.lim && _rp >= ex.lim){ setTimeout(finish, 150); return; } }catch(e0){}
    /* the score is computed on the server from the answers themselves; the client never sends a score */
    function post(cb){
      var e = rd(); if(!e || !e.id){ if(cb) cb(true); return; }
      var s = sbSess(); if(!s || !s.access_token){ if(cb) cb(false); return; }
      var list = e.list || {}, keys = Object.keys(list), ans = [];
      if(e.posted && e.postedN === keys.length){ if(cb) cb(true); return; }
      for(var i=0;i<keys.length;i++){ ans.push({ ord: parseInt(keys[i],10), a: String(list[keys[i]]) }); }
      try{
        fetch(SB_URL + '/rest/v1/rpc/submit_exam', {
          method: 'POST', keepalive: true,
          headers: { 'apikey': SB_KEY, 'Content-Type': 'application/json',
                     'Authorization': 'Bearer ' + s.access_token },
          body: JSON.stringify({ p_exam_id: e.id, p_answers: ans })
        }).then(function(r){
          return r.text().then(function(txt){
            var j = null; try{ j = txt ? JSON.parse(txt) : null; }catch(e3){}
            if(r && r.ok){
              /* the server scored it: keep the score for the exam result screen */
              if(j && typeof j.score !== 'undefined'){
                /* ans: how many questions the student actually answered, so the result screen can say
                   «you answered 2 of 20» instead of «20 of 20» after a clock-out */
                try{ localStorage.setItem('savant_exres', JSON.stringify({ id: e.id, score: j.score, total: (j.total || keys.length), ans: keys.length, at: Date.now() })); }catch(e4){}
              }
              var e2 = rd(); if(e2){ e2.posted = true; e2.postedN = keys.length; wr(e2); }
              if(cb) cb(true);
            } else { if(cb) cb(false); }
          });
        }).catch(function(){ if(cb) cb(false); });
      }catch(err){ if(cb) cb(false); }
    }
    function finish(){
      var e = rd(); if(!e) return;
      post(function(ok){
        if(ok){ try{ localStorage.removeItem(KEY); }catch(err){} }
        location.href = '?s=result&u=' + (e.unit||'') + '&ex=' + encodeURIComponent(e.id||'') + (isEn()?'&lang=en':'');
      });
    }
    /* the quiz tells us which question was answered and whether it was right */
    window.savantExamAns = function(ord, a){
      var e = rd(); if(!e || !e.id || !ord) return;
      e.list = e.list || {}; e.list[ord] = a; wr(e);
    };
    if(window.savantAns && typeof window.savantAns.rec === 'function'){
      var _r = window.savantAns.rec.bind(window.savantAns);
      window.savantAns.rec = function(u,k,ok){
        var e = rd();
        /* inside an exam the answer belongs to the exam (scored on the server), not to the practice
           pointer: recording it there moved the home card to «your next question: 5» after an exam.
           Only a real exam run counts: an exam left open in storage used to swallow every practice
           answer, so the student answered and nothing was ever recorded. */
        var _exHere = false;
        try{ var _xp = new URLSearchParams(location.search).get('ex'); _exHere = !!(_xp && e && e.id === _xp); }catch(eX){}
        if(e && e.id && _exHere && !e.posted){
          e.ans = (e.ans||0)+1; e.ok = (e.ok||0)+(ok?1:0); wr(e);
          if(e.ans >= (e.lim||0)) setTimeout(finish, 600);
          return;
        }
        _r(u,k,ok);
      };
    }
    /* the exam used to be submitted from beforeunload, so every step of a run (each step reloads the
       page) posted a partial score, and the home screen then showed the exam as taken with «Start» gone.
       Answers are saved locally as they are given; the run is posted only when it finishes or its
       clock runs out. */
    var en = isEn(), iv = null, bar = null;
    var exNow = rd();
    if(!exNow || !exNow.end) return;
    function build(){
      if(bar || !document.body) return;
      bar = document.createElement('div');
      bar.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:99999;display:flex;align-items:center;justify-content:center;gap:10px;padding:10px 12px;background:linear-gradient(180deg,#3B1F73,#2A1557);color:#FFF3E8;font-weight:800;font-size:13px;box-shadow:0 6px 18px rgba(26,18,69,.22)';
      bar.innerHTML = '<span>' + (en?'Exam':'امتحان') + '</span><span id="savantExLeft" style="font-variant-numeric:tabular-nums">—</span>';
      document.body.appendChild(bar);
      document.body.style.paddingTop = '50px';
      start();
    }
    function start(){
      if(iv) return;
      var el = document.getElementById('savantExLeft');
      function tick(){
        var e = rd(); if(!e){ if(iv) clearInterval(iv); return; }
        var left = Math.max(0, e.end - Date.now());
        var m = Math.floor(left/60000), sec = Math.floor((left%60000)/1000);
        var ss = ('0'+sec).slice(-2);
        if(el) el.textContent = en ? (m + ':' + ss) : (arNum(m) + ':' + arNum(ss));
        if(left <= 0){ if(iv) clearInterval(iv); finish(); }
      }
      tick(); iv = setInterval(tick, 1000);
    }
    if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
    else build();
  })();

  /* ---------- notifications: bell + list ---------- */
  (function(){
    var qh = new URLSearchParams(location.search);
    if((qh.get('s') || 'home') !== 'home') return;
    if(!sbSess()) return;
    var en = isEn();
    sbAuthed('/rest/v1/notifications?select=id,body,kind,created_at,read_at&order=created_at.desc&limit=30').then(function(r){
      if(!r.ok || !r.data || !r.data.length) return;
      var rows = r.data;
      var unread = rows.filter(function(x){ return !x.read_at; }).length;
      function markRead(){
        var ids = rows.filter(function(x){ return !x.read_at; }).map(function(x){ return x.id; });
        if(!ids.length) return;
        sbAuthed('/rest/v1/notifications?id=in.(' + ids.join(',') + ')', { method: 'PATCH',
          headers: { 'Prefer': 'return=minimal' }, body: { read_at: new Date().toISOString() } }).catch(function(){});
      }
      function sheet(){
        var ov = document.createElement('div');
        ov.style.cssText = 'position:fixed;inset:0;z-index:99998;background:rgba(26,18,69,.45);display:flex;align-items:flex-end';
        var box = document.createElement('div');
        box.style.cssText = 'width:100%;max-height:78vh;overflow:auto;background:#FFF3E8;border-radius:24px 24px 0 0;padding:18px 16px 26px;box-shadow:0 -10px 30px rgba(26,18,69,.25)';
        var h = '<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px"><b style="font-size:16px;color:#1A1245">' + (en?'Notifications':'الإشعارات') + '</b><button id="savantNtfClose" style="border:0;background:rgba(75,42,140,.10);color:#4B2A8C;font-weight:800;border-radius:12px;padding:8px 12px;font-family:inherit;font-size:13px">' + (en?'Close':'اقفل') + '</button></div>';
        rows.forEach(function(x){
          var d = new Date(x.created_at).toLocaleDateString(en?'en-GB':'ar-EG', { day:'numeric', month:'short' });
          var isNew = !x.read_at;
          h += '<div style="background:' + (isNew ? '#FFF7F1' : '#fff') + ';border:1px solid ' + (isNew ? 'rgba(240,138,107,.38)' : 'rgba(75,42,140,.10)') + ';border-radius:16px;padding:12px 14px;margin-bottom:8px">'
            + '<div style="display:flex;align-items:flex-start;gap:8px">'
            + (isNew ? '<span style="flex:0 0 auto;margin-top:3px;width:7px;height:7px;border-radius:50%;background:#F08A6B"></span>' : '')
            + '<div style="font-size:13.5px;color:#1A1245;font-weight:600;line-height:1.6;flex:1">' + escH(x.body) + '</div>'
            + (isNew ? '<span style="flex:0 0 auto;font-size:10px;font-weight:800;color:#4B2A8C;background:rgba(75,42,140,.10);border-radius:8px;padding:2px 7px">' + (en?'new':'جديد') + '</span>' : '')
            + '</div>'
            + '<div style="font-size:11px;color:#6B5CA5;margin-top:5px">' + d + (isNew ? '' : (en ? ' · read' : ' · مقروء')) + '</div></div>';
        });
        box.innerHTML = h;
        ov.appendChild(box);
        document.body.appendChild(ov);
        box.querySelector('#savantNtfClose').addEventListener('click', function(){ ov.remove(); });
        ov.addEventListener('click', function(e){ if(e.target === ov) ov.remove(); });
        markRead();
      }
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'icbtn';
      btn.id = 'ntfBell';
      btn.setAttribute('aria-label', en?'Notifications':'الإشعارات');
      btn.style.cssText = 'position:relative';
      btn.innerHTML = '<svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor"><path d="M12 22a2.2 2.2 0 0 0 2.2-2.2H9.8A2.2 2.2 0 0 0 12 22Zm7-5.3-1.6-1.7v-4.4a5.4 5.4 0 0 0-4-5.2V4.6a1.4 1.4 0 1 0-2.8 0v.8a5.4 5.4 0 0 0-4 5.2V15L5 16.7V18h14v-1.3Z"/></svg>'
        + (unread ? ('<span style="position:absolute;top:-4px;left:-4px;min-width:16px;height:16px;border-radius:9px;background:#F08A6B;color:#1A1245;font-size:10px;font-weight:800;display:flex;align-items:center;justify-content:center;padding:0 4px">' + (en?unread:arNum(unread)) + '</span>') : '');
      btn.addEventListener('click', sheet);
      var host = document.querySelector('#home .head .hrow');
      if(host) host.appendChild(btn);
      if(unread){
        var body = document.querySelector('#home .body');
        if(body){
          var card = document.createElement('div');
          card.style.cssText = 'margin:10px 0 4px;padding:13px 14px;border-radius:18px;background:rgba(240,138,107,.16);border:1px solid rgba(240,138,107,.35);display:flex;align-items:center;gap:10px;cursor:pointer';
          card.innerHTML = '<span style="font-size:15px">🔔</span><span style="flex:1;font-size:13px;font-weight:700;color:#1A1245">'
            + (en ? ('You have ' + unread + ' new') : ('عندك ' + arNum(unread) + ' إشعار جديد'))
            + '</span><span style="font-size:12px;color:#4B2A8C;font-weight:700">' + (en?'View':'اعرض') + '</span>';
          card.addEventListener('click', sheet);
          var anchor = body.querySelector('.sect');
          if(anchor && anchor.parentNode) anchor.parentNode.insertBefore(card, anchor);
          else body.appendChild(card);
        }
      }
    }).catch(function(){});
  })();

  /* ---------- subscription screen + trial banner ---------- */
  (function(){
    var en = isEn();
    var WA = { month: 'https://wa.me/201156176205?text=%D8%B9%D8%A7%D9%8A%D8%B2+%D8%A3%D8%B4%D8%AA%D8%B1%D9%83+%D9%81%D9%8A+%D9%85%D9%86%D8%B5%D8%A9+ENGLISH+SAVANT+%E2%80%94+%D8%A7%D9%84%D8%A8%D8%A7%D9%82%D8%A9+%D8%A7%D9%84%D8%B4%D9%87%D8%B1%D9%8A%D8%A9.+%D9%85%D9%85%D9%83%D9%86+%D8%AA%D9%81%D8%A7%D8%B5%D9%8A%D9%84+%D8%A7%D9%84%D8%AF%D9%81%D8%B9+%D9%88%D8%A7%D9%84%D8%AA%D9%81%D8%B9%D9%8A%D9%84%D8%9F', term: 'https://wa.me/201156176205?text=%D8%B9%D8%A7%D9%8A%D8%B2+%D8%A3%D8%B4%D8%AA%D8%B1%D9%83+%D9%81%D9%8A+%D9%85%D9%86%D8%B5%D8%A9+ENGLISH+SAVANT+%E2%80%94+%D8%A8%D8%A7%D9%82%D8%A9+%D8%A7%D9%84%D8%AA%D8%B1%D9%85.+%D9%85%D9%85%D9%83%D9%86+%D8%AA%D9%81%D8%A7%D8%B5%D9%8A%D9%84+%D8%A7%D9%84%D8%AF%D9%81%D8%B9+%D9%88%D8%A7%D9%84%D8%AA%D9%81%D8%B9%D9%8A%D9%84%D8%9F' };

    function ent(){ try{ return JSON.parse(read('savant.ent') || 'null'); }catch(e){ return null; } }
    function refreshEnt(){
      var s = sbSess(); if(!s) return Promise.resolve(null);
      return sbAuthed('/rest/v1/rpc/my_entitlement', { method: 'POST', body: {} }).then(function(r){
        if(!r || !r.ok || !r.data) return null;
        var e = Array.isArray(r.data) ? r.data[0] : r.data;
        if(!e || typeof e !== 'object') return null;
        store('savant.ent', JSON.stringify(e));
        store('savant.paid', e.full ? '1' : '0');
        return e;
      }).catch(function(){ return null; });
    }

    function banner(e){
      var body = document.querySelector('#home .body');
      if(!body || !e) return;
      var old = document.getElementById('pl-bcard');
      if(old && old.parentNode) old.parentNode.removeChild(old);
      var card = document.createElement('div');
      card.id = 'pl-bcard';
      card.style.cssText = 'margin:10px 0 4px;padding:13px 14px;border-radius:18px;background:rgba(75,42,140,.09);border:1px solid rgba(75,42,140,.18);display:flex;align-items:center;gap:10px;cursor:pointer';
      var label;
      if(e.full && e.trial_left_days > 0){
        label = en ? ('Free trial - ' + e.trial_left_days + ' days left') : ('التجربة المجانية — فاضل ' + arNum(e.trial_left_days) + ' يوم');
      } else if(e.full){
        label = en ? 'Your account is fully open' : 'حسابك مفتوح بالكامل';
      } else {
        label = en ? 'Open every question in your grade' : 'افتح كل أسئلة صفّك بكود';
      }
      card.innerHTML = '<span style="font-size:15px;color:#4B2A8C">&#10022;</span>'
        + '<span style="flex:1;font-size:13px;font-weight:700;color:#1A1245">' + label + '</span>'
        + '<span style="font-size:12px;color:#4B2A8C;font-weight:700">' + (en ? 'Plans' : 'الباقات') + '</span>';
      card.addEventListener('click', function(){ go('plans'); });
      body.insertBefore(card, body.firstChild);
    }

    function paintPlans(){
      var sec = document.getElementById('plans'); if(!sec) return;
      var e = ent() || {};
      var tt = document.getElementById('pl-trial-t'), d = document.getElementById('pl-trial-d'), x = document.getElementById('pl-trial-x');
      var days = (typeof e.trial_left_days === 'number') ? e.trial_left_days : 0;
      if(e.full && days > 0){
        if(tt) tt.textContent = en ? 'Free trial' : 'التجربة المجانية';
        if(d) d.textContent = en ? (days + (days === 1 ? ' day left' : ' days left')) : ('فاضل ' + arNum(days) + ' يوم');
        if(x) x.textContent = en
          ? 'Everything is open right now. When the trial ends you go back to the first 4 questions in each unit until you enter a code.'
          : 'كل الأسئلة مفتوحة دلوقتي. لما التجربة تخلص بترجع لأول ٤ أسئلة من كل وحدة لحد ما تدخل كود.';
      } else if(e.full && e.code_until){
        if(tt) tt.textContent = en ? 'Subscription active' : 'اشتراكك شغال';
        if(d) d.textContent = en ? 'open' : 'مفتوح';
        var cd = '';
        try{ cd = new Date(e.code_until).toLocaleDateString(en ? 'en-GB' : 'ar-EG', { day:'numeric', month:'long' }); }catch(_){}
        if(x) x.textContent = en ? ('Your code is active until ' + cd + '.') : ('كودك شغال لحد ' + cd + '.');
      } else if(e.full){
        if(tt) tt.textContent = en ? 'Account open' : 'حسابك مفتوح';
        if(d) d.textContent = en ? 'open' : 'مفتوح';
        if(x) x.textContent = en ? 'Every question in your grade is open.' : 'كل أسئلة صفّك مفتوحة.';
      } else {
        if(tt) tt.textContent = en ? 'Free trial ended' : 'التجربة المجانية خلصت';
        if(d) d.textContent = en ? 'ended' : 'خلصت';
        if(x) x.textContent = en
          ? 'Only the first 4 questions in each unit are open now. Enter a code to open everything.'
          : 'دلوقتي أول ٤ أسئلة بس من كل وحدة متاحة. ادخل كود يفتح كل حاجة.';
      }
      var cards = sec.querySelectorAll('[data-plan]');
      for(var i = 0; i < cards.length; i++){
        var pr = (cards[i].getAttribute('data-price') || '').trim();
        var el = cards[i].querySelector('.pl-price');
        var note = cards[i].querySelector('.pl-note');
        if(el){ el.textContent = pr ? pr : ''; el.style.display = pr ? '' : 'none'; }
        if(note && !pr && note.getAttribute('data-px') !== '1'){
          note.setAttribute('data-px', '1');
          note.textContent = note.textContent + (en ? ' - price on WhatsApp' : ' · السعر على واتساب');
        }
        var a = cards[i].querySelector('.pl-order');
        var key = cards[i].getAttribute('data-plan');
        if(a && WA[key]) a.setAttribute('href', WA[key]);
      }
    }

    var sec = document.getElementById('plans');
    if(sec){
      var back = document.getElementById('pl-back');
      if(back) back.addEventListener('click', function(){ go('home'); });
      var cb = document.getElementById('pl-code');
      if(cb) cb.addEventListener('click', function(){ if(window.savantCodeSheet) window.savantCodeSheet(); });
      paintPlans();
      refreshEnt().then(function(){ paintPlans(); });
    }
    if(document.getElementById('home')){
      var e0 = ent(); if(e0) banner(e0);
      refreshEnt().then(function(e){ if(e) banner(e); });
    }
  })();

  /* expose for later batches */
  /* answers -> server (localStorage stays the offline copy) */
  if(window.savantAns && typeof window.savantAns.rec === 'function'){
    var _rec = window.savantAns.rec.bind(window.savantAns);
    window.savantAns.rec = function(u, k, ok){ _rec(u, k, ok); try{ sbSaveAnswer(u, k, ok); }catch(e){} };
  }

  window.SAVANT_APP = {
    go: go, isEn: isEn, getUser: getUser, setUser: setUser,
    paintUser: paintUser, openSheet: openSheet, closeSheet: closeSheet,
    store: store, read: read, drop: drop, err: err, digits: digits,
    arNum: arNum, b64: b64
  };
})();

/* ---------- unit questions from the server (entitlement-aware) ---------- */
(function(){
  var K='sb_publishable_KdRGXkDQMREo2NSZL2m2MQ_5mbR1jdv', B='https://podrldtgnxblqfhtvzym.supabase.co';
  function qs(){ return (window.SAVANT_Q && window.SAVANT_Q.questions) || []; }
  function has(u){ var a=qs(); for(var i=0;i<a.length;i++){ if(a[i].u===u) return true; } return false; }
  function merge(list){ window.SAVANT_Q=window.SAVANT_Q||{}; window.SAVANT_Q.questions=(window.SAVANT_Q.questions||[]).concat(list||[]); }
  function paid(){ try{ return localStorage.getItem('savant.paid')==='1'; }catch(e){ return false; } }
  function sess(){ try{ return JSON.parse(localStorage.getItem('savant_session')||'null'); }catch(e){ return null; } }
  window.savantClearUnitCache = function(){
    try{
      var ks=[]; for(var i=0;i<localStorage.length;i++){ var k=localStorage.key(i); if(k && (k.indexOf('savant.unit.')===0 || k.indexOf('savant.qc.')===0)) ks.push(k); }
      ks.forEach(function(k){ localStorage.removeItem(k); });
    }catch(e){}
  };
  window.__savantLoadQ = function(u){
    return new Promise(function(res){
      if(!u || has(u)){ res(); return; }
      var ck='savant.unit.'+u;
      if(paid()){ try{ var c=JSON.parse(localStorage.getItem(ck)||'null'); if(c && c.length){ merge(c); res(); return; } }catch(e){} }
      var s=sess(), h={'apikey':K,'Content-Type':'application/json'};
      if(s && s.access_token) h['Authorization']='Bearer '+s.access_token;
      fetch(B+'/rest/v1/rpc/unit_questions',{method:'POST',headers:h,body:JSON.stringify({p_unit:u})})
        .then(function(r){ return r.json(); })
        .then(function(list){ if(!Array.isArray(list)) list=[]; merge(list); if(paid()){ try{ localStorage.setItem(ck,JSON.stringify(list)); }catch(e){} } res(); })
        .catch(function(){ res(); });
    });
  };
  document.addEventListener('click',function(e){
    var el=e.target&&e.target.closest?e.target.closest('[data-u]'):null; if(!el) return;
    var u=el.getAttribute('data-u'); if(!u || !/^([a-z]\d+t\du\d+|u\d+)$/i.test(u) || has(u)) return;
    if(el.__rp){ el.__rp=false; return; }
    e.preventDefault(); e.stopPropagation();
    window.__savantLoadQ(u).then(function(){ el.__rp=true; el.click(); });
  },true);
})();
