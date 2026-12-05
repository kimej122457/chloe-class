from playwright.sync_api import sync_playwright
def drag(pg,x1,y1,x2,y2):
    pg.mouse.move(x1,y1); pg.mouse.down(); pg.mouse.move(x2,y2,steps=8); pg.mouse.up(); pg.wait_for_timeout(900)
with sync_playwright() as p:
    b=p.chromium.launch()
    for mode,pl in [('word','1'),('sent','1'),('sent','2'),('word','2')]:
        pg=b.new_page(viewport={'width':1280,'height':720}); pg.set_default_timeout(8000); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file:///home/claude/t/drag.html'); pg.wait_for_timeout(300); pg.evaluate("localStorage.clear(); document.getElementById('more').open=true")
        pg.click(f'[data-k="mode"] [data-v="{mode}"]'); pg.click(f'[data-k="players"] [data-v="{pl}"]'); pg.fill('#pn0','민준')
        if pl=='2': pg.fill('#pn1','서연')
        pg.click('#startBtn'); pg.wait_for_timeout(3800)
        pg.screenshot(path=f't/d_{mode}{pl}_0.png')
        if mode=='word':
            for k in range(3):
                c=pg.evaluate("()=>{const p=__P[0];const c=p.cards.find(c=>!c.gone&&c.wd===p.target);const pl=__plate(p);return [c.hx,c.hy,pl.x,pl.y]}")
                drag(pg,c[0],c[1],c[2],c[3]); pg.wait_for_timeout(500)
            # wrong one
            c=pg.evaluate("()=>{const p=__P[0];const c=p.cards.find(c=>!c.gone&&c.wd!==p.target);const pl=__plate(p);return [c.hx,c.hy,pl.x,pl.y]}")
            drag(pg,c[0],c[1],c[2],c[3])
        else:
            n=pg.evaluate("__P[0].slots.length")
            for i in range(n-1):
                c=pg.evaluate(f"()=>{{const p=__P[0];const s=p.slots[{i}];const c=p.cards.find(c=>!c.locked&&!c.gone&&!c.wait&&c.text===s.w);return [c.hx,c.hy,s.x+p.tx,s.y]}}")
                drag(pg,c[0],c[1],c[2],c[3])
            pg.screenshot(path=f't/d_{mode}{pl}_1.png')
            i=n-1
            c=pg.evaluate(f"()=>{{const p=__P[0];const s=p.slots[{i}];const c=p.cards.find(c=>!c.locked&&!c.gone&&!c.wait&&c.text===s.w);return [c.hx,c.hy,s.x+p.tx,s.y]}}")
            drag(pg,c[0],c[1],c[2],c[3]); pg.wait_for_timeout(900)
        pg.screenshot(path=f't/d_{mode}{pl}_2.png')
        print(mode,pl,errs,pg.evaluate("__P.map(p=>p.score+'/'+p.right)")); pg.close()
    b.close()
