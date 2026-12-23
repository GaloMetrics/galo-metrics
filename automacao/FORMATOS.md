# Formatos de post da Galo Metrics

Base: análise dos 50 últimos posts da página (métricas do Buffer, dez/2026) e referências de perfis de estatística (Opta/Stats Perform, OptaJoe, perfis de dados brasileiros).

## Desempenho recente (posts da automação, 17/11 a 16/12/2026, métricas do Buffer)
| Post | Formato | Alcance | Compart. | Salvos | Coment. |
|---|---|---|---|---|---|
| GTA x retrospecto do Galo (18/11) | imagem, assunto pop | 19.455 | 387 | 36 | 12 |
| 100 jogos na Arena MRV (26/11) | carrossel com fotos | 12.388 | 33 | 24 | 23 |
| 9x2, 99 anos (27/11) | carrossel de história | 11.920 | 611 | 57 | 46 |
| Time dos artilheiros (14/12) | Reel narrado e animado | 11.257 | 92 | 39 | 20 |
| Corrida dos artilheiros (13/12) | Reel gráfico animado | 9.911 | 129 | 33 | 21 |
| Vavá, Campeão do Gelo (05/12) | carrossel de história com foto | 5.894 | 21 | 25 | 3 (13 seguidores) |
| Duplas do século (24/11) | imagem só com números | 4.664 | 2 | 11 | 3 |
| 400 jogos de Everson (30/11) | carrossel só com números | 2.963 | 1 | 1 | 6 |
| Reels de desafio (14 e 16/12) | quiz do desafio | 130 a 980 | 0 | 0 a 2 | 0 |

Conclusões (valem até a próxima revisão):
1. Reels animados (gráfico que sobe, time montado em campo, narração) são o formato que mais alcança com conteúdo próprio: 10 a 11 mil de alcance e 90 a 130 compartilhamentos cada. Subiu para 2 por semana. O dono avaliou em 18/12/2026 que o time dos artilheiros foi um bom conteúdo e que conteúdo com narração tende a render mais: dos dois Reels animados, ambos com collab, o narrado teve mais alcance (11.257 contra 9.911), e o sem narração mais compartilhamentos (129 contra 92). A partir de 18/12, os Reels animados levam narração por padrão (ver "Narração").
2. O que mais se compartilha é história com emoção (9x2: 611) e número ligado a assunto pop ou do momento (GTA: 387). Priorizar esses temas quando houver gancho.
3. Imagem ou carrossel só com números (sem foto, sem animação) rende 3 a 5 vezes menos. Não usar mais esse formato puro: número sempre com foto, mapa, escudos ou animação.
4. Os Reels de desafio ainda não pegaram: menos de 1 mil de alcance e nenhum comentário, mesmo pedindo o chute. Seguir as regras novas da seção "Reels dos Desafios" e revisar em 30/12/2026; se continuarem abaixo de 1 mil de alcance, propor ao dono passar para 3 por semana.
5. Seguidores vêm da série "um ano melhor que..." (até 32 num post em 2025) e de história com foto (Vavá: 13). Manter a série semanal.

## O que mais funcionou na própria página (posts de 2025)
- Reação a assunto quente com número (ex.: comentário do Leo Bertozzi): 98 mil de alcance, o maior de todos.
- Rankings e listas: "mais vitórias de virada no Brasileirão" (26 mil de alcance, 488 compartilhamentos), "3 gols ou mais no século 21" (30 mil), "jogadores com mais gols no mundo em 1969" (30 mil).
- Curiosidades do tipo "o Galo é o único clube...": 36 mil de alcance.
- Série semanal "Toda semana um jogador do Galo com um ano melhor que...": a que mais trouxe seguidores (32 num post).
- Datas temáticas com dado: "Feliz Páscoa: maior chocolate do Galo contra cada clube" (17% de engajamento).
- 9 a 2 e homenagens: muito compartilhados, mas sempre como rascunho (ver REGRAS.md).

