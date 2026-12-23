# Instagram da Galo Metrics: regras da automação

Leia tudo antes de criar qualquer post. Estas regras foram definidas pelo dono da página.

## Ritmo
- Um post a cada 2 dias, no horário de pico: 19h30 (horário de Brasília). Em fim de semana, 12h30.
- Em dia de jogo do Galo, não publicar durante a partida. Prefira 3 horas antes do jogo (pré-jogo) ou a manhã seguinte.
- O plano gratuito do Buffer permite no máximo 10 posts agendados ao mesmo tempo.

## Reel diário dos Desafios (pedido do dono em 15/12/2026)
- Todo dia, às 10h00 (horário de Brasília), um Reel de desafio, publicado direto (schedulingType automatic). Além do post normal de 2 em 2 dias.
- Revezar os formatos nesta ordem: Mais ou menos (quiz.py), Galodle, Quem é?, Pela carreira, Conexões, Impostor, Escalação, Linha do tempo (desafio.py). Placar do dia não entra.
- A rotina da manhã já deixa o Reel do DIA SEGUINTE agendado para 10h00 (assim não corre contra o relógio). Conteúdo novo a cada vez, seguindo FORMATOS.md; registrar em historico.json com formato "reel desafio: <jogo>".
- Primeiro episódio de cada formato: usar o exemplo já revisado pelo dono (automacao/videos/desafios/ex-<jogo>.json) e marcar em historico.json "desafios_reels.exemplos_usados". Depois, conteúdo novo.
- Galodle e Quem é? saem sem a resposta no vídeo ("sem_resposta": true); a resposta vai na legenda do desafio do dia seguinte. Detalhes em FORMATOS.md, "Desafios sem resposta".
- Seguir os ajustes de 16/12/2026 em FORMATOS.md (seção "Reels dos Desafios"): gancho no primeiro segundo, até 20 s, pergunta de resposta curta. Em 30/12/2026, comparar o alcance médio dos Reels de desafio com o dos outros posts sem collab (de 15/12/2026 em diante) e avisar o dono no resumo.
- Limite do Buffer gratuito: 10 agendados ao mesmo tempo. Se estiver cheio, o Reel de desafio tem prioridade sobre posts normais marcados para depois de 7 dias (que podem esperar).

## Reels de teste (pedido do dono em 19/12/2026)
- Todo dia, criar variantes de um Reel para testar (com e sem música, gancho diferente etc.) e publicar como Reel de teste do Instagram: no Buffer, metadata.instagram.trialReelGraduationStrategy "manual" (aparece primeiro para quem não segue; o dono decide se libera para os seguidores). Sem collab.
- Mudar uma coisa só por vez, com a mesma legenda e horários próximos. Ferramenta: automacao/videos/ranking_narrado.py.
- Resultados em automacao/testes_reels.csv (uma linha por teste fechado). Toda segunda, o monitoramento lê esse CSV antes de montar os testes da semana e não repete variável já fechada.
- Teste fechado em 21/12/2026: com hino venceu sem hino (3.041 x 1.967 plays, 115 x 57 curtidas, 8 x 1 comentários). REGRA: rankings animados sempre com o hino de fundo. Não fazer mais variante sem hino. Próximas variáveis, uma por vez e sempre com hino: gancho (variante c) e depois duração.
- Respeitar o limite de 10 agendados: o Reel de desafio tem prioridade, e os testes ocupam as vagas que sobrarem. Fila em historico.json, "reels_teste"; marcar "teste", "variante" e "diferenca" em cada post.
- Não comparar o alcance de um Reel de teste com o de um post normal: só entre variantes do mesmo tema.

## Stories diários (briefing do dono em 19/12/2026: Stories são o funil para o site)
- Todo dia, 3 Stories (no máximo 5) para o dono postar entre 18h30 e 20h. Se faltar tempo, corta o feed, não os Stories. NADA é publicado sem aprovação do dono: os Stories são entregues prontos, ele aprova e posta (os stickers de enquete, link e contagem só existem no app do Instagram).
- Story 1, enquete (fixo): pergunta binária ligada ao Reel de desafio do dia (ou ao tema do dia), com 2 opções para o sticker de enquete.
- Story 2, resposta + link (fixo): a resposta do desafio de ontem com o número (nome e número, não só o nome) e um link para uma página ESPECÍFICA do site (jogador, desafio, dossiê), nunca só a home. Texto do link: "Jogue os desafios de hoje" ou o nome da página. Número aceito (data/aceitos.json) quando houver, com o da base no rodapé.
- Story 3, chamada (fixo): se teve post no feed, compartilhar o post no Story (pelo próprio app) com uma frase de provocação e uma pergunta binária; se não teve, "número do dia" (template numero).
- Variáveis: véspera de episódio de história animada (template episodio + sticker de contagem regressiva), ranking cego (caixa de perguntas), fim de semana (retrospectiva da semana + chamada para os desafios).
- Gerar: `python3 automacao/stories.py <spec.json> <saida.png>` (tipos enquete, resposta, numero, episodio; zonas seguras já respeitadas: nada acima de y=270 nem abaixo de y=1640). Specs e PNGs em automacao/stories/<data>/ e cópia em assets/stories/<data>/ (URL pública para o dono abrir no celular).
- Entregar junto: texto de cada sticker (pergunta e 2 opções da enquete; URL e texto do link) num arquivo automacao/stories/<data>/LEIAME.txt, e listar tudo no resumo da rotina.
- Medir na segunda (resumo semanal): views por Story, conclusão do Story 1 ao 3, votos na enquete, cliques no link (meta: passar de 28 cliques de bio por mês). Se a enquete ficar abaixo de 20 votos por dia por 7 dias seguidos, mudar o formato da pergunta.

