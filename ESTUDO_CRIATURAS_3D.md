# Thea 2 — Estudo de criaturas 3D no mundo (08/12/2026)

## Inspeção confirmada na instalação Windows (somente leitura)

- Thea 2 versão de conteúdo `2.1400.0687`, AssetBundle UnityFS com build string `2018.2.21f1`.
- `Thea2_Data/StreamingAssets/DataBase/DATABASE_3D_MODELS.xml`: 401 conexões `IconModelLink` para 337 nomes únicos de modelos.
- `Thea2_Data/StreamingAssets/AssetBundles/ab_3dcharacters.manifest`: 349 prefabs em `Assets/Game/3D Characters/`; `ab_3dcharacters` existe (~2,04 GB). Manifest inclui classes Unity de animação `AnimationClip=74`, `AnimatorController=91`; isso indica recursos de animação no bundle, mas não prova a ligação de cada clip a cada prefab.
- `DataBase/DATABASE_SOUND.xml`: mapeia nomes simbólicos de sons a arquivos. `Sound/SFX` possui 160 WAV, incluindo 104 arquivos `Subskill*`. Biblioteca de som total tem 1.456 arquivos (incluindo música, etc.).
- `Golemancer/info.txt`: 128 declarações de imagem; só 20 têm `Model` explícito, quase todos Yuri/descendentes. `GOLEM_KOMAINU_Roster` usa `Wolf1`. Os 20 golems da nova montagem (Choque etc.) não têm `Model` explícito. Não conclua que não aparecem: o motor pode utilizar fallback ainda não documentado.
- `Sandman/info.txt`: 32 imagens, 8 com `Model` explícito; Sandman usa `Leshy`, Morfeu usa `StrigaMaster`, Nyx usa `StrigaMistress`.
- Modelos nativos confirmados pela biblioteca: `Rocker`, `RockTroll`, `MudTroll`, `IceTroll`, `LavaTroll`, `Wolf1`, `Crow`, `Leshy`, `Dragon`, `Snake`, entre muitos.
- Sem Blender, Unity Editor e BepInEx instalados na data da inspeção. Game não estava rodando.

## Limite essencial

O guia de modding do Thea 2 permite XML, scripts C#, 2D e eventos, porém NÃO disponibiliza importação de modelos 3D como recurso normal do mod. Logo:
1. Com o manifesto, possivelmente conseguimos referenciar um prefab 3D **já presente** no jogo (`<IMAGE ... Model="Rocker" />`), aproveitando o ciclo de movimentação existente.
2. Para uma malha original, rig própria, novos clips ou VFX 3D, será necessário investigar carregamento de AssetBundle de Windows construído na versão compatível com Unity 2018.2.21f1, possivelmente por plugin BepInEx/Harmony. Ainda não há injeção comprovada.
3. O combate de Thea 2 é em **cartas**; efeitos especiais personalizados precisam ser integrados aos disparos de habilidades e tela de cartas, e não tratados como combate tático 3D. Um protótipo 3D externo não é prova dessa integração.

## Protótipo em funcionamento no computador

`Documents/Thea2_3D_Lab/Preview_Golem_Choque_3D.html` + `three.min.js` local, com ciclos:
- Vigília: oscilação leve do torso e cabeça, mudança de peso, olhos e inscrições.
- Marcha: pernas alternadas, braços em oposição, balanceamento vertical, deslocamento conjunto da expedição.
- Choque sísmico: windup, golpe, onda, partículas e sons do Thea 2 copiados **apenas no laboratório local** (não distribuí-los no GitHub).
- Mouse controla câmera. Foram geradas capturas de QA `preview_idle.png`, `preview_walk.png`, `preview_attack.png`.
- **Importante:** a geometria é intencionalmente um manequim simples. Ainda não é um modelo 3D pronto, não está no jogo e nem é imagem real do jogo.

## Ferramentas pesquisadas

- Tripo Studio/API: autorig para bípedes, quadrúpedes, hexápodes, octópodes, aves, serpentes e peixes; exportação GLB/FBX; biblioteca de poses específica.
- Meshy: criação da malha, rig e animações de humanoides/quadrúpedes; para caudas/rig complexa pode exigir Blender.
- Blender: revisão manual, escala, hierarquia de ossos, malha e clips Idle/Walk/Reaction/Attack.
- AssetRipper/AssetStudio: investigação de prefabs, clips, materiais e rigging dos assets atuais, somente para inspeção; não redistribuir modelos proprietários do jogo.
- UABEA: possível pesquisa/edição de assets, não substituir bundles de 2GB sem estudos de dependências e backups.
- Google Antigravity/Gemini: orquestra código, scripts de Blender, testes. Não é por si só uma garantia de importar modelos ao runtime do Thea 2.
- BepInEx/Harmony: caminho de extensão de runtime a estudar; a prova requer protótipo de loader reversível.

## Protocolo de teste real recomendado

1. Laboratório isolado, backups e zero alterações em saves existentes.
2. Prova A: mapear UM golem para um prefab nativo próximo (por exemplo Choque → `Rocker`) via manifest `Model` em mod temporário; iniciar campanha descartável, procurar o golem no mapa, ficar parado, caminhar e registrar vídeo/frames.
3. Prova B: extrair metadados do prefab de exemplo e identificar Animator/Rig/Clips; avaliar o que já existe de Idle/Walk/Reaction e o que é disparado pelo jogo.
4. Prova C: criar malha original e clips de locomação via Tripo/Meshy + Blender; compilar AssetBundle de laboratório para Windows x64 usando editor Unity 2018.2.21f1.
5. Prova D: plugin isolado que carrega AssetBundle, intercepta/estende resolução de modelos, instancia prefab; testar fallback e log de erro, sem substituir arquivos vanilla.
6. Prova E: habilidade no **combate em cartas**, sincronizada ao evento real de resolução; áudio, partículas e feedback apropriados. Não simular combate 3D que não existe.
7. Provas de grupo parado, movimento, deslocamento costeiro, combate, co-op, desempenho e persistência; fechar Thea 2 ao concluir.

## Regras de segurança

Não editar `ab_3dcharacters` original (cerca de 2GB); não instalar DLLs de terceiros automaticamente; não introduzir modelos de jogo comercial em repositórios públicos; não criar dependência de saves permanentes nesta fase; nenhum modelo é considerado implementado até prova no próprio jogo.
