# Motion, gestos e háptico

Durações, curvas e molas são **tokens** (`motion.fast`, `motion.sheet`), nunca números no componente. Valores abaixo são convenção, não norma da Apple.

## Sumário
1. Porta de decisão · 2. Tempos e curvas · 3. Gestos · 4. Orquestração e interrupção · 5. React Native · 6. Háptico · 7. Redução de movimento

## 1. Porta de decisão
1. **Frequência:** 100+ por dia (teclado, atalho, troca de aba): nada. Dezenas: < 150 ms ou nada. Ocasional: padrão. Raro: pode encantar.
2. **Propósito em uma palavra:** `feedback`, `origem`, `estado`, `continuidade`. Sem palavra, sem animação.
3. **Há arraste, arremesso ou soltura?** Sim: mola. Toque simples: duração e curva.

## 2. Tempos e curvas
| Uso | Duração |
|---|---|
| Pressed, hover | 100–150 ms |
| Menu, tooltip, toast | 180–250 ms |
| Sheet, tela | 250–400 ms |

- Entrada e saída: `cubic-bezier(.23,1,.32,1)`. Deslocamento na tela: `(.77,0,.175,1)`. Sheet: `(.32,.72,0,1)`. Nunca `ease-in` em resposta à pessoa.
- Saída ~20% mais curta. Nunca de `scale(0)`: partir de 0,95 com opacidade.
- Press: reage no toque inicial, age na soltura; 0,97; linha de largura total muda o fundo; aumentar `hitSlop`, não o visual.
- Molas (Reanimated, `duration`/`dampingRatio`): assentar 400/1,0; voltar do arraste 400/0,8; sheet 300/0,8. Passar a velocidade do gesto.

## 3. Gestos
- 1:1 com o dedo. Decidir fechar por **posição projetada**: `pos + (v/1000) * d/(1-d)`, `d = 0,998`, cruzando ~40% da altura.
- Borda elástica: `(x*dim*0,55)/(dim+0,55*|x|)`.
- Pan dentro de scroll: declarar o eixo (`activeOffsetX/Y ±10`).
- Não brigar com o voltar do sistema. Todo gesto tem caminho por toque (WCAG 2.5.7).
- Sheet nativo ou da biblioteca antes de implementar.

## 4. Orquestração e interrupção
Uma entrada por container; stagger 30–80 ms, total ≤ 300 ms, nunca em item de alta frequência; saída simultânea. Testar: fechar enquanto abre, 5 toques em 1 s, Esc no meio, toque atrás durante o fechamento. Sem trava `isAnimating`; ao começar a fechar, parar de receber toque.

## 5. React Native
- Dois estados: transição CSS do Reanimated (`cubicBezier()`, não string). Contínuo ou interrompível: shared value.
- Nenhum `setState` por frame; `scheduleOnRN` no lugar de `runOnJS` (depreciado no Reanimated 4); `.get()`/`.set()` com React Compiler.
- Não animar `width`/`height`/`margin`, `elevation` nem intensidade de blur. Sem `entering` em linha de lista virtualizada.
- Julgar em build de release no aparelho mais fraco (8,3 ms por quadro a 120 Hz; conferir `CADisableMinimumFrameDurationOnPhone`).
- Projeto em versão antiga da biblioteca: usar a API da versão instalada.

## 6. Háptico (um por ação, nunca único sinal, nunca no scroll)
`selection` em picker e segmented; `impact Light` em encaixe; `Medium` em ação de peso; `notification` em sucesso e erro.

## 7. Redução de movimento
Trocar deslocamento, escala, mola e parallax por fade curto ou corte; manter o feedback de estado.
