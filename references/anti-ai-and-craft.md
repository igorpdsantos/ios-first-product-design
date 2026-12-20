# Anti "cara de IA" e craft

## Sumário
1. Como usar · 2. Banidos e substitutos · 3. Os defaults que trocam um clichê por outro · 4. Varredura no código · 5. Cor · 6. Tipografia · 7. Espaço, superfície, ícone, imagem · 8. Motion · 9. Testes de olho

## 1. Como usar
Cara de IA é escolha sem motivo. Cada item abaixo é permitido **se** a marca, o brief ou o conteúdo pedirem, e isso for dito em uma frase. Se o eixo está livre, não usar o default.

## 2. Banidos e substitutos

| Sintoma | Substituir por |
|---|---|
| Gradiente roxo/azul/neon em fundo, botão ou título | Cor sólida da marca; gradiente só em 1 área de destaque, com paradas da mesma família |
| Texto com gradiente | Cor sólida; hierarquia por tamanho e peso |
| Glow e sombra colorida em tudo | Sombra neutra: `0 1px 2px rgb(0 0 0/.06), 0 8px 24px rgb(0 0 0/.08)` só no que flutua |
| Glassmorphism em cards e conteúdo | Superfície opaca; blur apenas em barra, sheet ou menu flutuante |
| Card soup (tudo em caixa igual) | Lista agrupada, divisor ou só espaço. Card quando o item é um objeto clicável ou movível |
| Card dentro de card | Um nível; o interno vira seção com título |
| 3 cards "ícone + título + frase" | Mostrar o produto em uso; ou uma lista densa; ou um exemplo real |
| Fileira "número gigante + rótulo" | Número com comparação e período, onde a decisão acontece |
| Raios aleatórios | 3 tokens: controle, container, sheet |
| Faixa lateral colorida em card/alerta | Ícone + fundo tonal leve + texto |
| Pill "✨ Novo: com IA" sobre o título | Nada. Se há novidade real, uma linha com link |
| Eyebrow em caixa-alta espaçada em toda seção | Título direto |
| Emoji como ícone ou no título | Um só conjunto de ícones, mesmo traço |
| "Bem-vindo de volta, X! 👋" ocupando o topo | Título da tarefa ("Suas finanças") e o dado que importa |
| "Transforme seu negócio com soluções inovadoras" | O que faz, para quem, resultado verificável |
| "Comece agora" / "Saiba mais" | Verbo + objeto: "Criar orçamento", "Ver preços" |
| Fade-in em cada seção, parallax, scroll-jacking | Um momento de motion com função |
| Depoimentos, logos, métricas de enfeite | Prova real ou nada |
| Ilustração 3D genérica, blob | Screenshot real, foto do ofício, dado do próprio produto |

### Sinais em app nativo
| Sintoma | Substituir por |
|---|---|
| Modal web no lugar de sheet | Sheet nativo ou da biblioteca do projeto |
| Header refeito à mão (`headerShown: false`) | Header da stack nativa |
| Tab bar flutuante inventada | Tabs nativas |
| Spinner de tela cheia a cada troca | Skeleton ou conteúdo anterior |
| `TouchableOpacity` em tudo | `Pressable` com pressed e ripple |
| Teclado cobrindo o botão | Tratamento de teclado e inset |
| iOS fantasiado de Android, ou o contrário | Convenção de cada plataforma |

### Acabamento de texto
Não destacar uma palavra solta do título; texto secundário sobre fundo colorido puxa o matiz do fundo, não cinza neutro; mais espaço acima do título que abaixo.

## 3. Defaults que substituem um clichê por outro
Fugir do roxo costuma cair em um destes. Todos denunciam igual quando não têm motivo:
- Fundo creme + serifa de alto contraste + terracota.
- Quase preto + um acento verde-limão ou vermelhão.
- "Jornal": fios finos, raio zero, colunas densas.
- Kit SaaS branco: cards idênticos, mesma sombra, lavagem em gradiente.
- Rótulos monoespaçados, numeração 01/02/03 sem sequência, metadados separados por ponto médio, seta em todo link.

## 4. Varredura no código
`python3 scripts/lint_ui.py <caminhos>` cobre os sinais detectáveis (gradiente, blur, faixa lateral, emoji, copy genérica, valores fixos, duplicação). Acerto não é prova de erro; é pergunta: "por quê?"

