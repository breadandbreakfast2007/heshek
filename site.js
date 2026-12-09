(function(){
  var btn=document.getElementById('menuBtn'),nav=document.getElementById('mnav');
  if(btn&&nav){
    btn.addEventListener('click',function(){var open=nav.hidden;nav.hidden=!open;btn.setAttribute('aria-expanded',String(open));});
  }
  var n=0,count=document.getElementById('count');if(count)count.setAttribute('data-zero','');
  document.querySelectorAll('.add').forEach(function(b){b.addEventListener('click',function(){
    if(b.hasAttribute('data-soon')){b.textContent='נעדכן אותך';b.disabled=true;return;}
    n+=parseInt((document.getElementById('qty')||{}).value||1,10)||1;if(count){count.textContent=n;count.removeAttribute('data-zero');}
    var t=b.textContent;b.textContent='נוסף ✓';setTimeout(function(){b.textContent=t;},1200);
  });});
  var f=document.getElementById('bizform');
  if(f)f.addEventListener('submit',function(e){
    e.preventDefault();document.getElementById('formmsg').textContent='זו גרסת בדיקה. הטופס עוד לא שולח.';
  });
  document.querySelectorAll('[data-filter]').forEach(function(c){c.addEventListener('click',function(){
    var v=c.getAttribute('data-filter');
    document.querySelectorAll('[data-filter]').forEach(function(x){x.setAttribute('aria-pressed',String(x===c));});
    document.querySelectorAll('[data-cat]').forEach(function(card){card.hidden=!(v==='all'||card.getAttribute('data-cat')===v);});
  });});
  var q=document.getElementById('qty');
  document.querySelectorAll('[data-step]').forEach(function(b){b.addEventListener('click',function(){
    q.value=Math.max(1,(parseInt(q.value,10)||1)+parseInt(b.getAttribute('data-step'),10));
  });});
})();
(function(){
  if(!('IntersectionObserver' in window))return;
  var els=document.querySelectorAll('section .prose, section blockquote');
  document.documentElement.classList.add('js');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(el){el.classList.add('reveal');io.observe(el);});
})();
(function(){
  var img=document.getElementById('cupImg');if(!img)return;
  var P={bino:{name:'Bino',vol:'230 מ״ל',cup:109,sleeve:60},camino:{name:'Camino',vol:'340 מ״ל',cup:129,sleeve:60}};
  var size='bino',color='oat',lastKey='',NOFL=[],NOIN=[],LIFE={breezy:2,espresso:2,coal:1,denim:1,limoncello:1,frost:1,oat:1,peachy:1};
  var $=function(id){return document.getElementById(id);};
  (function(){var tr=$('galTrack'),g=$('gal');
    function idx(){return Math.round(Math.abs(tr.scrollLeft)/tr.clientWidth);}
    tr.addEventListener('scroll',function(){var i=idx();[].forEach.call($('galDots').children,function(d,k){d.className=k===i?'on':'';});},{passive:true});
    function go(d){var n=tr.children.length,i=Math.min(n-1,Math.max(0,idx()+d));tr.scrollTo({left:(getComputedStyle(tr).direction==='rtl'?-1:1)*i*tr.clientWidth,behavior:'smooth'});}
    g.querySelector('.next').addEventListener('click',function(){go(1)});g.querySelector('.prev').addEventListener('click',function(){go(-1)});})();
  function render(){
    var p=P[size];
    var cn=$('colorName').textContent;
    var sl=size==='camino'&&$('sleeve').checked;
    var key=size+'|'+color+'|'+sl;
    if(key!==lastKey){lastKey=key;
      var k=size+'-'+color,S=[['img/cups/box-'+k+'.webp','כוס Fressko '+p.name+' בצבע '+cn+' עם הגליל שלה',1]];
      if(NOIN.indexOf(k)<0)S.push(k==='camino-oat'?['img/cups/in-camino-oat.jpg','הציפוי הקרמי בתוך הכוס',0]:['img/cups/in-'+k+'.webp','הציפוי הקרמי בתוך הכוס',1]);
      if(NOFL.indexOf(k)<0)S.push(['img/cups/fl-'+k+'.webp',p.name+' בצבע '+cn+' מזווית אחרת',1]);
      S.push(['img/cups/lid-'+color+'.jpg','המכסה של Fressko מלמעלה',0]);
      for(var l=1;l<=(LIFE[color]||0);l++)S.push(['img/cups/life-'+color+'-'+l+'.jpg','כוס Fressko בצבע '+cn+' בשימוש',0]);
      if(sl)S.push(['img/cups/sleeve-oat.jpg','כוס עם שרוול עור',0]);
      var tr=$('galTrack');tr.innerHTML='';$('galDots').innerHTML='';
      S.forEach(function(x,i){var im=document.createElement('img');im.src=x[0];im.alt=x[1];if(x[2])im.className='pk';if(i)im.loading='lazy';if(!i){im.id='cupImg';img=im;}tr.appendChild(im);
        var d=document.createElement('span');if(!i)d.className='on';$('galDots').appendChild(d);});
      tr.scrollTo({left:0});
    }
    $('cupName').textContent=p.name;$('cupSub').textContent=p.vol+' · ציפוי קרמי פנימי';$('factVol').textContent=p.vol;
    $('sleevePrice').textContent=p.sleeve;
    var cam=size==='camino';$('sleeveBox').hidden=!cam;$('sleeveNote').hidden=cam;if(!cam)$('sleeve').checked=false;
    $('sleeveCols').hidden=!$('sleeve').checked;
    $('cupTotal').textContent=p.cup+($('sleeve').checked?p.sleeve:0);
  }
  document.querySelectorAll('input[name=cupsize]').forEach(function(r){r.addEventListener('change',function(){size=r.value;render();});});
  document.querySelectorAll('.swatches [data-color]').forEach(function(b){b.addEventListener('click',function(){
    document.querySelectorAll('.swatches [data-color]').forEach(function(x){x.setAttribute('aria-checked',String(x===b));});
    color=b.getAttribute('data-color');$('colorName').textContent=b.getAttribute('data-name');render();
  });});
  $('sleeve').addEventListener('change',render);
  document.querySelectorAll('[data-sleeve]').forEach(function(b){b.addEventListener('click',function(){
    document.querySelectorAll('[data-sleeve]').forEach(function(x){x.setAttribute('aria-checked',x===b?'true':'false')});
    $('sleeveName').textContent=b.getAttribute('data-sleeve');});});
  function fromHash(){var h=location.hash.replace('#','');if(P[h]){size=h;var r=document.querySelector('input[name=cupsize][value='+h+']');if(r)r.checked=true;render();
    var c=document.getElementById('cup');if(c)setTimeout(function(){c.scrollIntoView({block:'start'});},30);}}
  window.addEventListener('hashchange',fromHash);fromHash();render();
  document.querySelectorAll('.boxes .box').forEach(function(bx){bx.addEventListener('click',function(){
    size=bx.getAttribute('data-size');var r=document.querySelector('input[name=cupsize][value='+size+']');if(r)r.checked=true;
    var sw=document.querySelector('.swatches [data-color='+bx.getAttribute('data-color')+']');if(sw)sw.click();else render();
    document.getElementById('cup').scrollIntoView({behavior:'smooth',block:'start'});});});
  document.querySelectorAll('a[href="#bino"],a[href="#camino"]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();
    var h=a.getAttribute('href');if(location.hash!==h)history.replaceState(null,'',h);fromHash();});});
})();
(function(){
  var v=document.querySelector('.vidhero.light video'),c=document.querySelector('.vcap');if(!v||!c)return;
  var s=c.querySelector('span'),cur='';
  var C=[[3.0,4.8,'זוכת פרסים · עוצבה באוסטרליה'],[6.3,8.4,'שומרת חום עד 3 שעות'],[8.8,10.6,'לא נוזלת. בכלל.'],[12.5,14.2,'פשוט כוס הקפה הרב־פעמית הכי טובה בעולם']];
  v.addEventListener('timeupdate',function(){var t=v.currentTime,txt='';for(var i=0;i<C.length;i++)if(t>=C[i][0]&&t<C[i][1])txt=C[i][2];
    if(txt!==cur){cur=txt;if(txt){s.textContent=txt;c.classList.add('on')}else c.classList.remove('on')}});
})();

(function(){var h=document.querySelector('.hero.onyx');if(!h)return;
  function set(){var t=h.getBoundingClientRect().top+window.scrollY;document.documentElement.style.setProperty('--hdr',t+'px');}
  set();window.addEventListener('resize',set);})();
