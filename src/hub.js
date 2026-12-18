(()=>{
const d=document,$=(s,r=d)=>r.querySelector(s),$$=(s,r=d)=>[...r.querySelectorAll(s)];
$$('time[data-c]').forEach(t=>{const n=Math.floor((Date.now()-new Date(t.dateTime+'T00:00:00Z'))/864e5),s=t.parentNode;
  if(n<0)return;
  if(n>=90){s.classList.add('old');t.textContent='Stale. Last checked '+t.textContent.replace('Checked ','')}
  else{if(n>=30)s.classList.add('age');if(t.dataset.c==='0')return;const a=d.createElement('span');a.className='ago';a.textContent=n===0?'today':n===1?'yesterday':n+' days ago';s.append(a)}});
const hd=$('#hd');let y=scrollY,tick=0;
addEventListener('scroll',()=>{if(tick)return;tick=requestAnimationFrame(()=>{const n=scrollY;hd.classList.toggle('sc',n>8);
  if(Math.abs(n-y)>6){hd.classList.toggle('up',n>y&&n>160);y=n}tick=0})},{passive:true});
hd.addEventListener('focusin',()=>hd.classList.remove('up'));
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  $$('[data-rv]').forEach(e=>io.observe(e))}else $$('[data-rv]').forEach(e=>e.classList.add('in'));
const sd=$('#sd'),md=$('#md'),sq=$('#sq'),sl=$('#sl'),IDX=__IDX__;let sel=0,res=[];
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const draw=()=>{const q=sq.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  res=(q.length?IDX.filter(r=>{const h=(r[0]+' '+r[1]+' '+r[3]).toLowerCase();return q.every(w=>h.includes(w))}):IDX.filter(r=>r[3]==='Guide')).slice(0,8);
  sel=Math.min(sel,Math.max(res.length-1,0));
  sl.innerHTML=res.length?res.map((r,i)=>'<li role="option" aria-selected="'+(i===sel)+'"><a href="'+r[2]+'"><b>'+esc(r[0])+'</b><span>'+esc(r[1])+'</span><i>'+r[3]+'</i></a></li>').join(''):'<li class="none">Uncle has no answer for that yet. Try a tool or plan name.</li>'};
const openS=()=>{md.open&&md.close();if(!sd.open){sd.showModal();sq.value='';sel=0;draw();sq.focus()}};
sq.addEventListener('input',()=>{sel=0;draw()});
sq.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+res.length)%(res.length||1);draw();const s=$('[aria-selected=true]',sl);s&&s.scrollIntoView({block:'nearest'})}
  else if(e.key==='Enter'&&res[sel]){e.preventDefault();location.href=res[sel][2]}});
$$('[data-search]').forEach(b=>b.addEventListener('click',openS));
$$('[data-menu]').forEach(b=>b.addEventListener('click',()=>md.showModal()));
[sd,md].forEach(g=>{g.addEventListener('click',e=>{if(e.target===g||e.target.closest('[data-close]')||e.target.closest('nav a,.btn'))g.close()})});
addEventListener('keydown',e=>{const t=e.target,typing=/INPUT|TEXTAREA|SELECT/.test(t.tagName)||t.isContentEditable;
  if((e.key==='/'&&!typing)||((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k')){e.preventDefault();openS()}});
})();
