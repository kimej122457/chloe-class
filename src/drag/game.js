// ---------- 게임 ----------
const COLORS=['#ff5470','#ffb703','#3a9bff','#22c983','#a46bff','#ff7a2f','#ff6fb5'];
let words=[], sents=[], players=[], parts=[], texts=[], phase='menu', endAt=0, countAt=0, lastT=0, shake=0, trail=[];
const PRAISE=['GOOD!','GREAT!','AWESOME!','FANTASTIC!','SUPER!!'];
const CR=()=>Math.round(30*U)+8;
const KINDS=[0,1,2,3]; // 곰·토끼·강아지·고양이 (그림 손님)
const IM={}; for(const k in ASSETS){ IM[k]=new Image(); IM[k].src=ASSETS[k]; }
const ok=k=>IM[k]&&IM[k].complete&&IM[k].naturalWidth>0;
// 배경 그림(1672x941)을 각자 칸에 꽉 차게 → 그림 속 좌표(ix,iy)를 화면 좌표로
function bgMap(p){ const im=IM[curBg()], iw=1672, ih=941, pw=p.x1-p.x0, s=Math.max(pw/iw,H/ih); return {s,dx:p.x0+(pw-iw*s)/2,dy:(H-ih*s)/2,im}; }
// 위쪽 간판(문제판) 크기
function boardBox(p){ const pw=p.x1-p.x0, key=opts.mode==='word'?'uiR0':'uiT0', asp=opts.mode==='word'?1294/697:1218/681;
  const cx=p.x0+pw/2;
  if(pw<600){ const hh=hudH(), bw=pw*0.94, bh=Math.min(bw/asp*1.15,H*0.16); return {key,x:cx-bw/2,y:hh+12,w:bw,h:bh,cx}; } // 폰 세로: 시계·점수 아래로
  if(opts.mode==='word'&&opts.players===1){ const bw=Math.min(pw*0.3,420*U+60), bh=bw/asp; const x=p.x0+pw*0.03; return {key,x,y:hudH()+14,w:bw,h:bh,cx:x+bw/2,side:true}; }
  if(opts.players===2){ const tw=timerW(), kw=tickW(), L=p.i===0?p.x0+kw+18:W/2+tw/2+8, R=p.i===0?W/2-tw/2-8:p.x1-kw-18, bw=Math.max(80,R-L), bh=Math.min(bw/asp,H*0.2);
    return {key,x:L,y:8,w:bw,h:bh,cx:L+bw/2}; }
  const bh=Math.round(Math.min(H*0.2,190*U+20)), bw=Math.min(pw*0.58,bh*asp*1.6);
  return {key,x:cx-bw/2,y:8,w:bw,h:bh,cx}; }
function tickW(){ return Math.round(hudH()*(opts.mode==='word'?1.15:1.0))*(opts.mode==='word'?378/503:358/388); }
function timerW(){ return Math.round(hudH()*(opts.players===2?0.95:1.25))*(opts.mode==='word'?473/531:485/566); }
function hudH(){ const pw=W/opts.players; return pw<600?Math.round(Math.min(pw*0.26,H*0.11)):Math.round(Math.min(H*0.27,250*U+24)); }
let uid=0;
let missed=[]; // 이번 게임에서 틀린 단어·문장 (영어 기준)
function addMissed(en){ if(en&&!missed.includes(en)) missed.push(en); }
// 손님 목록 — 새 손님 그림이 오면 여기에 {k:'pet4',name:'판다'}처럼 추가
const ROSTER=[{k:'pet0',name:'곰'},{k:'pet1',name:'토끼'},{k:'pet2',name:'강아지'},{k:'pet3',name:'고양이'},{k:'pet4',name:'판다'},{k:'pet5',name:'펭귄'},{k:'pet6',name:'여우'},{k:'pet7',name:'햄스터'},{k:'pet8',name:'오리'},{k:'pet9',name:'코알라'},{k:'pet10',name:'개구리'},{k:'pet11',name:'유니콘'},{k:'pet12',name:'아기 돼지'},{k:'pet13',name:'양'},{k:'pet14',name:'다람쥐'}];
const UNLOCK=[0,0,8,20,35,55,80,110,145,185,230,280,340,400,470,550,640]; // 누적 대접 수
const SHOP=[{need:0,name:'작은 동네 식당',bg:'bgR'},{need:400,name:'꽃 카페',bg:'bgR2'},{need:1000,name:'바닷가 식당',bg:'bgR3'},{need:2000,name:'숲속 오두막 식당',bg:'bgR4'},{need:3500,name:'과자 집 카페',bg:'bgR5'}];
const ROUTE=[{need:0,name:'시골역',bg:'bgT'},{need:10,name:'벚꽃 마을역',bg:'bgT2'},{need:25,name:'바닷가역',bg:'bgT3'},{need:50,name:'눈나라역',bg:'bgT4'},{need:90,name:'우주역',bg:'bgT5'}];
let prog=loadProg();
function loadProg(){ let o=null; try{ o=JSON.parse(localStorage.getItem('drag_prog_v1'+CK())||'null'); }catch(e){} return Object.assign({served:0,sents:0,ptsW:0,dex:[0,1]},o||{}); }
function saveProg(){ try{ localStorage.setItem('drag_prog_v1'+CK(),JSON.stringify(prog)); }catch(e){} }
const lvOf=(arr,v)=>{ let i=0; arr.forEach((a,k)=>{ if(v>=a.need) i=k; }); return i; };
const shopLv=()=>lvOf(SHOP,prog.ptsW), routeLv=()=>lvOf(ROUTE,prog.sents);
let gameBg=null; const lastBg={};
function pickBg(){ const list=(opts.mode==='word'?SHOP:ROUTE).map(x=>x.bg).filter(k=>ok(k)); if(!list.length){ gameBg=null; return; } let b=pick(list); if(list.length>1) while(b===lastBg[opts.mode]) b=pick(list); gameBg=b; lastBg[opts.mode]=b; }
function curBg(){ if(window.__BG) return window.__BG; if(gameBg&&ok(gameBg)&&(gameBg[2]===(opts.mode==='word'?'R':'T'))) return gameBg; if(opts.mode==='word'){ for(let i=shopLv();i>=0;i--) if(ok(SHOP[i].bg)) return SHOP[i].bg; return 'bgR'; }
  for(let i=routeLv();i>=0;i--) if(ok(ROUTE[i].bg)) return ROUTE[i].bg; return 'bgT'; }
const dexAvail=()=>prog.dex.filter(i=>ROSTER[i]&&ok(ROSTER[i].k));
// 보너스 배수: 황금 손님 ×2, 피버 ×2
const mult=p=>1; // 점수는 단순하게: 맞히면 10점 (보너스·감점 없음)
// 🔊 발음 듣기
function say(t){ if(opts.voice!=='on'||!('speechSynthesis' in window)) return; try{ speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t); u.lang='en-US'; u.rate=0.9; const v=speechSynthesis.getVoices().find(v=>/^en(-|_)US/i.test(v.lang)); if(v) u.voice=v; speechSynthesis.speak(u); }catch(e){} }
function banner(txt,col){ texts.push({x:W/2,y:H*0.45,t:2,txt,col:col||'#ffd23f',size:Math.min(110,W/11),big:true}); }
function fit(txt,maxW,base,font){ let s=base; do{ ctx.font=`${s}px ${font}`; if(ctx.measureText(txt).width<=maxW) break; s-=2; }while(s>14); return s; }
function fontOf(t){ return /[가-힣]/.test(t)?'Jua':"'Lilita One', Jua"; }
function measure(t,fz){ ctx.font=`${fz}px ${fontOf(t)}`; return ctx.measureText(t).width; }
function drawStar(x,y,r,rot,col){ ctx.save(); ctx.translate(x,y); ctx.rotate(rot); ctx.beginPath();
  for(let i=0;i<10;i++){ const rr=i%2?r*0.45:r, a=i*Math.PI/5-Math.PI/2; ctx.lineTo(Math.cos(a)*rr,Math.sin(a)*rr); }
  ctx.closePath(); ctx.fillStyle=col; ctx.fill(); ctx.strokeStyle=INK; ctx.lineWidth=LW; ctx.stroke(); ctx.restore(); }
function burst(x,y,col,ok){
  for(let k=0;k<(ok?14:8);k++){ const an=Math.random()*6.28, sp=200+Math.random()*380; parts.push({x,y,vx:Math.cos(an)*sp,vy:Math.sin(an)*sp-150,life:0.9,kind:k%3===0&&ok?'coin':'star',col:ok?['#ffd23f','#fff',col][k%3]:'#9a93b0',rot:Math.random()*6,sz:ok?14:10}); }
  parts.push({x,y,vx:0,vy:0,life:0.35,kind:'ring',col:'#fff',sz:10});
}
function heart(x,y){ for(let k=0;k<6;k++) parts.push({x:x+rnd(-30,30)*U,y,vx:rnd(-60,60),vy:rnd(-380,-220),life:1.1,kind:'heart',col:'#ff5470',rot:0,sz:rnd(12,18)*U}); }
function makePlayer(i,n){ return {i,x0:W*i/n,x1:W*(i+1)/n,score:0,combo:0,best:0,right:0,cards:[],slots:[],target:null,sent:null,mood:'',moodT:0,jump:0,boardPop:0,kind:pick(KINDS),tx:0,tstate:'wait',mist:0}; }
const tileFont=()=>Math.round((opts.players===2?46:62)*U+6); // 문장 모드: 아래쪽 단어 카드
const cardFont=()=>Math.round((opts.mode==='word'?(opts.players===2?58:86):(opts.players===2?28:34))*U+6);

