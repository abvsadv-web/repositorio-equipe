# 17 — Mandado de segurança: remessa dos débitos da RFB à PGFN e afastamento da data de corte do edital

> **Bloco de preenchimento — não faz parte do documento.** O texto a ser gerado é apenas o que está entre
> os marcadores (comentários HTML) `INICIO_DOCUMENTO` e `FIM_DOCUMENTO`. Convenções: ver `README.md`.
> Marcação de forma usada pelo gerador de .docx (`automacoes/pecas/modelo_para_timbrado.py`): `#` endereçamento,
> `##` título de seção, `###` subtítulo, `>` citação, `^` linha centralizada, `## ` títulos numerados automaticamente, pedidos `x)` com letras automáticas, `[NOTA: ...]` instrução (sai em
> amarelo e é apagada antes do protocolo).

Adaptado em 23/11/2026 da versão 3 (10/08/2026) do modelo da mentoria Expansão PAB Tributário (2S Educação). A versão
antiga ("MS p_ remessa", autoridade em São Paulo) está superada e não foi aproveitada. Teses: T01, T02, T19 e, no bloco
opcional, T16 do banco de teses. Dispositivos conferidos no banco de leis do repositório (textos de 06/11/2026), com a
ressalva da nota 4.

| Campo | O que é | De onde vem |
|---|---|---|
| Bloco `{{#foro_df}}` / `{{^foro_df}}` | Foro do Distrito Federal (padrão) ou da subseção do domicílio do cliente | Decisão do Dr. Alex (nota 2) |
| `{{vara}}` | Número da vara (deixar em branco para distribuição) ou "___" | — |
| `{{subsecao}}` | Só se `foro_df` for falso. Ex.: "SUBSEÇÃO JUDICIÁRIA DE IMPERATRIZ/MA" | Domicílio do cliente |
| `{{cliente_*}}`, `{{representante_*}}` | Impetrante e representante legal | Cartão CNPJ / contrato social |
| `{{delegacia}}` | Município/UF da Delegacia da Receita Federal | Cartão CNPJ |
| Bloco `{{#data_corte}}` | Pedido de afastamento da data de corte. Exige a autoridade da PGFN no polo passivo | Edital vigente |
| `{{prfn_regiao}}` | Região da Procuradoria Regional da Fazenda Nacional do domicílio (MA = 1ª Região) | — |
| `{{edital}}`, `{{data_limite_adesao}}`, `{{modalidade}}`, `{{data_corte}}`, `{{dispositivo_edital_corte}}` | Edital PGDAU vigente, data-limite, modalidade pretendida, data de corte e artigo do edital que a fixa | **Regularize e texto do edital, no dia** (regra R3) |
| Bloco `{{#requerimento_ecac}}` / `{{processo_ecac}}` | Requerimento administrativo já protocolado (modelo 16) | e-CAC |
| Bloco `{{#tese_isonomia}}` | Quando o cliente não tem caixa para a entrada do parcelamento ordinário | Diagnóstico |
| Bloco `{{#simples}}` / `{{ano_simples}}` | Enquadramento extemporâneo no Simples (tese T16, **status CONFERIR**) | Decisão do Dr. Alex |
| `{{valor_total}}`, `{{valor_causa}}`, `{{prazo_cumprimento}}`, `{{multa_diaria}}` | Valores (com extenso) e prazo da liminar (5 a 10 dias) | Relatório fiscal |

**Notas de uso**

1. **Ordem de trabalho.** Protocolar antes o requerimento administrativo (modelo 16) e juntá-lo; ele prova a inércia
   e responde à alegação de falta de interesse de agir. Anexo 1: Relatório de Situação Fiscal do dia.
2. **Foro.** O art. 109, § 2º, da CF dá ao impetrante a escolha do foro (domicílio, local do ato ou Distrito Federal).
   Para clientes do Maranhão, Pará e Tocantins **o Distrito Federal e o domicílio estão no mesmo tribunal (TRF1)**, o que
   reduz o risco de discussão de competência. Ainda há juízes que vinculam o MS à sede da autoridade: com a data-limite
   do edital próxima, um declínio de competência pode matar a medida, e aí impetrar na subseção do domicílio
   (`foro_df` falso) é o mais seguro.
