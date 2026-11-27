# 14 — Declaração de hipossuficiência econômica — pessoa jurídica

> **Bloco de preenchimento — não faz parte do documento.** O texto a ser gerado é apenas o que está entre
> os marcadores (comentários HTML) `INICIO_DOCUMENTO` e `FIM_DOCUMENTO`. Convenções: ver `README.md`.

| Campo | O que é | De onde vem |
|---|---|---|
| `{{cliente_razao_social}}`, `{{cliente_cnpj}}`, `{{cliente_endereco}}` | Dados da empresa | Comprovante do CNPJ / contrato social |
| `{{representante_cargo}}`, `{{representante_nome}}`, `{{representante_cpf}}` | Quem assina pela empresa | Contrato social (cláusula de administração) |
| `{{situacao_financeira}}` | Resumo objetivo da situação: faturamento, prejuízo, dívidas fiscais e bancárias, protestos, recuperação judicial etc. | Diagnóstico do cliente; balanço; Regularize; certidões |
| `{{documentos_anexos}}` | Lista dos documentos que provam a situação (ver nota 2) | Pasta do cliente |
| `{{cidade_assinatura}}` / `{{data_assinatura}}` | Local e data | Gerado na emissão |

**Notas de uso**

1. Para pessoa jurídica **não há presunção**: a gratuidade exige prova da impossibilidade de arcar com os encargos processuais (Súmula 481 do STJ; o art. 99, § 3º, do CPC só presume a insuficiência da pessoa natural). A declaração sozinha não basta — ela **acompanha** os documentos.
2. Documentos que costumam convencer: balanço patrimonial e DRE dos 2 últimos exercícios; extratos bancários dos 3 últimos meses; relatório de dívida ativa (Regularize/PGFN) e certidões positivas; certidões de protesto; declaração do Simples/ECF com prejuízo; folha de pagamento em atraso; decisão de processamento de recuperação judicial, se houver.
3. Alternativas quando a gratuidade integral é improvável: pedir **redução percentual** ou **parcelamento** das custas (art. 98, §§ 5º e 6º, do CPC), ou o diferimento previsto na lei estadual de custas.
4. Nos produtos de assessoria e tributário, a empresa normalmente não é hipossuficiente; usar este modelo só depois da análise do advogado responsável. Má-fé: multa de até o décuplo das despesas (art. 100, parágrafo único, do CPC).

---

<!-- INICIO_DOCUMENTO -->

# DECLARAÇÃO DE HIPOSSUFICIÊNCIA ECONÔMICA — PESSOA JURÍDICA

**{{cliente_razao_social}}**, pessoa jurídica de direito privado, inscrita no CNPJ sob o nº {{cliente_cnpj}}, com sede em {{cliente_endereco}}, neste ato representada por seu(sua) {{representante_cargo}}, **{{representante_nome}}**, inscrito(a) no CPF sob o nº {{representante_cpf}}, **DECLARA**, para os fins do art. 5º, inciso LXXIV, da Constituição Federal, dos arts. 98 e 99 do Código de Processo Civil e da Súmula 481 do Superior Tribunal de Justiça, que não possui condições de arcar com as custas e despesas processuais sem comprometer a continuidade de suas atividades, o pagamento de seus empregados e o cumprimento de suas obrigações essenciais.

A situação econômico-financeira da declarante é, em síntese, a seguinte: {{situacao_financeira}}.

Para comprovar o declarado, apresenta os seguintes documentos: {{documentos_anexos}}.

Declara estar ciente de que a falsidade desta declaração sujeita seus subscritores às sanções do art. 299 do Código Penal e de que, comprovada a má-fé, a declarante poderá ser condenada ao pagamento de até o décuplo do valor das despesas processuais, a título de multa, nos termos do art. 100, parágrafo único, do Código de Processo Civil.

Por ser expressão da verdade, firma a presente declaração.

{{cidade_assinatura}}, {{data_assinatura}}.

&nbsp;

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
**{{cliente_razao_social}}**
CNPJ nº {{cliente_cnpj}}
p. {{representante_nome}} — {{representante_cargo}} — CPF nº {{representante_cpf}}

<!-- FIM_DOCUMENTO -->
