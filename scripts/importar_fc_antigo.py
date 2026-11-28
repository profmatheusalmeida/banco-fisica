"""Importa as questões aprovadas da Física Clássica (banco antigo, capNN_*.py) para o formato novo.
uso: python3 scripts/importar_fc_antigo.py PASTA_CODIGO MODULO CAPITULO_NOVO
ex.: python3 scripts/importar_fc_antigo.py ".../Código das questões" cap04 2"""
import sys, os, json, re, random, importlib
pasta, modulo, cap = sys.argv[1], sys.argv[2], int(sys.argv[3])
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, pasta)
m = importlib.import_module(modulo)
inv = json.load(open(os.path.join(R, "inventario", f"cap{cap:02d}.json"), encoding="utf8"))
arq_de = {}
for a in inv["arquetipos"]:
    for ref in a.get("no_banco", []):
        n = re.match(r"FC1 ex\. (\d+)", ref).group(1)
        assert n not in arq_de, f"ex. {n} em dois arquétipos"
        arq_de[n] = a
saida = os.path.join(R, "questoes", f"cap{cap:02d}"); os.makedirs(saida, exist_ok=True)
LETRAS = "ABCDE"
for i, c in enumerate(m.CARDS, 1):
    n = re.match(r"ex\. (\d+)", c["ref"]).group(1)
    a = arq_de[n]
    fonte = re.match(r"\s*\(([^)]+)\)", c["pergunta"])
    vest = bool(fonte)
    alts = [{"texto": t, "comentario": com} for t, com in c["alts"]]
    if not vest:   # questões nossas: posição da correta variada, mas fixa (semente pelo id)
        random.Random(f"c{cap:02d}-{n}").shuffle(alts)
    certa = [k for k, x in enumerate(alts) if x["comentario"] is None]
    assert len(certa) == 1, c["ref"]
    q = {
        "id": f"c{cap:02d}-fc{int(n):03d}", "capitulo": cap, "arquetipo": a["id"], "tipo": "alternativas",
        "secao": "vestibular" if vest else "proposto", "nivel": None,
        "trilha": "aprofundamento" if a["sugestao"] == "aprof" else "nucleo", "perfil": "geral",
        "origem": f"FC1 cap. 4 {c['ref']}", "fonte_impressa": fonte.group(1) if vest else None,
        "figura": c.get("fig"), "figura_desc": c.get("figdesc"),
        "status": "aprovado", "historico": "aprovada em out/2026 no banco antigo (Física Clássica)",
        "enunciado": c["pergunta"], "alternativas": alts, "gabarito": LETRAS[certa[0]],
        "resolucao": c["explicacao"], "atencao": c.get("pegadinha"),
    }
    json.dump(q, open(os.path.join(saida, q["id"] + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(m.CARDS), "questões importadas; sem arquétipo:", sorted(set(re.match(r"ex\. (\d+)", c["ref"]).group(1) for c in m.CARDS) - set(arq_de), key=int))
from collections import Counter
print("gabaritos:", Counter(json.load(open(os.path.join(saida,f)))["gabarito"] for f in os.listdir(saida)))
