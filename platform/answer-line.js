/* Every wrong-answer card has to tell the child what was right and what it means.
   A tick alone says "you are wrong", not "this was the answer".
   This lives in its own file because an inline script's text is rewritten in the page
   (its digits become Arabic-Indic) and stops parsing. */
(function(){
  var W=window;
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
    var _a=c.ans;
    if(String(c.t||'')==='tf'){var _v=String(c.ans).toLowerCase();_a=(_v==='true')?'صح':((_v==='false')?'غلط':c.ans);}
    if(document.documentElement.lang==='en'&&String(c.t||'')==='tf'){var _v2=String(c.ans).toLowerCase();_a=(_v2==='true')?'True':((_v2==='false')?'False':c.ans);}
    d.innerHTML='الإجابة الصح: <b dir="ltr" lang="en" style="color:#4B2A8C;font-weight:800">'+_a+'</b>'
      +(c.ar?('<span style="display:block;color:#4B2A8C;margin-top:2px">معناها: '+c.ar+'</span>'):'');
    m.appendChild(d);
  }
  try{ new MutationObserver(ensure).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class'],childList:true}); }catch(e){}
  document.addEventListener('click',function(){ Promise.resolve().then(ensure).then(function(){ setTimeout(ensure); }); },true);
  W.savantEnsureAnswer=ensure;
})();
