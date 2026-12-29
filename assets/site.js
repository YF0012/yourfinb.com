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
    var subj='Consultation request: '+(d.get('Company name')||d.get('Name')||'');
    var mailto='mailto:info@yourfinb.com?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(lines.join('\n'));
    var t=document.getElementById('sent'),b=f.querySelector('button[type=submit]');
    var show=function(h){if(t){t.innerHTML=h;t.hidden=false}};
    if(d.get('_honey'))return;
    var data={_subject:subj,_template:'table',_captcha:'false',_replyto:d.get('Work email')||''};
    ['Name','Company name','Work email','Website','Number of properties','Number of entities','Accounting software','Expected timeline'].forEach(function(k){var v=d.get(k);if(v)data[k]=v});
    if(svc.length)data['Services required']=svc.join(', ');
    if(c)data['Current accounting challenges']=c;
    data['Sent from']=location.href;
    if(b){b.disabled=true;b.textContent='Sending\u2026'}
    var post=function(url,fd){var ac=window.AbortController?new AbortController():null,tm=setTimeout(function(){if(ac)ac.abort()},15000);
      return fetch(url,{method:'POST',headers:{'Accept':'application/json'},body:fd,signal:ac?ac.signal:undefined}).then(function(r){clearTimeout(tm);return r.json()},function(e){clearTimeout(tm);throw e})};
    var W3K='85c19a49-9efa-4715-97ad-f5a42560c537';// Web3Forms access key for info@yourfinb.com (public by design)
    var viaW3=function(){if(!W3K)return Promise.reject(0);var w={access_key:W3K,subject:subj,from_name:'YourFinB website',replyto:data._replyto,botcheck:''};
      Object.keys(data).forEach(function(k){if(k.charAt(0)!=='_')w[k]=data[k]});
      var fd=new FormData();Object.keys(w).forEach(function(k){fd.append(k,w[k])});
      return post('https://api.web3forms.com/submit',fd).then(function(j){if(!j.success)throw 0;return j})};
    var viaFS=function(){var fd=new FormData();Object.keys(data).forEach(function(k){fd.append(k,data[k])});
      return post('https://formsubmit.co/ajax/info@yourfinb.com',fd).then(function(j){if(String(j.success)!=='true')throw 0;return j})};
    viaW3().catch(viaFS).then(function(){
        f.reset();if(b){b.textContent='Request sent';}
        show('Thank you! Your request has been sent to our team. We will reply to '+(data._replyto||'you')+' within one business day.');
      }).catch(function(){
        if(b){b.disabled=false;b.textContent='Request consultation'}
        show('We could not send the form just now. <a class="ul" href="'+mailto+'">Click here to send it by email</a>, or write to <a class="ul" href="mailto:info@yourfinb.com">info@yourfinb.com</a>.');
      });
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
  // live US-India clock on the Home page
  var tz=document.getElementById('tzclock');
  if(tz){
    var IS=+tz.getAttribute('data-in-start'),IE=+tz.getAttribute('data-in-end'); // India team hours, IST, Mon-Fri
    var fmt=function(z,o){return new Intl.DateTimeFormat('en-US',Object.assign({timeZone:z},o))};
    var parts=function(z,d){var p={};fmt(z,{hour12:false,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',weekday:'short'}).formatToParts(d).forEach(function(x){p[x.type]=x.value});return p};
    var hm=function(h){h=((h%24)+24)%24;var hh=Math.floor(h),mm=Math.round((h-hh)*60);if(mm==60){hh=(hh+1)%24;mm=0}var ap=hh<12?'AM':'PM',h12=hh%12||12;return h12+(mm?':'+(mm<10?'0':'')+mm:'')+' '+ap};
    var track=tz.querySelector('.tzc-track'),now=tz.querySelector('.tzc-now'),st=tz.querySelector('.tzc-status'),you=tz.querySelector('.tzc-you');
    function offsetHours(z,d){var p=parts(z,d);var u=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour%24,+p.minute);return (u-Math.floor(d.getTime()/60000)*60000)/3600000}
    function band(a,b,cls){var out='';a=((a%24)+24)%24;b=((b%24)+24)%24;var seg=a<b?[[a,b]]:[[a,24],[0,b]];seg.forEach(function(s){out+='<i class="'+cls+'" style="left:'+(s[0]/24*100)+'%;width:'+((s[1]-s[0])/24*100)+'%"></i>'});return out}
    function tick(){
      var d=new Date();
      tz.querySelectorAll('[data-tz]').forEach(function(el){el.textContent=fmt(el.getAttribute('data-tz'),{hour:'numeric',minute:'2-digit'}).format(d)});
      tz.querySelectorAll('[data-day]').forEach(function(el){el.textContent=fmt(el.getAttribute('data-day'),{weekday:'long',month:'short',day:'numeric'}).format(d)});
      var diff=offsetHours('Asia/Kolkata',d)-offsetHours('America/New_York',d); // IST minus ET
      var inS=IS-diff,inE=IE-diff; // India hours expressed in ET
      var ov='',run=-1;for(var q=0;q<=96;q++){var h=q/4,inUS=h>=9&&h<17,ih2=((h+diff)%24+24)%24,inIN=ih2>=IS&&ih2<IE,both=q<96&&inUS&&inIN;
        if(both&&run<0)run=h;if(!both&&run>=0){ov+=band(run,h,'b-ov');run=-1}}
      track.innerHTML=band(9,17,'b-us')+band(inS,inE,'b-in')+ov;
      var e=parts('America/New_York',d);tz.setAttribute('data-ov',ov?'1':'0');now.style.left=((+e.hour%24)+(+e.minute)/60)/24*100+'%';
      var i=parts('Asia/Kolkata',d),ih=(+i.hour%24)+(+i.minute)/60,wk=['Sat','Sun'].indexOf(i.weekday)<0;
      var on=wk&&ih>=IS&&ih<IE;tz.classList.toggle('on',on);
      var wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(i.weekday),when;
      if(wk&&ih<IS)when='today';else if(wd>=1&&wd<=4)when='tomorrow';else when='on Monday';
      st.textContent=on?'Our team is at work right now':'Our team is offline · back '+when+' at '+hm(IS)+' IST ('+hm(inS)+' ET)';
      var me=Intl.DateTimeFormat().resolvedOptions().timeZone;
      you.textContent=(me&&me!=='America/New_York'&&me!=='Asia/Kolkata')?'Your time: '+fmt(me,{hour:'numeric',minute:'2-digit'}).format(d)+' ('+me.split('/').pop().replace(/_/g,' ')+')':'';
    }
    tick();setInterval(tick,15000);
  }
  // popup: once a week per visitor; after 25s, after reading 55% of the page, or when the mouse leaves towards the tab bar
  var pop=document.getElementById('pop');
  if(pop){
    var KEY='yfb-pop',WEEK=7*864e5,shown=false,last=null;
    var seen=function(){try{return Date.now()-(+localStorage.getItem(KEY)||0)<WEEK}catch(e){return true}};
    var mark=function(){try{localStorage.setItem(KEY,Date.now())}catch(e){}};
    var open=function(){if(shown||seen())return;shown=true;mark();last=document.activeElement;pop.hidden=false;
      requestAnimationFrame(function(){pop.classList.add('show')});document.body.style.overflow='hidden';setTimeout(function(){pop.querySelector('.pop-x').focus()},50)};
    var close=function(){pop.classList.remove('show');document.body.style.overflow='';setTimeout(function(){pop.hidden=true},350);if(last&&last.focus)last.focus()};
    pop.addEventListener('click',function(e){if(e.target===pop||e.target.closest('.pop-x,.pop-no'))close();else if(e.target.closest('[data-pop-go]'))setTimeout(close,100)});
    document.addEventListener('keydown',function(e){if(!pop.hidden&&e.key==='Escape')close();
      if(!pop.hidden&&e.key==='Tab'){var f=pop.querySelectorAll('a,button'),a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
    if(!seen()){
      setTimeout(open,25000);
      addEventListener('scroll',function(){var h=document.documentElement;if(h.scrollTop/(h.scrollHeight-innerHeight)>.55&&performance.now()>8000)open()},{passive:true});
      document.addEventListener('mouseout',function(e){if(!e.relatedTarget&&e.clientY<8&&performance.now()>6000)open()});
    }
  }
  // AI chat (answers from approved information; leads and transcripts emailed to the team)
  var wa=document.getElementById('wa');
  if(wa){
    var panel=document.getElementById('wa-panel'),wbtn=document.getElementById('wa-btn'),hint=document.getElementById('wa-hint');
    var log=document.getElementById('ai-log'),form=document.getElementById('ai-form'),lead=document.getElementById('ai-lead'),topics=panel.querySelector('.ai-topics')||{};
    var KEY='yfb-chat',msgs=[],busy=false,leadSent=false,sentCount=0,started=false;
    try{var saved=JSON.parse(sessionStorage.getItem(KEY)||'null');if(saved){msgs=saved.m||[];leadSent=!!saved.l;sentCount=saved.s||0;started=!!saved.st}}catch(e){}
    var save=function(){try{sessionStorage.setItem(KEY,JSON.stringify({m:msgs.slice(-30),l:leadSent,s:sentCount,st:started}))}catch(e){}};
    var esc=function(t){return t.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
    var fmt=function(t){return esc(t).replace(/(^|[\s(])(\/[a-z0-9\-\/]+\/)/g,'$1<a href="$2">$2</a>').replace(/([\w.+-]+@yourfinb\.com)/g,'<a href="mailto:$1">$1</a>').replace(/\n/g,'<br>')};
    var bubble=function(role,text,cls){var d=document.createElement('div');d.className='wa-msg '+(role==='user'?'me':'bot')+(cls?' '+cls:'');d.innerHTML=fmt(text);log.appendChild(d);log.scrollTop=log.scrollHeight;return d};
    var showLead=function(){if(leadSent)return;lead.hidden=false;log.scrollTop=log.scrollHeight;var i=lead.querySelector('[name=email]');if(matchMedia('(min-width:700px)').matches)setTimeout(function(){i.focus()},50)};
    msgs.forEach(function(m){bubble(m.role,m.content)});if(msgs.length)topics.hidden=true;
    var post=function(url,data){return fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data),keepalive:true})};
    var views=panel.querySelectorAll('.hc-view'),tabs=panel.querySelectorAll('.hc-tabs button');
    var go=function(v){views.forEach(function(x){x.hidden=x.getAttribute('data-view')!==v});tabs.forEach(function(t){t.classList.toggle('on',t.getAttribute('data-go')===v)});
      if(v==='chat'){log.scrollTop=log.scrollHeight;var i=form.querySelector('input');if(matchMedia('(min-width:700px)').matches)setTimeout(function(){i.focus()},50)}};
    panel.querySelectorAll('[data-go]').forEach(function(b){b.addEventListener('click',function(){go(b.getAttribute('data-go'))})});
    var hs=document.getElementById('hc-search');if(hs)hs.addEventListener('submit',function(e){e.preventDefault();var v=this.q.value;this.q.value='';if(v.trim())ask(v);else go('chat')});
    var ask=function(q){
      q=(q||'').trim();if(!q||busy)return;go('chat');busy=true;topics.hidden=true;
      msgs.push({role:'user',content:q});bubble('user',q);if(!started){started=true;post('/api/lead',{kind:'start',page:location.href,messages:msgs}).catch(function(){})}save();
      var typing=bubble('assistant','','typing');typing.innerHTML='<i></i><i></i><i></i>';
      post('/api/chat',{messages:msgs}).then(function(r){return r.json()}).then(function(d){
        typing.remove();var t=(d&&d.reply)||'Thank you for your message. Please share your email below, and one of our accountants will get back to you within one business day.';
        msgs.push({role:'assistant',content:t});bubble('assistant',t);save();if(d&&d.handoff)showLead();
      }).catch(function(){typing.remove();bubble('assistant','Thank you for your message. Please share your name and email below, and one of our accountants will get back to you within one business day.');showLead()})
      .then(function(){busy=false});
    };
    var setOpen=function(o){panel.hidden=!o;wa.classList.toggle('open',o);wbtn.setAttribute('aria-expanded',o);if(o){hint.hidden=true;go(msgs.length?'chat':'home')}};
    wbtn.addEventListener('click',function(){setOpen(panel.hidden)});
    panel.querySelectorAll('.wa-x').forEach(function(x){x.addEventListener('click',function(){setOpen(false);wbtn.focus()})});
    panel.querySelectorAll('.wa-opt').forEach(function(b){b.addEventListener('click',function(){ask(b.getAttribute('data-msg'))})});
    form.addEventListener('submit',function(e){e.preventDefault();var v=this.m.value;this.m.value='';ask(v)});
    panel.querySelector('.ai-person').addEventListener('click',function(){if(leadSent){bubble('assistant','Thanks, the team already has your details and will email you soon.');return}bubble('assistant','Of course. Please share your name and email below, and one of our accountants will get back to you within one business day.');showLead()});
    lead.querySelector('.ai-cancel').addEventListener('click',function(){lead.hidden=true});
    lead.addEventListener('submit',function(e){
      e.preventDefault();var f=this,err=f.querySelector('.ai-err'),em=f.email.value.trim();
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)){err.textContent='Please enter a valid email address.';err.hidden=false;return}
      err.hidden=true;var b=f.querySelector('.ai-send-lead');b.disabled=true;b.textContent='Sending...';
      post('/api/lead',{kind:'lead',name:f.name.value,email:em,company:f.company.value,website:f.website.value,page:location.href,messages:msgs})
      .then(function(r){if(!r.ok)throw 0;leadSent=true;sentCount=msgs.length;save();f.hidden=true;bubble('assistant','Thank you! The team has your details and will email you at '+em+', usually within one business day.')})
      .catch(function(){err.textContent='We could not send your details just now. Please email us at info@yourfinb.com.';err.hidden=false})
      .then(function(){b.disabled=false;b.textContent='Send to the team'});
    });
    // send the conversation to the team when the visitor leaves, if there is something new and no lead was sent
    var flush=function(){if(leadSent||msgs.length<=sentCount||!msgs.some(function(m){return m.role==='user'}))return;
      try{navigator.sendBeacon('/api/lead',new Blob([JSON.stringify({kind:'transcript',page:location.href,messages:msgs})],{type:'application/json'}));sentCount=msgs.length;save()}catch(e){}};
    document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden')flush()});
    window.addEventListener('pagehide',flush);
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!panel.hidden)setOpen(false)});
    try{if(!sessionStorage.getItem('yfb-wa-hint')){setTimeout(function(){if(panel.hidden){hint.hidden=false;sessionStorage.setItem('yfb-wa-hint','1');setTimeout(function(){hint.hidden=true},7000)}},9000)}}catch(e){}
  }

  // office gallery lightbox
  var lb=document.getElementById('og-lb');
  if(lb){var items=[].slice.call(document.querySelectorAll('.og-b')),idx=0,li=lb.querySelector('img'),lc=lb.querySelector('figcaption'),last=null;
    var show=function(i){idx=(i+items.length)%items.length;var b=items[idx];li.src=b.getAttribute('data-full');li.alt=b.getAttribute('data-cap');lc.textContent=b.getAttribute('data-cap')};
    var close=function(){lb.hidden=true;document.body.style.overflow='';if(last)last.focus()};
    items.forEach(function(b,i){b.addEventListener('click',function(){last=b;show(i);lb.hidden=false;document.body.style.overflow='hidden';lb.querySelector('.og-x').focus()})});
    lb.querySelector('.og-x').addEventListener('click',close);
    lb.querySelector('.og-prev').addEventListener('click',function(){show(idx-1)});
    lb.querySelector('.og-next').addEventListener('click',function(){show(idx+1)});
    lb.addEventListener('click',function(e){if(e.target===lb)close()});
    document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft')show(idx-1);else if(e.key==='ArrowRight')show(idx+1)});
  }
})();
