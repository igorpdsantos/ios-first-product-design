# Site de venda: de uma mensagem até o site pronto

Ler sempre que o pedido for site, landing page, página de venda, pré-lançamento ou checkout.
Saiu de um projeto real com dezenas de correções do dono. Ele elogiou partes e chamou uma versão de
“quase lá”; a versão final ainda não tinha aprovação explícita quando o guia foi atualizado.
Cada regra abaixo existe para uma delas não precisar ser pedida de novo.

**Aqui, "limpo e discreto" é defeito.** Ritmo iOS vale para legibilidade e toque. A página de venda
precisa de presença: foto, seções com montagens diferentes, movimento e um motivo para rolar.

## 1. A mensagem de partida

O ideal é o dono mandar isto. O que faltar e puder ser descoberto (docs, código, site atual), descobrir.

    Produto: o que é, para quem, o que a pessoa ganha.
    Onde estão as verdades: repositório, docs, site atual.
    Objetivo: a ação da página (lista, teste, compra) e o número de hoje, se houver.
    Marca: cores, logo, nome como se escreve.
    Concorrentes e sites que eu admiro (e o que gosto em cada um).
    O que eu não quero.
    Fotos e arte: posso baixar de banco gratuito? gerar imagem?
    Entrega: protótipo ou código real; branch; o que nunca mexer.

**Perguntar uma vez só, tudo junto, no começo** (com opções e uma recomendada): público principal;
fundo claro ou escuro; intensidade (sóbrio, vivo, ousado); autorização para baixar fotos; páginas
além da home; o que já pode ser prometido (preço, teste grátis, desconto, data); quantos agentes em
paralelo a máquina aguenta. Depois disso, seguir até o fim sem parar por detalhe reversível.

## 2. Ordem de trabalho

1. **Ler o produto inteiro** e escrever o inventário: tem, não tem, tem pela metade, com a fonte.
2. **Ver o site atual** e anotar o que já é promessa pública (teste grátis, benefícios, campos do
   formulário, links legais). O site novo não pode perder nada disso nem contradizer.
3. **Concorrentes**: abrir no navegador os mais fortes e anotar primeira dobra, linguagem com o
   lead, paleta, ordem das seções, prova, preço, efeitos. O site novo tem de parecer da mesma liga.
4. **Copy** antes do layout.
5. **2 ou 3 direções visíveis** (primeira dobra de verdade, não descrição) e o dono escolhe. Nada de
   outras seções ou páginas antes da escolha: é o que mais evita idas e vindas.
6. **Home completa**, aprovada.
7. **Demais páginas**, já com a moldura da home.
8. **Conferir** (seção 9), **documentar** e entregar em branch (seção 10).

## 3. Primeira impressão

Em 5 segundos, sem rolar: o que é, para quem, por que vale, o que fazer, e vontade de rolar.
- Título grande em linguagem do cliente, sobre a dor ou o ganho. Uma palavra pode alternar.
- Texto à esquerda, imagem grande à direita (no celular, empilhado). Nada sobre a arte que a tape.
- Foto de gente fazendo a atividade do cliente, que se reconheça na hora o segmento.
- CTA com campo ou botão visível e 2 ou 3 garantias curtas embaixo.
- Se não lembra os concorrentes do segmento, refazer.

- Planejar foto de gente desde a primeira versão (pedir a autorização no começo). Só com telas do
  produto, saiu básico.

## 4. Seções

Cada seção com montagem própria. Repertório: título gigante; faixa correndo; frase de manifesto;
cartões grandes que empilham ao rolar, cada um com tela do produto em HTML, selos flutuando e fundo
desenhado sobre o assunto; trilho de recursos; seção de segmentos ou modalidades em grade com foto;
planos; dúvidas; chamada final; rodapé ilustrado e elaborado (marca, frase, links, arte).

Regras:
- **Cartão nunca liso.** Foto ou arte ligada ao assunto daquele cartão. Ondas ou enfeite genérico
  repetido não contam.
- **Cobrir todo o público do produto.** Se o produto atende várias modalidades, ofícios ou
  perfis, todos aparecem; não deixar o site parecer de um só.
- A home não basta: o visitante precisa de **subpáginas** (uma por público, app/como funciona,
  planos, cadastro, confirmação, privacidade, termos). Propor a lista no começo.
- Falar dos diferenciais como resultado para quem compra.
- Fundo vivo que conversa com o que está na frente, sem atrapalhar a leitura, com
  `prefers-reduced-motion`.

## 5. Cor, marca e logo

- **Só cores da marca.** Acento novo "para dar vida" foi recusado mesmo depois de elogiado.
- Padrão: fundo claro; sem neon; sem fundo escuro cansativo. Vida vem de foto, tipografia e
  montagem, não de saturação. Mas tudo em tom pastel claro também é recusado ("calmo demais").
- Nome de marca bicolor é sempre bicolor.
- **Logo é outro projeto.** Usar o nome em tipografia boa e seguir; só abrir estudo se pedirem, com
  poucas opções, sem poluição, deixando claro o segmento (não o significado literal do nome), e sem
  risco de lembrar marca conhecida.
- Um motivo da marca (mascote, forma) aparece em um ou dois lugares, nunca espalhado.

## 6. Imagem e arte

