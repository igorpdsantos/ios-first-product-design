# UX, acessibilidade, copy e conversão

## Sumário
1. Leis que viram regra · 2. Heurísticas como perguntas · 3. WCAG 2.2 · 4. Conversão: evidência × folclore · 5. Página de venda · 6. Onboarding, login, pricing, paywall · 7. Formulários · 8. Copy · 9. Galerias e times de referência

## 1. Leis que viram regra
| Lei | Regra |
|---|---|
| Fitts | Ação frequente: grande e perto do dedo/ponteiro. Destrutiva: longe dela |
| Hick | Reduzir escolhas simultâneas, dar padrão recomendado, revelar aos poucos |
| Jakob | Padrão conhecido antes de invenção; ícone e posição que a pessoa já sabe |
| Miller | Agrupar em blocos. **Não** é limite de 7 itens no menu |
| Doherty | Resposta < 400 ms; otimista quando dá para desfazer |
| Proximidade / região comum / semelhança | Espaço dentro do grupo < entre grupos; mesma aparência = mesma função |
| Von Restorff | Um destaque por vista; se tudo destaca, nada destaca |
| Posição serial | O mais importante no começo ou no fim de listas e navegação |
| Gradiente de meta / Zeigarnik | Progresso visível em fluxo de várias etapas, sem progresso falso |
| Pico-fim | Caprichar no momento de valor e na tela final (sucesso útil, próximo passo) |
| Tesler | A complexidade não some: o sistema absorve (autofill, padrão, detecção) |
| Postel | Aceitar CEP, telefone e CPF com ou sem máscara; formatar depois |
| Parkinson | Encurtar a tarefa com dado pré-preenchido |

## 2. Nielsen como perguntas de auditoria
1. A pessoa sabe o que está acontecendo? 2. As palavras são as dela? 3. Dá para desfazer e sair? 4. A mesma coisa tem o mesmo nome e lugar? 5. O erro foi prevenido? 6. Precisa lembrar algo de outra tela? 7. Quem usa muito tem atalho? 8. Há algo que não ajuda a tarefa? 9. A mensagem de erro diz como resolver? 10. A ajuda está onde a dúvida nasce?

## 3. WCAG 2.2 (meta: AA; AAA quando custar pouco)
- Contraste: texto 4,5:1; grande (≥ 24 px, ou ≥ 18,66 px bold) 3:1; componentes e foco 3:1. Sem arredondar. Placeholder conta. AAA: 7:1 / 4,5:1.
- 2.5.8: alvo ≥ 24×24 px CSS (exceções: espaçamento suficiente, link em frase).
- 2.4.11: foco não fica coberto por header/rodapé fixo (`scroll-padding`).
- 2.5.7: todo arrasto tem alternativa de toque.
- 3.3.7: não pedir de novo o já informado. 3.3.8: login aceita colar, autofill, passkey ou link; sem charada obrigatória.
- 3.2.6: ajuda no mesmo lugar.
- Reflow em 320 px; zoom 200%; cor nunca como único sinal; `lang="pt-BR"`; nome acessível em todo controle.

Fontes: https://www.w3.org/TR/WCAG22/ · https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ · https://lawsofux.com/ · https://www.nngroup.com/articles/ten-usability-heuristics/

## 4. Conversão: evidência × folclore
| Achado | Fonte e limite |
|---|---|
| 57% do tempo de visualização na 1ª tela, 74% nas 2 primeiras; as pessoas rolam se houver motivo | NN/g 2018, desktop. https://www.nngroup.com/articles/scrolling-and-attention/ |
| 17% abandonaram compra por processo longo/complexo; 32% pularam campo obrigatório quando só os opcionais eram marcados; 68% relutam em dar telefone | Baymard 2026. https://baymard.com/blog/current-state-of-checkout-ux |
| Validar ao sair do campo, não durante a digitação; erro junto ao campo | NN/g. https://www.nngroup.com/articles/errors-forms-design-guidelines/ |
| Placeholder não substitui rótulo | NN/g. https://www.nngroup.com/articles/form-design-placeholders/ |
| Esconder preço frustra, sobretudo B2B: dar preço, faixa ou exemplo | NN/g 2013, qualitativo. https://www.nngroup.com/articles/show-price/ |
| Ter algumas avaliações pesa muito; nota perfeita convence menos que 4,0–4,7 | Spiegel 2017, e-commerce. Não extrapolar para depoimento de SaaS |
| Tutorial em cartões não melhorou o sucesso da tarefa | NN/g, 70 pessoas. https://www.nngroup.com/articles/mobile-tutorials/ |

