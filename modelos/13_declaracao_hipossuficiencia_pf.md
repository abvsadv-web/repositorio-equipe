# 13 — Declaração de hipossuficiência econômica — pessoa física

> **Bloco de preenchimento — não faz parte do documento.** O texto a ser gerado é apenas o que está entre
> os marcadores (comentários HTML) `INICIO_DOCUMENTO` e `FIM_DOCUMENTO`. Convenções: ver `README.md`.

| Campo | O que é | De onde vem |
|---|---|---|
| `{{cliente_nome}}`, `{{cliente_nacionalidade}}`, `{{cliente_estado_civil}}`, `{{cliente_profissao}}` | Qualificação do declarante | Ficha de cadastro / documento de identidade |
| `{{cliente_rg}}` / `{{cliente_rg_orgao}}` / `{{cliente_cpf}}` | Documentos | Documento de identidade |
| `{{cliente_endereco}}` | Endereço completo com CEP | Comprovante de endereço |
| Bloco `{{#renda_informada}}` / `{{renda_mensal}}` | Opcional: renda mensal do declarante (número e extenso) | Entrevista com o cliente; holerite / extrato do benefício |
| Bloco `{{#dependentes_informados}}` / `{{numero_dependentes}}` | Opcional: número de dependentes | Entrevista com o cliente |
| Bloco `{{#trabalhista}}` | Ligar quando a declaração for usada na Justiça do Trabalho | Tipo de processo |
| `{{cidade_assinatura}}` / `{{data_assinatura}}` | Local e data | Gerado na emissão |

**Notas de uso**

1. Fundamentos: art. 5º, LXXIV, da Constituição; arts. 98 e 99, § 3º, do CPC (presume-se verdadeira a alegação de insuficiência deduzida exclusivamente por pessoa natural); art. 1º da Lei nº 7.115/1983 (declaração de pobreza firmada pelo interessado ou por procurador bastante presume-se verdadeira).
2. O advogado só pode assinar a declaração pelo cliente se a procuração tiver **poder específico** para isso (art. 105, *caput*, parte final, do CPC). Os modelos 01 já trazem o bloco `{{#hipossuficiencia}}`; ligar o bloco quando for pedir gratuidade. Preferir sempre a assinatura do próprio cliente.
3. **Justiça do Trabalho:** a gratuidade é deferida a quem recebe salário igual ou inferior a 40% do limite máximo dos benefícios do RGPS (art. 790, § 3º, da CLT); acima disso, exige comprovação de insuficiência (§ 4º). Ligar o bloco `{{#trabalhista}}` e juntar holerites / CTPS quando a renda passar do limite.
4. O juiz pode indeferir se houver nos autos elementos que contrariem a declaração (art. 99, § 2º, do CPC). Conferir, antes de pedir, se o cliente tem patrimônio ou renda incompatíveis — a má-fé gera multa de até o décuplo das despesas processuais (art. 100, parágrafo único, do CPC).
5. A gratuidade não afasta a condenação em honorários de sucumbência; apenas suspende a exigibilidade por 5 anos (art. 98, §§ 2º e 3º, do CPC).

---

<!-- INICIO_DOCUMENTO -->

# DECLARAÇÃO DE HIPOSSUFICIÊNCIA ECONÔMICA

**{{cliente_nome}}**, {{cliente_nacionalidade}}, {{cliente_estado_civil}}, {{cliente_profissao}}, portador(a) da cédula de identidade RG nº {{cliente_rg}} — {{cliente_rg_orgao}}, inscrito(a) no CPF sob o nº {{cliente_cpf}}, residente e domiciliado(a) em {{cliente_endereco}}, **DECLARA**, para os fins do art. 5º, inciso LXXIV, da Constituição Federal, dos arts. 98 e 99 do Código de Processo Civil{{#trabalhista}}, do art. 790, §§ 3º e 4º, da Consolidação das Leis do Trabalho{{/trabalhista}} e da Lei nº 7.115/1983, que não possui condições financeiras de arcar com as custas e despesas processuais e com os honorários advocatícios sem prejuízo do próprio sustento e do sustento de sua família, razão pela qual necessita dos benefícios da gratuidade da justiça.

{{#renda_informada}}Declara, ainda, que sua renda mensal é de aproximadamente {{renda_mensal}}{{#dependentes_informados}} e que possui {{numero_dependentes}} dependente(s) econômico(s){{/dependentes_informados}}.{{/renda_informada}}

Declara estar ciente de que a falsidade desta declaração configura crime previsto no art. 299 do Código Penal e de que, comprovada a má-fé, poderá ser condenado(a) ao pagamento de até o décuplo do valor das despesas processuais, a título de multa, nos termos do art. 100, parágrafo único, do Código de Processo Civil.

Por ser expressão da verdade, firma a presente declaração.

{{cidade_assinatura}}, {{data_assinatura}}.

&nbsp;

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
**{{cliente_nome}}**
CPF nº {{cliente_cpf}}

<!-- FIM_DOCUMENTO -->
