"""Gera as bases em dados/ a partir das planilhas de rodada em simulados/.

Cada planilha simulados/CGU_Simulado_Rodada_NN.xlsx contém UMA rodada
(abas "Rodada" e "Questões"; ver scripts/modelo_rodada.py). A lista oficial de
assuntos é scripts/edital.csv e a de subitens, scripts/edital_subitens.csv, com a redação do edital. Prova, disciplina e
assunto de cada questão são sempre regravados a partir do Código.

Saídas:
  dados/assuntos.csv    – os 71 assuntos do edital (codigo, prova, disciplina, item, assunto)
  dados/historico.csv   – todas as questões de todas as rodadas (com o subitem do edital)
  dados/subitens.csv    – os 177 subitens do edital (cópia de scripts/edital_subitens.csv, para o painel)
  dados/prioridades.csv – um assunto por linha, ordenado pela prioridade de estudo
  dados/contexto.md     – resumo enxuto para o chat ler antes de montar uma rodada
  dados/avisos.txt      – linhas fora do padrão (vazio quando está tudo certo)

Uso: python scripts/atualizar_bases.py
"""
import csv
import datetime
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "simulados"
DADOS = RAIZ / "dados"
EDITAL = RAIZ / "scripts" / "edital.csv"
SUBITENS = RAIZ / "scripts" / "edital_subitens.csv"

# Prova oficial: itens e peso. Pontos de um assunto = itens × peso ÷ nº de assuntos da prova (igual ao painel).
PROVA = {"P1": (40, 1, 8), "P2": (40, 1, 12), "P3": (90, 2, 54)}
RESP = {"C": "C", "CERTO": "C", "CERTA": "C", "E": "E", "ERRADO": "E", "ERRADA": "E",
        "B": "B", "BRANCO": "B", "EM BRANCO": "B"}


def texto(v) -> str:
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.strftime("%d/%m/%Y")
    return re.sub(r"\s+", " ", str(v)).strip()


def chave(s: str) -> str:
    s = unicodedata.normalize("NFKD", texto(s).casefold())
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in s if not unicodedata.combining(c))).strip()


def rodada_norm(v) -> str:
    m = re.fullmatch(r"R?\s*0*(\d+)", texto(v).upper())
    return f"R{int(m.group(1)):02d}" if m else texto(v).upper()


def numero_rodada(p: Path) -> int:
    m = re.search(r"Rodada_(\d+)", p.name, re.I)
    return int(m.group(1)) if m else -1


def liq(c, e, b):
    n = c + e + b
    return (c - e) / n if n else None


def pct(x):
    return "" if x is None else f"{x * 100:.0f}%"


