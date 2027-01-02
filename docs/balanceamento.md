# Balanceamento

## O robô

`tools/sim` abre o jogo num navegador invisível e joga sozinho (estratégia `completo`: avalia cada peça pela defesa que ela dá ao seu reino contra o que ela daria ao inimigo). Joga mais ou menos como um jogador mediano-bom. O Ryan, jogando com uma boa estratégia, ganha com mais facilidade que o robô.

- Os comandos abaixo são para o Git Bash no Windows. No Mac ou Linux, troque `py` por `python3`.
- Níveis avulsos: `PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py 200 completo null null 6,7,8,9`
  - Testar uma força diferente sem editar o código: `PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py 200 completo '[{},{},{},{},{},{},{"str":0.95}]' null 6`
  - Confirme sempre com o segundo conjunto de seeds: `SEED0=9001 PYTHONUTF8=1 WORKERS=5 py tools/sim/nivel.py ...` (o padrão é 7001)
  - Para decidir, use 200 seeds por nível em cada conjunto (400 no total, margem de uns 5 pontos). Com 40 em cada, a margem é de uns 11 pontos: serve só para ver tendência.
- Jornada inteira com moedas e prêmios: `PYTHONUTF8=1 WORKERS=5 py tools/sim/jornada.py 24 none` (ou `boss`, `mercado`)
- Resultados ficam em `tools/sim/results/` (ignorado pelo git).
- `WORKERS` é quantas partidas rodam ao mesmo tempo (padrão 2). O computador do Ryan tem 16 núcleos lógicos: dá para rodar os dois conjuntos juntos com `WORKERS=5` em cada. Assim, 4 níveis com 200 seeds levam uns 2 minutos e meio.
- Execuções simultâneas de `nivel.py` gravam no mesmo `nivel.json`: use os números impressos no terminal.

## Números de referência (01/01/2027, especiais valendo 1 uso, sem peça grátis)

| Modo do robô | Jornadas | Vitórias médias | Elites que passam |
|---|---|---|---|
| ignora as especiais (`none`) | 20 | 33% | a maioria dos níveis entre 25 e 40% |
| compra no mercado (`mercado`) | 60 | 76% | 6 a 32% |

Mercado por nível: 1:97 2:87 3:85 4:90 5:85 6:87 7:72 8:82 9:77 10:77 11:67 12:53 13:63 14:72 15:68 16:52. O robô usa mais ou menos 1 especial por nível. O castelo faz de 1 a 6% do dano.

Regras antigas, medidas do mesmo jeito antes da troca (40 jornadas): `mercado` 73%; `none` 13%, com 58 a 76% das elites passando. Era a queixa do Ryan: a força dos inimigos contava com 4 especiais na mesa o tempo todo.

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

Multiplica a vida dos inimigos só no modo jornada, para acompanhar as peças especiais. Níveis avulsos não mudam. Valores, do nível 1 ao 16: 0.85, 1.3, 1.59, 1.1, 1.28, 1.34, 2.58, 1.28, 1.46, 1.84, 1.52, 1.55, 1.16, 1.97, 1.38, 2.03. Testar outro valor sem editar: `jornada.py 10 mercado '{"FE":1.5}'` (ou uma lista de 16).

Mudou o preço, a força ou a quantidade de especiais? Meça `mercado` e `none`: se a diferença entre os dois crescer, quem não usa especiais volta a sofrer com as elites.

## Economia

- Moedas: 1 por elite, 5 por chefe. Mina de ouro: +1 por onda, +2 se ninguém passar.
- Nenhuma peça especial grátis. O mercado abre entre os níveis para quem tem 3 moedas ou mais.
- Peças especiais (`ESP`): valem 1 uso. Entram como movimento extra (não gastam a vez, antes ou depois da escolha da rodada, quantas quiser) e somem quando o nível é vencido (`gastaEsp`). Se perder, voltam.
- Preço no capítulo 1: 5 a 10 moedas, +70% por capítulo (`INFL`). Trocar ofertas: 2 moedas, +1 por capítulo e a cada troca. Prêmio avulso (`PRX`): 4 moedas, com o mesmo aumento. Vender: metade do preço. 1 em 4 ofertas vem com maldição, pela metade do preço. Máximo 4 (`SPMAX`).
- Baú do chefe: sorteia 3 de 7 prêmios (`PZ`): mais 1 peça, destruir peça, +10 de vida, saco de moedas (`SACO`), coroa real, 3 trocas grátis, castelo armado (dano ×3 no nível). O sorteio fica guardado: fechar e abrir não muda. O mercado vende só os três primeiros (`PZM`). Máximo 5 baús (`CHESTMAX`).
- Medir uma especial: `nivel.py 40 completo null '{"ESPS":["mago"]}' 3,7,11`.
- Trocar peças: custa 2 de vida (`RRC`).

## Regras que mexem na força

- Castelo: 8 de dano, +1 por nível (era 5).
- Catapulta: não atinge as 8 casas coladas nela (`atk.min`, `colado`).
- Lança do dragão: alcance 1,3 → 2,3 (`LANR`), uma casa inteira a mais em todas as direções.
- Ponte: só aceita peças do outro lado depois que um lado dela tem peça (`ponteOn`).
- Rio: terrenos iguais frente a frente, com 1 casa de rio ou ponte entre eles, contam como uma região só. Vale só para o reino do jogador.

## Histórico de decisões

- O Ryan não quer reduzir a dificuldade geral; facilitações vêm como ferramentas (baús, pacotes, dicas), não como inimigos mais fracos.
- 01/01/2027: a `FEL` caiu porque as especiais passaram a valer 1 uso. A chance de vitória ficou igual (73% antes, 76% depois); não foi uma facilitação.
- Sementes 1..40 eram uma amostra enviesada difícil: use 7001+ e 9001+.
- Bloquear a saída das pontes deixava as fases do rio fáceis demais: proibido (regra em `canPlace` + `bridgesOpen`).
