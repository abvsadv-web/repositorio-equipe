# -*- coding: utf-8 -*-
"""Gera os pontos de CLIENTE e de PROCESSO no cérebro (Obsidian), SO LEITURA.

Fontes (usa o que existir):
  1. ADVBOX  - GET /customers e GET /lawsuits (contato, processos, área, fase, responsável).
               Precisa de ADVBOX_API_TOKEN em config/.env. Com --movimentacoes busca também as
               últimas movimentações de cada processo (lento: 30 GET/minuto).
  2. Drive   - dados/drive/snapshot.json (retrato do Google Drive: pasta de cada cliente, arquivos).
  3. Áreas   - dados/mapa_clientes_por_area.md (área de cada cliente quando o ADVBOX não tiver grupo).

Saída (tudo em dados/, que o Git ignora; o Obsidian mostra):
  dados/clientes/<cliente>.md      um ponto por cliente
  dados/processos/<numero>.md      um ponto por processo
  dados/clientes/00 Clientes.md    hub por área

Nada é escrito no ADVBOX nem no Drive. Uso:
  python automacoes/cerebro/clientes_cerebro.py                 # Drive (+ ADVBOX se houver token)
  python automacoes/cerebro/clientes_cerebro.py --movimentacoes # + últimas movimentações (lento)
  python automacoes/cerebro/clientes_cerebro.py --sem-advbox    # só Drive
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comum.config import DADOS_DIR, RAIZ, utf8_stdout  # noqa: E402

CNJ = re.compile(r"\b\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}\b")
AREAS = {  # chave -> (hub de teses, POPs, agente)
    "Empresarial": (None, ["pops/POP-ATD-01-atendimento-cliente-assessoria.md", "checklists/diagnostico/CK-DIAG-05-oficina-mecanica-autopecas.md"], "atendimento"),
    "Cível": ("teses/02-civel-cobranca.md", ["pops/POP-OP-04-execucao-cobranca-monitoria.md"], "revisor-pecas"),
    "Trabalhista": ("teses/03-trabalhista.md", ["pops/POP-OP-03-contestacao-trabalhista.md"], "revisor-pecas"),
    "Tributário": ("teses/04-tributario.md", ["pops/POP-TRIB-03-analise-capag-e-parecer.md"], "peca-tributaria"),
    "Administrativo": ("teses/05-administrativo-servidor.md", [], "revisor-pecas"),
    "Família e saúde": (None, [], "revisor-pecas"),
    "Imobiliário e contratos": ("teses/07-contratos-imobiliario.md", ["checklists/dia-a-dia/CK-DIA-04-procuracao-contrato-preposicao.md"], "revisor-pecas"),
    "Consumidor": ("teses/06-consumidor.md", ["checklists/diagnostico/CK-DIAG-04-consumidor.md"], "revisor-pecas"),
    "Penal": (None, [], "revisor-pecas"),
    "Eleitoral": (None, [], "revisor-pecas"),
    "Lead (prospecção)": (None, ["pops/POP-ATD-02-atendimento-lead-comercial.md"], "atendimento"),
    "Interno do escritório": (None, ["pops/POP-ADM-02-pagamento-mensal.md"], "financeiro"),
}
SECAO_AREA = [("Empresarial", "Empresarial"), ("Cível", "Cível"), ("Trabalhista", "Trabalhista"), ("Tributário", "Tributário"),
              ("Administrativo", "Administrativo"), ("Família", "Família e saúde"), ("Imobiliário", "Imobiliário e contratos"),
              ("Consumidor", "Consumidor"), ("Penal", "Penal")]
GRUPO_ADVBOX = {"TRAB": "Trabalhista", "TRIBUT": "Tributário", "FISCAL": "Tributário", "CIVEL": "Cível", "COBRANCA": "Cível",
                "CONSUM": "Consumidor", "FAMILIA": "Família e saúde", "PREVID": "Família e saúde", "SUCESS": "Família e saúde",
                "ADMINISTRATIVO": "Administrativo", "DIREITO PUBLICO": "Administrativo", "ASSESSORIA": "Empresarial",
                "PARECER": "Empresarial", "EMPRES": "Empresarial", "CONTRAT": "Imobiliário e contratos",
                "REGISTROS PUBLICOS": "Imobiliário e contratos", "IMOB": "Imobiliário e contratos", "PENAL": "Penal",
                "CRIM": "Penal", "ELEITORAL": "Eleitoral", "LEAD": "Lead (prospecção)",
                "FINANCEIRO": "Interno do escritório", "MODELO DE DOC": "Interno do escritório", "PRODUCAO DE CONTEUDO": "Interno do escritório"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().upper()
    s = re.sub(r"\b(LTDA|ME|EPP|EIRELI|S/?A|DA|DE|DO|DOS|DAS|E)\b", " ", s)
    return re.sub(r"[^A-Z0-9]+", " ", s).strip()


def parecido(a: str, b: str) -> bool:
    ta, tb = set(norm(a).split()), set(norm(b).split())
    if not ta or not tb:
        return False
    return len(ta & tb) / min(len(ta), len(tb)) >= 0.67


def seguro(s: str, n: int = 80) -> str:
    s = re.sub(r'[\\/:*?"<>|#\[\]^]', " ", s or "")
    return re.sub(r"\s+", " ", s).strip()[:n].rstrip(" .")


def link(de: Path, para: Path, txt: str) -> str:
    return f"[{txt}](<{os.path.relpath(para, de.parent)}>)"


def areas_do_mapa() -> dict:
    p = DADOS_DIR / "mapa_clientes_por_area.md"
    if not p.exists():
        return {}
    t = p.read_text(encoding="utf-8")
    saida = collections.defaultdict(set)
    for bloco in re.split(r"\n## ", t)[1:]:
        titulo = bloco.split("\n", 1)[0]
        area = next((a for k, a in SECAO_AREA if k in titulo), None)
        if area:
            saida[area].add(bloco)
    return saida


def carregar_drive() -> tuple[list, dict]:
    p = DADOS_DIR / "drive" / "snapshot.json"
    if not p.exists():
        return [], {}
    d = json.loads(p.read_text(encoding="utf-8"))
    pastas = {x["id"]: x for x in d["pastas"]}
    filhos = collections.defaultdict(list)
    for x in d["pastas"]:
        filhos[x.get("parentId")].append(x)
    arquivos = collections.defaultdict(list)
    for a in d["arquivos"]:
        arquivos[a.get("parentId")].append(a)
    clientes = []
    for c in filhos[d["pasta_clientes_id"]]:
        todas, fila = [], [(c, "")]
        while fila:
            f, cam = fila.pop()
            todas.append((f, cam))
            fila += [(s, f"{cam}/{s['title'].strip()}".strip("/")) for s in filhos[f["id"]]]
        arqs = [(a, cam) for f, cam in todas for a in arquivos[f["id"]]]
        clientes.append({"nome": c["title"].strip(), "drive_id": c["id"], "subpastas": [cam for _, cam in todas if cam],
                         "arquivos": arqs})
    return clientes, pastas


def carregar_advbox(movs: bool) -> tuple[list, list]:
    cache = DADOS_DIR / "advbox" / "cache.json"
    if CACHE_OK[0] and cache.exists():
        d = json.loads(cache.read_text(encoding="utf-8"))
        return d["clientes"], d["processos"]
    if not os.getenv("ADVBOX_API_TOKEN"):
        return [], []
    from comum import advbox
    clientes = advbox.listar_clientes(limit=1000)
    processos, off = [], 0
    while True:
        d = advbox.req("GET", "/lawsuits", params={"limit": 1000, "offset": off})
        lote = d.get("data", []) if isinstance(d, dict) else []
        processos += lote
        if not lote or len(processos) >= int(d.get("totalCount") or 0):
            break
        off += 1000
    if movs:
        for i, p in enumerate(processos, 1):
            print(f"  movimentações {i}/{len(processos)}", end="\r")
            p["_movs"] = advbox.ultimas_movimentacoes(p["id"])[:5]
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps({"clientes": clientes, "processos": processos}, ensure_ascii=False), encoding="utf-8")
    return clientes, processos


CACHE_OK = [False]


def teses_por_arquivo() -> dict:
    """fileId do Drive -> notas de tese que citam aquele arquivo como peça de origem."""
    m = collections.defaultdict(list)
    for f in glob.glob(str(RAIZ / "teses" / "notas" / "*.md")):
        for fid in set(re.findall(r"\b(1[A-Za-z0-9_-]{24,60})\b", Path(f).read_text(encoding="utf-8"))):
            m[fid].append(Path(f))
    return m


def main():
    utf8_stdout()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--movimentacoes", action="store_true")
    ap.add_argument("--sem-advbox", action="store_true")
    ap.add_argument("--atualizar", action="store_true", help="consulta o ADVBOX de novo (senão usa dados/advbox/cache.json)")
    a = ap.parse_args()
    CACHE_OK[0] = not a.atualizar

    drive, _ = carregar_drive()
    adv_cli, adv_proc = ([], []) if a.sem_advbox else carregar_advbox(a.movimentacoes)
    mapa = areas_do_mapa()
    teses_arq = teses_por_arquivo()
    print(f"Drive: {len(drive)} clientes · ADVBOX: {len(adv_cli)} clientes, {len(adv_proc)} processos"
          + ("" if adv_cli or a.sem_advbox else "  (sem ADVBOX_API_TOKEN: só Drive)"))

    # junta Drive + ADVBOX por nome
    fichas = []
    for d in drive:
        fichas.append({"nome": d["nome"], "drive": d, "advbox": None})
    for c in adv_cli:
        alvo = next((f for f in fichas if f["advbox"] is None and parecido(f["nome"], c.get("name", ""))), None)
        if alvo:
            alvo["advbox"] = c
        else:
            fichas.append({"nome": (c.get("name") or f"Cliente {c.get('id')}").title(), "drive": None, "advbox": c})
    proc_por_cli = collections.defaultdict(list)
    for p in adv_proc:
        for c in p.get("customers") or []:
            proc_por_cli[c.get("customer_id")].append(p)

    cdir, pdir = DADOS_DIR / "clientes", DADOS_DIR / "processos"
    for d in (cdir, pdir):
        d.mkdir(parents=True, exist_ok=True)
        for f in d.glob("*.md"):
            f.unlink()
    usados = collections.Counter()
    for f in fichas:
        base = seguro(f["nome"])
        usados[base.upper()] += 1
        if usados[base.upper()] > 1:
            base = f"{base} ({(f['advbox'] or {}).get('id') or usados[base.upper()]})"
        f["path"] = cdir / f"{base}.md"

    processos = {}  # numero -> {clientes, fontes, dados}
    por_area = collections.defaultdict(list)
    for f in fichas:
        adv = f["advbox"] or {}
        procs = proc_por_cli.get(adv.get("id"), [])
        areas = set()
        for p in procs:
            g = norm(p.get("group") or "")
            areas |= {v for k, v in GRUPO_ADVBOX.items() if k in g}
        for area, blocos in mapa.items():
            if any(norm(f["nome"].split(" (")[0]) in norm(b) for b in blocos):
                areas.add(area)
        f["areas"] = sorted(areas) or ["A classificar"]
        nums = set()
        if f["drive"]:
            for cam in f["drive"]["subpastas"]:
                nums |= set(CNJ.findall(cam))
            for arq, cam in f["drive"]["arquivos"]:
                nums |= set(CNJ.findall(arq["title"] or ""))
        for p in procs:
            nums.add(p.get("process_number") or f"ADVBOX {p['id']} - {seguro(p.get('type') or p.get('folder') or 'registro', 40)}")
        f["processos"] = sorted(nums)
        for n in nums:
            processos.setdefault(n, {"clientes": [], "advbox": None})["clientes"].append(f)
        for p in procs:
            k = p.get("process_number") or f"ADVBOX {p['id']} - {seguro(p.get('type') or p.get('folder') or 'registro', 40)}"
            processos[k]["advbox"] = p
            processos[k].setdefault("areas", set()).update(v for kk, v in GRUPO_ADVBOX.items() if kk in norm(p.get("group") or ""))
        for ar in f["areas"]:
            por_area[ar].append(f)

    grupos = collections.defaultdict(list)  # empresas do mesmo grupo (prefixo "VOL")
    for f in fichas:
        chave = norm(f["nome"]).split(" ")[0][:3] if norm(f["nome"]) else ""
        if chave == "VOL" or "VOLPRO" in norm(f["nome"]):
            grupos["Grupo Vol"].append(f)

    for f in fichas:
        P = f["path"]
        adv, drv = f["advbox"] or {}, f["drive"]
        L = ["---", "tipo: cliente", f"areas: [{', '.join(f['areas'])}]",
             f"fontes: [{', '.join(x for x, y in (('ADVBOX', adv), ('Drive', drv)) if y)}]", "---", "",
             f"# {f['nome']}", ""]
        nav = [link(P, cdir / "00 Clientes.md", "Todos os clientes"), link(P, RAIZ / "cerebro" / "MAPA.md", "Mapa do cérebro")]
        L += ["> " + " · ".join(nav), ""]
        L += ["## Resumo", "", f"- **Áreas:** {', '.join(f['areas'])}", f"- **Processos conhecidos:** {len(f['processos'])}"]
        if drv:
            L.append(f"- **Arquivos no Drive:** {len(drv['arquivos'])} · [abrir pasta](https://drive.google.com/drive/folders/{drv['drive_id']})")
        if adv:
            L += ["", "## Cadastro no ADVBOX", ""]
            for rot, k in (("ID", "id"), ("CPF/CNPJ", "identification"), ("Celular", "cellphone"), ("Telefone", "phone"),
                           ("E-mail", "email"), ("Cidade", "city"), ("UF", "state"), ("Profissão", "occupation")):
                if adv.get(k):
                    L.append(f"- **{rot}:** {adv[k]}")
        else:
            L += ["", "## Cadastro no ADVBOX", "", "- Ainda não puxado (falta `ADVBOX_API_TOKEN` em `config/.env`) ou cliente não encontrado no ADVBOX."]
        if f["processos"]:
            L += ["", "## Processos", ""]
            for n in f["processos"]:
                p = processos[n]["advbox"] or {}
                extra = " · ".join(x for x in (p.get("type"), p.get("group"), p.get("stage"), p.get("responsible")) if x)
                L.append(f"- {link(P, pdir / (n + '.md'), n)}" + (f" · {extra}" if extra else ""))
        if drv:
            if drv["subpastas"]:
                L += ["", "## Pastas no Drive", ""] + [f"- {s}" for s in sorted(drv["subpastas"])[:40]]
            recentes = sorted(drv["arquivos"], key=lambda x: x[0].get("modifiedTime") or "", reverse=True)[:12]
            L += ["", "## Arquivos mais recentes", ""]
            L += [f"- {(x.get('modifiedTime') or '')[:10]} · [{seguro(x['title'], 90)}](https://drive.google.com/open?id={x['id']})" + (f" · _{c}_" if c else "")
                  for x, c in recentes]
        syn = []
        for ar in f["areas"]:
            hub, pops, ag = AREAS.get(ar, (None, [], None))
            if hub:
                syn.append("**Teses da área:** " + link(P, RAIZ / hub, ar))
            syn += ["**Rotina:** " + link(P, RAIZ / p, Path(p).stem) for p in pops if (RAIZ / p).exists()]
            if ag:
                syn.append("**Agente:** " + link(P, RAIZ / "cerebro" / "AGENTES.md", ag))
        nasceram = sorted({t for arq, _ in (drv["arquivos"] if drv else []) for t in teses_arq.get(arq["id"], [])})
        if nasceram:
            syn.append("**Teses que nasceram de peças deste cliente:** " + " · ".join(link(P, t, t.stem.split(" · ")[0]) for t in nasceram))
        for g, membros in grupos.items():
            if f in membros:
                syn.append(f"**{g}:** " + " · ".join(link(P, m["path"], m["nome"]) for m in membros if m is not f))
        if syn:
            L += ["", "## Sinapses", ""] + ["- " + s for s in dict.fromkeys(syn)]
        P.write_text("\n".join(L) + "\n", encoding="utf-8")

    for n, info in processos.items():
        P = pdir / f"{n}.md"
        p = info["advbox"] or {}
        L = ["---", "tipo: processo", "---", "", f"# Processo {n}", "",
             "> Clientes: " + " · ".join(link(P, c["path"], c["nome"]) for c in info["clientes"]), ""]
        for rot, k in (("Tipo", "type"), ("Grupo", "group"), ("Fase", "stage"), ("Etapa", "step"), ("Responsável", "responsible"),
                       ("Data", "process_date"), ("Pasta", "folder"), ("Honorários esperados", "fees_expec")):
            if p.get(k):
                L.append(f"- **{rot}:** {p[k]}")
        if not p:
            L.append("- Encontrado no nome de pasta ou arquivo do Drive. Dados do ADVBOX: ainda não puxados.")
        areas_p = sorted(info.get("areas") or {a for c in info["clientes"] for a in c["areas"] if a != "A classificar"})
        sy = []
        for ar in areas_p:
            hub, pops, ag = AREAS.get(ar, (None, [], None))
            if hub:
                sy.append(link(P, RAIZ / hub, "Teses: " + ar))
            sy += [link(P, RAIZ / x, Path(x).stem) for x in pops if (RAIZ / x).exists()]
        if sy:
            L += ["", "**Sinapses:** " + " · ".join(dict.fromkeys(sy))]
        if p.get("_movs"):
            L += ["", "## Últimas movimentações", ""]
            L += [f"- {m.get('date')} · {(m.get('description') or m.get('title') or '')[:200]}" for m in p["_movs"]]
        P.write_text("\n".join(L) + "\n", encoding="utf-8")

    H = cdir / "00 Clientes.md"
    L = ["# Clientes do escritório", "", f"> {len(fichas)} clientes · {len(processos)} processos. Documento local (fora do Git). "
         + link(H, RAIZ / "cerebro" / "README.md", "Cérebro"), ""]
    for ar in sorted(por_area, key=lambda x: (x == "A classificar", x)):
        L += [f"## {ar} ({len(por_area[ar])})", ""] + [f"- {link(H, f['path'], f['nome'])}" for f in sorted(por_area[ar], key=lambda x: x["nome"])] + [""]
    H.write_text("\n".join(L), encoding="utf-8")
    print(f"Gerado: {len(fichas)} clientes, {len(processos)} processos em {DADOS_DIR}")


if __name__ == "__main__":
    main()
