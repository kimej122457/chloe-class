import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    for pl,(vw,vh) in [(1,(1280,720)),(2,(1280,720)),(3,(1280,800)),(4,(1600,1000)),(5,(1366,600))]:
        pg=b.new_page(viewport={'width':vw,'height':vh}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file:///home/claude/t/drag.html'); pg.wait_for_timeout(300); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
        pg.click('[data-k="mode"] [data-v="sent"]'); pg.wait_for_timeout(100)
        pg.fill('#words',"At 2 p.m. on March 1, Dr. Schofield was hiding in a building and saw a large group of people gathering outside. = 3월 1일 오후 2시, Schofield 박사는 한 건물에 숨어 있으면서 밖에 많은 사람들이 모여드는 것을 보았다.\nHe then wrote an article about the historic event and sent it to foreign newspapers with his pictures. = 그러고 나서 그는 이 역사적인 사건에 대한 기사를 써서 사진과 함께 외국 신문사에 보냈다.")
        if pl in (2,5): pg.click('[data-k="players"] [data-v="2"]'); pg.fill('#pn1','John')
        pg.fill('#pn0','Ellie'); pg.click('#startBtn'); pg.wait_for_timeout(4200); pg.screenshot(path=f't/long{pl}.png')
    print(errs); b.close()
