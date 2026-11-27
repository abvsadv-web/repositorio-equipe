---
name: tributario-contratada-alex
description: "Produto tributário (transação/PGFN) é contratado no CNPJ da sociedade individual do Dr. Alex no MA, não na sociedade da Laís; procuração e-CAC no CPF do Alex, 1 ano"
metadata:
  node_type: memory
  type: project
  originSessionId: c35fb5a8-b542-40d5-9cca-f389d2fc66e5
  modified: 2026-11-24T00:24:32.067Z
---

Decisão do Dr. Alex em 23/11/2026, ao lançar o produto tributário (início 24/11/2026):
- **Contratada** do contrato de honorários tributário: ALEX BRUNNO VIANA SOCIEDADE INDIVIDUAL DE ADVOCACIA, CNPJ 60.509.681/0001-40, Rua Bahia nº 11, Nova Imperatriz, Imperatriz/MA, CEP 65.907-432 (dados tirados de contratos dele no Drive). Nº de registro da sociedade na OAB/MA: não localizado, pedir.
- **Procuração eletrônica no e-CAC**: outorgada ao CPF do Dr. Alex, validade de 1 ano.
- Dados com CPF ficam em `dados/` (fora do Git, repositório público), nunca em `modelos/`.

**Why:** a sociedade da Laís é unipessoal (GO) e o vínculo do Alex com ela não está formalizado.
**How to apply:** contrato/procuração do tributário usam os campos `contratada_*` com os dados acima; os demais produtos seguem a sociedade da Laís até decisão contrária. Ver [[usuario-alex]], [[pecas-timbrado-padrao]].
