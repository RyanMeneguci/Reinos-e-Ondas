# Ideias e próximos passos

## Versão online (ideia do filho do Ryan)

- O "reino inimigo" vira o outro jogador: na escolha alternada de peças, a que você deixa vai para o adversário, e o reino de cada um gera as ondas que atacam o outro.
- Servidor recomendado: **Firebase Realtime Database** (plano grátis Spark: até 100 conexões simultâneas, sem cartão; depois Blaze, pago por uso). Supabase grátis pausa o projeto após 1 semana sem uso, por isso ficou como segunda opção.
- O servidor só guarda a sala: código, jogadores, semente do monte, de quem é a vez e as escolhas. Cada celular simula a onda com a mesma semente (a simulação precisa ser determinística).
- Sala: "Criar sala" gera código curto (ex. ROCA-42) + link para WhatsApp + QR code. Entrar pelo link, sem cadastro (login anônimo), escolher apelido. Saguão com "Pronto"; quem cria escolhe mapa e rodadas. 30 s por escolha; queda de internet pausa 60 s e depois W.O.; botão "Revanche".
- Decisão pendente com o filho: peças especiais da jornada valem no online ou todos jogam com o baralho básico?

## Publicação

- Web: já está no GitHub Pages; dá para pôr também no itch.io.
- Google Play: conta de US$ 25 (única), pacote via PWABuilder (Android/TWA), política de privacidade, classificação etária, regras para jogos com público infantil. Conta pessoal nova exige teste fechado com 12+ testadores por 14 dias seguidos (chamar uns 20). Conta de organização (CNPJ da ZIPMIDIA, exige D-U-N-S) não precisa do teste.
- App Store: não aceita PWA; precisaria de app nativo, conta anual e Mac. Deixar para depois.
- Antes das lojas: nome e ícone definitivos e salvamento que sobreviva à troca de aparelho.

## Técnicas

- Dividir o `index.html` em módulos (dados, regras, desenho, interface, sons) com o robô provando que nada mudou.
