"""Gera os dados do player (player/data/*.json) a partir do repositório.
Uso: python3 scripts/montar_dados_player.py"""
import json, re, glob, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, "player", "data")
os.makedirs(SAIDA, exist_ok=True)

# capítulos: tabela de docs/divisao-didatica.md
caps = []
for linha in open(os.path.join(RAIZ, "docs", "divisao-didatica.md"), encoding="utf8"):
    m = re.match(r"\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(geral|nacional)\s*\|", linha)
    if m:
        caps.append({"n": int(m[1]), "titulo": m[2], "assunto": m[3], "perfil": m[4]})
assert len(caps) == len({c["n"] for c in caps}), "número de capítulo repetido"

inv = {}
for f in sorted(glob.glob(os.path.join(RAIZ, "inventario", "cap*.json"))):
    d = json.load(open(f, encoding="utf8"))
    ids = [a["id"] for a in d["arquetipos"]]
    assert len(ids) == len(set(ids)), f"arquétipo repetido em {f}"
    secs = {s["id"] for s in d["secoes"]}
    for a in d["arquetipos"]:
        assert a["secao"] in secs, f"{a['id']}: seção {a['secao']} não existe"
        assert re.fullmatch(r"nucleo|aprof|fora|mover:(\d+|apendice)", a["sugestao"]), a["id"]
    inv[str(d["capitulo"])] = d

questoes = []
for f in sorted(glob.glob(os.path.join(RAIZ, "questoes", "**", "*.json"), recursive=True)):
    questoes.append(json.load(open(f, encoding="utf8")))

json.dump(caps, open(os.path.join(SAIDA, "capitulos.json"), "w", encoding="utf8"), ensure_ascii=False)
json.dump(inv, open(os.path.join(SAIDA, "inventario.json"), "w", encoding="utf8"), ensure_ascii=False)
json.dump(questoes, open(os.path.join(SAIDA, "questoes.json"), "w", encoding="utf8"), ensure_ascii=False)
print(f"{len(caps)} capítulos, {len(inv)} inventário(s), {sum(len(d['arquetipos']) for d in inv.values())} arquétipos, {len(questoes)} questões")
