# Pesquisa, métricas e experimentos

Usar em greenfield, redesign de fluxo que gera receita ou retenção, e quando alguém disser "não está convertendo". Ajuste pequeno de tela não precisa disto. Quem recruta e observa pessoas é o usuário; você prepara o roteiro e analisa.

## Sumário
1. Métrica antes da tela · 2. Eventos · 3. Desconfiar do número · 4. Entrevista e usabilidade · 5. Síntese · 6. Alternativas · 7. Experimento · 8. Depois do lançamento

## 1. Métrica antes da tela (HEART + Goals–Signals–Metrics)
HEART: satisfação, engajamento, adoção, retenção, sucesso na tarefa. Escolher só as que importam: objetivo → sinal observável → métrica. 3 a 5 no total, cada uma com definição, fonte, linha de base, meta e dono. Sem linha de base: dizer, e o primeiro passo é medir. https://research.google/pubs/pub36299/

## 2. Plano de eventos
| Evento (`objeto_acao`) | Propriedades | Quando dispara | Decisão que responde |
|---|---|---|---|
| `checkout_started` | plano, origem | ao abrir | onde há abandono |

Sem dado pessoal. Seguir a convenção do projeto; **não renomear evento existente**. Disparar e conferir que chegou. Adicionar ferramenta de analytics nova exige ok (e afeta a política de privacidade).

## 3. Desconfiar do número antes de culpar o design
O evento significa o que o nome diz? O denominador mudou? A etapa é obrigatória? Houve release, campanha ou queda na data? Como fica por plataforma? Comparar só janelas e coortes fechadas. Causa é hipótese: escrever o teste que a derrubaria.

## 4. Entrevista e usabilidade
- Perguntar sobre a **última vez** que aconteceu, não sobre o que faria. Não apresentar a ideia antes.
- Sinal forte é compromisso (tempo, reputação, dinheiro), não elogio.
- Usabilidade: 5 a 8 pessoas do público, tarefa sem dica de interface ("você quer remarcar para sexta"), pensar em voz alta. Anotar: concluiu, onde parou, o que esperava.
- Sem acesso a pessoas: avaliações de loja, suporte e busca interna. Dizer que é substituto.

## 5. Síntese
Registrar "X de Y pessoas"; separar observação de interpretação. Confiança alta pede 3+ fontes independentes. Não montar persona com menos de 5 dados por segmento; persona inventada é proibida. Ligar resultado → oportunidade → **ao menos 3 soluções** → experimento.

## 6. Alternativas antes de escolher
Em decisão estrutural (navegação, hero, onboarding, paywall), apresentar 2 ou 3 direções que diferem na **estrutura**, não na cor: esboço, o que ganha, o que custa, sua recomendação. Depois executar só a escolhida.

## 7. Experimento
"Porque observamos X, mudar Y deve causar Z em W." Métrica primária, secundárias e de proteção; amostra e duração definidas antes; não parar cedo. Ordem de grandeza (95% de confiança, poder 80%): base de 5% e ganho relativo de 20% pedem cerca de 8,2 mil pessoas por variante. Sem esse tráfego, não fazer A/B: usar usabilidade e funil.

## 8. Depois do lançamento
Definir antes: o que olhar, quando (ex.: 1 e 2 semanas), e qual número faz voltar atrás. Mudança grande atrás de flag, se o projeto tiver. Desempenho por dado de usuários reais, não só Lighthouse.

## Conversão: complementos
- A promessa do anúncio se repete no hero. No celular, promessa, uma prova e a ação aparecem sem rolar.
- Separar o relatório em: correções imediatas, mudanças grandes, hipóteses a testar.
- Ativação se valida contra retenção posterior. Tour de produto não é o padrão.
