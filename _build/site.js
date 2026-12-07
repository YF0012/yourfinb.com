(function(){
  'use strict';
  /* logo intro: first page of a visit only */
  var it=document.getElementById('intro');
  if(it){if(document.documentElement.classList.contains('seen')||matchMedia('(prefers-reduced-motion: reduce)').matches){it.remove()}else{try{sessionStorage.setItem('fb-intro','1')}catch(e){}var gone=false;var hide=function(){if(gone)return;gone=true;it.classList.add('out');setTimeout(function(){it.remove()},400)};setTimeout(hide,1700);it.addEventListener('click',hide)}}
  /* old single-page links (#about, #pricing...) -> new pages */
  if(location.pathname==='/'&&location.hash){
    var map={'#about':'/about/','#services':'/services/','#how':'/how-we-work/','#who':'/industries/','#contact':'/contact/','#faq':'/about/','#pricing':'/contact/','#blog':'/case-studies/'};
    var k=location.hash.split('/')[0];if(map[k])location.replace(map[k]);
  }

  /* desktop dropdowns */
  var dds=[].slice.call(document.querySelectorAll('[data-dd]'));
  function closeAll(except){dds.forEach(function(d){if(d!==except){d.classList.remove('open');d.querySelector('button').setAttribute('aria-expanded','false')}})}
  dds.forEach(function(d){
    var b=d.querySelector('button'),t;
    b.addEventListener('click',function(e){e.stopPropagation();var o=!d.classList.contains('open');closeAll(d);d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)});
    if(matchMedia('(hover:hover)').matches){
      d.addEventListener('mouseenter',function(){clearTimeout(t);closeAll(d);d.classList.add('open');b.setAttribute('aria-expanded','true')});
      d.addEventListener('mouseleave',function(){t=setTimeout(function(){d.classList.remove('open');b.setAttribute('aria-expanded','false')},180)});
    }
  });
  document.addEventListener('click',function(){closeAll()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll()});

  /* phone menu */
  var bg=document.querySelector('.burger'),mn=document.getElementById('mnav');
  if(bg&&mn){bg.addEventListener('click',function(){var o=!mn.classList.contains('open');mn.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu')})}

  /* reveal on scroll, staggered by position in its row */
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var rv=[].slice.call(document.querySelectorAll('.shead,.card,.step,.panel,.stats>div,.qa details,.results>div,.chips .chip,.split>*,.tbl-wrap,.calc,.quote,.faq>div:first-child'));
  if('IntersectionObserver' in window&&!reduce){
    rv.forEach(function(el){
      if(el.closest('.hero')||el.closest('.marquee'))return;
      var r=el.getBoundingClientRect();if(r.top<innerHeight*.92)return;
      var sib=[].slice.call(el.parentNode.children),i=Math.max(0,sib.indexOf(el));
      el.style.transitionDelay=Math.min(i%4,3)*0.09+'s';el.classList.add('rv');
    });
    var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
    rv.forEach(function(el){if(el.classList.contains('rv'))io.observe(el)});
    var so=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in-view');so.unobserve(x.target)}})},{threshold:.3});
    [].forEach.call(document.querySelectorAll('.steps'),function(s){so.observe(s)});
  }else{[].forEach.call(document.querySelectorAll('.steps'),function(s){s.classList.add('in-view')})}

  /* count-up numbers in stats */
  [].forEach.call(document.querySelectorAll('.stats b'),function(b){
    var m=b.textContent.match(/^(\D*)(\d+)(\D*)$/);if(!m||reduce||!('IntersectionObserver' in window))return;
    var to=+m[2];b.textContent=m[1]+'0'+m[3];
    var o=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;o.disconnect();var t0=performance.now();(function f(n){var k=Math.min(1,(n-t0)/1200),e=1-Math.pow(1-k,3);b.textContent=m[1]+Math.round(to*e)+m[3];if(k<1)requestAnimationFrame(f)})(t0)},{threshold:.6});o.observe(b);
  });


  /* client logos pop in when the strip appears */
  [].forEach.call(document.querySelectorAll('.clients'),function(c){
    [].forEach.call(c.querySelectorAll('.lg'),function(l,i){l.style.animationDelay=(Math.min(i,9)*0.07).toFixed(2)+'s'});
    if('IntersectionObserver' in window){var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){c.classList.add('in-view');o.disconnect()}},{threshold:.25});o.observe(c)}else c.classList.add('in-view');
  });
  /* cost calculator */
  [].forEach.call(document.querySelectorAll('[data-calc]'),function(c){
    function v(n){return c.querySelector('[data-in="'+n+'"]')}
    function o(n){return c.querySelector('[data-out="'+n+'"]')}
    function num(n){var x=parseFloat(v(n).value);return isFinite(x)&&x>0?x:0}
    function fmt(cur,x){return cur+(Math.round(x/100)*100).toLocaleString('en-US')}
    function run(){
      var p=Math.max(1,num('props')),cur=v('cur').value,s=num('salary'),t=num('tax')/100,r=num('recruit');
      var n=Math.ceil(p/40),loaded=s*(1+t);
      o('props').textContent=p;
      o('team').textContent=n+(n===1?' accountant':' accountants')+', salary, taxes, benefits and hiring';
      o('year').textContent=fmt(cur,n*(loaded+r));
      o('month').textContent=fmt(cur,n*loaded/12);
    }
    [].forEach.call(c.querySelectorAll('[data-in]'),function(i){i.addEventListener('input',run)});run();
  });

  /* contact form -> email app */
  var f=document.getElementById('enquiry');
  if(f){f.addEventListener('submit',function(e){
    e.preventDefault();var m=f.querySelector('.form-msg');
    if(!f.reportValidity()){return}
    var lines=[];[].forEach.call(f.elements,function(el){if(!el.name||el.type==='submit')return;if(el.type==='checkbox'){if(el.checked)lines.push(el.name+': yes');return}if(el.value)lines.push(el.name+': '+el.value)});
    location.href='mailto:info@yourfinb.com?subject='+encodeURIComponent('Accounting review request')+'&body='+encodeURIComponent(lines.join('\n'));
    if(m)m.textContent='Your email app is opening with your request ready to send.';
  })}
})();
