'use strict';
const $=s=>document.querySelector(s);
const COLORS=[[80,'#ff5470'],[60,'#ff9f40'],[40,'#ffd166'],[20,'#7bd88f'],[0,'#34d399']];
const colorOf=p=>{for(const[t,c]of COLORS)if(p>=t)return c;return '#34d399';};
let META={};

async function init(){
  META=await fetch('/api/meta').then(r=>r.json());
  $('#m-n').textContent=META.meta.n_occupations;
  const fill=(id,arr)=>{const ol=$(id);ol.innerHTML='';arr.forEach(o=>{
    const li=document.createElement('li');
    li.innerHTML=`<span class="nm">${o.zh}</span><b>${o.exposure_pct.toFixed(0)}%</b>`;
    li.querySelector('.nm').onclick=()=>assess(o.soc);
    ol.appendChild(li);});};
  fill('#danger',META.rankings.danger);
  fill('#safe',META.rankings.safe);
  ['程序员','律师','大学老师','设计师','会计','翻译','司机','医生'].forEach(k=>{
    const s=document.createElement('span');s.textContent=k;s.onclick=()=>{$('#job').value=k;go();};
    $('#sug').appendChild(s);});
}
function setMsg(t){$('#msg').textContent=t||'';}

async function go(){
  const q=$('#job').value.trim();
  if(!q){setMsg('输入一个职业试试');return;}
  setMsg('');
  const r=await fetch('/api/search?q='+encodeURIComponent(q)).then(r=>r.json());
  if(!r.results||!r.results.length){setMsg('没找到这个职业，换个说法试试，比如「程序员」「会计」「大学老师」');return;}
  assess(r.results[0].soc,r.results.slice(1,5));
}
async function assess(soc,alts){
  const a=await fetch('/api/assess?soc='+encodeURIComponent(soc)).then(r=>r.json());
  if(a.error){setMsg(a.error);return;}
  const col=colorOf(a.exposure_pct);
  $('#r-icon').textContent=a.tier_icon;
  $('#r-zh').textContent=a.zh;
  $('#r-tier').textContent='「'+a.tier+'」—— '+a.tier_blurb;
  $('#r-tier').style.color=col;
  $('#r-rank').textContent=`在 ${a.n_featured} 个常见职业里，AI 暴露度排第 ${a.rank_in_featured} 高`;
  const num=$('#r-pct');num.style.color=col;
  const fill=$('#r-fill');fill.style.background=col;
  let cur=0;const tgt=a.exposure_pct;const step=tgt/26;
  const tick=()=>{cur=Math.min(cur+step,tgt);num.textContent=cur.toFixed(1);if(cur<tgt)requestAnimationFrame(tick);};
  tick();
  requestAnimationFrame(()=>fill.style.width=tgt+'%');
  $('#result').style.display='block';
  window._a=a;
  $('#result').scrollIntoView({behavior:'smooth',block:'nearest'});
  if(alts&&alts.length)setMsg('你是不是想找：'+alts.map(o=>o.zh).join(' / '));
}
$('#copy').onclick=()=>{
  const a=window._a;if(!a)return;
  const txt=`我的职业「${a.zh}」AI 冲击指数 ${a.exposure_pct.toFixed(0)}%「${a.tier}」⚡\n在常见职业里 AI 暴露度排第 ${a.rank_in_featured} 高。测你的 → github.com/wei011/ai-replace-calculator`;
  navigator.clipboard.writeText(txt).then(()=>setMsg('结果文案已复制，去群里发起一场"谁先失业"大赛 ⚡'));
};
$('#go').onclick=go;
$('#job').addEventListener('keydown',e=>{if(e.key==='Enter')go();});
init();
