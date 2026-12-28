
{
const root=document.documentElement;
try{const t=localStorage.getItem('vs-theme');if(t)root.dataset.theme=t}catch(e){}
const tb=document.getElementById('theme-toggle');
const icon=()=>{tb.firstElementChild.className='fas fa-fw '+(root.dataset.theme==='dark'?'fa-moon':'fa-sun')};icon();
tb.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('vs-theme',root.dataset.theme)}catch(e){}icon()});
const mt=document.getElementById('menu-toggle'),hl=document.getElementById('hidden-links');
mt.addEventListener('click',e=>{e.stopPropagation();hl.hidden=!hl.hidden;mt.setAttribute('aria-expanded',!hl.hidden)});
document.addEventListener('click',e=>{if(!hl.hidden&&!hl.contains(e.target)){hl.hidden=true;mt.setAttribute('aria-expanded','false')}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!hl.hidden){hl.hidden=true;mt.setAttribute('aria-expanded','false');mt.focus()}});
const fb=document.getElementById('follow'),au=document.getElementById('author-urls');
fb.addEventListener('click',()=>{au.classList.toggle('open');fb.setAttribute('aria-expanded',au.classList.contains('open'))});
const yrs=document.querySelector('.pub-years');
if(yrs)yrs.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;for(const x of yrs.querySelectorAll('button'))x.setAttribute('aria-pressed',x===b);for(const d of document.querySelectorAll('.year-publications'))d.hidden=d.id!=='pub-'+b.dataset.y});
}

// Live Google Scholar numbers, refreshed weekly by a GitHub Action into assets/scholar.json
fetch('assets/scholar.json',{cache:'no-cache'}).then(r=>r.ok?r.json():null).then(d=>{if(!d)return;
const f=n=>Number(n).toLocaleString('en-US');
for(const el of document.querySelectorAll('[data-stat]')){const v=d[el.dataset.stat];if(v)el.textContent=f(v)}
const K=Object.entries(d.papers||{});const lcp=(a,b)=>{let i=0;while(i<a.length&&a[i]===b[i])i++;return i};
for(const el of document.querySelectorAll('.cites[data-t]')){const t=el.dataset.t;let best=0,v=0;for(const [k,n] of K){const l=lcp(t,k);if(l>best||(l===best&&n>v)){best=l;v=n}}
if(v&&best>=Math.min(25,t.length)){el.textContent='[Cited by '+v+']';el.hidden=false}}
}).catch(()=>{});
