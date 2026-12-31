/* home: always open at the top (no restored scroll jump on mobile) */
(function(){if(!document.querySelector('.hero.onyx')||location.hash)return;try{history.scrollRestoration='manual'}catch(e){}
  window.scrollTo(0,0);window.addEventListener('load',function(){if(window.scrollY<window.innerHeight*1.5)window.scrollTo(0,0)});})();
(function(){
  var btn=document.getElementById('menuBtn'),nav=document.getElementById('mnav');
  if(btn&&nav){
    btn.addEventListener('click',function(){var open=nav.hidden;nav.hidden=!open;btn.setAttribute('aria-expanded',String(open));});
  }
  document.querySelectorAll('.add[data-soon]').forEach(function(b){b.addEventListener('click',function(){b.textContent='נעדכן אותך';b.disabled=true;});});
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
  var P={bino:{name:'Bino',vol:'230 מ״ל',cup:119,sleeve:79},camino:{name:'Camino',vol:'340 מ״ל',cup:129,sleeve:79}};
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
  var addB=document.querySelector('#cup .add'),stockEl=$('stock');
  function stock(){if(!window.HK||!stockEl)return;var h='fressko-'+size,c=$('colorName').textContent;
    HK.variants(h).then(function(vs){if(!vs)return;var v=vs.filter(function(x){return x.selectedOptions.some(function(s){return s.value===c})})[0];
      if(!v){stockEl.textContent='';return}
      var q=v.quantityAvailable;addB.disabled=!v.availableForSale;
      stockEl.textContent=!v.availableForSale?'אזל במלאי':(q!=null&&q<=3?(q===1?'נשארה אחרונה':'נשארו '+q+' אחרונות'):'');
      addB.textContent=v.availableForSale?'הוספה לסל':'אזל';var bi=$('backin');if(bi){bi.hidden=v.availableForSale;$('bi-cup').value='Fressko '+P[size].name+' · '+c;}});}
  var _r=render;render=function(){_r();stock();};
  if(addB)addB.addEventListener('click',function(){if(!window.HK)return;var p=P[size],q=Math.max(1,parseInt($('qty').value,10)||1),c=$('colorName').textContent;
    HK.add({h:'fressko-'+size,o:{'צבע':c},q:q,t:'כוס Fressko '+p.name,s:p.vol+' · '+c,p:p.cup});
    if(size==='camino'&&$('sleeve').checked){var sc=$('sleeveName').textContent;HK.add({h:'leather-sleeve',o:{'צבע':sc},q:q,t:'שרוול עור ל־Camino',s:sc,p:p.sleeve});}
    HK.open();});
  stock();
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

(function(){
  var TO='info@heshek.coffee';
  document.querySelectorAll('form.leadform').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();var m=f.querySelector('[aria-live]'),b=f.querySelector('button[type=submit]');
    var data={};new FormData(f).forEach(function(v,k){data[k]=v});
    if(!Object.keys(data).some(function(k){return k!=='_subject'&&String(data[k]).trim()})){m.textContent='כתבו לנו משהו קודם :)';return}
    data._subject=f.dataset.subject||'הודעה מהאתר של חשק';data._template='table';data._captcha='false';
    b.disabled=true;m.textContent='שולחים…';
    fetch('https://formsubmit.co/ajax/'+TO,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(data)})
      .then(function(r){return r.json()}).then(function(j){if(String(j.success)!=='true'&&j.success!==true)throw 0;f.reset();m.textContent='תודה! קיבלנו ונחזור אליכם בהקדם.'})
      .catch(function(){m.textContent='משהו לא עבד. אפשר לכתוב לנו ישירות ל־'+TO;}).then(function(){b.disabled=false});
  })});
})();

/* end-of-year promo popup: until Sat 2.1.2027 23:59 Israel time */
(function(){
  var END=Date.parse('2027-01-03T00:00:00+02:00');if(Date.now()>=END)return;
  var bar=document.getElementById('promoLine');if(bar)bar.hidden=false;
  if(/cups\.html/.test(location.pathname))return;
  try{if(localStorage.getItem('hk-promo-2026'))return}catch(e){}
  var d=document.createElement('div');d.className='promo-pop';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-labelledby','promoT');
  d.innerHTML='<div class="pp-card"><button type="button" class="pp-x" aria-label="סגירה">×</button><p class="pp-kick">🎆 מתנה לכבוד 2027 🎆</p><h2 id="promoT">קונים כוס של <bdi class="nb">Made By Fressko</bdi><br>ומקבלים שלישיית דריפ באגז מתנה</h2><p class="pp-sub">עד שבת 2.1 בחצות</p><a class="btn" href="cups.html">לכוסות</a></div>';
  function close(){d.remove();try{localStorage.setItem('hk-promo-2026','1')}catch(e){}}
  d.addEventListener('click',function(e){if(e.target===d||e.target.classList.contains('pp-x'))close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&document.body.contains(d))close()});
  setTimeout(function(){document.body.appendChild(d);d.querySelector('.pp-x').focus()},1200);
})();
