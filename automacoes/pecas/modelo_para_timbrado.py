# -*- coding: utf-8 -*-
"""Gera .docx no papel timbrado do escritório a partir de um modelo em Markdown de modelos/.

Uso:
  python automacoes/pecas/modelo_para_timbrado.py <modelo.md> <saida.docx> --base <docx_no_timbrado>
         [--dados dados.json] [--liga bloco1,bloco2] [--desliga bloco3]

--base: qualquer .docx já no timbrado (papel timbrado oficial do Drive ou uma minuta gerada antes). O corpo é
        apagado; ficam cabeçalho, rodapé, margens e o estilo Normal (Arial 12, justificado, recuo 2 cm, 18 pt depois).
--dados: JSON com os campos {{...}}. Sem --dados, gera o MODELO EM BRANCO: os campos viram [CAMPO] em amarelo
         e cada bloco opcional ganha uma nota amarela de início e de fim, para a pessoa apagar o que não usar.

Marcação aceita no corpo (entre <!-- INICIO_DOCUMENTO --> e <!-- FIM_DOCUMENTO -->):
  # texto      endereçamento ou título: negrito, centralizado, caixa alta
  ## texto     título de seção: numerado automaticamente ("1. DOS FATOS"), negrito, caixa alta, sublinhado
  ### texto    subtítulo: negrito, numerado dentro da seção ("1.1.")
  > texto      citação: Arial 10, recuo esquerdo 5 cm
  ^texto       linha centralizada (fecho, assinatura)
  x) texto     pedido: letra automática (a, b, c...), sem recuo
  | a | b |    tabela
  **negrito**; qualquer [texto entre colchetes] sai em amarelo (instrução ou dado a preencher).
Padrão das peças: cerebro/memoria-claude/pecas-timbrado-padrao.md.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comum.modelos import corpo_do_modelo  # noqa: E402

PADRAO = {"alex_nome": "Alex Brunno Viana da Silva", "alex_oab": "OAB/MA nº 12.052",
          "cidade_assinatura": "Imperatriz/MA", "data_assinatura": "data do protocolo"}

_BLOCO_LINHA = re.compile(r"^\{\{([#^/])\s*([\w.\-]+)\s*\}\}$")
_BLOCO_INLINE = re.compile(r"\{\{([#^])\s*([\w.\-]+)\s*\}\}(.*?)\{\{/\s*\2\s*\}\}", re.S)
_CAMPO = re.compile(r"\{\{\s*([\w.\-]+)\s*\}\}")


def _rotulo(campo: str) -> str:
    return "[" + campo.replace("_", " ").upper() + "]"


def preparar(corpo: str, dados: dict | None, liga: set, desliga: set) -> str:
    """Resolve blocos e campos. dados=None -> modelo em branco (blocos viram notas)."""
    em_branco = dados is None
    dados = dict(PADRAO, **(dados or {}))
    ativo = lambda b: (b in liga) or (b not in desliga and (em_branco or bool(dados.get(b))))  # noqa: E731

    # blocos em linha própria; "{{/x}}" seguido de "{{^x}}" = par de alternativas (opção A / opção B)
    linhas = corpo.splitlines()
    marcas = [(i, _BLOCO_LINHA.match(ln.strip())) for i, ln in enumerate(linhas)]
    marcas = [(i, m.group(1), m.group(2)) for i, m in marcas if m]
    par_a = set()
    for k in range(len(marcas) - 1):
        (i1, t1, n1), (i2, t2, n2) = marcas[k], marcas[k + 1]
        if t1 == "/" and t2 == "^" and n1 == n2:
            abre = max(i for i, t, n in marcas[:k] if t == "#" and n == n1)
            par_a.add(abre)
    saida, pilha = [], []
    for idx, ln in enumerate(linhas):
        m = _BLOCO_LINHA.match(ln.strip())
        if not m:
            if all(pilha):
                saida.append(ln)
            continue
        tipo, nome = m.group(1), m.group(2)
        if tipo == "/":
            vis = pilha.pop() if pilha else True
            if em_branco and vis and all(pilha) and nome not in desliga:
                saida += ["", "[FIM DO BLOCO OPCIONAL]", ""]
            continue
        vis = ativo(nome) if tipo == "#" else (em_branco and nome not in liga) or not ativo(nome)
        if em_branco and nome in liga and tipo == "^":
            vis = False
        pilha.append(vis)
        if em_branco and vis and all(pilha[:-1]):
            if tipo == "^":
                nota = f"[OPÇÃO B (sem {nome}): usar esta OU a opção A, nunca as duas]"
            elif idx in par_a:
                nota = f"[OPÇÃO A ({nome}): usar esta OU a opção B, nunca as duas]"
            else:
                nota = f"[BLOCO OPCIONAL ({nome}): manter só se o caso pedir; se não, apagar até o fim do bloco]"
            saida += ["", nota, ""]
    texto = "\n".join(saida)

    # blocos dentro da linha
    for _ in range(5):
        novo = _BLOCO_INLINE.sub(lambda m: m.group(3) if ativo(m.group(2)) == (m.group(1) == "#") else "", texto)
        if novo == texto:
            break
        texto = novo

    def campo(m):
        v = dados.get(m.group(1))
        return str(v) if v not in (None, "") else _rotulo(m.group(1))
    texto = _CAMPO.sub(campo, texto)
    return re.sub(r"\n{3,}", "\n\n", texto).strip() + "\n"


def _runs(par, texto: str, tamanho: float | None = None, negrito_base: bool = False):
    # separa **negrito** e [colchetes]; *itálico* e escapes de Markdown viram texto simples
    texto = texto.replace("&nbsp;", "").replace("\\_", "_")
    texto = re.sub(r"(?<!\*)\*(?!\*)([^*]+)(?<!\*)\*(?!\*)", r"\1", texto)
    for j, parte in enumerate(re.split(r"\*\*", texto)):
        if not parte:
            continue
        for k, pedaco in enumerate(re.split(r"(\[[^\]]*\])", parte)):
            if not pedaco:
                continue
            r = par.add_run(pedaco)
            r.bold = negrito_base or (j % 2 == 1) or None
            if pedaco.startswith("[") and pedaco.endswith("]"):
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
                r.bold = True
            if tamanho:
                r.font.size = Pt(tamanho)


def _limpar_corpo(doc):
    body = doc.element.body
    for el in list(body):
        if el.tag != qn("w:sectPr"):
            body.remove(el)


def _bordas(tabela):
    tbl = tabela._tbl
    pr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), "808080")
        b.append(e)
    pr.append(b)


def montar(texto: str, base: Path, saida: Path) -> Path:
    doc = Document(str(base))
    _limpar_corpo(doc)
    secao = sub = 0
    letra = 0
    blocos = re.split(r"\n\s*\n", texto)
    for bloco in blocos:
        linhas = [ln.rstrip() for ln in bloco.splitlines() if ln.strip()]
        if not linhas:
            continue
        if all(ln.lstrip().startswith("|") for ln in linhas):
            linhas = [ln for ln in linhas if not re.match(r"^\|\s*:?-{2,}", ln)]
            cel = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in linhas]
            t = doc.add_table(rows=len(cel), cols=max(len(r) for r in cel))
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            _bordas(t)
            for i, row in enumerate(cel):
                for j, c in enumerate(row):
                    p = t.cell(i, j).paragraphs[0]
                    p.paragraph_format.first_line_indent = Cm(0)
                    p.paragraph_format.space_after = Pt(2)
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    _runs(p, c, tamanho=10, negrito_base=(i == 0))
            doc.add_paragraph().paragraph_format.space_after = Pt(6)
            continue
        # junta as quebras de linha "moles" do Markdown num parágrafo só
        marcador = re.compile(r"^(#{1,3} |> |\^|x\) |- |\d+[.)] |\[|\*\*\d|---)")
        juntas = []
        for ln in linhas:
            ln = ln.replace("`", "")
            if ln.strip() == "---":
                continue
            ant = juntas[-1] if juntas else ""
            limpa = ant.replace("\\_", "_")
            mole = (len(limpa) >= 80 and not ant.startswith(("# ", "## ", "### ", "^", "|"))   # linha longa quebrada no editor
                    and not set(limpa.strip()) <= {"_"})
            if ant and ln.startswith("> ") and ant.startswith("> "):
                juntas[-1] += " " + ln[2:].strip()
            elif mole and not marcador.match(ln.strip()):
                juntas[-1] += " " + ln.strip()
            else:
                juntas.append(ln.strip())
        for ln in juntas:
            p = doc.add_paragraph()
            pf = p.paragraph_format
            if ln.startswith("#"):
                letra = 0
            if ln.startswith("### "):
                sub += 1
                pf.first_line_indent = Cm(0); pf.space_after = Pt(10)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                sub_tit = ln[4:] if re.match(r"^\d", ln[4:]) or secao == 0 else f"{secao}.{sub}. " + ln[4:]
                _runs(p, sub_tit, negrito_base=True)
            elif ln.startswith("## "):
                titulo = ln[3:]
                if not re.match(r"^(CLÁUSULA|ANEXO|PARTE|ETAPA|\d)", titulo.upper()):   # contrato já numera as cláusulas
                    secao += 1; sub = 0
                    titulo = f"{secao}. " + titulo
                pf.first_line_indent = Cm(0); pf.space_after = Pt(10); pf.line_spacing = 1.5
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                _runs(p, titulo.upper(), negrito_base=True)
                for r in p.runs:
                    if not r.font.highlight_color:
                        r.underline = True
            elif ln.startswith("# "):
                pf.first_line_indent = Cm(0)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                _runs(p, ln[2:].upper(), negrito_base=True)
            elif ln.startswith("> "):
                pf.first_line_indent = Cm(0); pf.left_indent = Cm(5)
                _runs(p, ln[2:], tamanho=10)
            elif ln.startswith("^"):
                pf.first_line_indent = Cm(0); pf.space_after = Pt(0)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                _runs(p, ln[1:])
            elif ln.startswith("x) "):
                pf.first_line_indent = Cm(0)
                _runs(p, f"{chr(ord('a') + letra)}) " + ln[3:])
                letra += 1
            elif ln.startswith("- "):
                pf.first_line_indent = Cm(0); pf.left_indent = Cm(0.6); pf.space_after = Pt(4)
                _runs(p, "• " + ln[2:] if not ln.startswith("- [") else ln[2:])
            elif re.match(r"^\d+\. ", ln) or (len(linhas) > 1 and linhas[0] == ln and ln.endswith(":**")):
                pf.first_line_indent = Cm(0); pf.space_after = Pt(0)
                _runs(p, ln)
            else:
                if ln.startswith("[") and ln.endswith("]"):
                    pf.first_line_indent = Cm(0)
                _runs(p, ln)
        # ultima linha de um grupo centralizado/lista recebe o espaço normal
        if doc.paragraphs and doc.paragraphs[-1].paragraph_format.space_after == Pt(0):
            doc.paragraphs[-1].paragraph_format.space_after = Pt(18)
    saida.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(saida))
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modelo"); ap.add_argument("saida")
    ap.add_argument("--base", required=True)
    ap.add_argument("--dados")
    ap.add_argument("--liga", default=""); ap.add_argument("--desliga", default="")
    a = ap.parse_args()
    dados = json.loads(Path(a.dados).read_text("utf-8")) if a.dados else None
    liga = {x for x in a.liga.split(",") if x}; desliga = {x for x in a.desliga.split(",") if x}
    texto = preparar(corpo_do_modelo(a.modelo), dados, liga, desliga)
    out = montar(texto, Path(a.base), Path(a.saida))
    print(out)


if __name__ == "__main__":
    main()
