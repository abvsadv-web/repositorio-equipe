---
name: jurisprudencias-ai
description: "MCP \"jurisprudencias\" (jurisprudencias.ai) instalado em 27/11/2026 — busca de jurisprudência STF/STJ/TST/TRTs/TRFs/TJs/CARF; plano grátis 5 buscas/dia"
metadata:
  node_type: memory
  type: reference
  originSessionId: 8763df77-c106-4fd8-9f9f-09be7704dfa0
  modified: 2026-11-27T12:53:14.358Z
---

MCP `jurisprudencias` = https://jurisprudencias.ai/mcp (streamable HTTP), header `Authorization: Bearer jur_...`.
Instalado com `claude mcp add --scope local` (chave em ~/.claude.json, nunca em .mcp.json — repo público).
Mesma chave em `config/.env` como `JURISPRUDENCIAS_API_TOKEN` para scripts.

REST: base https://jurisprudencias.ai/api/v1 — GET /courts; GET /courts/{stj|stf|tst|trt16|trf1|tjma|tjgo|carf...}/decisions?q=&page=&sort_by=&pub_from=&pub_to=;
GET /courts/{id}/decisions/lookup?n=<nº processo> (ementa completa). Sintaxe de q: "frase exata", OR, -termo.

**Limite:** conta no plano grátis = 5 buscas e 10 consultas por dia (API + MCP somados; zera à meia-noite de Brasília).
Assinatura: 500 buscas/dia. Gastar busca com critério; conferir header X-RateLimit-Remaining.

**É o banco de jurisprudência oficial do escritório** (decisão do Dr. Alex, 27/11/2026): toda pesquisa de
precedente começa por ele. Agentes (sem MCP) usam `python -m automacoes.comum.jurisprudencia buscar|ementa`.
Regra gravada em cerebro/REGRAS.md item 2.

Útil para teses ([[tributario-kit-lancamento]], banco de teses) e para o agente peca-tributaria citar precedente real.
