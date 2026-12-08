# Auditoria técnica — Golemancer / Geomancer (8 dez. 2026)

> Base analisada: branch `fix/golem-staged-assembly-20261118`. Esta branch de auditoria contém ajustes seguros de localização; **não está validada em execução no Thea 2**. Não instalar em save importante sem backup.

## Corrigido nesta branch

- Removidas três duplicatas de chaves `DES_YM_ESPADA_RUNICA_DES`, `DES_YM_AMULETO_FORJA_DES`, `DES_YM_BOTAS_ARGILA_DES` (mantidas as descrições mais completas).
- Padronizados textos visíveis `Ferro-Vivo`, `Botas de Argila aprimoradas` e ortografia de `Joia`/`mithril`. IDs internos permaneceram inalterados.

## Verificações positivas (estáticas)

- 128 registros `IMAGE` em `info.txt`; cada `Path` / `Path2` existe no repositório.
- XMLs e scripts listados por `DB`, `SCRIPT` e `STORY_MODULE` existem no repositório.
- 302 chaves únicas em `DATABASE_DES_LOCALIZATION.xml` após a limpeza; nenhuma falta detectada nos principais XMLs de personagens, receitas, habilidades, tecnologias e tags.
- O ramo de forja possui 20 receitas `ITEM_REC-YM_BODY_*` e três `ITEM_REC-YM_CORE_T*`. `YM_ForjaViva.xml` contém 20 destinos de despertar com `FMO_YM_CompleteAssembly`.
- Não significa que as rotinas C# tenham sido compiladas nem que o Thea 2 tenha entregue recompensas no motor real.

## Bugs e lacunas ainda pendentes

### Crítico — descendência

`YM_ForjarProle.cs` consulta `TAG-YM_FORJAR_PROLE` e `TAG-YM_FORJAR_DEADLINE`, mas essas tags não aparecem em `DATABASE_TAGS_QUEST.xml` nem em `DATABASE_YM_FORJA_VIVA_TAGS.xml`.

Além disso, `FMO_YM_ForjarProle` exige `data.GetList(modifier.list, node)`, enquanto o nó do evento `O Sopro de Argila` invoca a função sem informar `list`. A função `FMO_YM_FinishForjarProle` não é chamada pelo módulo. O fluxo provavelmente termina sem uma criança funcional. É necessário alinhar seleção, agendamento e conclusão com os scripts efetivamente suportados no motor.

### Alto — eventos narrativos sem consequências

`Batismo de Golem`, `O Filho que Não Quer Nome`, `A Ferramenta que Engoliu o Ferreiro`, `O Peso do Pão`, `A Ceva Chora` e `O Pedido do Cinzel` incluem escolhas/narrativas que não possuem modificadores implementando os efeitos descritos. Implementar, descrever corretamente ou retirar opções até estarem prontas.

### Alto — dois modelos de produção

As receitas antigas `ITEM_REC-YM_CHOQUE` etc. fabricam itens equipáveis de companheiro, enquanto as novas receitas `BODY_*` e `CORE_*` pretendem criar personagens `SUBRACE-GOLEM_*` via evento. Definir se itens continuam como familiares separados (com nomes diferentes) ou se devem ser substituídos pelos novos caminhos. Evitar duplicar progressão/recompensas.

### Alto — restrições não implementadas na montagem

A rotina `CanAssemble` verifica carcaça, núcleo genérico do tier, personagem Yuri e sub-raça, mas não verifica local de trabalho, custo de vida, tempo de construção, limitação de quantidade ou corrupção de forja. Esses requisitos constavam em versões/descrições anteriores, mas não se aplicam nesta rotina experimental.

### Médio — distribuição de imagens

O gerador de imagens teve a camada de ruído opaca corrigida; entretanto, os PNGs de eventos armazenados na branch do GitHub ainda são os arquivos originais. Rodar `tools/fix_event_art.py --all` localmente (com Pillow) para reexportar as imagens. A instalação via PowerShell já regenerou imagens no PC, mas os arquivos binários não foram atualizados no repositório.

### Médio — compatibilidade de idioma

Biblioteca de conteúdo está como `Language="English"` apesar de os valores estarem em PT-BR. Foi adotado como fallback para exibição; validar com jogo em inglês e com tradução global PT-BR instalada. Não alterar cegamente para `Portuguese` sem validar o código de idioma aceito.

### Médio — documentação e consistência

Padronizar uso público de Geomancer x Golemancer, e Ferro-Vivo (IDs `FERRO_VIDO` preservados por compatibilidade). Revisar README, notas de receitas e equilíbrio de recursos.

## Testes necessários antes de promover para main

1. Abrir campanha nova descartável, com ambos os mods ativados; observar console e log da Unity/Mod Loader após o carregamento.
2. Conferir tooltips das classes e imagens dos eventos com o idioma configurado no jogo.
3. Pesquisar e fabricar `BODY_CHOQUE` e `CORE_T1`; contar itens antes da forja.
4. Despertar Choque; confirmar exatamente -1 carcaça, -1 núcleo e +1 personagem no grupo, sem personagem duplicado. Repetir com T2 e T3.
5. Tentar despertar sem núcleo e com núcleo incompatível; confirmar bloqueio e ausência de consumo.
6. Testar em cooperativo, garantindo que apenas a expedição proprietária recebe/consome itens.
7. Testar os três guardiões especiais separadamente: Guardião da Mina, Relíquia, Komainu. Seus núcleos não são os mesmos da montagem T1–T3.
8. Testar descendência, batismo e eventos especiais somente após corrigir as lacunas acima.
9. Não alterar saves existentes nos testes. Fechar o jogo ao terminar.
