/* ================= answer confirmation + tiered feedback (Mr Basem, Dec 13 2026) ================= */
(function(){
  var W=window;
  function EN(){ try{ return document.documentElement.lang==='en'||/(^|&)lang=en/.test(location.search); }catch(e){ return false; } }

  /* ---- the lines: one pool per case, Egyptian Arabic with feeling, English twin ---- */
  var LINES={
    first:[
      {ar:'برافو عليك! إجابة صح.',en:'Bravo! That is right.'},
      {ar:'إيه الشطارة دي؟ صح عليك.',en:'Look at that! Correct.'},
      {ar:'تمام يا بطل، كده صح.',en:'Well done, that is right.'}
    ],
    back:[
      {ar:'أهو كده! رجعت جبتها صح.',en:'There it is! You got it this time.'},
      {ar:'شاطر، ماسيبتش نفسك وطلعتها صح.',en:'Nice, you did not give up and got it right.'},
      {ar:'برافو، المرة دي صح. كمّل.',en:'Bravo, right this time. Keep going.'}
    ],
    w1:[
      {ar:'مش دي، بس قربت. الإجابة الصح تحت.',en:'Not that one, but you are close. The right answer is below.'},
      {ar:'لسه، ولا يهمك. بص على الإجابة الصح.',en:'Not yet, and that is fine. Look at the right answer.'},
      {ar:'مش صح المرة دي. الإجابة الصح ظاهرة تحت.',en:'Not right this time. The right answer is shown below.'}
    ],
    w2:[
      {ar:'تاني، بس إنت بتحاول وده المهم. شوف الإجابة الصح.',en:'Two tries, and trying is what counts. See the right answer.'},
      {ar:'قربت أكتر. الإجابة الصح تحت، واقراها بالراحة.',en:'Closer now. The right answer is below, read it slowly.'},
      {ar:'خد نفسك، الإجابة الصح تحت وهتفهمها.',en:'Take a breath, the right answer is below and it will click.'}
    ],
    w3:[
      {ar:'السؤال ده تقيل، ومفيش مشكلة. الإجابة الصح تحت، وجرّب اللي بعده.',en:'This one is hard, and that is okay. The right answer is below, then try the next.'},
      {ar:'محاولات كتير، بس إنت لسه مكمّل. شوف الإجابة الصح وجرّب اللي بعده.',en:'A few tries, and you are still going. See the right answer, then try the next one.'},
      {ar:'ولا يهمك خالص. الإجابة الصح تحت، والسؤال اللي بعده مستنيك.',en:'No worries at all. The right answer is below, and the next question is waiting.'}
    ]
  };
  var AUDIO=W.SAVANT_FB_AUDIO||{};   /* audio/fb/manifest.js fills this with the recorded voice */

  /* ---- run state: how many wrong / right in a row, kept across screens ---- */
  var KEY='savant_fb_run';
  function load(){
    var o=null; try{ o=JSON.parse(localStorage.getItem(KEY)||'null'); }catch(e){}
    if(!o||typeof o!=='object'||Date.now()-(o.t||0)>2*60*60*1000) o={w:0,c:0,t:Date.now(),last:{}};
    if(!o.last)o.last={};
    return o;
  }
  function save(o){ o.t=Date.now(); try{ localStorage.setItem(KEY,JSON.stringify(o)); }catch(e){} }
  function unitNow(){ try{ return new URLSearchParams(location.search).get('u')||''; }catch(e){ return ''; } }

  function pick(tier,o){
    var list=LINES[tier]||LINES.first, last=o.last[tier];
    var i=Math.floor(Math.random()*list.length);
    if(list.length>1&&i===last) i=(i+1)%list.length;
    o.last[tier]=i; save(o);
    return {tier:tier,idx:i,line:list[i]};
  }

  /* decide the case for this answer and remember it, so text and voice are the same line */
  var pending=null;
  function decide(ok){
    var o=load();
    if(o.unit&&o.unit!==unitNow()){ o.w=0; o.c=0; o.last={}; }
    o.unit=unitNow();
    var r;
    if(ok){
      if(o.w>0) r=pick('back',o);
      else r=pick('first',o);
      o.c=(o.c||0)+1; o.w=0;
    }else{
      o.w=(o.w||0)+1; o.c=0;
      r=pick(o.w===1?'w1':(o.w===2?'w2':'w3'),o);
    }
    save(o);
    pending={ok:ok,tier:r.tier,idx:r.idx,text:EN()?r.line.en:r.line.ar,ar:r.line.ar,at:Date.now()};
    return pending;
  }

  /* the on-screen phrase every question screen prints: now the tiered line */
  W.SVphrase=function(ok){
    try{ var p=decide(!!ok); return p.text; }catch(e){ return ok?'صح':'غلط'; }
  };

  /* ---- voice: the recorded platform voice when a clip exists, device voice otherwise ---- */
  var clip=null;
  function stopVoice(){
    try{ if(clip){ clip.pause(); clip.currentTime=0; clip=null; } }catch(e){}
    try{ W.savantVoice&&W.savantVoice.stop&&W.savantVoice.stop(); }catch(e){}
    try{ W.speechSynthesis&&W.speechSynthesis.cancel(); }catch(e){}
  }
  function speak(p){
    var src=(AUDIO[p.tier]&&AUDIO[p.tier][p.idx])||null;
    if(src){
      try{
        clip=new Audio(src); clip.preload='auto';
        var pr=clip.play();
        if(pr&&pr.catch) pr.catch(function(){ try{ W.savantSpeak&&W.savantSpeak(p.ar); }catch(e){} });
        return;
      }catch(e){}
    }
    try{ if(W.savantSpeak) W.savantSpeak(p.ar); }catch(e){}
  }

  /* every screen shows the same line it speaks, even the ones that only print the answer */
  function showLine(p){
    try{
      var scr=document.querySelector('.screen.on'); if(!scr)return;
      var m=scr.querySelector('#qmark,#tfmark,#flmark,#ormark,#wqmark,#esmark,.psmk');
      if(!m)return;
      /* one line only: the mark keeps its icon, and the old phrase is replaced, not stacked under */
      var s=m.querySelector('.fbline');
      if(!s){
        /* the correct answer and its reason are printed by the question screen itself:
           clearing them here is what left a wrong answer with a telling-off and nothing else */
        [].slice.call(m.childNodes).forEach(function(n){
          if(n.nodeType===3){ m.removeChild(n); return; }
          if(n.nodeType===1 && !/^(svg|img)$/i.test(n.tagName) && !/(^|\s)(fexp|fq|far)(\s|$)/.test(n.className||'')) m.removeChild(n);
        });
        s=document.createElement('span'); s.className='fbline';
        var keep=m.querySelector('.fexp');
        if(keep) m.insertBefore(s,keep); else m.appendChild(s);
      }
      if(s.textContent===p.text){ m.classList.add('on'); return; }
      s.textContent=p.text; m.classList.add('on');
      /* the reason sits under the line: bring the whole block into view so it is never half behind the next button */
      /* show the card without pushing the question itself off the top: scroll only as far as the
         stem stays on screen. scrollIntoView on the card was hiding what the child was asked. */
      try{
        var r=m.getBoundingClientRect(), vh=window.innerHeight||0;
        if(vh&&r.bottom>vh-96){
          var need=r.bottom-(vh-96);
          var stem=document.querySelector('#q .qline')||document.querySelector('#q .qtext');
          if(stem){
            var sr=stem.getBoundingClientRect();
            var room=Math.max(0, sr.top-64);
            need=Math.min(need, room);
          }
          if(need>0) window.scrollBy(0, need);
        }
      }catch(e){}
    }catch(e){}
  }

  /* ---- the big mark: instant, all grades ---- */
  var fxT=null;
  function fx(ok){
    var d=document.getElementById('sgFx');
    if(!d){
      d=document.createElement('div'); d.id='sgFx';
      d.innerHTML='<div class="wash"></div><div class="c"><svg viewBox="0 0 48 48"><path id="sgP" d=""/></svg></div>';
      document.body.appendChild(d);
    }
    var path=ok?'M13 25.5 21 33.5 36 16':'M16 16 32 32 M32 16 16 32';
    var p=d.querySelector('#sgP'); if(p)p.setAttribute('d',path);
    d.className=(ok?'ok':'no')+' show';
    /* restart the css animation even when two answers come quickly */
    var c=d.querySelector('.c'); if(c){ c.style.animation='none'; void c.offsetWidth; c.style.animation=''; }
    if(fxT)clearTimeout(fxT);
    fxT=setTimeout(function(){ d.className=''; }, 780);
  }

  /* ---- playFeedback: keep every side effect, replace the reaction ---- */
  W.playFeedback=function(kind,opts){
    opts=opts||{};
    var ok=(kind==='correct');
    try{
      var _u=new URLSearchParams(location.search).get('u');
      if(_u&&W.savantAns){
        var _q0=W.__curQ;
        var _k0=opts.key||(_q0?((_q0.ord!=null)?('q'+_q0.ord):('a'+(_q0.img||_q0.ans||''))):(W.ansKey?W.ansKey():''));
        if(_k0) W.savantAns.rec(_u,_k0,ok);
      }
      if(_u&&W.__savantHwRecord)setTimeout(W.__savantHwRecord,0);
    }catch(e){}
    try{
      var _p=new URLSearchParams(location.search),_q=W.__curQ;
      if(_p.get('ex')&&_q&&_q.ord&&W.savantExamAns){
        /* the server scores the exam from what the student actually picked. Sending the right answer
           (or «__no__») let the browser decide the score; every question screen now passes opts.pick. */
        var _pick=(opts&&opts.pick!=null)?String(opts.pick):null;
        W.savantExamAns(_q.ord, _pick!=null?_pick:(ok?String(_q.ans||''):'__no__'));
      }
    }catch(e){}
    var _es=document.getElementById('essay');
    if(_es&&_es.classList.contains('on')){ stopVoice(); return; }   /* writing is reviewed by Mr Basem, not graded here */
    var p=(pending&&pending.ok===ok&&(Date.now()-pending.at)<4000)?pending:decide(ok);
    showLine(p);
    stopVoice();
    speak(p);
    fx(ok);
    pending=null;
  };

  /* keep the audio from riding over the next question */
  document.addEventListener('click',function(e){
    var t=e.target;
    if(t&&t.closest&&t.closest('#qnext,#tfnext,#wnext,#wqnext,#pnext,#ornext,#flnext,#esnext,.wnext,#qback,.pback')) stopVoice();
  },true);

  /* ================= confirmation before an answer counts ================= */
  var SEL='#qopts > button, #practice .popts .po, #tfbtns .tfbtn, .psq .pso, #q .orow, #tf .tfrow, #picq .oqo, #word .wletter';
  var bypass=false, sel=null, bar=null;

  function barHost(el){
    var p=el.parentElement;
    if(p&&(p.id==='qopts'||p.classList.contains('popts')||p.classList.contains('psos')||p.id==='tfbtns'||p.classList.contains('opts'))) return p;
    return el;
  }
  function closeBar(){
    if(bar&&bar.parentNode) bar.parentNode.removeChild(bar);
    bar=null;
    if(sel){ sel.classList.remove('sg-sel'); sel=null; }
  }
  function openBar(el){
    if(sel===el) return;
    if(sel) sel.classList.remove('sg-sel');
    sel=el; el.classList.add('sg-sel');
    var host=barHost(el);
    if(bar&&bar.parentNode) bar.parentNode.removeChild(bar);
    bar=document.createElement('div');
    bar.className='sgbar'; bar.setAttribute('role','group');
    bar.innerHTML='<div class="sg-hint">'+(EN()?'Tap confirm when you are sure. You can change your choice.':'اختار وبعدين أكّد. تقدر تغيّر قبل التأكيد.')+'</div>'
      +'<button type="button" class="sg-ok">'+(EN()?'Confirm answer':'أكّد الإجابة')+'</button>'
      +'<button type="button" class="sg-no">'+(EN()?'Change':'غيّر')+'</button>';
    host.insertAdjacentElement('afterend',bar);
    bar.querySelector('.sg-no').addEventListener('click',function(ev){ ev.stopPropagation(); closeBar(); });
    bar.querySelector('.sg-ok').addEventListener('click',function(ev){
      ev.stopPropagation();
      var target=sel; closeBar();
      if(!target)return;
      bypass=true;
      try{ target.click(); }catch(e){} finally{ bypass=false; }
    });
    try{ bar.scrollIntoView({block:'nearest'}); }catch(e){}
  }
  W.savantAsk=function(fn){
    /* build-type screens (word, order, fill): the answer is assembled, then confirmed here */
    if(bar)return;
    bar=document.createElement('div');
    bar.className='sgbar fix'; bar.setAttribute('role','group');
    bar.innerHTML='<div class="sg-hint">'+(EN()?'Ready? Check it when you are sure.':'خلصت؟ دوس تأكيد عشان نحسبها.')+'</div>'
      +'<button type="button" class="sg-ok">'+(EN()?'Confirm answer':'أكّد الإجابة')+'</button>'
      +'<button type="button" class="sg-no">'+(EN()?'Back':'رجوع')+'</button>';
    var host=document.querySelector('.screen.on')||document.body;
    host.appendChild(bar);
    bar.querySelector('.sg-no').addEventListener('click',function(ev){ ev.stopPropagation(); closeBar(); });
    bar.querySelector('.sg-ok').addEventListener('click',function(ev){ ev.stopPropagation(); closeBar(); try{ fn(); }catch(e){} });
    try{ bar.scrollIntoView({block:'nearest'}); }catch(e){}
  };

  document.addEventListener('click',function(e){
    if(bypass) return;
    var t=e.target;
    if(!t||!t.closest) return;
    var el=t.closest(SEL);
    if(!el) return;
    if(el.disabled) return;
    if(el.closest('.sgbar')) return;
    if(el.classList.contains('sg-sel')&&bar) return;   /* same option tapped again: just confirm */
    e.preventDefault();
    e.stopImmediatePropagation();
    openBar(el);
  },true);
})();