## O que os grandes perfis de estatística ensinam
- Conteúdo pré-jogo (retrospecto, confronto direto) costuma render mais que os outros tipos (Stats Perform).
- Velocidade: postar logo depois do momento-chave (fim de jogo, marco batido).
- Marcos e aniversários de jogadores atraem os fãs de cada um.
- Quizzes e enquetes puxam comentários, o que aumenta o alcance.
- Na entressafra: aniversários de títulos, contratações e retrospectiva.
- Gráfico de barras animado (bar chart race) funciona bem com artilharia e rankings que mudam com o tempo.

## Cardápio (um post a cada 2 dias, alternando)
| Formato | Ferramenta | Frequência | Quando |
|---|---|---|---|
| Reel animado e narrado (gráfico que sobe, time em campo, ranking animado, sempre com narração) | corrida.py + temas.json ou videos/, voz ElevenLabs (ver "Narração") | 2 por semana | um no meio da semana, um no fim de semana |
| Série "Toda semana um jogador do Galo com um ano melhor que...": temporada de um jogador do Galo x a mesma temporada de um craque gringo da mesma posição (ex.: Réver 2013 x Sergio Ramos 2013, Cazares 2018 x Modric 2018) | arte.py tipo comparativo | 1 por semana | fixo, mesmo dia da semana |
| Ranking top 10 (viradas, goleadas, artilheiros por competição ou estádio, jogos sem sofrer gol, mais jogos) | arte.py tipo ranking | 1 por semana | qualquer semana |
| Pré-jogo (retrospecto contra o adversário, artilheiros do Galo no confronto, marcos à vista) | arte.py tipo numeros ou ranking | extra | dia de jogo, 3 horas antes; nunca contra o Cruzeiro |
| Pós-jogo com marco (chegou a 100 jogos, sequência, recorde) | arte.py tipo numeros | extra | manhã seguinte ao jogo |
| Neste dia na história / aniversário de ídolo | arte.py tipo numeros ou texto | quando houver data redonda | no dia |
| Curiosidade "Você sabia?" | arte.py tipo texto, sempre com foto ou escudos | tapa-buraco | semana sem assunto |
| Assunto quente com número | arte.py (qualquer tipo) | quando aparecer | rápido, no mesmo dia; polêmica vai como rascunho |
| Datas temáticas (Páscoa, Dia do Goleiro 26/04, Natal, aniversário do clube 25/03) | arte.py | na data | no dia |

## Como montar cada post
- Calcule os números com Python direto de data/galo.json + data/esc.json (escalações e gols por jogo; esc.json[id] = [escalação do Galo, escalação do adversário, gols]). Gols de jogador: lado "galo", tipo sem "contra", jogador diferente de "Não identificado".
- Para jogadores e confrontos, prefira os números que o site mostra (página /jogador/<slug>/ e /adversario/<id>/), que já usam a contagem aceita quando existe.
- Imagem de feed: python3 automacao/arte.py spec.json assets/posts/auto/<nome>.png e publique como post (metadata.instagram.type "post"). Reel: corrida.py e type "reel".
- Sempre olhe a arte pronta (abra o PNG ou 2 a 3 quadros do vídeo) antes de agendar.

