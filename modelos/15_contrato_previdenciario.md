# 15 — Contrato de prestação de serviços advocatícios — previdenciário

> **Bloco de preenchimento — não faz parte do documento.** O texto a ser gerado é apenas o que está entre
> os marcadores (comentários HTML) `INICIO_DOCUMENTO` e `FIM_DOCUMENTO`. Convenções: ver `README.md`.
> Derivado do modelo 07 (causa avulsa), com as particularidades do previdenciário. **Minuta para validação
> da Dra. Laís e da Dra. Larissa** — o produto previdenciário ainda está `[A CONFIRMAR]` no POP-ATD-02.

| Campo | O que é | De onde vem |
|---|---|---|
| `{{cliente_nome}}` / `{{cliente_qualificacao}}` | Nome e qualificação completa, no formato do modelo 01 | Ficha do cliente |
| `{{beneficio_pretendido}}` | Ex.: "aposentadoria por idade urbana", "benefício por incapacidade temporária", "BPC/LOAS ao idoso", "pensão por morte", "revisão do benefício nº ..." | Ficha de atendimento / análise do CNIS |
| `{{numero_beneficio}}` | Opcional: NB, se já houver requerimento ou benefício | Meu INSS / carta de indeferimento |
| `{{etapas_contratadas}}` | Uma das opções da nota 2 | Proposta |
| `{{percentual_exito}}` | Número + extenso, sem %. Ver nota 3 | Proposta |
| Bloco `{{#parcelas_beneficio}}` / `{{numero_parcelas_beneficio}}` | Opcional: honorários também sobre as primeiras parcelas mensais do benefício concedido | Proposta |
| Bloco `{{#honorarios_fixos}}` / `{{valor_fixo}}` / `{{forma_pagamento_fixo}}` | Opcional: valor fixo (ex.: planejamento previdenciário, requerimento administrativo) | Proposta |
| `{{comarca_atendimento}}`, `{{valor_diligencia}}`, `{{foro_comarca}}`, `{{cidade_assinatura}}`, `{{data_assinatura}}`, `{{testemunha*}}` | — | `README.md` / emissão |

**Notas de uso**

1. Antes de assinar: CNIS, carta de indeferimento (se houver), documentos médicos (incapacidade) ou de tempo especial/rural. A procuração é o modelo 01 (já inclui o INSS) com o bloco `{{#hipossuficiencia}}` ligado, mais o modelo 13.
2. `{{etapas_contratadas}}` — opções:
   (a) "o requerimento administrativo perante o Instituto Nacional do Seguro Social (INSS), incluídos o cumprimento de exigências e o recurso ao Conselho de Recursos da Previdência Social (CRPS)";
   (b) "a ação judicial em face do INSS, em primeiro grau e no recurso ao tribunal ou à turma recursal, até o trânsito em julgado, e o cumprimento de sentença, incluída a expedição de RPV ou precatório";
   (c) as duas anteriores, na ordem em que forem necessárias.
3. **Percentual:** a prática de mercado fica entre 20% e 30% dos atrasados. Limites éticos: os honorários não podem superar o proveito do cliente, somados à sucumbência (art. 50 do CED), e devem observar o mínimo da tabela da OAB do local do serviço (art. 48, § 6º, do CED). Honorários sobre parcelas mensais: limitar a poucas parcelas — cobrança sobre parcelas vincendas por prazo longo tende a ser considerada abusiva `[CONFERIR posição atual do TED da OAB/GO e da OAB/MA]`.
4. Destaque dos honorários contratuais na RPV/precatório: art. 22, § 4º, do EAOAB — juntar este contrato aos autos antes da expedição.
5. Cliente idoso, pessoa com deficiência ou analfabeto: ler o contrato em voz alta, colher assinatura a rogo com 2 testemunhas quando não souber assinar, e entregar cópia.

---

<!-- INICIO_DOCUMENTO -->

# CONTRATO DE PRESTAÇÃO DE SERVIÇOS ADVOCATÍCIOS — PREVIDENCIÁRIO

Pelo presente instrumento particular, as partes abaixo qualificadas celebram contrato de prestação de serviços advocatícios, que se regerá pelas cláusulas seguintes e pela Lei nº 8.906/1994 (Estatuto da Advocacia e da OAB), pelo Regulamento Geral e pelo Código de Ética e Disciplina da OAB.

