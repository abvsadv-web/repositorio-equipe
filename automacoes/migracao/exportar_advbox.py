# -*- coding: utf-8 -*-
"""Exporta TUDO o que a API do ADVBOX devolve para dados/advbox_export/<data>/ (so leitura).

Base da migracao ADVBOX -> Infinitum e backup caso o ADVBOX seja cancelado.
Uso: python automacoes/migracao/exportar_advbox.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comum.config import DADOS_DIR, garantir_dir, hoje, utf8_stdout  # noqa: E402  (carrega o .env)
from comum import advbox  # noqa: E402

LOTE = 100


def paginar(endpoint, extra=None):
    saida, offset = [], 0
    while True:
        params = {"limit": LOTE, "offset": offset, **(extra or {})}
        d = advbox.req("GET", endpoint, params=params) or {}
        dados = d.get("data") if isinstance(d, dict) else d
        dados = dados or []
        saida.extend(dados)
        total = d.get("totalCount") if isinstance(d, dict) else None
        offset += LOTE
        print(f"  {endpoint}: {len(saida)}/{total or '?'}", end="\r")
        if len(dados) < LOTE or (total and len(saida) >= total):
            break
        time.sleep(0.3)
    print()
    return saida


def main():
    utf8_stdout()
    destino = garantir_dir(DADOS_DIR / "advbox_export" / str(hoje()))
    def salvar(nome, obj):
        (destino / f"{nome}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), "utf-8")
        print(f"  -> {nome}.json ({len(obj) if isinstance(obj, list) else 'obj'})")

    salvar("settings", advbox.settings(force=True))
    salvar("clientes", paginar("/customers"))
    salvar("processos", paginar("/lawsuits"))
    salvar("tarefas", paginar("/posts"))
    salvar("financeiro", paginar("/transactions"))
    salvar("ultimos_andamentos", paginar("/last_movements"))

    # documentos: a API exige filtro, entao vai por cliente
    clientes = json.loads((destino / "clientes.json").read_text("utf-8"))
    docs = []
    for i, c in enumerate(clientes, 1):
        try:
            for doc in advbox.listar_documentos(customer_id=c["id"]):
                doc["_customer_id"] = c["id"]
                docs.append(doc)
        except Exception as e:  # cliente sem documento ou erro pontual
            docs.append({"_customer_id": c["id"], "_erro": str(e)[:200]})
        print(f"  documentos: cliente {i}/{len(clientes)}, {len(docs)} itens", end="\r")
        time.sleep(0.2)
    print()
    salvar("documentos_indice", docs)
    print(f"OK: {destino}")


if __name__ == "__main__":
    main()
