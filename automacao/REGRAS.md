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
- Mudar uma coisa só por vez, com a mesma legenda e horários próximos. Ferramenta: automacao/videos/ranking_narrado.py (variantes a = com hino, b = sem hino, c = outro gancho).
- Respeitar o limite de 10 agendados: o Reel de desafio tem prioridade, e os testes ocupam as vagas que sobrarem. Fila em historico.json, "reels_teste"; marcar "teste", "variante" e "diferenca" em cada post.
- Não comparar o alcance de um Reel de teste com o de um post normal: só entre variantes do mesmo tema.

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
- Todo Reel animado sai narrado (ver "Narração" em FORMATOS.md): gere a voz no ElevenLabs, voz Marcelo, nunca com narrar.py, e junte ao vídeo com o hino baixo por baixo; marque "narrado" em historico.json.
- Não repetir o mesmo tema em menos de 30 dias (ver automacao/historico.json).

## Collab
- Publicar direto pelo Buffer (schedulingType "automatic"). O dono convida VamuGalo ou CamisaDoze como colaboradores por conta própria, quando achar que faz sentido.

## Publicação
1. Gerar o vídeo em assets/reels/<tema>-<AAAA-MM-DD>.mp4 ou a imagem em assets/posts/auto/<nome>-<AAAA-MM-DD>.png; commit e push na branch main do repositório GaloMetrics/galo-metrics.
2. Esperar o GitHub Pages publicar (1 a 3 minutos) e conferir que https://galometrics.com.br/assets/reels/<arquivo> responde.
3. No Buffer (organização "My organization", canal Instagram "galometrics"), fazer upload_asset pela URL pública e criar o post como Reel (shouldShareToFeed true), com schedulingType automatic e customScheduled no horário de pico, ou saveToDraft nos casos da lista "Nunca publicar sozinho".
4. Registrar em automacao/historico.json: data, tema, horário, status, id do post no Buffer. Commit e push.
