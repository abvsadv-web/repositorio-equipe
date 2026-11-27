# -*- coding: utf-8 -*-
"""Pauta diaria da controladoria (roda as 8h, de segunda a sexta, pelo launchd).

Todo dia:   tarefas do dia (as do Dr. Alex primeiro), prazos fatais do dia e os dos proximos 7 dias.
Segunda:    + pauta da semana (audiencias, pericias, reunioes) e prazos fatais da semana.
Sexta:      + pauta da semana seguinte e prazos fatais da semana seguinte.

Fonte: tarefas do ADVBOX (GET /posts). A agenda do Google entra depois, no passo do Claude
(automacoes/controladoria/pauta_diaria.sh), que le o .md gerado aqui e manda o e-mail.

Saida: dados/pautas/AAAA-MM-DD.md (fora do Git: tem nome de cliente).
Com --go, cria a tarefa "ACOMPANHAMENTO DE DEMANDA" para o Dr. Alex no processo GESTAO INTERNA.

CLI:  .venv/bin/python automacoes/controladoria/pauta_diaria.py [--data 2026-11-30] [--go]
"""
from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta
from pathlib import Path

import automacoes.comum.config  # noqa: F401  (carrega o .env)
from automacoes.comum import advbox

RAIZ = Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "dados" / "pautas"

ALEX = 244685
GESTAO_INTERNA = 13480339          # processo interno do ADVBOX
TIPO_TAREFA = 8757684              # ACOMPANHAMENTO DE DEMANDA

PAUTA = ("AUDIÊNCIA", "PERÍCIA", "REUNIÃO")      # tipos que entram na pauta da semana
NAO_PAUTA = ("AVISAR CLIENTE", "RELATÓRIO", "QUESITOS", "IMPUGNAÇÃO")
DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


def buscar(inicio: date, fim: date) -> list[dict]:
    """Todas as tarefas entre as datas, paginando (a API devolve no maximo 100 por chamada)."""
    out, off = [], 0
    while True:
        r = advbox.req("GET", "/posts", params={"date_start": inicio.isoformat(), "date_end": fim.isoformat(),
                                                "limit": 100, "offset": off})
        dados = r.get("data") or []
        out += dados
        off += len(dados)
        if not dados or off >= int(r.get("totalCount") or 0):
            return out


def _d(s) -> date | None:
    return datetime.strptime(s[:10], "%Y-%m-%d").date() if s else None


def fatal(p) -> date | None:
    """Data fatal da tarefa: date_deadline ou, nas tarefas PRAZO FATAL, a propria data."""
    return _d(p.get("date_deadline")) or (_d(p["date"]) if "PRAZO FATAL" in p["task"] else None)


def pendente(p) -> bool:
    return any(not u.get("completed") for u in p.get("users") or [])


def linha(p, com_data=False) -> str:
    lw = p.get("lawsuit") or {}
    clientes = " / ".join(c["name"].title() for c in lw.get("customers", [])[:2]) or "-"
    proc = lw.get("process_number") or "sem nº"
    resp = ", ".join(u["name"].split()[0].title() + (" (já concluiu a parte dele)" if u.get("completed") else "") for u in p.get("users") or [])
    nota = " ".join((p.get("notes") or "").split())[:160]
    d = _d(p["date"])
    hora = p["date"][11:16] if p["date"][11:16] not in ("", "00:00") else ""
    pre = f"{DIAS[d.weekday()]} {d:%d/%m} {hora} · " if com_data else (f"{hora} · " if hora else "")
    local = f" · {p['local']}" if p.get("local") else ""
    return f"- {pre}**{p['task']}** · {clientes} · {proc} · {resp}{local}" + (f"\n  _{nota}_" if nota else "")