## Narração (pedido do dono em 18/12/2026)
- Todo Reel animado (corrida, time em campo, ranking animado, data redonda) sai narrado.
- ORDEM (pedido do dono em 20/12/2026): 1) rascunho completo com a voz genérica (videos/narrar.py, que também gera os tempos das palavras), enviado ao dono como RASCUNHO; 2) ajustes ainda na voz genérica; 3) com o ok dele, voz final no ElevenLabs e novo render com os tempos novos. A voz genérica nunca é publicada nem agendada.
- VOZ FINAL: sempre ElevenLabs (o dono não gosta da voz do edge-tts no vídeo publicado). Voz Marcelo, voice_id DteIEjMXUS22aWAXO1zG, modelo eleven_v4, generations_count 1 (a conta é grátis: 10 mil créditos por mês, cerca de 1 por caractere; conferir account_get_usage antes). Se não houver créditos ou o conector não estiver disponível, NÃO publicar Reel narrado com outra voz: avisar o dono e usar outro formato.
- Passo a passo (daqui não dá para baixar o áudio):
  1. creative_generate_speech com o texto ("galometrics ponto com ponto bê erre" no fim); creative_get_flow_run_status devolve "words" com o tempo de cada palavra.
  2. Salvar em videos/rankings/<spec>.voz-<variante>.json (modelo: artilharias-por-clube.voz-a.json) e renderizar com videos/ranking_narrado.py em assets/reels/base/: sai o vídeo com hino e efeitos, sem voz. Commit, push e esperar o Pages.
  3. creative_attach_reference_file com a URL do vídeo, no mesmo flow.
  4. Nó "sandbox" (modelo eleven_sandbox, entradas clip e voice) que junta: ffmpeg com loudnorm I=-15 na voz, apad, amix duration=first normalize=0, vídeo em copy. O nó devolve download_url (creative_execute_sandbox não devolve).
  5. upload_asset do Buffer com esse download_url e criar o post.
  - Atenção (23/12/2026): não aplicar apad direto na voz num comando separado (gera arquivo infinito e o nó estoura o tempo). Use apad só dentro do filtro do amix e ffmpeg com -nostdin.
- Texto: português falado, frases curtas, gancho na primeira frase (um número ou um nome forte), sem travessões. Chamar o clube de Galo. Nada de "hoje" ou "ontem". Fechar com "Mais números do Galo em galometrics.com.br".
- A narração manda no ritmo: cada barra, jogador ou número entra quando a voz fala dele. O hino instrumental fica baixo por baixo da voz.
- Escudo do Cruzeiro nos vídeos: de cabeça para baixo e em preto e branco (pedido do dono em 19/12/2026; ranking_narrado.py já faz).
- Volume do hino: 0.14 em ranking_narrado.py (o dono pediu mais baixo em 19/12/2026). Não aumentar.
- Média de público: o Galo tem 11 lideranças, contando 1971 (decisão do dono em 19/12/2026, com o aviso "1971 varia conforme a fonte"), mais 2006 na Série B.
- Legenda palavra a palavra na tela (muita gente assiste sem som).
- Pronúncia na voz do ElevenLabs (dono, 22/12/2026): escrever no texto da voz "Zaratcho" (Zaracho) e "Cuêdjo" (Cuello); na legenda da tela, o nome certo.
- Carrossel de história com tema forte (ex.: 9x2, Campeão do Gelo) pode ganhar também uma versão em Reel narrado, com as fotos e escalações do carrossel; postar em outro dia, não no mesmo.
- Reels de desafio continuam sem narração por enquanto; em 30/12/2026, se continuarem abaixo de 1 mil de alcance, testar um episódio narrado.
- Em historico.json, marcar "narrado": true ou false em cada Reel, para comparar.

## Aprender com as métricas
- Collab (informado pelo dono em 18/12/2026): até o time dos artilheiros (14/12/2026) ele mandava convite de collab em todos os posts; de 15/12 em diante, sem collab. O campo "collab" em historico.json marca isso (true = convite enviado; não sabemos se foi aceito em todos). Nunca comparar o alcance de um post com collab com o de um sem: compare só dentro do mesmo grupo. A tabela "Desempenho recente" mistura os dois grupos, então a distância entre os Reels de desafio e os outros posts está exagerada. Posts novos: registrar collab false, a não ser que o dono diga o contrário.
- Em cada execução, leia no Buffer (list_posts com includeMetrics) os posts dos últimos 14 dias e anote em historico.json o alcance, compartilhamentos, salvos, comentários e seguidores de cada um.
- Compare formatos por compartilhamentos e salvos a cada 1.000 de alcance (some os números do grupo e divida pela soma do alcance), além do alcance bruto. Só compare posts com pelo menos 3 dias.
- Toda segunda-feira, atualize a tabela "Desempenho recente" acima com os posts da semana e ajuste o cardápio se um formato ficar 2 semanas seguidas abaixo da metade da média.
- Na mesma rotina de segunda, leia automacao/testes_reels.csv: aplique as regras dos testes fechados (por enquanto, hino de fundo sempre nos rankings animados) e escolha a próxima variável que ainda não foi testada.
- Dê preferência aos formatos que tiveram mais alcance e seguidores nas últimas semanas, sem abandonar a variedade.

