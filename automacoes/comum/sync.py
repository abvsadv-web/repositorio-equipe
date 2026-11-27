# -*- coding: utf-8 -*-
"""Cliente do Sync (Atende Direito) via MCP HTTP — processos, autos, intimacoes e prazos (PDPJ/DJEN).

Credencial: SYNC_API_KEY em config/.env (nunca versionar).

Uso na linha de comando (somente leitura, exceto 'tratar_intimacao', que exige --go):
  python -m automacoes.comum.sync ferramentas
  python -m automacoes.comum.sync chamar intimacoes '{"status":"pendentes","itens":20}'
  python -m automacoes.comum.sync chamar autos_processo '{"numero":"0000000-00.0000.0.00.0000","itens":40}'
  python -m automacoes.comum.sync chamar ler_documento '{"documento_id":123}'
  python -m automacoes.comum.sync chamar tratar_intimacao '{"intimacao_id":123}' --go

Respostas grandes: o servidor recusa acima de 60 mil caracteres. Pagine (pagina/itens, cursor,
offset do ler_documento) e nunca conclua nada sobre uma resposta com 'aviso_truncagem'.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

from automacoes.comum import config  # noqa: F401  (carrega config/.env)

URL = os.getenv("SYNC_MCP_URL", "https://api.sync.atendedireito.app/mcp")

# Ferramentas que alteram algo no Sync: so com --go.
ESCRITA = {
    "tratar_intimacao", "desmarcar_prazo", "remarcar_prazo", "registrar_processo", "criar_monitor",
    "criar_mineracao", "bloquear_processo", "desbloquear_processo", "excluir_processo",
    "mover_processo_pasta", "ressincronizar_processo",
}


def _post(payload: dict) -> dict:
    chave = os.getenv("SYNC_API_KEY")
    if not chave:
        raise SystemExit("SYNC_API_KEY ausente em config/.env")
    req = urllib.request.Request(
        URL,
        data=json.dumps(payload).encode(),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Authorization": f"Bearer {chave}",
        },
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read().decode())


def ferramentas() -> list[dict]:
    return _post({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})["result"]["tools"]


def chamar(nome: str, argumentos: dict | None = None, go: bool = False):
    if nome in ESCRITA and not go:
        raise SystemExit(f"'{nome}' altera dados no Sync: rode com --go depois da aprovacao.")
    r = _post({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
               "params": {"name": nome, "arguments": argumentos or {}}})
    if "error" in r:
        raise SystemExit(f"Erro do Sync: {r['error']}")
    texto = r["result"]["content"][0]["text"]
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        return texto


def main(argv: list[str]) -> None:
    config.utf8_stdout()
    go = "--go" in argv
    argv = [a for a in argv if a != "--go"]
    if not argv or argv[0] == "ferramentas":
        for t in ferramentas():
            print(f"- {t['name']}: {t.get('description', '')[:140]}")
        return
    if argv[0] == "chamar" and len(argv) >= 2:
        args = json.loads(argv[2]) if len(argv) > 2 else {}
        out = chamar(argv[1], args, go=go)
        print(json.dumps(out, ensure_ascii=False, indent=1) if not isinstance(out, str) else out)
        return
    print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
