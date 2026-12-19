# Design system e componentes (a base de tudo)

Ler antes de escrever qualquer linha de interface. Vale para criar, redesenhar, corrigir e ajustar.

## Sumário
1. As cinco leis · 2. Camadas · 3. Antes de criar: procurar · 4. Onde cada coisa mora · 5. Contrato de componente · 6. Projeto sem design system · 7. Projeto legado · 8. Memória

## 1. As cinco leis
1. **Nada fixo dentro de componente, tela ou função de interface:** cor, espaço, raio, tipo, sombra, duração, z-index, tamanho → token. Texto visível e rótulo acessível → conteúdo/i18n. URL, limite, preço, opção de menu, flag → configuração ou dado.
2. **Nada criado duas vezes:** procurar antes; estender com variante antes de criar.
3. **Tela só compõe:** telas montam componentes e passam dados. Estilo novo nasce no componente, não na tela.
4. **Uma fonte da verdade** por token, componente, texto e constante. Valor derivado é calculado, não copiado.
5. **Mudou na origem:** corrigir o token ou o componente, nunca remendar no uso.

Vale também para lógica de interface: formatação (moeda, data), validação e hooks repetidos viram um só.

Exceções legítimas: `0`, `1`, `100%`, `flex: 1`, o próprio arquivo de tokens, testes e stories. Qualquer outra pede `ui-lint-ignore <id>: <motivo>`.

## 2. Camadas (nesta ordem; uma só importa das de baixo)
```
tokens      primitivo (blue-600) → semântico (accent, space.md) → de componente (só se preciso)
primitivos  Text, Stack, Surface, Icon, Pressable
componentes Button, Field, Sheet, ListRow, EmptyState
padrões     FormSection, PriceTable, FiltersBar
telas       composição + dados
```
Tela nunca usa primitivo de cor; componente nunca importa de tela. Biblioteca do projeto (shadcn, Radix, @expo/ui) entra **como** a camada de primitivos: estender a variante dela, não reescrever.

## 3. Antes de criar: procurar
```bash
python3 scripts/ds_inventory.py <raiz-do-projeto>
```
Depois buscar por sinônimos (`Modal|Dialog|Sheet`, `Card|Tile|Panel`, `Empty|Placeholder`). Decidir e declarar:

| Achou | Fazer |
|---|---|
| Faz o que preciso | Usar |
| Faz quase | Variante ou prop, sem quebrar quem usa |
| Dois parecidos | Apontar, escolher o canônico, migrar os do escopo |
| Nada | Criar na camada certa, com o contrato abaixo |

Proibido: `ButtonNew`, `Card2`, cópia colada com um ajuste.

## 4. Onde cada coisa mora
Seguir a estrutura do projeto. Sem uma, propor:

| O quê | Web | React Native |
|---|---|---|
| Tokens | `app/globals.css` (`@theme`) | `theme/tokens.ts` |
| Primitivos e componentes | `components/ui/` | `components/ui/` |
| Padrões do domínio | `components/<domínio>/` | `components/<domínio>/` |
| Texto | `content/` ou `messages/` (i18n) | `content/` ou `locales/` |
| Configuração | `config/` | `config/` |

## 5. Contrato de componente
- Variantes e tamanhos fechados (união de tipos), nunca `color="#..."` por prop.
- Estados da matriz implementados dentro dele.
- Acessibilidade embutida; rótulo vem por prop.
- Recebe texto e dado; não busca nem escreve frase própria.
- `className`/`style` por último e só para posição.
- Composição (`children`, slots) antes de dezenas de booleanos.
- Documentar: quando usar e quando não usar. Depreciar com substituto.

```tsx
// componente: só tokens, variantes e estados
<Button variant="primary" size="md" loading={saving} onPress={save}>{t.save}</Button>
```

## 6. Projeto sem design system
Criar a fundação **antes** da primeira tela pedida, só com o que o escopo usa: tokens (derivados dos valores que mais aparecem; cor de marca do repositório ou do site oficial, com fonte e data, nunca de memória) → primitivos necessários → arquivo de conteúdo → telas. Sem biblioteca especulativa de 40 componentes.

## 7. Projeto legado com valores fixos
```bash
python3 scripts/lint_ui.py --save-baseline <fora-do-repo>/base.json <raiz>   # antes de editar
python3 scripts/lint_ui.py --baseline <fora-do-repo>/base.json <raiz>        # depois: só o que é novo
```
Regra: **código novo ou tocado nasce no sistema; dívida antiga não aumenta.** O que você editar, migre. Migração do resto é proposta à parte, com contagem e ordem, e só com ok.

## 8. Memória
Ao criar ou mudar decisões, oferecer um `DESIGN.md` curto (tokens, componentes e quando usar, motion, decisões com data). Correção recebida do usuário vira linha ali; se dá para detectar por busca, sugerir regra de lint. Nunca sobrescrever sem ok.
