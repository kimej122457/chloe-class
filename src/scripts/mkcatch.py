# 🫧 알파벳 받기 조립: src/catch/alphabet-catch-base.html + 공통 부품 + 그림(base64) → alphabet-catch.html
# 사용법(저장소 맨 위 폴더에서): python3 src/scripts/mkcatch.py
import base64, os, sys
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S=os.path.join(R,'src')
s=open(os.path.join(S,'catch','alphabet-catch-base.html'),encoding='utf-8').read()
def rep(a,b):
    global s; assert a in s, a; s=s.replace(a,b,1)
def data(path):
    if not os.path.exists(path): return ''
    ext=os.path.splitext(path)[1].lower().lstrip('.'); mime={'jpg':'jpeg','jpeg':'jpeg','png':'png','webp':'webp'}[ext]
    return 'data:image/%s;base64,%s'%(mime,base64.b64encode(open(path,'rb').read()).decode())
def find(name):
    for ext in ('png','webp','jpg'):
        p=os.path.join(S,'catch','img',name+'.'+ext)
        if os.path.exists(p): return data(p)
    return ''
rep('<!--@@BV2CSS@@-->',open(os.path.join(S,'shared','bv2.css'),encoding='utf-8').read())
rep('//@@BV2JS@@',open(os.path.join(S,'shared','bv2.js'),encoding='utf-8').read())
rep('<!--@@SHARED@@-->',open(os.path.join(S,'shared','shared.html'),encoding='utf-8').read())
rep('@@BG@@',data(os.path.join(S,'backgrounds-new','bg_spell.jpg')))
for k,f in [('BUBBLE1','bubble1'),('BUBBLE2','bubble2'),('BUBBLE3','bubble3'),('BASKET','basket'),('SPARK','spark')]:
    rep('@@IMG_%s@@'%k,find(f))
out=os.path.join(R,'alphabet-catch.html'); open(out,'w',encoding='utf-8').write(s)
print('CATCH_OK', out, len(s))