// ----- 카드 배치 (아래쪽 진열대에 겹치지 않게 격자로)
function layoutCards(p,fz0,wFixed,hFixed){
  const m=bgMap(p), list=p.cards.filter(c=>!c.locked&&!c.gone&&!c.wait), pw=p.x1-p.x0, gap=Math.round((opts.players===2&&opts.mode==='sent'?26:40)*U)+8, top=opts.mode==='word'?(()=>{ const pl=plate(p); return pl.y+pl.ry+Math.round((opts.players===2?24:44)*U); })():Math.max(m.dy+640*m.s+8, H*0.55), bottom=H-Math.round(22*U)-6;
  if(!list.length) return;
  const N=opts.mode==='sent'?(p.tileN||(p.tileN=Math.min(TILE_MAX(),p.cards.length))):list.length;
  let fz=fz0||(opts.mode==='sent'?tileFont():cardFont()), cw, ch, cols, rows;
  if(!wFixed){ const aw0=pw-(opts.players===1?Math.round(240*U):Math.round(110*U)), mw=f=>Math.max(...(opts.players===2&&opts.mode==='word'?players.flatMap(q=>q.cards):p.cards).filter(c=>!c.gone).map(c=>measure(c.text,f)))+f*1.2; let bestF=14,bestC=1;
    for(let k=(opts.mode==='word'?Math.min(N,4):1);k<=Math.min(N,opts.mode==='word'?4:99);k++){ const r=Math.ceil(N/k); let f=fz; while(f>14&&(k*mw(f)+(k-1)*gap>aw0||r*f*1.45+(r-1)*gap>bottom-top)) f-=2; if(f>bestF||k===Math.min(N,4)&&opts.mode==='word'){ bestF=Math.max(f,14); bestC=k; } }
    fz=bestF; ch=Math.round(fz*1.45); cw=mw(fz); cols=bestC; rows=Math.ceil(N/cols);
    if(opts.mode==='word'){ const room=(bottom-top-(rows-1)*gap)/rows; ch=Math.round(Math.min(room,Math.max(fz*1.45,cardFont()*1.45))); fz=Math.min(Math.round(ch/1.45),Math.round(fz*1.12)); while(fz>14&&cols*mw(fz)+(cols-1)*gap>aw0) fz-=2; cw=mw(fz); } }
  else for(;;){ ch=hFixed||Math.round(fz*(opts.mode==='word'?1.32:1.45)); cw=wFixed||Math.max(...p.cards.filter(c=>!c.gone).map(c=>measure(c.text,fz)))+fz*1.2;
    const aw=pw-(opts.players===1?Math.round(240*U):Math.round(110*U)); cols=Math.max(1,Math.min(list.length,Math.floor((aw-gap)/(cw+gap)),opts.mode==='word'?3:99)); rows=Math.ceil(list.length/cols);
    if((rows*ch+(rows-1)*gap<=bottom-top&&(opts.mode!=='word'||cols>=Math.min(3,list.length)||opts.players===2))||fz<=14) break; fz-=2; if(wFixed){ wFixed=null; hFixed=null; } }
  const off=Math.max(0,(bottom-top-(rows*ch+(rows-1)*gap))*(opts.mode==='sent'?0.4:0.12)); // 식당: 접시와 조금 띄움
  if(opts.mode==='sent'){ const used=new Set(list.map(c=>c.seat).filter(x=>x!=null&&x<N)); for(const c of list){ if(c.seat==null||c.seat>=N||[...list].filter(d=>d.seat===c.seat).length>1&&list.indexOf(c)!==list.findIndex(d=>d.seat===c.seat)){ let i=0; while(used.has(i)) i++; c.seat=i; used.add(i); } } }
  list.forEach((c,i0)=>{ const i=opts.mode==='sent'?c.seat:i0, tot=opts.mode==='sent'?N:list.length, r=Math.floor(i/cols), k=i%cols, nIn=Math.min(cols,tot-r*cols), rowW=nIn*cw+(nIn-1)*gap;
    c.hx=p.x0+(pw-rowW)/2+k*(cw+gap)+cw/2; c.hy=top+off+r*(ch+gap)+ch/2; c.w=cw; c.h=ch; c.fz=fz;
    if(c.x===undefined){ c.x=c.hx; c.y=c.hy+H*0.3; } });
}

// ----- 🍳 영어 식당 (단어)
const cardText=w=>opts.dir==='ko'?w.en:w.ko;
const hintText=w=>opts.dir==='ko'?w.ko:w.en;
function wordStart(p){ p.lvl=0; p.cust=[]; dealRound(p); }
// 손님 수: 2인은 1명, 도전 모드는 3명, 기본은 맞힌 개수에 따라 1 → 2 → 3명
function custN(p){ if(opts.players===2||opts.diff!=='hard') return 1; return 1+Math.floor(Math.random()*3); } // 기본: 늘 1명 · 도전: 1~3명 랜덤
function dealRound(p){
  let n=Math.min(custN(p),words.length-1||1); if(p.queue) n=Math.min(n,p.queue.length);
  const prevT=(p.cust||[]).map(c=>c.target);
  let targets;
  if(p.queue) targets=p.queue.slice(0,n);
  else { targets=[]; while(targets.length<n){ if(!p.bag||!p.bag.length){ p.bag=[...words].sort(()=>Math.random()-0.5); if(p.bag.length>1&&prevT.includes(p.bag[0])) p.bag.push(p.bag.shift()); }
      const w=p.bag.shift(); if(!targets.includes(w)) targets.push(w); if(targets.length>=words.length) break; } }
  const cn=Math.min(words.length,Math.max(n,n===1?(opts.players===2?2:3):4));
  const others=words.filter(w=>!targets.includes(w)).sort(()=>Math.random()-0.5).slice(0,cn-n);
  p.cards=[...targets,...others].sort(()=>Math.random()-0.5).map(w=>({id:uid++,wd:w,text:cardText(w),col:pick(COLORS),pin:0}));
  layoutCards(p); for(const c of p.cards){ c.x=c.hx; c.y=c.hy; }
  if(false) texts.push({x:(p.x0+p.x1)/2,y:H*0.72,t:1.8,txt:`손님이 ${n}명! 👥`,col:'#7CFC9A',size:Math.min(64*U+10,(p.x1-p.x0)/12),big:true});
  p.lvl=n;
  const av=dexAvail().map(i=>ROSTER[i].k), used=[]; let goldUsed=false;
  p.cust=targets.map((t,k)=>{ const c={target:t,served:false,enter:1,jump:0,mood:'',moodT:0,boardPop:1,fade:0,gold:false};
    if(k===0&&newbie!=null&&ROSTER[newbie]&&ok(ROSTER[newbie].k)){ c.pk=ROSTER[newbie].k; texts.push({x:(p.x0+p.x1)/2,y:H*0.72,t:2,txt:`NEW 손님! ${ROSTER[newbie].name}`,col:'#7CFC9A',size:Math.min(64*U+10,(p.x1-p.x0)/12),big:true}); newbie=null; }
    else if(!goldUsed&&Math.random()<0.1){ goldUsed=true; c.gold=true; c.pk=ok('gold')?'gold':pick(av); sfx.gold(); }
    else { const fr=av.filter(x=>!used.includes(x)&&x!==p.lastPk); c.pk=pick(fr.length?fr:av); }
    used.push(c.pk); return c; });
  p.lastPk=p.cust[0].pk; p.target=targets[0]; p.missCur=0; p.qT=performance.now(); p.boardPop=1;
}
// 손님 자리(k번째)로 잠깐 바꿔서 그리기·판정
function withSeat(p,k,fn){ const c=p.cust[k], keep={pk:p.pk,gold:p.gold,jump:p.jump,enter:p.enter,mood:p.mood,boardPop:p.boardPop,seatI:p.seatI,seatN:p.seatN};
  Object.assign(p,{pk:c.pk,gold:c.gold,jump:c.jump,enter:c.enter,mood:c.mood,boardPop:c.boardPop,seatI:k,seatN:p.cust.length});
  try{ return fn(c); } finally { Object.assign(p,keep); } }
function makeQueue(list){ return opts.order==='seq'?[...list]:opts.order==='once'?[...list].sort(()=>Math.random()-0.5):null; }
function dealQueue(p){ dealRound(p); }
function playerDone(p){ p.done=true; p.target=null; p.cust=[]; for(const c of p.cards) c.gone=true;
  texts.push({x:(p.x0+p.x1)/2,y:H*0.45,t:2.5,txt:'다 했어요! 🎉',col:'#7CFC9A',size:Math.min(110,(p.x1-p.x0)/6),big:true}); sfx.fanfare&&sfx.fanfare();
  if(players.every(q=>q.done)) setTimeout(()=>{ if(phase==='play') endAt=0; },1600); }
