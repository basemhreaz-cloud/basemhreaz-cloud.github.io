/* Every wrong-answer card has to tell the child what was right and what it means.
   A tick alone says "you are wrong", not "this was the answer".
   This lives in its own file because an inline script's text is rewritten in the page
   (its digits become Arabic-Indic) and stops parsing. */
(function(){
  var W=window;

  /* A true/false question can be stored as type mcq, not only tf: the label follows the question,
     not the type. A vocabulary item whose answer happens to be the word "true" (a true hero) stays
     English - only a question whose whole option set is true/false, or whose stem says
     "True or False:", is a boolean question. */
  W.tfBoolQ=function(q,opts,t){
    try{
      if(String(t||'')==='tf')return true;   /* the tf type is a boolean question by definition */
      var o=(opts||[]).map(function(x){return String(x==null?'':x).trim().toLowerCase();});
      var set={}; o.forEach(function(x){set[x]=1;});
      var only=o.length>0&&o.every(function(x){return x==='true'||x==='false'||x==='-'||x==='';});
      if(only&&set['true']&&set['false'])return true;
      return /^true\s*or\s*false\s*[::]/i.test(String(q||''));
    }catch(e){return false;}
  };
  W.tfLabel=function(v,q,opts,t){
    var s=String(v==null?'':v).trim().toLowerCase();
    if(s!=='true'&&s!=='false')return v;
    if(!W.tfBoolQ(q,opts,t))return v;
    var en=(document.documentElement.lang==='en');
    if(s==='true')return en?'True':'صح';
    return en?'False':'غلط';
  };
  W.tfAr=function(txt){
    var t=String(txt==null?'':txt);
    var m=/^(true|false)\s*[::]\s*/i.exec(t);
    if(!m)return txt;
    var en=(document.documentElement.lang==='en');
    var w=(m[1].toLowerCase()==='true')?(en?'True':'صح'):(en?'False':'غلط');
    return w+': '+t.slice(m[0].length);
  };

  function ensure(){
    var m=document.querySelector('#q .wmark.on, #tfmark.on');
    if(!m) return;
    if(m.querySelector('.ansline')) return;
    if(m.querySelector('.fexp,.fq,.far')) return;
    var c=W.__curQ;
    if(!c||!c.ans) return;
    var d=document.createElement('div');
    d.className='far ansline';
    d.style.cssText='margin-top:8px;text-align:right;font-size:14px';
    /* a true/false answer is stored as the string 'true' or 'false'. An Arabic screen must read
       «صح» or «غلط»; only an English screen may see the English word. */
    var _a=(W.tfLabel?W.tfLabel(c.ans,c.q,c.opts,c.t):c.ans);
    d.innerHTML='الإجابة الصح: <b dir="ltr" lang="en" style="color:#4B2A8C;font-weight:800">'+_a+'</b>'
      +(c.ar?('<span style="display:block;color:#4B2A8C;margin-top:2px">معناها: '+(W.tfAr?W.tfAr(c.ar):c.ar)+'</span>'):'');
    m.appendChild(d);
  }
  try{ new MutationObserver(ensure).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class'],childList:true}); }catch(e){}
  document.addEventListener('click',function(){ Promise.resolve().then(ensure).then(function(){ setTimeout(ensure); }); },true);
  W.savantEnsureAnswer=ensure;
})();
