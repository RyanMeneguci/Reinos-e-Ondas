#!/bin/bash
# Confere a sintaxe do JavaScript do jogo (rode depois de qualquer edição)
# Usa só o node, para funcionar igual no Windows, Mac e Linux
cd "$(dirname "$0")/.." || exit 1
node -e "
const s=require('fs').readFileSync('index.html','utf8');
const js=[...s.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
if(!js.length){console.error('Nenhum <script> encontrado no index.html');process.exit(1)}
process.stdout.write(js.join('\n'))" | node --check - && [ "${PIPESTATUS[0]}" -eq 0 ] && echo "JS OK"
