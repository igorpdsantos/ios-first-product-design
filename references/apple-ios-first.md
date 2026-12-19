# iOS-first, com Android correto

Conferido em 19/12/2026. A Apple muda valores entre versões: em código, preferir sempre a API semântica ao hex, e reabrir a fonte antes de citar número como atual.

## Sumário
1. Fontes oficiais · 2. O que é iOS-first · 3. Tipografia · 4. Cor · 5. Materiais e Liquid Glass · 6. Componentes · 7. Acessibilidade e movimento · 8. Licenças · 9. Tradução para web · 10. Tradução para Android

## 1. Fontes oficiais
- HIG: https://developer.apple.com/design/human-interface-guidelines
  - Texto sem JavaScript: `https://developer.apple.com/tutorials/data/design/human-interface-guidelines/<pagina>.json`
  - Páginas úteis: `typography`, `color`, `materials`, `layout`, `accessibility`, `motion`, `dark-mode`, `tab-bars`, `toolbars`, `sheets`, `lists-and-tables`, `search-fields`, `buttons`, `sf-symbols`, `designing-for-iphone-duo`
- Kits: https://developer.apple.com/design/resources/ — UI Kit iOS e iPadOS 27 (Figma: https://www.figma.com/community/file/1651309003795292092/ios-and-ipados-27, e Sketch), macOS 27, templates de ícone, SF Symbols 27, Icon Composer, fontes SF e New York, bezels.
- Novidades: https://developer.apple.com/design/whats-new/ (17/09/2026: kits 27 com cores de sistema atualizadas; 09/09/2026: iPhone Duo; 08/06/2026: princípios de design, tab bars, busca, scroll edge effect).

## 2. O que é iOS-first
- **Conteúdo primeiro, cromo recua.** Controles flutuam numa camada acima; o conteúdo corre por baixo.
- **Hierarquia tipográfica** faz o trabalho que outros fazem com caixas e cores.
- **Listas agrupadas** e espaço no lugar de card soup.
- **Uma ação proeminente** por vista (no máximo 2).
- **Controle direto e reversível:** gestos com alternativa visível, desfazer em vez de "tem certeza?" quando possível.
- **Layout por size class**, sem largura fixa. iPhone redimensionável e iPhone Duo (dobrável): barras vão para a lateral no display externo e em paisagem; respeitar safe areas assimétricas e a dobra; grades com número par de colunas.

## 3. Tipografia
Padrão 17 pt, mínimo 11 pt. Dynamic Type no tamanho Large (pt):

| Estilo | Peso | Tamanho/linha | Tracking SF Pro |
|---|---|---|---|
| Large Title | Regular (ênfase Bold) | 34/41 | +0,40 |
| Title 1 | Regular | 28/34 | +0,38 |
| Title 2 | Regular | 22/28 | −0,26 |
| Title 3 | Regular | 20/25 | −0,45 |
| Headline | Semibold | 17/22 | −0,43 |
| Body | Regular | 17/22 | −0,43 |
| Callout | Regular | 16/21 | −0,31 |
| Subhead | Regular | 15/20 | −0,23 |
| Footnote | Regular | 13/18 | −0,08 |
| Caption 1 | Regular | 12/16 | 0 |
| Caption 2 | Regular | 11/13 | +0,06 |

- Fonte de sistema já ajusta o tracking: **não** aplicar `letterSpacing` manual com ela. A coluna serve para mockup.
- Testar AX1–AX5: empilhar, deixar quebrar linha, não truncar ação.

## 4. Cor
Usar semânticas: `label` … `quaternaryLabel`, `placeholderText`, `separator`, `link`, `systemBackground`/`secondary`/`tertiary`, `systemGroupedBackground`. Os hex das semânticas não são publicados pela HIG.

Cores de sistema (claro / escuro):

| Red | Orange | Yellow | Green | Mint | Teal |
|---|---|---|---|---|---|
| #FF383C / #FF4245 | #FF8D28 / #FF9230 | #FFCC00 / #FFD600 | #34C759 / #30D158 | #00C8B3 / #00DAC3 | #00C3D0 / #00D2E0 |

| Cyan | Blue | Indigo | Purple | Pink | Brown |
|---|---|---|---|---|---|
| #00C0E8 / #3CD3FE | #0088FF / #0091FF | #6155F5 / #6D7CFF | #CB30E0 / #DB34F2 | #FF2D55 / #FF375F | #AC7F5E / #B78A66 |

Cinzas: gray #8E8E93; gray2 #AEAEB2/#636366; gray3 #C7C7CC/#48484A; gray4 #D1D1D6/#3A3A3C; gray5 #E5E5EA/#2C2C2E; gray6 #F2F2F7/#1C1C1E.

