# Reels de teste (pedido do dono em 19/12/2026)
- Todo dia, criar variantes de um Reel para testar (com e sem música, gancho diferente etc.) e publicar como Reel de teste do Instagram: no Buffer, metadata.instagram.trialReelGraduationStrategy "manual" (aparece primeiro para quem não segue; o dono decide se libera para os seguidores). Sem collab.
- Mudar uma coisa só por vez, com a mesma legenda e horários próximos. Ferramenta: automacao/videos/ranking_narrado.py.
- Resultados em automacao/testes_reels.csv (uma linha por teste fechado). Toda segunda, o monitoramento lê esse CSV antes de montar os testes da semana e não repete variável já fechada.
- Teste fechado em 21/12/2026: com hino venceu sem hino (3.041 x 1.967 plays, 115 x 57 curtidas, 8 x 1 comentários). REGRA: rankings animados sempre com o hino de fundo. Não fazer mais variante sem hino. Próximas variáveis, uma por vez e sempre com hino: gancho (variante c) e depois duração.
- Respeitar o limite de 10 agendados: o Reel de desafio tem prioridade, e os testes ocupam as vagas que sobrarem. Fila em historico.json, "reels_teste"; marcar "teste", "variante" e "diferenca" em cada post.
- Não comparar o alcance de um Reel de teste com o de um post normal: só entre variantes do mesmo tema.
