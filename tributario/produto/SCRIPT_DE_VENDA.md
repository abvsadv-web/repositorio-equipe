# Script de venda do produto tributário

Versão 1, 23/11/2026. Adaptado da mentoria Expansão PAB Tributário (POP Closer, POP SDR, formulário SPIN e aula
"Vendendo a Transação Tributária"). Complementa os POPs `POP-TRIB-01` (contato e diagnóstico) e `POP-TRIB-04`
(proposta). Preços: `PRECIFICACAO.md`.

**Regras de linguagem (valem para todos):** dizer "negociação com a PGFN", nunca "Regularize", "edital" ou "transação
por adesão". Desconto é sempre "até 70%" ou "potencial", nunca promessa. Proibido abrir com "tudo bem?" sozinho.
Toda mensagem segue N-A-V-P: **N**ome, **A**ncora na dor, **V**alor, **P**róximo passo.

---

## PARTE 1. PRIMEIRO CONTATO (atendente comercial / robô)

**Quem vale a reunião:** empresa com CNPJ e dívida federal a partir de R$ 100 mil. Só desqualifica se a dívida for
baixa **e** já parcelada, se já tiver advogado tributário ou se for só pessoa física (avaliar com o Dr. Alex).
Dívida alta nunca é motivo de descarte.

### 1.1 Lead que veio do anúncio (resposta em até 5 minutos)

> Olá, [Nome]! Aqui é [atendente], do escritório Torres & Viana Advogados. A partir de agora sou eu que acompanho o seu
> caso. Vi que você quer reduzir a dívida federal da [empresa], na faixa de [faixa]. Fazemos um diagnóstico gratuito
> de 20 minutos com o Dr. Alex Brunno, advogado tributarista, para mostrar quanto dá para reduzir: em muitos casos, o
> potencial é de até 70% em multas e juros. Tenho dois horários: [hoje às __h] ou [amanhã às __h]. Qual fica melhor?

Variações de âncora:
- **Simples Nacional:** "Dívida federal pode tirar a empresa do Simples no começo do ano. Dá para resolver antes."
- **Lucro Presumido ou Real:** "Com a dívida inscrita, a execução fiscal e o bloqueio de conta podem vir a qualquer momento."
- **R$ 100 mil a R$ 400 mil:** "Nessa faixa, a cobrança pode chegar ao CPF dos sócios."

### 1.2 Contato frio (empresa com execução fiscal recém-distribuída, dado público)

> Bom dia, [Nome]. Aqui é [atendente], do escritório Torres & Viana Advogados, especializado em direito tributário.
> Entro em contato porque foi distribuída uma execução fiscal em [data] em nome da [empresa]. Você já tem ciência
> desse processo?

Se sim: "Quando a citação chegar, a Justiça pode bloquear a conta da empresa. Existe forma legal de negociar com até
70% de desconto em multas e juros e suspender o processo. Faz sentido uma conversa de 20 minutos com o Dr. Alex, hoje
à tarde ou amanhã de manhã?"

- "Como conseguiram meus dados?": "A execução fiscal é processo público. Não divulgamos nada a terceiros."
- "Já tenho advogado": "Perfeito, então você está bem acompanhado. Desculpe o incômodo." Encerrar.
- "Manda por escrito": "O número certo só sai depois que o advogado olha o seu caso. São 20 minutos, sem custo."

### 1.3 Antes de agendar, anotar 7 campos (sem eles, não marca)

1. CNPJ
2. Valor aproximado da dívida
3. Regime: Simples, Presumido ou Real
4. Situação: dívida ativa, execução fiscal, citação, parcelamento
5. Gatilho: "O que te fez correr atrás disso agora?" (certidão, licitação, crédito, bloqueio)
6. Quem decide: sócio, cônjuge, contador (convidar todos para a reunião)
7. Data e hora confirmadas

### 1.4 Cadência (quem não responde)