function nextOrder(p,forced){ p.missCur=0; p.qT=performance.now();
  if(forced) p.target=forced; else { const live=p.cards.filter(c=>!c.gone);
  let c=pick(live); if(live.length>1) while(p.target&&c.wd===p.target) c=pick(live);
  p.target=c.wd; } p.boardPop=1; p.enter=1;
  const av=dexAvail(); p.gold=false;
  if(newbie!=null&&ROSTER[newbie]&&ok(ROSTER[newbie].k)){ p.pk=ROSTER[newbie].k; texts.push({x:(p.x0+p.x1)/2,y:H*0.72,t:2,txt:`NEW 손님! ${ROSTER[newbie].name}`,col:'#7CFC9A',size:Math.min(64*U+10,(p.x1-p.x0)/12),big:true}); newbie=null; }
  else if(Math.random()<0.12){ p.gold=true; p.pk=ok('gold')?'gold':pick(av.map(i=>ROSTER[i].k)); sfx.gold(); }
  else { const ks=av.map(i=>ROSTER[i].k); let k=pick(ks); if(ks.length>1) while(k===p.pk) k=pick(ks); p.pk=k; }
}
function replaceCard(p,old){
  const have=new Set(p.cards.filter(c=>!c.gone).map(c=>c.wd));
  let pool=words.filter(w=>!have.has(w)); if(!pool.length) pool=words.filter(w=>w!==old.wd);
  const w=pick(pool); const i=p.cards.indexOf(old);
  p.cards[i]={id:uid++,wd:w,text:cardText(w),col:pick(COLORS),pin:0};
  layoutCards(p); p.cards[i].x=p.cards[i].hx; p.cards[i].y=p.cards[i].hy;
}
// 식당 데스크: 손님은 카운터 뒤에 서 있고, 카운터 위 큰 접시에 음식을 올려 줌
const deskTop=p=>{ const m=bgMap(p); return m.dy+582*m.s+(opts.mode==='word'?Math.round(H*0.02):0); }; // 식당: 접시는 식탁 위에 // 식당: 손님·접시를 조금 위로
const plate=p=>{ const pw=p.x1-p.x0, top=deskTop(p), st=seatOf(p), rx=Math.min(pw*0.17,165*U+10)*st.sc, ry=rx*0.3; return {x:p.x0+pw*st.fr, y:top+ry*0.25, r:rx, rx, ry}; };

// ----- 🚂 단어 기차 (문장)
function parseSents(t){
  return t.split('\n').map(l=>l.trim()).filter(Boolean).map(l=>{
    const m=l.match(/^(.+?)\s*(?:\t|=|\/|\|)\s*(.+)$/); const en=(m?m[1]:l).trim(), ko=m?m[2].trim():'';
    const punct=(en.match(/[.!?]+$/)||[''])[0]; const ws=en.replace(/[.!?]+$/,'').split(/\s+/).filter(Boolean);
    return ws.length>=2?{en,ko,ws,punct}:null; }).filter(Boolean);
}
function sentStart(p){
  let s;
  if(p.queue){ s=p.queue[0]; } else { if(!p.bag||!p.bag.length){ p.bag=[...sents].sort(()=>Math.random()-0.5); if(p.bag.length>1&&p.sent&&p.bag[0].en===p.sent.en) p.bag.push(p.bag.shift()); } s=p.bag.shift(); }
  p.sent=s; p.tileN=0; p.mist=0; p.boardPop=1; p.slots=[]; p.showMsg=null; p.missCur=0; p.qT=performance.now()+1500;
  sentLayout(p);
  const n=s.ws.length;
  let order; do{ order=s.ws.map((w,i)=>i).sort(()=>Math.random()-0.5); }while(n>2&&order.every((v,i)=>v===i));
  p.cards=order.map(i=>({id:uid++,text:s.ws[i],col:pick(COLORS),wait:true}));
  refillTiles(p); layoutCards(p); p.tx=-(p.x1-p.x0)-W*0.1; p.tstate='in';
}
function sentLayout(p){
  const s=p.sent, old=p.slots||[];
  const n=s.ws.length, pw=p.x1-p.x0, gap=Math.round(4*U)+2, minF=Math.round(16*U+4), m=bgMap(p), base=m.dy+508*m.s;
  // 칸 크기는 기차 그림 비율(창문에 글자) 그대로. 한 줄에 안 들어가면 두 줄(위 줄은 선로를 하나 더 그림)
  let fz=cardFont(), sw, ch, locoW, locoH, rowsN=1, split=n, w1, w2;
  const widths=()=>{ sw=Math.max(Math.max(...s.ws.map(w=>measure(w,fz)))/0.7+8, fz*4.2); ch=sw/1.82; locoH=ch*1.3; locoW=locoH*1.367;
    const tail=gap+locoW+(s.punct?fz*0.8:0); w1=split*sw+(split-1)*gap+(rowsN===1?tail:0); w2=rowsN===2?(n-split)*sw+(n-split-1)*gap+tail:0; return Math.max(w1,w2); };
  for(;;){ if(widths()<=pw*0.96) break; if(fz<=minF&&rowsN===1&&n>=4){ rowsN=2; split=Math.ceil(n/2); fz=cardFont(); continue; } if(fz<=14) break; fz-=2; }
  const b1=rowsN===1?base:base-ch*1.35, b2=base;
  p.rails=rowsN===2?[b1]:[];
  const x1=p.x0+(pw-w1)/2, x2=p.x0+(pw-w2)/2;
  p.slots=s.ws.map((w,i)=>{ const r2=rowsN===2&&i>=split, k=r2?i-split:i; const f=old[i]?old[i].fill:null; if(f){ f.w=sw; f.h=ch; f.fz=fz; } return {w,x:(r2?x2:x1)+k*(sw+gap)+sw/2,y:(r2?b2:b1)-ch/2,w2:sw,h:ch,fill:f}; });
  const last=p.slots[n-1];
  p.loco={x:last.x+sw/2+gap+(s.punct?fz*0.8:0)+locoW/2,y:last.y+ch/2-locoH/2,w:locoW,h:locoH,fz};
  p.sw=sw; p.ch=ch; p.tfz=fz;
}
function relayout(){ if(!players||!players.length) return; for(const p of players){ p.x0=W*p.i/opts.players; p.x1=W*(p.i+1)/opts.players;
  if(opts.mode==='word') layoutCards(p); else if(p.sent){ sentLayout(p); layoutCards(p); } } }

// ----- 손으로 집기 / 놓기
let hgs=[], mouseGrab=null, newbie=null, paused=false;
function regionOf(x){ return players.find(p=>x>=p.x0&&x<=p.x1); }
function cardAt(x,y){
  const p=regionOf(x); if(!p) return null; let best=null, bd=1e9;
  for(const c of p.cards){ if(c.gone||c.locked||c.held||c.wait) continue;
    if(Math.abs(c.x-x)<c.w/2+CR()*0.5&&Math.abs(c.y-y)<c.h/2+CR()*0.5){ const d=Math.hypot(c.x-x,c.y-y); if(d<bd){ bd=d; best=c; } } }
  return best?{p,c:best}:null;
}
function grab(g){ g.c.held=true; g.c.shk=0; sfx.pick(); return g; }
function drop(g){
  const {p,c}=g; c.held=false; if(phase!=='play') return;
  if(opts.mode==='word'){
    if(c.y>c.hy-c.h*0.5||!p.cust||!p.cust.length) return; // 위로 들어 올렸을 때만
    let hit=-1, hd=1e9;
    if(c.y>dropLine(p)) return; // 화면 위쪽(접시 근처~그 위)으로 올렸을 때만
    p.cust.forEach((cu,k)=>{ if(cu.served) return; withSeat(p,k,()=>{ const pl=plate(p), d=Math.abs(c.x-pl.x); if(d<hd){ hd=d; hit=k; } }); });
    if(hit<0) return; // 접시나 손님에게 가져갔을 때만
    const cu=p.cust[hit], pl=withSeat(p,hit,()=>plate(p));
    if(c.wd===cu.target){ c.gone=true; cu.served=true; cu.jump=1; cu.mood='happy'; cu.moodT=1; burst(pl.x,pl.y,'#ffd23f',true); cu.coinT=0; sfx.gold&&sfx.gold();
      p.combo++; p.best=Math.max(p.best,p.combo); p.right++; const pts=10; p.score+=pts; sfx.good(p.combo);
      say(c.wd.en); prog.served++; prog.ptsW+=pts; checkUnlock(); checkLevel();
      texts.push({x:pl.x,y:pl.y-pl.ry*3,t:1,txt:`+${pts}`,col:'#ffd23f',size:60*U});
      if(p.combo>=2) texts.push({x:(p.x0+p.x1)/2,y:H*0.72,t:1.1,txt:PRAISE[Math.min(p.combo-2,4)],col:'#fff',size:Math.min(70*U+10,(p.x1-p.x0)/9),big:true});
      if(p.queue) p.queue=p.queue.filter(w=>w!==c.wd);
      p.missCur=0; p.qT=performance.now(); const nx=p.cust.find(x=>!x.served); p.target=nx?nx.target:null;
      if(!nx){ if(p.queue&&!p.queue.length) setTimeout(()=>{ if(phase==='play') playerDone(p); },500); else setTimeout(()=>{ if(phase==='play'&&!p.done) dealRound(p); },650); } }
    else { const keepT=p.target; p.target=cu.target; wrong(p,c,0); p.target=keepT; cu.mood='dizzy'; cu.moodT=1.1; }
  } else {
    // 선로 쪽(승강장보다 위)으로 가져오기만 하면, 다음 빈칸에 알아서 연결
    const best=p.slots.find(s=>!s.fill); if(!best||p.tstate==='out'||p.tstate==='show') return;
    const zoneBottom=Math.max(Math.max(...p.slots.map(s=>s.y+s.h*0.5))+p.ch*0.5,H*0.55);
    if(c.y>zoneBottom||c.y>c.hy-c.h*0.6) return;
    if(best.w===c.text){ best.fill=c; c.locked=true; c.held=false; c.w=best.w2; c.h=best.h; c.fz=p.tfz; p.missCur=0; p.qT=performance.now(); refillTiles(p); sfx.clank(); burst(best.x+p.tx,best.y,c.col,true);
      layoutCards(p);
      if(p.slots.every(s=>s.fill)){ p.right++; if(p.mist===0){ p.combo++; p.best=Math.max(p.best,p.combo); } else p.combo=0;
        const pts=10; p.score+=pts; sfx.choo(); say(p.sent.en);
        prog.sents++; checkLevel();
        if(p.queue) p.queue.shift(); p.tstate=opts.show==='off'?'out':'show'; p.showT=3.2; p.mood='happy'; p.moodT=1.5; p.jump=1;
        { const m=p.mist===0?`PERFECT! +${pts}`:`+${pts}`; if(p.tstate==='show') p.showMsg=m; else texts.push({x:(p.x0+p.x1)/2,y:H*0.6,t:1.3,txt:m,col:'#ffd23f',size:Math.min(90,(p.x1-p.x0)/7),big:true}); } } }
    else { p.mist++; wrong(p,c,0); }
  }
}
function titlesFor(p,isTop){ const t=[], per=opts.time?p.right/(opts.time/60):0;
  if(isTop) t.push(opts.mode==='word'?'🍳 오늘의 수석 셰프':'🚂 오늘의 기관사');
  if(p.best>=5) t.push('👑 콤보 왕');
  if(!(p.wrong>0)&&p.right>=(opts.mode==='word'?5:2)) t.push('🎯 명사수');
  if(per>=(opts.mode==='word'?12:3)) t.push('⚡ 번개손');
  return t; }
