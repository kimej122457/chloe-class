import {JSDOM} from 'jsdom';
import {createCanvas, Image as NImage, GlobalFonts} from '@napi-rs/canvas';
import fs from 'fs';
GlobalFonts.registerFromPath('/tmp/w/fonts/Jua.ttf','Jua'); GlobalFonts.registerFromPath('/tmp/w/fonts/Lilita.ttf','Lilita One');
const [,,file,W,H,players,out]=process.argv;
const html=fs.readFileSync(file,'utf8');
const dom=new JSDOM(html.replace(/<script[\s\S]*?<\/script>/g,''),{pretendToBeVisual:true,runScripts:'outside-only',url:'https://example.com/chloe-class/alphabet-catch.html'});
const w=dom.window, errs=[];
w.innerWidth=+W; w.innerHeight=+H;
const real=createCanvas(+W,+H);
w.HTMLCanvasElement.prototype.getContext=function(){ return real.getContext('2d'); };
w.Image=class{ constructor(){ this.i=new NImage(); } set src(v){ this.i.src=Buffer.from(v.split(',')[1],'base64'); } get complete(){return true} get naturalWidth(){return this.i.width} get naturalHeight(){return this.i.height} };
const origDraw=real.getContext('2d').drawImage.bind(real.getContext('2d'));
real.getContext('2d').drawImage=(im,...a)=>{ if(im&&im.i) return origDraw(im.i,...a); if(im&&im.tagName) return; return origDraw(im,...a); };
w.document.fonts={ready:Promise.resolve()};
w.AudioContext=class{ constructor(){this.currentTime=0;this.destination={};this.sampleRate=44100} resume(){} createGain(){return {gain:{value:0,setValueAtTime(){},exponentialRampToValueAtTime(){}},connect(x){return x}}} createOscillator(){return {frequency:{setValueAtTime(){},exponentialRampToValueAtTime(){}},connect(x){return x},start(){},stop(){}}} };
w.HTMLMediaElement.prototype.play=()=>Promise.resolve();
w.prompt=()=>null; w.confirm=()=>true;
w.addEventListener('error',e=>errs.push(String(e.error||e.message)));
const all=[...html.matchAll(/<script( type="module")?>([\s\S]*?)<\/script>/g)]; const scripts=[...all.filter(m=>!m[1]),...all.filter(m=>m[1])].map(m=>m[2]);
for(const s of scripts){ console.log('eval',s.length); try{ w.eval(s); }catch(e){ errs.push('EVAL '+e.stack.split('\n').slice(0,3).join(' | ')); } }
const $=id=>w.document.getElementById(id);
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const shot=n=>fs.writeFileSync(`${out}_${n}.png`,real.encodeSync('png'));
console.log('loaded');await sleep(200);console.log('a');
w.document.querySelector(`.row[data-k="players"] [data-v="${players}"]`).click();
$('pn0').value='Ellie'; $('pn0').dispatchEvent(new w.Event('input')); if(players==='2'){ $('pn1').value='John'; $('pn1').dispatchEvent(new w.Event('input')); }
console.log('b');if(process.env.SHORT){ w.document.querySelector('.row[data-k="time"] [data-v="0"]').click(); $('words').value='cat - 고양이\nsun - 해\nice cream - 아이스크림'; }
$('startBtn').click();console.log('c'); await sleep(1500);console.log('d'); shot('count');
await sleep(2600);
// 자동 플레이: 정답 방울 아래로 바구니를 옮겨요
let wrongDone=false;
console.log('E0',errs); for(let t=0;t<(+process.env.T||200);t++){ const st=w.__AC();
  for(const p of st.players){ const nd=p.word&&p.pos>=0?p.chars[p.pos].toLowerCase():null;
    const bs=p.bubbles.filter(b=>b.st==='fall').sort((a,b)=>b.y-a.y);
    let tgt=bs.find(b=>b.lc===nd); if(!wrongDone&&p.right>=1&&p.i===0){ const wr=bs.find(b=>b.lc!==nd); if(wr){ tgt=wr; if(wr.y>p.rim-wr.r*2) wrongDone=true; } }
    if(tgt) p.tx=tgt.x; }
  await sleep(50); if(t%20===0) console.log('t',t,Date.now()%100000); if(t===60) shot('play1'); if(t===130) shot('play2'); if(st.phase!=='play') break; }
await sleep(800); shot('end'); console.log('END', $('endTitle').textContent, $('endScores').textContent, $('saveMsg').textContent, 'retry:', $('retryBtn').textContent, $('retryBtn').style.display);
console.log('ERRS',errs); const st=w.__AC(); console.log('words',st.players.map(p=>p.right+'/'+p.score+' miss='+p.miss.size), 'phase',st.phase,'errs',errs);
process.exit(0);
