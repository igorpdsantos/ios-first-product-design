# Dados densos, canais e resiliência

## Sumário
1. Tabelas · 2. Gráficos · 3. Idiomas e RTL · 4. Offline · 5. Notificações · 6. E-mails

## 1. Tabelas
- Servem para: achar, comparar, editar uma linha, agir em lote. Saber qual antes de desenhar.
- Cabeçalho e coluna identificadora fixos; filtros ativos visíveis e removíveis; números à direita com `tabular-nums`; edição em painel lateral que mantém o contexto.
- No celular, a linha vira item de lista com 2 a 3 campos; rolagem horizontal é o último recurso.
- Muitas linhas: paginação ou virtualização. https://www.nngroup.com/articles/data-tables/

## 2. Gráficos
Havendo a skill `dataviz`, usá-la. Senão: tipo escolhido pela pergunta; barra começa em zero; rótulo direto antes de legenda; valor por toque e teclado, não só hover; uma frase com a conclusão e alternativa em texto ou tabela; cor nunca é o único canal; estados vazio e poucos dados desenhados.

## 3. Idiomas e RTL (se o produto tem ou vai ter mais de um)
Propriedades lógicas (`margin-inline-start`, `ms-*`, `start`/`end` na RN); espelhar ícones de direção, não logos nem relógios; plural pela biblioteca de i18n, nunca concatenando; `Intl` para data, moeda e número; testar pseudo-localização e texto 30–40% maior.

## 4. Offline
Mostrar o último dado salvo **com a data**; ação entra em fila com estado `pendente`, `enviado` ou `falhou`, com repetir; fila tem limite e tratamento de conflito; o digitado nunca se perde. Se não há suporte offline, dizer claramente e preservar o formulário.

## 5. Notificações
- Pedir permissão a partir de uma ação que dependa dela, explicando. Negada: mostrar o caminho nos Ajustes, sem insistir.
- Um aviso por fato, atualizado em vez de empilhado; abre direto no item (deep link); texto reserva para variável vazia; nada sensível na tela bloqueada; preferências por categoria; horário de silêncio para o que não é urgente.

## 6. E-mails
- Um objetivo por e-mail; assunto específico; preheader curto (< 90 caracteres).
- Uma coluna, corpo 16 px, botão ≥ 44 px, legível com imagem bloqueada e no escuro; versão em texto.
- Marketing: consentimento e descadastro de um toque. Suprimir endereço com erro permanente ou reclamação. Transacional com chave de idempotência.
- **Nunca enviar e-mail ou push real para testar sem ok**: usar prévia ou destinatário de teste indicado.