function checkUnlock(){ const nxt=prog.dex.length; if(nxt<ROSTER.length&&prog.served>=(UNLOCK[nxt]??1e9)){ prog.dex.push(nxt); newbie=nxt; saveProg(); } }
let lvW=-1, lvT=-1;
function checkLevel(){ const a=shopLv(), b=routeLv();
  lvW=a; lvT=b; saveProg(); }
function wrong(p,c,pen){ p.wrong=(p.wrong||0)+1; p.missCur=(p.missCur||0)+1; addMissed(opts.mode==='word'?(p.target&&p.target.en):(p.sent&&p.sent.en)); p.combo=opts.mode==='word'?0:p.combo; p.score=Math.max(0,p.score-pen); sfx.bad(); shake=0.25; c.shk=0.5; p.mood='dizzy'; p.moodT=1.1;
  texts.push({x:c.x,y:c.y-c.h,t:0.9,txt:`-${pen}`,col:'#ff5470',size:50*U}); }
cv.addEventListener('pointerdown',e=>{ if(phase!=='play') return; const g=cardAt(e.clientX,e.clientY); if(g){ mouseGrab=grab(g); mouseGrab.mx=e.clientX; mouseGrab.my=e.clientY; } });
cv.addEventListener('pointermove',e=>{ if(mouseGrab){ mouseGrab.mx=e.clientX; mouseGrab.my=e.clientY; } });
addEventListener('pointerup',()=>{ if(mouseGrab){ drop(mouseGrab); mouseGrab=null; } });
function handInput(now){
  const tn=performance.now();
  if(detFresh){ detFresh=false;
    const prev=hgs.map(h=>({...h,used:false})), out=[];
    let tl=tips.filter(t=>t.main);
    if(tl.length>opts.players*2) tl=tl.slice(0,opts.players*2);
    for(const t of tl){
      let pv=null, bd=1e9; for(const h of prev){ if(h.used) continue; const d=Math.hypot(h.x-t.x,h.y-t.y); if(d<bd){ bd=d; pv=h; } }
      if(pv&&bd>W*0.35) pv=null; if(pv) pv.used=true;
      out.push({x:t.x,y:t.y,t:tn,state:t.state,g:pv?pv.g:null,seen:tn}); }
    for(const h of prev) if(!h.used){ if(h.g&&tn-h.seen<600) out.push(h); else if(h.g){ h.g.c.held=false; } }
    hgs=out;
    for(const h of hgs){ if(h.seen!==tn) continue;
      const pv=prev.find(q=>Math.hypot(q.x-h.x,q.y-h.y)<W*0.2&&q.dwC); 
      if(opts.dwell!=='off'&&h.state==='open'&&!h.g&&phase==='play'&&!paused){ const g=cardAt(h.x,h.y);
        if(g&&pv&&pv.dwC===g.c){ h.dwC=g.c; h.dwS=pv.dwS; if(tn-h.dwS>=DWELL){ h.dwC=null; pickCard(g); } }
        else if(g&&dwellCool<tn){ h.dwC=g.c; h.dwS=tn; } else { h.dwC=null; } }
      else h.dwC=null;
      if(h.state==='fist'&&!h.g&&phase==='play'){ const g=cardAt(h.x,h.y); if(g) h.g=grab(g); }
      else if(h.state==='open'&&h.g){ drop(h.g); h.g=null; } }
  }
  for(const h of hgs) if(h.g){ const c=h.g.c; c.x+=(h.x-c.x)*0.55; c.y+=(h.y-c.y)*0.55; }
  if(mouseGrab){ const c=mouseGrab.c; c.x=mouseGrab.mx; c.y=mouseGrab.my; }
}

function update(dt,now){
  if(paused){ endAt+=dt*1000; for(const p of players) if(p.qT) p.qT+=dt*1000; return; }
  detect();
  for(const t of tips) if(t.main&&Math.random()<0.5) trail.push({x:t.x,y:t.y,life:0.35});
  for(const s of trail) s.life-=dt; trail=trail.filter(s=>s.life>0);
  handInput(now);
  if(phase==='play'){ const left=(endAt-now)/1000; const base=song().tempo, want=left<10?Math.round(base*1.22):base; if(tempo!==want){ tempo=want; if(left<10) texts.push({x:W/2,y:H*0.42,t:1.6,txt:'HURRY UP!',col:'#ff5470',size:Math.min(120,W/9),big:true}); } }
  for(const p of players){
    for(const c of p.cards){ if(c.gone||c.wait) continue; if(c.pin!==undefined&&c.pin<1) c.pin=Math.min(1,c.pin+dt*4); if(c.shk) c.shk=Math.max(0,c.shk-dt);
      if(c.locked){ const s=p.slots.find(s=>s.fill===c); if(s){ c.x=s.x+p.tx; c.y=s.y; } }
      else if(!c.held){ c.x+=(c.hx-c.x)*Math.min(1,dt*10); c.y+=(c.hy-c.y)*Math.min(1,dt*10); } }
    if(opts.mode==='sent'){
      if(p.tstate==='in'){ p.tx+=(0-p.tx)*Math.min(1,dt*6); if(Math.abs(p.tx)<1){ p.tx=0; p.tstate='wait'; } }
      if(p.tstate==='show'){ p.showT-=dt; if(opts.players===1) endAt+=dt*1000; if(p.showT<=0) p.tstate='out'; }
      if(p.tstate==='out'){ p.tx+=dt*W*0.9; if(p.tx>W*1.2&&phase==='play'&&!p.done){ if(p.queue&&!p.queue.length){ p.tstate='wait'; p.cards=[]; playerDone(p); } else sentStart(p); } }
      if(p.tstate==='out'&&Math.random()<dt*8) parts.push({x:p.loco.x+p.tx+p.loco.w*0.3,y:p.loco.y-p.loco.h*0.45,vx:rnd(-30,30),vy:-rnd(60,120),life:1,kind:'puff',col:'#fff',rot:0,sz:rnd(10,18)*U});
    }
    if(p.fever>0&&phase==='play') p.fever-=dt;
    p.moodT=Math.max(0,p.moodT-dt); if(!p.moodT) p.mood=''; p.jump=Math.max(0,p.jump-dt*2.5); p.boardPop=Math.max(0,(p.boardPop||0)-dt*3); p.enter=Math.max(0,(p.enter||0)-dt*3);
    for(const cu of (p.cust||[])){ cu.moodT=Math.max(0,cu.moodT-dt); if(!cu.moodT) cu.mood=''; cu.jump=Math.max(0,cu.jump-dt*2.5); cu.boardPop=Math.max(0,cu.boardPop-dt*3); cu.enter=Math.max(0,cu.enter-dt*3); if(cu.served){ cu.fade=Math.min(1,cu.fade+dt*2); cu.coinT=(cu.coinT||0)+dt; } }
  }
  for(const s of parts){ s.x+=s.vx*dt; s.y+=s.vy*dt; if(s.kind!=='puff') s.vy+=(s.kind==='heart'?300:900)*dt; s.life-=dt; s.rot+=dt*8; s.sz+= s.kind==='ring'?dt*400:s.kind==='puff'?dt*20:0; }
  parts=parts.filter(s=>s.life>0);
  for(const f of texts){ f.t-=dt*1.5; if(!f.big) f.y-=80*dt; } texts=texts.filter(f=>f.t>0);
  shake=Math.max(0,shake-dt);
}

// ----- 그리기
function paintBG(p){ const m=bgMap(p); ctx.save(); ctx.beginPath(); ctx.rect(p.x0,0,p.x1-p.x0,H); ctx.clip();
  if(ok(curBg())) ctx.drawImage(m.im,m.dx,m.dy,1672*m.s,941*m.s); else { ctx.fillStyle=opts.mode==='word'?'#fbe6cf':'#9ad8ff'; ctx.fillRect(p.x0,0,p.x1-p.x0,H); }
  ctx.restore(); }