def montar(hoje: date) -> tuple[str, str]:
    dow = hoje.weekday()
    seg = hoje - timedelta(days=dow)
    semanas = []
    if dow == 0:
        semanas.append(("DESTA SEMANA", seg, seg + timedelta(days=6)))
    if dow == 4:
        semanas.append(("DA PRÓXIMA SEMANA", seg + timedelta(days=7), seg + timedelta(days=13)))
    fim = max([hoje + timedelta(days=7)] + [s[2] for s in semanas])
    tarefas = buscar(hoje - timedelta(days=45), fim)   # 45 dias para tras pega fatal marcado em tarefa antiga

    do_dia = [p for p in tarefas if _d(p["date"]) == hoje]
    alex = [p for p in do_dia if any(u["user_id"] == ALEX for u in p["users"])]
    outros = [p for p in do_dia if p not in alex]
    fatais_hoje = [p for p in tarefas if fatal(p) == hoje]
    prox = sorted([p for p in tarefas if fatal(p) and hoje < fatal(p) <= hoje + timedelta(days=7) and pendente(p)],
                  key=fatal)

    L = [f"# Pauta de {DIAS[dow]} {hoje:%d/%m/%Y}", ""]
    L += [f"## Prazos fatais de HOJE ({len(fatais_hoje)})"]
    L += [linha(p) + ("" if pendente(p) else "  ← CONCLUÍDA por todos") for p in fatais_hoje] or ["- Nenhum."]
    L += ["", f"## Suas tarefas de hoje - Dr. Alex ({len(alex)})"] + ([linha(p) for p in alex] or ["- Nenhuma."])
    L += ["", f"## Demais tarefas da equipe hoje ({len(outros)})"] + ([linha(p) for p in outros] or ["- Nenhuma."])
    L += ["", "## Prazos fatais dos próximos 7 dias (pendentes)"]
    L += [f"- **{fatal(p):%d/%m}** " + linha(p)[2:] for p in prox] or ["- Nenhum."]

    for titulo, ini, fi in semanas:
        sem = [p for p in tarefas if ini <= _d(p["date"]) <= fi]
        pauta = sorted([p for p in sem if any(k in p["task"] for k in PAUTA) and not any(k in p["task"] for k in NAO_PAUTA)],
                       key=lambda p: p["date"])
        fts = sorted([p for p in tarefas if fatal(p) and ini <= fatal(p) <= fi], key=fatal)
        L += ["", f"## Pauta {titulo} ({ini:%d/%m} a {fi:%d/%m}) - audiências, perícias e reuniões no ADVBOX"]
        L += [linha(p, True) for p in pauta] or ["- Nenhuma no ADVBOX."]
        L += ["", f"## Prazos fatais {titulo}"]
        L += [f"- **{fatal(p):%d/%m}** " + linha(p)[2:] + ("" if pendente(p) else "  ← CONCLUÍDA por todos") for p in fts] or ["- Nenhum."]

    resumo = (f"PAUTA {hoje:%d/%m/%Y}: {len(fatais_hoje)} prazo(s) fatal(is) hoje, {len(alex)} tarefa(s) sua(s), "
              f"{len(prox)} fatal(is) nos próximos 7 dias.")
    return "\n".join(L) + "\n", resumo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--go", action="store_true", help="cria a tarefa no ADVBOX")
    a = ap.parse_args()
    hoje = date.fromisoformat(a.data) if a.data else date.today()
    md, resumo = montar(hoje)
    SAIDA.mkdir(parents=True, exist_ok=True)
    arq = SAIDA / f"{hoje.isoformat()}.md"
    arq.write_text(md, encoding="utf-8")
    print(md)
    print(f"[salvo em {arq}]")
    nota = resumo + "\n\n" + md.replace("**", "").replace("_", "")
    r = advbox.criar_tarefa(GESTAO_INTERNA, TIPO_TAREFA, [ALEX], ALEX, nota[:15000], hoje.isoformat(), executar=a.go)
    print("[ADVBOX]", r if a.go else "dry-run (use --go para criar a tarefa)")


if __name__ == "__main__":
    main()
