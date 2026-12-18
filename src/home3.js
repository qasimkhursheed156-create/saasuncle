(()=>{
const d=document,$=(s,r=d)=>r.querySelector(s),$$=(s,r=d)=>[...r.querySelectorAll(s)],live=$('#live');
const say=t=>{live.textContent='';setTimeout(()=>live.textContent=t,30)};

/* answer tabs */
const tabs=$$('[role=tab]'),pans=$$('[role=tabpanel]');let cur=0;
const pick=(i,user)=>{i=(i+tabs.length)%tabs.length;cur=i;
  tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1;pans[j].hidden=j!==i});
  if(user){const t=tabs[i],b=t.parentNode;b.scrollTo({left:t.offsetLeft-(b.clientWidth-t.offsetWidth)/2,behavior:'smooth'});history.replaceState(null,'','#'+pans[i].id)}};
tabs.forEach((t,i)=>{t.addEventListener('click',()=>pick(i,1));
  t.addEventListener('keydown',e=>{const k=e.key,n=k==='ArrowRight'?i+1:k==='ArrowLeft'?i-1:k==='Home'?0:k==='End'?tabs.length-1:null;
    if(n!==null){e.preventDefault();pick(n,1);tabs[cur].focus()}})});
const fromHash=()=>{const i=pans.findIndex(p=>'#'+p.id===location.hash);if(i>-1){pick(i);$('#answers').scrollIntoView()}};
fromHash();addEventListener('hashchange',fromHash);
const sw=$('[data-swipe]');let sx=0,sy=0;
sw.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
sw.addEventListener('touchend',e=>{if(e.target.closest('.tabs'))return;const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;
  if(Math.abs(dx)>56&&Math.abs(dx)>Math.abs(dy)*1.6)pick(cur+(dx<0?1:-1),1)},{passive:true});

/* live freshness */
$$('time[data-c]').forEach(t=>{const n=Math.floor((Date.now()-new Date(t.dateTime+'T00:00:00Z'))/864e5),s=t.parentNode;
  if(n<0)return;
  if(n>=90){s.classList.add('old');t.textContent='Stale. Last checked '+t.textContent.replace('Checked ','')}
  else{if(n>=30)s.classList.add('age');if(t.dataset.c==='0')return;const a=d.createElement('span');a.className='ago';a.textContent=n===0?'today':n===1?'yesterday':n+' days ago';s.append(a)}});

/* changelog filter */
const rows=$$('.chg li'),more=$('[data-more]'),fcs=$$('[data-f]');let f='all',open=false;
const paint=()=>{rows.forEach((r,i)=>{r.hidden=f==='all'?(!open&&i>3):r.dataset.k!==f});
  more.hidden=f!=='all'||rows.length<5;more.textContent=open?'Show fewer':'Show all '+rows.length+' changes';more.setAttribute('aria-expanded',open)};
fcs.forEach(b=>b.addEventListener('click',()=>{f=b.dataset.f;fcs.forEach(x=>x.setAttribute('aria-pressed',x===b));paint();
  say(rows.filter(r=>!r.hidden).length+' changes shown')}));
more.addEventListener('click',()=>{open=!open;paint()});
if(/^#c-/.test(location.hash))open=true;paint();
if(open){const t=$(location.hash);t&&t.scrollIntoView()}

/* copy link */
$$('[data-copy]').forEach(b=>b.addEventListener('click',()=>{const u=location.origin+'/'+b.dataset.copy,l=$('span',b),o=l&&l.textContent;
  (navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(()=>{say('Link copied');if(l){l.textContent='Copied';setTimeout(()=>l.textContent=o,1600)}},()=>prompt('Copy this link',u))}));

/* header: hide on the way down, show on the way up */
const hd=$('#hd');let y=scrollY,tick=0;
addEventListener('scroll',()=>{if(tick)return;tick=requestAnimationFrame(()=>{const n=scrollY;hd.classList.toggle('sc',n>8);
  if(Math.abs(n-y)>6){hd.classList.toggle('up',n>y&&n>160);y=n}tick=0})},{passive:true});
hd.addEventListener('focusin',()=>hd.classList.remove('up'));

/* reveal on scroll */
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  $$('[data-rv]').forEach(e=>io.observe(e))}else $$('[data-rv]').forEach(e=>e.classList.add('in'));

/* dialogs */
const sd=$('#sd'),md=$('#md'),sq=$('#sq'),sl=$('#sl'),IDX=__IDX__;let sel=0,res=[];
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const draw=()=>{const q=sq.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  res=(q.length?IDX.filter(r=>{const h=(r[0]+' '+r[1]+' '+r[3]).toLowerCase();return q.every(w=>h.includes(w))}):IDX.filter(r=>r[3]==='Guide')).slice(0,8);
  sel=Math.min(sel,Math.max(res.length-1,0));
  sl.innerHTML=res.length?res.map((r,i)=>'<li role="option" aria-selected="'+(i===sel)+'"><a href="'+r[2]+'"><b>'+esc(r[0])+'</b><span>'+esc(r[1])+'</span><i>'+r[3]+'</i></a></li>').join(''):'<li class="none">Uncle has no answer for that yet. Try a tool or plan name.</li>'};
const openS=()=>{md.open&&md.close();if(!sd.open){sd.showModal();sq.value='';sel=0;draw();sq.focus()}};
sq.addEventListener('input',()=>{sel=0;draw()});
sq.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+res.length)%(res.length||1);draw();const s=$('[aria-selected=true]',sl);s&&s.scrollIntoView({block:'nearest'})}
  else if(e.key==='Enter'&&res[sel]){e.preventDefault();go(res[sel][2])}});
const go=u=>{sd.close();location.href=u;if(u.startsWith('/#'))setTimeout(()=>{fromHash();if(/^#c-/.test(location.hash)){open=true;f='all';fcs.forEach(x=>x.setAttribute('aria-pressed',x.dataset.f==='all'));paint();const t=$(location.hash);t&&t.scrollIntoView()}},0)};
sl.addEventListener('click',e=>{const a=e.target.closest('a');if(a){e.preventDefault();go(a.getAttribute('href'))}});
$$('[data-search]').forEach(b=>b.addEventListener('click',openS));
$$('[data-menu]').forEach(b=>b.addEventListener('click',()=>md.showModal()));
[sd,md].forEach(g=>{g.addEventListener('click',e=>{if(e.target===g||e.target.closest('[data-close]')||e.target.closest('nav a,.btn'))g.close()})});
addEventListener('keydown',e=>{const t=e.target,typing=/INPUT|TEXTAREA|SELECT/.test(t.tagName)||t.isContentEditable;
  if((e.key==='/'&&!typing)||((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k')){e.preventDefault();openS()}});
})();
