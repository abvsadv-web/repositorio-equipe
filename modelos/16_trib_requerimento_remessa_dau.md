# 16 — Requerimento administrativo de remessa dos débitos à PGFN (inscrição em Dívida Ativa da União)

> **Bloco de preenchimento — não faz parte do documento.** O texto a ser gerado é apenas o que está entre
> os marcadores (comentários HTML) `INICIO_DOCUMENTO` e `FIM_DOCUMENTO`. Convenções: ver `README.md`.
> Marcação de forma usada pelo gerador de .docx (`automacoes/pecas/modelo_para_timbrado.py`): `#` endereçamento,
> `##` título de seção, `>` citação, `^` linha centralizada, `## ` títulos numerados automaticamente, pedidos `x)` com letras automáticas, `[NOTA: ...]` instrução (sai em amarelo e é apagada
> antes do protocolo).

Adaptado em 23/11/2026 do modelo da mentoria Expansão PAB Tributário (2S Educação). Dispositivos conferidos no
banco de leis do repositório (`tributario/leis/`, textos baixados em 06/11/2026). Tese: T01 do banco de teses.

| Campo | O que é | De onde vem |
|---|---|---|
| `{{delegacia}}` | Município/UF da Delegacia da Receita Federal do domicílio fiscal | Cartão CNPJ / e-CAC |
| `{{cliente_razao_social}}`, `{{cliente_cnpj}}`, `{{cliente_endereco}}` | Requerente | Cartão CNPJ |
| `{{venc_mais_antigo}}`, `{{venc_mais_recente}}` | Datas de vencimento extremas dos débitos | Relatório de Situação Fiscal |
| `{{data_relatorio}}` | Data de emissão do Relatório de Situação Fiscal (**do dia do protocolo**, regra R4) | e-CAC |
| `{{qtd_debitos}}`, `{{valor_total}}` | Quantidade (com extenso) e valor consolidado (com extenso) | Relatório + formulário de débitos |
| `{{edital}}`, `{{data_limite_adesao}}` | Edital PGDAU vigente e data-limite de adesão | **Regularize, conferido no dia** (regra R3) |
| Bloco `{{#decisao_judicial}}` | Só quando já houver liminar/sentença mandando remeter | Autos do MS (modelo 17) |
| `{{cidade_assinatura}}`, `{{data_assinatura}}` | Local e data | Emissão |

**Notas de uso**

1. **Contagem dos 90 dias.** Para débito declarado (DCTF, PGDAS-D, GFIP), o prazo do art. 2º da Portaria MF nº 447/2018
   só começa **30 dias depois da primeira intimação para pagamento** (art. 2º, § 1º, II). Débito parcelado: só depois da
   rescisão definitiva (§ 2º). Débito de baixo valor: só depois de superado o limite de não inscrição (§ 5º). Na prática,
   relacionar apenas débitos vencidos há **mais de 120 dias** e fora de parcelamento.
2. **Protocolo.** Pelo e-CAC, em processo digital, com o formulário de débitos para inscrição (Anexo 2) e o Relatório de
   Situação Fiscal emitido no dia (Anexo 1). Conferir qual serviço usar: a Portaria CORAT nº 313/2026 criou o serviço
   "Consultar a Possibilidade de Inscrição em Dívida Ativa da União" (ponto duvidoso nº 10 do banco de teses).
   Guardar o comprovante na pasta do cliente.
3. **Requerimento antes do MS.** O requerimento prova a inércia e é o Anexo do mandado de segurança (modelo 17).
   Com o edital perto do fim, protocolar o requerimento e impetrar o MS em seguida, sem esperar resposta.
4. **Jurisprudência.** Os dois acórdãos do TRF4 vieram do modelo de origem (status: verificado no modelo). Abrir o inteiro
   teor antes do primeiro uso e trocar o `[CONFERIR]` pela referência confirmada. Se houver precedente do TRF1
   (Maranhão e Distrito Federal), preferir.
5. A transcrição do art. 2º da Portaria MF nº 447/2018 termina em "Dívida Ativa da União (...)" de propósito: o texto
   oficial traz "Lei nº 4.320, de 17 de março de **1946**" (a lei é de **1964**). Não reproduzir o erro.

---

<!-- INICIO_DOCUMENTO -->

# AO DELEGADO DA RECEITA FEDERAL DO BRASIL EM {{delegacia}}

