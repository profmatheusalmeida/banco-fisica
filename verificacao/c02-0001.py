# UFRGS São Paulo × Camaquã: encontro no km 740 (Garopaba)
t = 1300 / (74 + 56); s = 74 * t
cidades = {"Camboriú": 640, "Garopaba": 740, "Laguna": 800, "Araranguá": 910, "Torres": 960}
assert abs(t - 10) < 1e-9 and min(cidades, key=lambda c: abs(cidades[c] - s)) == "Garopaba"; print("ok", t, s)