| Toque | Dia | Canal |
|---|---|---|
| 1 | D0 | Texto (1.1 ou 1.2) |
| 2 | D1 | Áudio curto, voz de gente |
| 3 | D2 | Ligação + WhatsApp |
| 4 | D4 | Áudio com um dado do caso ("vi que a dívida da [empresa] está na PGFN desde...") |
| 5 | D6 | Prova social (resultado de cliente, sem nome) |
| 6 | D8 | Ligação, urgência (Selic, execução) |
| 7 | D11 | Áudio sincero ("não quero te incomodar, só não queria que você perdesse isso") |
| 8 | D15 | Despedida ("vou encerrar por aqui; se mudar, é só chamar") e vai para nutrição |

**Confirmação da R1:** no agendamento, na véspera e 1 hora antes. Faltou: 3 mensagens por dia durante 7 dias até
reagendar.

---

## PARTE 2. R1: DIAGNÓSTICO GRATUITO (Dr. Alex, 30 minutos)

**Antes da reunião (15 minutos):** rodar `python tributario/consulta/consultar_cnpj.py <cnpj>` (lista de devedores da
PGFN, sócios, inscrições), consultar execuções no TRF1 e no TJ e a situação no Simples. Ter na tela: passivo
público, execuções e o principal achado.

**1. Abertura (0 a 5 min)**
> [Nome], obrigado pelo seu tempo. Já analisei a situação da [empresa] com as informações públicas e tenho coisas
> importantes para te mostrar. Antes, me conta: há quanto tempo você está nesse ramo?

**2. Situação (5 a 10 min)**
- Quando você ficou sabendo dessas dívidas?
- Tem parcelamento ativo hoje, na Receita ou na PGFN? Já teve algum cancelado? Quando?
- A empresa é do Simples? Recebeu aviso de exclusão?
- Já foi citado em execução fiscal?
- Faturamento médio por mês?
- **A empresa tem dívida com banco?** (sinal de falta de caixa, bom para a revisão da CAPAG)
- Tem débitos estaduais ou municipais? Outros CNPJs no grupo?

**3. Problema (10 a 15 min)**
- Está precisando de certidão negativa para alguma coisa? Licitação, financiamento, cliente grande?
- Já teve conta bloqueada?
- O que o seu contador tem orientado?
- Mostrar a tela: "Levantei nos dados públicos da PGFN: a dívida é de R$ [X], e tem um detalhe importante: [achado]."

**4. Implicação (15 a 20 min). A parte mais importante. Ainda não fale da solução.**
- "Pela Selic, em 12 meses essa dívida passa de R$ [X] para R$ [X × 1,14]."
- "Se bloquearem a conta da empresa hoje, como você paga a folha do mês?"
- "Se a cobrança chegar ao seu CPF, como fica o patrimônio da sua família?"
- Depois da pergunta: **silêncio**. Deixe o cliente falar.

**5. Necessidade e solução (20 a 25 min)**
> Se existisse uma forma prevista em lei de pagar essa dívida em até 145 meses, com até 70% de desconto em multas e
> juros, faria sentido analisar?

Explicar em 3 frases: a Lei nº 13.988/2020 permite a negociação com a PGFN; quem define o desconto é a capacidade de
pagamento (CAPAG) que a PGFN atribui à empresa, que é presumida e pode ser revista; débito parado na Receita há mais
de 90 dias precisa ser mandado para a PGFN, e nós fazemos isso. Comparar: parcelamento comum (entrada de 10% a 20%,
60 vezes, sem desconto) x negociação com a PGFN.

Avisar: "Uma negociação que cai deixa a empresa 2 anos sem poder negociar de novo. Por isso não pode ser feita no
improviso."

**6. Venda do parecer (25 a 30 min)**
> Para te dar um número certo e uma proposta justa, eu preciso entrar nos dados sigilosos da empresa no e-CAC.
> Funciona como médico: ele não receita sem ver o exame. O parecer é esse exame. Em até 48 horas eu te entrego o
> passivo real, a sua classificação, o desconto possível e o caminho. O investimento é de R$ 497, que você paga só na
> entrega, sem compromisso de contratar.

