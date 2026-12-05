# 풍선 게임 사이트용 사본: 🏠 버튼 + 반별 단어(그랩앤고와 같은 저장소) 연동
s=open('/home/claude/word-balloon-game.html').read()
def rep(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
rep('<div class="screen" id="setup">','<div class="screen" id="setup" data-x="1">')
i=s.index('<div class="card">',s.index('id="setup"'))+len('<div class="card">')
s=s[:i]+'''
  <a href="./" id="homeBtn" style="display:inline-block;margin:0 0 8px;padding:8px 16px;border-radius:999px;background:#fff;border:3px solid #ddd;text-decoration:none;color:#333;font-size:17px">🏠 게임 목록</a>
<script>if(location.protocol==='file:')document.getElementById('homeBtn').style.display='none';</script>'''+s[i:]
rep('<label for="words">단어 목록 (한 줄에 하나씩: 영어 - 뜻)</label>','''<style>
.cchips{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:14px 0 4px}
.cchips button{font:19px 'Jua';border:0;border-radius:999px;padding:9px 18px;background:#f1eee7;color:#555;cursor:pointer}
.cchips button.on{background:#3b5a4f;color:#fff}
.cchips button.add{background:transparent;border:2px dashed #bbb;padding:7px 16px}
#bSet{appearance:none;-webkit-appearance:none;font:17px 'Jua';flex:1;min-width:180px;background:#f6f3ec url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='9'%3E%3Cpath d='M1 1l6 6 6-6' stroke='%23555' stroke-width='2.4' fill='none' stroke-linecap='round'/%3E%3C/svg%3E") no-repeat right 14px center;border:0;border-radius:14px;padding:10px 38px 10px 14px;cursor:pointer}
#bSave{font:16px 'Jua';border:0;border-radius:14px;background:#f6f3ec;padding:10px 14px;cursor:pointer}
</style>
    <div class="cchips" id="cchips"></div>
    <label for="words">단어 목록 (한 줄에 하나씩: 영어 - 뜻)</label>
    <div style="display:flex;gap:8px;margin:0 0 8px"><select id="bSet"></select><button type="button" id="bSave">💾 보관함에 저장</button></div>''')
rep("let saved=null; try{ saved=localStorage.getItem('balloonWords'); }catch(e){}\n$('words').value = saved || SAMPLE;","""// 반별 단어: Grab & Go!와 같은 저장소를 함께 써요
const CLS0='우리 반';
function classList(){ try{ const a=JSON.parse(localStorage.getItem('cc_classes')||'[]'); return Array.isArray(a)&&a.length?a:[CLS0]; }catch(e){ return [CLS0]; } }
function curClass(){ try{ const c=localStorage.getItem('cc_class'); return c&&classList().includes(c)?c:classList()[0]; }catch(e){ return CLS0; } }
function CK(){ const c=curClass(); return c===CLS0?'':'__'+c; }
const WK=()=>'dragWords'+CK(), SETK=()=>'cc_sets_word'+CK();
function loadSets(){ try{ const o=JSON.parse(localStorage.getItem(SETK())||'{}'); return o&&typeof o==='object'?o:{}; }catch(e){ return {}; } }
function loadWords(){ let v=null; try{ v=localStorage.getItem(WK()); if(v==null&&!CK()) v=localStorage.getItem('balloonWords'); }catch(e){} $('words').value=v||SAMPLE; }
function fillSets(){ const o=loadSets(), names=Object.keys(o).sort((a,b)=>a.localeCompare(b,'ko',{numeric:true})); $('bSet').innerHTML=`<option value="">📚 저장한 목록 ${names.length}개 — 골라서 불러오기</option>`+names.map(n=>`<option>${n.replace(/[<>&]/g,'')}</option>`).join(''); }
function renderChips(){ const box=$('cchips'), cur=curClass(); box.innerHTML='<span style="font-size:18px">🏫</span>';
  for(const c of classList()){ const b=document.createElement('button'); b.type='button'; b.textContent=c; if(c===cur) b.className='on'; b.onclick=()=>{ try{ localStorage.setItem('cc_class',c); }catch(e){} renderChips(); loadWords(); fillSets(); $('msg').textContent=`🏫 ${c} 단어를 열었어요.`; }; box.append(b); }
  const a=document.createElement('button'); a.type='button'; a.className='add'; a.textContent='＋ 새 반'; a.onclick=()=>{ const n=(prompt('새 반 이름 (예: LSC2-2C, 월수 3시반)')||'').trim().slice(0,20); if(!n) return; const l=classList(); if(!l.includes(n)){ l.push(n); try{ localStorage.setItem('cc_classes',JSON.stringify(l)); }catch(e){} } try{ localStorage.setItem('cc_class',n); }catch(e){} renderChips(); loadWords(); fillSets(); }; box.append(a); }
$('bSet').addEventListener('change',e=>{ const n=e.target.value; if(!n) return; const o=loadSets(); if(o[n]==null) return; $('words').value=o[n]; try{ localStorage.setItem(WK(),o[n]); }catch(err){} $('msg').textContent=`📚 '${n}' 목록을 불러왔어요.`; });
$('bSave').addEventListener('click',()=>{ const n=(prompt('목록 이름 (예: Jungle Book Ch.2)')||'').trim().slice(0,40); if(!n) return; const o=loadSets(); if(o[n]!=null&&!confirm(`'${n}' 목록이 이미 있어요. 덮어쓸까요?`)) return; o[n]=$('words').value; try{ localStorage.setItem(SETK(),JSON.stringify(o)); }catch(e){} fillSets(); $('bSet').value=n; $('msg').textContent=`💾 '${n}'으로 저장했어요.`; });
renderChips(); loadWords(); fillSets();""")
rep("  try{ localStorage.setItem('balloonWords',$('words').value); }catch(e){}","  try{ localStorage.setItem(WK(),$('words').value); }catch(e){}")
rep('<p class="note">예시 단어가 들어 있어요. 수업 단어로 바꿔 붙여 넣으세요 (최소 4개). 마지막 목록은 이 컴퓨터에 저장돼요.</p>','<p class="note">반마다 따로 저장되고, Grab &amp; Go!와 같은 단어 목록을 함께 써요 (최소 4개).</p>')
# 학생 이름·순위도 반별로 (Grab & Go!와 같은 이름 저장소)
rep("b.onclick=()=>{ try{ localStorage.setItem('cc_class',c); }catch(e){} renderChips(); loadWords(); fillSets();","b.onclick=()=>{ try{ localStorage.setItem('cc_class',c); }catch(e){} renderChips(); loadWords(); fillSets(); try{ classHook(); }catch(e){}")
rep("try{ localStorage.setItem('cc_class',n); }catch(e){} renderChips(); loadWords(); fillSets(); };","try{ localStorage.setItem('cc_class',n); }catch(e){} renderChips(); loadWords(); fillSets(); try{ classHook(); }catch(e){} };")
rep("const RK='rank_'+GAME;","let RK='rank_'+GAME+CK();")
rep("function pName(i){ return ($('pn'+i).value||'').trim().slice(0,12); }","""var bTurn=0;
function pList(i){ return ($('pn'+i).value||'').split(/[,，、\\n]/).map(x=>x.trim()).filter(Boolean); }
function pName(i){ const l=pList(i); return l.length?l[bTurn%l.length].slice(0,12):''; }
function NK(){ return 'cc_names'+CK(); }
function loadNames(){ let a=null; try{ a=JSON.parse(localStorage.getItem(NK())||'null'); if(!Array.isArray(a)) a=JSON.parse(localStorage.getItem(RK+'_names')||'[]'); }catch(e){ a=[]; } $('pn0').value=a[0]||''; $('pn1').value=a[1]||''; bTurn=0; }
function saveNames(){ try{ localStorage.setItem(NK(),JSON.stringify([$('pn0').value,$('pn1').value])); }catch(e){} }
var classHook=()=>{ RK='rank_'+GAME+CK(); window.__RK=RK; loadNames(); };
['pn0','pn1'].forEach(id=>$(id).addEventListener('input',()=>{ bTurn=0; saveNames(); }));
$('words').addEventListener('input',()=>{ try{ localStorage.setItem(WK(),$('words').value); }catch(e){} });
window.addEventListener('storage',e=>{ if(!e.key||!/^(cc_|dragWords)/.test(e.key)) return; if($('setup').classList.contains('hide')) return; const a=document.activeElement; if(a&&(a.tagName==='TEXTAREA'||a.tagName==='INPUT')) return; renderChips(); loadWords(); fillSets(); classHook(); });""")
rep("try{ const last=JSON.parse(localStorage.getItem(RK+'_names')||'[]'); if(last[0]) $('pn0').value=last[0]; if(last[1]) $('pn1').value=last[1]; }catch(e){}","loadNames();")
rep("  try{ localStorage.setItem(RK+'_names',JSON.stringify(names)); }catch(e){}\n","")
rep("  $('saveMsg').textContent=msgs.join('  ·  ');","  if(pList(0).length>1||pList(1).length>1){ bTurn++; msgs.push('다음 차례: '+[pName(0),opts.players===2?pName(1):''].filter(Boolean).join(' vs ')); }\n  $('saveMsg').textContent=msgs.join('  ·  ');")
s=s.replace('<input class="name" id="pn0" maxlength="12" placeholder="이름">','<input class="name" id="pn0" maxlength="200" placeholder="이름 · 여러 명은 쉼표로" style="width:min(420px,100%)">',1)
s=s.replace('<input class="name" id="pn1" maxlength="12"','<input class="name" id="pn1" maxlength="200"',1)
rep("$('pn0').placeholder=two?'1P 이름':'이름'; }","$('pn0').placeholder=two?'1P 이름 · 쉼표로':'이름 · 여러 명은 쉼표로'; }")
# 반·학생 명단 관리(공통)
SH=open('/tmp/cc/shared.html').read(); i=s.rfind('</body>'); s=s[:i]+SH+'\n'+s[i:]
rep("const a=document.createElement('button'); a.type='button'; a.className='add'; a.textContent='＋ 새 반'; a.onclick=()=>{","const a=document.createElement('button'); a.type='button'; a.className='add'; a.textContent='✏️ 반 · 학생 관리'; a.onclick=()=>window.ccOpenMgr(); if(0)a.onclick=()=>{")
rep("renderChips(); loadWords(); fillSets();\"\"\")" if False else "renderChips(); loadWords(); fillSets();","renderChips(); loadWords(); fillSets();")
rep("loadNames();\n","loadNames();\nwindow.ccOnChange=()=>{ renderChips(); loadWords(); fillSets(); classHook(); }; \n")
# 카메라 / 마우스·터치 버튼 (Grab & Go!와 같은 설정 cc_ctrl)
rep("a.textContent='✏️ 반 · 학생 관리';","a.textContent='✏️ 반 관리';")
rep('<button type="button" id="bSave">💾 보관함에 저장</button>','<button type="button" id="bSave" title="보관함에 저장">💾</button>')
rep("`<option value=\"\">📚 저장한 목록 ${names.length}개 — 골라서 불러오기</option>`","`<option value=\"\">📚 목록 ${names.length}개</option>`")
i=s.index('<div class="row" data-k="players">'); j=s.index('</div>',i)+6
s=s[:j]+'\n    <div class="row" id="ctrlRow"><button class="opt on" data-v="cam" type="button">📷 카메라</button><button class="opt" data-v="touch" type="button">🖱 마우스·터치</button></div>'+s[j:]
rep('    <p class="note" style="text-align:center">카메라가 안 되면 마우스 클릭으로도 풍선을 터뜨릴 수 있어요.</p>\n','')
rep("  $('msg').textContent='카메라와 손 인식을 준비하고 있어요… (처음엔 몇 초 걸려요)'; $('startBtn').disabled=true;\n  const ok=await initCamera();","  const touch=bCtrl()==='touch'; $('msg').textContent=touch?'':'카메라와 손 인식을 준비하고 있어요… (처음엔 몇 초 걸려요)'; $('startBtn').disabled=true;\n  const ok=touch?true:await initCamera();")
rep("let mouseOK=false;","""let mouseOK=false;
function bCtrl(){ try{ return localStorage.getItem('cc_ctrl')==='touch'?'touch':'cam'; }catch(e){ return 'cam'; } }
function drawCtrl(){ document.querySelectorAll('#ctrlRow .opt').forEach(b=>b.classList.toggle('on',b.dataset.v===bCtrl())); }
$('ctrlRow').addEventListener('click',e=>{ const b=e.target.closest('.opt'); if(!b) return; try{ localStorage.setItem('cc_ctrl',b.dataset.v); }catch(err){} drawCtrl(); try{ sfx.click(); }catch(err){} });
window.addEventListener('storage',e=>{ if(e.key==='cc_ctrl') drawCtrl(); }); drawCtrl();""")
rep("$('pn0').value=''; $('pn1').value='';","")
rep('<button class="opt" data-v="2">2명 대결 (왼쪽 vs 오른쪽)</button>','<button class="opt" data-v="2">2명 대결</button>')
# 기본 조작: 주먹으로 이동 → 펴서 꾹
rep('<button class="opt on" data-v="hold">손가락으로 꾹 (0.25초)</button><button class="opt" data-v="palm">✊ 주먹으로 이동 → 🖐 펴서 꾹!</button>','<button class="opt on" data-v="palm">✊ 주먹 이동 → 🖐 펴서 꾹</button><button class="opt" data-v="hold">☝️ 손가락 꾹</button>')
rep("fog:'on', press:'hold'};","fog:'on', press:'palm'};")
# 가로 대기 화면
rep("window.addEventListener('storage',e=>{ if(e.key==='cc_ctrl') drawCtrl(); }); drawCtrl();","window.addEventListener('storage',e=>{ if(e.key==='cc_ctrl') drawCtrl(); }); drawCtrl();\n"+open('/tmp/cc/bv2.js').read())
rep("</head>",open('/tmp/cc/bv2.css').read()+"</head>")
# 마우스·터치 모드: 카메라 화면·손 인식 끄기
rep("  if(opts.cam==='show' && camOK && video.readyState>=2){","  if(bCtrl()!=='touch'&&opts.cam==='show' && camOK && video.readyState>=2){")
rep("  if(opts.cam==='small' && camOK && video.readyState>=2){","  if(bCtrl()!=='touch'&&opts.cam==='small' && camOK && video.readyState>=2){")
rep("  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }","  if(bCtrl()==='touch'){ tips=[]; return; }\n  if(!camOK||!hands||video.readyState<2){ tips=[]; return; }")
open('/home/claude/chloe-class/word-balloon.html','w').write(s)
t=s.replace("import {","// import {",1) if False else s
print('BALLOON_OK')
