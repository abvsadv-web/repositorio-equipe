# -*- coding: utf-8 -*-
"""Banco de jurisprudencia oficial do escritorio: Jurisprudencias.ai (desde 27/11/2026).

Base: https://jurisprudencias.ai/api/v1 · Auth: Bearer (env JURISPRUDENCIAS_API_TOKEN em config/.env)
Tambem instalado como MCP "jurisprudencias" (escopo local) para a conversa principal do Claude Code.

LIMITE: plano gratis = 5 buscas e 10 consultas por dia (API + MCP somados; zera a meia-noite de Brasilia).
Gaste busca com criterio: termo bem montado, tribunal certo.

Uso (rodar da raiz do repositorio):
  python -m automacoes.comum.jurisprudencia tribunais
  python -m automacoes.comum.jurisprudencia buscar stj '"transacao tributaria" CAPAG' [--pagina 0] [--de 2023-01-01] [--ate 2026-12-31]
  python -m automacoes.comum.jurisprudencia ementa stj 1234567-89.2023.8.10.0040

Sintaxe da busca: termos soltos = todos; "frase exata"; termo1 OR termo2; -termo exclui. Parenteses nao agrupam.
IDs de tribunal: stf, stj, tst, trt1..trt24, trf1..trf6, tj<uf> (tjma, tjgo, tjto, tjpa...), carf.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import requests

from automacoes.comum import config  # noqa: F401  (carrega config/.env)

BASE = "https://jurisprudencias.ai/api/v1"


def _get(endpoint, params=None):
    token = os.getenv("JURISPRUDENCIAS_API_TOKEN")
    if not token:
        raise RuntimeError("JURISPRUDENCIAS_API_TOKEN ausente em config/.env")
    r = requests.get(BASE + endpoint, params=params, timeout=40,
                     headers={"Authorization": f"Bearer {token.strip()}", "Accept": "application/json"})
    restante = r.headers.get("X-RateLimit-Remaining")
    if restante is not None:
        print(f"[jurisprudencias.ai] restam {restante}/{r.headers.get('X-RateLimit-Limit')} hoje", file=sys.stderr)
    if r.status_code == 429:
        raise RuntimeError("Limite diario do Jurisprudencias.ai atingido (429). Tente amanha ou assine o plano.")
    if r.status_code >= 400:
        raise RuntimeError(f"Jurisprudencias.ai {r.status_code}: {r.text[:300]}")
    return r.json()


def tribunais():
    return _get("/courts")


def buscar(tribunal, termo, pagina=0, pub_de=None, pub_ate=None, ordem="publication_date"):
    params = {"q": termo, "page": pagina, "sort_by": ordem}
    if pub_de:
        params["pub_from"] = pub_de
    if pub_ate:
        params["pub_to"] = pub_ate
    return _get(f"/courts/{tribunal}/decisions", params)


def ementa(tribunal, numero):
    """Registro completo de uma decisao (ementa, relator, orgao, datas, link do inteiro teor)."""
    return _get(f"/courts/{tribunal}/decisions/lookup", {"n": numero})


def main():
    config.utf8_stdout()
    p = argparse.ArgumentParser(description="Jurisprudencias.ai - banco de jurisprudencia do escritorio")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("tribunais")
    b = sub.add_parser("buscar")
    b.add_argument("tribunal")
    b.add_argument("termo")
    b.add_argument("--pagina", type=int, default=0)
    b.add_argument("--de")
    b.add_argument("--ate")
    b.add_argument("--ordem", default="publication_date", choices=["publication_date", "trial_date"])
    e = sub.add_parser("ementa")
    e.add_argument("tribunal")
    e.add_argument("numero")
    a = p.parse_args()
    if a.cmd == "tribunais":
        out = tribunais()
    elif a.cmd == "buscar":
        out = buscar(a.tribunal, a.termo, a.pagina, a.de, a.ate, a.ordem)
    else:
        out = ementa(a.tribunal, a.numero)
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
