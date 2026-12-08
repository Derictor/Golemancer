# Thea 2 — Recrutamento único e repetição (08/12/2026)

## ANTES
- Fantastic Creatures Plus: 24 encontros selvagens nas fases filhote, jovem e adulta. Possuem filtros de elegibilidade e chance, mas não foi medida frequência real em 50+ turnos.
- Yuri, Black Drs, Derictor e Helden já usam marcador global TAG-*_UNIQUE_RECRUITED e busca dos grupos dos jogadores para impedir duas cópias vivas.
- Nos quatro scripts de recrutamento, IsAvailable não conferia GameInstance null; a ação final fazia lock(game) sem validação; a atribuição da recompensa não confirmava explicitamente o ownerID da expedição.

## AGORA — branch fix/unique-recruitment-safety-20261208
- Os quatro scripts agora não executam a recompensa se game/data não existem.
- Recompensa só acontece se group.ownerID == data.GetMainPlayerID().
- IsAvailable trata ausência do game antes de consultar atributos globais e grupos.
- Marcadores globais e callbacks de filtro/recompensa estão presentes em XML; nenhuma chance de RNG ou turno mínimo foi alterado.
- Cópias de segurança no laboratório unique_recruitment_safety; versões no GitHub separadas de main.
- O mod de criaturas não foi limitado a uma unidade por espécie: reprodução e recrutamento futuro devem continuar possíveis.

## DEPOIS
1. Testar scripts compilados no carregamento e reproduzir um encontro de cada protagonista em campanha descartável.
2. Verificar em multiplayer recompensa apenas ao jogador responsável; testar dois jogadores tentando recrutar simultaneamente.
3. Confirmar que personagens escolhidos nas cartas iniciais nunca reaparecem após morte ou saída da expedição. A verificação atual só cobre marcador já definido ou personagem presente nos grupos — isto pode ser insuficiente para unicidade vitalícia da campanha.
4. Investigar se os filtros FRA_FCP_RareAdult/FRA_FCP_RareJuvenile são reavaliados no mesmo turno: 10/17% são por chamada elegível, não probabilidades diárias comprovadas.
5. Coletar contagens reais por espécie e turno em uma ou mais campanhas temporárias antes de ajustar cooldown ou limitar repetições.
6. Os ritos controlados pelo jogador e a criação de filhotes permanecem fora da rolagem aleatória de encontro selvagem.

## Condições de segurança
- Não alterar saves existentes. Não instalar um filtro de limite permanente por espécie sem prova de impacto.
- Não modificar deuses, sete slots de cartas nem lógica de combate em cartas.
- Testar em branch isolada e manter backup SHA-256 de cada arquivo alterado.
