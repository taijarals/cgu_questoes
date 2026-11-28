"""Gera dados/historico.csv e dados/assuntos.csv a partir da planilha mais recente em simulados/.

A planilha mais recente é a de maior número de rodada no nome
(CGU_Controle_de_Simulados_Rodada_NN*.xlsx). Ela precisa ter as abas
"Controle" (lista de assuntos do edital) e "Histórico de questões"
(uma linha por questão de todas as rodadas).

Uso: python scripts/atualizar_bases.py
"""
import csv
import datetime
import re
import sys
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "simulados"
DADOS = RAIZ / "dados"


def rodada_do_nome(p: Path) -> int:
    m = re.search(r"Rodada_(\d+)", p.name, re.I)
    return int(m.group(1)) if m else -1


def texto(v) -> str:
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.strftime("%d/%m/%Y")
    return str(v).strip()


def rodada_norm(v) -> str:
    s = texto(v).upper()
    m = re.fullmatch(r"R?\s*(\d+)", s)
    return f"R{int(m.group(1)):02d}" if m else s


def main() -> int:
    planilhas = sorted(PASTA.glob("*.xlsx"), key=lambda p: (rodada_do_nome(p), p.name))
    planilhas = [p for p in planilhas if not p.name.startswith("~$")]
    if not planilhas:
        print("Nenhuma planilha em simulados/.")
        return 1
    fonte = planilhas[-1]
    print(f"Lendo {fonte.name}")
    wb = openpyxl.load_workbook(fonte, data_only=True)

    # Assuntos e datas das rodadas (aba Controle)
    linhas = list(wb["Controle"].iter_rows(values_only=True))
    cab = next(i for i, r in enumerate(linhas) if r and r[0] == "Prova")
    H = linhas[cab]
    datas = {}
    for j in range(4, len(H) - 1, 3):
        if H[j] and str(H[j]).startswith("Rodada"):
            datas[rodada_norm(re.sub(r"\D", "", str(H[j])))] = texto(H[j + 1])
    assuntos = [
        (texto(r[0]), texto(r[1]), texto(r[2]), texto(r[3]))
        for r in linhas[cab + 1:]
        if r and r[0] and re.fullmatch(r"P\d", str(r[0]).strip())
    ]
    validos = {(a[1], a[3]) for a in assuntos}

    # Tema de cada questão (abas "Questões Rxx", se existirem)
    tema = {}
    for nome in wb.sheetnames:
        m = re.match(r"Questões (R\d+)", nome)
        if not m:
            continue
        for r in list(wb[nome].iter_rows(values_only=True))[3:]:
            if r and r[0] is not None and texto(r[0]).isdigit() and len(r) > 4:
                tema[(rodada_norm(m.group(1)), texto(r[0]))] = texto(r[4])

    # Histórico
    hist = [r for r in list(wb["Histórico de questões"].iter_rows(values_only=True))[3:] if r and r[0]]
    DADOS.mkdir(exist_ok=True)
    with open(DADOS / "assuntos.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["prova", "disciplina", "item", "assunto"])
        w.writerows(assuntos)

    avisos = 0
    with open(DADOS / "historico.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rodada", "data", "questao", "prova", "disciplina", "assunto", "tema",
                    "enunciado", "gabarito", "resposta", "observacao"])
        for r in hist:
            r = list(r) + [None] * (10 - len(r))
            rod, num = rodada_norm(r[0]), texto(r[1])
            disc, ass = texto(r[3]), texto(r[4])
            gab, resp = texto(r[6]).upper(), texto(r[7]).upper()
            if (disc, ass) not in validos or gab not in ("C", "E") or resp not in ("C", "E", "B"):
                avisos += 1
                print(f"  aviso: {rod} q{num} fora do padrão (assunto/gabarito/resposta)")
            w.writerow([rod, datas.get(rod, ""), num, texto(r[2]), disc, ass,
                        tema.get((rod, num), ""), texto(r[5]), gab, resp, texto(r[9])])

    rodadas = sorted({rodada_norm(r[0]) for r in hist})
    print(f"{len(assuntos)} assuntos, {len(hist)} questões, rodadas {', '.join(rodadas)}; {avisos} aviso(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
