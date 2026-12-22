(()=>{
const d=document,$=(s,r=d)=>r.querySelector(s),$$=(s,r=d)=>[...r.querySelectorAll(s)];
const st={get:k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set:(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const key=location.pathname,money=n=>'$'+Math.round(n).toLocaleString('en-US'),nb='\u00a0';
/* progress, current section, phone bar */
const pg=$('#pg'),art=$('.prose'),hs=$$('.prose h2[id]'),rail=$$('.rail a'),sheet=$$('.tdi a'),rb=$('#rb'),rbt=$('#rb span'),rbp=$('#rb b');let cur=-1,tk=0;
const upd=()=>{tk=0;const r=art.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight*.6)));
  pg.style.transform='scaleX('+p+')';
  let i=-1;hs.forEach((h,j)=>{if(h.getBoundingClientRect().top<140)i=j});
  if(i!==cur){cur=i;[rail,sheet].forEach(l=>l.forEach((a,j)=>j===i?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')));
    rbt.textContent=i<0?'On this page':hs[i].firstChild.textContent;const a=rail[i];a&&a.scrollIntoView({block:'nearest'})}
  rbp.textContent=Math.round(p*100)+'%';rb.classList.toggle('off',r.top>-200||r.bottom<innerHeight*.6)};
addEventListener('scroll',()=>{tk||(tk=requestAnimationFrame(upd))},{passive:true});addEventListener('resize',upd);upd();
const td=$('#td');rb.addEventListener('click',()=>td.showModal());
td.addEventListener('click',e=>{if(e.target===td||e.target.closest('a,[data-close]'))td.close()});
/* copy and share */
const copy=(u,b)=>{const l=$('span',b),o=l&&l.textContent;(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(()=>{if(l){l.textContent='Copied';setTimeout(()=>l.textContent=o,1600)}else{b.style.color='#0A0B0F';setTimeout(()=>b.style.color='',1200)}},()=>prompt('Copy this link',u))};
$$('[data-cp]').forEach(b=>b.addEventListener('click',()=>copy(location.origin+location.pathname+(b.dataset.cp||''),b)));
const sb=$('[data-share]');if(sb){if(navigator.share)sb.addEventListener('click',()=>navigator.share({title:d.title,url:location.origin+location.pathname}).catch(()=>{}));else sb.hidden=true}
/* tables: shadow on the first column once scrolled */
$$('.tw').forEach(t=>t.addEventListener('scroll',()=>t.classList.toggle('sc',t.scrollLeft>2),{passive:true}));
/* checklists */
$$('ol.ck').forEach((ol,n)=>{const k='ck:'+key+':'+n,bs=$$('input',ol),note=ol.nextElementSibling,sv=st.get(k)||[];
  const paint=()=>{const c=bs.filter(b=>b.checked).length;note.textContent=c===bs.length?'All '+c+' done. Now compare your notes with the table below.':c+' of '+bs.length+' done. Your ticks are saved on this device.'};
  bs.forEach((b,i)=>{b.checked=!!sv[i];b.addEventListener('change',()=>{st.set(k,bs.map(x=>x.checked));paint()})});paint()});
/* tools */
$$('[data-tool=wait]').forEach(t=>{const [a,b,c]=$$('input',t),o=$$('output',t),res=$('.res',t);
  const run=()=>{const h=a.value*b.value*4,v=h*c.value;o[0].textContent=a.value;o[1].textContent=(+b.value)+(b.value==1?' hour':' hours');o[2].textContent=money(c.value);
    res.innerHTML='You lose about <b>'+(Math.round(h*10)/10)+' hours a month</b>. That is <b>'+money(v)+'</b> of time against an $80 upgrade.<span class="pick"><span>'+(v>80?'Max is the easy call':'Stay on Pro')+'</span></span>'};
  [a,b,c].forEach(i=>i.addEventListener('input',run));run()});
$$('[data-tool=four]').forEach(t=>{const bs=$$('.qs button',t),res=$('.res',t),R=['Sonnet 5.6 at low or medium effort','Sonnet 5.6 at high effort, or Opus 5.6 at medium','Opus 5.6'];
  const run=()=>{const n=bs.filter(b=>b.getAttribute('aria-pressed')==='true').length;res.innerHTML='<b>'+n+' yes '+(n===1?'answer':'answers')+'.</b> Use:<span class="pick"><span>'+R[Math.min(n,2)]+'</span></span>'};
  bs.forEach(b=>b.addEventListener('click',()=>{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true');run()}));run()});
$$('[data-tool=claude]').forEach(t=>{const a=$('input',t),o=$('output',t),res=$('.res',t);
  const run=()=>{const x=+a.value;o.textContent=money(x)+' a month';
    res.innerHTML='Grok Build Premium: $30 for the plan plus '+money(x)+' of Claude is <b>'+money(30+x)+nb+'a'+nb+'month</b>.<br>Claude Code on Claude Pro: <b>$20'+nb+'a'+nb+'month</b>, inside the plan\u2019s limits.<span class="pick"><span>Claude Code saves '+money(10+x)+' a month</span></span>'};
  a.addEventListener('input',run);run()});
})();