const bubFz=()=>Math.round(Math.min(80*U+8,H*0.12));
const SEATX=[[0.5],[0.36,0.64],[0.3,0.5,0.7]], SEATS=[1,0.8,0.68];
const seatOf=p=>{ const n=Math.max(1,Math.min(3,p.seatN||1)), i=Math.min(n-1,p.seatI||0); return {fr:SEATX[n-1][i],sc:SEATS[n-1]}; };
function petBox(p){ const k=p.pk||'pet0', im=IM[k], top=deskTop(p), pw=p.x1-p.x0, st=seatOf(p), fz=bubFz()*(st.sc<1?0.85:1), room=fz*1.75+fz*0.5+14; // 머리 위 말풍선 자리
  const h=Math.max(70*U,H*0.2*st.sc,Math.min(H*0.35,(top-room)/0.94,pw*0.42)*st.sc)*(opts.players===2?0.72:1), w=h*(im&&im.naturalWidth?im.naturalWidth/im.naturalHeight:0.9);
  return {k,im,x:p.x0+pw*st.fr,bottom:top+h*0.06,w,h}; }
function drawPet(p,now){ // 카운터에 앞발을 올린 손님
  const b=petBox(p); if(!ok(b.k)) return;
  if(p.gold){ ctx.save(); ctx.translate(b.x,b.bottom-b.h*0.5); ctx.rotate(now/1500); for(let i=0;i<12;i++){ ctx.rotate(Math.PI/6); ctx.beginPath(); ctx.moveTo(0,0); ctx.lineTo(-b.h*0.08,b.h*0.75); ctx.lineTo(b.h*0.08,b.h*0.75); ctx.closePath(); ctx.fillStyle='#ffe06688'; ctx.fill(); } ctx.restore();
    if(Math.random()<0.3) parts.push({x:b.x+rnd(-b.w/2,b.w/2),y:b.bottom-rnd(0,b.h),vx:0,vy:-40,life:0.6,kind:'star',col:'#ffd23f',rot:0,sz:rnd(6,12)*U}); }
  const jy=-Math.sin(p.jump*Math.PI)*b.h*0.12+Math.sin(now/400)*b.h*0.01, sc=1-0.35*(p.enter||0), wob=p.mood==='dizzy'?Math.sin(now/40)*0.07:0;
  ctx.save(); ctx.beginPath(); ctx.rect(p.x0,0,p.x1-p.x0,deskTop(p)+b.h*0.06); ctx.clip();
  ctx.translate(b.x,b.bottom+jy); ctx.rotate(wob); ctx.scale(sc,sc); ctx.drawImage(b.im,-b.w/2,-b.h,b.w,b.h); ctx.restore();
}
function drawBubble(p,txt,now){ // 손님 머리 위 말풍선 — 길면 두 줄로 (위로 커짐)
  const b=petBox(p), pw=p.x1-p.x0, st=seatOf(p), font=fontOf(txt), maxW=pw*((p.seatN||1)>=3?0.15:(p.seatN||1)===2?0.24:0.42), base=Math.round(Math.min(bubFz()*(st.sc<1?0.85:1)*(opts.players===2?0.72:1),Math.max(22,(b.bottom-b.h*0.94-10)/2.4)));
  let lines=[txt], fz=fit(txt,maxW,base,font);
  if(fz<base*0.8&&/\s/.test(txt)){ // 두 줄: " - " 앞뒤를 먼저, 아니면 가운데 띄어쓰기
    let k=txt.indexOf(' - '); let a,c;
    if(k>0){ a=txt.slice(0,k).trim(); c=txt.slice(k+1).trim(); } else { const ws=txt.split(' '), h=Math.ceil(ws.length/2); a=ws.slice(0,h).join(' '); c=ws.slice(h).join(' '); }
    const f2=Math.min(fit(a,maxW,base,font),fit(c,maxW,base,font)); if(f2>fz){ lines=[a,c]; fz=f2; } }
  ctx.font=`${fz}px ${font}`; const tw=Math.max(...lines.map(l=>ctx.measureText(l).width));
  const lh=fz*1.12, bw=Math.max(tw+fz*1.3,fz*2.6), bh=fz*0.63+lh*lines.length, tail=Math.min(fz*0.5,26*U), sc=1+(p.boardPop||0)*0.15;
  const headY=b.bottom-b.h*0.94, by=Math.max(6,headY-bh-tail-4), bx=b.x-bw/2, r=Math.min(bh/2,fz*0.875), tx=b.x;
  ctx.save(); ctx.translate(b.x,by+bh/2); ctx.scale(sc,sc); ctx.translate(-b.x,-(by+bh/2));
  ctx.beginPath(); ctx.moveTo(bx+r,by); ctx.lineTo(bx+bw-r,by); ctx.arcTo(bx+bw,by,bx+bw,by+r,r); ctx.lineTo(bx+bw,by+bh-r); ctx.arcTo(bx+bw,by+bh,bx+bw-r,by+bh,r);
  ctx.lineTo(tx+tail*0.7,by+bh); ctx.lineTo(tx,by+bh+tail); ctx.lineTo(tx-tail*0.7,by+bh); ctx.lineTo(bx+r,by+bh); ctx.arcTo(bx,by+bh,bx,by+bh-r,r); ctx.lineTo(bx,by+r); ctx.arcTo(bx,by,bx+r,by,r); ctx.closePath(); fs('#fff');
  ctx.font=`${fz}px ${font}`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=INK;
  lines.forEach((l,i)=>ctx.fillText(l,b.x,by+bh/2+(i-(lines.length-1)/2)*lh+2)); ctx.restore();
}
function carImg(x,y,w,h,alpha){ // 객차 그림 + 창문(투명) 자리를 크림색으로
  ctx.save(); ctx.globalAlpha=alpha??1; ctx.fillStyle='#fffaf0'; ctx.fillRect(x-w/2+w*0.2,y-h/2+h*0.27,w*0.61,h*0.25); if(ok('car')) ctx.drawImage(IM.car,x-w/2,y-h/2,w,h); ctx.restore(); }
function drawCard(c,now,asCar){
  const sx=c.shk?Math.sin(now/25)*10*U*c.shk/0.5:0, big=c.held?1.08:1, pin=c.pin===undefined?1:c.pin;
  const w=c.w*big*(0.3+0.7*pin), h=c.h*big*(0.3+0.7*pin), x=c.x+sx, y=c.y;
  const fz=(c.fz||cardFont())*big*(0.3+0.7*pin); ctx.textAlign='center'; ctx.textBaseline='middle';
  if(asCar){
    if(c.held){ ctx.globalAlpha=0.2; rr(x-w/2+6,y-h/2+10,w,h,10); ctx.fillStyle=INK; ctx.fill(); ctx.globalAlpha=1; }
    carImg(x,y,w,h); const lx=x-w*0.42, ly=y-h/2+h*0.1, lw=w*0.84, lh=h*0.62; rr(lx,ly,lw,lh,8*U); ctx.fillStyle='#fffaf0'; ctx.fill(); ctx.lineWidth=Math.max(2,LW*0.6); ctx.strokeStyle=INK; ctx.stroke();
    fit(c.text,lw*0.94,Math.max(lh*0.7,(c.fz||cardFont())*0.95),fontOf(c.text)); ctx.fillStyle=INK; ctx.fillText(c.text,x,ly+lh/2+1); return;
  }
  if(c.glow&&!c.held){ const g=0.5+0.5*Math.sin(now/140); ctx.save(); ctx.shadowColor='#ffd23f'; ctx.shadowBlur=30*U*(0.6+g); rr(x-w/2-6,y-h/2-6,w+12,h+12,20*U); ctx.lineWidth=LW*1.6; ctx.strokeStyle=`rgba(255,200,40,${0.6+0.4*g})`; ctx.stroke(); ctx.restore(); }
  if(c.held){ ctx.globalAlpha=0.22; rr(x-w/2+8,y-h/2+12,w,h,16*U); ctx.fillStyle=INK; ctx.fill(); ctx.globalAlpha=1; }
  rr(x-w/2,y-h/2,w,h,16*U); fs('#fff8ea'); ctx.save(); rr(x-w/2,y-h/2,w,h,16*U); ctx.clip(); ctx.fillStyle=c.col; ctx.fillRect(x-w/2,y-h/2,w,h*0.18); ctx.restore(); rr(x-w/2,y-h/2,w,h,16*U); fs();
  ctx.font=ctx.font; // 글씨 크기: 카드 높이에 맞춰 최대한 크게, 길면 카드 안에서 두 줄로
  const font=fontOf(c.text), sc=big*(0.3+0.7*pin), cap=Math.max(fz,Math.min(h*0.5,(cardFont()*1.15)*sc)), mw=w*0.88;
  const f1=Math.min(cap,fit(c.text,mw,cap,font));
  let lines=[c.text], f=f1;
  if(/\s/.test(c.text)&&f1<cap*0.85){ const ws=c.text.split(' '); let bi=1,bd=1e9; for(let i=1;i<ws.length;i++){ const d=Math.abs(ws.slice(0,i).join(' ').length-ws.slice(i).join(' ').length); if(d<bd){ bd=d; bi=i; } }
    const L=[ws.slice(0,bi).join(' '),ws.slice(bi).join(' ')], f2=Math.min(cap,h*0.33,...L.map(l=>fit(l,mw,cap,font))); if(f2>f1*1.1){ lines=L; f=f2; } }
  ctx.font=`${f}px ${font}`; ctx.fillStyle=INK; const lh=f*1.08, cy=y+h*0.09;
  lines.forEach((l,i)=>ctx.fillText(l,x,cy+(i-(lines.length-1)/2)*lh));
}
function drawSlot(s,tx,now,next){ if(s.fill) return; carImg(s.x+tx,s.y,s.w2,s.h,next?0.9:0.6);
  if(next){ ctx.setLineDash([LW*2,LW*1.6]); rr(s.x+tx-s.w2/2-4,s.y-s.h/2-4,s.w2+8,s.h+8,12*U); ctx.lineWidth=LW*(1+0.3*Math.sin(now/150)); ctx.strokeStyle='#7fd1b0'; ctx.stroke(); ctx.setLineDash([]); } }