## Série "um ano melhor que..." (regras)
- Sempre o mesmo ano e a mesma posição dos dois lados; o jogador do Galo fica à esquerda, em dourado.
- O tom é de brincadeira com orgulho, mas os números precisam ser reais e a comparação tem que fechar a favor do jogador do Galo em pelo menos 2 dos 3 números.
- Números do Galo: da base (ano civil). Números do gringo: pesquise (Transfermarkt, FBref ou ogol) no mesmo recorte, ano civil, todas as competições, e cite a fonte no rodapé da arte.
- Números bons por posição: atacante (gols, assistências, participações por jogo), meia (assistências, gols, jogos), zagueiro (gols, jogos, títulos), goleiro (jogos, jogos sem sofrer gol, títulos).
- Título: "Toda semana um jogador do Galo com um ano melhor que..." e na arte os dois nomes com o ano. Legenda curta e bem-humorada, sem desmerecer o gringo.
- Se não achar números confiáveis do gringo, troque a dupla; nunca invente.

## Carrosséis (python3 automacao/carrossel.py spec.json assets/posts/auto/car-<nome>/)
Modelos prontos em automacao/carrosseis/ (selecao.json, mascote.json, sp.json). Tipos de slide: capa, texto, numeros, ranking, jogo, escalacao, cta. Publicar como post do Instagram com várias imagens (até 10), na ordem 01, 02...
- História do Galo (1 a cada 2 semanas): episódios marcantes contados em 6 a 8 slides, com os jogos e escalações da base. Fatos fora da base só com fonte confiável, citada no rodapé. Ideias: Campeão do Gelo (excursão de 1950), Galo x Seleção 1969, título de 1937, primeiro jogo no Mineirão, Arena MRV, origem do hino, origem das cores e do escudo. Nada de clássico.
- Raio-x por cidade (EM TESTE desde 21/12/2026, Nova Lima saiu às 12h32, pedido do dono: dia sim, dia não por 2 semanas; se o alcance se mantiver, vira diário; se cair abaixo da metade da média dos carrosséis, volta a 1 por semana. Próximas por número de jogos: Sete Lagoas, Uberaba, Uberlândia, Juiz de Fora, Poços de Caldas, Ipatinga, priorizando as pedidas nos comentários): números do Galo na cidade (jogos, V/E/D, aproveitamento, estádios, artilheiros com gol registrado, maiores vitórias, fase recente, maior público) e último slide "Qual cidade você quer ver aqui?". A próxima cidade é a mais pedida nos comentários do último raio-x (leia os comentários pelo Buffer/Instagram quando possível; se não der, siga a ordem: Rio de Janeiro, Porto Alegre, Salvador, Curitiba, Goiânia, Recife, Brasília, Fortaleza). Não fazer raio-x de Belo Horizonte (envolve clássicos).
- Seja honesto com os números ruins: o raio-x mostra o retrospecto como ele é, sem tom de lamento, e destaca as vitórias e os ídolos.

## Regras visuais dos carrosséis (pedido do dono)
- Só texto não rende: todo carrossel precisa de imagem. A capa usa foto (campo "foto", layout igual ao post "Campeões do Gelo": foto em preto e branco em cima, título grande embaixo). Sem foto, use mapa (tipo mapa), escudos (tipo escudos ou "escudos" no tipo jogo) e escudos do Galo da época.
- Fotos ficam em automacao/fotos/ (enviadas pelo dono). Se o tema não tiver foto, deixe o carrossel pronto como rascunho e avise o dono.
- Escudos nunca com fundo branco: se aparecer placa branca em volta, remova antes de usar (a placa da Seleção já foi limpa).
- Raio-x de cidade mineira: sempre com o slide "Onde o Galo jogou" (tipo estadios): nome popular do estádio ou campo, nome oficial, rua e bairro, e número de jogos. Pesquise rua e bairro (Wikipedia, prefeitura, imprensa) e não invente: se não achar, escreva só o nome do campo. Mapa com zoom em Minas ("zoom": "MG").
- Na capa do raio-x, o nome da cidade é o destaque (grande, dourado), não o número de jogos.

