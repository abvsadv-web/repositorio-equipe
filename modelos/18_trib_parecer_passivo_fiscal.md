# 18 — Parecer jurídico: passivo fiscal federal e estratégia de negociação

> **Bloco de preenchimento — não faz parte do documento.** O texto a ser gerado é apenas o que está entre
> os marcadores (comentários HTML) `INICIO_DOCUMENTO` e `FIM_DOCUMENTO`. Convenções: ver `README.md`.
> Marcação de forma usada pelo gerador de .docx (`automacoes/pecas/modelo_para_timbrado.py`): `#` título,
> `## ` títulos numerados automaticamente, `>` citação, `^` linha centralizada, `[NOTA: ...]` instrução (sai em
> amarelo e é apagada antes de enviar).

Reescrito em 23/11/2026 a partir do modelo da mentoria Expansão PAB Tributário (2S Educação). O original trazia números
de um caso real e datas de edital já vencidas (edital 11, adesão até 29/05/2026, corte em 01/11/2025): nada disso foi
aproveitado. Este parecer é a entrega da etapa 3 do método (POP-TRIB-03) e a base da proposta comercial (POP-TRIB-04).

| Campo | O que é | De onde vem |
|---|---|---|
| `{{cliente_razao_social}}`, `{{cliente_cnpj}}`, `{{cliente_regime}}`, `{{cliente_porte}}` | Consulente, regime (Simples, presumido, real) e porte (ME, EPP, demais) | Cartão CNPJ / contabilidade |
| `{{data_base}}` | Data dos relatórios usados (e-CAC e Regularize) | Relatórios |
| `{{valor_rfb}}`, `{{valor_pgfn}}`, `{{valor_total}}` | Passivo na Receita Federal, na PGFN e total | Relatório de Situação Fiscal / Regularize |
| `{{capag_presumida}}`, `{{classificacao}}` | CAPAG presumida e classificação do crédito (A a D) | Regularize |
| Blocos `{{#execucoes}}`, `{{#parcelamentos}}`, `{{#impedimento}}`, `{{#remessa}}`, `{{#revisao_capag}}`, `{{#tis}}` | Liga só o que existe no caso | Relatório de passivo (`tributario/ia/`) e agente `avaliador-capag` |
| `{{edital}}`, `{{data_limite_adesao}}`, `{{data_corte}}`, `{{desconto_maximo}}`, `{{prazo_maximo}}` | Edital vigente e condições da modalidade do cliente | **Regularize e texto do edital, no dia** (regra R3) |
| `{{achados_nulidade}}`, `{{achados_prescricao}}` | Resultado da análise de origem (ou "Não foram identificados...") | Relatório de passivo |
| `{{estrategia_etapas}}`, `{{conclusao}}` | Etapas recomendadas e conclusão | Dr. Alex |
| `{{data_parecer}}` | Data do parecer, por extenso | Emissão |

**Notas de uso**

1. **Linguagem para o cliente** (banco de teses, regras de linguagem): dizer "negociação com a PGFN", não "Regularize"
   nem "transação por adesão"; sem travessão; frases curtas. O parecer é lido pelo empresário, não pelo juiz.
2. **Sem promessa de resultado** (regra R6). Desconto e prazo são "até", conforme o edital e a classificação.
3. Limites legais conferidos no banco de leis (Lei nº 13.988/2020, art. 11, § 2º, II e III): **65% e 120 meses** na regra
   geral. Para pessoa física, ME e EPP, o § 3º amplia para **70% e 145 meses** (conferido em 16/11/2026, ver modelo 06).
   O edital pode oferecer menos: usar sempre as condições do edital.
4. **Prescrição.** A LC nº 236/2026 incluiu novas causas de interrupção no art. 174 do CTN (entre elas o protesto da CDA e
   a mediação). Contar a prescrição com o texto atual do banco de leis, nunca de memória e nunca sem as datas.
5. Classificação A ou B não tem desconto (regra R2). Se o cliente estiver em A ou B, o parecer deve tratar da revisão da
   CAPAG (bloco `revisao_capag`) só se o agente `avaliador-capag` confirmar ganho de faixa (regra R1).

---

<!-- INICIO_DOCUMENTO -->

# PARECER JURÍDICO

^**Consulente:** {{cliente_razao_social}}, CNPJ {{cliente_cnpj}}
^**Assunto:** Passivo fiscal federal e alternativas de regularização

## A CONSULTA

A consulente pediu a análise da sua situação fiscal perante a Receita Federal do Brasil e a Procuradoria-Geral da Fazenda Nacional (PGFN), com a indicação dos caminhos para regularizar os débitos federais com o menor custo possível. A análise usou os relatórios do e-CAC e da PGFN emitidos em {{data_base}}, além dos documentos entregues pela empresa.

## A SITUAÇÃO FISCAL EM NÚMEROS

| Item | Situação |
|---|---|
| Regime tributário e porte | {{cliente_regime}}, {{cliente_porte}} |
| Débitos na Receita Federal (ainda não inscritos) | R$ {{valor_rfb}} |
| Débitos inscritos em Dívida Ativa (PGFN) | R$ {{valor_pgfn}} |
| **Total do passivo federal** | **R$ {{valor_total}}** |
| Capacidade de pagamento atribuída pela PGFN | R$ {{capag_presumida}} |
| Classificação do crédito para negociação | {{classificacao}} |