3. **Litisconsórcio passivo.** O afastamento da data de corte cabe à autoridade da PGFN que aprecia a adesão,
   não ao Delegado da Receita. Sem a PGFN no polo passivo, esse pedido é extinto por ilegitimidade. Se o débito já for
   elegível ao edital, desligar `data_corte`: sai a segunda autoridade, a seção da limitação temporal e os dois pedidos ligados a ela.
4. **Portaria PGFN nº 6.757/2022, art. 41, § 1º, II, "a".** A vedação de edital para crédito inscrito há menos de 90 dias
   foi incluída pela Portaria PGFN nº 1.457/2024 (confirmado em fontes secundárias em 23/11/2026). O texto do banco de
   leis do repositório **não traz essa alínea** (está desatualizado): conferir a redação consolidada no site da PGFN antes
   de transcrever e atualizar o banco.
5. **Contagem dos 90 dias.** Mesmo critério do modelo 16 (art. 2º, § 1º, II, da Portaria MF nº 447/2018): relacionar
   só débitos vencidos há mais de 120 dias, fora de parcelamento e acima do limite de inscrição.
6. **Precedentes.** Todos vieram do modelo de origem (status: verificado no modelo). Abrir o inteiro teor de cada um,
   inclusive o MS 1008865-04.2026.4.01.3400 (8ª Vara Federal Cível/DF), antes do primeiro protocolo, e trocar cada
   `[CONFERIR]` pela referência confirmada. O banco de teses registra decisões contrárias do TRF4 sem número (T19):
   não prometer resultado ao cliente.
7. **Simples (bloco opcional).** O modelo de origem pedia efeitos a 01/01/2026 na fundamentação e a 01/01/2027 no
   pedido. Aqui as duas partes usam o mesmo `{{ano_simples}}`. A tese não tem precedente localizado: usar só com
   decisão expressa do Dr. Alex.
8. Juntar: procuração, atos constitutivos, cartão CNPJ, Relatório de Situação Fiscal, requerimento do modelo 16 com
   comprovante, edital vigente com a data de corte destacada e simulação do Regularize, se houver.

---

<!-- INICIO_DOCUMENTO -->