**Folclore, não afirmar:** regra dos 3 cliques; 7±2 no menu; "ninguém rola"; cor X de botão converte mais; cada campo a menos vale +Y%; plano "mais popular" sempre ajuda. Tratar como hipótese e testar: um resultado por teste, métrica e tamanho de amostra definidos antes. Sem tráfego para A/B, usar 5 testes de usabilidade e funil.

Urgência e escassez só reais. Sem contador falso, opção pré-marcada que cobra, cancelamento escondido ou recusa com texto humilhante.

## 5. Página de venda
Ordem de partida (cortar o que não tem conteúdo real):
1. **Primeira tela:** o que é, para quem, resultado; CTA primário; o produto ou o ofício visível; uma prova real.
2. Como funciona, com telas reais.
3. Objeções na ordem em que o público as tem (preço, prazo, risco, esforço de troca).
4. Prova específica: nome, contexto, número com período.
5. Preço ou faixa, o que está incluído, o que não está.
6. FAQ curta e CTA final com o mesmo verbo do primeiro.

Teste do título: cobrir o logo. Um concorrente poderia usar a mesma frase? Reescrever.

Cinco composições de hero: centralizado (mensagem forte, pouco visual); tela dividida (serviço com foto); foto de ponta a ponta (produto sensorial); tipografia gigante com figura (moda/campanha, cuidar da legibilidade); mosaico (catálogo). Escolher pelo conteúdo que existe, não pelo efeito.

## 6. Onboarding, login, pricing, paywall
**Onboarding:** levar ao primeiro valor; pedir só o necessário para ele; permissão no momento de uso, com o porquê; pular disponível; aprender fazendo, não em carrossel.

**Login:** não exigir conta antes do valor quando possível. Opções empilhadas: provedores que o público usa + e-mail; marcar "último usado"; termos e privacidade visíveis; passkey/autofill. No iOS, login social pede alternativa equivalente com privacidade (App Review 4.8), e exclusão de conta dentro do app (5.1.1). Botões Apple e Google seguem as regras de marca de cada um. Esconder o formulário de e-mail atrás de um botão só se os dados do projeto mostrarem que é minoria, e nunca em produto B2B sem checar SSO/e-mail.

**Pricing:** 2 a 4 planos; diferenças em linguagem de uso; preço total e período claros, `tabular-nums`; recomendação com motivo; cancelamento explicado.

**Paywall (lojas):** o valor cobrado é o número mais destacado; dizer o que se recebe, quando cobra, como cancela; restaurar compra; termos e privacidade; sem toggle de trial que confunda. Conferir a regra vigente: https://developer.apple.com/app-store/review/guidelines/ e a política de assinaturas do Google Play.

**Imagens de loja:** cor da marca; uma frase curta por imagem; as telas que resolvem o problema primeiro; nota só se real e permitida pela loja (conferir a política de metadados antes; o Google Play restringe selos de ranking e avaliação nos gráficos).

## 7. Formulários
Uma coluna; rótulo sempre visível; marcar obrigatórios e opcionais; `type`, `inputmode`, `autocomplete` / `textContentType`, `keyboardType`; CEP preenche endereço; erro específico abaixo do campo e foco no primeiro; não apagar o digitado; botão com verbo e valor ("Pagar R$ 49"); convidado antes de conta.

## 8. Copy
- Voz do projeto. pt-BR natural, caixa de frase, sem travessão decorativo, sem tríade de adjetivos.
- Botão = verbo + objeto, igual do início ao fim ("Publicar" → "Publicado").
- Erro: o que aconteceu + o que fazer. Sem "Ops!" nem culpar a pessoa.
- Confirmação destrutiva: nomear o objeto e a consequência; botão "Excluir projeto", não "Sim".
- Cortar pela metade e conferir se perdeu algo.

## 9. Galerias e times de referência
Usar para estudar **estrutura e fluxo** de um problema parecido, nunca copiar identidade. Endereços responderam em 19/12/2026; o conteúdo não foi auditado.
- Fluxos reais: https://mobbin.com · https://refero.design
- Inspiração: https://recent.design (antigo godly.website) · https://layers.to · https://savee.com · https://www.awwwards.com (filtrar por usabilidade)
- Times: https://linear.app (densidade, teclado, velocidade) · https://stripe.com (clareza de venda e docs) · https://www.raycast.com (comando e feedback) · https://vercel.com/design/guidelines (detalhes de interface) · https://www.notion.com (progressão de complexidade)

Método: escolher 3 referências do mesmo problema, anotar o que cada uma resolve e por quê, decidir o que se aplica ao público deste projeto.
