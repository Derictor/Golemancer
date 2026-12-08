# Estado do projeto — Golemancer

Data da revisão: 2026-12-08

## ANTES
Forja em etapas experimental instalada; imagens de eventos regeneradas, 20 carcaças e 3 núcleos. Quatro sub-raças referenciavam rostos gráficos não cadastrados.

## AGORA
Checkpoint remoto de 27 arquivos; criadas quatro associações provisórias de imagem para Estalo, Terra Viva, Fantasma de Forge e Gêmeo, todas usando PNGs existentes. Nenhum caminho de imagem ausente na auditoria.

## DEPOIS
Substituir os quatro placeholders por artes próprias, testar a montagem de um golem T1 real; corrigir a descendência, cujas tags e fluxo de conclusão seguem incompletos. Mais adiante modelos 3D verdadeiros e Idle/Walk por família.

## Regras permanentes
- Preservar saves; testar só em campanha descartável.
- Antes de editar: fazer inventário, conferir diferença com o checkpoint e guardar backup.
- Depois de editar: verificar XML, caminhos, modelos, imagens, conteúdo versionado e logs.
- Alterações de mapa 3D = repouso, movimento e reações; habilidades/som de combate = interface de cartas.
- Publicar mudanças em branches experimentais primeiro, nunca afirmar integração in-game sem teste real.
- Encerrar Thea 2 após os testes, deixando o executável fechado.

## Teste real do motor em 08/12/2026
- ANTES: carregamento do jogo gerava 3 erros críticos, começando por XML inválido para enum `LogicGroupHint` (`G_CHOQUE` e outros grupos inventados em `YM_ForjaViva.xml`). O erro de localização era consequência da falha de carregar a aventura.
- CORREÇÃO: enum lido diretamente de `Assembly-CSharp.dll`: valores `None, G1, G2, G3, G4, G5, G6, G7, G8`. Reescrito agrupamento dos 20 resultados com G1..G8, dividindo T3 em duas páginas (5+4). Validação de 27 nós, 20 filtros, 20 saídas e todos os destinos concluída.
- RETESTE CONCLUÍDO: menu carregado após a correção; log final 0 erros e 0 avisos Warning. O relatório está em auditoria/GameLog_RETEST_FORJA_OK_20261208.txt; processo encerrado.
- AINDA PENDENTE: testar o ritual em campanha descartável, o consumo real da carcaça/núcleo, os ciclos 3D no mapa e os filtros de ItemCargo, que só alertaram na reconstrução do cache anterior.