{{#foro_df}}
# AO JUÍZO DA {{vara}} VARA FEDERAL CÍVEL DA SEÇÃO JUDICIÁRIA DO DISTRITO FEDERAL
{{/foro_df}}
{{^foro_df}}
# AO JUÍZO DA {{vara}} VARA FEDERAL DA {{subsecao}}
{{/foro_df}}

**{{cliente_razao_social}}**, pessoa jurídica de direito privado, inscrita no CNPJ sob o nº {{cliente_cnpj}}, com sede em {{cliente_endereco}}, neste ato representada por seu(sua) sócio(a)-administrador(a), {{representante_nome}}, {{representante_qualificacao}}, inscrito(a) no CPF sob o nº {{representante_cpf}}, vem, respeitosamente, por seus advogados signatários, com fundamento no art. 5º, inciso LXIX, da Constituição Federal e na Lei nº 12.016/2009, impetrar

^**MANDADO DE SEGURANÇA COM PEDIDO DE LIMINAR**

em face de ato omissivo do **DELEGADO DA RECEITA FEDERAL DO BRASIL EM {{delegacia}}**{{#data_corte}} e de ato do **PROCURADOR-REGIONAL DA FAZENDA NACIONAL DA {{prfn_regiao}} REGIÃO**{{/data_corte}}, autoridades vinculadas à União (Fazenda Nacional), pelos fatos e fundamentos a seguir expostos.

{{#foro_df}}
## PRELIMINARMENTE: DA COMPETÊNCIA DA SEÇÃO JUDICIÁRIA DO DISTRITO FEDERAL

O presente mandado de segurança é impetrado na Seção Judiciária do Distrito Federal, foro eleito pela impetrante com fundamento no art. 109, § 2º, da Constituição Federal, que institui competência concorrente para as causas propostas contra a União:

> Art. 109. (...) § 2º As causas intentadas contra a União poderão ser aforadas na seção judiciária em que for domiciliado o autor, naquela onde houver ocorrido o ato ou fato que deu origem à demanda ou onde esteja situada a coisa, ou, ainda, no Distrito Federal.

A norma constitucional institui faculdade em favor do autor, e não do ente público. As consequências patrimoniais do ato impugnado são suportadas pela União, o que qualifica as autoridades impetradas como federais, nos termos do art. 2º da Lei nº 12.016/2009, e atrai a opção constitucional. A Lei nº 12.016/2009 não traz regra de competência territorial; limita-se a definir quando a autoridade coatora é federal. A fixação do foro, portanto, resolve-se pela Constituição.

O Supremo Tribunal Federal, no Recurso Extraordinário nº 627.709/DF, sob repercussão geral (Tema 374), assentou a aplicação do art. 109, § 2º, da Constituição às causas contra autarquias federais. O Superior Tribunal de Justiça, revendo a orientação que vinculava o mandado de segurança à sede funcional da autoridade, admitiu a impetração no foro escolhido pelo impetrante entre os previstos no dispositivo constitucional (Primeira Seção, Conflito de Competência nº 172.020, Rel. Min. Sérgio Kukina). [CONFERIR inteiro teor do RE 627.709 e do CC 172.020]

{{#data_corte}}
Além disso, a pretensão não se esgota em ato de alcance local. O afastamento da limitação temporal de inscrição, adiante pedido, tem por objeto ato normativo de alcance nacional editado pela Procuradoria-Geral da Fazenda Nacional, sediada em Brasília, o que reforça a adequação deste foro.

A viabilidade do foro é atestada por precedente concreto: no Mandado de Segurança nº 1008865-04.2026.4.01.3400, impetrado por sociedade empresária sediada em outro Estado contra o Delegado da Receita Federal do seu domicílio e o Procurador-Regional da Fazenda Nacional da respectiva região, a 8ª Vara Federal Cível desta Seção Judiciária processou e julgou o feito, com liminar deferida em 30 de janeiro de 2026 e segurança parcialmente concedida em 8 de julho de 2026, sem que a competência fosse afastada. [CONFERIR inteiro teor]
{{/data_corte}}

Configurada a competência deste Juízo, requer-se o regular processamento do feito.
{{/foro_df}}

## DOS FATOS

A impetrante possui débitos tributários declarados, vencidos e não pagos, em cobrança administrativa na conta corrente da Receita Federal do Brasil, conforme o Relatório de Situação Fiscal anexo (Anexo 1).

Esses débitos são exigíveis há mais de 90 (noventa) dias, contados na forma do art. 2º, § 1º, da Portaria MF nº 447/2018, e até hoje não foram encaminhados à Procuradoria-Geral da Fazenda Nacional para inscrição em Dívida Ativa da União, em descumprimento ao art. 22 do Decreto-Lei nº 147/1967 e ao art. 2º da referida Portaria. O valor consolidado é de R$ {{valor_total}}.

Por não estarem inscritos em Dívida Ativa, esses débitos não podem ser incluídos nas modalidades de transação da Lei nº 13.988/2020 e da Portaria PGFN nº 6.757/2022, em especial as do Edital PGDAU nº {{edital}}, cujo prazo de adesão se encerra em {{data_limite_adesao}}.

{{#data_corte}}
E a inelegibilidade não decorre apenas da falta de inscrição. Ainda que a remessa seja determinada, a inscrição será feita depois da data de corte fixada no Edital PGDAU nº {{edital}}, que só admite na modalidade {{modalidade}} as inscrições realizadas até {{data_corte}}. O débito entraria na Dívida Ativa já fora do edital, restando à impetrante apenas o parcelamento convencional, sem desconto. A remessa, isoladamente, não entrega o resultado buscado.
{{/data_corte}}

Para afastar qualquer alegação de que os créditos ainda não seriam exigíveis, a impetrante **manifesta, desde já, expressa e irretratável renúncia aos prazos para pagamento** dos débitos em cobrança na Receita Federal do Brasil, e pede a imediata remessa de todos eles à Procuradoria-Geral da Fazenda Nacional.

{{#requerimento_ecac}}
A impetrante, ainda, formalizou requerimento administrativo de remessa no e-CAC, no processo digital nº {{processo_ecac}} (Anexo 2), sem que a autoridade impetrada tenha promovido a remessa devida.
{{/requerimento_ecac}}

## DO CABIMENTO E DO INTERESSE DE AGIR

A autoridade impetrada poderá alegar que a Portaria CORAT nº 313, de 25 de maio de 2026, ao disponibilizar no e-CAC o serviço "Consultar a Possibilidade de Inscrição em Dívida Ativa da União", teria criado via administrativa cujo esgotamento seria condição da impetração. A alegação não procede. O serviço é, como diz o próprio nome, de consulta sobre a possibilidade de inscrição, e não de requerimento da inscrição, de modo que não entrega o que aqui se pede: a efetiva remessa dos débitos à PGFN. Não se pode exigir o esgotamento de uma via que sequer se propõe a deferir o pedido, e o acesso à jurisdição independe do esgotamento da esfera administrativa (art. 5º, inciso XXXV, da Constituição Federal).

A edição da Portaria, ao contrário, reforça a pretensão: é o reconhecimento, pela própria Administração Tributária, de que a inscrição em Dívida Ativa é cabível e de que existe demanda concreta pela sua efetivação. A omissão atacada não decorre de impossibilidade, mas de inércia no cumprimento de dever legal de ofício.

## DO DIREITO À REMESSA DOS DÉBITOS

A Lei nº 13.988/2020 disciplina a transação na cobrança de créditos da Fazenda Pública:

> Art. 2º Para fins desta Lei, são modalidades de transação as realizadas: I - por proposta individual ou por adesão, na cobrança de créditos inscritos na dívida ativa da União, de suas autarquias e fundações públicas, na cobrança de créditos que seja da competência da Procuradoria-Geral da União, ou em contencioso administrativo fiscal; II - por adesão, nos demais casos de contencioso judicial ou administrativo tributário; e III - por adesão, no contencioso tributário de pequeno valor.

No âmbito da Receita Federal, a transação alcança apenas débitos em contencioso administrativo. Para débitos declarados e não pagos, como os da impetrante, a transação pressupõe a prévia inscrição em Dívida Ativa da União.

O art. 22 do Decreto-Lei nº 147/1967 impõe a remessa no prazo de 90 (noventa) dias:

> Art. 22. Dentro de noventa dias da data em que se tornarem findos os processos ou outros expedientes administrativos, pelo transcurso do prazo fixado em lei, regulamento, portaria, intimação ou notificação, para o recolhimento do débito para com a União, de natureza tributária ou não tributária, as repartições públicas competentes, sob pena de responsabilidade dos seus dirigentes, são obrigadas a encaminhá-los à Procuradoria da Fazenda Nacional da respectiva unidade federativa, para efeito de inscrição e cobrança amigável ou judicial das dívidas deles originadas, após a apuração de sua liquidez e certeza.

No mesmo sentido, o art. 2º da Portaria MF nº 447/2018:

> Art. 2º Dentro de 90 (noventa) dias da data em que se tornarem exigíveis, os débitos de natureza tributária ou não tributária devem ser encaminhados pela RFB à Procuradoria-Geral da Fazenda Nacional (PGFN), para fins de controle de legalidade e inscrição em Dívida Ativa da União (...).

A remessa é ato vinculado e de ofício, deflagrado pelo simples decurso do prazo, e independe de provocação do contribuinte. Por isso, a Portaria CORAT nº 313/2026, norma infralegal, não pode transferir ao contribuinte o ônus de requerer o que a lei manda a Administração fazer por iniciativa própria. Admitir o contrário seria permitir que ato administrativo derrogasse prazo fixado em norma superior, em afronta à legalidade.

No caso, os débitos estão vencidos e não pagos há mais de noventa dias, conforme os extratos anexos. Não se pede celeridade num procedimento regular: aponta-se ilegalidade por omissão já consumada. A renúncia expressa aos prazos de pagamento{{#requerimento_ecac}} e o requerimento formal no e-CAC{{/requerimento_ecac}} individualizam o interesse da impetrante na imediata remessa.

A inércia viola, ainda, a razoável duração do processo administrativo (art. 5º, inciso LXXVIII, da Constituição Federal) e a eficiência administrativa (art. 37, caput). Os Tribunais Regionais Federais reconhecem o direito líquido e certo à remessa para viabilizar a transação:

> TRIBUTÁRIO. MANDADO DE SEGURANÇA. TRANSAÇÃO. LEI Nº 13.988/2020. INSCRIÇÃO EM DÍVIDA ATIVA. PRAZO DE 90 DIAS. (...) Considerada a existência de débitos vencidos há mais de 90 (noventa) dias, deve ser mantida a sentença que determinou à autoridade impetrada o encaminhamento dos débitos à PGFN. Remessa oficial desprovida. (TRF3, 3ª Turma, RemNecCiv 5003096-82.2024.4.03.6108, Rel. Des. Fed. Rubens Alexandre Elias Calixto, j. 08/08/2025) [CONFERIR inteiro teor]

> MANDADO DE SEGURANÇA. DÉBITOS JUNTO À RECEITA FEDERAL. ENVIO À PGFN PARA INSCRIÇÃO EM DÍVIDA ATIVA. TRANSAÇÃO/PARCELAMENTO. A inscrição dos débitos é necessária para o exercício do direito à transação, não podendo limitações operacionais justificar a lentidão da Receita Federal. Remessa oficial desprovida. (TRF3, 4ª Turma, RemNecCiv 5012594-51.2023.4.03.6105, Rel. Des. Fed. Marcelo Mesquita Saraiva, j. 12/08/2025) [CONFERIR inteiro teor]

> TRIBUTÁRIO. MANDADO DE SEGURANÇA. DIREITO À INSCRIÇÃO DO DÉBITO EM DÍVIDA ATIVA, PARA QUE POSSA SER OBJETO DE TRANSAÇÃO. LEI Nº 13.988/2020. Presente o direito líquido e certo a que, superado o prazo regulamentar, seja determinado o encaminhamento dos débitos ativos na Receita Federal para inscrição em dívida ativa. (TRF4, 2ª Turma, 5007698-89.2021.4.04.7112, Rel. Alexandre Rossato da Silva Ávila, j. 18/10/2021) [CONFERIR inteiro teor]

No mesmo sentido: TRF3, 3ª Turma, ReO 5000850-02.2022.4.03.6103, j. 29/11/2022; TRF4, 2ª Turma, 5052988-32.2022.4.04.7100, j. 20/07/2023; e TRF5, 3ª Turma, AC 0808258-65.2022.4.05.8100, j. 26/10/2023. [CONFERIR inteiro teor; incluir precedente do TRF1 se localizado]

{{#tese_isonomia}}
A omissão não é neutra. Enquanto os créditos ficam retidos na Receita Federal, a impetrante é afastada das condições oferecidas pela PGFN e fica apenas com o parcelamento ordinário, que exige entrada e não tem desconto. A omissão funciona como meio indireto de cobrança e cria distinção entre devedores cujos créditos foram inscritos no prazo e aqueles que, por demora exclusiva da Administração, seguem impedidos de negociar, em afronta à isonomia (art. 150, inciso II, da Constituição Federal).

Há, ainda, comportamento contraditório da Administração: ao criar o serviço de consulta da Portaria CORAT nº 313/2026, ela reconheceu o cabimento da inscrição; não pode, em seguida, retardar o dever de ofício cuja viabilidade ela mesma proclamou.
{{/tese_isonomia}}

O pedido abrange apenas os débitos exigíveis há mais de 90 (noventa) dias, excluídos os de valor abaixo do limite de inscrição e os de exigibilidade suspensa.

{{#data_corte}}
## DA ILEGALIDADE DA LIMITAÇÃO TEMPORAL DE INSCRIÇÃO PARA FINS DE TRANSAÇÃO

A remessa, por si só, não garante o resultado útil da impetração. O art. 41, § 1º, inciso II, alínea "a", da Portaria PGFN nº 6.757/2022, incluído pela Portaria PGFN nº 1.457/2024, veda a publicação de edital que contemple crédito inscrito há menos de noventa dias:

> [CONFERIR: transcrever o art. 41, § 1º, II, "a", da Portaria PGFN nº 6.757/2022 pela redação consolidada no site da PGFN]

Com base nesse dispositivo, o {{dispositivo_edital_corte}} do Edital PGDAU nº {{edital}} excluiu da modalidade {{modalidade}} as inscrições realizadas após {{data_corte}}. Na prática, a inscrição obtida por ordem judicial nasce inelegível, e a tutela jurisdicional se torna inútil.

A limitação afronta a legalidade. A Lei nº 13.988/2020, ao fixar requisitos e condições da transação, não previu restrição dessa natureza; a Portaria PGFN nº 1.457/2024, nesse ponto, extrapolou o poder regulamentar. O edital agrava o excesso ao transformar a vedação de noventa dias em corte que alcança inscrições muito anteriores à sua publicação.

A regra também fere a razoabilidade: não há justificativa para um entrave que só dificulta a arrecadação e a regularização do contribuinte, contra os objetivos declarados no art. 2º da Portaria PGFN nº 6.757/2022, entre eles o estímulo à autorregularização e a redução da litigiosidade.

E a inscrição tardia decorre de demora exclusiva da Administração. A impetrante não deu causa à perda da data de corte: os débitos deveriam ter sido inscritos no prazo do art. 22 do Decreto-Lei nº 147/1967. Permitir que a Administração oponha ao contribuinte um marco que ela própria deixou passar é transformar a ilegalidade em vantagem para quem descumpriu o dever legal.

A tese já foi acolhida. No Mandado de Segurança nº 1008865-04.2026.4.01.3400, a 8ª Vara Federal Cível da Seção Judiciária do Distrito Federal concedeu parcialmente a segurança em 8 de julho de 2026, consignando que a limitação temporal "afronta o princípio da legalidade, pois a Lei nº 13.988/2020, ao estabelecer os requisitos e as condições para que a União realize transação tributária, não previu qualquer restrição dessa natureza, de maneira que a Portaria PGFN nº 1.457/2024, nesse ponto específico, extrapolou seu poder regulamentar", e determinou à autoridade da PGFN que, ao apreciar a adesão, deixasse de aplicar a limitação. [CONFERIR inteiro teor e transcrição literal]

Não se pede o deferimento da transação, que depende dos demais requisitos verificados pela autoridade competente, mas apenas a remoção do óbice temporal e a regular apreciação do requerimento, com a abertura da conta de transação no Portal REGULARIZE, providência necessária ao cumprimento de decisões dessa natureza.
{{/data_corte}}

{{#simples}}
## DO ENQUADRAMENTO EXTEMPORÂNEO NO SIMPLES NACIONAL COMO REPARAÇÃO DO ATO ILEGAL

[NOTA: tese T16, status CONFERIR. Usar só com decisão expressa do Dr. Alex.]

A omissão da autoridade impetrada não só impede a transação: impede também que a impetrante alcance a regularidade fiscal a tempo de optar pelo Simples Nacional, cuja opção exige a inexistência de débitos com exigibilidade não suspensa (Lei Complementar nº 123/2006, art. 17, inciso V). [CONFERIR art. 17, V, e prazo de opção do art. 16 da LC 123/2006 e da Resolução CGSN nº 140/2018]

Ao buscar a transação, a impetrante demonstra boa-fé e intenção de regularizar o passivo. Penalizá-la com a perda do regime simplificado, por um prazo que não pôde cumprir por culpa exclusiva da Administração, é sanção desproporcional. Ao corrigir a omissão, o Judiciário deve assegurar que a impetrante não suporte as suas consequências: o enquadramento no Simples Nacional com efeitos a 1º de janeiro de {{ano_simples}} é reparação da ilegalidade, e não benefício.
{{/simples}}

## DA LIMINAR

Estão presentes os requisitos do art. 7º, inciso III, da Lei nº 12.016/2009.

**Fundamento relevante.** A autoridade da Receita Federal descumpre o prazo do art. 22 do Decreto-Lei nº 147/1967 e do art. 2º da Portaria MF nº 447/2018{{#data_corte}}, e a limitação temporal de inscrição, criada por norma infralegal sem apoio na Lei nº 13.988/2020, já foi afastada em juízo{{/data_corte}}. Esse quadro impede a adesão à transação e viola o direito líquido e certo de negociar os débitos nas condições oferecidas aos devedores inscritos.

**Risco de ineficácia da medida.** O prazo de adesão ao Edital PGDAU nº {{edital}} termina em {{data_limite_adesao}}, sem garantia de renovação das condições. Concedida a segurança só ao final, a impetrante terá perdido o edital. Além disso, os débitos não inscritos impedem a emissão de certidão de regularidade fiscal, com reflexo imediato em contratações, financiamentos e licitações.

**Ausência de prejuízo à Fazenda.** A remessa não implica renúncia de receita; apenas transfere o crédito ao órgão competente para cobrá-lo e negociá-lo, em linha com os princípios do art. 2º da Portaria PGFN nº 6.757/2022.

## DOS PEDIDOS

Ante o exposto, a impetrante pede:

x) a concessão de **liminar**, sem oitiva prévia da parte contrária, para determinar ao Delegado da Receita Federal do Brasil em {{delegacia}} que, no prazo de {{prazo_cumprimento}} dias, remeta à Procuradoria-Geral da Fazenda Nacional todos os débitos da impetrante exigíveis há mais de 90 (noventa) dias, para inscrição em Dívida Ativa da União;

{{#data_corte}}
x) ainda em liminar, determinar ao Procurador-Regional da Fazenda Nacional da {{prfn_regiao}} Região que, ao apreciar o pedido de adesão à transação do Edital PGDAU nº {{edital}}, deixe de aplicar a limitação temporal do art. 41, § 1º, inciso II, alínea "a", da Portaria PGFN nº 6.757/2022 e do {{dispositivo_edital_corte}} do edital, admitindo as inscrições da impetrante independentemente da data em que realizadas;

x) que se assegure a formalização do requerimento de transação e a abertura da conta de transação no Portal REGULARIZE, na modalidade e no número de parcelas indicados pela impetrante, com a apreciação do pedido à luz dos demais requisitos do edital;
{{/data_corte}}

x) a fixação de multa diária de R$ {{multa_diaria}} em caso de descumprimento, nos termos do art. 537 do Código de Processo Civil;

x) a notificação da{{#data_corte}}s{{/data_corte}} autoridade{{#data_corte}}s{{/data_corte}} impetrada{{#data_corte}}s{{/data_corte}} para prestar informações no prazo legal, por carta precatória se necessário;

x) a ciência à União (Fazenda Nacional), nos termos do art. 7º, inciso II, da Lei nº 12.016/2009;

x) a intimação do Ministério Público Federal;

x) ao final, a **concessão da segurança**, confirmando a liminar, para reconhecer a ilegalidade da omissão e determinar a remessa definitiva dos débitos à Procuradoria-Geral da Fazenda Nacional para inscrição em Dívida Ativa da União{{#data_corte}}, bem como declarar a ilegalidade, no caso concreto, da limitação temporal do art. 41, § 1º, II, "a", da Portaria PGFN nº 6.757/2022 e do {{dispositivo_edital_corte}} do Edital PGDAU nº {{edital}}, determinando à autoridade da PGFN que aprecie o requerimento de adesão independentemente da data de inscrição{{/data_corte}};

{{#simples}}
x) ao final, determinar o enquadramento da impetrante no Simples Nacional com efeitos a 1º de janeiro de {{ano_simples}}, afastado o prazo de opção, como reparação da ilegalidade que impediu a regularização fiscal tempestiva.
{{/simples}}

Dá-se à causa o valor de R$ {{valor_causa}}.

^Termos em que,
^Pede deferimento.

^{{cidade_assinatura}}, {{data_assinatura}}.

^**{{alex_nome}}**
^{{alex_oab}}
^(Assinado eletronicamente)

**Documentos anexos:**
1. Relatório de Situação Fiscal emitido em {{data_relatorio}};
2. Requerimento administrativo de remessa e comprovante de protocolo;
3. Edital PGDAU nº {{edital}}, com a data-limite de adesão{{#data_corte}} e a data de corte{{/data_corte}} destacadas;
4. Procuração, atos constitutivos e cartão CNPJ da impetrante.

<!-- FIM_DOCUMENTO -->
