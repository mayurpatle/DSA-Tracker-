import json
data = json.load(open('final.json', encoding='utf-8'))
DATA_JSON = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>DSA Tracker · Patterns & Problems</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700;800&family=Sora:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#f7f5f0; --bg2:#efece4; --panel:rgba(255,255,255,.72); --panel-solid:#ffffff;
  --line:rgba(40,30,60,.10); --line2:rgba(40,30,60,.17);
  --txt:#1c1830; --muted:#5e5870; --faint:#948da6;
  --cyan:#6d28d9; --lime:#e11d48; --cyan-d:#5b21b6;
  --easy:#15803d; --med:#b45309; --hard:#e11d48;
  --glow:0 0 0 1px rgba(109,40,217,.0);
  --shadow:0 1px 2px rgba(30,20,50,.05), 0 10px 30px rgba(30,20,50,.06);
  --mono:'JetBrains Mono',ui-monospace,monospace; --sans:'Sora',system-ui,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
button{color:inherit;font-family:inherit}
html{scroll-behavior:smooth}
body{
  font-family:var(--sans); background:var(--bg); color:var(--txt);
  min-height:100vh; line-height:1.5; -webkit-font-smoothing:antialiased;
  background-image:
    radial-gradient(900px 520px at 10% -8%, rgba(109,40,217,.07), transparent 60%),
    radial-gradient(820px 480px at 96% -4%, rgba(225,29,72,.05), transparent 55%),
    linear-gradient(var(--bg), var(--bg2));
  background-attachment:fixed;
}
body::before{
  content:""; position:fixed; inset:0; pointer-events:none; z-index:0; opacity:.5;
  background-image:linear-gradient(rgba(40,30,60,.05) 1px,transparent 1px),
                   linear-gradient(90deg,rgba(40,30,60,.05) 1px,transparent 1px);
  background-size:46px 46px; mask-image:radial-gradient(circle at 50% 0%,#000 0%,transparent 78%);
}
.wrap{position:relative; z-index:1; max-width:1320px; margin:0 auto; padding:26px 22px 80px}

/* ---- header ---- */
header.top{display:flex; align-items:flex-end; justify-content:space-between; gap:24px; flex-wrap:wrap; margin-bottom:22px}
.brand{display:flex; flex-direction:column; gap:6px}
.kicker{font-family:var(--mono); font-size:11px; letter-spacing:.34em; color:var(--cyan); text-transform:uppercase}
h1{font-size:clamp(28px,5vw,46px); font-weight:800; letter-spacing:-.02em; line-height:1}
h1 .slash{color:var(--cyan); -webkit-text-fill-color:var(--cyan)}
h1 b{background:linear-gradient(100deg,var(--cyan),var(--lime)); -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent}
.sub{color:var(--muted); font-size:13.5px; max-width:46ch}

.hud{display:flex; align-items:center; gap:18px}
.ring-wrap{display:flex; align-items:center; gap:14px; padding:12px 16px; border:1px solid var(--line2);
  border-radius:16px; background:var(--panel); backdrop-filter:blur(14px); box-shadow:var(--shadow)}
.ring{position:relative; width:74px; height:74px}
.ring svg{transform:rotate(-90deg)}
.ring .pct{position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; justify-content:center; font-family:var(--mono)}
.ring .pct b{font-size:18px; font-weight:800; color:var(--lime)}
.ring .pct span{font-size:8.5px; color:var(--faint); letter-spacing:.18em}
.hud-stats{display:flex; flex-direction:column; gap:3px; font-family:var(--mono); font-size:12px}
.hud-stats .big{font-size:20px; font-weight:800}
.hud-stats .lbl{color:var(--faint); font-size:10.5px; letter-spacing:.14em; text-transform:uppercase}
.hud-stats .d{display:flex; gap:10px; margin-top:4px}
.hud-stats .d span{display:flex; align-items:center; gap:5px; font-size:11px; color:var(--muted)}
.dot{width:7px;height:7px;border-radius:2px;display:inline-block}
.de{background:var(--easy)} .dm{background:var(--med)} .dh{background:var(--hard)}
.btn-reset{font-family:var(--mono); font-size:11px; letter-spacing:.1em; color:var(--faint); background:transparent;
  border:1px solid var(--line2); padding:8px 12px; border-radius:10px; cursor:pointer; transition:.2s}
.btn-reset:hover{color:var(--hard); border-color:var(--hard)}

/* ---- controls ---- */
.controls{display:flex; gap:12px; flex-wrap:wrap; align-items:center; margin-bottom:20px}
.search{flex:1; min-width:220px; position:relative}
.search input{width:100%; background:var(--panel); border:1px solid var(--line2); border-radius:12px;
  padding:12px 14px 12px 40px; color:var(--txt); font-family:var(--sans); font-size:14px; outline:none; transition:.2s; backdrop-filter:blur(10px)}
.search input:focus{border-color:var(--cyan); box-shadow:0 0 0 3px rgba(109,40,217,.12)}
.search svg{position:absolute; left:13px; top:50%; transform:translateY(-50%); stroke:var(--faint)}
.chips{display:flex; gap:7px}
.chip{font-family:var(--mono); font-size:11px; letter-spacing:.06em; padding:9px 13px; border-radius:10px;
  border:1px solid var(--line2); background:var(--panel); color:var(--muted); cursor:pointer; transition:.18s; backdrop-filter:blur(10px)}
.chip:hover{color:var(--txt); border-color:var(--line2)}
.chip.on{color:var(--bg); font-weight:700; border-color:transparent}
.chip.on[data-d="All"]{background:linear-gradient(100deg,var(--cyan),var(--lime))}
.chip.on[data-d="Easy"]{background:var(--easy)} .chip.on[data-d="Medium"]{background:var(--med)} .chip.on[data-d="Hard"]{background:var(--hard)}
.toggle{display:flex; align-items:center; gap:8px; font-family:var(--mono); font-size:11px; color:var(--muted); cursor:pointer; user-select:none}
.toggle .sw{width:34px;height:19px;border-radius:20px;background:#e7e3ee;border:1px solid var(--line2);position:relative;transition:.2s}
.toggle .sw::after{content:"";position:absolute;width:13px;height:13px;border-radius:50%;background:var(--faint);top:2px;left:2px;transition:.2s}
.toggle.on .sw{background:rgba(109,40,217,.25);border-color:var(--cyan)}
.toggle.on .sw::after{left:16px;background:var(--cyan)}

/* ---- layout ---- */
.layout{display:grid; grid-template-columns:262px 1fr; gap:22px; align-items:start}
nav.topics{position:sticky; top:18px; display:flex; flex-direction:column; gap:6px;
  background:var(--panel); border:1px solid var(--line); border-radius:18px; padding:12px; backdrop-filter:blur(16px); box-shadow:var(--shadow)}
nav.topics .nh{font-family:var(--mono); font-size:10px; letter-spacing:.26em; color:var(--faint); padding:6px 10px 10px; text-transform:uppercase}
.tbtn{display:flex; align-items:center; gap:11px; padding:10px 11px; border-radius:12px; cursor:pointer; border:1px solid transparent; transition:.16s; text-align:left; background:transparent; color:var(--txt); font-family:var(--sans)}
.tbtn:hover{background:rgba(40,30,60,.06)}
.tbtn.on{background:linear-gradient(100deg,rgba(109,40,217,.14),rgba(225,29,72,.06)); border-color:var(--line2)}
.tbtn .ic{width:30px;height:30px;flex:none;border-radius:9px;display:grid;place-items:center;font-family:var(--mono);font-weight:700;font-size:13px;
  background:rgba(109,40,217,.10); color:var(--cyan); border:1px solid rgba(109,40,217,.18)}
.tbtn.on .ic{background:linear-gradient(135deg,var(--cyan),var(--cyan-d));color:var(--bg);border-color:transparent}
.tbtn .meta{flex:1; min-width:0}
.tbtn .tn{font-size:13.5px; font-weight:600; white-space:nowrap; overflow:hidden; text-overflow:ellipsis}
.tbtn .tbar{height:3px; border-radius:3px; background:#e7e3ee; margin-top:6px; overflow:hidden}
.tbtn .tbar i{display:block; height:100%; background:linear-gradient(90deg,var(--cyan),var(--lime)); border-radius:3px; transition:width .4s}
.tbtn .tc{font-family:var(--mono); font-size:9.5px; color:var(--faint); margin-top:4px}

main{min-width:0}
.topic-head{display:flex; align-items:center; gap:16px; margin-bottom:18px; padding:18px 20px;
  background:var(--panel); border:1px solid var(--line); border-radius:18px; backdrop-filter:blur(16px); box-shadow:var(--shadow)}
.topic-head .bic{width:50px;height:50px;flex:none;border-radius:14px;display:grid;place-items:center;font-family:var(--mono);font-weight:800;font-size:20px;
  background:linear-gradient(135deg,var(--cyan),var(--cyan-d)); color:var(--bg)}
.topic-head h2{font-size:24px; font-weight:800; letter-spacing:-.01em}
.topic-head .th-sub{font-family:var(--mono); font-size:11.5px; color:var(--muted); margin-top:3px}
.topic-head .th-prog{margin-left:auto; text-align:right; font-family:var(--mono)}
.topic-head .th-prog b{font-size:26px; font-weight:800; color:var(--lime)}
.topic-head .th-prog span{font-size:11px; color:var(--faint); display:block}

/* ---- accordions ---- */
.acc{background:var(--panel); border:1px solid var(--line); border-radius:14px; margin-bottom:10px; overflow:hidden; backdrop-filter:blur(12px); box-shadow:var(--shadow)}
.acc-h{display:flex; align-items:center; gap:12px; padding:14px 16px; cursor:pointer; user-select:none; transition:.15s}
.acc-h:hover{background:rgba(40,30,60,.05)}
.acc-h .chev{transition:transform .25s; color:var(--faint); flex:none}
.acc.open>.acc-h .chev{transform:rotate(90deg); color:var(--cyan)}
.acc-h .name{font-weight:600; font-size:15px; flex:1}
.acc-h .pat-tag{font-family:var(--mono); font-size:9px; letter-spacing:.16em; color:var(--cyan); text-transform:uppercase;
  border:1px solid rgba(109,40,217,.25); padding:3px 7px; border-radius:6px; background:rgba(109,40,217,.06)}
.acc-h .cnt{font-family:var(--mono); font-size:11px; color:var(--faint); display:flex; align-items:center; gap:8px}
.acc-h .mbar{width:54px;height:4px;border-radius:4px;background:#e7e3ee;overflow:hidden}
.acc-h .mbar i{display:block;height:100%;background:linear-gradient(90deg,var(--cyan),var(--lime))}
.acc-body{display:none; padding:2px 8px 8px}
.acc.open>.acc-body{display:block; animation:fade .25s ease}
@keyframes fade{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}

/* sub accordion */
.sub{border:1px solid var(--line); border-radius:11px; margin:6px 4px; background:rgba(124,58,237,.045)}
.sub-h{display:flex;align-items:center;gap:10px;padding:11px 13px;cursor:pointer;user-select:none}
.sub-h:hover{background:rgba(40,30,60,.04)}
.sub-h .chev{transition:transform .25s;color:var(--faint);flex:none}
.sub.open>.sub-h .chev{transform:rotate(90deg);color:var(--lime)}
.sub-h .sname{flex:1;font-size:13.5px;color:var(--txt);font-weight:500}
.sub-h .scnt{font-family:var(--mono);font-size:10.5px;color:var(--faint)}
.sub-body{display:none;padding:0 6px 8px}
.sub.open>.sub-body{display:block;animation:fade .2s ease}

/* question rows */
.qlist{display:flex;flex-direction:column}
.q{display:flex;align-items:center;gap:13px;padding:11px 12px;border-radius:10px;transition:.14s;border:1px solid transparent}
.q:hover{background:rgba(40,30,60,.05);border-color:var(--line)}
.q.done{opacity:.52}
.q.done .qn{text-decoration:line-through;text-decoration-color:var(--cyan-d)}
.cb{width:21px;height:21px;flex:none;border-radius:7px;border:1.6px solid var(--line2);cursor:pointer;display:grid;place-items:center;transition:.16s;background:rgba(40,30,60,.035)}
.cb:hover{border-color:var(--cyan)}
.cb svg{opacity:0;transform:scale(.5);transition:.16s;stroke:var(--bg)}
.q.done .cb{background:linear-gradient(135deg,var(--cyan),var(--lime));border-color:transparent}
.q.done .cb svg{opacity:1;transform:scale(1)}
.qidx{font-family:var(--mono);font-size:11px;color:var(--faint);width:30px;flex:none;text-align:right}
.qmain{flex:1;min-width:0}
.qn{font-size:14px;font-weight:500;color:var(--txt);text-decoration:none;display:inline-flex;align-items:center;gap:7px;transition:.15s}
.qn:hover{color:var(--cyan)}
.qn .lk{opacity:0;transition:.15s;color:var(--cyan)}
.qn:hover .lk{opacity:1}
.qtech{font-size:11.5px;color:var(--faint);margin-top:2px;font-family:var(--mono);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}
.qbadges{display:flex;align-items:center;gap:8px;flex:none}
.badge{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.04em;padding:4px 8px;border-radius:7px;white-space:nowrap}
.bd-Easy{color:var(--easy);background:rgba(34,197,94,.1);border:1px solid rgba(34,197,94,.25)}
.bd-Medium{color:var(--med);background:rgba(217,119,6,.1);border:1px solid rgba(217,119,6,.25)}
.bd-Hard{color:var(--hard);background:rgba(225,29,72,.1);border:1px solid rgba(225,29,72,.25)}
.tc{font-family:var(--mono);font-size:10.5px;color:var(--cyan);background:rgba(109,40,217,.07);border:1px solid rgba(109,40,217,.18);padding:4px 8px;border-radius:7px;white-space:nowrap}
.lcn{font-family:var(--mono);font-size:10px;color:var(--faint)}
.empty{text-align:center;padding:50px;color:var(--faint);font-family:var(--mono);font-size:13px}

footer{text-align:center;margin-top:40px;font-family:var(--mono);font-size:11px;color:var(--faint);letter-spacing:.06em}
footer a{color:var(--cyan);text-decoration:none}

/* mobile */
@media(max-width:880px){
  .layout{grid-template-columns:1fr}
  nav.topics{position:static;flex-direction:row;flex-wrap:nowrap;overflow-x:auto;gap:8px;padding:10px}
  nav.topics .nh{display:none}
  .tbtn{flex:none;width:170px}
  .hud{width:100%;justify-content:space-between}
  .qtech{display:none}
}
@media(max-width:520px){
  .wrap{padding:18px 13px 60px}
  .qbadges .lcn{display:none}
  .topic-head{flex-wrap:wrap}
  .topic-head .th-prog{margin-left:0;text-align:left;width:100%}
}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-thumb{background:#d6cfe2;border-radius:10px;border:2px solid var(--bg)}
::-webkit-scrollbar-thumb:hover{background:#bfb6cf}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="brand">
      <span class="kicker">Pattern-First Practice Log</span>
      <h1>DSA <span class="slash">//</span> <b>TRACKER</b></h1>
      <p class="sub">Every problem grouped by pattern &rarr; sub-pattern, just like a structured sheet. Tick them off, jump to LeetCode, watch the bars fill.</p>
    </div>
    <div class="hud">
      <div class="ring-wrap">
        <div class="ring">
          <svg width="74" height="74"><circle cx="37" cy="37" r="32" fill="none" stroke="#e7e3ee" stroke-width="7"/>
            <circle id="ring" cx="37" cy="37" r="32" fill="none" stroke="url(#g)" stroke-width="7" stroke-linecap="round" stroke-dasharray="201" stroke-dashoffset="201"/>
            <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#e11d48"/></linearGradient></defs></svg>
          <div class="pct"><b id="ringPct">0%</b><span>DONE</span></div>
        </div>
        <div class="hud-stats">
          <div class="lbl">Solved</div>
          <div class="big"><span id="solvedN">0</span><span style="color:var(--faint);font-weight:400"> / <span id="totalN">0</span></span></div>
          <div class="d">
            <span><i class="dot de"></i><span id="eN">0</span></span>
            <span><i class="dot dm"></i><span id="mN">0</span></span>
            <span><i class="dot dh"></i><span id="hN">0</span></span>
          </div>
        </div>
      </div>
      <button class="btn-reset" id="reset">RESET</button>
    </div>
  </header>

  <div class="controls">
    <div class="search">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
      <input id="search" placeholder="Search problems in this topic..."/>
    </div>
    <div class="chips" id="chips">
      <button class="chip on" data-d="All">ALL</button>
      <button class="chip" data-d="Easy">EASY</button>
      <button class="chip" data-d="Medium">MED</button>
      <button class="chip" data-d="Hard">HARD</button>
    </div>
    <div class="toggle" id="hideDone"><span class="sw"></span>HIDE SOLVED</div>
  </div>

  <div class="layout">
    <nav class="topics" id="nav"><div class="nh">Topics</div></nav>
    <main id="main"></main>
  </div>

  <footer>BUILT FOR THE GRIND · progress saved locally in your browser · <a href="https://github.com/mayurpatle" target="_blank">github.com/mayurpatle</a></footer>
</div>

<script>
const DATA = __DATA__;
const KEY = 'dsa_tracker_v1';
let done = new Set(JSON.parse(localStorage.getItem(KEY) || '[]'));
let active = 0, diffFilter = 'All', query = '', hideDone = false;
const openState = {}; // accordion open memory per topic

function save(){ localStorage.setItem(KEY, JSON.stringify([...done])); }
const allRows = DATA.flatMap(t=>t.rows);
const ICONS_CHECK = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>';
const CHEV = '<svg class="chev" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg>';
const LINK = '<svg class="lk" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M7 17 17 7M9 7h8v8"/></svg>';

function matchRow(r){
  if(query && !(r.name.toLowerCase().includes(query) || (r.technique||'').toLowerCase().includes(query))) return false;
  if(diffFilter!=='All' && r.difficulty!==diffFilter) return false;
  if(hideDone && done.has(r.id)) return false;
  return true;
}
function topicVisibleRows(t){ return t.rows.filter(matchRow); }

function updateHUD(){
  const total = allRows.length, solved = allRows.filter(r=>done.has(r.id)).length;
  const e=allRows.filter(r=>r.difficulty==='Easy'&&done.has(r.id)).length;
  const m=allRows.filter(r=>r.difficulty==='Medium'&&done.has(r.id)).length;
  const h=allRows.filter(r=>r.difficulty==='Hard'&&done.has(r.id)).length;
  solvedN.textContent=solved; totalN.textContent=total;
  eN.textContent=e; mN.textContent=m; hN.textContent=h;
  const pct = total? solved/total : 0;
  document.getElementById('ring').style.strokeDashoffset = 201*(1-pct);
  ringPct.textContent = Math.round(pct*100)+'%';
}

function buildNav(){
  nav.innerHTML='<div class="nh">Topics</div>';
  DATA.forEach((t,i)=>{
    const solved=t.rows.filter(r=>done.has(r.id)).length, tot=t.rows.length;
    const pct=tot?Math.round(solved/tot*100):0;
    const b=document.createElement('button');
    b.className='tbtn'+(i===active?' on':'');
    b.innerHTML=`<span class="ic">${t.icon}</span><span class="meta">
      <span class="tn">${t.topic}</span>
      <span class="tbar"><i style="width:${pct}%"></i></span>
      <span class="tc">${solved}/${tot} · ${pct}%</span></span>`;
    b.onclick=()=>{active=i; query=''; search.value=''; render();};
    nav.appendChild(b);
  });
}

function qRow(r,idx){
  const url=`https://leetcode.com/problems/${r.slug}/`;
  const diff = r.difficulty?`<span class="badge bd-${r.difficulty}">${r.difficulty}</span>`:'';
  const tc = r.tc?`<span class="tc">${r.tc}</span>`:'';
  const lc = r.lc?`<span class="lcn">#${r.lc}</span>`:'';
  const tech = r.technique?`<div class="qtech">${r.technique}</div>`:'';
  return `<div class="q ${done.has(r.id)?'done':''}" data-id="${r.id}">
    <div class="cb" data-id="${r.id}">${ICONS_CHECK}</div>
    <div class="qidx">${String(idx).padStart(2,'0')}</div>
    <div class="qmain">
      <a class="qn" href="${url}" target="_blank" rel="noopener">${r.name} ${LINK}</a>${tech}
    </div>
    <div class="qbadges">${lc}${tc}${diff}</div>
  </div>`;
}

function groupBy(rows,key){
  const m=new Map();
  rows.forEach(r=>{const k=r[key]||'General'; if(!m.has(k))m.set(k,[]); m.get(k).push(r);});
  return m;
}

function render(){
  buildNav();
  const t=DATA[active];
  const hasSub=t.rows.some(r=>r.sub);
  const visible=topicVisibleRows(t);
  const solvedAll=t.rows.filter(r=>done.has(r.id)).length;
  const pctAll=t.rows.length?Math.round(solvedAll/t.rows.length*100):0;
  search.placeholder=`Search ${t.rows.length} problems in ${t.topic}...`;

  let html=`<div class="topic-head">
    <div class="bic">${t.icon}</div>
    <div><h2>${t.topic}</h2><div class="th-sub">${countPatterns(t)} patterns · ${t.rows.length} problems</div></div>
    <div class="th-prog"><b>${pctAll}%</b><span>${solvedAll} / ${t.rows.length} solved</span></div>
  </div>`;

  if(!visible.length){ html+=`<div class="empty">No problems match your filters.</div>`; main.innerHTML=html; bind(); return; }

  const byPat=groupBy(visible,'pattern');
  let auto = !!(query || diffFilter!=='All'); // auto-expand when filtering
  byPat.forEach((patRows,pat)=>{
    const pSolved=patRows.filter(r=>done.has(r.id)).length;
    const allP=t.rows.filter(r=>r.pattern===pat).length;
    const oid=`${active}|${pat}`;
    const open = auto || openState[oid];
    let inner='';
    if(hasSub){
      const bySub=groupBy(patRows,'sub');
      bySub.forEach((subRows,sub)=>{
        const sname = sub || '— (ungrouped)';
        const sSolved=subRows.filter(r=>done.has(r.id)).length;
        const soid=`${oid}|${sub}`;
        const sopen = auto || openState[soid];
        const qs=subRows.map((r,i)=>qRow(r,i+1)).join('');
        inner+=`<div class="sub ${sopen?'open':''}" data-oid="${soid}">
          <div class="sub-h">${CHEV}<span class="sname">${sname}</span><span class="scnt">${sSolved}/${subRows.length}</span></div>
          <div class="sub-body"><div class="qlist">${qs}</div></div></div>`;
      });
    } else {
      const qs=patRows.map((r,i)=>qRow(r,i+1)).join('');
      inner=`<div class="qlist" style="padding:4px">${qs}</div>`;
    }
    html+=`<div class="acc ${open?'open':''}" data-oid="${oid}">
      <div class="acc-h">${CHEV}<span class="pat-tag">PATTERN</span><span class="name">${pat}</span>
        <span class="cnt"><span class="mbar"><i style="width:${allP?pSolved/allP*100:0}%"></i></span>${pSolved}/${patRows.length}</span></div>
      <div class="acc-body">${inner}</div></div>`;
  });
  main.innerHTML=html;
  bind();
}

function countPatterns(t){ return new Set(t.rows.map(r=>r.pattern)).size; }

function bind(){
  main.querySelectorAll('.acc-h').forEach(h=>h.onclick=e=>{
    const acc=h.parentElement; acc.classList.toggle('open');
    openState[acc.dataset.oid]=acc.classList.contains('open');
  });
  main.querySelectorAll('.sub-h').forEach(h=>h.onclick=e=>{
    const s=h.parentElement; s.classList.toggle('open');
    openState[s.dataset.oid]=s.classList.contains('open');
  });
  main.querySelectorAll('.cb').forEach(cb=>cb.onclick=e=>{
    e.stopPropagation();
    const id=cb.dataset.id;
    if(done.has(id))done.delete(id); else done.add(id);
    save();
    const row=main.querySelector(`.q[data-id="${id}"]`);
    if(row)row.classList.toggle('done',done.has(id));
    // refresh counts without full rerender of open accordions
    refreshCounts(); updateHUD(); buildNav();
  });
}

function refreshCounts(){
  const t=DATA[active];
  main.querySelectorAll('.acc').forEach(acc=>{
    const pat=acc.dataset.oid.split('|')[1];
    const rows=t.rows.filter(r=>r.pattern===pat);
    const vis=topicVisibleRows(t).filter(r=>r.pattern===pat);
    const s=vis.filter(r=>done.has(r.id)).length;
    const cnt=acc.querySelector('.cnt'); if(cnt){cnt.querySelector('i').style.width=(vis.length?s/vis.length*100:0)+'%';
      cnt.lastChild.textContent=`${s}/${vis.length}`;}
  });
  main.querySelectorAll('.sub').forEach(sb=>{
    const parts=sb.dataset.oid.split('|'); const sub=parts.slice(2).join('|');
    const vis=topicVisibleRows(t).filter(r=>(r.sub||'')===sub && r.pattern===parts[1]);
    const s=vis.filter(r=>done.has(r.id)).length;
    const sc=sb.querySelector('.scnt'); if(sc)sc.textContent=`${s}/${vis.length}`;
  });
  // topic head %
  const solvedAll=t.rows.filter(r=>done.has(r.id)).length;
  const pctAll=t.rows.length?Math.round(solvedAll/t.rows.length*100):0;
  const ph=main.querySelector('.th-prog'); if(ph){ph.querySelector('b').textContent=pctAll+'%'; ph.querySelector('span').textContent=`${solvedAll} / ${t.rows.length} solved`;}
}

// controls
search.oninput=e=>{query=e.target.value.trim().toLowerCase(); render();};
document.getElementById('chips').onclick=e=>{
  const b=e.target.closest('.chip'); if(!b)return;
  diffFilter=b.dataset.d;
  document.querySelectorAll('.chip').forEach(c=>c.classList.toggle('on',c===b));
  render();
};
const hd=document.getElementById('hideDone');
hd.onclick=()=>{hideDone=!hideDone; hd.classList.toggle('on',hideDone); render();};
document.getElementById('reset').onclick=()=>{
  if(confirm('Clear ALL progress? This cannot be undone.')){done=new Set();save();render();updateHUD();}
};

updateHUD(); render();
</script>
</body>
</html>'''

HTML = HTML.replace('__DATA__', DATA_JSON)
# Writes the final site one level up, overwriting index.html in the project root.
open('../index.html', 'w', encoding='utf-8').write(HTML)
print('written bytes:', len(HTML))