**Ref.:** Requerimento administrativo de remessa de débitos à Procuradoria-Geral da Fazenda Nacional para inscrição em Dívida Ativa da União.

**Interessada:** {{cliente_razao_social}}, CNPJ {{cliente_cnpj}}.

**{{cliente_razao_social}}**, pessoa jurídica de direito privado, inscrita no CNPJ sob o nº {{cliente_cnpj}}, com sede em {{cliente_endereco}}, vem, respeitosamente, por seus advogados signatários, apresentar **REQUERIMENTO ADMINISTRATIVO** de remessa de débitos à Procuradoria-Geral da Fazenda Nacional, pelos fatos e fundamentos a seguir expostos.

## DOS FATOS

A Requerente possui débitos declarados e não pagos perante a Receita Federal do Brasil, com vencimentos entre {{venc_mais_antigo}} e {{venc_mais_recente}}, conforme o Relatório de Situação Fiscal emitido em {{data_relatorio}} (Anexo 1).

Todos esses débitos são exigíveis há mais de 90 (noventa) dias, contados na forma do art. 2º, § 1º, da Portaria MF nº 447/2018, e ainda não foram encaminhados à Procuradoria-Geral da Fazenda Nacional (PGFN) para inscrição em Dívida Ativa da União.

São {{qtd_debitos}} débitos, no valor consolidado de R$ {{valor_total}}, assim discriminados e igualmente relacionados no formulário de débitos para inscrição que instrui este requerimento (Anexo 2):

| Código de receita | Tributo | Período de apuração | Vencimento | Valor atualizado (R$) |
|---|---|---|---|---|
| [0000-00] | [TRIBUTO] | [MM/AAAA] | [DD/MM/AAAA] | [0.000,00] |
| [0000-00] | [TRIBUTO] | [MM/AAAA] | [DD/MM/AAAA] | [0.000,00] |
| **TOTAL** | | | | **{{valor_total}}** |

[NOTA: repetir as linhas conforme o número de débitos. O total tem que bater com o valor citado acima e com o formulário do Anexo 2. Não incluir débito parcelado, com exigibilidade suspensa ou abaixo do limite de inscrição.]

O prazo legal de 90 (noventa) dias para a remessa, previsto no art. 22 do Decreto-Lei nº 147/1967 e no art. 2º da Portaria MF nº 447/2018, foi ultrapassado em relação a todos os débitos acima relacionados.

Em decorrência dessa inércia, a Requerente permanece impedida de aderir às modalidades de transação tributária reservadas aos créditos inscritos em Dívida Ativa da União, notadamente as do Edital PGDAU nº {{edital}}, cujo prazo de adesão se encerra em {{data_limite_adesao}}, o que confere urgência ao pedido.

