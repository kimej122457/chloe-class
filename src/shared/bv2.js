// ---- 가로 대기 화면 (Grab & Go!와 같은 구성)
(function(){ const card=document.querySelector('#setup .card'); if(!card) return; card.classList.add('v2');
  const el=(t,c,h)=>{ const e=document.createElement(t); if(c) e.className=c; if(h!=null) e.innerHTML=h; return e; };
  const logo=card.querySelector('.logo'), hdr=el('div','hdr'), menu=el('div','topMenu'); card.insertBefore(hdr,logo); hdr.append(logo,menu);
  const hb=$('homeBtn'); hb.removeAttribute('style'); if(location.protocol==='file:') hb.style.display='none'; hb.textContent='🏠 게임 목록'; menu.append(hb,$('rankBtn')); $('rankBtn').removeAttribute('style'); $('rankBtn').textContent='🏆 순위';
  const chips=$('cchips'); hdr.after(chips);
  const cols=el('div','cols'), L=el('div','pane'), R=el('div','pane'); cols.append(L,R); chips.after(cols);
  const setRow=$('bSet').parentElement; L.append(el('div','ph','📝 단어 <small>한 줄에 하나씩 · 영어 - 뜻</small>'),setRow,$('words'),el('p','wnote','반마다 따로 저장돼요 · Grab &amp; Go!와 같이 써요'));
  const pl=card.querySelector('.row[data-k="players"]'), namesRow=$('pn0').parentElement;
  R.append(el('div','ph','🙋 누가 해요?'),pl,$('ctrlRow'));
  const cam=el('div','cam','<video id="bpv" muted playsinline></video>'); const off=el('div','camOff','<b>📷</b>눌러서 카메라 켜기<span>손이 잘 보이는지 확인해요</span><i class="pl" style="left:12px">1P</i><i class="pl" style="right:12px">2P</i>'); const sp=el('div','split'); cam.append(off,sp); R.append(cam);
  const ct=el('div','camTools','<button type="button">카메라 끄기</button>'); R.append(ct);
  const nr=el('div','nameRow'); nr.append($('pn0'),$('pn1')); R.append(nr); namesRow.remove();
  window.ccMountRoster(nr);
  R.append($('startBtn'),$('msg'));
  const more=el('details','more','<summary>⚙️ 설정 더 보기</summary>'); cols.after(more);
  for(const k of ['time','speed','dir','press','theme','cam','fog']){ const row=card.querySelector(`.row[data-k="${k}"]`); if(!row) continue; const lb=row.previousElementSibling; if(lb&&lb.tagName==='LABEL') more.append(lb); more.append(row); }
  const foot=el('div','foot'); more.after(foot); card.querySelectorAll(':scope > p.note').forEach(n=>foot.append(n));
  card.querySelectorAll(':scope > label').forEach(n=>n.remove());
  // 카메라 미리 보기: 게임과 같은 영상을 그대로 써요
  const pv=$('bpv'); let pvOn=false;
  async function showPv(){ try{ if(!video.srcObject){ const st=await navigator.mediaDevices.getUserMedia({video:{width:{ideal:1280},height:{ideal:720},facingMode:'user',frameRate:{ideal:60}},audio:false}); video.srcObject=st; try{ await video.play(); }catch(e){} } pv.srcObject=video.srcObject; await pv.play().catch(()=>{}); pvOn=true; }catch(e){ $('msg').textContent='카메라를 켜지 못했어요. 다른 프로그램이 쓰고 있는지 확인해 주세요.'; } refresh(); }
  function hidePv(){ pv.srcObject=null; pvOn=false; if(!camOK&&video.srcObject){ video.srcObject.getTracks().forEach(t=>t.stop()); video.srcObject=null; } refresh(); }
  off.addEventListener('click',()=>{ if(!pvOn) showPv(); }); ct.firstChild.addEventListener('click',hidePv);
  function refresh(){ const two=opts.players===2, touch=bCtrl()==='touch'; R.classList.toggle('touch',touch); nr.classList.toggle('two',two); $('pn1').style.display=two?'':'none';
    off.style.display=pvOn?'none':''; sp.style.display=two&&pvOn?'':'none'; off.querySelectorAll('.pl').forEach(x=>x.style.display=two?'':'none'); ct.style.display=pvOn?'':'none';
    $('pn0').placeholder=two?'1P 이름 (왼쪽)':'이름 · 여러 명은 쉼표로'; $('pn1').placeholder='2P 이름 (오른쪽)'; if(touch&&pvOn) hidePv(); }
  document.addEventListener('click',()=>setTimeout(refresh,60)); refresh();
  $('startBtn').addEventListener('click',()=>{ pv.srcObject=null; pvOn=false; },true);
  $('nextBtn').addEventListener('click',()=>setTimeout(()=>{ if(video.srcObject&&bCtrl()!=='touch'){ pv.srcObject=video.srcObject; pv.play().catch(()=>{}); pvOn=true; refresh(); } },50));
  try{ if(location.protocol!=='file:'&&navigator.permissions) navigator.permissions.query({name:'camera'}).then(p=>{ if(p.state==='granted'&&!pvOn&&bCtrl()!=='touch') showPv(); }).catch(()=>{}); }catch(e){}
})();
