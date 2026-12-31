"""Comprueba piloto.py con codigo aparte y prueba otras reglas (tarea M1).

Uso:  python analisis/verificacion.py data/raw/chatgpt_reviews.csv
Solo imprime conteos. No guarda resenas ni toca otros archivos.
"""
import re, sys
from collections import Counter
from math import erfc, sqrt
import pandas as pd

d = pd.read_csv(sys.argv[1], usecols=["reviewId", "content", "score", "at"])
d["at"] = pd.to_datetime(d["at"])
rep = d[d.reviewId.duplicated(keep=False)]
ok = (rep.drop_duplicates("reviewId").set_index("reviewId")["at"].sort_index() == rep.groupby("reviewId")["at"].max()).mean()
print(f"filas {len(d)} | id repetidos: {100*ok:.1f}% de las veces la primera fila es la version mas nueva")
d = d.drop_duplicates("reviewId").dropna(subset=["content"])
print("unicas", len(d))
d = d[(d["at"] >= "2025-01-01") & (d["at"] < "2026-12-24")].copy()
d["mes"], d["despues"] = d["at"].dt.strftime("%Y-%m"), d["at"] >= "2026-02-09"
print("periodo", len(d), "| estrellas, todas las resenas:", d.groupby("despues").score.mean().round(2).to_dict())
dias = pd.date_range("2025-01-01", "2026-12-23").strftime("%Y-%m-%d")
con_datos = set(d["at"].dt.normalize().drop_duplicates().dt.strftime("%Y-%m-%d"))
faltan = [x for x in dias if x not in con_datos]
print("dias sin resenas", len(faltan), "de", len(dias), dict(Counter(x[:7] for x in faltan)))
u = d[d.content.str.split().str.len() >= 5].copy()
u["baja"], t = u.score <= 2, u.content.str.lower()

def original(x):
    return {p.strip() for p in re.split(r"(?<=[.!?])\s+", x) if len(p.split()) >= 5}

def sin_puntuacion(x):
    partes = (re.sub(r"[^\w\s']", " ", p).split() for p in re.split(r"[.!?\n\r]+", x))
    return {" ".join(p) for p in partes if len(p) >= 5}

def marcar(frases, minimo):
    r = pd.Series(False, index=u.index)
    for ix in u.groupby("mes").groups.values():
        c = Counter(x for f in frases[ix] for x in f)
        malas = {x for x, n in c.items() if n >= minimo}
        r[ix] = frases[ix].map(lambda f: not f.isdisjoint(malas))
    return r

def h1(x, ads):
    a, n1, b, n2 = (int(v) for k in (False, True) for y in [x[x.despues == k]]
                    for v in ((y.baja & ads[y.index]).sum(), y.baja.sum()))
    N = n1 + n2
    q = N * (a * (n2 - b) - b * (n1 - a)) ** 2 / ((a + b) * (N - a - b) * n1 * n2)
    return f"{a}/{n1} = {100*a/n1:.2f}% | {b}/{n2} = {100*b/n2:.2f}% | chi2 {q:.1f} p {erfc(sqrt(q/2)):.1e} phi {sqrt(q/N):.3f}"

ADS = r"\bads\b|\badverts?\b|\badvertisements?\b|\badvertising\b|\bsponsored\b"
ads = t.str.contains(ADS)
print("\ncon repetidas:", h1(u, ads))
fo, fn = t.map(original), t.map(sin_puntuacion)
for nombre, f, k in (("original", fo, 20), ("original", fo, 10), ("original", fo, 50), ("sin puntuacion", fn, 20)):
    r = marcar(f, k)
    if (nombre, k) == ("original", 20): base = r
    print(f"\n{nombre}, minimo {k}: marca {r.sum()}, en agosto 2026 {int((r & (u.mes == '2026-08')).sum())}\n  ", h1(u[~r], ads[~r]))
    if k == 20: print("   marcadas fuera de agosto, por estrellas:", u[r & (u.mes != "2026-08")].score.value_counts().sort_index().to_dict())
l = u[~base]; tl = t[l.index]
print("\nPalabras clave (sin repetidas)")
for nombre, p in (("actual", ADS), ("+ ad", ADS + r"|\bad\b"),
                  ("ampliada, la de piloto.py", ADS + r"|\bad\b|\bno adds?\b")):
    m = tl.str.contains(p); print(f"  {nombre}: {m.sum()} mencionan |", h1(l, m))

# Las repetidas que mencionan anuncios: cuantas frases distintas hay (RQ1)
r = t[base & (u.mes == "2026-08")]
r = r[r.str.contains(ADS + r"|\bad\b|\bno adds?\b")]
c = Counter(f for x in r for f in re.split(r"(?<=[.!?])\s+", x) if re.search(ADS, f))
print(f"\nRepetidas de agosto con anuncios: {len(r)} resenas, {len(c)} frases distintas")
for f, n in c.most_common(): print(f"  {n}  {f}")
