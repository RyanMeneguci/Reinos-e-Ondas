# Reinos e Ondas

Jogo próprio do Ryan (pai) e do filho dele: tower defense medieval em que você monta o reino com peças de dominó de terreno no estilo Kingdomino. A peça que você não pega vai para o reino inimigo, e o reino inimigo gera as ondas que atacam o seu castelo.

- Jogo ao vivo (PWA, instalável no celular): https://ryanmeneguci.github.io/Reinos-e-Ondas/ (o endereço diferencia maiúsculas)
- Repositório: `RyanMeneguci/Reinos-e-Ondas`, publicado pelo GitHub Pages a partir da branch principal
- Fala sempre em português com o Ryan.

## Regras de trabalho (combinadas com o Ryan)

1. **Dificuldade é sagrada.** Não mexa na força dos níveis, nos inimigos nem no balanceamento sem medir antes e depois com o robô (`tools/sim`). Toda mudança de mecânica que mexa no poder do jogador tem que ser compensada para a faixa de vitórias continuar a mesma, a não ser que o Ryan peça para mudar a dificuldade. Veja `docs/balanceamento.md`.
2. **Não confie em propostas de outras IAs sem verificar.** Quando o Ryan trouxer uma opinião do ChatGPT, do Grok etc., confirme no código ou com o robô antes de aplicar.
3. **Ao terminar uma atualização, diga "atualizei", nunca "publiquei".**
4. **Arte é feita no Google Flow**, nunca em outra ferramenta de imagem. Quando precisar de arte nova, entregue prompts prontos para o Flow no padrão de `docs/arte.md`. Se um trabalho pedir algo que o Flow não faz bem (por exemplo, efeitos sonoros), avise e indique a ferramenta avulsa para aquele job. O Ryan não quer assinar "hubs" de IA.
5. **Arquivos para o Ryan vão para a pasta dele**, não ficam só no chat: os originais do jogo ficam em `C:\Users\Ryan\Documents\JOGO MEDIEVAL\` (subpastas `PROTOTIPO`, `ESPECIAIS`, `MAPAS`, `PECAS ANIMADAS`, `TELES`, `PERSONAGENS`). As pastas `FINAL` e `PREVIA` são do jogo de um amigo (Trones e Guerras): não mexa.
6. O filho do Ryan também joga e dá ideias. O público inclui crianças e jogadores inexperientes, então textos curtos, telas limpas e nada de excesso de informação.
7. Mudanças grandes ou com mais de um caminho razoável: pergunte antes. Mudanças pequenas e claras: faça.

## Estrutura

```
index.html          o jogo inteiro (HTML + CSS + JS num arquivo só, ~160 KB)
sw.js               service worker (cache offline); atualize com tools/bump_sw.py
manifest.json       PWA (orientação landscape)
assets/             imagens .webp das peças, personagens, portões, cartas (top_*.webp) e animações (*_anim.webp)
tools/check.sh      confere a sintaxe do JavaScript
tools/bump_sw.py    nova versão do cache (obrigatório antes de commitar)
tools/shot.py       tira print do jogo (desktop ou celular)
tools/sim/          robô que joga o jogo (balanceamento)
tools/art/          recorte de imagens do Flow e geração de animações
docs/               balanceamento, arte, mecânicas, ideias futuras
```

### Mapa do código (index.html)

Tudo está em um `<script>` grande. Os blocos principais:

- `T` (terrenos e peças especiais), `DECK` (as 48 peças), `GUIA` (texto curto de cada peça), `ESP` (as peças especiais: texto, preço e dominós), `EnC` (encantos nas casas), `CURSE` (maldições: vêm só das ofertas mais baratas do mercado)
- `LV` (os 16 níveis: tamanho, rodadas, portões, `str` = força, `map` opcional) e `CH` (capítulos)
- `regions()`, `recompute()`, `fits()` / `canPlace()` (regras de encaixe), `ponteOn()` (a ponte só liga depois que um lado dela tem peça), `r.riv` em `regions()` (terrenos iguais frente a frente no rio são uma região só), `colado()` (a catapulta não acerta as casas vizinhas), `allOpen()` / `bridgesOpen()` (caminho sempre aberto)
- `waveSpec()` / `buildWave()` (como o reino inimigo vira ondas; a quantidade escala com o índice do nível `S.li`), `step()` (simulação da onda), `hit()`
- `finishPick()` / `enemyPlace()` / `enemyScore()` (o inimigo escolhe e coloca peças)
- `applyCurse()` + `maldicao()` / `curseDraw()` (a caveira voa da peça que trouxe a maldição até onde ela cai), `endWaveFx()` (efeitos de fim de onda: templo, mina, cristal), `mercado()` (loja entre os níveis; não há peça especial grátis), `ofertas()`, `addSpecial()`
- `S.hand`, `selectHand()`, `handUI()`, `handPop()` (mão de especiais: movimento extra, a qualquer hora do turno (`vez()`), sem gastar a escolha da rodada (`daRodada()`); cada uma vale 1 uso e sai do inventário na vitória, em `gastaEsp()`; quem perde o nível recebe de volta); os bônus `r.x`, `r.sh`, `r.fs`, `r.rg`, `r.pr` são calculados em `regions()`
- `dock()` / `gearUI()` (lateral esquerda: engrenagem, mão, baú); `--sl` / `--sr` desviam da câmera do iPhone
- Desenho: `isoBoard()`, `drawTile()`, `tileCell()`, `screenFx()`, `TM` (alturas de cada imagem isométrica), `ANI` (animações)
- Interface: `ui()` = `ui0()` + `uiPost()`, `card()`, `overlay()`, `landIcons` (ícones do celular deitado, classe `body.land`)
- Cenas: `cena('win'|'lose')` (vitória e queda do castelo, antes do papiro; `window.SEMCENA=1` pula nos testes), `abrirBau()` (baú: sorteia 3 prêmios de `PZ` e guarda o sorteio em `inv().bof`; o mercado vende só os de `PZM`), `maldHTML()` (explicação das maldições, na tela de inimigos), `elos()` / `drawElos()` (linhas de quem recebe o bônus da peça em foco)
- Salvamento: `save` (localStorage), `inv()` (moedas, baús, peças especiais compradas `spDeck`), `J()` (jornada)
- Para testes: `window.__rw` expõe `S`, `LV`, `newGame`, `canPlace`, `placeAt`, `startWave`, `step`, `inv`, `ofertas`, `novaEsp`, `addSpecial`, `selectHand` etc.

Dividir o `index.html` em módulos é uma boa próxima tarefa, mas faça em etapas, com o robô rodando antes e depois para provar que nada mudou.

## Como atualizar o jogo

1. Edite `index.html` (e assets, se for o caso).
2. `./tools/check.sh` (tem que dar `JS OK`).
3. Se mexeu em regra ou número: rode o robô (`docs/balanceamento.md`).
4. Confira o visual: `PYTHONUTF8=1 py tools/shot.py "<js>" print.png`. No celular deitado: `VW=915 VH=412 DPR=2 MOBILE=1 PYTHONUTF8=1 py tools/shot.py ...`
5. `PYTHONUTF8=1 py tools/bump_sw.py` (sem isso, quem instalou o app fica na versão velha).
6. Commit e push. O GitHub Pages leva 1 a 2 minutos.
7. Avise o Ryan com "atualizei". No iPhone, ele pode precisar fechar o app de vez uma vez.

Os comandos deste projeto são para o Git Bash no Windows do Ryan, onde o Python é `py`. No Mac ou Linux, troque `py` por `python3`.

Dependências das ferramentas: `py -m pip install -r tools/requirements.txt` e `py -m playwright install chromium`; `ffmpeg` para as animações; `node` para o check.

## Cuidados que já deram problema

- O iPhone não trava a orientação de PWA: por isso existe a tela "Gire o celular" (`#rotLock`) e a pausa (`PLOCK`).
- Animações das peças em 240 px por quadro de propósito: maior que isso o iPhone fica sem memória.
- CSS do celular deitado tem que usar seletores `body.land` e ficar no fim do último `</style>`, senão é sobrescrito.
- Durante a transição para o reino inimigo (`S.tr`), toda entrada fica bloqueada (`body.busy`); a trava tem que sair no fim (já foi bug).
- Os níveis foram reordenados uma vez; progresso salvo usa índices.
