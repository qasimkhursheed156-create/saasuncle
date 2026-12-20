/* the record: every date on the page comes from one file, redrawn in the reader's time zone and kept in step while the page is open */
(()=>{
const d=document,$$=(s,r=d)=>[...r.querySelectorAll(s)],MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
let R=__REC__,top='';
const D=s=>new Date(s),dd=s=>{const p=s.slice(0,10).split('-');return +p[2]+' '+MON[p[1]-1]+' '+p[0]};
const day=t=>t.getDate()+' '+MON[t.getMonth()]+' '+t.getFullYear();
const clock=t=>{const h=t.getHours(),m=t.getMinutes();return (h%12||12)+':'+(m<10?'0':'')+m+(h<12?'am':'pm')};
const gap=t=>Math.round((new Date(new Date().toDateString())-new Date(t.toDateString()))/864e5);
const when=t=>{const n=gap(t);return (n===0?'today':n===1?'yesterday':n===-1?'tomorrow':t.getDate()+' '+MON[t.getMonth()]+(t.getFullYear()!==new Date().getFullYear()?' '+t.getFullYear():''))+' at '+clock(t)};
const inn=t=>{const m=Math.max(0,Math.round((t-Date.now())/6e4));return m<2?'any minute now':m<60?'in '+m+' min':'in '+Math.floor(m/60)+' h'+(m%60?' '+m%60+' min':'')};
const cks=key=>{const[k,id]=key.split(':');
  if(k==='guide'){const g=R.guides[id];if(!g)return[];return R.desks[g.desk].checks.map(c=>[c.at,(c.guides||{})[id]||'none']).filter(c=>c[0].slice(0,10)>=g.published&&c[1]!=='failed')}
  return (k==='desk'?[id]:Object.keys(R.desks)).filter(i=>R.desks[i]).flatMap(i=>R.desks[i].checks.map(c=>[c.at,c.n?'found':'none'])).sort()};
const next=key=>{if(R.feed!=='desks')return null;const[k,id]=key.split(':'),ids=k==='guide'?[R.guides[id].desk]:k==='desk'?[id]:Object.keys(R.desks),now=Date.now();let b=null;
  ids.forEach(i=>R.desks[i].runs.forEach(r=>{const[h,m]=r.split(':'),t=new Date();t.setUTCHours(+h,+m,0,0);if(t<=now)t.setUTCDate(t.getUTCDate()+1);if(!b||t<b)b=t}));return b};
const TT={none:'Nothing new.',found:'Something logged.',detail:'A detail to update.',watching:'Something to watch.',verdict:'The verdict changed.'};
const paint=()=>{
  $$('time[data-ck]').forEach(t=>{const c=cks(t.dataset.ck),s=t.parentNode;if(!c.length)return;const at=D(c[c.length-1][0]),n=gap(at);let a=s.querySelector('.ago');
    t.dateTime=c[c.length-1][0];s.classList.remove('age','old');
    if(n>=90){s.classList.add('old');t.textContent='Stale. Last checked '+day(at);a&&a.remove();return}
    t.textContent='Checked '+day(at);if(n>=30)s.classList.add('age');if(t.dataset.c==='0')return;
    if(!a){a=d.createElement('span');a.className='ago';s.append(a)}a.textContent=n<=0?'today':n===1?'yesterday':n+' days ago'});
  $$('[data-pl]').forEach(p=>{const key=p.dataset.pl,[k,id]=key.split(':'),c=cks(key),tk=p.querySelector('.tk'),pt=p.querySelector('.pt'),nx=next(key);if(!c.length)return;
    const last=D(c[c.length-1][0]),sig=c.length+c[c.length-1][0]+(nx?1:0),sh=c.slice(-14);
    if(tk.dataset.s!==sig){tk.dataset.s=sig;tk.innerHTML=sh.map((x,i)=>'<i class="'+(x[1]==='none'?'':x[1]==='verdict'?'v':'f')+(i===sh.length-1?' l':'')+'" style="--n:'+i+'" title="'+when(D(x[0]))+'. '+TT[x[1]]+'"></i>').join('')+(nx?'<i class="w" style="--n:'+sh.length+'"></i>':'')}
    if(nx){const e=tk.querySelector('.w');e.style.setProperty('--p',Math.min(100,Math.max(6,100*(Date.now()-last)/(nx-last))).toFixed(1)+'%');e.title='Next check '+when(nx)}
    let s;
    if(p.dataset.v==='row'){s=when(last);s=s[0].toUpperCase()+s.slice(1)}
    else{s='Last check '+when(last)+'.';
      if(k==='guide'){const g=R.guides[id],n=c.filter(x=>x[0].slice(0,10)>=g.since).length;
        if(n)s+=' '+n+' check'+(n===1?'':'s')+' since '+dd(g.since)+', and the verdict held'+(n===1?'':' every time')+'.';
        if(g.fixing)s+=' <span class="fx">A detail is being updated.</span>'}
      else if(k==='desk')s+=' '+R.desks[id].topics+' topics watched here.';
      else{const ks=Object.keys(R.desks);s+=' '+ks.length+' desks watch '+ks.reduce((a,i)=>a+R.desks[i].topics,0)+' topics.'}
      if(nx)s+=' Next check '+inn(nx)+'.'}
    if(pt.dataset.s!==s){pt.dataset.s=s;pt.innerHTML=s}
    p.classList.toggle('fresh',Date.now()-last<13*36e5)});
  const all=cks('site');if(all.length){const at=all[all.length-1][0];$$('time[data-lc]').forEach(t=>{t.dateTime=at;t.textContent=when(D(at))});
    if(top&&top!==at)$$('.stamp').forEach(s=>{s.classList.remove('hit');void s.offsetWidth;s.classList.add('hit')});top=at}};
const pull=()=>fetch('/record.json',{cache:'no-cache'}).then(r=>r.ok?r.json():0).then(j=>{if(j&&j.desks&&j.guides){R=j;paint()}}).catch(()=>{});
paint();if(location.protocol!=='file:')pull();
setInterval(paint,3e4);setInterval(()=>{d.hidden||pull()},3e5);
d.addEventListener('visibilitychange',()=>{if(!d.hidden){paint();pull()}});
/* what changed since this reader was last here */
const gh=d.querySelector('[data-guide]');
if(gh)try{const k='su-seen-'+gh.dataset.guide,was=localStorage.getItem(k),nw=was?$$('.prose .chg li[data-d]').filter(r=>r.dataset.d>was):[];
  if(nw.length){nw.forEach(r=>r.classList.add('fr'));const b=d.createElement('p');b.className='sv';
    b.innerHTML='<b>'+nw.length+' change'+(nw.length>1?'s':'')+' since your last visit on '+dd(was)+'.</b> <a href="#history">See what changed</a>';gh.append(b)}
  localStorage.setItem(k,new Date().toISOString().slice(0,10))}catch(e){}
})();