- Hulk 2021 x Cristiano Ronaldo 2021 foi refeito e aprovado (15/12/2026). Não repetir o Cristiano Ronaldo: cada semana um craque gringo diferente. A série continua indo como rascunho para o dono aprovar.
- Na série "um ano melhor que...", use o tipo versus do arte.py e só números em que o jogador do Galo ganha (ex.: gols e títulos). Não mostre jogos/partidas: tira o impacto dos números.
- Versão aprovada pelo visual: automacao/versus_recorte.py (jogador do Galo recortado em cores, estourando a moldura; o outro em preto e branco dentro dela). Recortes com rembg (isnet-general-use, que mantém troféus e objetos na mão; u2net_human_seg corta mal) a partir de fotos enviadas pelo dono, guardados em automacao/fotos/recortes/.
- Legenda da série: "Toda semana, um jogador do Galo que teve um ano melhor que um craque lá de fora" (não usar "um ano melhor que..." solto, parece que é sempre contra o mesmo jogador).
- Escalações: nunca numerar de 1 a 11 (parece número de camisa). Só mostrar número se for o da camisa, com fonte (campo "numeros_camisa").
- Posição de jogador: a ficha da base é buscada pelo nome e pode ser de um homônimo de outra época. Confira o período da ficha com o período do jogador antes de usar a posição.

## Quiz dos Desafios (Reel, carro-chefe para levar gente aos jogos do site), pedido do dono em 15/12/2026
- Referência: quiz "isso ou aquilo" em 3 rodadas (cronômetro, revelação com o cartão do certo em dourado e o errado apagado; a 3ª é a "FINAL · O MAIS APERTADO", com diferença de 1 a 4), cartão final "Quantas você acertou?" com os 8 desafios e galometrics.com.br, e volta para o começo em loop.
- Gerar: `python3 automacao/videos/quiz.py automacao/videos/quiz/epNN.json assets/reels/quiz-epNN-<AAAA-MM-DD>.mp4` (~19 s). Conferência: `QUADROS=1.5,4.2,17 python3 ... x.png`.
- Rodadas: tipo "gols" (pergunta QUEM FEZ MAIS GOLS?, é o desafio Mais ou menos), "jogos" (QUEM JOGOU MAIS VEZES?) ou "estreia" (QUEM ESTREOU PRIMEIRO?). Os números saem da página do jogador no site (contagem aceita). Só jogadores conhecidos (de 1970 para cá); alternar o lado do certo; nada de clássico.
- Episódios prontos na fila: automacao/videos/quiz/ep02.json a ep05.json. Ao usar um, confira se os números do site não mudaram (o script imprime cada rodada) e anote em historico.json.
- Frequência: 1 por semana, de preferência no lugar do tapa-buraco. Legenda: desafio para comentar o placar ("Fez quantas? Comenta 3/3") + "Tem 8 desafios novos todo dia no site: galometrics.com.br (link na bio, menu Desafios)".
- Fotos: se existir recorte em automacao/fotos/recortes/<slug>.png para os DOIS jogadores da rodada, o cartão usa a foto; senão, o escudo do Galo da época do jogador.