**CONTRATANTE:** {{cliente_qualificacao}}.

**CONTRATADA:** **{{escritorio_razao_social}}**, sociedade de advocacia inscrita no CNPJ sob o nº {{escritorio_cnpj}} e registrada na OAB/GO sob o nº {{escritorio_registro_oab}}, com sede em {{escritorio_endereco}}, endereço eletrônico {{escritorio_email}}, neste ato representada por sua titular, **{{lais_nome}}**, advogada inscrita na {{lais_oab}}.

## CLÁUSULA PRIMEIRA — DO OBJETO E DA EXTENSÃO DO PATROCÍNIO

1.1. O objeto deste contrato é a prestação, pela CONTRATADA, dos serviços advocatícios necessários à obtenção, pelo(a) CONTRATANTE, de {{beneficio_pretendido}}{{#numero_beneficio}} (NB {{numero_beneficio}}){{/numero_beneficio}}, junto ao Instituto Nacional do Seguro Social (INSS).

1.2. O patrocínio compreende {{etapas_contratadas}}.

1.3. Não estão compreendidos no objeto, e dependerão de contratação própria: a) pedidos de outros benefícios ou revisões não mencionados no item 1.1; b) ações de outra natureza, inclusive em face de terceiros; c) recursos aos tribunais superiores, salvo se previstos no item 1.2; e d) atos não compreendidos na extensão definida no item 1.2.

1.4. A obrigação da CONTRATADA é de meio, e não de resultado. A CONTRATADA não garante a concessão do benefício, o seu valor, o prazo de duração do processo administrativo ou judicial nem a data de pagamento dos atrasados, que dependem de análise do INSS, de perícias e de decisões judiciais.

## CLÁUSULA SEGUNDA — DOS HONORÁRIOS

2.1. **Honorários de êxito.** Concedido ou revisto o benefício, por decisão administrativa, judicial ou acordo, o(a) CONTRATANTE pagará à CONTRATADA honorários de **{{percentual_exito}} por cento** sobre o valor total das parcelas vencidas (atrasados), incluídos correção monetária e juros, pagas administrativamente ou por meio de requisição de pequeno valor (RPV) ou precatório{{#parcelas_beneficio}}, e o mesmo percentual sobre as {{numero_parcelas_beneficio}} primeiras parcelas mensais do benefício implantado{{/parcelas_beneficio}}.

2.2. Os honorários de êxito serão pagos no prazo de 5 (cinco) dias úteis a contar do recebimento dos valores pelo(a) CONTRATANTE. O(A) CONTRATANTE autoriza a CONTRATADA a requerer, nos autos, o destaque dos honorários contratuais na RPV ou no precatório, nos termos do art. 22, § 4º, da Lei nº 8.906/1994, e a reter os honorários de valores que receber em nome do(a) CONTRATANTE, mediante prestação de contas documentada.

2.3. Os honorários de êxito são devidos também na hipótese de acordo, judicial ou extrajudicial, e quando o benefício for concedido administrativamente após a atuação da CONTRATADA, ainda que em razão de novo requerimento feito pelo(a) CONTRATANTE com base nos documentos e na estratégia elaborados pela CONTRATADA no prazo de 12 (doze) meses.

{{#honorarios_fixos}}2.4. **Honorários fixos.** Além dos honorários de êxito, o(a) CONTRATANTE pagará à CONTRATADA honorários fixos de **{{valor_fixo}}**, {{forma_pagamento_fixo}}, que remuneram o trabalho técnico independentemente do resultado e não são restituíveis após o protocolo do primeiro requerimento ou da primeira peça.{{/honorarios_fixos}}

2.5. **Honorários de sucumbência.** Os honorários de sucumbência pertencem exclusivamente à CONTRATADA (arts. 22 e 23 da Lei nº 8.906/1994) e, somados aos honorários contratuais, não poderão superar o proveito obtido pelo(a) CONTRATANTE (art. 50 do Código de Ética e Disciplina da OAB).

2.6. **Atraso.** Não será emitida duplicata nem levada a protesto fatura relativa a honorários (art. 52 do Código de Ética e Disciplina da OAB). O atraso sujeitará o valor devido a multa de 2% (dois por cento), juros de mora de 1% (um por cento) ao mês e atualização monetária pela variação do IPCA/IBGE.

## CLÁUSULA TERCEIRA — DAS DESPESAS

3.1. Despesas com cópias, autenticações, certidões, postagens, laudos e exames particulares, honorários de assistente técnico e eventuais custas correrão por conta do(a) CONTRATANTE, mediante aprovação prévia, e não estão incluídas nos honorários. Deferida a gratuidade da justiça, ficam dispensadas as despesas processuais por ela abrangidas.

3.2. Audiências, perícias e diligências fora da comarca de {{comarca_atendimento}} serão remuneradas à parte, no valor de {{valor_diligencia}} por ato, acrescido das despesas de deslocamento, salvo se realizadas por meio telepresencial.

## CLÁUSULA QUARTA — DAS OBRIGAÇÕES DO(A) CONTRATANTE

4.1. O(A) CONTRATANTE obriga-se a: a) fornecer informações verdadeiras e completas e todos os documentos solicitados, inclusive laudos, exames, carteiras de trabalho e comprovantes de atividade; b) comparecer às perícias, entrevistas, justificações administrativas e audiências para as quais for convocado(a); c) manter atualizados endereço, telefone e e-mail; d) informar imediatamente qualquer comunicação recebida do INSS e qualquer concessão, pagamento ou crédito de benefício; e e) não firmar requerimento, acordo ou desistência sem a participação da CONTRATADA.

