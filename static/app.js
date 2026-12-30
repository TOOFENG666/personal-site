const root=document.documentElement;
if(localStorage.theme)root.dataset.theme=localStorage.theme;
document.getElementById('theme').onclick=()=>{
  root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';
  localStorage.theme=root.dataset.theme;};
const cards=[...document.querySelectorAll('.card')];
let cat='全部',q='';
function apply(){let n=0;cards.forEach(c=>{
  const ok=(cat==='全部'||c.dataset.cat===cat)&&c.dataset.text.includes(q);
  c.hidden=!ok;if(ok)n++;});
  const e=document.getElementById('empty');if(e)e.hidden=n>0;}
document.querySelectorAll('.chip').forEach(ch=>ch.onclick=()=>{
  document.querySelectorAll('.chip').forEach(x=>x.classList.remove('active'));
  ch.classList.add('active');cat=ch.dataset.filter;apply();});
const s=document.getElementById('search');
if(s)s.oninput=()=>{q=s.value.trim();apply();};