function drawLoco(p,now){
  const L=p.loco, x=L.x+p.tx, y=L.y;
  if(ok('loco')){ ctx.save(); ctx.translate(x,y); ctx.scale(-1,1); ctx.drawImage(IM.loco,-L.w/2,-L.h/2,L.w,L.h); ctx.restore(); }
  if(p.sent&&p.sent.punct&&p.slots.length&&p.slots.every(x=>x.fill)){ const sl=p.slots[p.slots.length-1], pop=Math.min(1,(3.2-(p.showT||0))/0.3+(p.tstate==='out'?1:0)); ctx.font=`${L.fz*1.3*(0.6+0.4*Math.max(0,pop))}px 'Lilita One'`; ctx.fillStyle=INK; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(p.sent.punct,sl.x+p.tx+sl.w2/2+L.fz*0.45,sl.y+sl.h*0.1); }
}
function rails(p,y){ for(let x=p.x0+4;x<p.x1-10;x+=30*U){ rr(x,y-3*U,12*U,12*U,3); fs('#8a5a3a'); } ctx.beginPath(); ctx.rect(p.x0,y-2,p.x1-p.x0,LW*1.2); fs('#b9c0cc'); }
function uiImg(k,x,y,w,h){ if(ok(k)) ctx.drawImage(IM[k],x,y,w,h); }
function draw(now,dt){
  ctx.save(); if(shake) ctx.translate(Math.sin(now/18)*12*shake/0.25,0);
  for(const p of players) paintBG(p);
  if(opts.cam==='show'&&camOK&&video.readyState>=2){ const {ox,oy,dw,dh}=coverRect(); ctx.save(); ctx.globalAlpha=0.35; ctx.translate(W,0); ctx.scale(-1,1); ctx.drawImage(video,ox,oy,dw,dh); ctx.restore(); }
  const anyHeld=hgs.some(h=>h.g)||!!mouseGrab;
  for(const p of players){
    if(opts.mode==='word'){
      if(anyHeld){ const ly=dropLine(p); ctx.save(); ctx.setLineDash([LW*2.5,LW*2]); rr(p.x0+10,8,p.x1-p.x0-20,ly-8,28*U); ctx.fillStyle='#ff3d7f10'; ctx.fill(); ctx.lineWidth=LW*1.2; ctx.strokeStyle='#ff3d7f'; ctx.stroke(); ctx.setLineDash([]); ctx.restore(); }
      (p.cust||[]).forEach((cu,k)=>withSeat(p,k,()=>{ const pl=plate(p);
      ctx.save(); ctx.globalAlpha=1-0.65*(cu.fade||0); drawPet(p,now); ctx.restore();
      ctx.beginPath(); ctx.ellipse(pl.x,pl.y+pl.ry*0.18,pl.rx*1.02,pl.ry*1.02,0,0,7); ctx.fillStyle='#00000022'; ctx.fill();
      ctx.beginPath(); ctx.ellipse(pl.x,pl.y,pl.rx,pl.ry,0,0,7); fs('#ffffff'); ctx.beginPath(); ctx.ellipse(pl.x,pl.y,pl.rx*0.7,pl.ry*0.66,0,0,7); ctx.lineWidth=Math.max(2,LW*0.6); ctx.strokeStyle='#d6cbb8'; ctx.stroke();
      if(cu.served) drawPay(pl,cu.coinT||0);
      if(false){ const pb=petBox(p), hw=dropHalfW(p,pb,pl)*(1+0.03*Math.sin(now/150)), t=pb.bottom-pb.h*1.15, bt=pl.y+pl.ry*2.2;
        ctx.setLineDash([LW*2.2,LW*1.8]); rr(pl.x-hw,t,hw*2,bt-t,40*U); ctx.fillStyle='#ff3d7f14'; ctx.fill(); ctx.lineWidth=LW*1.2; ctx.strokeStyle='#ff3d7f'; ctx.stroke(); ctx.setLineDash([]); } }));
    } else {
      ctx.save(); ctx.beginPath(); ctx.rect(p.x0,0,p.x1-p.x0,H); ctx.clip(); // 기차는 자기 반쪽 화면 안에서만
      for(const y of (p.rails||[])) rails(p,y+4*U);
      { const nx=p.slots.find(s=>!s.fill); for(const s of p.slots) drawSlot(s,p.tx,now,s===nx);
        if(anyHeld&&nx&&p.tstate!=='out'){ const top=Math.min(...p.slots.map(s=>s.y-s.h*0.5))-p.ch*0.3, bot=Math.max(...p.slots.map(s=>s.y+s.h*0.5))+p.ch*0.5;
          ctx.setLineDash([LW*2.5,LW*2]); rr(p.x0+12,top,p.x1-p.x0-24,bot-top,24*U); ctx.fillStyle='#7fd1b022'; ctx.fill(); ctx.lineWidth=LW; ctx.strokeStyle='#7fd1b0'; ctx.stroke(); ctx.setLineDash([]); } }
      if(p.loco) drawLoco(p,now);
      for(const c of p.cards) if(c.locked) drawCard(c,now,true);
      ctx.restore();
    }
    { const need=opts.mode==='word'?p.target:((p.slots||[]).find(x=>!x.fill)||{}).w;
      const idle=paused?0:(now-(p.qT||now))/1000;
      for(const c of p.cards) c.glow=((p.missCur||0)>=2||idle>=8)&&(opts.mode==='word'||p.tstate==='wait')&&!!need&&(opts.mode==='word'?c.wd===need:c.text===need); }
    for(const c of p.cards) if(!c.gone&&!c.locked&&!c.held&&!c.wait) drawCard(c,now,false);
  }
  for(const p of players){
    if(opts.mode==='word') (p.cust||[]).forEach((cu,k)=>{ if(!cu.served) withSeat(p,k,()=>drawBubble(p,hintText(cu.target),now)); });
    const B=boardBox(p), sc=1+(p.boardPop||0)*0.1, ix=opts.mode==='word'?[0.081,0.915,0.317,0.821]:[0.054,0.946,0.31,0.711];
    if(opts.mode!=='word'){
    ctx.save(); ctx.translate(B.cx,B.y+B.h/2); ctx.scale(sc,sc); uiImg(B.key,-B.w/2,-B.h/2,B.w,B.h);
    const tx0=-B.w/2+B.w*ix[0], tx1=-B.w/2+B.w*ix[1], ty0=-B.h/2+B.h*ix[2], ty1=-B.h/2+B.h*ix[3];
    const txt=opts.mode==='word'?(p.target?hintText(p.target):''):(p.sent?(p.sent.ko||'단어를 순서대로 연결해요'):'');
    ctx.textAlign='center'; ctx.textBaseline='middle';
    if(txt){ fit(txt,(tx1-tx0)*0.92,Math.min((ty1-ty0)*0.62,58),fontOf(txt)); ctx.fillStyle=INK; ctx.fillText(txt,(tx0+tx1)/2,(ty0+ty1)/2+2); }
    ctx.restore(); }
    // 점수: 식당=메모지, 기차=기차표
    ctx.textAlign='center'; ctx.textBaseline='middle';
    const sk=opts.mode==='word'?'uiR2':'uiT2', sasp=opts.mode==='word'?378/503:358/388, sh=Math.round(hudH()*(opts.mode==='word'?1.15:1.0)), sw2=sh*sasp;
    const right=opts.players===1||p.i===1, sx=right?p.x1-sw2-10:p.x0+10, sy=8;
    const sgr=signRect(p), gx0=sgr&&sgr.x0, gx1=sgr&&sgr.x1, gy1=sgr&&sgr.y1;
    if(sgr){ // 가게 간판에 점수 쓰기
      // 그림 속 간판은 위가 잘려 있어서, 같은 자리에 온전한 간판을 다시 그림
      const bx=gx0-14*U, bw=gx1-gx0+28*U, by=8, bh=gy1+16*U-8;
      rr(bx+3,by+6,bw,bh,18*U); ctx.fillStyle='#5d4a6e33'; ctx.fill();
      rr(bx,by,bw,bh,18*U); ctx.fillStyle='#fdf3df'; ctx.fill(); ctx.lineWidth=LW*1.3; ctx.strokeStyle='#8a5a35'; ctx.stroke();
      rr(bx+7*U,by+7*U,bw-14*U,bh-14*U,12*U); ctx.lineWidth=Math.max(2,LW*0.5); ctx.strokeStyle='#c99a6b'; ctx.stroke();
      const gcx=(gx0+gx1)/2, gcy=by+bh/2, gh=bh*0.9;
      ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=INK; ctx.font=`${Math.round(gh*0.36)}px Jua`; { const nm=(()=>{ try{ return pName(0); }catch(e){ return ''; } })(); fit(nm||'점수',(gx1-gx0)*0.36,Math.round(gh*0.36),'Jua'); ctx.fillText(nm||'점수',gx0+(gx1-gx0)*0.2,gcy); }
      fit(String(p.score),(gx1-gx0)*0.6,Math.round(gh*0.85),"'Lilita One'"); ctx.fillText(String(p.score),gx0+(gx1-gx0)*0.6,gcy+gh*0.04);
      if(p.fever>0){ const fz=Math.round(30*U+6); outlined(`🔥 ×2  ${Math.ceil(p.fever)}`,gcx,by+bh+fz,fz,'#ff7a2f'); }
    } else {
    uiImg(sk,sx,sy,sw2,sh);
    const si=opts.mode==='word'?[0.05,0.926,0.26,0.958]:[0.165,0.855,0.25,0.84], cxs=sx+sw2*(si[0]+si[1])/2, cys=sy+sh*(si[2]+si[3])/2;
    ctx.fillStyle=INK; ctx.font=`${Math.round(sh*0.13)}px Jua`; { const nm=(()=>{ try{ return pName(p.i); }catch(e){ return ''; } })(), lab=nm||(opts.players===2?(p.i===0?'1P':'2P'):'점수'); fit(lab,sw2*0.62,Math.round(sh*0.13),'Jua'); ctx.fillStyle=opts.players===2?(p.i===0?'#e0306f':'#1f7fe0'):INK; ctx.fillText(lab,cxs,cys-sh*0.16); }
    fit(String(p.score),sw2*0.7,Math.round(sh*0.36),"'Lilita One'"); ctx.fillText(String(p.score),cxs,cys+sh*0.08); p._tk={cx:cxs,cy:cys,sw:sw2,sh};
    if(p.fever>0){ const fy=sy+sh+Math.round(22*U), fz=Math.round(26*U+6); outlined(`${opts.mode==='word'?'🔥':'🚄'} ×2  ${Math.ceil(p.fever)}`,right?p.x1-sw2/2-10:p.x0+sw2/2+10,fy,fz,'#ff7a2f'); } }
  }
  if(opts.players===2){ ctx.strokeStyle='#fff'; ctx.setLineDash([22,16]); ctx.lineWidth=LW; ctx.beginPath(); ctx.moveTo(W/2,0); ctx.lineTo(W/2,H); ctx.stroke(); ctx.setLineDash([]); }
  for(const s of parts){ ctx.globalAlpha=Math.min(1,s.life/0.5);
    if(s.kind==='coin'){ ctx.fillStyle='#ffd23f'; ctx.strokeStyle=INK; ctx.lineWidth=LW; ctx.beginPath(); ctx.ellipse(s.x,s.y,s.sz*Math.abs(Math.cos(s.rot)),s.sz*1.15,0,0,7); ctx.fill(); ctx.stroke(); }
    else if(s.kind==='ring'){ ctx.strokeStyle='#fff'; ctx.lineWidth=LW; ctx.beginPath(); ctx.arc(s.x,s.y,s.sz,0,7); ctx.stroke(); }
    else if(s.kind==='puff'){ circ(s.x,s.y,s.sz); fs('#fff'); }
    else if(s.kind==='heart'){ const r=s.sz; ctx.beginPath(); ctx.moveTo(s.x,s.y+r*0.9); ctx.bezierCurveTo(s.x-r*1.6,s.y-r*0.2,s.x-r*0.6,s.y-r*1.3,s.x,s.y-r*0.4); ctx.bezierCurveTo(s.x+r*0.6,s.y-r*1.3,s.x+r*1.6,s.y-r*0.2,s.x,s.y+r*0.9); fs(s.col); }
    else drawStar(s.x,s.y,s.sz,s.rot,s.col); }
  ctx.globalAlpha=1;
  for(const p of players){ if(opts.players===1&&!opts.time) continue; // 시간 없음 1인은 시계 자리 진행판이 대신 보여 줌
    const q=p.queue&&p.total, k=q?Math.min(p.total,p.total-p.queue.length+(p.done?0:1)):p.right, right=opts.players===1||p.i===1;
    let txt=p.done?'완료!':q?`${opts.mode==='word'?'🍽':'🚂'} ${k} / ${p.total}`:`✔ ${k}`; if(!q&&!p.done&&(p.combo||0)>=2) txt+=`  🔥${p.combo}`;
    if(opts.players===2&&opts.mode==='sent'&&p._tk){ // 2인 기차: 진행·콤보는 기차표 안에 (기차 칸을 가리지 않게)
      const T=p._tk, f2=Math.round(T.sh*0.16); fit(txt,T.sw*0.8,f2,"'Lilita One', Jua"); ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=INK; ctx.fillText(txt,T.cx,T.cy+T.sh*0.32); continue; }
    const fz=Math.round(34*U+8); ctx.font=`${fz}px 'Lilita One', Jua`; const tw=ctx.measureText(txt).width+fz*1.2, th=fz*1.5;
    const sg=!!signRect(p);
    const x=right?p.x1-tickW()/2-10:p.x0+tickW()/2+10, y=(sg?Math.round(150*U):Math.round(hudH()*(opts.mode==='word'?1.15:1.0)))+th*0.75+(p.fever>0?fz*1.3:0);
    const bx=Math.min(x-tw/2,(right?p.x1:W)-tw-8); rr(bx,y-th/2,tw,th,th/2); fs('#fffaf0');
    ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=INK; ctx.fillText(txt,bx+tw/2,y+2); }
  for(const p of players) if(p.tstate==='show'&&p.sent) drawShow(p);
  { const fz=Math.round(14*U+6); ctx.save(); ctx.globalAlpha=0.75; ctx.font=`${fz}px 'Lilita One', Jua`; ctx.textAlign='center'; ctx.textBaseline='bottom'; ctx.fillStyle='#fffaf0'; ctx.strokeStyle='#5d4a6e'; ctx.lineWidth=Math.max(2,fz*0.22); ctx.lineJoin='round'; ctx.strokeText('Chloe Class · @chloeclass_eng',W/2,H-4); ctx.fillText('Chloe Class · @chloeclass_eng',W/2,H-4); ctx.restore(); }
  for(const p of players) for(const c of p.cards) if(c.held&&!c.gone) drawCard(c,now,false);
  ctx.textAlign='center'; ctx.textBaseline='middle';
  for(const f of texts){ ctx.globalAlpha=Math.min(1,f.t*2); if(f.tm===undefined) f.tm=f.t; let sz=f.size*(f.big?1+Math.max(0,f.t-(f.tm-0.3))*1.5:1); ctx.font=`${sz}px 'Lilita One', Jua`; const tw=ctx.measureText(f.txt).width; if(tw>W*0.92) sz*=W*0.92/tw; outlined(f.txt,f.x,f.y,sz,f.col); }
  ctx.globalAlpha=1;
  if(opts.cam==='small' && camOK && video.readyState>=2){
    const pw=Math.min(opts.players===2?130:200,W*(opts.players===2?0.09:0.16)), ph=pw*(video.videoHeight/video.videoWidth||0.5625), px=opts.players===2?Math.round(W/2-pw-6):Math.round(10+timerW()+14), py=opts.players===2?Math.round(hudH()*0.95)+18:12; // 1인은 시계 오른쪽 옆 · 2인은 가운데 시계 아래 (보기 카드를 가리지 않게)
    ctx.save(); rr(px,py,pw,ph,12); ctx.clip(); ctx.translate(px+pw,py); ctx.scale(-1,1); ctx.drawImage(video,0,0,pw,ph); ctx.restore(); rr(px,py,pw,ph,12); fs();
  }
  for(const s of trail){ drawStar(s.x,s.y,7*s.life/0.35+2,s.life*10,'#ffd23f'); }
  drawDwell(now);
  for(const t of tips){ if(!t.main) continue;
    const col=opts.players===2&&t.x>W/2?'#2f9bff':'#ff3d7f', R=CR()*(1.5+0.1*Math.sin(now/180));
    circ(t.x,t.y,R); ctx.lineWidth=LW*3.6; ctx.strokeStyle=INK; ctx.stroke(); ctx.lineWidth=LW*2; ctx.strokeStyle=col; ctx.stroke(); ctx.fillStyle=col+'33'; ctx.fill();
    const fist=t.state==='fist', r=CR()*(fist?0.95:1.1); circ(t.x,t.y,r); fs(fist?'#ffd23f':'#fff');
    ctx.font=`${Math.round(r*1.1)}px sans-serif`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=INK; ctx.fillText(fist?'✊':'🖐',t.x,t.y+2);
    { const pi=opts.players===2&&t.x>W/2?1:0, nm=(()=>{ try{ return pName(pi); }catch(e){ return ''; } })();
      if(nm){ const fz=Math.round(Math.max(18,CR()*0.62)); ctx.font=`${fz}px Jua`; const tw=ctx.measureText(nm).width+fz*0.9, ty=t.y+R+fz*0.85;
        rr(t.x-tw/2,ty-fz*0.68,tw,fz*1.36,fz*0.68); ctx.fillStyle=col; ctx.fill(); ctx.lineWidth=LW*0.8; ctx.strokeStyle=INK; ctx.stroke();
        ctx.fillStyle='#fff'; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(nm,t.x,ty+1); } } }
  if(phase==='play'||phase==='count'){ const left=phase==='count'?opts.time:Math.max(0,Math.ceil((endAt-now)/1000));
    // 타이머: 식당=빨간 자명종, 기차=파란 역 시계 (1인은 왼쪽 위, 2인은 가운데 위)
    const B=boardBox(players[0]), tk=opts.mode==='word'?'uiR1':'uiT1', tasp=opts.mode==='word'?473/531:485/566, th=Math.round(hudH()*(opts.players===2?0.95:1.25)), tw=th*tasp;
    const tx=opts.players===2?W/2-tw/2:10, ty=6, shk=left<=10&&phase==='play'?Math.sin(now/30)*3:0;
    uiImg(tk,tx+shk,ty,tw,th);
    const fcx=tx+shk+tw*(opts.mode==='word'?0.503:0.51), fcy=ty+th*(opts.mode==='word'?0.535:0.569), fr=tw*(opts.mode==='word'?0.3:0.3);
    circ(fcx,fcy,fr*0.72); ctx.fillStyle=left<=10?'#ff5470':'#fffaf0'; ctx.fill();
    ctx.font=`${Math.round(fr*0.95)}px 'Lilita One'`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=left<=10?'#fff':INK; ctx.fillText(String(left),fcx,fcy+2); }
  if(phase==='count'){ const el=(now-countAt)/650, n=3-Math.floor(el), fr=el%1, txt=n>0?String(n):'GO!';
    outlined(txt,W/2,H/2,Math.min(W,H)*(0.3+0.12*(1-fr))*(n>0?1:0.8),n>0?'#fff':'#ffd23f'); }
  ctx.restore();
}

