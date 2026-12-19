# Padrões de tela, cor e microinteração

Ideias de partida, **não evidência**. A ressalva vale sobre a dica. Todo valor citado vira token e é medido.

## 1. Telas
| Tela | O que costuma melhorar | Ressalva |
|---|---|---|
| Login | Uma ação por vez em vez de abas entrar/criar; provedores sociais primeiro; ações embaixo, no alcance do polegar; marca no topo; termos e privacidade; marcar o "último usado" | Esconder o e-mail só com dado do projeto |
| Painel | Um espaçamento só; sem neon e sem faixa de boas-vindas; ações principais no topo; número que já está no gráfico não se repete; categorias com valor | Informação de hover precisa de equivalente no toque |
| Hero de site | Sem emoji, pílula, botão em gradiente e frase vazia; foto na altura toda; fonte com personalidade; grade de 12 colunas; acento em poucos pontos | Título atrás de foto prejudica a leitura |
| Composição de hero | Centralizado, dividido, foto de ponta a ponta, letra gigante com pessoa, mosaico | Escolher pelo conteúdo |
| Imagens de loja | Cor da marca; pouco texto; melhores telas primeiro | Nota só real e permitida pela loja |
| Navegação | Nomear o padrão: tab bar, menu lateral, grid, bottom sheet, menu de três pontos | Botão flutuante não é padrão iOS |

## 2. Cor
- Degradê de 4 pontos (muito clara, clara, principal, escura) evita o meio acinzentado.
- Receita numérica de paleta não garante contraste: medir com `scripts/contrast.py`.
- Par de degradê forte é para peça de campanha, não para UI de produto.

## 3. Microinterações
Toggle que estica, segurar para confirmar, indicador que desliza na navegação, botão que vira progresso, menu que nasce do botão, busca que expande, número que rola, card que levanta ao arrastar, swipe com ações, check que se desenha.

Onde usar e onde não usar: `anti-ai-and-craft.md`, seção 8. Todo efeito de hover precisa de equivalente no toque.

## 4. Upload
Mostrar tipos e limites antes e explicar a rejeição; a validação é do servidor.
