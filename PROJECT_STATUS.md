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


## Balanceamento dos eventos e cartas iniciais — 2026-12-08
### ANTES
Yuri tinha carta inicial de custo 3 e domínio Magia, apesar da maior ligação temática à forja. Recrutamento casual usa chance de 25% após o turno mínimo 22.
### AGORA (candidato)
Carta Yuri UnlockCost=8, UseCost=4, domínio Luz (Svarog). Recrutamento por evento permanece possível, mas a rolagem passa a 13%, preservando limite mínimo 22. O evento de Forja Viva para criação manual NÃO recebeu sorteio aleatório.
### DEPOIS
Validar custo/cartas na criação, evento de Yuri e consumo de componentes dos golens; os ritos manuais devem continuar acessíveis quando possuírem materiais.


### Ajuste do custo de desbloqueio (conferência visual)
- God Points observados no perfil: 2. Yuri passa a UnlockCost 2 e UseCost 4, domínio Luz. A alteração da chance de encontro (13%, desde o turno 22) permanece.
- Teste da carta por Svarog ainda pendente.


### QA visual — seleção dos sete espaços e raridade (08/12/2026)
- Carregamento real até menu: 0 erros `[Error]`; 13 avisos conhecidos relacionados principalmente a filtros de `ItemCargo` vazios na reconstrução do cache e mensagens de eventos temporais. Log preservado em `auditoria/eventos_iniciais_20261208/GameLog_UI_FINAL_20261208.txt`.
- Nyia: cartas originais FCP de filhote apareceram com custo 2/3 e nome PT-BR; Sandman apareceu bloqueado até desbloqueio por 2 pontos, domínio Intelecto, com custo de uso 4. Cartas do Vampiro exibiram custo de uso 5.
- Svarog: a página 2 de cartas mostrou Yuri (Luz, uso 4, desbloqueio 2) e Helden (Turbulência, uso 3, desbloqueio 1), com disponibilidade condicionada ao gasto voluntário de Pontos Divinos.
- Observação de UX: seleção previamente preenchida com custos antigos mostrou 11/7 e Next bloqueado. Usar Auto-select recalculou para 7/7 e liberou Next; Svarog iniciou 0/7. Reavaliar auto-seleção na troca de deuses/perfis. Não alterar automaticamente o perfil/divindade.
- Não se iniciou campanha. Não se gastaram Pontos Divinos. Saves existentes não foram abertos. Jogo fechado após QA.
- Permanecem SEM TESTE: frequência empírica em turnos reais, chance por evento no gerador de mapas, eventual repetição no cooperativo, consumo/recompensa das escolhas. A filtragem de chances está verificada estaticamente e sem erro de carga, mas não comprova distribuição temporal de longo prazo.

## Checkpoint — seguranca de recrutamento unico (08/12/2026)
- ANTES: IsAvailable sem guarda de game, lock(game) sem null e entrega sem checagem explicita de ownerID.
- AGORA: null guards e verificacao da expedicao dona da recompensa, mantendo chance e turno original. Thea 2 inicializou ate o menu com zero erros e zero warnings; saiu normalmente.
- DEPOIS: testar em partidas descartaveis recrutamento unico, coop e caso de personagem escolhido na carta inicial que desaparece do grupo.
- Detalhes no arquivo AUDITORIA_RECRUTAMENTO_2026-12-08.md.
