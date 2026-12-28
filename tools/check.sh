#!/bin/bash
# Confere a sintaxe do JavaScript do jogo (rode depois de qualquer edição)
cd "$(dirname "$0")/.."
python3 -c "
import re;s=open('index.html').read();js=re.findall(r'<script>(.*?)</script>',s,re.S);open('/tmp/_rw.js','w').write('\n'.join(js))" && node --check /tmp/_rw.js && echo "JS OK"
