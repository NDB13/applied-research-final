"""Mide cuanto coinciden Mark y Nessim en las primeras 100 resenas (tarea M3).

Uso:  python analisis/kappa.py analisis/clasificacion/mark.csv analisis/clasificacion/nessim.csv
Usa las respuestas originales, antes de hablar las diferencias.
"""
import sys
import pandas as pd

COLUMNAS = ["ads", "pays", "complaint", "emotion", "action"]
a, b = (pd.read_csv(f, dtype=str, keep_default_na=False).assign(id=lambda x: x.id.astype(int)).set_index("id")
        for f in sys.argv[1:3])
ids = list(range(1, 101))
for nombre, x in zip(sys.argv[1:3], (a, b)):
    faltan = [i for i in ids if i not in x.index]
    if faltan or x.index.duplicated().any():
        sys.exit(f"MAL: {nombre} no tiene las 100 una sola vez. Faltan: {faltan[:20]}")
a, b = a.loc[ids], b.loc[ids]

def kappa(x, y):
    po = (x == y).mean()
    p, q = x.value_counts(normalize=True), y.value_counts(normalize=True)
    pe = sum(p.get(v, 0) * q.get(v, 0) for v in set(p.index) | set(q.index))
    return po, None if pe == 1 else (po - pe) / (1 - pe)

print("| Codigo | Coinciden | Kappa | |\n|---|---|---|---|")
for c in COLUMNAS:
    po, k = kappa(a[c], b[c])
    print(f"| {c} | {100*po:.0f}% | {'no se puede: los 2 usaron 1 solo valor' if k is None else f'{k:.2f}'} | "
          f"{'revisar la definicion' if k is not None and k < .70 else ''} |")
print("\nDiferencias (id: primero / segundo)")
for c in COLUMNAS:
    d = a.index[a[c] != b[c]]
    print(f"- {c} ({len(d)}): " + ", ".join(f"{i}: {a[c][i]} / {b[c][i]}" for i in d))