A classificação vai de A a D e mede, na visão da PGFN, a chance de recuperar o crédito. Só as classificações C e D dão acesso a descontos; quanto pior a classificação, maior o desconto possível.

## A ANÁLISE

### Origem dos débitos: prescrição, decadência e nulidades

Antes de negociar, verificamos se algum débito pode ser cancelado, e não apenas pago com desconto. Débito prescrito ou nulo não se negocia: se elimina.

{{achados_prescricao}}

{{achados_nulidade}}

{{#execucoes}}
### Execuções fiscais

{{execucoes_texto}}
{{/execucoes}}

{{#parcelamentos}}
### Parcelamentos e negociações anteriores

{{parcelamentos_texto}}
{{/parcelamentos}}

{{#impedimento}}
### Impedimento de nova negociação

A consulente teve negociação rescindida em {{data_rescisao}}. A lei proíbe nova transação por 2 (dois) anos contados da rescisão (Lei nº 13.988/2020, art. 4º, § 4º), ou seja, até {{fim_impedimento}}. Até lá, as alternativas são as indicadas na estratégia abaixo.
{{/impedimento}}

{{#remessa}}
### Débitos ainda na Receita Federal

Os débitos de R$ {{valor_rfb}} estão na Receita Federal e, por isso, não podem entrar na negociação com a PGFN, que só alcança débitos inscritos em Dívida Ativa (Lei nº 13.988/2020, art. 2º, inciso I). A Receita deveria tê-los enviado à PGFN em até 90 dias (Decreto-Lei nº 147/1967, art. 22, e Portaria MF nº 447/2018, art. 2º) e não o fez.

A solução é pedir a remessa: primeiro por requerimento administrativo e, em seguida, por mandado de segurança com pedido de liminar, para que a inscrição ocorra a tempo do edital. {{#data_corte}}O edital vigente só aceita débitos inscritos até {{data_corte}}; por isso, o mandado de segurança também pedirá que essa data de corte não seja aplicada ao caso. Essa parte do pedido tem decisões favoráveis, mas a questão ainda não está pacificada.{{/data_corte}}
{{/remessa}}

{{#revisao_capag}}
### Revisão da capacidade de pagamento

A capacidade de pagamento atribuída pela PGFN (R$ {{capag_presumida}}) é calculada por presunção, a partir de dados declarados pela empresa. Pela análise contábil, a capacidade real é menor, o que permite pedir a revisão (Portaria PGFN nº 6.757/2022, arts. 27 a 34-B) para melhorar a classificação e, com ela, o desconto. O pedido só pode ser feito uma vez, salvo fato novo, e por isso deve ser instruído com laudo contábil completo.
{{/revisao_capag}}

### Condições de negociação disponíveis

Pelo Edital PGDAU nº {{edital}}, com adesão até {{data_limite_adesao}}, a modalidade aplicável à consulente oferece desconto de até {{desconto_maximo}} sobre multas, juros e encargos e pagamento em até {{prazo_maximo}} parcelas. O desconto nunca alcança o valor principal do tributo (Lei nº 13.988/2020, art. 11, § 2º, inciso I).

{{#tis}}
Pelo valor do passivo, a consulente também pode propor negociação individual simplificada, em que apresenta à PGFN a sua própria proposta de entrada, prazo e desconto, conforme a sua capacidade de pagamento (Portaria PGFN nº 6.757/2022, art. 64). [CONFERIR faixa de valor e requisitos da TIS no texto consolidado]
{{/tis}}

A negociação segue os princípios do art. 2º da Portaria PGFN nº 6.757/2022, entre eles a presunção de boa-fé do contribuinte, a adequação da cobrança à sua capacidade de pagamento e a preservação da atividade empresarial.

## ESTRATÉGIA RECOMENDADA

{{estrategia_etapas}}

[NOTA: listar as etapas em ordem, com prazo de cada uma. Ex.: 1) requerimento de remessa (até DD/MM); 2) mandado de segurança (até DD/MM); 3) revisão da CAPAG; 4) adesão à negociação antes de {{data_limite_adesao}}; 5) acompanhamento mensal das parcelas.]

## RISCOS E CUIDADOS

a) As condições dependem do edital vigente, que pode mudar ou não ser prorrogado. A data-limite de adesão comanda a urgência de todas as etapas.

b) Medidas judiciais têm resultado incerto. A liminar pode ser negada, e há decisões nos dois sentidos.

c) Depois de fechada a negociação, o atraso de parcelas pode levar à rescisão, com perda dos descontos e proibição de nova transação por 2 (dois) anos. O acompanhamento mensal é parte essencial do trabalho.

d) Débitos novos, surgidos depois da negociação, precisam ser pagos em dia, sob pena de rescisão.

## CONCLUSÃO

{{conclusao}}

[NOTA: conclusão em 3 a 5 linhas, direta: o que fazer, em que ordem, até quando e qual o resultado esperado, sempre com "até" e sem promessa.]

É o parecer.

^{{cidade_assinatura}}, {{data_parecer}}.

^**{{alex_nome}}**
^{{alex_oab}}

<!-- FIM_DOCUMENTO -->
