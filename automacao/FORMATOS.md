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
| Série "Um ano melhor do que você imagina": jogador atual x temporada de um ídolo, com os mesmos números | arte.py tipo comparativo | 1 por semana | fixo, mesmo dia da semana |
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