// 문장 완성 후 발표 화면 (영어 + 한글, PPT처럼 크게)
function drawShow(p){ const pw=p.x1-p.x0, k=Math.min(1,(3.2-p.showT)/0.25), out=Math.min(1,p.showT/0.25), a=Math.min(k,out);
  ctx.save(); ctx.globalAlpha=a*0.55; ctx.fillStyle='#fffaf0'; ctx.fillRect(p.x0,0,pw,H); ctx.globalAlpha=a;
  const cw=pw*0.9, chh=Math.min(H*0.62,cw*0.62), x=p.x0+(pw-cw)/2, y=(H-chh)/2-H*0.04+(1-k)*30;
  ctx.globalAlpha=a*0.25; rr(x+8,y+12,cw,chh,30*U); ctx.fillStyle=INK; ctx.fill(); ctx.globalAlpha=a;
  rr(x,y,cw,chh,30*U); ctx.fillStyle='#fff'; ctx.fill(); ctx.lineWidth=LW*1.3; ctx.strokeStyle=INK; ctx.stroke();
  ctx.save(); rr(x,y,cw,chh,30*U); ctx.clip(); ctx.fillStyle='#7fd1b0'; ctx.fillRect(x,y,cw,chh*0.1); ctx.restore();
  rr(x,y,cw,chh,30*U); ctx.stroke();
  ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillStyle=INK;
  const en=p.sent.en, ko=p.sent.ko||'';
  // 영어: 한 줄에 안 들어가면 두 줄로
  let f=Math.round(chh*0.2), lines=[en];
  ctx.font=`${f}px 'Lilita One'`;
  const fits=(ls,ff)=>{ ctx.font=`${ff}px ${fontOf(en)}`; return ls.every(l=>ctx.measureText(l).width<=cw*0.88); };
  while(f>18&&!fits(lines,f)){ if(lines.length===1&&f<chh*0.15){ const w=en.split(' '), h=Math.ceil(w.length/2); lines=[w.slice(0,h).join(' '),w.slice(h).join(' ')]; f=Math.round(chh*0.17); continue; } f-=2; }
  ctx.font=`${f}px ${fontOf(en)}`; const ey=y+chh*(lines.length===1?0.42:0.34);
  lines.forEach((l,i)=>ctx.fillText(l,x+cw/2,ey+i*f*1.15));
  if(ko){ fit(ko,cw*0.86,Math.round(chh*0.11),'Jua'); ctx.fillStyle='#6b5a7e'; ctx.fillText(ko,x+cw/2,y+chh*0.8); }
  if(p.showMsg) outlined(p.showMsg,x+cw/2,y,Math.round(Math.min(64,cw/10)),'#ffd23f');
  ctx.restore(); }

