"""Gera a planilha-modelo de uma rodada (modelos/Modelo_Rodada.xlsx).

Também é usado pela conversão das rodadas antigas. Formato:

  Aba "Rodada"   – metadados da rodada (Rodada, Data, Modalidade).
  Aba "Questões" – uma linha por questão, cabeçalho na linha 3, dados a partir da linha 4.
  Aba "Edital"   – os 71 assuntos do edital com o código (referência; não editar).
  Aba "Subitens" – os subitens do edital com o id (referência; não editar).

Uso: python scripts/modelo_rodada.py
"""
import csv
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

RAIZ = Path(__file__).resolve().parent.parent
EDITAL = RAIZ / "scripts" / "edital.csv"
SUBITENS = RAIZ / "scripts" / "edital_subitens.csv"

COLUNAS = [
    ("Rodada", 9), ("Nº questão", 10), ("Código", 9), ("Subitem", 11), ("Prova", 7), ("Disciplina", 34),
    ("Assunto", 34), ("Tema", 28), ("Enunciado", 80), ("Gabarito", 9),
    ("Sua resposta", 11), ("Resultado", 11), ("Observação", 30),
]
CAB = Font(bold=True, color="FFFFFF")
FUNDO = PatternFill("solid", fgColor="1F4E78")


def ler_edital():
    with open(EDITAL, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ler_subitens():
    with open(SUBITENS, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def nova_planilha(rodada: str = "", data: str = "", modalidade: str = "", questoes=()):
    """questoes: iterável de dicts com as chaves das COLUNAS (as que faltarem ficam vazias)."""
    edital = ler_edital()
    questoes = list(questoes)
    wb = openpyxl.Workbook()

    ws = wb.active
    ws.title = "Rodada"
    ws["A1"] = "Simulado CGU 2026 — AFFC Ciência de Dados"
    ws["A1"].font = Font(bold=True, size=13)
    for i, (k, v) in enumerate([("Rodada", rodada), ("Data", data), ("Modalidade", modalidade)], start=3):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, v)
    ws["A7"] = "Rodada no formato R10, R11…  Data no formato dd/mm/aaaa.  Modalidade: 20, 50, 85 ou 20-P1/20-P2/20-P3."
    ws.column_dimensions["A"].width = 14
    ws.column_dimensions["B"].width = 18

    q = wb.create_sheet("Questões")
    q["A1"] = "Questões da rodada (uma por linha, a partir da linha 4)"
    q["A1"].font = Font(bold=True, size=13)
    q["A2"] = ("Código, Prova, Disciplina e Assunto copiados da aba Edital; Subitem (ex.: P3.1.2.1) da aba Subitens. Gabarito: C ou E. "
               "Sua resposta: C, E ou B (em branco). Resultado: Certo, Errado ou Em branco.")
    for j, (nome, larg) in enumerate(COLUNAS, start=1):
        c = q.cell(3, j, nome)
        c.font, c.fill = CAB, FUNDO
        q.column_dimensions[openpyxl.utils.get_column_letter(j)].width = larg
    q.freeze_panes = "A4"
    for i, item in enumerate(questoes, start=4):
        for j, (nome, _) in enumerate(COLUNAS, start=1):
            v = item.get(nome)
            if v not in (None, ""):
                q.cell(i, j, v)
        q.cell(i, 9).alignment = Alignment(wrap_text=True, vertical="top")

    e = wb.create_sheet("Edital")
    cab = ["Código", "Prova", "Disciplina", "Item", "Assunto"]
    for j, nome in enumerate(cab, start=1):
        c = e.cell(1, j, nome)
        c.font, c.fill = CAB, FUNDO
    for i, r in enumerate(edital, start=2):
        for j, k in enumerate(["codigo", "prova", "disciplina", "item", "assunto"], start=1):
            e.cell(i, j, int(r[k]) if k == "item" else r[k])
    for col, w in zip("ABCDE", (9, 7, 62, 6, 48)):
        e.column_dimensions[col].width = w
    e.freeze_panes = "A2"

    subitens = ler_subitens()
    si = wb.create_sheet("Subitens")
    for j, nome in enumerate(["Subitem", "Código", "Texto do edital"], start=1):
        c = si.cell(1, j, nome)
        c.font, c.fill = CAB, FUNDO
    for i, r in enumerate(subitens, start=2):
        si.cell(i, 1, r["id"])
        si.cell(i, 2, r["codigo"])
        si.cell(i, 3, r["texto"]).alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABC", (12, 9, 110)):
        si.column_dimensions[col].width = w
    si.freeze_panes = "A2"

    ult = 3 + max(len(questoes), 200)
    for faixa, lista in ((f"C4:C{ult}", f"=Edital!$A$2:$A${len(edital) + 1}"),
                         (f"D4:D{ult}", f"=Subitens!$A$2:$A${len(subitens) + 1}"),
                         (f"J4:J{ult}", '"C,E"'), (f"K4:K{ult}", '"C,E,B"'),
                         (f"L4:L{ult}", '"Certo,Errado,Em branco"')):
        dv = DataValidation(type="list", formula1=lista, allow_blank=True)
        q.add_data_validation(dv)
        dv.add(faixa)
    wb.active = 1
    return wb


if __name__ == "__main__":
    destino = RAIZ / "modelos" / "Modelo_Rodada.xlsx"
    destino.parent.mkdir(exist_ok=True)
    nova_planilha().save(destino)
    print(f"Modelo salvo em {destino.relative_to(RAIZ)}")
