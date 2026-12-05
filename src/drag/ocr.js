// TSV(테서랙트) → 줄 묶음 → "영어 - 뜻" 목록 (단어 모드)
function tsvLines(tsv){
  const L=new Map(); let W=0;
  for(const row of tsv.split('\n').slice(1)){ const c=row.split('\t'); if(c.length<12||c[0]!=='5') continue; const t=c.slice(11).join('\t').trim(); if(!t) continue;
    const k=c[2]+'-'+c[3]+'-'+c[4], x=+c[6], y=+c[7], w=+c[8], h=+c[9]; W=Math.max(W,x+w);
    if(!L.has(k)) L.set(k,{words:[],x0:x,y0:y,x1:x+w,y1:y+h});
    const l=L.get(k); l.words.push({x,w,h,t}); l.x0=Math.min(l.x0,x); l.y0=Math.min(l.y0,y); l.x1=Math.max(l.x1,x+w); l.y1=Math.max(l.y1,y+h); }
  const join=ws=>{ ws.sort((a,b)=>a.x-b.x); let s=''; ws.forEach((w,i)=>{ if(i){ const p=ws[i-1], gap=w.x-(p.x+p.w); s+=(HAN.test(p.t.slice(-1))&&HAN.test(w.t[0])&&gap<Math.max(p.h,w.h)*0.45)?'':' '; } s+=w.t; }); return s; };
  const lines=[...L.values()].map(l=>({text:join(l.words),x0:l.x0,x1:l.x1,y0:l.y0,y1:l.y1,yc:(l.y0+l.y1)/2}));
  return {lines,W};
}
const HAN=/[가-힣]/, POS=/\s(?:n|v+|vt|vi|adj|adv|prep|conj|pron|int|phr)\s*[.,:]?(?=\s|$)/i;
function cleanEn(t){ t=t.replace(/^\s*[\d①-⑳]+\s*[.\)\]]?\s*/,'').replace(/[|_]/g,' ');
  const p=t.search(POS); if(p>0) t=t.slice(0,p);
  const m=t.match(/[A-Za-z][A-Za-z '’\-]*/); if(!m) return ''; return m[0].replace(/\s*-\s*/g,' - ').replace(/[\s\-]+$/,'').replace(/\s+/g,' ').trim(); }
function cleanKo(t){ const i=t.search(HAN); if(i<0) return ''; t=t.slice(Math.max(0,t.lastIndexOf('(',i)>=0&&t.lastIndexOf('(',i)>i-3?t.lastIndexOf('(',i):i));
  let s=t.replace(/\([^)]*\)/g,' ').replace(/^[^()]*\)/,' ').replace(/\([^)]*$/,' ');
  s=s.replace(/[^가-힣0-9 ,~·]/g,' ').replace(/\s+/g,' ').replace(/^[ ,]+|[ ,]+$/g,'').replace(/\s*,\s*/g,', ');
  if(!s) s=t.replace(/[()]/g,' ').replace(/[^가-힣0-9 ,~]/g,' ').replace(/\s+/g,' ').trim();
  return s; }
function ocrWordList(tsv,fallbackText){
  const {lines,W}=tsvLines(tsv); if(!lines.length) return [];
  const isPos=l=>/^\s*[\d①-⑳]*\s*[.\)\]]?\s*(?:n|v|vt|vi|adj|adv|prep|conj|pron|int|phr)\s*[.,:]/i.test(l.text);
  const lat=lines.filter(l=>/[A-Za-z]{2,}/.test(l.text)&&!isPos(l)); if(!lat.length) return [];
  const minX=Math.min(...lat.map(l=>l.x0));
  const anchors=lat.filter(l=>l.x0<minX+W*0.12&&cleanEn(l.text)).sort((a,b)=>a.yc-b.yc);
  if(!anchors.length) return [];
  for(const a of anchors) a.ko=[];
  for(const l of lines){ if(anchors.includes(l)){ if(HAN.test(l.text)) l.ko.push(l); continue; } if(!HAN.test(l.text)) continue;
    let best=null,bd=1e9; for(const a of anchors){ const d=l.yc<a.y0?a.y0-l.yc:l.yc>a.y1?l.yc-a.y1:0; const dd=d*3+Math.abs(l.yc-a.yc)*0.1; if(dd<bd){ bd=dd; best=a; } }
    // 두 줄짜리 뜻: 위 단어 줄과 아래 단어 줄 사이면 위쪽 단어에 붙임
    const i=anchors.indexOf(best); if(i>0&&l.yc<best.y0&&l.yc-anchors[i-1].y1<best.y0-l.yc+ (best.y1-best.y0)) best=anchors[i-1];
    best.ko.push(l); }
  const out=[];
  for(const a of anchors){ const en=cleanEn(a.text); if(!en) continue;
    const kt=a.ko.sort((x,y)=>x.yc-y.yc).map(l=>{ const j=l.text.search(/[(가-힣]/); return l===a?l.text.slice(j):l.text; }).join(' ');
    const ko=cleanKo(kt); out.push(ko?`${en} - ${ko}`:en); }
  return out;
}
if(typeof module!=='undefined') module.exports={ocrWordList,cleanKo,cleanEn};
