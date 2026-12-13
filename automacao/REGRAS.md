# Instagram da Galo Metrics: regras da automação

Leia tudo antes de criar qualquer post. Estas regras foram definidas pelo dono da página.

## Ritmo
- Um post a cada 2 dias, no horário de pico: 19h30 (horário de Brasília). Em fim de semana, 12h30.
- Em dia de jogo do Galo, não publicar durante a partida. Prefira 3 horas antes do jogo (pré-jogo) ou a manhã seguinte.
- O plano gratuito do Buffer permite no máximo 10 posts agendados ao mesmo tempo.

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
- Nunca usar azul em nenhuma arte.
- Visual: fundo preto, títulos condensados, detalhes dourados, sem faixa listrada no topo, galometrics.com.br no rodapé.
- Legenda curta: gancho de uma frase, 2 ou 3 frases com os números, uma pergunta para comentar, "galometrics.com.br (link na bio)", 3 a 5 hashtags.
- Números: os da base. Quando o número aceito (data/aceitos.json, ou o que o site mostra) for diferente, cite o aceito na legenda. Ex.: Reinaldo tem 255 gols pela contagem aceita (251 na base de jogos).

## Formatos
- Gráfico de barras animado (Reel): `python3 automacao/corrida.py <tema> <saida.mp4>`. Temas em automacao/temas.json. Pode criar temas novos no mesmo formato (gols, jogos, vitorias_tecnico; filtros por grupo, estádio ou ano).
- Não repetir o mesmo tema em menos de 30 dias (ver automacao/historico.json).

## Collab (VamuGalo e CamisaDoze)
- Os Reels são feitos em collab com as páginas VamuGalo e CamisaDoze, que já aceitam. O dono envia o convite de colaborador pelo app do Instagram, porque o Buffer não faz isso.
- Por isso, todo Reel vai para o Buffer com schedulingType "notification" (lembrete): no horário marcado, o Buffer avisa o dono no celular e ele publica pelo app, marcando os colaboradores. Nunca use "automatic" para Reels.
- No início da legenda, não mencione a collab (o Instagram já mostra os perfis). No resumo final da execução, lembre o dono de convidar VamuGalo e CamisaDoze.

## Publicação
1. Gerar o vídeo e salvar em assets/reels/<tema>-<AAAA-MM-DD>.mp4; commit e push na branch main do repositório GaloMetrics/galo-metrics.
2. Esperar o GitHub Pages publicar (1 a 3 minutos) e conferir que https://galometrics.com.br/assets/reels/<arquivo> responde.
3. No Buffer (organização "My organization", canal Instagram "galometrics"), fazer upload_asset pela URL pública e criar o post como Reel (shouldShareToFeed true), com schedulingType notification e customScheduled no horário de pico, ou saveToDraft nos casos da lista "Nunca publicar sozinho".
4. Registrar em automacao/historico.json: data, tema, horário, status, id do post no Buffer. Commit e push.
