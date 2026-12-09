# Thea 2 — isolamento de skills de classe (Golemancer + Black Drs)

## ANTES

Os prints enviados mostram símbolos de classe genéricos e identificadores crus `DES_YURI_CLASSE`, `DES_BD_CLASSE` em algumas fichas. Em auditoria do código atual:

- `SKILL_PACK-YURI_CLASSE`, quatro `SKILL_PACK-HALF_*_CLASSE` e `SKILL_PACK-BD_CLASSE` usavam `SkillGroupSingleFilter Name="Fallback"` / `NecessaryType`.
- Oito habilidades específicas de Yuri, Meio-Golem e Black Drs utilizavam `SkillGroupFilter Value="Fallback"`.
- O Fantastic Creatures Plus também usa `Fallback` em vários pacotes e o jogo-base usa `Fallback` em muitos pacotes naturais.
- **Possível causa de distribuição indevida**: vários personagens/classes compartilham uma categoria genérica. Essa causalidade ainda não foi demonstrada em partida com comparação A/B.
- A classe Yuri está ligada a `SUBRACE-YURI_MIZUKI` por `ClassSkills`; os quatro Meio-Golem também possuem seus pacotes próprios. Black Drs usa `SUBRACE-BD_DRUMS`.

## AGORA — mudança experimental em branches isoladas

- Golemancer: filtro de Yuri alterado para `ClassGolemancer`; filtros das quatro linhagens para `HalfArgila`, `HalfBrasa`, `HalfObsidiana`, `HalfNebulina`.
- Black Drs: filtro de classe alterado para `ClassBlackDrs`.
- Alteradas as tags **do pacote e das skills de classe relacionadas**, total de 6 pacotes e 8 skills.
- Reutilizados grupos já usados no próprio mod para progressão; nenhum grupo novo no banco foi inventado.
- **Não alteramos** a ligação `ClassSkills` da sub-raça, a lista de `GuarantedSkill`, raridade, nível, efeitos, dano, tradução, imagens, roteiro de eventos, deuses ou saves.
- Validação estática: XML íntegro; reversão lógica das tags gera o texto original; classes continuam explicitamente vinculadas às próprias sub-raças.
- `DES_YURI_CLASSE`/`DES_BD_CLASSE` e descrições existem na localização atual registrada em `info.txt`. A exibição de chaves cruas nos prints é um **problema de tradução/cache/runtime a investigar**, não ausência comprovada de texto no arquivo.
- Nenhuma alteração desta branch foi instalada na pasta de mods ativa.

## DEPOIS — testes obrigatórios

1. Backup SHA-256 dos arquivos instalados de Golemancer e Black Drs, sem apagar backups `.bak` existentes.
2. Validar no próprio motor que classes Yuri, Black Drs e Meio-Golem continuam recebendo todas as skills legítimas na criação e na progressão.
3. Criar campanha descartável com Mermaid Spawn/Wolf Pup/Ent Sapling e conferir que **não** surgem skills de Yuri, Meio-Brasa ou Sandman.
4. Conferir os nomes localizados com o idioma efetivo do cliente. Se as chaves `DES_*` ainda aparecerem, investigar seleção da biblioteca de localizações e cache, separadamente dos filtros.
5. Comparar os ícones de raça, classe, skill e ataque por tela e por batalha. Criar novos assets quando necessário, sem alterar outros mods ou a arte vanilla global.
6. Confirmar que o agrupamento customizado não provoca desaparecimento de habilidades ou surgimento duplicado ao evoluir. Se falhar, **reverter o piloto sem publicar na instalação ativa**.
7. Avaliar também os filtros `Fallback` presentes em Vampiros e Pugilista em lotes independentes, sem replicar cegamente a mesma alteração.

**Estado:** diagnóstico confirmado em XML e patch estático preparado; efeitos em jogo ainda NÃO validados.

## 2026-12-09 — teste de regressão independente acrescentado
- ANTES: mudanças de filtros válidas em XML, mas sem teste automatizado versionado que comparasse com a base anterior.
- AGORA: tools/test_class_filter_isolation.py compara com o commit original, verifica cada ClassSkills, mantém todos os GuarantedSkill e exige que Subrace, localização e TraitCards sejam idênticos. No Golemancer passou 5 pacotes / 9 skills; BlackDrs 1 pacote / 3 skills. Nenhum efeito ou subskill foi modificado.
- Auditoria cruzada dos cinco mods instalados: 38 pacotes Fallback (FantasticCreaturesPlus 27, Golemancer 5, BlackDrs 1, VampirosDoPactoRubro 3, PugilistaDoCaos 2). Esses números são inventário de risco, NÃO comprovam vazamento de skills no motor.
- DEPOIS: campanha QA A/B real por classe e raça, validar tanto ausência de habilidades de outro mod como manutenção das classes legítimas. Sem instalação do piloto antes de backup.