## Notícias
- Antes de decidir o post, pesquise as notícias do Galo dos últimos 2 dias (jogos, contratações, marcos, aniversários de ídolos, datas históricas).
- Se houver algo especial (jogo grande, marco histórico, contratação de peso, aniversário redondo), o post do dia deve falar disso, mesmo fora do dia normal.
- Se surgir algo especial num dia sem post, pode criar um post extra.

## Nunca publicar sozinho (sempre como RASCUNHO no Buffer, para o dono aprovar)
- Homenagens, falecimentos, lutos, temas tristes.
- Qualquer coisa sobre o 9 a 2 de 1927 (nada que tire a credibilidade do jogo).
- Qualquer coisa polêmica, política ou sobre arbitragem.

## Não usar nos posts automáticos
- Números do clássico contra o Cruzeiro (retrospecto, rankings só de clássicos, séries de clássicos). A base não tem 100% desses jogos.

## Estilo
- Chamar o clube de "Galo" (não "Atlético"). Pode usar #AtléticoMineiro nas hashtags.
- Nomes de clubes como se fala: "América Mineiro", "Athletico", "Vasco".
- Nunca usar travessão (—). Use vírgula ou dois-pontos.
- Nunca usar azul em nenhuma arte (exceção: escudos de clubes podem aparecer com as cores deles, inclusive azul).
- Visual: fundo preto, títulos condensados, detalhes dourados, sem faixa listrada no topo, galometrics.com.br no rodapé.
- Legenda curta: gancho de uma frase, 2 ou 3 frases com os números, uma pergunta para comentar, "galometrics.com.br (link na bio)", 3 a 5 hashtags.
- Números: os da base. Quando o número aceito (data/aceitos.json, ou o que o site mostra) for diferente, cite o aceito na legenda. Ex.: Reinaldo tem 255 gols pela contagem aceita (251 na base de jogos).

## Formatos
- Leia automacao/FORMATOS.md: ele tem o cardápio de formatos, o que funcionou e como montar cada um.
- Arte estática de feed: `python3 automacao/arte.py <spec.json> <saida.png>` (tipos ranking, numeros, comparativo, texto).
- Gráfico de barras animado (Reel): `python3 automacao/corrida.py <tema> <saida.mp4>`. Temas em automacao/temas.json. Pode criar temas novos no mesmo formato (gols, jogos, vitorias_tecnico; filtros por grupo, estádio ou ano).
- Todo Reel animado sai narrado (ver "Narração" em FORMATOS.md): faça primeiro o vídeo completo com a voz genérica (videos/narrar.py), marque como RASCUNHO e mande ao dono; só depois do ok dele no texto e na animação gere a voz final no ElevenLabs, voz Marcelo, para não gastar créditos à toa. Nunca publicar nem agendar com a voz genérica. Ao trocar a voz, reajuste o tempo das cenas às palavras novas, e junte ao vídeo com o hino baixo por baixo; marque "narrado" em historico.json.
- Não repetir o mesmo tema em menos de 30 dias (ver automacao/historico.json).

## Collab
- Publicar direto pelo Buffer (schedulingType "automatic"). O dono convida VamuGalo ou CamisaDoze como colaboradores por conta própria, quando achar que faz sentido.

## Publicação
1. Gerar o vídeo em assets/reels/<tema>-<AAAA-MM-DD>.mp4 ou a imagem em assets/posts/auto/<nome>-<AAAA-MM-DD>.png; commit e push na branch main do repositório GaloMetrics/galo-metrics.
2. Esperar o GitHub Pages publicar (1 a 3 minutos) e conferir que https://galometrics.com.br/assets/reels/<arquivo> responde.
3. No Buffer (organização "My organization", canal Instagram "galometrics"), fazer upload_asset pela URL pública e criar o post como Reel (shouldShareToFeed true), com schedulingType automatic e customScheduled no horário de pico, ou saveToDraft nos casos da lista "Nunca publicar sozinho".
4. Registrar em automacao/historico.json: data, tema, horário, status, id do post no Buffer. Commit e push.

## Perguntas da busca (rotina diária, desde 23/12/2026)
- Rodar python3 automacao/ferramentas/perguntas_dia.py (lê o dia anterior da coleção pública "perguntas").
- Agrupar as SEM RESPOSTA e as com 👎. Para cada uma, abrir #pergunte?q=... no site local e ver o que sai.
- Corrigir e publicar sozinho só o que é seguro: apelido, grafia, sinônimo ou palavra-chave que a busca não reconhece (ex.: "R10" para Ronaldinho, "artilheiro" = mais gols). Antes de publicar, rodar as 30 perguntas mais feitas dos últimos 7 dias e conferir que a resposta não mudou para pior.
- Pedido de função nova, resposta errada que mexe na lógica da busca ou dado que falta na base: não mexer; listar no resumo para o dono aprovar.
- Pergunta ofensiva, spam ou sem relação com o Galo: ignorar.
- Resumo curto ao dono: quantas perguntas, o que foi corrigido (pergunta antes/depois) e o que espera aprovação.