Várias destas não passam 4,5:1 como texto (ver tokens medidos em `anti-ai-and-craft.md`). Versões de alto contraste existem para Increase Contrast (ex.: azul #1E6EF4 / #5CB8FF).

Escuro: mínimo 4,5:1, buscar 7:1 em cor própria; fundos base e elevated; a HIG desaconselha seletor de tema próprio no app (se o projeto já tem, manter e incluir "Sistema" como padrão).

## 5. Materiais e Liquid Glass
- Não converter UI existente para vidro por iniciativa própria: só quando pedido ou já adotado.
- É a camada de **controles e navegação**. Não usar no conteúdo (exceção: efeito transitório em slider/toggle ativo).
- Componentes de sistema já recebem; em custom, com parcimônia.
- `regular` para superfícies com texto; `clear` só sobre mídia rica, com escurecimento de 35% se o fundo for claro.
- Cor no vidro apenas na ação primária ou status, aplicada ao fundo.
- Sob barras, usar scroll edge effect, não faixa sólida.
- O usuário regula a aparência (no iOS 27, de ultra transparente a tingido) e pode ligar Reduce Transparency e Increase Contrast: o layout tem de funcionar opaco.

## 6. Componentes
**Tab bar:** navegação, nunca ação. Poucas abas (evitar "Mais"), rótulo de uma palavra, símbolo preenchido, pode minimizar no scroll, busca como aba no fim. Não esconder nem desabilitar abas.

**Barra de navegação:** large title que encolhe; título < 15 caracteres, nunca o nome do app; Voltar/Fechar com símbolo padrão; até ~3 grupos; ação proeminente no trailing.

**Sheet:** detents `medium`/`large`/custom; grabber se redimensiona; Cancelar no leading, OK no trailing; em várias etapas, Voltar substitui Cancelar; swipe fecha, confirmando se há mudança; uma por vez.

**Listas:** estilo grouped; chevron para descer um nível; botão "i" só para detalhe; seleção com checkmark.

**Botões:** área de toque ≥ 44×44; todo botão custom tem estado pressed; destrutivo nunca é o primário.

**Busca:** aba própria, barra (topo ou base) ou inline, conforme o peso da busca no produto.

## 7. Acessibilidade e movimento (HIG)
- Controle 44×44 pt padrão; 28×28 é o mínimo absoluto da HIG, não a meta.
- ~12 pt entre controles com bezel, ~24 pt sem.
- Reduce Motion: menos bounce, animação seguindo o gesto, sem profundidade em z, fade no lugar de deslocamento, não animar blur.
- Motion com propósito, breve, cancelável, nunca único portador da informação. A HIG não publica durações nem curvas: as desta skill são convenção.

## 8. Licenças
- **SF Pro:** a licença cobre mockups para plataformas Apple. Não servir por `@font-face` na web nem empacotar no Android. Na web usar `font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`. Fonte: https://developer.apple.com/fonts/
- **SF Symbols:** proibidos em ícone de app, logo e marca. Fora de plataformas Apple, tratar como não permitidos.

## 9. Tradução para web
- Fonte do sistema (ou a da marca); escala 17/22 para leitura, 15/20 para UI densa.
- Fundo agrupado cinza + blocos brancos de raio 12–16; separador de 1 px.
- Header com blur leve e opaco em `@media (prefers-reduced-transparency: reduce)`.
- Sheet inferior no celular, diálogo/popover no desktop.
- Não imitar status bar, tab bar do iOS nem controles falsos num site. No desktop, ponteiro, hover, teclado e atalhos têm prioridade sobre a estética móvel.

## 10. Tradução para Android
A identidade permanece; o sistema manda nestes pontos:

| Ponto | Regra |
|---|---|
| Toque | 48×48 dp |
| Texto | `sp`/escala do sistema; corpo ≥ 12 sp |
| Edge-to-edge | Obrigatório (target 36; Expo SDK 54+). Fundo até a borda; texto e botão com inset; nada arrastável sob a área de gesto |
| Voltar | Gesto e botão do sistema fecham sheet, modal e busca na ordem certa |
| Feedback | Ripple em tocáveis |
| Ícones | Material Symbols |
| Fonte | Roboto do sistema, ou fonte livre da marca |
| Telas grandes | sw ≥ 600 dp ignora trava de orientação: layout adaptativo |
| Loja | Google Play exige target API 36 desde 31/08/2026 |

Fontes: https://developer.android.com/design/ui/mobile/guides/foundations/accessibility · https://developer.android.com/about/versions/16/behavior-changes-16 · https://developer.android.com/google/play/requirements/target-sdk
