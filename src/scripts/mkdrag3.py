s=open('/home/claude/drag-game.html').read()
def rep3(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep3("""    <label>카메라 화면 (내 모습)</label>""","""    <label>🔊 발음 듣기 (맞히면 영어로 읽어 줘요)</label>
    <div class="row" data-k="voice"><button class="opt on" data-v="on">켜기</button><button class="opt" data-v="off">끄기</button></div>
    <label>카메라 화면 (내 모습)</label>""")
rep3("mode:'word', ctrl:(","mode:'word', voice:'on', ctrl:(")
rep3("(k==='dir'||k==='cam'||k==='mode'||k==='ctrl')","(k==='dir'||k==='cam'||k==='mode'||k==='ctrl'||k==='voice')")
rep3('<button class="opt" id="rankBtn" style="margin-top:18px">🏆 순위 보기</button>','<div class="row" style="margin-top:18px"><button class="opt" id="rankBtn">🏆 순위 보기</button><button class="opt" id="dexBtn">🐾 손님 도감 · 우리 반 기록</button></div>')
rep3('<div class="screen hide" id="end">','''<div class="screen hide" id="dexScreen" style="z-index:6">
  <div class="card" style="text-align:center">
    <p class="big">우리 반 기록</p>
    <div id="dexProg"></div>
    <h3 style="font-size:26px;margin:16px 0 8px">🐾 손님 도감</h3>
    <div id="dexGrid" class="dexgrid"></div>
    <button class="go" id="dexClose">닫기</button>
    <button class="opt" id="dexReset" style="margin-top:14px">기록 처음부터</button>
  </div>
</div>
<div class="screen hide" id="end">''')
rep3('    <p class="msg big2" id="saveMsg"></p>','    <div id="titles" class="titles"></div>\n    <p class="msg big2" id="saveMsg"></p>\n    <div id="endProg"></div>')
rep3('.hud{','''.dexgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:12px}
.dex{background:#fffbea;border:5px solid var(--ink);border-radius:18px;padding:8px 4px;font-size:18px}
.dex img{width:84px;height:84px;object-fit:contain;display:block;margin:0 auto 4px}
.dex.lock img{filter:brightness(0) opacity(.25)}
.dex.lock{color:#9a93b0;font-size:14px}
.pbar{background:#fffbea;border:5px solid var(--ink);border-radius:999px;height:30px;overflow:hidden;margin:6px 0 14px}
.pbar>i{display:block;height:100%;background:#ffd23f;border-right:4px solid var(--ink)}
.plabel{display:flex;justify-content:space-between;gap:8px;font-size:20px;text-align:left}
.titles{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:8px 0}
.titles span{background:#ffd23f;border:4px solid var(--ink);border-radius:999px;padding:6px 16px;font-size:22px;box-shadow:0 4px 0 var(--ink)}
.hud{''')
rep3("  players=[]; parts=[]; texts=[]; trail=[]; hgs=[]; mouseGrab=null;","  prog=loadProg(); lvW=shopLv(); lvT=routeLv(); newbie=null; try{ speechSynthesis.getVoices(); }catch(e){}\n  players=[]; parts=[]; texts=[]; trail=[]; hgs=[]; mouseGrab=null;")
rep3("  bad(){","  gold(){ try{ const t=ac.currentTime; [84,88,91,96].forEach((n,i)=>tone(n,t+i*0.06,0.18,'triangle',0.1)); }catch(e){} },\n  fever(){ try{ const t=ac.currentTime; [72,76,79,84,79,84,88].forEach((n,i)=>tone(n,t+i*0.07,0.12,'square',0.1)); }catch(e){} },\n  bad(){")
rep3("  $('saveMsg').textContent=msgs.join('  ·  ');","""  $('saveMsg').textContent=msgs.join('  ·  ');
  { const today=new Date().toDateString(), all2=loadRank().filter(r=>r.time===opts.time&&new Date(r.ts).toDateString()===today).sort((a,b)=>b.score-a.score);
    const box=$('titles'); box.innerHTML='';
    players.forEach((p,i)=>{ const t=titlesFor(p,all2.length&&all2[0].id===ids[i]); const rec=all.find(r=>r.id===ids[i]); if(rec&&t.length) rec.title=t.join(' ');
      t.forEach(x=>{ const sp=document.createElement('span'); sp.textContent=(opts.players===2?`${names[i]} `:'')+x; box.appendChild(sp); }); });
    saveRank(all.slice(-500)); renderBoard($('endBoard'),opts.time,ids); }
  saveProg(); progHTML($('endProg'));""")
rep3("    const ex=document.createElement('span'); ex.className='ex'; ex.textContent=`정답 ${r.right}개 · ${r.mode}`;","    const ex=document.createElement('span'); ex.className='ex'; ex.textContent=r.title?r.title:`정답 ${r.right}개 · ${r.mode}`;")
rep3("loadList();\nlet lastCount=-1;",r"""loadList();
function bar(el,label,right,ratio){ const l=document.createElement('div'); l.className='plabel'; const a=document.createElement('span'); a.textContent=label; const b=document.createElement('span'); b.textContent=right; l.append(a,b);
  const pb=document.createElement('div'); pb.className='pbar'; const i=document.createElement('i'); i.style.width=Math.round(Math.max(0,Math.min(1,ratio))*100)+'%'; pb.appendChild(i); el.append(l,pb); }
function progHTML(el){ el.innerHTML=''; prog=loadProg();
  const a=shopLv(), b=routeLv(), na=SHOP[a+1], nb=ROUTE[b+1];
  bar(el,`🏪 ${SHOP[a].name}`,na?`${na.name}까지 ${na.need-prog.ptsW}점`:'최고 단계!',na?(prog.ptsW-SHOP[a].need)/(na.need-SHOP[a].need):1);
  bar(el,`🚂 ${ROUTE[b].name}`,nb?`${nb.name}까지 문장 ${nb.need-prog.sents}개`:'모든 노선 개통!',nb?(prog.sents-ROUTE[b].need)/(nb.need-ROUTE[b].need):1);
  const nx=prog.dex.length; bar(el,`🐾 손님 ${prog.dex.length}/${ROSTER.length}`,nx<ROSTER.length?`다음 손님까지 대접 ${Math.max(0,UNLOCK[nx]-prog.served)}번`:'모두 모았어요!',nx<ROSTER.length?prog.served/UNLOCK[nx]:1); }
function openDex(){ progHTML($('dexProg')); const g=$('dexGrid'); g.innerHTML='';
  ROSTER.forEach((r,i)=>{ const has=prog.dex.includes(i), d=document.createElement('div'); d.className='dex'+(has?'':' lock'); const im=document.createElement('img'); im.alt=''; if(ASSETS[r.k]) im.src=ASSETS[r.k];
    const t=document.createElement('div'); t.textContent=has?r.name:`대접 ${UNLOCK[i]}번`; d.append(im,t); g.appendChild(d); });
  $('dexScreen').classList.remove('hide'); dexArm=false; $('dexReset').textContent='기록 처음부터'; }
let dexArm=false;
$('dexBtn').addEventListener('click',openDex);
$('dexClose').addEventListener('click',()=>$('dexScreen').classList.add('hide'));
$('dexReset').addEventListener('click',()=>{ if(!dexArm){ dexArm=true; $('dexReset').textContent='정말 처음부터 할까요? 한 번 더 누르면 지워져요'; return; } try{ localStorage.removeItem('drag_prog_v1'); }catch(e){} openDex(); });
let lastCount=-1;""")
s=s.replace("for(const id of ['setup','end','rankScreen'])","for(const id of ['setup','end','rankScreen','dexScreen'])")
import re
s=re.sub(r"BG\.(space|forest)\.src='data:image/jpeg;base64,[^']*';\n","",s)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate;",1)
open('/home/claude/t/drag.html','w').write(t)

# ---- 4차: 이름 Grab & Go! + 파스텔 뽀용 색
s=open('/home/claude/drag-game.html').read()
def rep4(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep4("<title>끌어다 맞춰요!</title>","<title>Grab &amp; Go!</title>")
rep4('<h1 class="logo">끌어다 <b>맞춰요!</b></h1>','<h1 class="logo">Grab <b>&amp;</b> Go!</h1>')
rep4(":root{--ink:#2b2340;--sky:#7fd3ff;--sun:#ffd23f;--red:#ff5470;--grass:#5cc95c}",
     ":root{--ink:#4a3a5c;--sky:#bfe6ff;--sun:#ffe08f;--red:#ff9ec4;--grass:#bfeab8;--pink:#ffd3e6;--mint:#c8f1dd;--lav:#e2d5ff;--cream:#fffaf4}")
rep4(".opt.on{background:#6cc8ff}",".opt.on{background:var(--pink)}\n.opt{background:var(--cream)!important}.opt.on{background:var(--pink)!important}")
rep4(".logo b{color:var(--red)}",".logo{font-family:'Lilita One','Jua';color:#ffc7de!important;-webkit-text-stroke:9px var(--ink)!important}\n.logo b{color:#bfe3ff}")
s=s.replace(".card{position:relative;background:#fff;",".card{position:relative;background:var(--cream);",1)
s=s.replace("border-radius:24px;background:var(--red);color:#fff;","border-radius:24px;background:var(--red);color:#fff;",1)
s+="" 
# 게임 안 색 (카드 띠, 반짝이, 경고색)
s=s.replace("const COLORS=['#ff5470','#ffb703','#3a9bff','#22c983','#a46bff','#ff7a2f','#ff6fb5'];","const COLORS=['#ffb3cf','#ffd99a','#b5defc','#bfeec4','#d9c6ff','#ffc8a8','#a8e6e0'];",1)
s=s.replace("ctx.fillStyle=left<=10?'#ff5470':'#fffaf0'; ctx.fill();","ctx.fillStyle=left<=10?'#ff9ec4':'#fffaf0'; ctx.fill();",1)
s=s.replace("rr(x-w/2,y-h/2,w,h,16*U); fs('#fff8ea');","rr(x-w/2,y-h/2,w,h,16*U); fs('#fffaf4');",1)
s=s.replace("ctx.fillStyle=c.col; ctx.fillRect(x-w/2,y-h/2,w,h*0.18);","ctx.fillStyle=c.col; ctx.fillRect(x-w/2,y-h/2,w,h*0.22);",1)
s=s.replace(".titles span{background:#ffd23f;",".titles span{background:var(--pink);",1)
s=s.replace(".pbar>i{display:block;height:100%;background:#ffd23f;",".pbar>i{display:block;height:100%;background:linear-gradient(90deg,#ffc7de,#c8e6ff);",1)
s=s.replace("ol.rank li.hi{background:#ffe66d;","ol.rank li.hi{background:#fff0b8;",1)
s=s.replace("--ink:#2b2340","--ink:#4a3a5c")
import re
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate;",1)
open('/home/claude/t/drag.html','w').write(t)

# ---- 5차: 민트 베이커리 + 무지개 제목
s=open('/home/claude/drag-game.html').read()
def rep5(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep5('<h1 class="logo">Grab <b>&amp;</b> Go!</h1>','<h1 class="logo"><span style="color:#ff9fb2">Gr</span><span style="color:#ffc57a">ab</span> <span style="color:#7fd1b0">&amp;</span> <span style="color:#8fc4ff">G</span><span style="color:#c3a6ff">o!</span></h1>')
rep5(".hud{",""".logo{-webkit-text-stroke:9px #5d4a6e!important;paint-order:stroke fill;text-shadow:0 5px 0 #5d4a6e!important;font-family:'Lilita One','Jua'!important;letter-spacing:1px}
.card{background:#fffaf0!important;border:4px dashed #9ad9c0!important;box-shadow:0 10px 0 #c9eedd!important;color:#3b5a4f}
.sub,label,.note{color:#5d7c70!important}
.opt{background:#fff!important;border:3px solid #c9eedd!important;box-shadow:0 4px 0 #c9eedd!important;color:#3b5a4f!important}
.opt.on{background:#c9eedd!important;border-color:#7fd1b0!important;box-shadow:0 4px 0 #7fd1b0!important}
.go{background:#7fd1b0!important;border:none!important;box-shadow:0 8px 0 #5cb894!important;-webkit-text-stroke:0!important;color:#fff!important}
.go:active{box-shadow:0 2px 0 #5cb894!important}
textarea,input.name{border:3px solid #c9eedd!important;background:#fff!important;color:#3b5a4f}
.big{color:#7fd1b0!important;-webkit-text-stroke:0!important;text-shadow:0 4px 0 #e3f6ee!important;font-family:'Lilita One','Jua'}
.titles span{background:#c9eedd!important;border:3px solid #7fd1b0!important;box-shadow:0 4px 0 #7fd1b0!important;color:#1f6b52}
.pbar{border:3px solid #9ad9c0!important}.pbar>i{background:linear-gradient(90deg,#7fd1b0,#8fc4ff)!important;border-right:0!important}
ol.rank{border:3px solid #9ad9c0!important}ol.rank li.hi{background:#fff3c4!important}
.dex{border:3px solid #c9eedd!important}
.scores div{border:3px solid #9ad9c0!important;background:#fff!important}
.hud button{border:3px solid #9ad9c0!important;box-shadow:0 4px 0 #9ad9c0!important}
.hud{""")
rep5("const COLORS=['#ffb3cf','#ffd99a','#b5defc','#bfeec4','#d9c6ff','#ffc8a8','#a8e6e0'];","const COLORS=['#7fd1b0','#ffc57a','#8fc4ff','#ff9fb2'];")
# 카드: 테두리를 띠 색으로 부드럽게
rep5("rr(x-w/2,y-h/2,w,h,16*U); fs();\n  ctx.font=","rr(x-w/2,y-h/2,w,h,16*U); ctx.lineWidth=LW*1.1; ctx.strokeStyle=c.col; ctx.stroke();\n  ctx.font=")
s=s.replace("linear-gradient(#ffe6f266,#e6f2ff66)","linear-gradient(#e3f6ee88,#fffaf088)")
import re
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 6차: 캡처(사진)로 단어 목록 불러오기 (Tesseract.js, 한글+영어 글자 인식)
s=open('/home/claude/drag-game.html').read()
def rep6(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep6('    <textarea id="words"></textarea>','''    <div class="row" style="margin:0 0 8px"><button class="opt" id="ocrBtn" type="button">📷 캡처·사진으로 불러오기</button><span class="note" style="align-self:center">캡처한 뒤 이 화면에서 Ctrl+V 해도 돼요</span></div>
    <input type="file" id="ocrFile" accept="image/*" style="display:none">
    <p class="note" id="ocrMsg" style="min-height:0"></p>
    <textarea id="words"></textarea>''')
rep6("loadList();\nfunction bar(",r"""loadList();
// 📷 캡처한 단어장 그림에서 글자를 읽어 목록으로 바꿈 (처음 한 번은 인식 프로그램을 받느라 조금 걸림)
let ocrWorker=null;
function loadScript(src){ return new Promise((ok,no)=>{ const sc=document.createElement('script'); sc.src=src; sc.onload=ok; sc.onerror=no; document.head.appendChild(sc); }); }
function linesToList(text){
  const out=[];
  for(let raw of text.split('\n')){
    const l=raw.replace(/^\s*[\d①-⑳]+[\.\)\]]?\s*/,'').replace(/[|_]/g,' ').trim(); if(!l) continue;
    if(opts.mode==='sent'){ const en=(l.match(/[A-Za-z][A-Za-z0-9 ,'’\-]*[.!?]?/)||[''])[0].trim(), ko=(l.match(/[가-힣][가-힣0-9 ,.~?!()'’\-]*/)||[''])[0].trim(); if(en.split(/\s+/).length>=2) out.push(ko?`${en} = ${ko}`:en); }
    else { const en=(l.match(/[A-Za-z][A-Za-z '\-]*/)||[''])[0].replace(/[\s\-]+$/,'').trim(), ko=(l.match(/[가-힣][가-힣 ,~()\-]*/)||[''])[0].trim(); if(en&&ko) out.push(`${en} - ${ko}`); }
  }
  return out;
}
async function ocrImage(file){
  const m=$('ocrMsg'); m.textContent='글자를 읽고 있어요… (처음 한 번은 30초쯤 걸릴 수 있어요)';
  try{
    if(!window.Tesseract) await loadScript('https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js');
    if(!ocrWorker) ocrWorker=await Tesseract.createWorker(['kor','eng']);
    const {data}=await ocrWorker.recognize(file);
    const list=linesToList(data.text||'');
    if(!list.length){ m.textContent='글자를 찾지 못했어요. 단어와 뜻이 잘 보이게 다시 캡처해 주세요.'; return; }
    $('words').value=list.join('\n'); try{ localStorage.setItem(SKEY(),$('words').value); }catch(e){}
    m.textContent=`${list.length}개를 불러왔어요. 틀린 글자가 있을 수 있으니 한 번 확인하고 고쳐 주세요.`;
  }catch(e){ console.log(e); m.textContent='글자 인식을 불러오지 못했어요. 인터넷 연결을 확인해 주세요.'; }
}
$('ocrBtn').addEventListener('click',()=>$('ocrFile').click());
$('ocrFile').addEventListener('change',e=>{ const f=e.target.files&&e.target.files[0]; if(f) ocrImage(f); e.target.value=''; });
addEventListener('paste',e=>{ if($('setup').classList.contains('hide')) return; const it=[...(e.clipboardData?.items||[])].find(i=>i.type.startsWith('image/')); if(it){ e.preventDefault(); ocrImage(it.getAsFile()); } });
function bar(""")
import re
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 7차: 일시정지
s=open('/home/claude/drag-game.html').read()
def rep7(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep7('<button id="musicBtn" title="음악 끄기/켜기">🎵</button><button id="stopBtn" title="그만하기">✕</button></div>',
     '<span style="display:flex;gap:8px"><button id="musicBtn" title="음악 끄기/켜기">🎵</button><button id="pauseBtn" title="잠깐 멈추기 (스페이스)">⏸</button></span><button id="stopBtn" title="그만하기">✕</button></div>\n<div class="screen hide" id="pauseScreen" style="z-index:7;background:#fffaf0cc!important"><div class="card" style="text-align:center;max-width:520px"><p class="big">잠깐 멈춤</p><button class="go" id="resumeBtn">계속하기 ▶</button><p class="note" style="margin-top:10px;text-align:center">스페이스 바를 눌러도 다시 시작돼요</p></div></div>')
rep7("$('stopBtn').addEventListener('click',()=>{ if(phase==='play') endAt=0; });","""$('stopBtn').addEventListener('click',()=>{ if(phase==='play'){ setPause(false); endAt=0; } });
function setPause(v){ if(phase!=='play'&&v) return; paused=v; $('pauseScreen').classList.toggle('hide',!v); $('pauseBtn').textContent=v?'▶':'⏸'; if(v){ bgmStop(); try{ speechSynthesis.cancel(); }catch(e){} } else if(musicOn&&phase==='play') bgmStart(); }
$('pauseBtn').addEventListener('click',()=>setPause(!paused));
$('resumeBtn').addEventListener('click',()=>setPause(false));
addEventListener('keydown',e=>{ if((e.code==='Space'||e.key==='p'||e.key==='P')&&phase==='play'&&!/INPUT|TEXTAREA/.test(document.activeElement.tagName)){ e.preventDefault(); setPause(!paused); } });""")
rep7("  prog=loadProg(); lvW=shopLv();","  paused=false; try{ $('pauseScreen').classList.add('hide'); $('pauseBtn').textContent='⏸'; }catch(e){}\n  prog=loadProg(); lvW=shopLv();")
import re
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 8차: 손 중복 제거 + 시작 시 전체화면
s=open('/home/claude/drag-game.html').read()
def rep8(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep8("  lastTips=tips; detFresh=true; detT=performance.now();","""  { const keep=[]; for(const t of tips){ if(!t.main){ keep.push(t); continue; } if(keep.some(k=>k.main&&Math.hypot(k.px-t.px,k.py-t.py)<Math.max(W*0.08,t.pr*0.6))) continue; keep.push(t); } tips=keep; } // 같은 손이 두 번 잡히면 하나로
  lastTips=tips; detFresh=true; detT=performance.now();""")
rep8("$('startBtn').addEventListener('click',async()=>{","$('startBtn').addEventListener('click',async()=>{\n  try{ if(!document.fullscreenElement&&matchMedia('(pointer:fine)').matches) document.documentElement.requestFullscreen().catch(()=>{}); }catch(e){}")
open('/home/claude/drag-game.html','w').write(s)
import re
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 9차: 진행 순서·타이머 끄기·발표화면 켜기/끄기·복습 PPT
s=open('/home/claude/drag-game.html').read()
def rep9(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep9('<div class="row" data-k="time"><button class="opt" data-v="60">60초</button><button class="opt on" data-v="90">90초</button><button class="opt" data-v="120">120초</button></div>',
 '''<div class="row" data-k="time"><button class="opt" data-v="60">60초</button><button class="opt on" data-v="90">90초</button><button class="opt" data-v="120">120초</button><button class="opt" data-v="0">⏱ 끄기 (끝까지)</button></div>
    <label>문제 순서</label>
    <div class="row" data-k="order"><button class="opt on" data-v="rand">🎲 랜덤 (계속 나와요)</button><button class="opt" data-v="seq">1️⃣ 목록 순서대로 한 번씩</button><button class="opt" data-v="once">🔀 섞어서 한 번씩 (중복 없이)</button></div>
    <p class="note">"한 번씩"을 고르면 목록을 다 맞히면 끝나요. 시간을 끄면 돌아가며 천천히 할 수 있어요.</p>
    <div id="showBox"><label>문장 완성 후 크게 보여 주기</label>
    <div class="row" data-k="show"><button class="opt on" data-v="on">켜기</button><button class="opt" data-v="off">끄기</button></div></div>
    <label>📖 게임 끝나고 다 같이 읽기 (PPT 복습)</label>
    <div class="row" data-k="review"><button class="opt on" data-v="both">영어+뜻 함께</button><button class="opt" data-v="ek">영어 → 뜻</button><button class="opt" data-v="ke">뜻 → 영어</button><button class="opt" data-v="off">안 하기</button></div>''')
rep9('<div class="row" style="margin-top:18px"><button class="opt" id="rankBtn">',
     '<div class="row" style="margin-top:18px"><button class="opt" id="pptBtn">📖 복습 PPT 먼저 보기</button><button class="opt" id="rankBtn">')
rep9("(k==='dir'||k==='cam'||k==='mode'||k==='ctrl'||k==='voice')","(k==='dir'||k==='cam'||k==='mode'||k==='ctrl'||k==='voice'||k==='order'||k==='show'||k==='review')")
rep9("mode:'word', voice:'on',","mode:'word', voice:'on', order:'rand', show:'on', review:'both',")
rep9("  for(let i=0;i<opts.players;i++){ const p=makePlayer(i,opts.players); players.push(p); if(opts.mode==='word') wordStart(p); else sentStart(p); }",
     "  for(let i=0;i<opts.players;i++){ const p=makePlayer(i,opts.players); p.queue=makeQueue(opts.mode==='word'?words:sents); p.total=p.queue?p.queue.length:0; players.push(p); if(opts.mode==='word') wordStart(p); else sentStart(p); }")
rep9("endAt=now+opts.time*1000;","endAt=now+opts.time*1000; if(!opts.time) endAt=now+1e10;")
rep9("const left=phase==='count'?opts.time:Math.max(0,Math.ceil((endAt-now)/1000));","const left=phase==='count'?(opts.time||999):Math.max(0,Math.ceil((endAt-now)/1000));")
rep9("ctx.fillStyle=left<=10?'#fff':INK; ctx.fillText(String(left),fcx,fcy+2); }","ctx.fillStyle=left<=10?'#fff':INK; ctx.fillText(opts.time?String(left):'∞',fcx,fcy+2); }")
rep9("cv.width=W*d; cv.height=H*d; ctx.setTransform(d,0,0,d,0,0); makeWorld(); }","cv.width=W*d; cv.height=H*d; ctx.setTransform(d,0,0,d,0,0); makeWorld(); try{ if(phase==='play'||phase==='count') relayout(); }catch(e){} }")
rep9("  $('end').classList.remove('hide'); setupSave();\n}","  $('end').classList.remove('hide'); setupSave();\n  if(opts.review!=='off'){ $('end').classList.add('hide'); openPPT('after'); }\n}")
rep9("  try{ if(!document.fullscreenElement&&matchMedia('(pointer:fine)').matches) document.documentElement.requestFullscreen().catch(()=>{}); }catch(e){}",
     "  let fsWait=null; try{ if(!document.fullscreenElement&&matchMedia('(pointer:fine)').matches) fsWait=document.documentElement.requestFullscreen().catch(()=>{}); }catch(e){}")
rep9("  if(opts.ctrl==='touch'){ $('msg').textContent=''; await document.fonts.ready; resize(); startGame(); return; }",
     "  if(fsWait){ await fsWait; await new Promise(r=>setTimeout(r,250)); }\n  if(opts.ctrl==='touch'){ $('msg').textContent=''; await document.fonts.ready; resize(); startGame(); return; }")
# 문장 모드에서만 '크게 보여 주기' 줄
PPT_HTML='''
<div id="ppt" class="hide">
  <div class="pptTop"><div class="pptDir"><button data-d="both">영어+뜻</button><button data-d="ek">영어 → 뜻</button><button data-d="ke">뜻 → 영어</button></div><span id="pptNo"></span><button id="pptX" title="닫기">✕</button></div>
  <div id="pptCard"><div id="pptMain"></div><div id="pptSub"></div></div>
  <div class="pptNav"><button id="pptPrev">◀</button><button id="pptSay">🔊</button><button id="pptNext">▶</button></div>
  <p class="pptHint">→ · 스페이스 · 클릭: 다음 &nbsp; ← : 이전</p>
</div>
<style>
#ppt{position:fixed;inset:0;z-index:20;background:linear-gradient(#e3f6ee,#fffaf0);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2vh;font-family:Jua,sans-serif;color:#3d2f4f}
#ppt.hide{display:none}
.pptTop{position:absolute;top:14px;left:16px;right:16px;display:flex;align-items:center;justify-content:space-between;gap:10px}
.pptDir{display:flex;gap:8px}.pptDir button,.pptNav button,#pptX{font-family:Jua,sans-serif;font-size:clamp(16px,1.6vw,24px);border:3px solid #5d4a6e;border-radius:999px;background:#fff;padding:6px 16px;cursor:pointer;color:#3d2f4f}
.pptDir button.on{background:#7fd1b0}
#pptNo{font-size:clamp(20px,2.2vw,34px)}
#pptCard{width:min(88vw,1500px);min-height:58vh;background:#fff;border:6px solid #5d4a6e;border-radius:40px;box-shadow:0 12px 0 #5d4a6e33;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4vh;padding:4vh 4vw;box-sizing:border-box;cursor:pointer;text-align:center;border-top:28px solid #7fd1b0}
#pptMain{font-size:clamp(56px,9vw,170px);line-height:1.15;word-break:keep-all}
#pptMain.fin{font-size:clamp(40px,5.5vw,100px)}
#pptMain.sent{font-size:clamp(40px,5.2vw,104px)}
#pptMain.en,#pptSub.en{font-family:'Lilita One',Jua,sans-serif;letter-spacing:.5px}
#pptSub{font-size:clamp(36px,5vw,96px);color:#6b5a7e;line-height:1.2;word-break:keep-all}
#pptSub.sent{font-size:clamp(30px,3.6vw,72px)}
#pptSub.q{color:#c9bcd6;font-size:clamp(28px,3vw,56px)}
.pptNav{display:flex;gap:16px}.pptNav button{font-size:clamp(24px,2.6vw,40px);padding:6px 30px}
.pptHint{margin:0;font-size:clamp(14px,1.2vw,18px);color:#8a7a9a}
#pptEndBtns{display:flex;gap:14px;flex-wrap:wrap;justify-content:center}
#pptEndBtns button{font-family:Jua,sans-serif;font-size:clamp(22px,2.4vw,38px);border:4px solid #5d4a6e;border-radius:999px;background:#ffc57a;padding:10px 34px;cursor:pointer;color:#3d2f4f}
</style>
<script>
const ppt={items:[],i:0,rev:false,dir:'both',ctx:'pre'};
function pptItems(){ const t=document.getElementById('words').value; return opts.mode==='word'?parseWords(t).map(w=>({en:w.en,ko:w.ko})):parseSents(t).map(s=>({en:s.en,ko:s.ko})); }
function openPPT(ctx){ ppt.items=pptItems(); if(!ppt.items.length){ $('msg').textContent='목록이 비어 있어요.'; return; }
  ppt.i=0; ppt.ctx=ctx; ppt.rev=false; ppt.dir=opts.review==='off'?'both':opts.review; $('ppt').classList.remove('hide'); renderPPT(true); }
function closePPT(go){ $('ppt').classList.add('hide'); try{ speechSynthesis.cancel(); }catch(e){}
  if(ppt.ctx==='after'){ $('end').classList.remove('hide'); } else if(go){ $('startBtn').click(); } }
function pptSay(){ const it=ppt.items[ppt.i]; if(!it||opts.voice==='off') return; try{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(it.en); u.lang='en-US'; u.rate=0.85; speechSynthesis.speak(u); }catch(e){} }
function renderPPT(speak){ const n=ppt.items.length, M=$('pptMain'), S=$('pptSub'), sent=opts.mode==='sent';
  document.querySelectorAll('.pptDir button').forEach(b=>b.classList.toggle('on',b.dataset.d===ppt.dir));
  const old=document.getElementById('pptEndBtns'); if(old) old.remove();
  if(ppt.i>=n){ $('pptNo').textContent=''; M.className='fin'; S.className='sent'; M.textContent='다 같이 읽었어요! 👏'; S.textContent=ppt.ctx==='after'?'잘했어요! 이제 자리에 앉아요':'이제 게임으로 확인해 봐요!';
    const d=document.createElement('div'); d.id='pptEndBtns';
    const mk=(t,f)=>{ const b=document.createElement('button'); b.textContent=t; b.onclick=e=>{ e.stopPropagation(); f(); }; d.appendChild(b); };
    if(ppt.ctx==='after') mk('🏆 결과 보기',()=>closePPT()); else { mk('▶ 게임 시작',()=>closePPT(true)); mk('처음 화면으로',()=>closePPT()); }
    $('pptCard').appendChild(d); return; }
  const it=ppt.items[ppt.i]; $('pptNo').textContent=(ppt.i+1)+' / '+n;
  const enFirst=ppt.dir!=='ke', main=enFirst?it.en:it.ko, sub=enFirst?it.ko:it.en;
  M.className=(enFirst?'en':'')+(sent?' sent':''); M.textContent=main;
  if(ppt.dir==='both'||ppt.rev){ S.className=(enFirst?'':'en')+(sent?' sent':''); S.textContent=sub||''; }
  else { S.className='q'; S.textContent='? (눌러서 정답 보기)'; }
  if(speak&&(enFirst||ppt.rev)) pptSay(); }
function pptNext(){ const n=ppt.items.length; if(ppt.i>=n) return; if(ppt.dir!=='both'&&!ppt.rev){ ppt.rev=true; renderPPT(ppt.dir==='ke'); return; } ppt.i++; ppt.rev=false; renderPPT(true); }
function pptPrev(){ if(ppt.rev){ ppt.rev=false; renderPPT(false); return; } if(ppt.i>0){ ppt.i--; ppt.rev=ppt.dir!=='both'; renderPPT(false); } }
$('pptCard').addEventListener('click',e=>{ if(e.target.closest('#pptEndBtns')) return; pptNext(); });
$('pptNext').addEventListener('click',pptNext); $('pptPrev').addEventListener('click',pptPrev); $('pptSay').addEventListener('click',pptSay);
$('pptX').addEventListener('click',()=>closePPT());
document.querySelectorAll('.pptDir button').forEach(b=>b.addEventListener('click',()=>{ ppt.dir=b.dataset.d; ppt.rev=false; renderPPT(false); }));
addEventListener('keydown',e=>{ if($('ppt').classList.contains('hide')) return;
  if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){ e.preventDefault(); e.stopImmediatePropagation(); pptNext(); }
  else if(['ArrowLeft','PageUp'].includes(e.key)){ e.preventDefault(); pptPrev(); }
  else if(e.key==='Escape') closePPT(); },true);
$('pptBtn').addEventListener('click',()=>openPPT('pre'));
</script>
'''
# 스크립트는 모듈 다음에 와야 $ 등을 쓸 수 있으므로 </body> 앞에 넣되, 모듈 안 함수들을 window로 노출
_h,_js=PPT_HTML.split('<script>'); _js=_js.replace('</script>','')
rep9('<script type="module">',_h+'<script type="module">')
_i=s.rindex('</script>'); _i=s.rindex('}',0,_i); s=s[:_i]+_js+s[_i:]
open('/home/claude/drag-game.html','w').write(s)
import re
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
s=open('/home/claude/drag-game.html').read()
a="  $('dirBox').style.display=opts.mode==='word'?'':'none';"; assert a in s
s=s.replace(a,a+" try{ $('showBox').style.display=opts.mode==='sent'?'':'none'; }catch(e){}",1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 10차: '조작' 선택 없애기 — 카메라를 켜 보고, 안 되면 바로 마우스·터치로 시작 (둘 다 늘 동작)
s=open('/home/claude/drag-game.html').read()
def rep10(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep10('<label>조작</label>\n    <div class="row" data-k="ctrl">','<label style="display:none">조작</label>\n    <div class="row" data-k="ctrl" style="display:none">')
rep10("ctrl:(matchMedia('(pointer: coarse)').matches?'touch':'cam')","ctrl:'cam'")
rep10("if(!ok){ $('msg').textContent=camErr+' (지금은 마우스 클릭 모드로 할 수 있어요 — 아래 버튼을 한 번 더 누르면 시작)'; $('startBtn').textContent='마우스로 시작'; if(!mouseOK){ mouseOK=true; return; } } else $('msg').textContent='';",
      "if(!ok){ $('msg').textContent=camErr+' — 마우스·터치로 시작할게요.'; } else $('msg').textContent='';")
rep10('<p class="note" style="text-align:center">카메라가 안 되면 마우스로 카드를 끌어다 놓을 수도 있어요.</p>','<p class="note" style="text-align:center">카메라 손 인식과 마우스·터치가 함께 돼요. 카메라가 없거나 막혀 있으면 마우스·터치로만 해요.</p>')
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 11차: 버튼 줄이기(설정 접기·위쪽 메뉴), PPT 무한 반복·끝 화면 버튼, 시간 끄면 시계 대신 진행 수, 더 좋은 목소리
s=open('/home/claude/drag-game.html').read()
def rep11(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
# 1) PPT 복습 줄 삭제
i=s.index('    <label>📖 게임 끝나고 다 같이 읽기 (PPT 복습)</label>'); j=s.index('    <label>🔊 발음 듣기',i); s=s[:i]+s[j:]
# 2) 주문 방식~카메라 화면을 '설정 더 보기'로 접기
i=s.index('    <div id="dirBox"><label>주문 방식</label>'); j=s.index('    <div class="row" style="margin-top:18px"><button class="opt" id="pptBtn">',i)
s=s[:i]+'    <details id="more"><summary>⚙️ 설정 더 보기 <span class="note" id="moreSum"></span></summary>\n'+s[i:j]+'    </details>\n'+s[j:]
# 3) PPT·순위·기록 버튼은 카드 밖 위쪽 메뉴로
i=s.index('    <div class="row" style="margin-top:18px"><button class="opt" id="pptBtn">'); j=s.index('</div>',s.index('dexBtn',i))+6
row=s[i:j]; s=s[:i]+s[j:]
row=row.replace('<div class="row" style="margin-top:18px">','<div id="topMenu">').replace('📖 복습 PPT 먼저 보기','📖 PPT 복습').replace('🏆 순위 보기','🏆 순위').replace('🐾 손님 도감 · 우리 반 기록','🐾 우리 반 기록')
rep11('<div class="screen" id="setup">\n','<div class="screen" id="setup">\n'+row.strip()+'\n')
rep11('</head>','''<style>
#topMenu{position:fixed;top:12px;right:14px;z-index:8;display:flex;gap:8px}
#topMenu .opt{margin:0;font-size:17px;padding:8px 16px;background:#fff}
#more{margin-top:14px;border:3px dashed #c9bcd6;border-radius:18px;padding:6px 14px}
#more>summary{cursor:pointer;font-size:20px;padding:6px 0;list-style:none}
#more>summary::-webkit-details-marker{display:none}
#more[open]>summary{margin-bottom:4px}
#pptCard{border-top:6px solid #5d4a6e!important;position:relative;overflow:hidden;padding-top:calc(4vh + 26px)!important}
#pptCard::before{content:"";position:absolute;left:0;right:0;top:0;height:26px;background:#7fd1b0}
</style>
</head>''')
# 4) 설정 기억 (한 번 정하면 다음에도 그대로)
rep11("  opts[k] = (k==='dir'","  try{ setTimeout(saveOpts,0); }catch(e){}\n  opts[k] = (k==='dir'")
s=s.replace("const ppt={items:[],i:0,rev:false,dir:'both',ctx:'pre'};","""const OKEYS=['dir','time','order','show','voice','cam'];
function saveOpts(){ try{ const o={}; OKEYS.forEach(k=>o[k]=opts[k]); localStorage.setItem('drag_opts_v1',JSON.stringify(o)); }catch(e){} moreSum(); }
function moreSum(){ try{ $('moreSum').textContent='— '+(opts.time?opts.time+'초':'시간 없음')+' · '+({rand:'랜덤',seq:'순서대로',once:'섞어서 한 번씩'})[opts.order]+(opts.voice==='on'?' · 🔊':''); }catch(e){} }
(function loadOpts(){ try{ const o=JSON.parse(localStorage.getItem('drag_opts_v1')||'{}'); for(const k of OKEYS){ if(o[k]===undefined) continue; opts[k]=o[k];
  document.querySelectorAll(`.row[data-k="${k}"] .opt`).forEach(b=>b.classList.toggle('on',String(b.dataset.v)===String(o[k]))); } }catch(e){} moreSum(); })();
const ppt={items:[],i:0,rev:false,dir:'both',ctx:'pre'};""",1)
# 5) 끝 화면: 자동 PPT 대신 '다 같이 읽기' 버튼
rep11("  if(opts.review!=='off'){ $('end').classList.add('hide'); openPPT('after'); }\n","")
rep11('<button class="go" id="againBtn">한 번 더!</button>','<button class="go" id="againBtn">한 번 더!</button>\n    <button class="opt" id="readBtn" style="font-size:24px;padding:12px 28px;margin-top:12px;background:#ffc57a">📖 다 같이 읽기 (PPT)</button>')
rep11("$('pptBtn').addEventListener('click',()=>openPPT('pre'));","$('pptBtn').addEventListener('click',()=>openPPT('pre'));\n$('readBtn').addEventListener('click',()=>{ $('end').classList.add('hide'); openPPT('after'); });")
rep11("ppt.dir=opts.review==='off'?'both':opts.review;","")
# PPT: 끝없이 돌기 (마지막 다음은 처음으로)
rep11("function pptNext(){ const n=ppt.items.length; if(ppt.i>=n) return;","function pptNext(){ const n=ppt.items.length;")
rep11("ppt.i++; ppt.rev=false; renderPPT(true); }","ppt.i=(ppt.i+1)%n; ppt.rev=false; renderPPT(true); }")
rep11("if(ppt.i>0){ ppt.i--; ppt.rev=ppt.dir!=='both'; renderPPT(false); } }","ppt.i=(ppt.i-1+ppt.items.length)%ppt.items.length; ppt.rev=ppt.dir!=='both'; renderPPT(false); }")
# 6) 시간 끄면 1인은 시계 대신 '몇 번째' 표시
rep11("    uiImg(tk,tx+shk,ty,tw,th);\n","""    if(!opts.time&&opts.players===1&&players[0]){ const p=players[0], bw=tw*1.05, bh=th*0.62, bx=10, by=10;
      rr(bx+4,by+7,bw,bh,26*U); ctx.fillStyle='#5d4a6e44'; ctx.fill(); rr(bx,by,bw,bh,26*U); fs('#fffaf0');
      ctx.save(); rr(bx,by,bw,bh,26*U); ctx.clip(); ctx.fillStyle=opts.mode==='word'?'#ff9fb2':'#8fc4ff'; ctx.fillRect(bx,by,bw,bh*0.3); ctx.restore(); rr(bx,by,bw,bh,26*U); fs();
      ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=INK; ctx.font=`${Math.round(bh*0.2)}px Jua`;
      const q=p.queue&&p.total; ctx.fillText(q?(opts.mode==='word'?'몇 번째 단어':'몇 번째 문장'):'맞힌 개수',bx+bw/2,by+bh*0.16);
      const k=q?Math.min(p.total,p.total-p.queue.length+(p.done?0:1)):p.right, txt=q?`${k} / ${p.total}`:String(k);
      fit(txt,bw*0.86,Math.round(bh*0.5),"'Lilita One'"); ctx.fillText(txt,bx+bw/2,by+bh*0.63); }
    else {
    uiImg(tk,tx+shk,ty,tw,th);
""")
rep11("ctx.fillText(opts.time?String(left):'∞',fcx,fcy+2); }","ctx.fillText(opts.time?String(left):'∞',fcx,fcy+2); } }")
pass
# 순위: 시간 없음 탭
rep11('<button class="opt" data-v="120">120초</button></div>\n    <div class="board" id="rkBoard">','<button class="opt" data-v="120">120초</button><button class="opt" data-v="0">시간 없음</button></div>\n    <div class="board" id="rkBoard">')
# 7) 목소리: 브라우저에 있는 가장 자연스러운 영어 음성 고르기
rep11("const v=speechSynthesis.getVoices().find(v=>/^en(-|_)US/i.test(v.lang)); if(v) u.voice=v;","const v=bestVoice(); if(v) u.voice=v;")
rep11("function say(t){","""function bestVoice(){ try{ const vs=speechSynthesis.getVoices().filter(v=>/^en(-|_)(US|GB)/i.test(v.lang)); if(!vs.length) return null;
  const pref=[/Ava.*Natural|Emma.*Natural|Jenny.*Natural|Aria.*Natural|Michelle.*Natural/i,/Natural/i,/Google US English/i,/Samantha|Allison|Ava/i,/Google UK English Female/i,/Zira/i];
  for(const r of pref){ const v=vs.find(v=>r.test(v.name)&&/US/i.test(v.lang))||vs.find(v=>r.test(v.name)); if(v) return v; } return vs.find(v=>/US/i.test(v.lang))||vs[0]; }catch(e){ return null; } }
try{ speechSynthesis.getVoices(); speechSynthesis.onvoiceschanged=()=>{}; }catch(e){}
function say(t){""")
s=s.replace("const u=new SpeechSynthesisUtterance(it.en); u.lang='en-US'; u.rate=0.85;","const u=new SpeechSynthesisUtterance(it.en); u.lang='en-US'; u.rate=0.85; const bv=bestVoice(); if(bv) u.voice=bv;",1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 12차: 시작 카운트다운 없애기 — 바로 시작하고 'GO!'만 잠깐
s=open('/home/claude/drag-game.html').read()
def rep12(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep12("if(n!==lastCount){ lastCount=n; if(n<=3) sfx.count(n===3); }\n    if(el>=3.5){","if(n!==lastCount){ lastCount=n; if(n<=3) sfx.count(n===3); }\n    if(el>=3.5){ texts.push({x:W/2,y:H*0.45,t:0.7,txt:'GO!',col:'#ffd23f',size:Math.min(W,H)*0.22,big:true});")
rep12("    outlined(txt,W/2,H/2,Math.min(W,H)*(0.3+0.12*(1-fr))*(n>0?1:0.8),n>0?'#fff':'#ffd23f'); }","    ctx.save(); ctx.fillStyle='rgba(40,60,55,0.35)'; ctx.fillRect(0,0,W,H); ctx.restore();\n    outlined(txt,W/2,H/2,Math.min(W,H)*(0.3+0.12*(1-fr))*(n>0?1:0.8),n>0?'#fff':'#ffd23f');\n    { const nm=opts.players===2?[pName(0),pName(1)].filter(Boolean).join('  vs  '):pName(0); if(nm) outlined(nm+(opts.players===2?'':' 차례!'),W/2,H*0.8,Math.round(Math.min(W,H)*0.08),'#ffd23f'); } }")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 13차: PPT 자동 소리 켜기/끄기
s=open('/home/claude/drag-game.html').read()
def rep13(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep13('<span id="pptNo"></span><button id="pptX" title="닫기">✕</button>','<span id="pptNo"></span><span style="display:flex;gap:8px"><button id="pptMute" class="pptMute"></button><button id="pptX" title="닫기">✕</button></span>')
rep13(".pptDir button,.pptNav button,#pptX{",".pptDir button,.pptNav button,#pptX,#pptMute{")
rep13("const ppt={items:[],i:0,rev:false,dir:'both',ctx:'pre'};","""const ppt={items:[],i:0,rev:false,dir:'both',ctx:'pre',auto:true};
try{ ppt.auto=localStorage.getItem('drag_ppt_auto')!=='off'; }catch(e){}
function pptMuteLabel(){ $('pptMute').textContent=ppt.auto?'🔊 자동 읽기 켜짐':'🔇 자동 읽기 꺼짐'; }""")
rep13("  if(speak&&(enFirst||ppt.rev)) pptSay(); }","  if(speak&&ppt.auto&&(enFirst||ppt.rev)) pptSay(); }")
rep13("function pptSay(){ const it=ppt.items[ppt.i]; if(!it||opts.voice==='off') return;","function pptSay(){ const it=ppt.items[ppt.i]; if(!it) return;")
rep13("$('pptX').addEventListener('click',()=>closePPT());","""$('pptX').addEventListener('click',()=>closePPT());
$('pptMute').addEventListener('click',()=>{ ppt.auto=!ppt.auto; try{ localStorage.setItem('drag_ppt_auto',ppt.auto?'on':'off'); }catch(e){} if(!ppt.auto){ try{ speechSynthesis.cancel(); }catch(e){} } pptMuteLabel(); });
pptMuteLabel();""")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 14차: 틀린 것만 다시 보기 (PPT·끝 화면)
s=open('/home/claude/drag-game.html').read()
def rep14(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep14("  players=[]; parts=[];","  missed=[]; players=[]; parts=[];")
rep14('<div class="pptDir"><button data-d="both">','<div class="pptDir"><button id="pptMiss" style="display:none"></button><button data-d="both">')
rep14("const ppt={items:[],i:0,rev:false,dir:'both',ctx:'pre',auto:true};","const ppt={items:[],i:0,rev:false,dir:'both',ctx:'pre',auto:true,onlyMiss:false};")
rep14("function openPPT(ctx){ ppt.items=pptItems();","function openPPT(ctx,onlyMiss){ ppt.ctx=ctx; ppt.onlyMiss=!!onlyMiss&&ctx==='after'&&missed.length>0; ppt.items=pptItems();")
rep14("function pptItems(){ const t=document.getElementById('words').value; return opts.mode==='word'?parseWords(t).map(w=>({en:w.en,ko:w.ko})):parseSents(t).map(s=>({en:s.en,ko:s.ko})); }",
"""function pptItems(){ const t=document.getElementById('words').value; let a=opts.mode==='word'?parseWords(t).map(w=>({en:w.en,ko:w.ko})):parseSents(t).map(s=>({en:s.en,ko:s.ko}));
  const mb=$('pptMiss'); if(ppt.ctx==='after'&&missed.length){ mb.style.display=''; mb.textContent=ppt.onlyMiss?`❗ 틀린 것만 (${missed.length}) ✓`:`❗ 틀린 것만 (${missed.length})`; mb.classList.toggle('on',ppt.onlyMiss); } else mb.style.display='none';
  if(ppt.onlyMiss){ const b=a.filter(x=>missed.includes(x.en)); if(b.length) a=b; } return a; }""")
rep14("$('pptMute').addEventListener('click',","$('pptMiss').addEventListener('click',()=>{ ppt.onlyMiss=!ppt.onlyMiss; ppt.items=pptItems(); ppt.i=0; ppt.rev=false; renderPPT(true); });\n$('pptMute').addEventListener('click',")
# 끝 화면: 틀린 것 목록 + 버튼
rep14('<button class="opt" id="readBtn" style="font-size:24px;padding:12px 28px;margin-top:12px;background:#ffc57a">📖 다 같이 읽기 (PPT)</button>',
 '<div class="row" style="justify-content:center;margin-top:12px"><button class="opt" id="readBtn" style="font-size:24px;padding:12px 28px;background:#ffc57a">📖 다 같이 읽기 (PPT)</button><button class="opt" id="readMissBtn" style="font-size:24px;padding:12px 28px;background:#ff9fb2;display:none">❗ 틀린 것만 읽기</button></div><p class="note" id="missNote" style="text-align:center;font-size:18px"></p>')
rep14("$('readBtn').addEventListener('click',()=>{ $('end').classList.add('hide'); openPPT('after'); });",
"$('readBtn').addEventListener('click',()=>{ $('end').classList.add('hide'); openPPT('after'); });\n$('readMissBtn').addEventListener('click',()=>{ $('end').classList.add('hide'); openPPT('after',true); });")
rep14("  $('end').classList.remove('hide'); setupSave();\n","  $('end').classList.remove('hide'); setupSave();\n  $('readMissBtn').style.display=missed.length?'':'none'; $('missNote').textContent=missed.length?'다시 볼 '+(opts.mode==='word'?'단어':'문장')+': '+missed.join(', '):'';\n")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 15차: 위쪽 메뉴를 카드 안 제목 아래로 (겹치지 않게)
s=open('/home/claude/drag-game.html').read()
i=s.index('<div id="topMenu">'); j=s.index('</div>',s.index('dexBtn',i))+6; row=s[i:j]; s=s[:i]+s[j:]
k=s.index('<p class="sub">',s.index('id="setup"')); k=s.index('</p>',k)+4
s=s[:k]+'\n    '+row+s[k:]
s=s.replace("#topMenu{position:fixed;top:12px;right:14px;z-index:8;display:flex;gap:8px}","#topMenu{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:6px 0 4px}",1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 16차: 시간 없음 진행판 문구(ORDER/TRAIN) + 배경마다 다른 노래
s=open('/home/claude/drag-game.html').read()
def rep16(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep16("ctx.fillText(q?(opts.mode==='word'?'몇 번째 단어':'몇 번째 문장'):'맞힌 개수',bx+bw/2,by+bh*0.16);",
      "ctx.font=`${Math.round(bh*0.22)}px 'Lilita One'`; ctx.fillText(opts.mode==='word'?(q?'🍽 ORDER':'🍽 ORDERS'):(q?'🚂 TRAIN':'🚂 TRAINS'),bx+bw/2,by+bh*0.16);")
rep16("const song=()=>SONGS[theme]||SONGS.village;","""const song=()=>SONGS[theme]||SONGS.village;
const BGSONG={bgR:'home',bgR2:'school',bgR3:'sea',bgR4:'forest',bgR5:'home',bgT:'village',bgT2:'forest',bgT3:'sea',bgT4:'home',bgT5:'space'};
function syncSong(){ try{ const w=BGSONG[curBg()]; if(w&&w!==theme){ theme=w; tempo=song().tempo; if(musicOn&&phase==='play'){ bgmStop(); bgmStart(); } } }catch(e){} }""")
rep16("  theme = opts.mode==='word'?'home':'village'; makeWorld();","  theme = opts.mode==='word'?'home':'village'; try{ prog=loadProg(); theme=BGSONG[curBg()]||theme; }catch(e){} makeWorld();")
rep16("  update(dt,now); draw(now,dt);","  if(phase==='play') syncSong();\n  update(dt,now); draw(now,dt);")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 17차: 큰 글자(칭찬·급행열차·레벨업)가 겹치지 않게 차례대로
s=open('/home/claude/drag-game.html').read()
def rep17(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep17("  for(const f of texts){ f.t-=dt*1.5; if(!f.big) f.y-=80*dt; } texts=texts.filter(f=>f.t>0);",
"""  for(const f of texts){ if(f.big&&!f.q){ f.q=1; let end=0; for(const g of texts){ if(g!==f&&g.big&&g.q&&Math.abs(g.x-f.x)<W*0.3) end=Math.max(end,(g.delay||0)+g.t/1.5); } for(const p of players) if(p.tstate==='show'&&f.x>=p.x0-1&&f.x<=p.x1+1) end=Math.max(end,p.showT||0); f.delay=end; } }
  for(const f of texts){ if(f.delay>0){ f.delay-=dt; continue; } f.t-=dt*1.5; if(!f.big) f.y-=80*dt; } texts=texts.filter(f=>f.t>0);""")
rep17("  for(const f of texts){ ctx.globalAlpha=Math.min(1,f.t*2);","  for(const f of texts){ if(f.delay>0) continue; ctx.globalAlpha=Math.min(1,f.t*2);")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 18차: 설정 문구 짧게 (괄호 없애기)
s=open('/home/claude/drag-game.html').read()
for a,b in [('>2명 대결 (왼쪽 vs 오른쪽)<','>2명 대결<'),('>⏱ 끄기 (끝까지)<','>⏱ 끄기<'),('>이름 (순위에 올라가요)<','>이름<'),
            ('>카메라 화면 (내 모습)<','>카메라 화면<'),('>🍳 영어 식당 (단어)<','>🍳 영어 식당<'),('>🎲 랜덤 (계속 나와요)<','>🎲 랜덤<'),
            ('>🔀 섞어서 한 번씩 (중복 없이)<','>🔀 섞어서 한 번씩<'),('>1️⃣ 목록 순서대로 한 번씩<','>1️⃣ 순서대로 한 번씩<'),
            ('>🔊 발음 듣기 (맞히면 영어로 읽어 줘요)<','>🔊 발음 듣기<'),('>🚂 단어 기차 (문장)<','>🚂 단어 기차<'),
            ('>단어 목록 (한 줄에 하나씩: 영어 - 뜻)<','>단어 목록 · 한 줄에 하나씩 영어 - 뜻<'),
            ("'단어 목록 (한 줄에 하나씩: 영어 - 뜻)':'문장 목록 (한 줄에 하나씩: 영어 문장 = 한국어 뜻)'","'단어 목록 · 한 줄에 하나씩 영어 - 뜻':'문장 목록 · 한 줄에 하나씩 영어 = 뜻'"),
            ('<p class="note">"한 번씩"을 고르면 목록을 다 맞히면 끝나요. 시간을 끄면 돌아가며 천천히 할 수 있어요.</p>','<p class="note">한 번씩: 목록을 다 맞히면 끝나요</p>'),
            ('>문장 완성 후 크게 보여 주기<','>문장 완성 후 크게 보기<')]:
    assert a in s,a; s=s.replace(a,b)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 19차: 2인 카드 크기 맞추기 위해 시작 후 다시 배치
s=open('/home/claude/drag-game.html').read()
a="if(opts.mode==='word') wordStart(p); else sentStart(p); }"; assert a in s
s=s.replace(a,a+"\n  try{ if(opts.mode==='word') for(const p of players) layoutCards(p); }catch(e){}",1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 20차: 시계 자리 진행판(랜덤)에 콤보도
s=open('/home/claude/drag-game.html').read()
a="txt=q?`${k} / ${p.total}`:String(k);"; assert a in s
s=s.replace(a,"txt=q?`${k} / ${p.total}`:String(k)+((p.combo||0)>=2?`  🔥${p.combo}`:'');",1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 21차: 끝 화면 버튼 정리 + '0초 순위' → '시간 없음 순위'
s=open('/home/claude/drag-game.html').read()
i=s.index('    <button class="go" id="againBtn">한 번 더!</button>'); j=s.index('</div>',s.index('id="backBtn"',i))+6
s=s[:i]+'''    <button class="go" id="againBtn">한 번 더!</button>
    <div class="endRow"><button class="opt" id="readBtn">📖 다 같이 읽기</button><button class="opt" id="readMissBtn" style="display:none">❗ 틀린 것만</button><button class="opt" id="nextBtn">👋 다음 사람</button><button class="opt" id="backBtn">⚙️ 단어·설정</button></div>
    <p class="note" id="missNote" style="text-align:center;font-size:18px"></p>'''+s[j:]
s=s.replace('</head>','<style>.endRow{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px;margin:14px 0 22px}.endRow .opt{margin:0;font-size:20px;padding:12px 6px;white-space:nowrap}</style>\n</head>',1)
for a,b in [("h.textContent=`🏆 ${time}초 순위`;","h.textContent=`🏆 ${time?time+'초':'시간 없음'} 순위`;"),("`정말 ${rkTime}초 순위를 지울까요?","`정말 ${rkTime?rkTime+'초':'시간 없음'} 순위를 지울까요?")]:
    assert a in s,a; s=s.replace(a,b,1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 22차: 차례(여러 이름) + 끝 화면 버튼 다시 정리
s=open('/home/claude/drag-game.html').read()
def rep22(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep22('<input class="name" id="pn0" maxlength="12" placeholder="이름">','<input class="name" id="pn0" maxlength="200" placeholder="이름 · 여러 명은 쉼표로" style="min-width:min(520px,100%)">')
rep22('<input class="name" id="pn1" maxlength="12" placeholder="2P 이름" style="display:none">','<input class="name" id="pn1" maxlength="200" placeholder="2P 이름 · 쉼표로" style="display:none;min-width:min(520px,100%)">')
rep22("function pName(i){ return ($('pn'+i).value||'').trim().slice(0,12); }","""let turn=0;
function pList(i){ return ($('pn'+i).value||'').split(/[,，\\/\\n]+|\\s{2,}|\\s+/).map(x=>x.trim()).filter(Boolean); }
function pName(i){ const l=pList(i); return l.length?l[turn%l.length].slice(0,12):''; }
function nextNames(){ return [0,1].slice(0,opts.players).map(i=>{ const l=pList(i); return l.length>1?l[(turn+1)%l.length]:''; }); }
function turnsLeft(){ const l=pList(0); return l.length>1&&turn<l.length-1; }""")
i=s.index('    <button class="go" id="againBtn">한 번 더!</button>'); j=s.index('</div>',s.index('id="backBtn"',i))+6
s=s[:i]+'''    <button class="go" id="turnBtn" style="font-size:30px;padding:14px 20px">▶ 다음 사람</button>
    <div class="endRow"><button class="opt" id="againBtn">🔁 한 번 더</button><button class="opt" id="readBtn">📖 다 같이 읽기</button><button class="opt" id="readMissBtn" style="display:none">❗ 틀린 것만</button><button class="opt" id="backBtn">⚙️ 단어·설정</button></div>'''+s[j:]
old="$('nextBtn').addEventListener('click',()=>{ $('end').classList.add('hide'); $('setup').classList.remove('hide'); $('pn0').value=''; $('pn1').value=''; $('msg').textContent=''; const c=document.querySelector('#setup .card'); if(c) c.scrollTop=0; setTimeout(()=>$('pn0').focus(),50); });"
rep22(old,"""function goNewPerson(){ turn=0; $('end').classList.add('hide'); $('setup').classList.remove('hide'); $('pn0').value=''; $('pn1').value=''; $('msg').textContent=''; const c=document.querySelector('#setup .card'); if(c) c.scrollTop=0; setTimeout(()=>$('pn0').focus(),50); }
$('turnBtn').addEventListener('click',()=>{ if(turnsLeft()){ turn++; resize(); startGame(); } else if($('turnBtn').dataset.read){ $('end').classList.add('hide'); openPPT('after'); } else goNewPerson(); });""")
# 끝날 때 다음 버튼 글자
rep22("  $('end').classList.remove('hide'); setupSave();\n","""  $('end').classList.remove('hide'); setupSave();
  { const b=$('turnBtn'); delete b.dataset.read; const nn=nextNames().filter(Boolean);
    if(turnsLeft()) b.textContent='▶ 다음: '+nn.join(' vs ');
    else if(pList(0).length>1){ b.textContent='🏁 모두 했어요! 📖 다 같이 읽기'; b.dataset.read='1'; }
    else b.textContent='▶ 다음 사람'; }
""")
# 시작 화면에서 START 누르면 첫 사람부터
rep22("$('startBtn').addEventListener('click',async()=>{","$('startBtn').addEventListener('click',async()=>{\n  turn=0;")
# 차례 알림
rep22("texts.push({x:W/2,y:H*0.45,t:0.7,txt:'GO!',","texts.push({x:W/2,y:H*0.45,t:pList(0).length>1?1.4:0.7,txt:pList(0).length>1&&opts.players===1?pName(0)+' GO!':'GO!',")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 23차: 끝 화면 버튼을 점수 바로 아래로 (스크롤 없이 보이게)
s=open('/home/claude/drag-game.html').read()
i=s.index('    <button class="go" id="turnBtn"'); j=s.index('</div>',s.index('id="backBtn"',i))+6
blk=s[i:j]; s=s[:i]+s[j:]
k=s.index('<div id="titles" class="titles"></div>'); k=s.index('\n',k)+1
s=s[:k]+blk+'\n'+s[k:]
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 24차: 배경 랜덤 + 기록 화면에서 가게·역 단계 막대 빼기
s=open('/home/claude/drag-game.html').read()
def rep24(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep24("  theme = opts.mode==='word'?'home':'village'; try{","  try{ pickBg(); }catch(e){}\n  theme = opts.mode==='word'?'home':'village'; try{")
rep24("""  bar(el,`🏪 ${SHOP[a].name}`,na?`${na.name}까지 ${na.need-prog.ptsW}점`:'최고 단계!',na?(prog.ptsW-SHOP[a].need)/(na.need-SHOP[a].need):1);
  bar(el,`🚂 ${ROUTE[b].name}`,nb?`${nb.name}까지 문장 ${nb.need-prog.sents}개`:'모든 노선 개통!',nb?(prog.sents-ROUTE[b].need)/(nb.need-ROUTE[b].need):1);
""","")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 25차: 난이도(기본/도전) + 끝 화면 순위 숨기기
s=open('/home/claude/drag-game.html').read()
def rep25(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep25('    <p class="note">한 번씩: 목록을 다 맞히면 끝나요</p>','''    <p class="note">한 번씩: 목록을 다 맞히면 끝나요</p>
    <div id="diffBox"><label>난이도</label>
    <div class="row" data-k="diff"><button class="opt on" data-v="easy">🙂 기본</button><button class="opt" data-v="hard">🔥 도전</button></div></div>''')
rep25("k==='order'||k==='show'||k==='review')","k==='order'||k==='show'||k==='review'||k==='diff')")
rep25("order:'rand', show:'on', review:'both',","order:'rand', show:'on', review:'both', diff:'easy',")
rep25("const OKEYS=['dir','time','order','show','voice','cam'];","const OKEYS=['dir','time','order','show','voice','cam','diff'];")
rep25("try{ $('showBox').style.display=opts.mode==='sent'?'':'none'; }catch(e){}","try{ $('showBox').style.display=opts.mode==='sent'?'':'none'; $('diffBox').style.display=opts.mode==='word'?'':'none'; }catch(e){}")
# 끝 화면: 점수·순위 대신 맞힌 개수
rep25("    add(`${n0} ${l.score}점`); add(`${n1} ${r.score}점`);","    add(`${n0} 정답 ${l.right}개`); add(`${n1} 정답 ${r.right}개`);")
rep25("add(`${p.score}점 · 정답 ${p.right}개 · 최대 콤보 ${p.best}`);","add(`정답 ${p.right}개 🎉`);")
rep25("  $('end').classList.remove('hide'); setupSave();\n","  $('end').classList.remove('hide'); setupSave(); $('endBoard').style.display='none'; $('saveMsg').style.display='none';\n")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 26차: 끝 화면에서 칭호·손님 진행 막대 빼기
s=open('/home/claude/drag-game.html').read()
s=s.replace('<div id="titles" class="titles"></div>','<div id="titles" class="titles" style="display:none"></div>',1)
s=s.replace('<div id="endProg"></div>','<div id="endProg" style="display:none"></div>',1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 27차: 단어 기차에서는 손님(도감) 버튼 숨기기
s=open('/home/claude/drag-game.html').read()
a="try{ $('showBox').style.display=opts.mode==='sent'?'':'none';"; assert a in s
s=s.replace(a,"try{ $('dexBtn').style.display=opts.mode==='word'?'':'none'; } catch(e){}\n  "+a,1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 28차: 클로이 클래스 표시 (시작 화면 아래 + 게임 화면 구석)
s=open('/home/claude/drag-game.html').read()
a='<p class="note" style="text-align:center">카메라 손 인식과 마우스·터치가 함께 돼요. 카메라가 없거나 막혀 있으면 마우스·터치로만 해요.</p>'
assert a in s
s=s.replace(a,a+'\n    <p class="brand">made by <b>Chloe Class</b> · 클클 · @chloeclass_eng</p>',1)
s=s.replace('</head>','<style>.brand{text-align:center;margin:14px 0 0;font-size:16px;color:#8a7a9a;letter-spacing:.3px}.brand b{color:#5d4a6e}</style>\n</head>',1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 29차: 캡처 인식 개선 (표 모양 단어장: 단어/영영뜻/한글뜻 → "단어 - 한글뜻")
s=open('/home/claude/drag-game.html').read()
def rep29(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep29("""    const m=l.match(/^(.+?)\\s*(?:\\t|\\s-\\s|-|:|=|,)\\s*(.+)$/); return m?{en:m[1].trim(),ko:m[2].trim()}:null;""",
"""    const h=l.search(/[가-힣]/); if(h>0&&/[A-Za-z]/.test(l.slice(0,h))){ let k=h; const op=l.lastIndexOf('(',h); if(op>=0&&!/[A-Za-z]/.test(l.slice(op,h))) k=op; while(k>0&&/[~∼〜]/.test(l[k-1])) k--;
      const en=l.slice(0,k).replace(/[\\s\\t]*(?:-|:|=|,)?[\\s\\t]*$/,'').trim(), ko=l.slice(k).trim(); if(en&&ko) return {en,ko}; }
    const m=l.match(/^(.+?)\\s*(?:\\t|\\s-\\s|-|:|=|,)\\s*(.+)$/); return m?{en:m[1].trim(),ko:m[2].trim()}:null;""")
OCRJS=open('/home/claude/ocrt/ocr.js').read().replace("if(typeof module!=='undefined') module.exports={ocrWordList,cleanKo,cleanEn};","")
rep29("function linesToList(text){",OCRJS+"\nfunction prepImage(file){ return new Promise((res)=>{ const img=new Image(); img.onload=()=>{ const k=Math.min(2,2400/Math.max(img.width,img.height))||1, c=document.createElement('canvas'); c.width=Math.round(img.width*k); c.height=Math.round(img.height*k); const g=c.getContext('2d'); g.imageSmoothingQuality='high'; g.drawImage(img,0,0,c.width,c.height);\n  const d=g.getImageData(0,0,c.width,c.height), a=d.data; for(let i=0;i<a.length;i+=4){ let v=0.299*a[i]+0.587*a[i+1]+0.114*a[i+2]; if(v>170) v=255; a[i]=a[i+1]=a[i+2]=v; } g.putImageData(d,0,0); res(c); }; img.onerror=()=>res(file); img.src=URL.createObjectURL(file); }); }\nfunction linesToList(text){")
rep29("""    const {data}=await ocrWorker.recognize(file);
    const list=linesToList(data.text||'');""","""    const src=await prepImage(file);
    await ocrWorker.setParameters({tessedit_pageseg_mode:'3'});
    const {data}=await ocrWorker.recognize(src,{},{text:true,tsv:true});
    let list=[];
    if(opts.mode==='word'&&data.tsv){
      list=ocrWordList(data.tsv);
      if(list.some(x=>!/[가-힣]/.test(x))){ try{ await ocrWorker.setParameters({tessedit_pageseg_mode:'11'}); const r2=await ocrWorker.recognize(src,{},{tsv:true}); const b=ocrWordList(r2.data.tsv||'');
        const key=x=>x.split(/\\s-\\s(?=[가-힣])/)[0]; const mb=new Map(b.map(x=>[key(x),x]));
        list=list.map(x=>/[가-힣]/.test(x)?x:(mb.get(key(x))&&/[가-힣]/.test(mb.get(key(x)))?mb.get(key(x)):x)); }catch(e){} }
    }
    if(!list.length) list=linesToList(data.text||'');""")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 30차: 영어·한글 따로 넣고 합치기
s=open('/home/claude/drag-game.html').read()
def rep30(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep30('    <p class="note" id="ocrMsg" style="min-height:0"></p>','''    <p class="note" id="ocrMsg" style="min-height:0"></p>
    <details id="splitBox" style="margin:4px 0 10px"><summary style="cursor:pointer;font-size:18px">✂️ 영어·한글 따로 넣어서 합치기</summary>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px">
      <div><div class="row" style="margin:0 0 6px;align-items:center;justify-content:space-between"><b>영어</b><button class="opt" type="button" id="ocrEn" style="margin:0;font-size:15px;padding:6px 12px">📷 캡처</button></div><textarea id="enBox" placeholder="den&#10;tumble - tumbled&#10;particularly" style="min-height:160px"></textarea></div>
      <div><div class="row" style="margin:0 0 6px;align-items:center;justify-content:space-between"><b>한글 뜻</b><button class="opt" type="button" id="ocrKo" style="margin:0;font-size:15px;padding:6px 12px">📷 캡처</button></div><textarea id="koBox" placeholder="굴&#10;구르다&#10;특히, 심히" style="min-height:160px"></textarea></div>
    </div>
    <div class="row" style="justify-content:center;margin:8px 0 0"><button class="opt on" type="button" id="mergeBtn">⬇ 합쳐서 단어 목록에 넣기</button></div>
    <p class="note" id="mergeMsg" style="text-align:center;min-height:0"></p>
    <input type="file" id="ocrFile2" accept="image/*" style="display:none"></details>''')
rep30("$('ocrBtn').addEventListener('click',()=>$('ocrFile').click());","""$('ocrBtn').addEventListener('click',()=>$('ocrFile').click());
// ✂️ 영어·한글 따로 → 합치기
function enLines(t){ return t.split('\\n').map(cleanEn).filter(Boolean); }
function koLines(t){ const raw=t.split('\\n').map(x=>x.trim()).filter(x=>/[가-힣]/.test(x)); const out=[]; let buf='';
  for(const x of raw){ buf=buf?buf+' '+x:x; const o=(buf.match(/\\(/g)||[]).length, c=(buf.match(/\\)/g)||[]).length; if(o>c) continue; out.push(buf); buf=''; } if(buf) out.push(buf);
  return out.map(cleanKo).filter(Boolean); }
let splitTarget='enBox';
async function ocrInto(file,box){ const m=$('mergeMsg'); m.textContent='글자를 읽고 있어요…';
  try{ if(!window.Tesseract) await loadScript('https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js');
    if(!ocrWorker) ocrWorker=await Tesseract.createWorker(['kor','eng']);
    await ocrWorker.setParameters({tessedit_pageseg_mode:'6'});
    const {data}=await ocrWorker.recognize(await prepImage(file));
    const lines=box==='enBox'?enLines(data.text||''):koLines(data.text||'');
    $(box).value=lines.join('\\n'); m.textContent=`${box==='enBox'?'영어':'한글'} ${lines.length}줄을 읽었어요.`;
  }catch(e){ console.log(e); m.textContent='글자 인식을 불러오지 못했어요.'; } }
$('ocrEn').addEventListener('click',()=>{ splitTarget='enBox'; $('ocrFile2').click(); });
$('ocrKo').addEventListener('click',()=>{ splitTarget='koBox'; $('ocrFile2').click(); });
$('ocrFile2').addEventListener('change',e=>{ const f=e.target.files&&e.target.files[0]; if(f) ocrInto(f,splitTarget); e.target.value=''; });
['enBox','koBox'].forEach(id=>$(id).addEventListener('paste',e=>{ const it=[...(e.clipboardData?.items||[])].find(i=>i.type.startsWith('image/')); if(it){ e.preventDefault(); e.stopPropagation(); ocrInto(it.getAsFile(),id); } }));
$('mergeBtn').addEventListener('click',()=>{ const en=enLines($('enBox').value), ko=koLines($('koBox').value), m=$('mergeMsg');
  if(!en.length||!ko.length){ m.textContent='영어와 한글을 둘 다 넣어 주세요.'; return; }
  const n=Math.min(en.length,ko.length); $('words').value=en.slice(0,n).map((w,i)=>`${w} - ${ko[i]}`).join('\\n'); try{ localStorage.setItem(SKEY(),$('words').value); }catch(e){}
  m.textContent=en.length===ko.length?`${n}개를 합쳤어요!`:`영어 ${en.length}줄, 한글 ${ko.length}줄이라 앞에서부터 ${n}개만 합쳤어요. 줄 수를 맞춰 주세요.`; });""")
# 전체 붙여넣기 핸들러가 두 칸 안에서는 동작하지 않게
rep30("addEventListener('paste',e=>{ if($('setup').classList.contains('hide')) return;","addEventListener('paste',e=>{ if($('setup').classList.contains('hide')||/enBox|koBox/.test(e.target&&e.target.id||'')) return;")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 32차: 카메라 2대 (2인 대결: 1P·2P 각자 카메라)
s=open('/home/claude/drag-game.html').read()
def rep32(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep32('<video id="v" playsinline muted></video>','<video id="v" playsinline muted></video><video id="v2" playsinline muted></video>')
rep32('    <button class="go" id="startBtn">START!</button>','''    <div id="twoCamBox" style="display:none;margin:10px 0 4px;border:3px dashed #c9bcd6;border-radius:18px;padding:10px 14px">
      <label style="margin-top:0">📷📷 카메라 2대 (1P·2P 각자)</label>
      <div class="row" data-k="twocam"><button class="opt on" data-v="off">카메라 1대</button><button class="opt" data-v="on">카메라 2대</button></div>
      <div id="camPick" style="display:none">
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:6px">
          <div><b style="color:#ff3d7f">1P (왼쪽)</b><select id="camSel0" class="name" style="width:100%;font-size:16px;padding:8px"></select></div>
          <div><b style="color:#2f9bff">2P (오른쪽)</b><select id="camSel1" class="name" style="width:100%;font-size:16px;padding:8px"></select></div>
        </div>
        <p class="note" id="camPickMsg" style="margin:6px 0 0">각 카메라가 그 사람 손만 봐요.</p>
        <div class="row" style="margin:6px 0 0"><button class="opt" type="button" id="camRefresh" style="margin:0;font-size:15px;padding:6px 14px">🔄 카메라 다시 찾기</button></div>
      </div>
    </div>
    <button class="go" id="startBtn">START!</button>''')
rep32("(k==='dir'||k==='cam'||k==='mode'||k==='ctrl'||k==='voice'||k==='order'||k==='show'||k==='review'||k==='diff')","(k==='dir'||k==='cam'||k==='mode'||k==='ctrl'||k==='voice'||k==='order'||k==='show'||k==='review'||k==='diff'||k==='twocam')")
rep32("mode:'word', voice:'on', order:'rand',","mode:'word', voice:'on', twocam:'off', order:'rand',")
rep32("function syncNameInputs(){ const two=opts.players===2;","function syncNameInputs(){ const two=opts.players===2; try{ $('twoCamBox').style.display=two?'':'none'; $('camPick').style.display=two&&opts.twocam==='on'?'':'none'; }catch(e){}")
rep32("document.querySelector('.row[data-k=\"players\"]').addEventListener('click',()=>setTimeout(syncNameInputs,0));","""document.querySelector('.row[data-k="players"]').addEventListener('click',()=>setTimeout(syncNameInputs,0));
// 카메라 목록 채우기 (이름을 보려면 한 번 허락이 필요해요)
async function fillCams(){ const m=$('camPickMsg');
  try{ let devs=(await navigator.mediaDevices.enumerateDevices()).filter(d=>d.kind==='videoinput');
    if(devs.length<2||!devs[0].label||!devs[0].deviceId){ // 허락 전에는 크롬이 카메라를 1대로만 보여 줘요 → 잠깐 켰다 끄고 다시 보기
      let st=null; try{ st=await navigator.mediaDevices.getUserMedia({video:true}); }catch(e){}
      // 카메라가 켜져 있는 동안 목록을 봐야 크롬이 모든 카메라를 보여 줘요
      await new Promise(r=>setTimeout(r,300)); devs=(await navigator.mediaDevices.enumerateDevices()).filter(d=>d.kind==='videoinput');
      if(st) st.getTracks().forEach(t=>t.stop()); }
    for(const i of [0,1]){ const sel=$('camSel'+i), keep=sel.value; sel.innerHTML=devs.map((d,k)=>`<option value="${d.deviceId}">${(d.label||('카메라 '+(k+1))).replace(/[<>&]/g,'')}</option>`).join('');
      if(keep&&devs.some(d=>d.deviceId===keep)) sel.value=keep; else if(devs[i]) sel.value=devs[i].deviceId; }
    m.textContent=devs.length<2?`카메라가 ${devs.length}대만 보여요 (${devs.map(d=>d.label||'이름 없음').join(', ').replace(/[<>&]/g,'')}). 아래 '다시 찾기'를 눌러 보세요.`:'각 카메라가 그 사람 손만 봐요. 같은 카메라를 고르면 카메라 1대로 해요.';
  }catch(e){ m.textContent='카메라 목록을 불러오지 못했어요. 카메라 권한을 허용해 주세요.'; } }
document.getElementById('camRefresh').addEventListener('click',()=>{ $('camPickMsg').textContent='찾는 중…'; fillCams(); });
document.querySelector('.row[data-k="twocam"]').addEventListener('click',()=>setTimeout(()=>{ syncNameInputs(); if(opts.twocam==='on') fillCams(); },0));
try{ navigator.mediaDevices.addEventListener('devicechange',()=>{ if(opts.twocam==='on') fillCams(); }); }catch(e){}""")
# 카메라 켜기: 2대면 두 번째도
rep32("""    if(!video.srcObject){ const stream=await navigator.mediaDevices.getUserMedia({video:{width:{ideal:1280},height:{ideal:720},facingMode:'user',frameRate:{ideal:60}},audio:false}); video.srcObject=stream; }
    await video.play();""","""    const two=twoCam();
    // 카메라 2대는 같은 USB 길을 나눠 쓰니까 화질을 낮춰서(640×480, 30fps) 둘 다 켜지게
    const vc=id=>(two?{width:{ideal:640},height:{ideal:480},frameRate:{ideal:30,max:30}}:{width:{ideal:1280},height:{ideal:720},frameRate:{ideal:60}});
    const devOf=v=>{ try{ return v.srcObject.getVideoTracks()[0].getSettings().deviceId; }catch(e){ return ''; } };
    const stopV=v=>{ try{ v.srcObject.getTracks().forEach(x=>x.stop()); }catch(e){} v.srcObject=null; };
    if(two&&video.srcObject&&devOf(video)!==$('camSel0').value) stopV(video);
    if(video2.srcObject&&(!two||devOf(video2)!==$('camSel1').value)) stopV(video2);
    if(!video.srcObject){ const id=two?$('camSel0').value:null; const stream=await navigator.mediaDevices.getUserMedia({video:{...vc(),...(id?{deviceId:{exact:id}}:{facingMode:'user'})},audio:false}); video.srcObject=stream; }
    await video.play();
    if(two){ try{ if(!video2.srcObject){ const st2=await navigator.mediaDevices.getUserMedia({video:{...vc(),deviceId:{exact:$('camSel1').value}},audio:false}); video2.srcObject=st2; } await video2.play(); }
      catch(e2){ console.log(e2); cam2Err=e2.name==='NotReadableError'?'2P 카메라를 켜지 못했어요. 두 카메라를 컴퓨터 양쪽의 다른 USB 포트에 꽂아 주세요.':'2P 카메라를 켜지 못했어요 ('+e2.name+').'; } }""")
rep32("    try{ hands=await mk(\"GPU\"); }catch(e){ console.log('GPU 실패, CPU로 재시도',e); hands=await mk(\"CPU\"); }",
      "    try{ hands=await mk(\"GPU\"); }catch(e){ console.log('GPU 실패, CPU로 재시도',e); hands=await mk(\"CPU\"); }\n    if(twoCam()&&!hands2){ try{ hands2=await mk(\"GPU\"); }catch(e){ hands2=await mk(\"CPU\"); } }")
rep32("  if(camOK) return true;","  if(camOK&&(!twoCam()||(hands2&&video2.srcObject))) return true;")
rep32("let hands=null, camOK=false, lastVT=-1,","let hands2=null, lastVT2=-1, cam2Err=''; const video2=document.getElementById('v2'); const twoCam=()=>{ if(cam2Err) return false; try{ const a=document.getElementById('camSel0').value, b=document.getElementById('camSel1').value; return opts.players===2&&opts.twocam==='on'&&!!a&&!!b&&a!==b; }catch(e){ return false; } }; // 서로 다른 카메라 2대일 때만\nlet hands=null, camOK=false, lastVT=-1,")
# 인식: 카메라마다 자기 반쪽에만
i=s.index("function detect(){"); j=s.index("\n// ---------- 월드",i)
s=s[:i]+r"""function camHands(vid,lm,x0,ww,list){
  const MX=0.1, MY=0.12, cl=v=>Math.max(0,Math.min(1,v));
  const mx=v=>x0+ww*(1-cl((v-MX)/(1-2*MX))), my=v=>H*cl((v-MY)/(1-2*MY));
  for(const L of (lm||[])){
    const ids=[0,5,9,13,17], px=ids.reduce((a,i)=>a+L[i].x,0)/5, py=ids.reduce((a,i)=>a+L[i].y,0)/5;
    const hs=Math.hypot((L[0].x-L[9].x)*ww/(1-2*MX),(L[0].y-L[9].y)*H/(1-2*MY));
    const d0=i=>Math.hypot(L[i].x-L[0].x,L[i].y-L[0].y);
    const ext=[[8,6],[12,10],[16,14],[20,18]].filter(([t,m])=>d0(t)>d0(m)*1.12).length;
    const state=ext>=3?'open':ext<=1?'fist':'mid', palmMode=opts.press==='palm';
    list.push({x:palmMode?mx(px):mx(L[8].x), y:palmMode?my(py):my(L[8].y), main:true, state, px:mx(px), py:my(py), pr:Math.max(W*0.09,Math.min(W*0.2,hs*1.3))}); } }
let tipsA=[], tipsB=[];
function detect(){
  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }
  const two=twoCam()&&hands2&&video2.readyState>=2;
  let fresh=false;
  if(video.currentTime!==lastVT){ lastVT=video.currentTime; const r=hands.detectForVideo(video,performance.now()); tipsA=[]; camHands(video,r.landmarks,0,two?W/2:W,tipsA); fresh=true; }
  if(two&&video2.currentTime!==lastVT2){ lastVT2=video2.currentTime; const r2=hands2.detectForVideo(video2,performance.now()+0.5); tipsB=[]; camHands(video2,r2.landmarks,W/2,W/2,tipsB); fresh=true; }
  if(!two) tipsB=[];
  if(!fresh){ tips=lastTips; return; }
  lastDet=performance.now(); tips=[...tipsA,...tipsB];
  { const keep=[]; for(const t of tips){ if(!t.main){ keep.push(t); continue; } if(keep.some(k=>k.main&&Math.hypot(k.px-t.px,k.py-t.py)<Math.max(W*0.08,t.pr*0.6))) continue; keep.push(t); } tips=keep; } // 같은 손이 두 번 잡히면 하나로
  lastTips=tips; detFresh=true; detT=performance.now();
}
"""+s[j:]
# 카메라 화면 그리기: 2대면 각자 반쪽에
rep32("  if(opts.cam==='show'&&camOK&&video.readyState>=2){ const {ox,oy,dw,dh}=coverRect(); ctx.save(); ctx.globalAlpha=0.35; ctx.translate(W,0); ctx.scale(-1,1); ctx.drawImage(video,ox,oy,dw,dh); ctx.restore(); }",
"""  if(opts.cam==='show'&&camOK&&video.readyState>=2){ if(twoCam()&&video2.readyState>=2){ for(const [vd,x0] of [[video,0],[video2,W/2]]){ const vw=vd.videoWidth||1280, vh=vd.videoHeight||720, s2=Math.max(W/2/vw,H/vh), dw=vw*s2, dh=vh*s2; ctx.save(); ctx.beginPath(); ctx.rect(x0,0,W/2,H); ctx.clip(); ctx.globalAlpha=0.62; ctx.translate(x0+W/2,0); ctx.scale(-1,1); ctx.drawImage(vd,(W/2-dw)/2,(H-dh)/2,dw,dh); ctx.restore(); } }
    else { const {ox,oy,dw,dh}=coverRect(); ctx.save(); ctx.globalAlpha=0.62; ctx.translate(W,0); ctx.scale(-1,1); ctx.drawImage(video,ox,oy,dw,dh); ctx.restore(); } }""")
rep32("    ctx.save(); rr(px,py,pw,ph,12); ctx.clip(); ctx.translate(px+pw,py); ctx.scale(-1,1); ctx.drawImage(video,0,0,pw,ph); ctx.restore(); rr(px,py,pw,ph,12); fs();",
"""    ctx.save(); rr(px,py,pw,ph,12); ctx.clip(); ctx.translate(px+pw,py); ctx.scale(-1,1); ctx.drawImage(video,0,0,pw,ph); ctx.restore(); rr(px,py,pw,ph,12); fs();
    if(twoCam()&&video2.readyState>=2){ const qx=Math.round(W/2+6), ph2=pw*(video2.videoHeight/video2.videoWidth||0.5625); ctx.save(); rr(qx,py,pw,ph2,12); ctx.clip(); ctx.translate(qx+pw,py); ctx.scale(-1,1); ctx.drawImage(video2,0,0,pw,ph2); ctx.restore(); rr(qx,py,pw,ph2,12); fs(); }""")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 33차: 게임 목록으로 나가기 + 반별 기록
s=open('/home/claude/drag-game.html').read()
def rep33(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep33('<div id="topMenu"><button class="opt" id="pptBtn">','<div id="classRow" style="display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;margin:4px 0 2px"><b style="font-size:20px">🏫 우리 반</b><select id="classSel" class="name" style="font-size:18px;padding:8px 12px;min-width:160px"></select><button class="opt" type="button" id="classAdd" style="margin:0;font-size:16px;padding:8px 14px">＋ 새 반</button></div>\n    <div id="topMenu"><a class="opt" id="homeBtn" href="./" style="text-decoration:none;color:inherit">🏠 게임 목록</a><button class="opt" id="pptBtn">')
rep33("const SKEY=()=>opts.mode==='word'?'dragWords':'dragSents';","""// ---------- 반 ----------
const CLS0='우리 반';
function classList(){ try{ const a=JSON.parse(localStorage.getItem('cc_classes')||'[]'); return Array.isArray(a)&&a.length?a:[CLS0]; }catch(e){ return [CLS0]; } }
function curClass(){ try{ const c=localStorage.getItem('cc_class'); return c&&classList().includes(c)?c:classList()[0]; }catch(e){ return CLS0; } }
function CK(){ const c=curClass(); return c===CLS0?'':'__'+c; } // 처음 반은 예전 기록 그대로
const SKEY=()=>(opts.mode==='word'?'dragWords':'dragSents')+CK();""")
rep33("const RKf=()=>'rank_drag_'+opts.mode;","const RKf=()=>'rank_drag_'+opts.mode+CK();")
rep33("localStorage.removeItem('drag_prog_v1')","localStorage.removeItem('drag_prog_v1'+CK())")
s=s.replace("$('stopBtn').addEventListener('click',","""function fillClasses(){ const sel=$('classSel'), cur=curClass(); sel.innerHTML=classList().map(c=>`<option>${c.replace(/[<>&]/g,'')}</option>`).join('')+'<option value="__del">🗑 이 반 지우기…</option>'; sel.value=cur; }
function switchClass(c){ try{ localStorage.setItem('cc_class',c); }catch(e){} fillClasses(); loadList(); try{ prog=loadProg(); }catch(e){}
  try{ const last=JSON.parse(localStorage.getItem(RKf()+'_names')||'[]'); $('pn0').value=last[0]||''; $('pn1').value=last[1]||''; }catch(e){} $('msg').textContent=`🏫 ${c} 기록을 열었어요.`; }
$('classSel').addEventListener('change',e=>{ const v=e.target.value;
  if(v==='__del'){ const c=curClass(), list=classList(); if(list.length<=1){ $('msg').textContent='반이 하나뿐이라 지울 수 없어요.'; fillClasses(); return; }
    if(confirm(`'${c}' 반을 목록에서 지울까요? (그 반의 순위·손님 기록도 함께 지워져요)`)){ try{ ['word','sent'].forEach(m=>{ localStorage.removeItem('rank_drag_'+m+CK()); localStorage.removeItem('rank_drag_'+m+CK()+'_names'); }); localStorage.removeItem('drag_prog_v1'+CK()); localStorage.removeItem('dragWords'+CK()); localStorage.removeItem('dragSents'+CK());
      localStorage.setItem('cc_classes',JSON.stringify(list.filter(x=>x!==c))); }catch(e){} switchClass(classList()[0]); } else fillClasses(); return; }
  switchClass(v); });
$('classAdd').addEventListener('click',()=>{ const n=(prompt('새 반 이름 (예: LSC2-2C, 월수 3시반)')||'').trim().slice(0,20); if(!n) return; const list=classList(); if(!list.includes(n)){ list.push(n); try{ localStorage.setItem('cc_classes',JSON.stringify(list)); }catch(e){} } switchClass(n); });
fillClasses(); if(location.protocol==='file:') $('homeBtn').style.display='none';
$('stopBtn').addEventListener('click',""",1)
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 34차: 반별 단어 목록 보관함 (단원·파일별)
s=open('/home/claude/drag-game.html').read()
def rep34(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep34('    <div class="row" style="margin:0 0 8px"><button class="opt" id="ocrBtn" type="button">','''    <div id="setBox" style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:0 0 8px;padding:10px 12px;border-radius:16px;background:#f3efe6">
      <b style="font-size:18px">📚 목록 보관함</b>
      <select id="setSel" class="name" style="font-size:16px;padding:7px 10px;min-width:180px;flex:1"></select>
      <button class="opt" type="button" id="setSave" style="margin:0;font-size:15px;padding:7px 12px">💾 저장</button>
      <button class="opt" type="button" id="setFile" style="margin:0;font-size:15px;padding:7px 12px">📂 파일</button>
      <button class="opt" type="button" id="setDel" style="margin:0;font-size:15px;padding:7px 12px">🗑</button>
      <input type="file" id="setFileIn" accept=".txt,.csv,text/plain" multiple style="display:none">
    </div>
    <div class="row" style="margin:0 0 8px"><button class="opt" id="ocrBtn" type="button">''')
rep34("function fillClasses(){","""// 반·게임별 보관함: { 이름: 목록 글 }
const SETK=()=>'cc_sets_'+opts.mode+CK();
function loadSets(){ try{ const o=JSON.parse(localStorage.getItem(SETK())||'{}'); return o&&typeof o==='object'?o:{}; }catch(e){ return {}; } }
function saveSets(o){ try{ localStorage.setItem(SETK(),JSON.stringify(o)); return true; }catch(e){ $('msg').textContent='저장 공간이 부족해요. 안 쓰는 목록을 지워 주세요.'; return false; } }
let curSet='';
function fillSets(){ const o=loadSets(), names=Object.keys(o).sort((a,b)=>a.localeCompare(b,'ko',{numeric:true})), sel=$('setSel');
  sel.innerHTML='<option value="">— 저장한 목록 '+names.length+'개 —</option>'+names.map(n=>`<option>${n.replace(/[<>&]/g,'')}</option>`).join(''); sel.value=names.includes(curSet)?curSet:''; }
$('setSel').addEventListener('change',e=>{ const n=e.target.value; if(!n) return; const o=loadSets(); if(o[n]==null) return; curSet=n; $('words').value=o[n]; try{ localStorage.setItem(SKEY(),o[n]); }catch(err){} $('msg').textContent=`📚 '${n}' 목록을 불러왔어요.`; });
$('setSave').addEventListener('click',()=>{ const txt=$('words').value.trim(); if(!txt){ $('msg').textContent='저장할 목록이 비어 있어요.'; return; }
  const n=(prompt('목록 이름 (예: Jungle Book Ch.1, Lesson 3)',curSet||'')||'').trim().slice(0,30); if(!n) return; const o=loadSets();
  if(o[n]!=null&&n!==curSet&&!confirm(`'${n}' 목록이 이미 있어요. 덮어쓸까요?`)) return; o[n]=txt; if(saveSets(o)){ curSet=n; fillSets(); $('msg').textContent=`💾 '${n}'으로 저장했어요.`; } });
$('setDel').addEventListener('click',()=>{ const n=$('setSel').value; if(!n){ $('msg').textContent='지울 목록을 먼저 골라 주세요.'; return; } if(!confirm(`'${n}' 목록을 지울까요?`)) return; const o=loadSets(); delete o[n]; saveSets(o); curSet=''; fillSets(); $('msg').textContent=`🗑 '${n}' 목록을 지웠어요.`; });
$('setFile').addEventListener('click',()=>$('setFileIn').click());
$('setFileIn').addEventListener('change',async e=>{ const fs2=[...(e.target.files||[])]; if(!fs2.length) return; const o=loadSets(); let last='';
  for(const f of fs2){ const txt=(await f.text()).replace(/\\r/g,'').trim(); if(!txt) continue; const n=f.name.replace(/\\.[^.]+$/,'').slice(0,30); o[n]=txt; last=n; }
  e.target.value=''; if(!last) return; if(saveSets(o)){ curSet=last; fillSets(); $('words').value=o[last]; try{ localStorage.setItem(SKEY(),o[last]); }catch(err){} $('msg').textContent=`📂 파일 ${fs2.length}개를 보관함에 넣었어요.`; } });
function fillClasses(){""")
rep34("function switchClass(c){ try{ localStorage.setItem('cc_class',c); }catch(e){} fillClasses(); loadList();","function switchClass(c){ try{ localStorage.setItem('cc_class',c); }catch(e){} fillClasses(); loadList(); curSet=''; fillSets();")
rep34("fillClasses(); if(location.protocol==='file:')","fillClasses(); fillSets(); if(location.protocol==='file:')")
# 게임 종류 바꿀 때도 그 게임 보관함으로
rep34("  const k=row.dataset.k; if(k==='mode'&&b.dataset.v!==opts.mode){","  const k=row.dataset.k; if(k==='mode'&&b.dataset.v!==opts.mode){ setTimeout(()=>{ try{ curSet=''; fillSets(); }catch(e){} },0);")
# 반 지울 때 보관함도
rep34("localStorage.removeItem('dragWords'+CK());","localStorage.removeItem('dragWords'+CK()); localStorage.removeItem('cc_sets_word'+CK()); localStorage.removeItem('cc_sets_sent'+CK());")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)

# ---- 35차: 2P 카메라 실패 안내
s=open('/home/claude/drag-game.html').read()
a="  if(!ok){ $('msg').textContent=camErr+' — 마우스·터치로 시작할게요.'; } else $('msg').textContent='';"
assert a in s
s=s.replace(a,"  if(!ok){ $('msg').textContent=camErr+' — 마우스·터치로 시작할게요.'; } else $('msg').textContent=cam2Err?cam2Err+' 지금은 카메라 1대로 해요.':'';",1)
a="$('startBtn').addEventListener('click',async()=>{\n  turn=0;"
assert a in s
s=s.replace(a,"$('startBtn').addEventListener('click',async()=>{\n  turn=0; cam2Err='';",1)
open('/home/claude/drag-game.html','w').write(s)
t2=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t2=t2.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t2=t2.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t2)

# ---- 36차: 한 파일에 여러 목록 (## 이름 으로 구분)
s=open('/home/claude/drag-game.html').read()
def rep36(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep36("for(const f of fs2){ const txt=(await f.text()).replace(/\\r/g,'').trim(); if(!txt) continue; const n=f.name.replace(/\\.[^.]+$/,'').slice(0,30); o[n]=txt; last=n; }",
"""for(const f of fs2){ const txt=(await f.text()).replace(/\\r/g,'').trim(); if(!txt) continue;
    if(/^##\\s*\\S/m.test(txt)){ let cur=null, buf=[]; const flush=()=>{ if(cur&&buf.join('').trim()){ o[cur]=buf.join('\\n').trim(); if(!last) last=cur; cnt++; } };
      for(const line of txt.split('\\n')){ const m=line.match(/^##\\s*(.+?)\\s*$/); if(m){ flush(); cur=m[1].slice(0,30); buf=[]; } else buf.push(line); } flush(); }
    else { const n=f.name.replace(/\\.[^.]+$/,'').slice(0,30); o[n]=txt; last=n; cnt++; } }""")
rep36("const fs2=[...(e.target.files||[])]; if(!fs2.length) return; const o=loadSets(); let last='';","const fs2=[...(e.target.files||[])]; if(!fs2.length) return; const o=loadSets(); let last='', cnt=0;")
rep36("$('msg').textContent=`📂 파일 ${fs2.length}개를 보관함에 넣었어요.`;","$('msg').textContent=`📂 목록 ${cnt}개를 보관함에 넣었어요.`;")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 37차: 대기 화면 카메라 미리 보기
s=open('/home/claude/drag-game.html').read()
def rep37(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep37('    <button class="go" id="startBtn">START!</button>','''    <div id="pvBox" style="margin:12px 0 0;text-align:center">
      <button class="opt" type="button" id="pvBtn" style="margin:0">📷 카메라 미리 보기</button>
      <div id="pvWrap" style="display:none;gap:10px;justify-content:center;margin-top:10px;flex-wrap:wrap">
        <div style="flex:1;min-width:200px;max-width:420px"><div id="pvLab0" style="font-size:16px;color:#e0306f"></div><video id="pv0" playsinline muted autoplay style="display:block;width:100%;border-radius:16px;border:4px solid #5d4a6e;transform:scaleX(-1);background:#222"></video></div>
        <div id="pvCol1" style="flex:1;min-width:200px;max-width:420px;display:none"><div style="font-size:16px;color:#1f7fe0">2P 카메라</div><video id="pv1" playsinline muted autoplay style="display:block;width:100%;border-radius:16px;border:4px solid #5d4a6e;transform:scaleX(-1);background:#222"></video></div>
      </div>
      <p class="note" id="pvMsg" style="text-align:center;min-height:0;margin:6px 0 0"></p>
    </div>
    <button class="go" id="startBtn">START!</button>''')
rep37("$('stopBtn').addEventListener('click',","""// 카메라 미리 보기: 게임과 같은 카메라를 미리 켜 두고, START 하면 그대로 이어서 써요
async function openStreams(){ const two=twoCam();
  const vc=()=>(two?{width:{ideal:640},height:{ideal:480},frameRate:{ideal:30,max:30}}:{width:{ideal:1280},height:{ideal:720},frameRate:{ideal:60}});
  const devOf=v=>{ try{ return v.srcObject.getVideoTracks()[0].getSettings().deviceId; }catch(e){ return ''; } };
  const stopV=v=>{ try{ v.srcObject.getTracks().forEach(x=>x.stop()); }catch(e){} v.srcObject=null; };
  if(video.srcObject&&two&&devOf(video)!==$('camSel0').value) stopV(video);
  if(video2.srcObject&&(!two||devOf(video2)!==$('camSel1').value)) stopV(video2);
  if(!video.srcObject){ const id=two?$('camSel0').value:null; video.srcObject=await navigator.mediaDevices.getUserMedia({video:{...vc(),...(id?{deviceId:{exact:id}}:{facingMode:'user'})},audio:false}); }
  await video.play().catch(()=>{});
  let err2='';
  if(two){ try{ if(!video2.srcObject) video2.srcObject=await navigator.mediaDevices.getUserMedia({video:{...vc(),deviceId:{exact:$('camSel1').value}},audio:false}); await video2.play().catch(()=>{}); }catch(e){ err2='2P 카메라를 켜지 못했어요 — 두 카메라를 컴퓨터 양쪽의 다른 USB 포트에 꽂아 주세요.'; } }
  return {two,err2}; }
let pvOn=false;
async function showPreview(){ const m=$('pvMsg'); m.textContent='카메라를 켜는 중…';
  try{ const {two,err2}=await openStreams(); pvOn=true;
    $('pvWrap').style.display='flex'; $('pv0').srcObject=video.srcObject; $('pvLab0').textContent=two?'1P 카메라':'카메라';
    $('pvCol1').style.display=two&&video2.srcObject?'':'none'; if(two&&video2.srcObject) $('pv1').srcObject=video2.srcObject;
    $('pvBtn').textContent='📷 미리 보기 닫기'; m.textContent=err2||'손바닥을 펴서 화면 가운데에 잘 보이는지 확인해 보세요.';
  }catch(e){ m.textContent=e.name==='NotAllowedError'?'카메라 권한이 차단되어 있어요. 주소창 왼쪽 아이콘에서 카메라를 허용해 주세요.':'카메라를 켜지 못했어요 ('+e.name+').'; } }
function hidePreview(){ pvOn=false; $('pvWrap').style.display='none'; $('pv0').srcObject=null; $('pv1').srcObject=null; $('pvBtn').textContent='📷 카메라 미리 보기'; $('pvMsg').textContent=''; }
$('pvBtn').addEventListener('click',()=>pvOn?hidePreview():showPreview());
['camSel0','camSel1'].forEach(id=>$(id).addEventListener('change',()=>{ if(pvOn) showPreview(); }));
document.querySelector('.row[data-k="twocam"]').addEventListener('click',()=>setTimeout(()=>{ if(pvOn) showPreview(); },400));
document.querySelector('.row[data-k="players"]').addEventListener('click',()=>setTimeout(()=>{ if(pvOn) showPreview(); },50));
$('stopBtn').addEventListener('click',""")
# 시작할 때 미리보기 화면은 끄되 카메라 스트림은 그대로 (게임이 이어서 씀)
rep37("$('startBtn').addEventListener('click',async()=>{\n  turn=0; cam2Err='';","$('startBtn').addEventListener('click',async()=>{\n  turn=0; cam2Err=''; if(pvOn) hidePreview();")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
open('/home/claude/t/drag.html','w').write(t)
# ---- 38차: 테스트용 손 주입
s=open('/home/claude/drag-game.html').read()
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }",1)
open('/home/claude/t/drag.html','w').write(t)
# ---- 39차: 손바닥 대고 고르기 켜기/끄기
s=open('/home/claude/drag-game.html').read()
def rep39(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep39('    <div id="diffBox"><label>난이도</label>','''    <label>🖐 손바닥 대고 고르기 (1초)</label>
    <div class="row" data-k="dwell"><button class="opt on" data-v="on">켜기</button><button class="opt" data-v="off">끄기</button></div>
    <div id="diffBox"><label>난이도</label>''')
rep39("k==='order'||k==='show'||k==='review'||k==='diff'||k==='twocam')","k==='order'||k==='show'||k==='review'||k==='diff'||k==='twocam'||k==='dwell')")
rep39("mode:'word', voice:'on', twocam:'off',","mode:'word', voice:'on', twocam:'off', dwell:'on',")
rep39("const OKEYS=['dir','time','order','show','voice','cam','diff'];","const OKEYS=['dir','time','order','show','voice','cam','diff','dwell'];")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }",1)
open('/home/claude/t/drag.html','w').write(t)
# ---- 40차: 대기 화면 새 디자인 (반 칩·단어/카메라 두 칸·카메라 밑 이름)
s=open('/home/claude/drag-game.html').read()
def rep40(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
CSS40='''<style>
#setup{padding:18px!important;align-items:flex-start!important;overflow:auto}
.card.v2{width:min(1240px,98vw)!important;max-height:none!important;overflow:visible!important;border:0!important;border-radius:32px!important;background:rgba(255,253,248,.96)!important;box-shadow:0 18px 50px rgba(60,90,80,.18)!important;padding:22px 28px 18px!important;margin:auto}
.v2 .hdr{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.v2 .logo{font-size:clamp(38px,4.4vw,56px)!important;text-align:left;margin:0}
.v2 #topMenu{margin:0;gap:8px}
.v2 #topMenu .opt{min-height:0;font-size:16px!important;padding:8px 14px!important;border-width:2px!important;box-shadow:none!important;background:#f4f1ea!important;border-color:#f4f1ea!important}
.v2 #topMenu .opt:hover{background:#e9f7f1!important}
.v2 .sub{display:none}
.v2 #classRow{display:none!important}
.chips{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:8px 0 2px}
.chips .cl{font:19px 'Jua';border:0;border-radius:999px;padding:9px 18px;background:#f1eee7;color:#5d7c70;cursor:pointer;display:inline-flex;align-items:center;gap:8px;transition:.15s}
.chips .cl:hover{background:#e6f5ef}
.chips .cl.on{background:#3b5a4f;color:#fff;box-shadow:0 4px 12px rgba(59,90,79,.25)}
.chips .cl .x{font-size:14px;opacity:.6;padding:0 2px}
.chips .cl .x:hover{opacity:1}
.chips .cl.add{background:transparent;border:2px dashed #b9d9cc;color:#5d9c84;padding:7px 16px}
.chips .lab{font-size:17px;color:#8aa89c;margin-right:4px}
.v2 .row[data-k="mode"]{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:12px 0 0}
.v2 .row[data-k="mode"] .opt{margin:0;height:84px;border-radius:22px!important;border:4px solid transparent!important;box-shadow:none!important;background:linear-gradient(#0003,#0004),var(--img) center 65%/cover!important;position:relative;font-size:28px!important;color:#fff!important;text-shadow:0 2px 6px rgba(0,0,0,.45);filter:saturate(.75) brightness(.92);opacity:.75;transition:.15s}
.v2 .row[data-k="mode"] .opt.on{border-color:#7fd1b0!important;filter:none;opacity:1;box-shadow:0 8px 20px rgba(127,209,176,.45)!important}
.v2 .cols{display:grid;grid-template-columns:1.1fr 1fr;gap:16px;margin-top:12px;align-items:start}
@media (max-width:900px){.v2 .cols{grid-template-columns:1fr}}
.v2 .pane{background:#fff;border-radius:24px;padding:16px 18px;box-shadow:0 2px 0 #eee8dc inset,0 0 0 2px #f1ece2}
.v2 .ph{font-size:22px;color:#3b5a4f;margin:0 0 10px;display:flex;align-items:center;gap:8px}
.v2 .ph small{font-size:15px;color:#9bb3aa}
.v2 label{font-size:17px!important;margin:10px 0 6px!important}
.v2 #wordsLabel{display:none}
.v2 #setBox{background:transparent!important;padding:0!important;margin:0 0 10px!important;gap:6px!important}
.v2 #setBox b{display:none}
.v2 select{appearance:none;-webkit-appearance:none;font:17px 'Jua'!important;color:#3b5a4f;background:#f6f3ec url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='9'%3E%3Cpath d='M1 1l6 6 6-6' stroke='%235d7c70' stroke-width='2.4' fill='none' stroke-linecap='round'/%3E%3C/svg%3E") no-repeat right 14px center!important;border:2px solid #f6f3ec!important;border-radius:14px!important;padding:10px 38px 10px 14px!important;cursor:pointer}
.v2 #setSel{flex:1;min-width:150px}
.v2 #setBox .opt,.v2 .tools .opt{min-height:0;margin:0;font-size:15px!important;padding:9px 12px!important;border-width:2px!important;box-shadow:none!important;background:#f6f3ec!important;border-color:#f6f3ec!important;border-radius:14px!important}
.v2 #words{height:min(40vh,360px);min-height:200px;font-size:21px!important;border:2px solid #e8e2d6!important;border-radius:18px!important;background:#fffdf8!important}
.v2 #words:focus{outline:none;border-color:#7fd1b0!important;box-shadow:0 0 0 4px #e3f6ee}
.v2 .tools{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:10px 0 0}
.v2 #splitBox{margin:8px 0 0!important}
.v2 #splitBox>summary{list-style:none;font-size:15px!important;display:inline-block;background:#f6f3ec;border-radius:14px;padding:9px 12px;color:#3b5a4f}
.v2 #splitBox>summary::-webkit-details-marker{display:none}
.v2 #splitBox[open]>summary{background:#e3f6ee}
.v2 #wordsNote{font-size:14px!important;margin:8px 2px 0}
.v2 .row[data-k="players"]{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0}
.v2 .row[data-k="players"] .opt{margin:0;font-size:20px!important}
.v2 #twoCamBox{border:0!important;background:transparent;padding:0!important;margin:8px 0 0!important}
.v2 #twoCamBox>label{display:none}
.v2 #twoCamBox .row[data-k="twocam"]{margin:0;gap:8px}
.v2 #twoCamBox .row[data-k="twocam"] .opt{min-height:0;font-size:15px!important;padding:6px 14px!important;border-width:2px!important;box-shadow:none!important}
.v2 .camOff .pl{position:absolute;top:10px;font-size:18px;padding:3px 12px;border-radius:999px;background:#fff3}
.v2 .camOff b{font-size:36px!important}
.v2 #pvBox{margin:12px 0 0!important}
.v2 #pvBtn{display:none}
.v2 #pvWrap{display:grid!important;grid-template-columns:1fr;gap:10px;margin:0!important}
.v2 #pvWrap.two{grid-template-columns:1fr 1fr}
.v2 #pvWrap>div{max-width:none!important;min-width:0!important;position:relative}
.v2 #pvLab0,.v2 #pvCol1>div:first-child{display:none}
.v2 #pv0,.v2 #pv1{aspect-ratio:16/9;object-fit:cover;border:0!important;border-radius:20px!important;background:#2f3b37!important}
.v2 .camOff{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:#e8f5ef;font-size:20px;cursor:pointer;border-radius:20px;background:radial-gradient(circle at 50% 45%,#3f514a,#2a3531)}
.v2 .camOff b{font-size:44px}
.v2 .camOff span{font-size:15px;opacity:.75}
.v2 .split{position:absolute;top:0;bottom:0;left:50%;border-left:3px dashed rgba(255,255,255,.7);pointer-events:none}
.v2 .nameRow{display:grid;grid-template-columns:1fr;gap:10px;margin-top:10px}
.v2 .nameRow.two{grid-template-columns:1fr 1fr}
.v2 .nameRow input.name{width:100%;min-width:0!important;margin:0;font:20px 'Jua'!important;text-align:center;padding:12px!important;border-radius:16px!important;border:3px solid #ffc7de!important}
.v2 .nameRow input#pn1{border-color:#bcdcff!important}
.v2 #pvMsg{font-size:14px!important}
.v2 .camTools{display:flex;justify-content:flex-end;gap:6px;margin-top:6px}
.v2 .camTools button{font:14px 'Jua';border:0;background:transparent;color:#8aa89c;cursor:pointer;padding:4px 6px}
.v2 #pv0,.v2 #pv1{max-height:34vh;width:100%}
.v2 #startBtn{font-family:'Lilita One','Jua'!important;letter-spacing:2px;font-size:40px!important;margin:16px 0 0!important;border-radius:22px!important;padding:16px!important}
.v2 #msg{min-height:0;margin:8px 0 0}
.v2 #more{margin:16px 0 0;background:#f8f6f0;border-radius:18px;padding:10px 16px}
.v2 #more>summary{cursor:pointer;font-size:18px;color:#5d7c70}
.v2 .foot{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;align-items:center;margin-top:10px}
.v2 .foot .note,.v2 .foot .brand{margin:0!important;font-size:13px!important}
</style>
</head>'''
rep40('</head>',CSS40)
JS40='''
// ---- 새 대기 화면 배치 (기존 요소를 옮겨서 기능은 그대로)
(function(){ const card=document.querySelector('#setup .card'); if(!card) return; card.classList.add('v2');
  const el=(t,c,h)=>{ const e=document.createElement(t); if(c) e.className=c; if(h!=null) e.innerHTML=h; return e; };
  const logo=card.querySelector('.logo'), hdr=el('div','hdr'); card.insertBefore(hdr,logo); hdr.append(logo,$('topMenu'));
  const chips=el('div','chips'); hdr.after(chips);
  const modeRow=card.querySelector('.row[data-k="mode"]'); chips.after(modeRow); const ml=modeRow.previousElementSibling; if(ml&&ml.tagName==='LABEL'&&ml.textContent==='게임') ml.remove();
  try{ const b=modeRow.querySelectorAll('.opt'); b[0].style.setProperty('--img',`url(${ASSETS.bgR})`); b[1].style.setProperty('--img',`url(${ASSETS.bgT})`); }catch(e){}
  const cols=el('div','cols'), L=el('div','pane'), R=el('div','pane'); cols.append(L,R); modeRow.after(cols);
  const hw=el('div','ph','📝 단어 <small id="wHint"></small>'); L.append(hw,$('setBox'),$('words'));
  const tools=el('div','tools'); L.append(tools); const ocrB=$('ocrBtn'), ocrRow=ocrB.parentElement; tools.append(ocrB,$('splitBox')); L.append($('ocrMsg'),$('wordsNote')); try{ ocrRow.remove(); }catch(e){}
  $('setSave').textContent='💾'; $('setSave').title='지금 목록 저장'; $('setFile').textContent='📂'; $('setFile').title='파일에서 불러오기'; $('setDel').title='이 목록 지우기';
  $('ocrBtn').textContent='📷 사진'; try{ $('splitBox').querySelector('summary').textContent='✂️ 영·한 합치기'; }catch(e){} $('wordsNote').textContent='Ctrl+V로 캡처도 OK';
  const hp=el('div','ph','🙋 누가 해요?'); const pl=card.querySelector('.row[data-k="players"]'); const plL=pl.previousElementSibling; if(plL&&plL.tagName==='LABEL') plL.remove();
  R.append(hp,pl,$('twoCamBox'),$('pvBox'));
  const c0=$('pv0').parentElement; const off0=el('div','camOff','<b>📷</b>눌러서 카메라 켜기<span>손이 잘 보이는지 확인해요</span><i class="pl" style="left:12px;font-style:normal">1P</i><i class="pl" style="right:12px;font-style:normal">2P</i>'); c0.append(off0); const sp=el('div','split'); c0.append(sp);
  off0.addEventListener('click',()=>{ if(!pvOn) showPreview(); });
  const nr=el('div','nameRow'); const nmRow=$('pn0').parentElement; const nmL=nmRow.previousElementSibling; nr.append($('pn0'),$('pn1')); $('pvWrap').after(nr); try{ nmRow.remove(); if(nmL&&nmL.tagName==='LABEL') nmL.remove(); }catch(e){}
  const ct=el('div','camTools','<button type="button" id="camOffBtn">카메라 끄기</button>'); nr.after(ct); $('camOffBtn').addEventListener('click',()=>{ if(pvOn) hidePreview(); });
  R.append($('startBtn'),$('msg'));
  const more=$('more'); cols.after(more); const foot=el('div','foot'); more.after(foot); card.querySelectorAll(':scope > .note, :scope > .brand').forEach(n=>foot.append(n));
  try{ const lab=card.querySelector('label[style*="display:none"]'); if(lab) lab.remove(); }catch(e){}
  function renderChips(){ const cur=curClass(); chips.innerHTML='<span class="lab">🏫</span>'; for(const c of classList()){ const b=el('button','cl'+(c===cur?' on':'')); b.type='button'; b.textContent=c; if(c===cur&&classList().length>1){ const x=el('span','x','✕'); x.title='이 반 지우기'; x.addEventListener('click',ev=>{ ev.stopPropagation(); const s=$('classSel'); s.value='__del'; s.dispatchEvent(new Event('change')); }); b.append(x); } b.addEventListener('click',()=>{ if(c!==curClass()) switchClass(c); }); chips.append(b); }
    const a=el('button','cl add','＋ 새 반'); a.type='button'; a.addEventListener('click',()=>$('classAdd').click()); chips.append(a); }
  new MutationObserver(renderChips).observe($('classSel'),{childList:true}); renderChips();
  function refresh(){ const two=opts.players===2, cams=!!(pvOn&&video2.srcObject&&$('pvCol1').style.display!=='none');
    $('pvWrap').classList.toggle('two',cams); nr.classList.toggle('two',two); off0.style.display=pvOn?'none':''; sp.style.display=two&&!cams&&pvOn?'':'none'; off0.querySelectorAll('.pl').forEach(x=>x.style.display=two&&!cams?'':'none'); ct.style.display=pvOn?'':'none';
    $('pn0').placeholder=two?'1P 이름 (왼쪽)':'이름 · 여러 명은 쉼표로'; $('pn1').placeholder='2P 이름 (오른쪽)';
    $('wHint').textContent=opts.mode==='word'?'한 줄에 하나씩 · 영어 - 뜻':'한 줄에 하나씩 · 영어 = 뜻'; }
  document.addEventListener('click',()=>setTimeout(refresh,60)); setInterval(()=>{ if(!$('setup').classList.contains('hide')) refresh(); },700); refresh();
  // 카메라 권한이 이미 있으면 바로 미리 보기
  try{ if(location.protocol!=='file:'&&navigator.permissions) navigator.permissions.query({name:'camera'}).then(p=>{ if(p.state==='granted'&&!pvOn) showPreview(); }).catch(()=>{}); }catch(e){}
})();
</script>'''
A40="document.querySelector('.row[data-k=\"players\"]').addEventListener('click',()=>setTimeout(()=>{ if(pvOn) showPreview(); },50));"
rep40(A40,A40+JS40.replace('</script>',''))
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/t/drag.html','w').write(t)
# ---- 41차: 반·학생 이름 두 게임 공통 저장 (cc_names+반) + 다른 탭 변경 바로 반영
s=open('/home/claude/drag-game.html').read()
def rep41(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep41("$('msg').textContent=`🏫 ${c} 기록을 열었어요.`; }","loadNames(); $('msg').textContent=`🏫 ${c} 기록을 열었어요.`; }")
rep41("\n// ---- 새 대기 화면 배치","""
// 반별 학생 이름: 단어 풍선 팡팡과 함께 써요
function NK(){ return 'cc_names'+CK(); }
function loadNames(){ try{ const a=JSON.parse(localStorage.getItem(NK())||'null'); if(Array.isArray(a)){ $('pn0').value=a[0]||''; $('pn1').value=a[1]||''; } }catch(e){} }
function saveNames(){ try{ localStorage.setItem(NK(),JSON.stringify([$('pn0').value,$('pn1').value])); }catch(e){} }
['pn0','pn1'].forEach(id=>$(id).addEventListener('input',saveNames)); loadNames();
$('words').addEventListener('input',()=>{ try{ localStorage.setItem(SKEY(),$('words').value); }catch(e){} });
window.addEventListener('storage',e=>{ if(!e.key||!/^(cc_|dragWords)/.test(e.key)) return; if($('setup').classList.contains('hide')) return; const a=document.activeElement; if(a&&(a.tagName==='TEXTAREA'||a.tagName==='INPUT')) return;
  try{ fillClasses(); loadList(); fillSets(); loadNames(); prog=loadProg(); }catch(err){} });
// ---- 새 대기 화면 배치""")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/t/drag.html','w').write(t)
# ---- 42차: 반·학생 명단 관리(공통) + 바퀴 수
s=open('/home/claude/drag-game.html').read()
def rep42(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
SH=open('/tmp/cc/shared.html').read()
i=s.rfind('</body>'); s=s[:i]+SH+'\n'+s[i:]
rep42("if(c===cur&&classList().length>1){ const x=el('span','x','✕');","if(false){ const x=el('span','x','✕');")
rep42("const a=el('button','cl add','＋ 새 반'); a.type='button'; a.addEventListener('click',()=>$('classAdd').click()); chips.append(a); }","const a=el('button','cl add','✏️ 반 관리'); a.type='button'; a.addEventListener('click',()=>window.ccOpenMgr()); chips.append(a); }")
rep42("const ct=el('div','camTools'","window.ccOnChange=()=>{ try{ fillClasses(); loadList(); fillSets(); loadNames(); prog=loadProg(); }catch(e){} }; window.ccMountRoster(nr);\n  const ct=el('div','camTools'")
# 바퀴 수
rep42('<button class="opt" data-v="seq">1️⃣ 순서대로 한 번씩</button><button class="opt" data-v="once">🔀 섞어서 한 번씩</button></div>','<button class="opt" data-v="seq">1️⃣ 순서대로</button><button class="opt" data-v="once">🔀 섞어서</button></div>\n    <div id="lapsBox"><label>몇 바퀴</label><div class="row" data-k="laps"><button class="opt on" data-v="1">1바퀴</button><button class="opt" data-v="2">2바퀴</button><button class="opt" data-v="3">3바퀴</button><button class="opt" data-v="5">5바퀴</button></div></div>')
rep42('<p class="note">한 번씩: 목록을 다 맞히면 끝나요</p>','<p class="note" id="lapsNote">🎲 랜덤: 시간 동안 계속 나와요 · 순서대로/섞어서: 바퀴마다 모든 단어가 한 번씩 꼭 나오고, 정한 바퀴를 다 돌면 끝나요 (섞어서는 바퀴마다 새로 섞어요)</p>')
rep42("order:'rand',","order:'rand', laps:1,")
rep42("const OKEYS=['dir','time','order',","const OKEYS=['dir','time','order','laps',")
rep42("function makeQueue(list){ return opts.order==='seq'?[...list]:opts.order==='once'?[...list].sort(()=>Math.random()-0.5):null; }",
"""function makeQueue(list){ if(opts.order!=='seq'&&opts.order!=='once') return null; const q=[], L=Math.max(1,opts.laps||1);
  for(let r=0;r<L;r++){ let lap=[...list]; if(opts.order==='once'){ for(let i=lap.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [lap[i],lap[j]]=[lap[j],lap[i]]; } if(q.length&&lap.length>1&&lap[0]===q[q.length-1]) lap.push(lap.shift()); } q.push(...lap); }
  return q; }""")
rep42("if(p.queue) targets=p.queue.slice(0,n);","if(p.queue){ targets=[]; for(const w of p.queue){ if(!targets.includes(w)) targets.push(w); if(targets.length>=n) break; } }")
rep42("if(p.queue) p.queue=p.queue.filter(w=>w!==c.wd);","if(p.queue){ const qi=p.queue.indexOf(c.wd); if(qi>=0) p.queue.splice(qi,1); }")
rep42("({rand:'랜덤',seq:'순서대로',once:'섞어서 한 번씩'})[opts.order]","({rand:'랜덤',seq:'순서대로',once:'섞어서'})[opts.order]+(opts.order!=='rand'?' '+(opts.laps||1)+'바퀴':'')")
rep42("window.ccOnChange=()=>{","const lapsVis=()=>{ try{ $('lapsBox').style.display=opts.order==='rand'?'none':''; }catch(e){} }; lapsVis(); document.querySelector('.row[data-k=\"order\"]').addEventListener('click',()=>setTimeout(()=>{ lapsVis(); if(opts.order!=='rand'&&opts.time){ const b=document.querySelector('.row[data-k=\"time\"] [data-v=\"0\"]'); if(b) b.click(); } },0));\n  window.ccOnChange=()=>{")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/t/drag.html','w').write(t)
# ---- 43차: 카메라/마우스·터치 버튼(두 게임 공통 저장 cc_ctrl) + 시간 없음 랜덤도 바퀴로 끝나기
s=open('/home/claude/drag-game.html').read()
def rep43(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep43("function makeQueue(list){ if(opts.order!=='seq'&&opts.order!=='once') return null;","function makeQueue(list){ const ord=(opts.order==='rand'&&!opts.time)?'once':opts.order; if(ord!=='seq'&&ord!=='once') return null;")
rep43("let lap=[...list]; if(opts.order==='once'){","let lap=[...list]; if(ord==='once'){")
rep43("const lapsVis=()=>{ try{ $('lapsBox').style.display=opts.order==='rand'?'none':''; }catch(e){} };","const lapsVis=()=>{ try{ $('lapsBox').style.display=(opts.order==='rand'&&opts.time)?'none':''; }catch(e){} }; document.querySelector('.row[data-k=\"time\"]').addEventListener('click',()=>setTimeout(lapsVis,0));")
rep43("({rand:'랜덤',seq:'순서대로',once:'섞어서'})[opts.order]+(opts.order!=='rand'?' '+(opts.laps||1)+'바퀴':'')","({rand:'랜덤',seq:'순서대로',once:'섞어서'})[opts.order]+((opts.order!=='rand'||!opts.time)?' '+(opts.laps||1)+'바퀴':'')")
rep43('<p class="note" id="lapsNote">🎲 랜덤: 시간 동안 계속 나와요 · 순서대로/섞어서: 바퀴마다 모든 단어가 한 번씩 꼭 나오고, 정한 바퀴를 다 돌면 끝나요 (섞어서는 바퀴마다 새로 섞어요)</p>','<p class="note" id="lapsNote">바퀴마다 모든 단어가 한 번씩 나와요</p>')
# 조작 버튼
rep43('<div class="row" data-k="ctrl" style="display:none"><button class="opt on" data-v="cam">📷 카메라 손 인식</button><button class="opt" data-v="touch">👆 터치·마우스 (폰·태블릿)</button></div>','<div class="row" data-k="ctrl" id="ctrlRow"><button class="opt on" data-v="cam">📷 카메라</button><button class="opt" data-v="touch">🖱 마우스·터치</button></div>')
rep43("  R.append(hp,pl,$('twoCamBox'),$('pvBox'));","  R.append(hp,pl,$('ctrlRow'),$('twoCamBox'),$('pvBox')); const tnote=el('p','tnote','🖱 끌어다 놓아요'); $('pvBox').before(tnote);\n  try{ const v=localStorage.getItem('cc_ctrl'); if(v==='touch'||v==='cam') opts.ctrl=v; }catch(e){} document.querySelectorAll('#ctrlRow .opt').forEach(b=>b.classList.toggle('on',b.dataset.v===opts.ctrl));\n  $('ctrlRow').addEventListener('click',()=>setTimeout(()=>{ try{ localStorage.setItem('cc_ctrl',opts.ctrl); }catch(e){} if(opts.ctrl==='touch'&&pvOn) hidePreview(); refresh(); },0));")
rep43("    $('pvWrap').classList.toggle('two',cams);","    R.classList.toggle('touch',opts.ctrl==='touch');\n    $('pvWrap').classList.toggle('two',cams);")
rep43("if(p.state==='granted'&&!pvOn) showPreview();","if(p.state==='granted'&&!pvOn&&opts.ctrl!=='touch') showPreview();")
rep43("</style>\n</head>",""".v2 #ctrlRow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0 0}
.v2 #ctrlRow .opt{margin:0;min-height:0;font-size:17px!important;padding:8px 10px!important;border-width:2px!important;box-shadow:none!important}
.v2 .tnote{display:none;margin:12px 0 0;padding:14px;border-radius:18px;background:#f3faf7;color:#5d7c70;font-size:17px;text-align:center}
.v2 .pane.touch .tnote{display:none}
.v2 .pane.touch #pvWrap,.v2 .pane.touch .camTools,.v2 .pane.touch #twoCamBox,.v2 .pane.touch #pvMsg{display:none!important}
</style>
</head>""")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/t/drag.html','w').write(t)
# ---- 44차: 사진·영한 합치기 버튼 높이 맞추기
s=open('/home/claude/drag-game.html').read()
def rep44(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep44("</style>\n</head>",""".v2 .tools{align-items:flex-start}
.v2 .tools>#ocrBtn,.v2 #splitBox>summary{height:42px!important;box-sizing:border-box!important;display:inline-flex!important;align-items:center!important;padding:0 16px!important;font:16px 'Jua'!important;border:0!important;border-radius:14px!important;background:#f6f3ec!important;color:#3b5a4f!important;margin:0!important;line-height:1!important;cursor:pointer}
.v2 #splitBox{margin:0!important}
.v2 #splitBox[open]{flex-basis:100%}
.v2 #splitBox[open]>summary{background:#e3f6ee!important;margin-bottom:8px!important}
</style>
</head>""")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/t/drag.html','w').write(t)
# ---- 45차: 단어 기차 한글 뜻을 넓은 판에 크게 (긴 문장은 줄바꿈, 시계 안 가리게)
s=open('/home/claude/drag-game.html').read()
def rep45(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep45("""    if(opts.mode!=='word'){
    ctx.save(); ctx.translate(B.cx,B.y+B.h/2); ctx.scale(sc,sc); uiImg(B.key,-B.w/2,-B.h/2,B.w,B.h);""","""    if(opts.mode!=='word'){ drawKoPanel(p,sc); }
    if(false){
    ctx.save(); ctx.translate(B.cx,B.y+B.h/2); ctx.scale(sc,sc); uiImg(B.key,-B.w/2,-B.h/2,B.w,B.h);""")
rep45("function tickW(){","""function koPanelBox(p){ const pw=p.x1-p.x0, hh=hudH();
  if(pw<600){ const B=boardBox(p); return {L:B.x,R:B.x+B.w,y:B.y,maxH:Math.max(B.h,H*0.16)}; }
  if(opts.players===2){ const tw=timerW(), kw=tickW(), L=p.i===0?p.x0+kw+18:W/2+tw/2+10, R=p.i===0?W/2-tw/2-10:p.x1-kw-18; return {L,R,y:10,maxH:Math.max(hh,H*0.24)}; }
  const L=timerW()+28, R=W-tickW()-30; return {L,R,y:10,maxH:Math.max(hh,H*0.26)}; }
function wrapKo(txt,maxW,maxLines,big,small,font,maxH){ const words=String(txt).split(/\\s+/).filter(Boolean);
  for(let s=big;s>=small;s-=2){ ctx.font=`${s}px ${font}`; const lines=[]; let cur='';
    for(const w of words){ const t=cur?cur+' '+w:w; if(ctx.measureText(t).width<=maxW||!cur) cur=t; else { lines.push(cur); cur=w; } } if(cur) lines.push(cur);
    if(lines.length<=maxLines&&lines.every(l=>ctx.measureText(l).width<=maxW)&&(!maxH||lines.length*s*1.22+s*0.9<=maxH)) return {s,lines}; }
  ctx.font=`${small}px ${font}`; const lines=[]; let cur=''; for(const w of words){ const t=cur?cur+' '+w:w; if(ctx.measureText(t).width<=maxW||!cur) cur=t; else { lines.push(cur); cur=w; } } if(cur) lines.push(cur); return {s:small,lines}; }
function drawKoPanel(p,sc){ const txt=p.sent?(p.sent.ko||'단어를 순서대로 연결해요'):''; if(!txt) return;
  const K=koPanelBox(p); if(p.slots&&p.slots.length){ const top=Math.min(...p.slots.map(s=>s.y-s.h*0.7)); K.maxH=Math.max(54,Math.min(K.maxH,top-K.y-10)); } const w=K.R-K.L, padX=Math.max(14,w*0.04), font=fontOf(txt), two=opts.players===2||(p.x1-p.x0)<600;
  const big=Math.round(two?Math.min(H*0.062,46):Math.min(H*0.085,64)), small=Math.round(two?Math.max(16,H*0.026):Math.max(18,H*0.03)), maxL=5;
  const r=wrapKo(txt,w-padX*2,maxL,big,small,font,K.maxH), lh=Math.round(r.s*1.22), ph=Math.min(K.maxH,Math.max(r.lines.length*lh+r.s*0.9,big*1.7)), cx=K.L+w/2, cy=K.y+ph/2;
  ctx.save(); ctx.translate(cx,cy); ctx.scale(sc,sc);
  rr(-w/2+4,-ph/2+7,w,ph,22*U); ctx.fillStyle='rgba(30,50,110,0.25)'; ctx.fill();
  rr(-w/2,-ph/2,w,ph,22*U); ctx.fillStyle='#fffdf6'; ctx.fill(); ctx.lineWidth=Math.max(4,LW*1.2); ctx.strokeStyle='#3a5bb0'; ctx.stroke();
  rr(-w/2+7*U,-ph/2+7*U,w-14*U,ph-14*U,16*U); ctx.lineWidth=Math.max(1.5,LW*0.4); ctx.strokeStyle='#bcd0f3'; ctx.stroke();
  ctx.fillStyle=INK; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.font=`${r.s}px ${font}`;
  const n=r.lines.length, y0=-(n-1)*lh/2; r.lines.forEach((l,i)=>{ ctx.save(); ctx.beginPath(); ctx.rect(-w/2+6,-ph/2+4,w-12,ph-8); ctx.clip(); ctx.fillText(l,0,y0+i*lh+2); ctx.restore(); });
  ctx.restore(); }
function tickW(){""")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/t/drag.html','w').write(t)
# ---- 46차: 마우스·터치 모드에서는 카메라 화면·손 인식 끄기
s=open('/home/claude/drag-game.html').read()
def rep46(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep46("  if(opts.cam==='show'&&camOK&&video.readyState>=2){ if(twoCam()","  if(opts.ctrl!=='touch'&&opts.cam==='show'&&camOK&&video.readyState>=2){ if(twoCam()")
rep46("  if(opts.cam==='small' && camOK && video.readyState>=2){\n    const pw=Math.min(opts.players===2?130:200","  if(opts.ctrl!=='touch'&&opts.cam==='small' && camOK && video.readyState>=2){\n    const pw=Math.min(opts.players===2?130:200")
rep46("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(opts.ctrl==='touch'){ tips=[]; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/drag-game.html','w').write(s)
t=re.sub(r'^import \{FilesetResolver.*$','const FilesetResolver={},HandLandmarker={};',s,flags=re.M)
t=t.replace("function loop(now){","function loop(now){ window.__P=players; window.__plate=plate; window.__pet=petBox;",1)
t=t.replace("endAt=now+opts.time*1000;","endAt=now+(window.__END||opts.time*1000);")
t=t.replace("  if(opts.ctrl==='touch'){ tips=[]; return; }\n","  if(window.__tips){ tips=window.__tips; lastTips=tips; detFresh=true; return; }\n  if(opts.ctrl==='touch'){ tips=[]; return; }\n",1)
open('/home/claude/t/drag.html','w').write(t)
