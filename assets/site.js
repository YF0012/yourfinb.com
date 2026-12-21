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
})();
