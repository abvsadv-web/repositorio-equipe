---
name: divida-ativa-dados-abertos
description: Varredura de dívida ativa dos clientes sem Chrome/captcha — API ADVBOX + dados abertos PGFN; resultado de 23/11/2026
metadata:
  node_type: memory
  type: project
  originSessionId: fedc44a3-d2db-40dc-b11d-c3cfdb52747a
  modified: 2026-11-24T00:36:55.511Z
---

Em 23/11/2026 a triagem de dívida ativa dos clientes PJ foi feita sem o Chrome: contatos via `advbox.listar_clientes()` (520 contatos, 40 CNPJs de clientes) e cruzamento com os dados abertos da PGFN (dadosabertos.pgfn.gov.br/AAAA_trimestre_NN/, arquivos FGTS, Previdenciario e Sistema_SIDA, ~1,5 GB zip, CSV latin1 com `;`, CNPJ formatado — buscar pela raiz para pegar filiais). A base traz a situação (negociada/SISPAR, a ser ajuizada etc.) e a data de inscrição, o que já permite a triagem de elegibilidade. Defasagem: posição trimestral (a de 3T/2026 é de 30/09/2026).

Resultado: 8 devedores, R$ 3,06 mi no total, R$ 389 mil elegíveis ao Edital 6/10-2026. Nomes e valores por cliente ficam só na planilha local (fora do Git, repositório público).

**Why:** a skill divida-ativa-clientes-advbox depende do Chrome e do captcha do portal; este caminho é mais rápido e dá para repetir a cada trimestre.
**How to apply:** usar na próxima rodada e só conferir no Dívida Aberta/Regularize os casos que interessam. O Mac não tem LibreOffice nem Python ≥3.10, então o recalc.py não roda. Ver [[advbox-integracao]], [[tributario-contratada-alex]].