{{#decisao_judicial}}
## DA DECISÃO JUDICIAL QUE DETERMINA A REMESSA

A Requerente é parte no Mandado de Segurança nº {{ms_numero}}, em trâmite perante {{ms_juizo}}, no qual foi proferida decisão em {{ms_data_decisao}} ({{ms_id_decisao}}), que determinou à autoridade impetrada a remessa dos débitos objeto deste requerimento, nos seguintes termos:

> {{ms_trecho_dispositivo}}

A decisão está em vigor e segue sem cumprimento até a presente data, decorridos {{ms_dias_decorridos}} dias de sua prolação, conforme cópia integral em anexo (Anexo 4).

Assim, o presente requerimento não trata apenas da observância do prazo legal, mas do cumprimento de ordem judicial já existente e exigível.
{{/decisao_judicial}}

## DO FUNDAMENTO LEGAL PARA A REMESSA DOS DÉBITOS

A Lei nº 13.988/2020 disciplina a transação tributária e estabelece, no art. 2º, inciso I, que a transação por proposta individual ou por adesão se realiza na cobrança de créditos inscritos na dívida ativa da União. Para os débitos declarados e não pagos, como os da Requerente, a inscrição em Dívida Ativa é pressuposto do acesso ao benefício.

O dever de remessa está fixado em norma com prazo determinado:

> Decreto-Lei nº 147/1967, art. 22: "Dentro de noventa dias da data em que se tornarem findos os processos ou outros expedientes administrativos, pelo transcurso do prazo fixado em lei, regulamento, portaria, intimação ou notificação, para o recolhimento do débito para com a União, de natureza tributária ou não tributária, as repartições públicas competentes, sob pena de responsabilidade dos seus dirigentes, são obrigadas a encaminhá-los à Procuradoria da Fazenda Nacional da respectiva unidade federativa, para efeito de inscrição e cobrança amigável ou judicial das dívidas deles originadas, após a apuração de sua liquidez e certeza."

> Portaria MF nº 447/2018, art. 2º: "Dentro de 90 (noventa) dias da data em que se tornarem exigíveis, os débitos de natureza tributária ou não tributária devem ser encaminhados pela RFB à Procuradoria-Geral da Fazenda Nacional (PGFN), para fins de controle de legalidade e inscrição em Dívida Ativa da União (...)."

Trata-se de ato vinculado, que a Administração deve praticar de ofício, sob pena de responsabilidade dos dirigentes da repartição. Os Tribunais Regionais Federais reconhecem o direito do contribuinte à observância desse prazo:

> TRIBUTÁRIO. MANDADO DE SEGURANÇA. TRANSAÇÃO TRIBUTÁRIA PREVISTA NA LEI Nº 13.988/2020. DIREITO À INSCRIÇÃO DO DÉBITO EM DÍVIDA ATIVA. Superado o prazo de 90 dias que trata o art. 2º da Portaria MF 447/2018, tem o contribuinte direito à concessão da ordem requerida para exigir da autoridade fiscal o encaminhamento dos débitos pendentes perante a Receita Federal para inscrição em dívida ativa pela PGFN, de modo a viabilizar sua adesão ao programa de transação tributária previsto na Lei nº 13.988/2020. (TRF4, 5052988-32.2022.4.04.7100, Segunda Turma, Rel. Eduardo Vandré Oliveira Lema Garcia, juntado aos autos em 20/07/2023) [CONFERIR inteiro teor]

> TRIBUTÁRIO. AGRAVO DE INSTRUMENTO. PORTARIA MF Nº 447/2018. TRANSAÇÃO ADMINISTRATIVA. REMESSA DE DÉBITOS À PGFN. 1. Conforme a legislação tributária, os débitos fiscais exigíveis devem ser remetidos pela Receita Federal à Procuradoria da Fazenda Nacional no prazo máximo de 90 (noventa) dias para fins de inscrição em dívida ativa (Portaria MF nº 447/2018). 2. Com efeito, a morosidade para a remessa dos débitos à PGFN mostra-se desarrazoada, sendo devida, portanto, a remessa referida. (TRF4, AG 5000987-93.2023.4.04.0000, Segunda Turma, Rel. Maria de Fátima Freitas Labarrère, juntado aos autos em 04/04/2023) [CONFERIR inteiro teor]

Considerando que os débitos relacionados venceram entre {{venc_mais_antigo}} e {{venc_mais_recente}}, o prazo de 90 (noventa) dias está superado quanto a todos eles, o que configura inércia administrativa que impede a Requerente de regularizar o seu passivo nas condições previstas em lei.

## DOS PEDIDOS

Ante o exposto, a Requerente pede:

x) o recebimento e o acolhimento do presente requerimento;

x) a **imediata remessa** à Procuradoria-Geral da Fazenda Nacional dos {{qtd_debitos}} débitos relacionados no quadro acima e no formulário anexo, no valor consolidado de R$ {{valor_total}}, exigíveis há mais de 90 (noventa) dias, para controle de legalidade e inscrição em Dívida Ativa da União;

x) subsidiariamente, caso essa Delegacia entenda haver óbice à remessa de algum dos débitos, que o impedimento seja indicado de forma fundamentada, débito a débito, com a especificação das providências a cargo da Requerente;

x) que as comunicações relativas a este requerimento sejam dirigidas aos advogados signatários.

^Termos em que,
^Pede deferimento.

^{{cidade_assinatura}}, {{data_assinatura}}.

^**{{alex_nome}}**
^{{alex_oab}}
^(Assinado eletronicamente)

**Documentos anexos:**
1. Relatório de Situação Fiscal emitido em {{data_relatorio}};
2. Formulário de débitos para inscrição em Dívida Ativa da União;
3. Procuração e atos constitutivos da Requerente;{{#decisao_judicial}}
4. Cópia integral da decisão proferida no Mandado de Segurança nº {{ms_numero}}.{{/decisao_judicial}}

<!-- FIM_DOCUMENTO -->
