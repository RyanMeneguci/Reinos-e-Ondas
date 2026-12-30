# Balanceamento

## O robô

`tools/sim` abre o jogo num navegador invisível e joga sozinho (estratégia `completo`: avalia cada peça pela defesa que ela dá ao seu reino contra o que ela daria ao inimigo). Joga mais ou menos como um jogador mediano-bom. O Ryan, jogando com uma boa estratégia, ganha com mais facilidade que o robô.

- Os comandos abaixo são para o Git Bash no Windows. No Mac ou Linux, troque `py` por `python3`.
- Níveis avulsos: `PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py 200 completo null null 6,7,8,9`
  - Testar uma força diferente sem editar o código: `PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py 200 completo '[{},{},{},{},{},{},{"str":0.95}]' null 6`
  - Confirme sempre com o segundo conjunto de seeds: `SEED0=9001 PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py ...` (o padrão é 7001)
  - Para decidir, use 200 seeds por nível em cada conjunto (400 no total, margem de uns 5 pontos). Com 40 em cada, a margem é de uns 11 pontos: serve só para ver tendência.
- Jornada inteira com moedas e prêmios: `PYTHONUTF8=1 WORKERS=5 py tools/sim/jornada.py 24 none` (ou `boss`, `presente`, `mercado`)
- Resultados ficam em `tools/sim/results/` (ignorado pelo git).
- `WORKERS` é quantas partidas rodam ao mesmo tempo (padrão 2). O computador do Ryan tem 16 núcleos lógicos: dá para rodar os dois conjuntos juntos com `WORKERS=5` em cada. Assim, 4 níveis com 200 seeds levam uns 2 minutos e meio.
- Execuções simultâneas de `nivel.py` gravam no mesmo `nivel.json`: use os números impressos no terminal.

## Números de referência (28/12/2026, com as peças especiais na mão e `FEL`)

| Modo do robô | Jornadas | Vitórias médias |
|---|---|---|
| ignora as especiais (`none`) | 10 | 13% (quase nada depois do nível 6) |
| só o presente grátis de cada capítulo (`presente`) | 24 | 66% |
| presente e compras (`mercado`) | 40 | 69% |

Mercado por nível: 1:87 2:97 3:92 4:70 5:72 6:75 7:80 8:82 9:62 10:75 11:60 12:42 13:60 14:62 15:47 16:37.

Antes das especiais na mão: `none` 52%, com pacotes 64%, só baús 74% (este antes do +5% de força).

Uma especial sozinha, nível avulso, sem `FEL` (40 seeds, média dos níveis 4, 8 e 12; nenhuma = 52%): Arco e Lança 83, Catapulta 81, Templo e Cavalo 79, Estandarte e Coringa 75, Mago 74, Mina 63, Cristal 61.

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

## Força extra na jornada (`FEL`)

Multiplica a vida dos inimigos só no modo jornada, para acompanhar as peças especiais. Níveis avulsos não mudam. Valores, do nível 1 ao 16: 1.1, 1.4, 2.2, 2.5, 1.9, 2.1, 3.6, 2.2, 3, 2.7, 3, 2.9, 2.2, 3.2, 2.9, 3.4. Testar outro valor sem editar: `jornada.py 10 mercado '{"FE":1.5}'` (ou uma lista de 16).

## Economia

- Moedas: 1 por elite, 5 por chefe. Mina de ouro: +1 por onda, +2 se ninguém passar.
- Baú: só o do chefe (não é mais vendido). Máximo 5 guardados (`CHESTMAX`).
- Peças especiais (`ESP`): 1 grátis por capítulo (de 3) e mercado entre os níveis, de 8 a 18 moedas no capítulo 1 (as mais caras: catapulta 18 e mago 17, que juntas ficavam fortes demais), +60% por capítulo (`INFL`). Trocar ofertas: 2 moedas, +1 por capítulo e a cada troca. Prêmio avulso (`PZ`): 6 moedas, com o mesmo aumento. Vender: metade do preço. 1 em 4 ofertas vem com maldição, pela metade do preço. Máximo 4 (`SPMAX`).
- Medir uma especial: `nivel.py 40 completo null '{"ESPS":["mago"]}' 3,7,11`.
- Trocar peças: custa 2 de vida (`RRC`).

## Histórico de decisões

- O Ryan não quer reduzir a dificuldade geral; facilitações vêm como ferramentas (baús, pacotes, dicas), não como inimigos mais fracos.
- Sementes 1..40 eram uma amostra enviesada difícil: use 7001+ e 9001+.
- Bloquear a saída das pontes deixava as fases do rio fáceis demais: proibido (regra em `canPlace` + `bridgesOpen`).