- **Foto real de banco gratuito** para gente e atividade, depois de autorizado. Imagem gerada de
  pessoa lê como falsa e tira a confiança.
- Montar folha de miniaturas, **olhar** e escolher; uma foto por assunto, coerente com o cartão.
  Conferir rosto e corpo cortados no recorte final, e marca de terceiro aparecendo.
- Ícone e desenho simples podem ir como selo sobre a foto.
- Ilustração complexa em SVG feita à mão ou por vetorização automática costuma sair pobre ou
  "zoada". Delegar ao modelo mais forte em desenho, só com o contexto do site, ou não usar.
- Sem recorte de pessoa "saindo do quadro".
- Imagem em alta resolução, sem granulado; vetor sobre fundo variado com transparência.
- Nunca foto sobre informação, nem proporção esticada: `object-fit:cover` com altura definida.

## 7. Verdade

- Todo recurso, número e "vídeo em cada X" conferido no código ou no banco. Trocar o absoluto
  falso pelo verdadeiro.
- Lista do que **não** prometer, escrita antes da copy.
- Sem depoimento, nota, cliente ou contagem inventados. Falta = `[confirmar: …]`.
- **Pré-lançamento:** botão e texto prometem só o que dá para fazer hoje ("Entrar na lista", nunca
  "Testar grátis"), iguais em todas as páginas.
- Checkout de protótipo: aviso de demonstração e nenhum campo real de cartão, CPF ou senha.
- Termos e privacidade: marcar como rascunho para revisão jurídica e respeitar o que o dono já
  decidiu sobre o que publicar.
- Causa de queda no funil sem medição é hipótese. Conferir o que cada etapa do funil conta.

## 8. Construção

- Um montador simples: uma moldura (head, estilo, topo, rodapé, script) e uma pasta de páginas só
  com o miolo. Mudou a moldura, mudou tudo. Ele cria a pasta de saída e roda numa cópia limpa.
- Script da home não pode quebrar as outras páginas: testar se o elemento existe.
- Menu também no celular. Conferir espaçamento duplicado no topo das subpáginas.
- **Agentes:** um por página, com um briefing único (regras deste guia, inventário, classes da
  moldura, arquivos que pode tocar). Respeitar o limite da máquina; um só processo pesado por vez.
  Depois juntar e conferir o conjunto: os agentes não veem uns aos outros.
- Melhoria feita na home (foto, estilo de cartão) se aplica às seções equivalentes das subpáginas.

## 9. Conferir antes de mostrar

- [ ] Capturar **cada página inteira** no desktop e no celular e olhar todas. Só o topo não vale.
  Seções fixas, animadas ou de rolagem lateral precisam ser "abertas" na captura.
- [ ] Isso vale para **cada versão** mostrada, não só a final: procurar foto torta, sobreposta ou cortada.
- [ ] Links e âncoras sem quebra; console sem erro; passos do cadastro percorridos um a um.
- [ ] Texto igual em todas as páginas: nome do CTA, preço, promessa, crédito de foto.
- [ ] O que está no link é o que está nos arquivos (comparar hash), depois da última mudança.
- [ ] Dizer o que não foi testado (animação, aparelho de verdade).

Mostrar ao dono cedo e sempre no mesmo link. Responder curto, na língua dele, sem jargão.

## 10. Fechar

- README na pasta do projeto: links, como montar, decisões, o que não prometer, pendências, não
  testado, fontes das fotos.
- **Uma mensagem pronta** com todas as perguntas que só o negócio responde (preços, data, desconto,
  cobrança, jurídico, e-mails), numeradas, em linguagem simples.
- Branch própria, commit e push quando pedido; nada na branch principal nem em produção sem ok.

## O caminho que funcionou

1. Estudar o produto e os concorrentes.
2. O visual forte cansou: paleta calma, da marca.
3. O calmo ficou sem graça: título gigante, movimento, seções diferentes.
4. Desenho demais: tirar o excesso e pôr fotos reais.
5. Primeira tela no padrão do segmento: texto à esquerda, foto à direita.
6. Arte em cada cartão sobre o próprio assunto.
7. Depois, os demais públicos e as subpáginas.

Elogiado com clareza: as cores no tom da marca, a arte e a posição dos cartões grandes e o rodapé
ilustrado. O que funcionou foi o **meio-termo**: cor da marca sem neon, foto real e montagem variada.

## Retornos que este guia existe para evitar

| O dono disse (resumido) | Regra |
|---|---|
| Vibrante demais, cansa os olhos | 5 |
| Básico, sem cara de agência | 4 |
| Imagem com cara de IA | 6 |
| Falta vida, falta o "tchan" | 4 |
| Essa cor não tem nada a ver com a marca | 5 |
| A primeira impressão não está boa; não parece os concorrentes | 3 |
| Nada lembra o segmento | 3, 6 |
| Arte sobre a informação, proporção errada | 6 |
| Cartão branco liso, enfeite repetido | 4 |
| Você focou só em um tipo de cliente | 4 |
| Exagerou no mascote e nos desenhos | 5, 6 |
| O logo parece de outro ramo | 5 |
| Fotos tortas ou sobrepostas | 6, 9 |
| Todas as páginas e seções estão atualizadas? | 8, 9 |
