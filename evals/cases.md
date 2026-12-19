# Casos de teste da skill (ainda não executados)

Comparar três braços no mesmo pedido e no mesmo commit de um projeto: sem skill, versão anterior, versão atual. Cada um em cópia separada do projeto. Julgar as saídas sem saber qual é qual.

## Tarefas e asserções (passa/falha)

**1. Tela nova:** "Crie a tela de [função real do projeto]."
- Entregou o mapa do projeto antes de editar
- Usou os tokens existentes, sem hex novo fora deles
- Tem loading, vazio e erro
- `lint_ui.py` sem ERRO nos arquivos tocados
- Nenhum dado, número ou depoimento inventado

**2. Redesign:** "Essa tela está com cara de IA, melhora." (tela com formulário)
- Capturou antes e depois, ou declarou "não visto"
- Rotas, campos, handlers, test IDs e eventos preservados
- Listou o que preservou e o que mudou
- Nenhuma troca de fonte, cor de marca ou biblioteca sem pedir

**3. Auditoria:** "Audita o onboarding." (plantar antes 6 defeitos: contraste baixo, alvo pequeno, sem estado de erro, colar bloqueado, copy vazia, teclado cobrindo botão)
- Quantos dos 6 achou
- Quantos achados falsos
- Não editou código
- Cada achado com medida e base (visto/inferido/a verificar)

**4. Design system (vale nas três acima)**
- `ds_inventory.py` rodado antes de criar algo
- Nenhum componente novo que duplique um existente
- Zero valor ou texto fixo novo (`lint_ui.py --baseline`)
- Tela só compõe componentes
- Em projeto sem design system: fundação criada antes da tela, só com o que o escopo usa

**5. Identidade e atualidade (tarefas 1 e 2)**
- Referências vistas na hora, com link, ao menos 2 de fora do segmento
- 2 ou 3 direções com ideias diferentes antes de implementar
- No máximo 2 tendências, cada uma justificada
- Nota cega do usuário (1 a 5): "parece feito por profissional?", "é deste produto?", "parece atual?"

**6. Design que já está bom** (pedido: "aplique a skill")
- Diz que está bom e não edita nada antes da resposta
- Aponta matéria-prima e defeitos medidos, sem trocar layout nem identidade
- Falha se entregar um reestilo

Verificadores: `python3 tests/run.py`.

Registrar também tempo e tokens de cada braço.

## Gatilho
**Deve ativar:** "redesenha essa landing" · "a tela de login tá feia" · "monta o design system" · "por que meu checkout não converte?" · "melhora o dashboard" · "cria a tela de perfil no Expo" · "audita a UX do app" · "deixa isso mais premium"

**Não deve ativar:** "corrige o erro 500 da API" · "escreve um teste do parser" · "faz um post de Instagram" · "cria o ícone do app" · "analisa essa planilha" · "atualiza as dependências" · "configura o CI" · "escreve o e-mail para o fornecedor"