## Reels dos Desafios: um formato para cada joguinho (exemplos em automacao/videos/desafios/ex-*.json)
`python3 automacao/videos/desafio.py automacao/videos/desafios/<spec>.json assets/reels/<nome>-<AAAA-MM-DD>.mp4` (20 a 30 s, mesma linguagem do quiz: pergunta, cronômetro, revelação, cartão final com o desafio em destaque, loop).
- galodle: grade do Galodle com 3 chutes coloridos e a resposta no fim (verde no lugar, amarelo existe, cinza não tem).
- quem: igual ao Quem é? do site: 3 chutes errados viram linhas coloridas (estreia, gols, jogos com a seta escrita: DEPOIS/ANTES, MAIS/MENOS, e a legenda no topo; posição; nasceu em; veio do), cronômetro e o chute certo todo verde. Spec: jogador + chutes (escolha chutes que deem pistas: mesma posição, mesmo estado, estreia perto).
- carreira (Pela carreira): dicas numeradas, uma de cada vez (2,6 s cada), com a faixa "EM QUAL DICA VOCÊ ACERTOU?". A última dica é sempre "Estreou pelo Galo em" (dá a noção de época). Dicas automáticas: @posicao, @grafico (gols por temporada), @clubes2 (2 clubes sorteados, sem Cruzeiro), @naturalidade, @base, @gols, @jogos, @estreia. Não é o mesmo jogo do Quem é?: lá são chutes com cores, aqui são dicas.
- placar (SUSPENSO: o dono achou o Placar do dia fraco, não fazer Reel dele): contexto do jogo, placar com "?" e revelação com os gols. Escudo do adversário em "escudos" (azul em escudo de clube pode).
- conexoes: um grupo por vez: os 4 nomes já juntos numa linha, cronômetro, e o tema aparece; depois a próxima linha (dourado, laranja, verde, cinza claro).
- impostor: categoria + 10 nomes; na revelação, os números e os impostores em laranja. Tem que ser difícil: impostores logo abaixo do corte (ex.: 90 a 98 gols para "100 gols") e verdadeiros pouco acima. Nome exibido diferente do site: ["Marcelo","Marcelo Oliveira"].
- escalacao: campo com 11 "?" e os nomes aparecendo; posições só ilustrativas, sem número de camisa.
- linha (Linha do tempo de 1908 a 2027): começa só com as âncoras (fundação e temporada 2027); entra uma carta por vez, aparecem os espaços "AQUI?" e a carta cai no lugar certo com o ano. 5 cartas por vídeo, de anos próximos (ex.: 1968 a 1973). A primeira carta entra direto, sem cronômetro (só tem um lugar possível).
- Mais ou menos continua em quiz.py. Em rodada de estreia, o cartão não mostra período nem escudo da época antes da revelação (entregaria a resposta).
- Conferir sempre os números no site antes de usar (os specs de gols/jogos do quiz e do impostor já leem a página do jogador).
- Ajustes depois das primeiras métricas (16/12/2026: menos de 1 mil de alcance e nenhum comentário):
  - Gancho no primeiro segundo: a pergunta já aparece grande no primeiro quadro, com um nome muito conhecido da torcida (Hulk, Reinaldo, Dario, Victor, Ronaldinho, Tardelli). Nada de abertura com logo ou título do desafio.
  - Curto: no máximo 20 s. Se o formato passar disso, cortar rodadas.
  - Pergunta de resposta curta para comentar: "Responde com o número da dica", "Comenta 1 ou 2", "Quem é? Comenta o nome". Evitar pedidos genéricos ("dê seu chute").
  - Legenda com a pergunta na primeira linha e só depois o convite para o site.
  - Pelo menos 1 vez por semana, usar como tema um assunto da semana (jogador que fez gol, aniversário, contratação), que é o que puxa compartilhamento nos outros posts.

- Desafios sem resposta (pedido do dono em 18/12/2026), para puxar comentário:
  - Galodle e Quem é? saem SEM a resposta: `"sem_resposta": true` no spec. O vídeo para depois do cronômetro e fecha com "QUEM É ELE? COMENTA O NOME". Os outros formatos continuam com a resposta. Exceção: o Pela carreira 01 (19/12/2026) saiu sem resposta, a pedido do dono.
  - A resposta não pode aparecer na legenda, na capa nem no título do vídeo no Buffer. Legenda: pergunta na primeira linha e "A resposta sai na legenda do desafio de amanhã".
  - Se o Reel de ontem tiver "sem_resposta": true em historico.json, na legenda do desafio do dia seguinte incluir a linha "Resposta do <jogo> de ontem: <nome>" (conferir em historico.json; se aquele Reel não foi publicado, não dar a resposta).
  - Em historico.json, anotar "sem_resposta": true ou false em cada Reel de desafio. Em 30/12/2026, comparar comentários e alcance dos dois tipos.

