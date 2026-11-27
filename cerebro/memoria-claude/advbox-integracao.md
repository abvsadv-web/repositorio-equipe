---
name: advbox-integracao
description: "Estado da integração ADVBOX (token, venv, IDs propostos, pendências) e cuidado com o config/.env compartilhado entre sessões."
metadata:
  node_type: memory
  type: project
  originSessionId: 24ee909c-a91d-4958-b02c-e15f884e6813
  modified: 2026-11-17T00:10:55.929Z
---

- Token em `config/.env` (ADVBOX_API_TOKEN). Em 16/11/2026 outra sessão reescreveu o `.env` com credenciais da Meta e apagou o token: **acrescentar linhas, nunca sobrescrever o arquivo**; se o token sumir, conferir antes de concluir que expirou.
- Rodar com `.venv/bin/python` (requests, python-dotenv, python-docx instalados). Importar `automacoes.comum.config` antes de `advbox` (é ele que carrega o .env).
- `config/escritorio.json` (IDs do ADVBOX) ainda NÃO foi criado: a gravação foi bloqueada pela permissão; mapa proposto ao Alex — processo interno "GESTÃO INTERNA" id 13480339; responsáveis Larissa 273982 (cível), Kethelin 295092 (trabalhista), Alex 244685 (tributário), Camila 266418 (controladoria), Laís 256227 (contratos/atendimento/financeiro/RH).
- Corrigido em 16/11/2026 bug em `url_temporaria_documento` (URL com /api/v1 duplicado) — não commitado.
- Pedido pendente do Alex: reabrir no ADVBOX o processo criminal da cliente (marcado encerrado em 21/10) e cadastrar prazo fatal após confirmar a citação no PJe.

**Why:** evitar refazer diagnóstico e não perder o token de novo. **How to apply:** ler antes de mexer em ADVBOX ou no `.env`. Ver [[usuario-alex]].