def main() -> int:
    with open(EDITAL, encoding="utf-8") as f:
        edital = list(csv.DictReader(f))
    por_codigo = {e["codigo"]: e for e in edital}
    por_nome = {(chave(e["disciplina"]), chave(e["assunto"])): e for e in edital}
    with open(SUBITENS, encoding="utf-8") as f:
        subitens = list(csv.DictReader(f))
    sub_por_id = {s["id"]: s for s in subitens}
    subs_do = defaultdict(list)
    for s_ in subitens:
        subs_do[s_["codigo"]].append(s_)
    n_assuntos = defaultdict(int)
    for e in edital:
        n_assuntos[e["prova"]] += 1

    avisos = []
    planilhas = sorted((p for p in PASTA.glob("*.xlsx")
                        if not p.name.startswith("~$") and numero_rodada(p) >= 0),
                       key=lambda p: (numero_rodada(p), p.name))
    vistas = {}
    for p in planilhas:
        r = rodada_norm(numero_rodada(p))
        if r in vistas:
            avisos.append(f"{p.name}: a rodada {r} já existe em {vistas[r].name}; esta será usada no lugar.")
        vistas[r] = p

    hist, datas = [], {}
    for rod, p in sorted(vistas.items()):
        wb = openpyxl.load_workbook(p, data_only=True)
        if "Questões" not in wb.sheetnames:
            avisos.append(f"{p.name}: falta a aba 'Questões'; planilha ignorada.")
            continue
        if "Rodada" in wb.sheetnames:
            meta = {texto(a).casefold(): texto(b) for a, b, *_ in wb["Rodada"].iter_rows(values_only=True)
                    if a is not None}
            datas[rod] = meta.get("data", "")
        linhas = list(wb["Questões"].iter_rows(values_only=True))
        try:
            i_cab = next(i for i, l in enumerate(linhas) if l and "Enunciado" in [texto(x) for x in l])
        except StopIteration:
            avisos.append(f"{p.name}: aba 'Questões' sem cabeçalho (coluna 'Enunciado'); planilha ignorada.")
            continue
        col = {texto(n): j for j, n in enumerate(linhas[i_cab]) if texto(n)}
        get = lambda l, nome: texto(l[col[nome]]) if nome in col and col[nome] < len(l) else ""
        numeros = set()
        for l in linhas[i_cab + 1:]:
            if not l or not get(l, "Enunciado"):
                continue
            num = get(l, "Nº questão")
            onde = f"{p.name} q{num or '?'}"
            if get(l, "Rodada") and rodada_norm(get(l, "Rodada")) != rod:
                avisos.append(f"{onde}: coluna Rodada = {get(l, 'Rodada')}, mas o arquivo é da {rod}.")
            if not num.isdigit() or num in numeros:
                avisos.append(f"{onde}: Nº questão ausente ou repetido.")
            numeros.add(num)
            e = por_codigo.get(get(l, "Código").upper())
            sub = get(l, "Subitem").upper().rstrip(".")
            if sub and e and re.fullmatch(r"\d+(\.\d+)+", sub):
                sub = f"{e['codigo'][:4]}.{sub}"
            if sub and sub not in sub_por_id:
                avisos.append(f"{onde}: Subitem '{get(l, 'Subitem')}' não existe no edital.")
                sub = ""
            if not e and sub:
                e = por_codigo[sub_por_id[sub]["codigo"]]
                avisos.append(f"{onde}: sem Código válido; assunto deduzido do subitem ({e['codigo']}).")
            if e and sub and sub_por_id[sub]["codigo"] != e["codigo"]:
                avisos.append(f"{onde}: Subitem {sub} não pertence ao assunto {e['codigo']}.")
                sub = ""
            if e and not sub:
                if len(subs_do[e["codigo"]]) == 1:
                    sub = subs_do[e["codigo"]][0]["id"]
                else:
                    avisos.append(f"{onde}: sem Subitem.")
            if not e:
                e = por_nome.get((chave(get(l, "Disciplina")), chave(get(l, "Assunto"))))
                if e:
                    avisos.append(f"{onde}: sem Código válido; assunto reconhecido pelo nome ({e['codigo']}).")
                else:
                    avisos.append(f"{onde}: Código '{get(l, 'Código')}' não existe no edital; questão fora da contagem.")
            gab = RESP.get(get(l, "Gabarito").upper(), "")
            resp = RESP.get(get(l, "Sua resposta").upper(), "")
            if gab not in ("C", "E"):
                avisos.append(f"{onde}: Gabarito '{get(l, 'Gabarito')}' inválido (use C ou E).")
            if not resp:
                avisos.append(f"{onde}: Sua resposta '{get(l, 'Sua resposta')}' inválida (use C, E ou B).")
            hist.append({
                "rodada": rod, "data": datas.get(rod, ""), "questao": num,
                "codigo": e["codigo"] if e else get(l, "Código"), "subitem": sub,
                "prova": e["prova"] if e else get(l, "Prova"),
                "disciplina": e["disciplina"] if e else get(l, "Disciplina"),
                "assunto": e["assunto"] if e else get(l, "Assunto"),
                "tema": get(l, "Tema"), "enunciado": get(l, "Enunciado"),
                "gabarito": gab, "resposta": resp, "observacao": get(l, "Observação"),
                "_ok": bool(e) and gab in ("C", "E") and resp in ("C", "E", "B"),
            })

    for h in hist:
        h["resultado"] = ("" if not h["_ok"] else "Em branco" if h["resposta"] == "B"
                          else "Certo" if h["resposta"] == h["gabarito"] else "Errado")
    validas = [h for h in hist if h["_ok"]]
    rodadas = sorted({h["rodada"] for h in hist})
    proxima = f"R{(max(int(r[1:]) for r in vistas) if vistas else 0) + 1:02d}"

    DADOS.mkdir(exist_ok=True)
    with open(DADOS / "assuntos.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["codigo", "prova", "disciplina", "item", "assunto"])
        w.writerows([e["codigo"], e["prova"], e["disciplina"], e["item"], e["assunto"]] for e in edital)

    campos = ["rodada", "data", "questao", "codigo", "subitem", "prova", "disciplina", "assunto", "tema",
              "enunciado", "gabarito", "resposta", "observacao"]
    with open(DADOS / "historico.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        w.writerows(hist)

    # Prioridades — mesma conta do painel (index.html, função prioridade).
    cont = defaultdict(lambda: [0, 0, 0])
    ultima = {}
    prova_t = defaultdict(lambda: [0, 0, 0])
    sub_t = defaultdict(lambda: [0, 0, 0])
    for h in validas:
        k = {"Certo": 0, "Errado": 1, "Em branco": 2}[h["resultado"]]
        cont[h["codigo"]][k] += 1
        prova_t[h["prova"]][k] += 1
        if h["subitem"]:
            sub_t[h["subitem"]][k] += 1
        ultima[h["codigo"]] = max(ultima.get(h["codigo"], ""), h["rodada"])
    media = {p: liq(*prova_t[p]) or 0 for p in PROVA}
    prio = []
    for e in edital:
        c, er, b = cont[e["codigo"]]
        n, m, K = c + er + b, media[e["prova"]], 3
        net = liq(c, er, b)
        adj = (n * net + K * m) / (n + K) if n else max(-1, m - .15)
        itens, peso, _ = PROVA[e["prova"]]
        risco = (1 - adj) * itens * peso / n_assuntos[e["prova"]]
        status = ("Não treinado" if n == 0 else "Crítico" if net < .25 else "Atenção" if net < .6 else "Bom")
        prio.append({**e, "questoes": n, "certas": c, "erradas": er, "brancos": b, "liquido": pct(net),
                     "ultima_rodada": ultima.get(e["codigo"], ""), "status": status,
                     "acao": "Estudar" if n == 0 else "Revisar", "pontos_em_jogo": round(risco, 2),
                     "sub_total": len(subs_do[e["codigo"]]),
                     "sub_cobertos": sum(1 for s_ in subs_do[e["codigo"]] if s_["id"] in sub_t)})
    prio.sort(key=lambda x: -x["pontos_em_jogo"])
    with open(DADOS / "prioridades.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["posicao", "codigo", "prova", "disciplina", "assunto", "questoes", "certas", "erradas",
                    "brancos", "liquido", "status", "ultima_rodada", "acao", "pontos_em_jogo",
                    "subitens_cobertos", "subitens_total"])
        for i, x in enumerate(prio, 1):
            w.writerow([i, x["codigo"], x["prova"], x["disciplina"], x["assunto"], x["questoes"], x["certas"],
                        x["erradas"], x["brancos"], x["liquido"], x["status"], x["ultima_rodada"], x["acao"],
                        f"{x['pontos_em_jogo']:.2f}", x["sub_cobertos"], x["sub_total"]])

    # Contexto para o chat
    L = ["# Contexto dos simulados CGU 2026 (gerado automaticamente — não editar)", "",
         f"- Rodadas registradas: {', '.join(rodadas) or 'nenhuma'}",
         f"- **Próxima rodada: {proxima}** → salvar como `simulados/CGU_Simulado_Rodada_{proxima[1:]}.xlsx`",
         f"- Questões registradas: {len(validas)}", "", "## Desempenho acumulado por prova", "",
         "| Prova | Questões | C | E | B | Líquido | Projeção | Mínimo |", "|---|---|---|---|---|---|---|---|"]
    tot = 0
    for p, (itens, peso, minimo) in PROVA.items():
        c, er, b = prova_t[p]
        l = liq(c, er, b)
        proj = None if l is None else l * itens * peso
        tot += proj or 0
        L.append(f"| {p} | {c + er + b} | {c} | {er} | {b} | {pct(l)} | "
                 f"{'' if proj is None else f'{proj:.1f}'} de {itens * peso} | {minimo} |")
    L += [f"| Total | | | | | | {tot:.1f} de 260 | 78 |", "",
          "## Prioridade por assunto (maior primeiro)", "",
          "Pontos em jogo = quanto o assunto ainda pode render na prova real, pela mesma conta do painel.", "",
          "| # | Código | Assunto | Q | C/E/B | Líquido | Status | Última | Pts | Subitens cobertos |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for i, x in enumerate(prio, 1):
        L.append(f"| {i} | {x['codigo']} | {x['assunto']} | {x['questoes']} | "
                 f"{x['certas']}/{x['erradas']}/{x['brancos']} | {x['liquido'] or '—'} | {x['status']} | "
                 f"{x['ultima_rodada'] or '—'} | {x['pontos_em_jogo']:.1f} | {x['sub_cobertos']}/{x['sub_total']} |")
    # Subitens: os nunca cobrados e os com erro/branco, na ordem da prioridade do assunto
    nunca = [(x["codigo"], s_) for x in prio for s_ in subs_do[x["codigo"]] if s_["id"] not in sub_t]
    L += ["", f"## Subitens nunca cobrados ({len(nunca)} de {len(subitens)}) — na ordem de prioridade do assunto", "",
          "Texto completo de cada subitem em `scripts/edital_subitens.csv`.", ""]
    for c in dict.fromkeys(c for c, _ in nunca):
        L.append(f"- **{c}:** " + " · ".join(f"{s_['id']} {s_['texto'][:70].rstrip(' ;,.')}…"
                                             if len(s_['texto']) > 70 else f"{s_['id']} {s_['texto'].rstrip('.')}"
                                             for cc, s_ in nunca if cc == c))
    fracos = [(sid, t) for sid, t in sub_t.items() if t[1] + t[2] > 0]
    fracos.sort(key=lambda x: (-(x[1][1] + x[1][2]), x[0]))
    L += ["", "## Subitens com erros ou brancos (acumulado)", "",
          "| Subitem | C/E/B |", "|---|---|"]
    L += [f"| {sid} | {t[0]}/{t[1]}/{t[2]} |" for sid, t in fracos]
    # Erros e brancos ainda não "resolvidos" (última aparição do mesmo enunciado não foi acerto)
    ult_enun = {}
    for h in validas:
        ult_enun[(h["codigo"], chave(h["enunciado"]))] = h
    pend = sorted((h for h in ult_enun.values() if h["resultado"] != "Certo"),
                  key=lambda h: (h["codigo"], h["rodada"]))
    L += ["", f"## Itens para revisão ({len(pend)}) — errados ou em branco na última vez em que apareceram", "",
          "Use como base para questões de revisão com enunciado e contexto diferentes.", "",
          "| Subitem | Rodada | Resultado | Gabarito | Enunciado |", "|---|---|---|---|---|"]
    for h in pend:
        L.append(f"| {h['subitem'] or h['codigo']} | {h['rodada']} | {h['resultado']} | {h['gabarito']} | "
                 f"{h['enunciado'].replace('|', '/')} |")
    rec = rodadas[-2:]
    L += ["", f"## Temas das últimas rodadas ({', '.join(rec) or '—'}) — evitar repetir em bloco", ""]
    for r in rec:
        temas = [f"{h['subitem'] or h['codigo']} {h['tema'] or h['enunciado'][:70] + '…'}" for h in validas if h["rodada"] == r]
        L.append(f"- **{r}:** " + "; ".join(temas))
    (DADOS / "contexto.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    with open(DADOS / "subitens.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "codigo", "subitem", "texto"])
        w.writerows([s_["id"], s_["codigo"], s_["subitem"], s_["texto"]] for s_ in subitens)

    (DADOS / "avisos.txt").write_text("\n".join(avisos) + ("\n" if avisos else ""), encoding="utf-8")
    for a in avisos:
        print("  aviso:", a)
    print(f"{len(edital)} assuntos, {len(subitens)} subitens ({len(sub_t)} cobertos), {len(hist)} questões ({len(validas)} válidas), "
          f"rodadas {', '.join(rodadas)}; próxima {proxima}; {len(avisos)} aviso(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
