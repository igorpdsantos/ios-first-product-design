# Lições de campo

Ler antes de redesenhar. Cada linha saiu de um erro ou de um retorno real.

## Julgar antes de mexer
- Design que já está bom não é refeito. Dar o veredito primeiro; às vezes o ganho é só imagem ou ícone melhor.
- Redesenhar é mudar a montagem (o que é destaque, o que aparece, ordem, forma), sem mexer em lógica nem funções. Só trocar acabamento é lido como "não fez".
- Ao corrigir um retorno, não pular para o extremo oposto: “cansa” não pede tudo pálido, “sem vida” não pede encher de mascote e desenho. Mudar uma dose e mostrar.
- Elogio a uma parte ou “quase lá” não é aprovação do todo: registrar como está.

## Fidelidade
- Inventariar funções antes e conferir depois. Já se perderam, sem querer: um botão secundário de um atalho, o concluir de uma lista, curtidas e comentários.
- Não inventar texto, filtro, título cortado nem frase de estado. Item coberto no print vira espaço vazio rotulado.
- Atalho novo para função existente é proposta: dizer e pedir ok.

## Medir e olhar
- Olhar cada versão antes de mostrar, não só a final: foto torta ou sobreposta chega ao dono primeiro.
- A sonda não basta: sempre olhar a captura (já passou saudação gigante, valor quebrado, rodapé comendo a tela).
- Conferir a primeira tela por número (base do último item principal x área visível).
- Busca por texto para "função presente" dá falso positivo e falso negativo: conferir à mão o que ela acusar.
- Script que edita arquivo: confirmar que aplicou antes de capturar; se não, a captura é a antiga.

## O que o dono costuma recusar
- “Básico”, “sem vida”: repetir a mesma montagem. Em página de venda, cada seção tem a sua.
- “Cara de IA”: imagem gerada de pessoas, cartão liso, enfeite repetido.
- “Não tem a ver com a marca”: cor nova sem pedido.
- “Nada lembra o segmento”: falta foto ou objeto do ofício.
- “Focou em um cliente só”: perfis do produto que ficaram de fora.
- “Todas as páginas estão atualizadas?”: melhoria feita em um lugar e não nos equivalentes.
- O site ou app atual já promete coisas (teste grátis, benefícios, campos, links legais): o novo não perde nem contradiz.

## Comparar e delegar
- Comparação entre skills só é justa com o mesmo número de rodadas e uma régua neutra; se não for, dizer.
- Agentes em paralelo precisam de pasta temporária própria: nomes iguais se sobrescrevem.
- Vários agentes: um briefing único (regras, inventário, componentes, arquivos que pode tocar) e conferência do conjunto no fim; um não vê o outro.
- Juntar o melhor de outras abordagens sem trocar a identidade que o usuário já aprovou.

## Limites conhecidos das ferramentas
- `ds_inventory.py` não enxerga componentes em JavaScript puro nem conteúdo em arquivo `.js`.
- Mockup em HTML não prova nada de aparelho, VoiceOver, TalkBack ou React Native.

## Redesenhar a partir de uma referência
- Percorrer tela a tela e tocar no que é interativo: captura de página inteira deixa seções animadas em branco.
- Ler os valores do CSS (cores, fontes, raios) em vez de estimar pela imagem.
- Separar o que é marca da plataforma do que é cor do cliente (white-label) antes de aplicar.
- Levar a linguagem, não a página de venda: textos de marketing e navegação de demonstração ficam de fora.
- Aplicar como camada de tema sobre os mesmos componentes; mudar montagem só onde a referência tem um padrão melhor.
- Entregar a tabela: o que veio, de onde, como foi adaptado, e o que ficou de fora.

## Redesenhar tela a tela
- Cada tela só com o que o print dela mostra. Nada de trazer resumo, atalho ou dado de outra tela; os demais prints servem para entender a lógica.
- Alerta continua alerta: mesma mensagem e mesmas ações. Não inventar etapas nem histórico.
