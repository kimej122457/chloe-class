import re
s=open('/home/claude/word-balloon-game.html').read()
def rep(a,b,cnt=1):
    global s
    assert a in s,a[:80]; s=s.replace(a,b,cnt)
# --- title
rep("<title>단어 풍선 팡팡!</title>","<title>끌어다 맞춰요!</title>")
# --- setup card
a=s.index('<h1 class="logo">단어 풍선 <b>팡팡!</b></h1>'); b=s.index('</div>\n</div>',a)
s=s[:a]+'''<h1 class="logo">끌어다 <b>맞춰요!</b></h1>
    <p class="sub">✊ 주먹을 쥐면 카드를 집고, 🖐 손을 펴면 내려놓아요!</p>
    <label>게임</label>
    <div class="row" data-k="mode"><button class="opt on" data-v="word">🍳 영어 식당 (단어)</button><button class="opt" data-v="sent">🚂 단어 기차 (문장)</button></div>
    <label>조작</label>
    <div class="row" data-k="ctrl"><button class="opt on" data-v="cam">📷 카메라 손 인식</button><button class="opt" data-v="touch">👆 터치·마우스 (폰·태블릿)</button></div>
    <label>인원</label>
    <div class="row" data-k="players"><button class="opt on" data-v="1">1명</button><button class="opt" data-v="2">2명 대결 (왼쪽 vs 오른쪽)</button></div>
    <label>이름 (순위에 올라가요)</label>
    <div class="row names" style="justify-content:flex-start;margin-top:0"><input class="name" id="pn0" maxlength="12" placeholder="이름"><input class="name" id="pn1" maxlength="12" placeholder="2P 이름" style="display:none"></div>
    <label for="words" id="wordsLabel">단어 목록 (한 줄에 하나씩: 영어 - 뜻)</label>
    <textarea id="words"></textarea>
    <p class="note" id="wordsNote">예시가 들어 있어요. 수업 내용으로 바꿔 붙여 넣으세요. 마지막 목록은 이 컴퓨터에 저장돼요.</p>
    <div id="dirBox"><label>주문 방식</label>
    <div class="row" data-k="dir"><button class="opt on" data-v="ko">뜻으로 주문 → 영어 카드</button><button class="opt" data-v="en">영어로 주문 → 뜻 카드</button></div></div>
    <label>시간</label>
    <div class="row" data-k="time"><button class="opt" data-v="60">60초</button><button class="opt on" data-v="90">90초</button><button class="opt" data-v="120">120초</button></div>
    <label>카메라 화면 (내 모습)</label>
    <div class="row" data-k="cam"><button class="opt" data-v="show">배경에 흐리게</button><button class="opt on" data-v="small">구석에 작게</button><button class="opt" data-v="off">안 보이기</button></div>
    <button class="opt" id="rankBtn" style="margin-top:18px">🏆 순위 보기</button>
    <button class="go" id="startBtn">START!</button>
    <p class="msg" id="msg"></p>
    <p class="note" style="text-align:center">카메라가 안 되면 마우스로 카드를 끌어다 놓을 수도 있어요.</p>
  '''+s[b:]
# --- rank tabs
rep('<button class="opt" data-v="45">45초</button><button class="opt on" data-v="60">60초</button><button class="opt" data-v="90">90초</button></div>\n    <div class="board" id="rkBoard">',
    '<button class="opt" data-v="60">60초</button><button class="opt on" data-v="90">90초</button><button class="opt" data-v="120">120초</button></div>\n    <div class="board" id="rkBoard">')
