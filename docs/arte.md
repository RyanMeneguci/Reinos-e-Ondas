# Arte

Toda a arte pintada do jogo sai do **Google Flow** (projeto "Jogo Medieval" na conta do Ryan). Claude não desenha essas ilustrações: escreve os prompts, escolhe as melhores e trata as imagens (recorte, encaixe, espelho, animação).

## Padrão dos prompts de peça (tile isométrico)

- Sempre com uma **imagem de referência** no Flow: `ref_grama.jpg` (bloco de grama limpo) para peças sobre grama, `ref_portao.jpg` para portões.
- Começar com: "Edit this isometric game tile: keep the exact same grass block, same size, same camera angle, same soft painterly mobile game style and same flat pure blue background (#0000FF)."
- Descrever só o que vai em cima do bloco, centralizado, cabendo no tile, altura no máximo parecida com a largura do tile. Terminar com "No text."
- Se o bloco sair maior ou menor que o de referência, descarte (o tamanho tem que bater).
- Peças novas precisam ser **visualmente diferentes** das existentes (pedido do Ryan).
- Para logos animadas (outros projetos do Ryan): logo como último frame, fundo azul chapado.

Exemplos que funcionaram: torre do mago, catapulta, estandarte real, templo (originais em `JOGO MEDIEVAL\ESPECIAIS`).

## Peças especiais com arte própria

A casa encantada usa `assets/<encanto>_<terreno>.webp` (ex.: `arco_floresta`, `cavalo_pasto`, `cristal_campo`, `ouro_floresta`) se o nome estiver no `TM`; sem imagem, fica o terreno com o ícone. Todas (e `entulho`) vieram do Flow: originais em `JOGO MEDIEVAL\ESPECIAIS\originais_flow`, prompts em `ESPECIAIS\prompts_flow.txt`. Montagens foram rejeitadas pelo Ryan; só `pedra` (a pedra que voa) é recorte. O que funcionou: um herói só, grande e no meio da casa, legível com a imagem bem pequena. Nessas casas a coroa fica no canto esquerdo para não tapar o desenho. Peça especial não tem brilho (pedido do Ryan).

## Tratamento

- Recorte e encaixe: `PYTHONUTF8=1 py tools/art/recorta.py imagem.jpg nome` → `assets/nome.webp` + `assets/nome2.webp` (espelhada, usada quando a peça vira). Peça especial não usa a espelhada: acrescente `so` no fim do comando. Ele imprime `nome:{h:..,yl:..}` para colar no objeto `TM` do `index.html`.
- Arte de carta (vista de cima, `top_*.webp`): as peças normais têm; as especiais usam a imagem isométrica dentro do quadrado.
- Animações: `PYTHONUTF8=1 py tools/art/anima.py <campo|pasto|floresta|sombria|lago>` a partir de `tools/art/src/video/<nome>.mp4` (vídeo do Flow animando o tile, fundo azul; o lago usa fundo magenta). O script tira o ruído do vídeo, usa a imagem parada onde nada se mexe e gera uma folha de 8x10 quadros a 240 px por quadro. Não aumentar o tamanho (memória do iPhone).
- Portões: `portao` (lado de trás norte), `portao2` (espelho, oeste), `portaot` (visto de trás, sul), `portaot2` (espelho, leste). A porta sempre virada para o tabuleiro.

## Sons

O Flow não gera bons efeitos sonoros. Quase todos os efeitos são sintetizados no código. `SINTE()` gera todos prontos ao abrir o jogo (num Web Worker, para não travar a tela) e `SND` só toca: `SND.play('nome', atraso)`. Não criar notas ao vivo durante a partida: era isso que estourava o som no celular. Para sons novos, acrescente em `SINTE`. Sons que se repetem têm limite em `MIN`. Para efeitos gerados por IA, a ferramenta avulsa indicada é o gerador de efeitos sonoros do ElevenLabs. Também dá para usar bancos de sons com licença livre (CC0), sempre anotando a origem.

**Trilha:** `assets/musica.mp3`, feita de "Medieval" (Florews, versão Main), escolhida pelo Ryan; o pacote original fica em `JOGO MEDIEVAL`, fora do repositório. São 110 batidas por minuto. O arquivo tem a música inteira e, a partir de 124,364 s (228 batidas), o começo de novo por cima do acorde final; o jogo toca do início e depois repete o trecho de 3,5 s a 127,864 s (`LA` e `LB` no `SND`). Para trocar a trilha, refaça a emenda em compassos inteiros e mude `LA` e `LB`. No celular ela vira mono, para gastar metade da memória. Ela abaixa sozinha durante vitória, derrota e chegada do chefe (`ABX`).

**Efeitos gravados** (lista `ARQ`, arquivos `assets/som_*`, escolhidos pelo Ryan; os pacotes originais ficam em `JOGO MEDIEVAL\EFEITOS SONOROS`, fora do repositório): flecha (Weapon Whoosh Arrow), lança (Battle Spear Stab, 3 versões sorteadas), vitória (Mountain Audio, Winning Trumpet), derrota (Defeat Horns with Drum impact) e fim dos estandartes (Game Over7 horns). Se um arquivo não baixar, toca o som calculado de mesmo nome. Golpes em `.wav` mono curto, porque o mp3 atrasa o começo no iPhone. Volumes acertados pelo peso do ouvido: flecha −28 dB, lança −29 dB.

**Volumes:** música (`save.vm`) e efeitos (`save.ve`), de 0 a 100, em engrenagem > Som. Os dois em zero desligam o som do aparelho.
