# CK-TRIB-01 — Documentos e informações do cliente tributário

> **Bloco de preenchimento — não faz parte do documento.** O texto que vai ao cliente é o que está entre os
> marcadores `INICIO_DOCUMENTO` e `FIM_DOCUMENTO` (gerar em .docx no timbrado com
> `automacoes/pecas/modelo_para_timbrado.py`, com `dados/tributario/escritorio_tributario.json`).

Versão 1, 23/11/2026. Dono: Dr. Alex. Usado no POP-TRIB-01 (R1), no POP-TRIB-02 (levantamento) e no POP-TRIB-03 (CAPAG).
Fonte: formulário de passivo fiscal e POPs da mentoria Expansão PAB Tributário, mais o CK-DIAG-02 da casa.

**Para o escritório (não vai ao cliente):**
- Antes da R1 não se pede documento: só dados públicos (lista de devedores da PGFN, `tributario/consulta/`, execuções no
  TRF1 e no TJ, situação no Simples).
- A procuração no e-CAC libera quase todo o resto (POP-TRIB-02). Fazer na própria R1, com o cliente compartilhando a tela.
- O e-CAC de pessoa jurídica exige certificado digital e-CNPJ ou o gov.br do representante em nível prata ou ouro.
- Etapa 3 só se o parecer indicar revisão da CAPAG (agente `avaliador-capag`).
- `{{alex_cpf}}` vem de `dados/` (fora do Git). Outorgado: CPF do Dr. Alex, validade de 1 ano (decisão de 23/11/2026).

---

<!-- INICIO_DOCUMENTO -->

# O QUE PRECISAMOS PARA ANALISAR O PASSIVO FISCAL DA SUA EMPRESA

^**Empresa:** {{cliente_razao_social}} · **CNPJ:** {{cliente_cnpj}}

Para negociar a dívida da sua empresa com a Procuradoria-Geral da Fazenda Nacional (PGFN), precisamos conhecer a situação completa. Quase tudo nós mesmos levantamos nos sistemas oficiais, a partir de uma autorização que você dá no portal da Receita Federal. Abaixo está o que pedimos em cada etapa.

## ETAPA 1: PARA O PARECER (AGORA)

### Autorização no e-CAC (procuração eletrônica)

É a autorização para o advogado consultar os dados fiscais da empresa. Leva 5 minutos e pode ser cancelada a qualquer momento por você.

x) Entre em **cav.receita.fazenda.gov.br** com o certificado digital da empresa (e-CNPJ) ou com o gov.br do representante legal (conta prata ou ouro).

x) No menu à esquerda, clique em **"Autorizações de acesso (procurações)"**.

x) Clique em **"+ Nova autorização"**.

x) Em "Outorgado", informe o CPF **{{alex_cpf}}** (Dr. Alex Brunno Viana da Silva).

x) Em "Vigência", coloque **1 (um) ano** a partir de hoje.

x) Marque **"Todos os serviços autorizados"**.

x) Clique em **"Avançar"**, confira e **assine**. Pronto: nos avise pelo WhatsApp.

### Informações da empresa

| Informação | Resposta |
|---|---|
| Regime tributário (Simples Nacional, Lucro Presumido ou Lucro Real) | |
| Faturamento médio mensal (últimos 12 meses) | |
| Despesas fixas mensais (folha, aluguel, fornecedores) | |
| Quanto a empresa consegue pagar por mês para regularizar a dívida | |
| A empresa já fez parcelamento ou negociação? Algum foi cancelado? Quando? | |
| Há execução fiscal, conta bloqueada ou bem penhorado? | |
| A empresa tem dívida com banco (empréstimo, financiamento, cheque especial)? Valor aproximado | |
| Há débitos estaduais (ICMS) ou municipais (ISS, IPTU)? | |
| Existem outros CNPJs do mesmo grupo ou dos mesmos sócios? Têm dívidas? | |
| Por que regularizar agora? (certidão, licitação, crédito, venda da empresa, outro) | |
| Contador: nome, escritório, telefone e e-mail | |

### Documentos

x) Contrato social e a última alteração (ou a consolidada).

x) Documento de identidade (RG ou CNH) e CPF do representante legal.

x) Comprovante de endereço da empresa.

## ETAPA 2: PARA O CONTRATO (DEPOIS DA PROPOSTA)

x) Dados para a procuração: nome completo, nacionalidade, estado civil, profissão e cargo do representante.

x) E-mail e WhatsApp de quem vai assinar o contrato e aprovar a negociação.

## ETAPA 3: SÓ SE FORMOS PEDIR A REVISÃO DA CAPACIDADE DE PAGAMENTO

A PGFN calcula a capacidade de pagamento da empresa por presunção. Para mostrar a capacidade real, que costuma ser menor e dá direito a desconto maior, precisamos dos documentos contábeis. O seu contador normalmente tem todos.

| # | Documento | Período |
|---|---|---|
| 1 | Balanço Patrimonial (BP) | 2 últimos exercícios e o exercício atual até o último mês fechado |
| 2 | Demonstração do Resultado (DRE) | Mesmo período |
| 3 | Demonstração dos Fluxos de Caixa (DFC) pelo **método direto** | Mesmo período |
| 4 | Imóveis: matrícula atualizada, carnê do IPTU ou ITR e, se houver, avaliação | Atual |
| 5 | Veículos: CRLV e IPVA; se financiado, o contrato | Atual |
| 6 | Relação de credores e dívidas (bancos, fornecedores, trabalhistas, outros tributos) | Atual |
| 7 | Extratos bancários e de aplicações de todas as contas | Últimos 3 meses |
| 8 | Contratos de empréstimo, financiamento e leasing | Vigentes |

Empresa do Simples sem contabilidade completa: o contador monta os demonstrativos a partir do PGDAS-D, do livro caixa e dos extratos. Pessoa física: declaração de Imposto de Renda dos 2 últimos anos.

**Sigilo:** todos os dados são protegidos pelo sigilo profissional do advogado e pela Lei Geral de Proteção de Dados e usados só para o seu caso.

^Dúvidas: WhatsApp **{{alex_whatsapp}}**

<!-- FIM_DOCUMENTO -->