rep("let rkTime=60,","let rkTime=90,")
# --- samples / opts
a=s.index("const SAMPLE = `"); b=s.index("function parseWords(t){")
s=s[:a]+'''const SAMPLE = `apple - 사과
bread - 빵
milk - 우유
cheese - 치즈
carrot - 당근
noodle - 국수
juice - 주스
egg - 달걀
rice - 밥
soup - 수프`;
const SAMPLE_S = `I go to school every day. = 나는 매일 학교에 간다.
She is reading a book now. = 그녀는 지금 책을 읽고 있다.
We played soccer after school. = 우리는 방과 후에 축구를 했다.
My brother can swim very well. = 내 남동생은 수영을 아주 잘한다.
Do you like spicy food? = 너는 매운 음식을 좋아하니?
The cat is under the table. = 고양이가 탁자 아래에 있다.
I will visit my grandma tomorrow. = 나는 내일 할머니 댁에 갈 것이다.
He was tired after the game. = 그는 경기 후에 피곤했다.`;
const opts = {players:1, dir:'ko', time:90, speed:1, theme:'home', cam:'small', fog:'off', press:'palm', mode:'word', ctrl:(matchMedia('(pointer: coarse)').matches?'touch':'cam')};
document.querySelectorAll('.row[data-k="ctrl"] .opt').forEach(b=>b.classList.toggle('on',b.dataset.v===opts.ctrl));
const SKEY=()=>opts.mode==='word'?'dragWords':'dragSents';
function loadList(){ let v=null; try{ v=localStorage.getItem(SKEY()); }catch(e){} $('words').value=v||(opts.mode==='word'?SAMPLE:SAMPLE_S);
  $('wordsLabel').textContent=opts.mode==='word'?'단어 목록 (한 줄에 하나씩: 영어 - 뜻)':'문장 목록 (한 줄에 하나씩: 영어 문장 = 한국어 뜻)';
  $('dirBox').style.display=opts.mode==='word'?'':'none'; }
loadList();
document.querySelectorAll('.row[data-k]').forEach(row=>row.addEventListener('click', e=>{
  const b=e.target.closest('.opt'); if(!b) return;
  const k=row.dataset.k; if(k==='mode'&&b.dataset.v!==opts.mode){ try{ localStorage.setItem(SKEY(),$('words').value); }catch(e){} }
  row.querySelectorAll('.opt').forEach(x=>x.classList.remove('on')); b.classList.add('on');
  opts[k] = (k==='dir'||k==='cam'||k==='mode'||k==='ctrl') ? b.dataset.v : Number(b.dataset.v); sfx.click();
  if(k==='mode') loadList();
}));
'''+s[b:]
# --- game section
a=s.index("// ---------- 게임 ----------"); b=s.index("let lastCount=-1;")
import json
assets=json.load(open('/home/claude/drag/img/assets.json'))
s=s[:a]+'const ASSETS='+json.dumps(assets)+';\n'+open('/home/claude/drag/game.js').read()+"\n"+s[b:]
rep("const GAME='balloon';\n","")
# --- loop / start
rep("fog.at=now+opts.time*1000*0.45; ","")
rep("  theme = opts.theme==='random' ? pick(Object.keys(THEMES)) : opts.theme; makeWorld();\n  players=[]; parts=[]; texts=[]; trail=[]; fog.active=false; fog.triggered=false;\n  for(let i=0;i<opts.players;i++){ const p=makePlayer(i,opts.players); newTarget(p); players.push(p); }",
    "  theme = opts.mode==='word'?'home':'village'; makeWorld();\n  players=[]; parts=[]; texts=[]; trail=[]; hgs=[]; mouseGrab=null; fog.active=false; fog.triggered=false;\n  for(let i=0;i<opts.players;i++){ const p=makePlayer(i,opts.players); players.push(p); if(opts.mode==='word') wordStart(p); else sentStart(p); }")
rep("""  words=parseWords($('words').value);
  if(words.length<4){ $('msg').textContent='단어를 4개 이상 넣어 주세요. (형식: borrow - 빌리다)'; return; }""",
"""  if(opts.mode==='word'){ words=parseWords($('words').value); if(words.length<3){ $('msg').textContent='단어를 3개 이상 넣어 주세요. (형식: apple - 사과)'; return; } }
  else { sents=parseSents($('words').value); if(!sents.length){ $('msg').textContent='두 단어 이상인 문장을 1개 이상 넣어 주세요. (형식: I like apples. = 나는 사과를 좋아한다.)'; return; } }""")
