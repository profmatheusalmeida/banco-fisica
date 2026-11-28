# Velocidade relativa: I e II corretas, III incorreta
I = (90 - 60) == 30
II = abs(3.0 / (90 + 60) * 60 - 1.2) < 1e-9
III = abs(1.5 / (90 - 60) * 60 - 1.5) < 1e-9
assert (I, II, III) == (True, True, False); print("ok")