4.2. O(A) CONTRATANTE autoriza a CONTRATADA a acessar, em seu nome, o portal Meu INSS e o Cadastro Nacional de Informações Sociais (CNIS), exclusivamente para a execução deste contrato.

## CLÁUSULA QUINTA — DA EXTINÇÃO

5.1. A revogação do mandato pelo(a) CONTRATANTE não o(a) desobriga do pagamento dos honorários contratados (art. 17 do Código de Ética e Disciplina da OAB). Revogado o mandato, os honorários de êxito serão devidos sobre o proveito que vier a ser obtido, de forma proporcional ao trabalho realizado até a revogação, e os honorários fixos, se previstos, tornam-se integralmente exigíveis.

5.2. A CONTRATADA poderá renunciar ao mandato, observados o art. 112 do Código de Processo Civil e o art. 5º, § 3º, da Lei nº 8.906/1994, fazendo jus aos honorários proporcionais aos serviços prestados.

## CLÁUSULA SEXTA — DO SIGILO E DA PROTEÇÃO DE DADOS

6.1. A CONTRATADA guardará sigilo profissional sobre as informações recebidas, nos termos dos arts. 7º, II, e 34, VII, da Lei nº 8.906/1994 e dos arts. 35 a 38 do Código de Ética e Disciplina da OAB.

6.2. Os dados pessoais do(a) CONTRATANTE, inclusive os dados de saúde, serão tratados exclusivamente para a execução deste contrato e para o exercício regular de direitos em processo administrativo ou judicial (arts. 7º, V e VI, e 11, II, "d", da Lei nº 13.709/2018), com medidas de segurança adequadas.

## CLÁUSULA SÉTIMA — DISPOSIÇÕES FINAIS

7.1. As partes reconhecem a validade da assinatura deste instrumento por meio eletrônico, nos termos do art. 10, § 2º, da Medida Provisória nº 2.200-2/2001, e reconhecem-no como título executivo extrajudicial, nos termos do art. 24 da Lei nº 8.906/1994 e do art. 784, § 4º, do Código de Processo Civil.

7.2. Ficam eleitos os foros das comarcas de Goiânia/GO e de Imperatriz/MA, à escolha da parte que propuser a ação, para dirimir as controvérsias oriundas deste contrato.

E, por estarem justas e contratadas, as partes assinam este instrumento, juntamente com duas testemunhas.

{{cidade_assinatura}}, {{data_assinatura}}.

&nbsp;

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
**CONTRATANTE** — {{cliente_nome}}

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
**CONTRATADA** — {{escritorio_razao_social}}
p. {{lais_nome}} — {{lais_oab}}

**Testemunhas:**

1. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Nome: {{testemunha1_nome}} — CPF: {{testemunha1_cpf}}
2. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Nome: {{testemunha2_nome}} — CPF: {{testemunha2_cpf}}

<!-- FIM_DOCUMENTO -->