rep("  try{ localStorage.setItem('balloonWords',$('words').value); }catch(e){}","  try{ localStorage.setItem(SKEY(),$('words').value); }catch(e){}")
# --- ranking key per mode
rep("const RK='rank_'+GAME;","const RKf=()=>'rank_drag_'+opts.mode;")
a=s.index("// ---------- 순위 ----------"); seg=s[a:]
seg=re.sub(r'\bRK\b','RKf()',seg); s=s[:a]+seg
# --- sounds
rep("  bad(){","  pick(){ try{ const t=ac.currentTime; tone(79,t,0.06,'triangle',0.1); tone(86,t+0.05,0.08,'triangle',0.1); }catch(e){} },\n  clank(){ try{ const t=ac.currentTime; tone(55,t,0.08,'square',0.12); tone(67,t+0.06,0.1,'square',0.1); }catch(e){} },\n  choo(){ try{ const t=ac.currentTime; for(let i=0;i<4;i++){ const n=ac.sampleRate*0.15, buf=ac.createBuffer(1,n,ac.sampleRate), d=buf.getChannelData(0); for(let j=0;j<n;j++) d[j]=(Math.random()*2-1)*(1-j/n); const src=ac.createBufferSource(), f=ac.createBiquadFilter(), g=ac.createGain(); src.buffer=buf; f.type='bandpass'; f.frequency.value=900; g.gain.value=0.4; src.connect(f).connect(g).connect(master); src.start(t+i*0.18); } tone(84,t+0.75,0.5,'square',0.08); tone(88,t+0.75,0.5,'square',0.06); }catch(e){} },\n  bad(){")
open('/home/claude/drag-game.html','w').write(s)

# ---- 추가 손질 (2차)
s=open('/home/claude/drag-game.html').read()
def rep2(a,b):
    global s; assert a in s,a[:80]; s=s.replace(a,b,1)
# 터치: 화면 스크롤·확대 막기
rep2("canvas{position:fixed;inset:0;width:100vw;height:100vh;display:block}","canvas{position:fixed;inset:0;width:100vw;height:100vh;display:block;touch-action:none}\nhtml,body{overscroll-behavior:none}")
# 시작 화면 구름 제거 + 배경을 게임 그림으로
s=s.replace('  <div class="cloud" style="top:8%;animation-delay:-4s"></div>\n  <div class="cloud" style="top:30%;animation-delay:-18s;animation-duration:40s"></div>\n','')
s=s.replace('  <div class="cloud" style="top:10%;animation-delay:-10s"></div>\n','')
rep2("  $('dirBox').style.display=opts.mode==='word'?'':'none'; }","  $('dirBox').style.display=opts.mode==='word'?'':'none';\n  try{ for(const id of ['setup','end','rankScreen']) $(id).style.background=`linear-gradient(#ffe6f266,#e6f2ff66),url(${opts.mode==='word'?ASSETS.bgR:ASSETS.bgT}) center/cover`; }catch(e){} }")
# loadList()가 ASSETS 정의 전에 실행되므로, 게임 코드 뒤에서 한 번 더 호출
rep2("let lastCount=-1;","loadList();\nlet lastCount=-1;")
# 터치 모드: 카메라 건너뛰기
rep2("  $('msg').textContent='카메라와 손 인식을 준비하고 있어요… (처음엔 몇 초 걸려요)'; $('startBtn').disabled=true;",
     "  if(opts.ctrl==='touch'){ $('msg').textContent=''; await document.fonts.ready; resize(); startGame(); return; }\n  $('msg').textContent='카메라와 손 인식을 준비하고 있어요… (처음엔 몇 초 걸려요)'; $('startBtn').disabled=true;")
# 포인터 캡처(손가락이 카드 밖으로 나가도 계속 끌기)
rep2("cv.addEventListener('pointerdown',e=>{ if(phase!=='play') return; const g=cardAt(e.clientX,e.clientY); if(g){","cv.addEventListener('pointerdown',e=>{ if(phase!=='play') return; const g=cardAt(e.clientX,e.clientY); if(g){ try{ cv.setPointerCapture(e.pointerId); }catch(_){}")
rep2("addEventListener('pointerup',()=>{","addEventListener('pointercancel',()=>{ if(mouseGrab){ mouseGrab.c.held=false; mouseGrab=null; } });\naddEventListener('pointerup',()=>{")
open('/home/claude/drag-game.html','w').write(s)
