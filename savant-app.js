/* ===== ENGLISH SAVANT · app wiring (batch 1: lang, theme, account, profile) ===== */
(function(){
  var QS = new URLSearchParams(location.search);
  var ARD = '\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669';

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
    var sbn = $('subcard-name');
    if(sbn) sbn.textContent = code ? (isEn() ? 'Code active' : 'الكود شغال') : (isEn() ? 'No code yet' : 'مفيش كود لسه');
  }
  paintUser();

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

  var siGo = $('si-go');
  if(siGo){
    siGo.addEventListener('click', function(){
      var ph = digits(($('si-phone') || {}).value);
      var pw = ($('si-pass') || {}).value || '';
      var cd = digits(($('si-code') || {}).value);
      var prev = getUser() || {};
      if(cd.length === 6){
        err('si-err','');
        setUser({ name: prev.name || '', phone: ph || prev.phone || '', code: cd, pass: prev.pass || '' });
        go('home');
        return;
      }
      if(ph.length >= 10 && pw.length >= 4){
        if(prev.pass && prev.phone === ph && prev.pass !== b64(pw)){
          err('si-err', isEn() ? 'Wrong password.' : 'كلمة السر مش صح.');
          return;
        }
        err('si-err','');
        setUser({ name: prev.name || '', phone: ph, code: prev.code || '', pass: b64(pw) });
        go('home');
        return;
      }
      err('si-err', isEn() ? 'Enter your phone and password, or the 6-digit code from Mr Basem.'
                           : 'اكتب رقم الموبايل وكلمة السر، أو كود المدرس ٦ أرقام.');
    });
  }

  var suGo = $('su-go');
  if(suGo){
    suGo.addEventListener('click', function(){
      var ph = digits(($('su-phone') || {}).value);
      var nm = (($('su-name') || {}).value || '').trim();
      var pw = ($('su-pass') || {}).value || '';
      var cd = digits(($('su-code') || {}).value);
      if(ph.length < 10){ err('su-err', isEn() ? 'Phone number must be 11 digits.' : 'رقم الموبايل لازم ١١ رقم.'); return; }
      if(!nm){ err('su-err', isEn() ? 'Write the name you want to show.' : 'اكتب الاسم اللي تحب يظهر.'); return; }
      if(pw.length < 8){ err('su-err', isEn() ? 'Password must be 8 characters or more.' : 'كلمة السر ٨ حروف على الأقل.'); return; }
      if(cd.length !== 6){ err('su-err', isEn() ? 'The code from Mr Basem is 6 digits.' : 'كود المدرس ٦ أرقام.'); return; }
      err('su-err','');
      setUser({ name: nm, phone: ph, code: cd, pass: b64(pw) });
      go('home');
    });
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
      u2.name = nm;
      if(ph) u2.phone = ph;
      setUser(u2);
      if(pendingPhoto){ store('savant_photo', pendingPhoto); pendingPhoto = null; }
      paintUser();
      closeSheet();
    });
  }

  var pfEdit = $('pfEdit');
  if(pfEdit) pfEdit.addEventListener('click', editSheet);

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
        '<div class="frow2"><span class="flab">' + (en ? 'New password' : 'كلمة السر الجديدة') + '</span><input class="fval" id="pw1" type="password" placeholder="' + (en?'8 characters or more':'٨ حروف على الأقل') + '"></div>' +
        '<div class="frow2"><span class="flab">' + (en ? 'Repeat it' : 'كرّرها') + '</span><input class="fval" id="pw2" type="password"></div>' +
        '<div class="ferr" id="pw-err"></div>' +
      '</div>' +
      '<div class="shfoot"><button class="cta" id="pw-save" type="button">' + (en ? 'Save' : 'حفظ') + '</button></div>'
    );
    d.querySelector('#pw-save').addEventListener('click', function(){
      var a = d.querySelector('#pw1').value || '', b = d.querySelector('#pw2').value || '';
      if(a.length < 8){ err('pw-err', en ? 'Password must be 8 characters or more.' : 'كلمة السر ٨ حروف على الأقل.'); return; }
      if(a !== b){ err('pw-err', en ? 'The two passwords are not the same.' : 'كلمتين السر مش زي بعض.'); return; }
      var u = getUser() || {};
      u.pass = b64(a);
      setUser(u);
      closeSheet();
      toast(en ? 'Password changed' : 'كلمة السر اتغيرت');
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
      drop('savant_ans'); drop('savant_essay'); drop('savant_log');
      closeSheet();
      toast(en ? 'Progress reset' : 'التقدم اتصفّر');
      setTimeout(function(){ location.reload(); }, 800);
    });
  }

  /* ---------- subscription ---------- */
  function subSheet(){
    var en = isEn(), u = getUser() || {}, code = (u.code || '').trim();
    var d = openSheet(
      '<div class="shhead"><b>' + (en ? 'Your subscription' : 'اشتراكك') + '</b><button class="sh-x" type="button" aria-label="' + (en?'Close':'إغلاق') + '">&times;</button></div>' +
      '<div class="shbody"><p class="shtx">' + (code
        ? (en ? 'Your code is active. The videos and explanations are open for you.' : 'كودك شغال، والفيديوهات والشرح مفتوحين لك.')
        : (en ? 'You have no code yet. Ask Mr Basem for a code, then sign in with it from the sign-in screen.' : 'مفيش كود لسه. خد كود من مستر باسم، وبعدين ادخل بيه من شاشة الدخول.')) + '</p></div>' +
      '<div class="shfoot"><button class="cta" id="sub-ok" type="button">' + (en ? 'OK' : 'تمام') + '</button></div>'
    );
    d.querySelector('#sub-ok').addEventListener('click', closeSheet);
  }

  document.addEventListener('click', function(e){
    var t = e.target;
    if(!t || !t.closest) return;
    if(t.closest('#row-pass')){ e.preventDefault(); passSheet(); return; }
    if(t.closest('#row-reset')){ e.preventDefault(); resetSheet(); return; }
    if(t.closest('#subcard')){ e.preventDefault(); subSheet(); return; }
    if(t.closest('#row-out')){
      e.preventDefault();
      drop('savant_user');
      drop('savant_photo');
      go('signin');
    }
  });

  /* expose for later batches */
  window.SAVANT_APP = {
    go: go, isEn: isEn, getUser: getUser, setUser: setUser,
    paintUser: paintUser, openSheet: openSheet, closeSheet: closeSheet,
    store: store, read: read, drop: drop, err: err, digits: digits,
    arNum: arNum, b64: b64
  };
})();
