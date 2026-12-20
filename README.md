# ios-first-product-design

Skill para o Claude criar, redesenhar, corrigir e auditar interfaces de produto, sempre sobre design system e componentes, com direção iOS-first em Next.js (App Router) e React Native/Expo, sem esquecer o Android.

## O que ela faz

| Modo | Quando | Edita? |
|---|---|---|
| Criar | tela, fluxo ou produto que ainda não existe | sim |
| Redesenhar | mudar o que existe (polimento, reestilo ou reconstrução) | sim, depois do veredito |
| Auditar | revisar UX, UI, acessibilidade ou conversão | não |
| Ajustar | correção pontual | sim |
| Sistematizar | criar a fundação do design system | sim |

Princípios:
- Design system primeiro: nada fixo em tela ou componente, nada criado duas vezes.
- Design que já está bom não é refeito: primeiro vem o veredito.
- Redesenhar muda a montagem da tela sem mexer em lógica nem funções, e cada tela usa só o que ela já tem.
- Nada inventado: sem número, depoimento ou recurso que não exista.
- Medir em vez de opinar: o que não foi verificado é declarado como não verificado.
- Site de venda tem guia próprio ([references/site-de-venda.md](references/site-de-venda.md)), da primeira mensagem até a entrega.

## Instalação

### Claude Code (todos os projetos)
```bash
git clone https://github.com/igorpdsantos/ios-first-product-design.git ~/.claude/skills/ios-first-product-design
```
Atualizar: `git -C ~/.claude/skills/ios-first-product-design pull`

### Claude Code (um projeto só)
Na raiz do projeto:
```bash
git clone https://github.com/igorpdsantos/ios-first-product-design.git .claude/skills/ios-first-product-design
rm -rf .claude/skills/ios-first-product-design/.git
```

### claude.ai e app de computador
O ZIP precisa ter a pasta da skill no topo (o "Download ZIP" do GitHub não serve, porque muda o nome da pasta).
```bash
git clone https://github.com/igorpdsantos/ios-first-product-design.git
zip -r ios-first-product-design.zip ios-first-product-design -x '*/.git/*'
```
Depois abra [claude.ai/customize/skills](https://claude.ai/customize/skills/yours), escolha **Add → Upload skill** e envie o ZIP. Em planos Team e Enterprise, o envio pode depender de liberação do administrador. Detalhes na [documentação](https://claude.com/docs/skills/how-to).

## Requisitos
- **Acesso à web.** A skill para se não conseguir buscar referências atuais.
- **Python 3** para os scripts (só biblioteca padrão).
- **Um navegador** para rodar `probe.js` e `align.js` na página renderizada.
- Para apps nativos, simulador ou emulador para as capturas.

## Como usar
Peça normalmente. A skill ativa sozinha em pedidos de interface; para forçar, use `/ios-first-product-design`.

```
/ios-first-product-design redesenhe a tela de checkout
por que minha landing page não converte?
crie a tela de perfil no Expo usando o design system do projeto
audite a acessibilidade do onboarding, sem editar
monte o design system deste projeto
```

Para um bom resultado, diga o público e a ação que a tela precisa gerar, e anexe capturas das telas atuais. Em redesign, ela responde primeiro com um veredito e um mapa do que é destaque, apoio, sob demanda ou sai, e espera sua escolha.

## Ferramentas incluídas
Podem ser usadas fora do Claude. Rode a partir da pasta da skill.

| Script | Para quê | Uso |
|---|---|---|
| `lint_ui.py` | valores fixos, duplicação, clichês e falhas de acessibilidade no código | `python3 scripts/lint_ui.py src/` |
| `ds_inventory.py` | componentes e tokens que o projeto já tem | `python3 scripts/ds_inventory.py .` |
| `preserve.py` | conferir que o redesign não perdeu rotas, campos e eventos | `python3 scripts/preserve.py snapshot antes.json src/` e depois `compare` |
| `contrast.py` | contraste WCAG | `python3 scripts/contrast.py "#111" "#fff"` |
| `gate.py` | limitar as rodadas de correção | `python3 scripts/gate.py estado.json src/` |
| `probe.js` | medir a página: contraste, alvo de toque, fonte, overflow | colar no console do navegador |
| `align.js` | medir alinhamento e espaçamento | colar no console do navegador |

Em projeto legado, `lint_ui.py --save-baseline base.json` registra o que já existe e `--baseline base.json` acusa só o que é novo.

## Estrutura
```
SKILL.md        regras, modos, fluxos e gate final
references/     design system, iOS, Next.js e React Native, UX, motion, verificação
scripts/        ferramentas de medição
tests/          testes dos scripts (python3 tests/run.py)
evals/          casos para avaliar a skill
```

## Limites
- O lint é uma triagem por padrões de texto: aponta o que olhar, não prova que há erro nem que não há.
- A sonda não testa leitor de tela, foco por teclado nem contraste sobre imagem.
- Os casos em `evals/` estão definidos, mas ainda não foram executados.
- A skill é escrita em português do Brasil.

## Licença
[MIT](LICENSE).