Sair da reunião com:
1. **A procuração no e-CAC feita ali mesmo**, com o cliente compartilhando a tela (5 minutos, passo a passo no CK-TRIB-01).
2. **A R2 marcada** para daqui a 48 horas, com o decisor presente.

---

## PARTE 3. R2: ENTREGA DO PARECER E PROPOSTA (Dr. Alex, 40 minutos)

1. **Abertura:** "Analisei a fundo a situação da [empresa]. Tenho boas notícias e um mapa de ação."
2. **Os três números:** passivo real (Receita e PGFN), classificação e desconto possível, economia estimada em reais.
3. **O adversário é o governo, não o cliente:** "O senhor concorda que tem condição de pagar R$ [CAPAG presumida] em 60
   meses? A PGFN entende que sim. É isso que vamos contestar."
4. **O custo de não fazer nada:** a Selic, a execução, o bloqueio, o CPF dos sócios.
5. **Escopo** do caso (as etapas do parecer).
6. **Âncora, desconto, proposta e retorno** (`PRECIFICACAO.md`, seção 3).
7. **Cobrar o parecer** (Pix ou link do Asaas).
8. **Fechamento:** "Posso te mandar o contrato agora pelo WhatsApp para assinar digitalmente?"

Se não fechar: descobrir a objeção real e marcar o retorno com data (até 48 horas). Assinou: reunião de início em até
24 horas (POP-ATD-03 e POP-TRIB-05).

---

## PARTE 4. OBJEÇÕES

| O cliente diz | Responder |
|---|---|
| "É caro" | Não dar desconto. "A dívida é R$ [X], a economia estimada é R$ [Y] e os honorários somam R$ [Z]: o retorno é de [Y/Z] vezes." Se insistir, mudar a forma (`PRECIFICACAO.md`, seção 2). |
| "Não tenho dinheiro para o honorário" | "O fixo é em 12 vezes e o êxito só existe se a economia acontecer, e é parcelado." |
| "Já tentei parcelar" | "São coisas diferentes. O parcelamento comum não tem desconto e pede entrada. A negociação com a PGFN dá até 70% de desconto em multas e juros e até 145 meses." |
| "A dívida é grande demais, não tem jeito" | Mostrar caso real parecido e a Lei nº 13.988/2020. |
| "Vou falar com o meu contador" | "Ótimo, vamos fazer uma reunião nós três. O contador ajuda com os documentos da CAPAG; o trabalho jurídico é outro." |
| "Isso é golpe?" | "Tudo é feito no portal oficial da PGFN e os pagamentos são por DARF emitido pelo próprio governo. Posso te mostrar o portal agora na tela." |
| "Vou pensar" | "Claro. Me ajuda a entender: é o valor, a forma de pagamento ou alguma dúvida técnica?" Tratar a resposta e marcar data. |
| "Não conheço vocês" | Depoimentos, avaliações do Google, decisões obtidas. "Avalie o parecer primeiro; ele não te obriga a nada." |
| "Meu contador não libera o acesso" | Oferecer termo de confidencialidade antes da procuração. |
| "Te mando o relatório fiscal, não precisa de procuração" | "Só com o relatório não dá: preciso cruzar parcelamentos, adesões anteriores, débitos parados na Receita e os vetores da CAPAG, e isso só aparece no e-CAC." |
| "Já sei a minha CAPAG" | "Saber a letra não basta: o parecer mostra quais vetores dá para contestar." |
| "O parecer é caro" | "Não tem vínculo nem exclusividade." Em último caso: "se fechar, os R$ 497 saem da primeira parcela." |

**O que nunca se diz:** "vou te dar 70%", valor de honorário antes da R2 (o atendente nunca fala de preço), prazo
garantido, "o seu caso está ganho".
