from playwright.sync_api import sync_playwright
def drag(pg,x1,y1,x2,y2):
    pg.mouse.move(x1,y1); pg.mouse.down(); pg.mouse.move(x2,y2,steps=6); pg.mouse.up(); pg.wait_for_timeout(800)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':720}); pg.set_default_timeout(8000); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/t/drag.html'); pg.wait_for_timeout(300); pg.evaluate("localStorage.clear(); document.getElementById('more').open=true")
    pg.fill('#words','cat - 고양이\ndog - 개\nsun - 해\nmoon - 달')
    pg.click('[data-k="time"] [data-v="0"]'); pg.wait_for_timeout(100); pg.click('[data-k="laps"] [data-v="2"]')
    pg.fill('#pn0','민준'); pg.click('#startBtn'); pg.wait_for_timeout(3800)
    print(pg.text_content("#msg"), errs)
    print("queue", pg.evaluate("__P[0].queue.join(',')"), pg.evaluate("__P[0].total"))
    seen=[]
    for k in range(8):
        t=pg.evaluate("__P[0].target"); seen.append(t)
        c=pg.evaluate("()=>{const p=__P[0];const c=p.cards.find(c=>!c.gone&&c.wd===p.target);const pl=__plate(p);return [c.hx,c.hy,pl.x,pl.y]}")
        drag(pg,c[0],c[1],c[2],c[3]); pg.wait_for_timeout(400)
    pg.wait_for_timeout(1500)
    print('seen', seen); print('done', pg.evaluate("__P[0].done"), errs); b.close()
