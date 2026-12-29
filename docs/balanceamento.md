# Balanceamento

## O robô

`tools/sim` abre o jogo num navegador invisível e joga sozinho (estratégia `completo`: avalia cada peça pela defesa que ela dá ao seu reino contra o que ela daria ao inimigo). Joga mais ou menos como um jogador mediano-bom. O Ryan, jogando com uma boa estratégia, ganha com mais facilidade que o robô.

- Os comandos abaixo são para o Git Bash no Windows. No Mac ou Linux, troque `py` por `python3`.
- Níveis avulsos: `PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py 200 completo null null 6,7,8,9`
  - Testar uma força diferente sem editar o código: `PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py 200 completo '[{},{},{},{},{},{},{"str":0.95}]' null 6`
  - Confirme sempre com o segundo conjunto de seeds: `SEED0=9001 PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py ...` (o padrão é 7001)
  - Para decidir, use 200 seeds por nível em cada conjunto (400 no total, margem de uns 5 pontos). Com 40 em cada, a margem é de uns 11 pontos: serve só para ver tendência.
- Jornada inteira com moedas e prêmios: `PYTHONUTF8=1 WORKERS=5 py tools/sim/jornada.py 24 none` (ou `coins`, ou `packs`)
- Resultados ficam em `tools/sim/results/` (ignorado pelo git).
- `WORKERS` é quantas partidas rodam ao mesmo tempo (padrão 2). O computador do Ryan tem 16 núcleos lógicos: dá para rodar os dois conjuntos juntos com `WORKERS=5` em cada. Assim, 4 níveis com 200 seeds levam uns 2 minutos e meio.
- Execuções simultâneas de `nivel.py` gravam no mesmo `nivel.json`: use os números impressos no terminal.

## Números de referência (28/12/2026, depois do +5% de força)

Jornada inteira, 24 jornadas:

| Modo do robô | Vitórias médias |
|---|---|
| sem prêmios (`none`) | 52% |
| com pacotes (`packs`) | 64% |

Antes do +5%: `none` 58%, `packs` 64%, `coins` (só baús) 74%.

Curva desejada (robô, nível avulso): capítulo 1 fácil (80–95%), depois descendo devagar; capítulo 3 (rio) em torno de 60→45%, ruínas 42→35%, terras largas por último e mais difíceis (35→30%). O capítulo 1 é a porta de entrada dos inexperientes: não endurecer.

## Força dos níveis (`str` em `LV`)

| # | Nível | Tamanho | Rodadas | str |
|---|---|---|---|---|
| 1 | A aldeia | 5 | 5 | 0.9 |
| 2 | Dois caminhos | 5 | 6 | 1.1 |
| 3 | A fronteira | 7 | 6 | 1.26 |
| 4 | Dois flancos | 7 | 7 | 0.97 |
| 5 | Cerco | 7 | 8 | 1.4 |
| 6 | Por todos os lados | 7 | 9 | 1.58 |
| 7 | A travessia (rio) | 7 | 6 | 0.89 |
| 8 | Margem leste (rio) | 7 | 7 | 1.58 |
| 9 | As duas pontes (rio) | 7 | 8 | 1.58 |
| 10 | Cercados pelo rio | 7 | 9 | 1.1 |
| 11 | Templo esquecido (ruínas) | 9 | 9 | 1.63 |
| 12 | A cruz de pedra (ruínas) | 9 | 10 | 1.47 |
| 13 | O coração das ruínas | 9 | 12 | 1.42 |
| 14 | Terras largas | 9 | 9 | 1.42 |
| 15 | Quatro portões | 9 | 10 | 1.58 |
| 16 | A grande horda | 9 | 12 | 1.91 |

Atenção: a quantidade de inimigos também cresce com a posição do nível (`S.li` em `waveSpec`). Mudar a ordem dos níveis muda a dificuldade: retestar.

## Economia

- Moedas: 1 por elite, 5 por chefe. Ouro (encantamento): +1 a cada 4 abates daquela casa.
- Baú: 15 moedas, +5 a cada compra (`chestPrice`). Máximo 5 baús guardados (`CHESTMAX`).
- Pacote (só no início de capítulo, na loja): 8 moedas, +4 por peça especial já no baralho (`PACKP`). Máximo 8 especiais permanentes (`SPMAX`).
- Trocar peças: custa 2 de vida (`RRC`).

## Histórico de decisões

- O Ryan não quer reduzir a dificuldade geral; facilitações vêm como ferramentas (baús, pacotes, dicas), não como inimigos mais fracos.
- Sementes 1..40 eram uma amostra enviesada difícil: use 7001+ e 9001+.
- Bloquear a saída das pontes deixava as fases do rio fáceis demais: proibido (regra em `canPlace` + `bridgesOpen`).