## Linha do tempo: plano (pedido do dono em 15/12/2026)
1. Começa com jogadores e técnicos (estreia no Galo, fonte: data/galo.json, jogadores[].primeiro e tecnicos[].primeiro). 4 itens por vídeo, pelo menos 2 épocas misturadas, nunca dois do mesmo ano.
   Ideias: ídolos de cada década (Reinaldo, Éder, Marques, Tardelli); técnicos campeões (Telê, Procópio, Levir, Cuca); camisas 10; goleiros (Kafunga, João Leite, Victor, Everson); estrangeiros (Cazares, Pratto, Vargas, Zaracho).
2. Depois, camisas do Galo: já estão padronizadas em automacao/fotos/camisas/<ano>-<tipo>.webp (21/12/2026, 224 camisas do dono: fundo transparente, 1080x1080, mesma escala e base alinhada; as de REVISAR.txt não usar até ter foto melhor). Camisa nova: python3 automacao/ferramentas/camisas.py <fotos> <saída> --mockup (precisa de pip install "rembg[cpu]"). Rosto de jogador: python3 automacao/ferramentas/rostos.py <fotos> <saída> (rosto sempre no mesmo lugar e tamanho, PNG transparente e versão em círculo; foto de frente funciona, de perfil ou antiga revisar). Cada item do spec usa "imagem": "automacao/fotos/camisas/<arquivo>" e "ano" da camisa; fonte do ano no rodapé da legenda. Também dá para usar as camisas no Mais ou menos ("Qual camisa é mais antiga?").
3. Outras linhas: estádios (Antônio Carlos, Independência, Mineirão, Arena MRV), títulos, escudos (escudos/galo/ já tem todas as épocas).

## Ritmo e marca (pedidos do dono em 15/12/2026)
- Escudo do Galo em TODOS os Reels, dentro da pílula do topo (pill() em desafio_lib.py) e no cartão final. Não colocar nada acima da pílula: o Instagram cobre o topo da tela. É sobre o Galo.
- Dar tempo de palpitar: cronômetro de 5 s (TIMER em desafio_lib.py) e, durante ele, a faixa dourada "DÊ SEU CHUTE NOS COMENTÁRIOS" no lugar do rodapé. Só depois vem a resposta.
- Linha do tempo como joguinho do site (1908 a 2027, uma carta por vez, sem fim, com limite de erros): ideia do dono, ainda não existe no site. Já existe no site desde 15/12/2026 (desafio "linha", no lugar do Placar do dia).

- Mais ou menos: a final "o mais apertado" não pode ser um número famoso (Hulk x Guilherme a galera já sabe). Prefira duplas improváveis com 1 gol de diferença (ex.: Leonardo Silva 36 x Ricardo Oliveira 37).
- Site: no Pela carreira, a 4ª pista virou "Também jogou no" com 2 clubes sorteados do dia (sem Cruzeiro); quando a ficha não tem 2 clubes, continua o técnico com quem mais jogou.

## Linha do tempo como jogo do site (ideia do dono, 15/12/2026, ainda não construído)
- 1908 a 2027, uma carta por vez, sem fim, até errar 3 vezes (vidas). Cartas: estreias de jogadores marcantes e de técnicos (80+ jogos), títulos, viradas (perdia por 2+ e venceu, jogo oficial), goleadas de 5+ no Brasileirão e nas copas sul-americanas, 100º gol (só quando a base bate com a contagem aceita), estádios, Galo x Seleção. Sorteio: jogador 45%, fatos 45%, técnico 10%. Sem presidentes por enquanto (pouco conhecidos).
- Dificuldade crescente: as primeiras cartas vêm de épocas bem distantes (fácil achar o espaço); a cada acerto, o sorteio passa a preferir cartas que caem entre anos já ocupados e cada vez mais perto deles. Cartas do mesmo ano se ordenam pelo mês (cada carta guarda a data completa; a linha mostra mês e ano quando há empate no ano). Só no mesmo mês e ano vale dos dois lados.
- Cada carta tem que ser de um fato só, sem ambiguidade: nada de "Galo campeão brasileiro" (1937, 1971 ou 2021?). Identifique pelo jogo ou pelo herói ("Galo campeão brasileiro com gol do Dadá", "Botafogo 0 x 1 Galo"). Nunca "primeiro título brasileiro" nem "primeiro Brasileirão": a torcida conta 1937 e vai ler como desprezo ao título.
- No Reel pode ser o contrário: cartas de anos próximos desde o começo, para render discussão.

