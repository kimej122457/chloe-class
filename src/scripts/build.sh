python3 /tmp/mkdrag.py && python3 /tmp/mkdrag3.py && python3 -c "
import re;s=open('/home/claude/drag-game.html').read();m=re.findall(r'<script type=\"module\">(.*?)</script>',s,re.S)[0];open('/tmp/x.mjs','w').write(m)" && node --check /tmp/x.mjs && echo BUILD_OK
