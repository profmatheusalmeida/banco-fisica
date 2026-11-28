# Trem de 240 m a 72 km/h atravessa o túnel em 30 s
v = 72 / 3.6; L = v * 30 - 240
assert abs(L - 360) < 1e-9
assert {600, 840, 1920, 120} == {v*30, v*30 + 240, 72*30 - 240, v*30 - 2*240}  # distratores
print("ok", L)
