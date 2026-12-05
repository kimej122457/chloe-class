# src — 게임 원본 파일 (사이트 화면에는 영향 없음)

사이트에 올라간 `grab-and-go.html`, `word-balloon.html`을 만드는 원본이에요.
새 대화에서 이어서 작업할 때 여기서 시작하면 돼요. 규칙과 기획은 `인수인계서.md`에 있어요.

## 폴더
- `drag/game.js` — Grab & Go 게임 본체
- `drag/assets.json` — Grab & Go 그림(base64), `drag/ocr.js` — 사진으로 단어 넣기
- `balloon/word-balloon-base.html` — 풍선 팡팡 원본 (Grab & Go 조립의 바탕이기도 함)
- `shared/shared.html` — 반 관리 + 학생 고르기 공통 부품 / `bv2.css`, `bv2.js` — 풍선 팡팡 가로 대기 화면
- `scripts/` — 조립 스크립트
  - `mkdrag.py` → `mkdrag3.py`(N차 패치 순서대로) = `grab-and-go.html`
  - `mkballoon.py` = `word-balloon.html` (🏠 버튼, 반 연동, 가로 화면 등)
  - `build.sh` — Grab & Go 조립 + 문법 확인
- `test/` — Playwright 확인 스크립트 (run18 = 기본 회귀 테스트)
- `backgrounds-new/` — 새 게임 6개 배경

## 다시 조립하는 법 (스크립트가 아래 경로를 씀)
```bash
mkdir -p /home/claude/drag/img /home/claude/ocrt /home/claude/t /tmp/cc
cp src/drag/game.js /home/claude/drag/ && cp src/drag/assets.json /home/claude/drag/img/ && cp src/drag/ocr.js /home/claude/ocrt/
cp src/balloon/word-balloon-base.html /home/claude/word-balloon-game.html
cp src/shared/* /tmp/cc/ && cp src/scripts/* /tmp/ && cp src/test/* /home/claude/t/
git clone <이 저장소> /home/claude/chloe-class   # mkballoon.py가 여기에 씀
bash /tmp/build.sh                                 # → /home/claude/drag-game.html
cp /home/claude/drag-game.html /home/claude/chloe-class/grab-and-go.html
python3 /tmp/mkballoon.py                          # → chloe-class/word-balloon.html
```
수정은 `mkdrag3.py` 끝에 새 "N차" 패치를 추가하는 방식으로 해 왔어요(앞의 패치 문자열이 바뀌면 assert로 멈춤).
`word-balloon-base.html`을 고치면 Grab & Go 조립도 영향을 받으니 주의.
