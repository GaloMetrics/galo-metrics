# Formatos de post da Galo Metrics

Base: análise dos 50 últimos posts da página (métricas do Buffer, dez/2026) e referências de perfis de estatística (Opta/Stats Perform, OptaJoe, perfis de dados brasileiros).

## O que mais funcionou na própria página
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
| Gráfico animado (Reel) | corrida.py + temas.json | 1 por semana | qualquer semana |
| Série "Toda semana um jogador do Galo com um ano melhor que...": temporada de um jogador do Galo x a mesma temporada de um craque gringo da mesma posição (ex.: Réver 2013 x Sergio Ramos 2013, Cazares 2018 x Modric 2018) | arte.py tipo comparativo | 1 por semana | fixo, mesmo dia da semana |
| Ranking top 10 (viradas, goleadas, artilheiros por competição ou estádio, jogos sem sofrer gol, mais jogos) | arte.py tipo ranking | 1 por semana | qualquer semana |
| Pré-jogo (retrospecto contra o adversário, artilheiros do Galo no confronto, marcos à vista) | arte.py tipo numeros ou ranking | extra | dia de jogo, 3 horas antes; nunca contra o Cruzeiro |
| Pós-jogo com marco (chegou a 100 jogos, sequência, recorde) | arte.py tipo numeros | extra | manhã seguinte ao jogo |
| Neste dia na história / aniversário de ídolo | arte.py tipo numeros ou texto | quando houver data redonda | no dia |
| Curiosidade "Você sabia?" | arte.py tipo texto | tapa-buraco | semana sem assunto |
| Assunto quente com número | arte.py (qualquer tipo) | quando aparecer | rápido, no mesmo dia; polêmica vai como rascunho |
| Datas temáticas (Páscoa, Dia do Goleiro 26/04, Natal, aniversário do clube 25/03) | arte.py | na data | no dia |

## Como montar cada post
- Calcule os números com Python direto de data/galo.json + data/esc.json (escalações e gols por jogo; esc.json[id] = [escalação do Galo, escalação do adversário, gols]). Gols de jogador: lado "galo", tipo sem "contra", jogador diferente de "Não identificado".
- Para jogadores e confrontos, prefira os números que o site mostra (página /jogador/<slug>/ e /adversario/<id>/), que já usam a contagem aceita quando existe.
- Imagem de feed: python3 automacao/arte.py spec.json assets/posts/auto/<nome>.png e publique como post (metadata.instagram.type "post"). Reel: corrida.py e type "reel".
- Sempre olhe a arte pronta (abra o PNG ou 2 a 3 quadros do vídeo) antes de agendar.

## Aprender com as métricas
- Em cada execução, leia no Buffer (list_posts com includeMetrics) os posts dos últimos 14 dias e anote em historico.json o alcance, compartilhamentos e seguidores de cada um.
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
- Raio-x por cidade (1 a cada 2 semanas): números do Galo na cidade (jogos, V/E/D, aproveitamento, estádios, artilheiros com gol registrado, maiores vitórias, fase recente, maior público) e último slide "Qual cidade você quer ver aqui?". A próxima cidade é a mais pedida nos comentários do último raio-x (leia os comentários pelo Buffer/Instagram quando possível; se não der, siga a ordem: Rio de Janeiro, Porto Alegre, Salvador, Curitiba, Goiânia, Recife, Brasília, Fortaleza). Não fazer raio-x de Belo Horizonte (envolve clássicos).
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

## Linha do tempo: plano (pedido do dono em 15/12/2026)
1. Começa com jogadores e técnicos (estreia no Galo, fonte: data/galo.json, jogadores[].primeiro e tecnicos[].primeiro). 4 itens por vídeo, pelo menos 2 épocas misturadas, nunca dois do mesmo ano.
   Ideias: ídolos de cada década (Reinaldo, Éder, Marques, Tardelli); técnicos campeões (Telê, Procópio, Levir, Cuca); camisas 10; goleiros (Kafunga, João Leite, Victor, Everson); estrangeiros (Cazares, Pratto, Vargas, Zaracho).
2. Depois, camisas do Galo: o dono manda as fotos em automacao/fotos/camisas/ (fundo liso ou recortado, uma por arquivo, nome com o ano: 1971-titular.png). Cada item do spec usa "imagem": "automacao/fotos/camisas/<arquivo>" e "ano" da camisa; fonte do ano no rodapé da legenda. Também dá para usar as camisas no Mais ou menos ("Qual camisa é mais antiga?").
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
