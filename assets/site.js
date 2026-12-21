(function(){
  var b=document.querySelector('.burger'),m=document.getElementById('mnav');
  if(b&&m)b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  document.querySelectorAll('[data-dd]>button').forEach(function(x){
    x.addEventListener('click',function(ev){ev.stopPropagation();var d=x.parentNode,o=!d.classList.contains('open');
      document.querySelectorAll('[data-dd]').forEach(function(y){y.classList.remove('open');y.firstChild.setAttribute('aria-expanded','false')});
      if(o){d.classList.add('open');x.setAttribute('aria-expanded','true')}});
  });
  document.addEventListener('click',function(){document.querySelectorAll('[data-dd].open').forEach(function(y){y.classList.remove('open')})});
  var f=document.getElementById('enquiry');
  if(f)f.addEventListener('submit',function(ev){
    ev.preventDefault();var d=new FormData(f),lines=[],svc=d.getAll('services');
    ['Name','Company name','Work email','Website','Number of properties','Number of entities','Accounting software','Expected timeline'].forEach(function(k){
      var v=d.get(k);if(v)lines.push(k+': '+v)});
    if(svc.length)lines.push('Services required: '+svc.join(', '));
    var c=d.get('Current accounting challenges');if(c)lines.push('','Current accounting challenges:',c);
    location.href='mailto:info@yourfinb.com?subject='+encodeURIComponent('Consultation request: '+(d.get('Company name')||d.get('Name')||''))+'&body='+encodeURIComponent(lines.join('\n'));
    var t=document.getElementById('sent');if(t)t.hidden=false;
  });
  // scroll reveal
  if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
    var GRID='.cards,.team4,.plans,.steps,.rg,.dash,.groups,.rows,.links,.rel,.sw-list,.why,.facts,.two,.fgrid,.checks,.proj';
    var els=document.querySelectorAll('main section:not(.hero):not(.hhero) .wrap>*,main .art>*,'+GRID.split(',').map(function(g){return 'main section:not(.hero):not(.hhero) '+g+'>*'}).join(','));
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    Array.prototype.forEach.call(els,function(el){
      if(el.matches(GRID)||el.closest('.ftr,form')||el.tagName==='SCRIPT')return;
      var p=el.parentNode,i=0,s=el;while((s=s.previousElementSibling))if(s.classList.contains('rv'))i++;
      el.classList.add('rv');el.style.setProperty('--d',Math.min(i,6)*90+'ms');io.observe(el);
    });
    // safety net: anything already scrolled past (fast scroll, jump links) is shown at once
    var tk=0;function sweep(){tk=0;var h=innerHeight;document.querySelectorAll('.rv:not(.in)').forEach(function(el){if(el.getBoundingClientRect().top<h){el.classList.add('in');io.unobserve(el)}})}
    addEventListener('scroll',function(){if(!tk)tk=requestAnimationFrame(sweep)},{passive:true});addEventListener('resize',sweep);
  }
})();