## 5. Cor
- Papéis antes de matiz: `bg`, `surface`, `surface-2`, `text`, `text-muted`, `border`, `accent`, `on-accent`, `danger`, `success`, `warning`. Componente usa papel, nunca hex (`design-system.md`).
- Com marca definida, só as cores dela: acento novo “para dar vida” não entra sem pedido. Vida vem de foto, tipografia e montagem, não de saturação; tudo em pastel claro também fica apagado.
- Proporção de partida: neutros dominam, acento ≈ 10% da área ou menos.
- Significado de cor muda com cultura e contexto; estado nunca depende só dela (somar ícone ou texto).
- Gradiente entre tons claro e escuro interpola pelo cinza. Usar 3–4 paradas com a cor principal no meio (ex.: 0% muito clara, 35% clara, 70% principal, 100% escura) ou `linear-gradient(in oklch, …)`.
- Gerar escala em OKLCH a partir da cor de marca e **medir**. Receitas por número mágico (Fibonacci em HSB etc.) não garantem contraste: com matiz 220 o par principal/fundo dá 2,91:1; com 120, 1,60:1.
- Escuro não é inversão: fundo quase preto ou preto, superfícies sobem em luminância, acento é recalibrado.

### Tokens de partida (só greenfield sem marca). Pares medidos ≥ 4,5:1

| Papel | Claro | Escuro |
|---|---|---|
| bg / surface | `#FFFFFF` / `#F2F2F7` | `#000000` / `#1C1C1E` |
| text | `#000000` | `#FFFFFF` |
| text-muted | `rgb(60 60 67 / .78)` | `rgb(235 235 245 / .64)` |
| accent (preenchimento) + on-accent | `#1E6EF4` + `#FFF` | `#1E6EF4` + `#FFF` |
| accent (texto/link) | `#0A5FD9` | `#5CB8FF` |
| danger | `#D70015` | `#FF6165` |
| on-danger (preenchimento) | `#FFFFFF` | `#000000` |
| success | `#1B7A34` | `#4AD968` |
| warning | `#8A4B00` | `#FFA056` |

Atenção: o azul de sistema `#0088FF` com texto branco dá **3,52:1**; serve para ícone e texto grande, não para rótulo de botão pequeno. O `secondaryLabel` usual (60% de opacidade) dá 3,44:1 em branco.

## 6. Tipografia
- Fonte: a do projeto. Sem marca, fonte do sistema (iOS-first). Em página de *Persuadir* com eixo livre, uma display com caráter + sistema no corpo, com motivo ligado ao negócio.
- Escala web de partida: 13 · 15 · 17 · 22 · 28 · 34 · 48 (display `clamp()`, máx. 96).
- Line-height: corpo 1,45–1,6; título 1,05–1,2. Medida: 45–75 caracteres.
- Tracking web: 0 no corpo; −0,01 a −0,03em em display (nunca abaixo de −0,04em); +0,02em só em caixa-alta curta.
- `font-variant-numeric: tabular-nums` / `fontVariant: ['tabular-nums']` em preço, tabela, cronômetro, contador.
- `text-wrap: balance` em título, `pretty` em parágrafo. Alinhar à esquerda qualquer texto com mais de 3 linhas.
- pt-BR: caixa de frase (não Title Case); datas, moeda e número por `Intl` com `pt-BR`.

## 7. Espaço, superfície, ícone, imagem
- Grade: web 4/8/12 colunas (mobile/tablet/desktop); margem lateral 16–24 px no celular, 32+ acima. Alinhar tudo a ela; o mesmo tipo de relação usa o mesmo espaço (nada de 32 aqui e 8 ali).
- Espaço em branco agrupa e separa; antes de desenhar uma caixa, tentar só espaço.
- Hierarquia: tamanho, posição, espaço, contraste, nessa ordem de tentativa. Um protagonista por tela.
- Ícones: SF Symbols no iOS, Material Symbols no Android, um conjunto só na web (o do projeto). Ícone sem texto só se for universal, e sempre com rótulo acessível.
- Imagem: real, com `width`/`height` reservados; texto sobre foto exige scrim e contraste medido no pior pixel.
- Pessoas e atividades: foto real (banco gratuito, com autorização para baixar). Pessoa gerada por IA lê como falsa. Montar folha de miniaturas, **olhar** e escolher uma por assunto; conferir rosto e corpo no corte final e marca de terceiro.
- Arte de um cartão fala do assunto daquele cartão; enfeite genérico repetido não conta.
- Ilustração complexa em SVG à mão ou vetorização automática costuma sair pobre: delegar ao modelo mais forte em desenho ou não usar.
- Foto nunca tapa informação nem estica (`object-fit: cover` com altura definida).

## 8. Motion
Regras em `motion.md`. Não usar em produto de uso diário: botão magnético, texto que "decifra", coração líquido, troca de tema em respingo, carrossel com blur. Cabem em *Experiência*.

## 9. Testes de olho
- **Squint:** com desfoque, a ação principal ainda aparece primeiro.
- **Cinza:** a hierarquia sobrevive sem cor.
- **5 segundos:** dá para dizer o que é, para quem e o que fazer.
- **Troca de logo:** se com o logo de um concorrente nada estranha, falta identidade.
- **Dia ruim:** nome longo, lista vazia, 10 mil itens, sem rede, tradução 30% maior.
