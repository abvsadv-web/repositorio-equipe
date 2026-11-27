# -*- coding: utf-8 -*-
"""Relatorio de anuncios da Meta (Facebook/Instagram): gasto, cliques, leads e custo por lead.

So le a API — nao altera campanha, por isso nao tem --go.

Uso:
  python automacoes/marketing/relatorio_anuncios.py               # ultimos 7 dias
  python automacoes/marketing/relatorio_anuncios.py --dias 30
  python automacoes/marketing/relatorio_anuncios.py --desde 2026-11-01 --ate 2026-11-15
  python automacoes/marketing/relatorio_anuncios.py --contas      # lista as contas que o token ve
Saida: tabela no terminal + CSV em dados/saida/anuncios_<desde>_<ate>.csv
"""
from __future__ import annotations

import argparse
import csv
import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from automacoes.comum.config import SAIDA_DIR, brl, data_br, garantir_dir, hoje, utf8_stdout  # noqa: E402
from automacoes.comum.meta import MetaCliente, MetaErro, leads  # noqa: E402


def main(argv=None):
    utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dias", type=int, default=7)
    ap.add_argument("--desde")
    ap.add_argument("--ate")
    ap.add_argument("--contas", action="store_true", help="so lista as contas de anuncio")
    ap.add_argument("--fixture", help="JSON de teste (sem rede)")
    a = ap.parse_args(argv)

    try:
        meta = MetaCliente(fixture=a.fixture)
        if a.contas:
            for c in meta.contas():
                ativa = "ativa" if c.get("account_status") == 1 else f"status {c.get('account_status')}"
                print(f"{c['id']}  {c.get('name')}  ({c.get('currency')}, {ativa})")
            return 0

        ate = a.ate or (hoje() - timedelta(days=1)).isoformat()
        desde = a.desde or (hoje() - timedelta(days=a.dias)).isoformat()
        linhas = meta.metricas(desde, ate)
    except MetaErro as e:
        print(f"ERRO Meta: {e}")
        return 1

    print(f"=== Anuncios Meta — {meta.conta_id()} — {data_br(desde)} a {data_br(ate)} ===")
    if not linhas:
        print("Nenhuma campanha com entrega no periodo.")
        return 0

    saida, tot = [], {"gasto": 0.0, "impressoes": 0, "cliques": 0, "leads": 0}
    for l in sorted(linhas, key=lambda x: -float(x.get("spend") or 0)):
        gasto, n = float(l.get("spend") or 0), leads(l)
        reg = {
            "campanha": l.get("campaign_name"),
            "gasto": gasto,
            "impressoes": int(l.get("impressions") or 0),
            "cliques": int(l.get("clicks") or 0),
            "ctr_%": round(float(l.get("ctr") or 0), 2),
            "leads": n,
            "custo_por_lead": round(gasto / n, 2) if n else "",
        }
        saida.append(reg)
        for k in tot:
            tot[k] += reg[k]
        cpl = f"R$ {brl(reg['custo_por_lead'])}" if n else "-"
        print(f"- {reg['campanha']}: R$ {brl(gasto)} | {reg['cliques']} cliques | "
              f"{n} leads | CPL {cpl}")

    cpl_total = f"R$ {brl(tot['gasto'] / tot['leads'])}" if tot["leads"] else "-"
    print(f"TOTAL: R$ {brl(tot['gasto'])} | {tot['impressoes']} impressoes | {tot['cliques']} cliques | "
          f"{tot['leads']} leads | CPL {cpl_total}")

    arq = garantir_dir(SAIDA_DIR) / f"anuncios_{desde}_{ate}.csv"
    with arq.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(saida[0]), delimiter=";")
        w.writeheader()
        w.writerows(saida)
    print(f"CSV: {arq}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