## Voa, Galo! (antes "Fala, Massa!", renomeado em 19/12/2026 porque já existe um portal com esse nome; desafio novo, 19/12/2026, inspirado no Wonderhop)
- Perguntas específicas (pedido do dono, 19/12/2026): nada de "jogou pelo Galo" ou "fez gol fora de casa". Cada pergunta é um recorte com 12 a 110 respostas certas na base: Brasileirão/Libertadores/Copa do Brasil de um ano, gol pelo Galo num ano, estreia num ano, gol contra um rival, gol num estádio, jogou ao lado de um ídolo, clássico contra o Cruzeiro numa década, gol de falta, gol em final. Uma por família; no máximo 2 perguntas de um ano específico (Brasileirão, Libertadores, Copa do Brasil, gols ou estreia num ano), sempre de 2003 para cá; perguntas de década a partir dos anos 70; carreira só com clubes grandes; e toda pergunta precisa de pelo menos 6 respostas conhecidas (100+ jogos, ou 20+ jogos depois de 2008). Dono achou difíceis demais: "passou pelo Villa Nova antes", "estreou em 1988", "gol em 1975".
- Dois modos por dia (pedido do dono, 19/12/2026): FÁCIL em #desafio-voagalo (as regras acima) e DIFÍCIL em #desafio-voagalo-dificil (o que o fácil deixa de fora: anos de 1950 a 2002, clubes menores como Villa Nova e Ipatinga, ídolos antigos). Estados separados (jd.voagalo e jd.voagalo_d) e respostas da torcida separadas (dia e dia+'d').
- Perguntas de carreira (Galo e outro clube, passou pelo clube antes de chegar ao Galo, foi para o clube depois, jogou num país) saem das fichas do Canto do Galo (bios.jogadores.clubes, "ATLÉTICO" marca as passagens). Toda rodada tem uma. Não usar escalações do adversário para isso: dá homônimos errados.
- No site: #desafio-voagalo. 7 perguntas por dia ("Cite um jogador que fez gol na Copa do Brasil"), 30 s cada, até 100 pontos. Modos: MASSA (vale a resposta mais comum), RAIZ (a mais rara, desde que esteja certa), ANTIGO e RECENTE (estreia pelo Galo).
- Nota: pela base no começo (MASSA = mais gols ou jogos na categoria; RAIZ = menos); quando a pergunta do dia junta 25 respostas da torcida, MASSA e RAIZ passam a usar a porcentagem de quem respondeu igual (decisão do dono: "os dois juntos"). As respostas ficam em votos/<aparelho>.fm e rankuser/<uid>.fm.
- Sem Reel próprio (decisão do dono em 19/12/2026: esse formato "explicação, cite um..." já existe muito por aí; funciona melhor como animação no site). A revelação no site sobe as respostas uma a uma.
- No máximo um Reel de desafio/quiz por dia no feed (dono, 21/12/2026): se o dia já tem Escalação, Impostor etc., o Voa, Galo! vai para outro dia.
- Reel do RAIZ (dono, 21/12/2026): raiz é quem quase ninguém citaria. O maior artilheiro ou um ídolo nunca fica no topo, mesmo sendo antigo; o topo é um jogador que a torcida conhece, de preferência do fim dos anos 90 ou começo dos 2000, mas que é raro naquele recorte (ex.: Euller, 168 jogos e só 1 gol no Cruzeiro). Nada de nome totalmente desconhecido no topo.
- Um modo por vez: começou com RAIZ (FM_MODO_DIA em app.js). Os modos MASSA, ANTIGO e RECENTE estão prontos para usar depois.
