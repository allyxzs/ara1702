"""Trilingual page for ARA 1702 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1702 — Match Momentum Tracker</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 8% -10%,#713f12,transparent),radial-gradient(800px 500px at 112% 112%,#0c3a54,transparent),#140d03;color:#fff7e0}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fde68a;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fbbf24,#f59e0b);color:#451a03}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#e7d3a1;max-width:760px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.score{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;text-align:center}
.team{flex:1 1 160px;min-width:0}.team b{font-size:clamp(20px,3.4vw,32px);display:block;overflow-wrap:anywhere}
.team span{font-size:12px;text-transform:uppercase;letter-spacing:.1em}
.home-c{color:#fbbf24}.away-c{color:#38bdf8}
.bignum{font-size:clamp(44px,8vw,76px);font-weight:900;line-height:1;white-space:nowrap}
.sharebar{display:flex;height:16px;border-radius:999px;overflow:hidden;margin-top:16px;background:rgba(255,255,255,.1)}
.sharebar i{display:block;height:100%}
.grid{display:grid;grid-template-columns:1.2fr 1fr;gap:18px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px}
.kpi b{font-size:28px;display:block}.kpi span{color:#e7d3a1;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.ev{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:11px 15px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:9px;cursor:pointer;border:1px solid transparent}
.ev.sel{border-color:#fbbf24}.ev .min{font-weight:900;min-width:44px}
.badge{border-radius:999px;padding:3px 10px;font-size:12px;font-weight:800;color:#1c1204}
.badge.turn{background:#fff7e0}
.stretch{display:inline-block;border-radius:999px;padding:7px 13px;margin:4px 4px 0 0;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);font-weight:700}
.scrub{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin-top:12px}
.scrub input[type=range]{flex:1 1 220px;accent-color:#fbbf24}
.scrub output{font-weight:800;min-width:170px}
.marker{cursor:pointer}.marker circle{stroke:#fff;stroke-width:2}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#1a1204;color:#fff7e0;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#fbbf24,#f59e0b);color:#451a03;cursor:pointer;margin-top:12px}
.note{color:#d6c48f;font-size:14px;line-height:1.55;margin-top:14px}
#detail{font-weight:700;color:#fde68a;min-height:22px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1702</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card"><div class="score">
<div class="team"><span class="home-c" data-i18n="homelab"></span><b id="home-name">–</b><span id="home-chances"></span></div>
<div class="bignum" id="score">–</div>
<div class="team"><span class="away-c" data-i18n="awaylab"></span><b id="away-name">–</b><span id="away-chances"></span></div></div>
<div class="sharebar"><i id="share-home" style="background:#fbbf24"></i><i id="share-away" style="background:#38bdf8"></i></div>
<p class="note" id="share-note"></p></section>
<section class="card"><h2 data-i18n="wave"></h2>
<svg id="chart" viewBox="0 0 960 380" style="width:100%;height:auto" role="img"></svg>
<p id="detail"></p>
<div class="scrub"><label for="scrub" data-i18n="scrub"></label>
<input id="scrub" type="range" min="0" max="90" step="5" value="45"><output id="scrub-out"></output></div>
<p class="note" data-i18n="wavehint"></p></section>
<div class="grid">
<section class="card"><h2 data-i18n="events"></h2><div id="events"></div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="swings"></span><b id="k-swings">–</b></div>
<div class="kpi"><span data-i18n="turning"></span><b id="k-turning">–</b></div>
<div class="kpi"><span data-i18n="peak"></span><b id="k-peak">–</b></div>
<div class="kpi"><span data-i18n="final"></span><b id="k-final">–</b></div></div>
<h2 data-i18n="stretches"></h2><div id="stretches"></div></section>
</div>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Match Momentum Tracker",subtitle:"Log chances, goals, saves and pressure, and watch the match tilt: a momentum wave with swings, turning points and dominant stretches — private and offline.",homelab:"Home",awaylab:"Away",chances:"chances",share:"momentum share",wave:"Momentum wave",wavehint:"Bars above the line mean the home side is on top, below it the away side. Click a marker or an event; diamonds mark turning points.",scrub:"Scrub the minute",momentum:"momentum",ontop:"on top",level:"level",events:"Event log",indicators:"Match indicators",swings:"Swings",turning:"Turning points",peak:"Peak",final:"Final momentum",stretches:"Dominant stretches",nostretch:"No dominant stretch yet.",try:"Track your match",tryhint:"Paste JSON like the example ({\\"home\\":\\"...\\",\\"away\\":\\"...\\",\\"events\\":[...]}) and analyze locally.",analyze:"Analyze",limits:"Honest limits: momentum here is a simple weighted, decaying sum of the events you log — a storytelling lens, not an official statistic, a prediction or betting advice.",ok:"Match updated.",err:"Invalid JSON or events.",goal:"goal",big_chance:"big chance",chance:"chance",shot:"shot",save:"save",pressure:"pressure",turnbadge:"turning point"},
pt:{title:"Rastreador de Momentum da Partida",subtitle:"Registre chances, gols, defesas e pressão e veja a partida pender: uma onda de momentum com oscilações, pontos de virada e trechos de domínio — privado e offline.",homelab:"Mandante",awaylab:"Visitante",chances:"chances",share:"fatia do momentum",wave:"Onda de momentum",wavehint:"Barras acima da linha: mandante por cima; abaixo: visitante por cima. Clique num marcador ou evento; losangos marcam pontos de virada.",scrub:"Arraste o minuto",momentum:"momentum",ontop:"por cima",level:"equilibrado",events:"Registro de eventos",indicators:"Indicadores da partida",swings:"Oscilações",turning:"Pontos de virada",peak:"Pico",final:"Momentum final",stretches:"Trechos de domínio",nostretch:"Nenhum trecho de domínio ainda.",try:"Rastreie sua partida",tryhint:"Cole JSON como o exemplo ({\\"home\\":\\"...\\",\\"away\\":\\"...\\",\\"events\\":[...]}) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: o momentum aqui é uma soma simples, ponderada e com decaimento, dos eventos que você registra — uma lente de narrativa, não estatística oficial, previsão nem dica de aposta.",ok:"Partida atualizada.",err:"JSON ou eventos inválidos.",goal:"gol",big_chance:"chance clara",chance:"chance",shot:"chute",save:"defesa",pressure:"pressão",turnbadge:"ponto de virada"},
es:{title:"Rastreador de Momento del Partido",subtitle:"Registra ocasiones, goles, paradas y presión y mira cómo se inclina el partido: una ola de momento con oscilaciones, puntos de inflexión y tramos de dominio — privado y sin conexión.",homelab:"Local",awaylab:"Visitante",chances:"ocasiones",share:"cuota de momento",wave:"Ola de momento",wavehint:"Barras sobre la línea: el local manda; debajo: manda el visitante. Haz clic en un marcador o evento; los rombos marcan puntos de inflexión.",scrub:"Desliza el minuto",momentum:"momento",ontop:"mandando",level:"equilibrado",events:"Registro de eventos",indicators:"Indicadores del partido",swings:"Oscilaciones",turning:"Puntos de inflexión",peak:"Pico",final:"Momento final",stretches:"Tramos de dominio",nostretch:"Aún no hay tramo de dominio.",try:"Rastrea tu partido",tryhint:"Pega JSON como el ejemplo ({\\"home\\":\\"...\\",\\"away\\":\\"...\\",\\"events\\":[...]}) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: el momento aquí es una suma simple, ponderada y con decaimiento, de los eventos que registras — una lente narrativa, no una estadística oficial, una predicción ni un consejo de apuestas.",ok:"Partido actualizado.",err:"JSON o eventos no válidos.",goal:"gol",big_chance:"ocasión clara",chance:"ocasión",shot:"tiro",save:"parada",pressure:"presión",turnbadge:"punto de inflexión"}};
let lang=localStorage.getItem("ara1702-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=-1;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const signed=v=>(v>0?"+":"")+Number(v).toFixed(2);
function valueAt(m){const s=data.series;let best=s[0];for(const p of s){if(Math.abs(p.minute-m)<Math.abs(best.minute-m))best=p;}return best.value;}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("home-name").textContent=d.home;
 document.getElementById("away-name").textContent=d.away;
 document.getElementById("score").textContent=d.score.home+"–"+d.score.away;
 document.getElementById("home-chances").textContent=d.chances.home+" "+t.chances;
 document.getElementById("away-chances").textContent=d.chances.away+" "+t.chances;
 document.getElementById("share-home").style.width=d.share_home_pct+"%";
 document.getElementById("share-away").style.width=d.share_away_pct+"%";
 document.getElementById("share-note").textContent=t.share+": "+d.home+" "+d.share_home_pct+"% · "+d.away+" "+d.share_away_pct+"%";
 document.getElementById("k-swings").textContent=d.swings.length;
 document.getElementById("k-turning").textContent=d.turning_points.length;
 document.getElementById("k-peak").textContent=signed(d.peak.value)+" · "+d.peak.minute+"'";
 document.getElementById("k-final").textContent=signed(d.final_momentum);
 const last=d.series[d.series.length-1].minute||90;
 const vmax=Math.max(4,...d.series.map(p=>Math.abs(p.value)));
 const X=m=>60+m/last*850, Y=v=>190-v/vmax*150;
 const bw=850/d.series.length*0.62;
 let svg="";
 for(const p of d.series){const y=Y(p.value);
  svg+='<rect x="'+(X(p.minute)-bw/2)+'" y="'+Math.min(y,190)+'" width="'+bw+'" height="'+Math.abs(190-y)+'" rx="4" fill="'+(p.value>=0?"#fbbf24":"#38bdf8")+'" opacity="0.5"/>';}
 svg+='<line x1="60" y1="190" x2="910" y2="190" stroke="#fef3c7" stroke-width="1.5" opacity="0.6"/>';
 svg+='<polyline points="'+d.series.map(p=>X(p.minute)+","+Y(p.value)).join(" ")+'" fill="none" stroke="#fff7e0" stroke-width="4" stroke-linejoin="round"/>';
 const turnKey=new Set(d.turning_points.map(p=>p.minute+"|"+p.team+"|"+p.type));
 d.events.forEach((e,i)=>{const v=valueAt(e.minute),x=X(e.minute),y=Y(v);
  const col=e.team==="home"?"#fbbf24":"#38bdf8",r=e.type==="goal"?11:7;
  svg+='<g class="marker" data-i="'+i+'"><circle cx="'+x+'" cy="'+y+'" r="'+(i===sel?r+4:r)+'" fill="'+col+'"/></g>';
  if(turnKey.has(e.minute+"|"+e.team+"|"+e.type))
   svg+='<path d="M'+x+' '+(y-26)+' l9 9 l-9 9 l-9 -9 Z" fill="#fff7e0"/>';});
 for(let m=0;m<=last;m+=15)svg+='<text x="'+(X(m)-12)+'" y="368" fill="#d6c48f" font-size="14" font-family="monospace">'+m+"'</text>";
 document.getElementById("chart").innerHTML=svg;
 document.getElementById("events").innerHTML=d.events.map((e,i)=>{
  const name=e.team==="home"?d.home:d.away;
  const badge=turnKey.has(e.minute+"|"+e.team+"|"+e.type)?'<span class="badge turn">'+t.turnbadge+'</span>':"";
  return '<div class="ev'+(i===sel?" sel":"")+'" data-i="'+i+'"><span class="min">'+e.minute+"'</span><strong>"+esc(name)+'</strong><span class="badge" style="background:'+(e.team==="home"?"#fbbf24":"#38bdf8")+'">'+t[e.type]+'</span><span>'+esc(e.note||"")+'</span>'+badge+'</div>';}).join("");
 document.getElementById("stretches").innerHTML=d.stretches.length?d.stretches.map(s=>{
  const name=s.team==="home"?d.home:d.away;
  return '<span class="stretch" style="border-color:'+(s.team==="home"?"#fbbf24":"#38bdf8")+'">'+esc(name)+" "+s.start+"'–"+s.end+"' · "+signed(s.peak)+'</span>';}).join(""):'<p class="note">'+t.nostretch+'</p>';
 const det=document.getElementById("detail");
 if(sel>=0&&d.events[sel]){const e=d.events[sel];
  det.textContent=e.minute+"' · "+(e.team==="home"?d.home:d.away)+" · "+t[e.type]+(e.note?" — "+e.note:"");}
 else det.textContent="";
 document.querySelectorAll("[data-i]").forEach(el=>el.onclick=()=>{sel=+el.dataset.i;render();});
 scrubOut();}
function scrubOut(){if(!data)return;const t=I18N[lang];
 const m=+document.getElementById("scrub").value,v=valueAt(m);
 const who=Math.abs(v)<0.25?t.level:((v>0?data.home:data.away)+" "+t.ontop);
 document.getElementById("scrub-out").textContent=m+"' · "+t.momentum+" "+signed(v)+" · "+who;}
document.getElementById("scrub").oninput=scrubOut;
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1702-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/track",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=-1; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({home:"Amber FC",away:"Harbor United",events:[{minute:23,team:"home",type:"goal",note:"Opener"},{minute:41,team:"away",type:"goal",note:"Equalizer"}]},null,2);
apply();
</script></body></html>
"""
