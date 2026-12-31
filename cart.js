/* חשק: סל קניות שמתחבר לקופה של Shopify (Storefront API) */
(function(){
  var CFG={shop:'byba1n-vd.myshopify.com',token:'f70b27f90aa77a5855a105680ea98b87',api:'2026-04'};   // shop: xxx.myshopify.com · token: Headless public access token
  var KEY='hk-cart',cart=[];
  try{cart=JSON.parse(localStorage.getItem(KEY)||'[]')||[]}catch(e){cart=[]}
  function save(){try{localStorage.setItem(KEY,JSON.stringify(cart))}catch(e){}}
  function $(id){return document.getElementById(id)}
  function money(n){return '₪'+(Math.round(n*100)/100).toLocaleString('he-IL')}
  function same(a,b){return a.h===b.h&&JSON.stringify(a.o)===JSON.stringify(b.o)}

  /* ---------- drawer ---------- */
  var d=document.createElement('div');d.id='drawer';d.hidden=true;
  d.innerHTML='<div class="dr-back" data-close></div><aside class="dr" role="dialog" aria-modal="true" aria-labelledby="drH">'+
    '<div class="dr-head"><h2 id="drH">הסל שלך</h2><button type="button" class="dr-x" data-close aria-label="סגירה">×</button></div>'+
    '<ul class="dr-list" id="drList"></ul><p class="dr-empty" id="drEmpty">הסל עוד ריק.</p>'+
    '<div class="dr-foot" id="drFoot"><div class="dr-sum"><span>סה״כ</span><b id="drTotal"></b></div>'+
    '<p class="dr-note">משלוח לנקודת איסוף ₪25 · חינם מעל ₪200 · איסוף חינם מברד אנד ברקפסט, רעננה</p>'+
    '<p class="dr-note dr-pay">התשלום כרגע ב־Bit או ב־PayBox: אחרי ההזמנה נשלח לכם קישור. בקרוב גם כרטיס אשראי, Apple Pay ו־Google Pay.</p><button type="button" class="btn dr-go" id="drGo">לקופה</button><p class="dr-msg" id="drMsg" aria-live="polite"></p></div></aside>';
  document.body.appendChild(d);
  var last=null;function open(){last=document.activeElement;render();d.hidden=false;document.documentElement.classList.add('noscroll');var x=d.querySelector('.dr-x');x&&x.focus()}
  function close(){d.hidden=true;document.documentElement.classList.remove('noscroll');if(last&&last.focus)last.focus()}
  d.addEventListener('keydown',function(e){if(e.key!=='Tab')return;var f=[].filter.call(d.querySelectorAll('button,a[href],input'),function(x){return x.offsetParent});if(!f.length)return;var a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}});
  d.addEventListener('click',function(e){if(e.target.hasAttribute('data-close'))close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!d.hidden)close()});
  var cb=$('cart');if(cb)cb.addEventListener('click',open);

  function badge(){var c=$('count');if(!c)return;var n=cart.reduce(function(s,x){return s+x.q},0);c.textContent=n;if(n)c.removeAttribute('data-zero');else c.setAttribute('data-zero','')}
  function render(){
    var L=$('drList');L.innerHTML='';var tot=0;
    cart.forEach(function(x,i){tot+=x.p*x.q;
      var li=document.createElement('li');
      li.innerHTML='<div class="dr-t"><b></b><small></small></div><div class="dr-q"><button type="button" data-i="'+i+'" data-d="1" aria-label="עוד אחד">+</button><span>'+x.q+'</span><button type="button" data-i="'+i+'" data-d="-1" aria-label="אחד פחות">−</button></div><span class="dr-p">'+money(x.p*x.q)+'</span>';
      li.querySelector('b').textContent=x.t;li.querySelector('small').textContent=x.s||'';L.appendChild(li)});
    $('drTotal').textContent=money(tot);$('drEmpty').hidden=!!cart.length;$('drFoot').hidden=!cart.length;$('drMsg').textContent='';
  }
  $('drList').addEventListener('click',function(e){var b=e.target.closest('[data-i]');if(!b)return;var i=+b.getAttribute('data-i');
    cart[i].q+=+b.getAttribute('data-d');if(cart[i].q<1)cart.splice(i,1);save();badge();render()});

  /* item: {h:handle, o:{option:value}, q, t:title, s:subtitle, p:price} */
  function add(item){var f=cart.filter(function(x){return same(x,item)})[0];if(f)f.q+=item.q;else cart.push(item);save();badge()}
  window.HK={add:add,open:open,cfg:CFG,variants:variants};

  /* ---------- Shopify ---------- */
  function gql(q,v){return fetch('https://'+CFG.shop+'/api/'+CFG.api+'/graphql.json',{method:'POST',
    headers:{'Content-Type':'application/json','X-Shopify-Storefront-Access-Token':CFG.token},body:JSON.stringify({query:q,variables:v||{}})})
    .then(function(r){return r.json()}).then(function(j){if(j.errors)throw new Error(j.errors[0].message);return j.data})}
  var vcache={};
  function variants(h){if(!CFG.shop)return Promise.resolve(null);
    if(!vcache[h])vcache[h]=gql('query($h:String!){product(handle:$h){variants(first:100){nodes{id availableForSale quantityAvailable selectedOptions{name value}}}}}',{h:h})
      .then(function(d){return d.product?d.product.variants.nodes:[]})
      .catch(function(){return gql('query($h:String!){product(handle:$h){variants(first:100){nodes{id availableForSale selectedOptions{name value}}}}}',{h:h}).then(function(d){return d.product?d.product.variants.nodes:[]})});
    return vcache[h]}
  function pick(vs,o){return vs.filter(function(v){return v.selectedOptions.every(function(s){return !(s.name in o)||o[s.name]===s.value})})[0]}

  $('drGo').addEventListener('click',function(){
    var m=$('drMsg'),b=$('drGo');
    if(!CFG.shop||!CFG.token){m.textContent='הקופה נפתחת ממש בקרוב. בינתיים אפשר להזמין בווטסאפ או במייל.';return}
    b.disabled=true;m.textContent='מעבירים לקופה…';
    var hs=cart.map(function(x){return x.h}).filter(function(h,i,a){return a.indexOf(h)===i});
    Promise.all(hs.map(variants)).then(function(all){
      var M={};hs.forEach(function(h,i){M[h]=all[i]||[]});var lines=[],miss=[];
      cart.forEach(function(x){var v=pick(M[x.h],x.o);if(v&&v.availableForSale)lines.push({merchandiseId:v.id,quantity:x.q});else miss.push(x.t+(x.s?' · '+x.s:''))});
      if(miss.length)throw new Error('אזל מהמלאי: '+miss.join(', '));
      return gql('mutation($l:[CartLineInput!]!){cartCreate(input:{lines:$l}){cart{checkoutUrl} userErrors{message}}}',{l:lines})})
    .then(function(d){var c=d.cartCreate;if(c.userErrors&&c.userErrors.length)throw new Error(c.userErrors[0].message);location.href=c.cart.checkoutUrl})
    .catch(function(e){b.disabled=false;m.textContent=e.message&&/אזל/.test(e.message)?e.message:'משהו לא עבד. נסו שוב, או כתבו לנו בווטסאפ.'})
  });

  /* ---------- generic add buttons: data-handle / data-opt / data-title / data-price ---------- */
  document.querySelectorAll('[data-handle]').forEach(function(b){b.addEventListener('click',function(){
    var o={};if(b.dataset.opt){var p=b.dataset.opt.split('=');o[p[0]]=p[1]}
    var qi=b.dataset.qty&&$(b.dataset.qty),q=Math.max(1,parseInt(qi&&qi.value,10)||1);
    if(b.dataset.radio){var r=document.querySelector('input[name='+b.dataset.radio+']:checked');if(r){var pp=r.dataset.opt.split('=');o={};o[pp[0]]=pp[1];b.dataset.price=r.dataset.price;b.dataset.sub=r.dataset.sub}}
    add({h:b.dataset.handle,o:o,q:q,t:b.dataset.title,s:b.dataset.sub||'',p:+b.dataset.price});
    var t=b.textContent;b.textContent='נוסף ✓';setTimeout(function(){b.textContent=t},1500);toast(b.dataset.title+(b.dataset.sub?' · '+b.dataset.sub:''));
  })});
  function toast(name){var el=document.getElementById('hkToast');if(!el){el=document.createElement('div');el.id='hkToast';el.className='hk-toast';el.setAttribute('role','status');el.setAttribute('aria-live','polite');document.body.appendChild(el);}
    el.innerHTML='<span>✓ נוסף לסל: <b></b></span><button type="button">לסל ולתשלום</button>';el.querySelector('b').textContent=name;
    el.querySelector('button').onclick=function(){el.classList.remove('on');open();};
    el.classList.add('on');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('on')},4000);
    var bd=$('count');if(bd){bd.classList.remove('bump');void bd.offsetWidth;bd.classList.add('bump');}}
  badge();
})();