const TILE_MAX=()=>opts.players===2?4:5;
function refillTiles(p){ const need=(p.slots.find(x=>!x.fill)||{}).w, vis=p.cards.filter(c=>!c.locked&&!c.gone&&!c.wait);
  if(need&&!vis.some(c=>c.text===need)){ const c=p.cards.find(c=>c.wait&&c.text===need); if(c){ c.wait=false; c.pin=0; c.x=undefined; vis.push(c); } }
  for(const c of p.cards){ if(vis.length>=TILE_MAX()) break; if(c.wait){ c.wait=false; c.pin=0; c.x=undefined; vis.push(c); } } }

function signRect(p){ return null; if(opts.mode!=='word'||opts.players!==1||!{bgR2:1,bgR3:1,bgR4:1,bgR5:1}[curBg()]) return null;
  const bm=bgMap(p), x0=bm.dx+1262*bm.s, x1=bm.dx+1616*bm.s, y1=bm.dy+111*bm.s; return (x1<W-4)?{x0,x1,y1:Math.max(y1,95*U)}:null; }
try{ window.__seatPlate=(p,k)=>withSeat(p,k,()=>plate(p)); }catch(e){}

// 음식 값: 접시 위에 동전 더미 + 지폐 한 장, 처음엔 동전 하나가 튀어 올라요
function coin(x,y,r){ ctx.beginPath(); ctx.ellipse(x,y+r*0.18,r,r*0.82,0,0,7); ctx.fillStyle='#d99a16'; ctx.fill(); ctx.lineWidth=Math.max(2,LW*0.6); ctx.strokeStyle=INK; ctx.stroke();
  ctx.beginPath(); ctx.ellipse(x,y,r,r*0.82,0,0,7); ctx.fillStyle='#ffd23f'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.ellipse(x,y,r*0.66,r*0.54,0,0,7); ctx.lineWidth=Math.max(1.5,LW*0.35); ctx.strokeStyle='#d99a16'; ctx.stroke();
  ctx.fillStyle='#b97a0a'; ctx.font=`${Math.round(r*0.95)}px 'Lilita One', Jua`; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText('₩',x,y+1); }
function drawPay(pl,t){ const pop=Math.min(1,t/0.25), r=pl.ry*0.62*(0.5+0.5*pop);
  // 지폐
  ctx.save(); ctx.translate(pl.x+pl.rx*0.22,pl.y-pl.ry*0.15); ctx.rotate(-0.18); const bw=pl.rx*0.62*pop, bh=bw*0.48;
  if(bw>2){ rr(-bw/2,-bh/2,bw,bh,4); ctx.fillStyle='#9fdc9a'; ctx.fill(); ctx.lineWidth=Math.max(2,LW*0.6); ctx.strokeStyle=INK; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(0,0,bh*0.32,bh*0.32,0,0,7); ctx.fillStyle='#5fae63'; ctx.fill(); }
  ctx.restore();
  coin(pl.x-pl.rx*0.28,pl.y+pl.ry*0.05,r); coin(pl.x-pl.rx*0.12,pl.y-pl.ry*0.12,r);
  if(t<0.9){ const k=t/0.9; ctx.save(); ctx.globalAlpha=1-k; coin(pl.x,pl.y-pl.ry*1.5-k*pl.ry*3,r*1.1); ctx.restore(); } }

// 카드를 놓아도 되는 범위의 반폭: 손님·접시보다 넉넉하게, 옆 손님 자리와는 겹치지 않게
function dropHalfW(p,pb,pl){ const n=Math.max(1,p.seatN||1), pw=p.x1-p.x0, seatGap=n>1?pw*0.2:pw; return Math.min(Math.max(pb.w*0.75,pl.rx*1.45),seatGap*0.48); }

// 정답 판정 줄: 이 줄보다 위로 올리면 정답 칸으로 봐요 (카드 줄과 접시 사이)
function dropLine(p){ const top=Math.min(...p.cards.filter(c=>!c.gone&&!c.locked&&!c.wait).map(c=>c.hy-c.h/2),H); let pb=0; (p.cust||[]).forEach((cu,k)=>withSeat(p,k,()=>{ const pl=plate(p); pb=Math.max(pb,pl.y+pl.ry); }));
  return Math.max(H*0.5,Math.min(top-12*U,pb+(top-pb)*0.55)); }
// 손바닥 고르기: 카드 위에 손바닥을 펴고 잠깐 대고 있으면 그 카드를 정답 자리로 보내요
const DWELL=1000; let dwellCool=0;
function pickCard(g){ const {p,c}=g; if(c.gone||c.locked||c.wait) return;
  if(opts.mode==='word'){ let k=(p.cust||[]).findIndex(cu=>!cu.served&&cu.target===c.wd); if(k<0) k=(p.cust||[]).findIndex(cu=>!cu.served); if(k<0) return;
    const pl=withSeat(p,k,()=>plate(p)); c.x=pl.x; c.y=pl.y; }
  else { const s2=p.slots.find(s=>!s.fill); if(!s2) return; c.x=s2.x+p.tx; c.y=s2.y; }
  c.held=true; drop({p,c}); dwellCool=performance.now()+700; for(const h of hgs) h.dwC=null; }
function drawDwell(now){ const tn=performance.now(); for(const h of hgs){ if(!h.dwC) continue; const k=Math.min(1,(tn-h.dwS)/DWELL), R=CR()*1.9;
  ctx.beginPath(); ctx.arc(h.x,h.y,R,-Math.PI/2,-Math.PI/2+k*Math.PI*2); ctx.lineWidth=LW*2.4; ctx.strokeStyle='#ffd23f'; ctx.stroke(); } }
