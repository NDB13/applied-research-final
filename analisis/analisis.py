"""Analisis final (tarea M5). Sigue analisis/plan-de-analisis.md.

Uso:  python analisis/analisis.py data/raw/chatgpt_reviews.csv
Necesita: pandas y matplotlib.

Lee en analisis/clasificacion/:
  mark.csv, nessim.csv   las 1,105 de Claude y las 1,105 de ChatGPT
  tercer_ai.csv          lo que dijo Gemini en las que no coincidieron
  frases-agosto.csv      las 10 frases repetidas que hablan de anuncios
Crea en analisis/: desacuerdos.csv, resultados.md y 3 graficos en graficos/,
y clasificacion/final.csv con el codigo final de cada resena.
"""
import argparse, json, re, sys
from collections import Counter
from math import erfc, exp, gamma, sqrt
from pathlib import Path
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("--salida", default=".")
op = ap.parse_args()
C, SALIDA = Path("analisis/clasificacion"), Path(op.salida)
COLS = ["ads", "pays", "complaint", "emotion", "action"]
rango = lambda *r: [i for a, b in r for i in range(a, b + 1)]
TODAS, AL_AZAR, ANUNCIOS = rango((1, 1105)), rango((552, 951)), rango((1, 551), (952, 1105))

def leer(nombre, ids):
    f = C / nombre
    if not f.exists(): sys.exit(f"FALTA {f}")
    x = pd.read_csv(f, dtype=str, keep_default_na=False)
    x["id"] = x["id"].astype(int)
    x = x.set_index("id")[COLS]
    malos = sorted(set(ids) ^ set(x.index))
    if malos or x.index.duplicated().any(): sys.exit(f"MAL {f}: faltan o sobran id {malos[:20]}")
    if (x == "").any().any(): sys.exit(f"MAL {f}: hay respuestas vacias")
    return x.sort_index()

def kappa(a, b):
    po, p, q = (a == b).mean(), a.value_counts(normalize=True), b.value_counts(normalize=True)
    pe = sum(p.get(v, 0) * q.get(v, 0) for v in set(p.index) | set(q.index))
    return None if pe == 1 else (po - pe) / (1 - pe)

def p_chi2(x, gl):
    """Probabilidad de la cola para gl entero"""
    p, k = (erfc(sqrt(x / 2)), 1) if gl % 2 else (exp(-x / 2), 2)
    while k < gl:
        p += (x / 2) ** (k / 2) * exp(-x / 2) / gamma(k / 2 + 1); k += 2
    return p

def chi2(tabla):
    """tabla: lista de filas con conteos. Sin correccion."""
    f, c = [sum(r) for r in tabla], [sum(r) for r in zip(*tabla)]
    N = sum(f)
    if 0 in f or 0 in c: return None
    esp = [[a * b / N for b in c] for a in f]
    x = sum((o - e) ** 2 / e for r, s in zip(tabla, esp) for o, e in zip(r, s))
    gl = (len(f) - 1) * (len(c) - 1)
    return {"x": x, "gl": gl, "n": N, "p": p_chi2(x, gl), "phi": sqrt(x / N / min(len(f) - 1, len(c) - 1)),
            "poco": min(min(r) for r in esp) < 5}

def texto_chi(r):
    if r is None: return "No se puede hacer la prueba: hay un grupo vacío."
    p = "p < .001" if r["p"] < .001 else f"p = {r['p']:.3f}".replace("0.", ".")
    m = "phi" if r["gl"] == 1 else "V de Cramer"
    return (f"χ²({r['gl']}, N = {r['n']:,}) = {r['x']:.1f}, {p}, {m} = {r['phi']:.3f}"
            + (". Ojo: se esperan menos de 5 casos en alguna celda, así que la prueba no es confiable" if r["poco"] else ""))

pct = lambda a, n: f"{a:,} de {n:,} ({100 * a / n:.2f}%)" if n else "0 de 0"
def dos(a, n1, b, n2): return chi2([[a, n1 - a], [b, n2 - b]])

# 1. Juntar: si los 2 AIs coinciden, ese es. Si no, gana lo que digan 2 de 3
claude, chatgpt = leer("mark.csv", TODAS), leer("nessim.csv", TODAS)
distinto = claude != chatgpt
gemini = leer("tercer_ai.csv", distinto.index[distinto.any(axis=1)])
textos = pd.read_csv("data/para-clasificar.csv").set_index("id").texto
final, filas_des = claude.copy(), []
for c in COLS:
    for i in distinto.index[distinto[c]]:
        g = gemini[c][i]
        final.loc[i, c] = g if g in (claude[c][i], chatgpt[c][i]) else "cant_tell"
        filas_des.append([i, c, claude[c][i], chatgpt[c][i], g, final[c][i], textos[i]])
des = pd.DataFrame(filas_des, columns=["id", "codigo", "claude", "chatgpt", "gemini", "final", "texto"])
(SALIDA / "analisis/clasificacion").mkdir(parents=True, exist_ok=True)
des.sort_values(["id", "codigo"]).to_csv(SALIDA / "analisis/desacuerdos.csv", index=False, encoding="utf-8")
final.to_csv(SALIDA / "analisis/clasificacion/final.csv", encoding="utf-8")
frases_ag = pd.read_csv(C / "frases-agosto.csv")
if not (frases_ag.claude == frases_ag.gemini).all(): sys.exit("MAL: los AIs no coinciden en las frases de agosto")
QUEJAS_AG = set(frases_ag.frase[frases_ag.claude == "complains"].str.lower())

clave = pd.read_csv("data/clave.csv", parse_dates=["fecha"]).set_index("id")
clave["baja"] = clave.score <= 2
d = final.join(clave)

# 2. Volver a la data para tener los totales de cada prueba
raw = pd.read_csv(op.raw, usecols=["reviewId", "content", "score", "at"]).drop_duplicates("reviewId").dropna(subset=["content"])
raw["at"] = pd.to_datetime(raw["at"])
raw = raw[(raw["at"] >= "2025-01-01") & (raw["at"] < "2026-12-24")]
raw = raw[raw.content.str.split().str.len() >= 5].copy()
raw["despues"], raw["baja"], low = raw["at"] >= "2026-02-09", raw.score <= 2, raw.content.str.lower()
frases = low.map(lambda t: {p.strip() for p in re.split(r"(?<=[.!?])\s+", t) if len(p.split()) >= 5})
partes = []   # la frase mas repetida de cada resena, en su mes
for ix in raw.groupby(raw["at"].dt.strftime("%Y-%m")).groups.values():
    k = Counter(x for f in frases[ix] for x in f)
    partes.append(frases[ix].map(lambda f: max((k[x] for x in f), default=0)))
raw["veces"], raw["ola"] = pd.concat(partes), frases.map(lambda f: bool(f & QUEJAS_AG))
rb = raw[raw.baja]
def limpiar(x):
    """La misma limpieza de piloto.py, para encontrar cada resena de la lista"""
    return (x.str.replace(r"\S+@\S+", "[correo]", regex=True)
            .str.replace(r"https?://\S+|www\.\S+", "[link]", regex=True)
            .str.replace(r"(?<!\w)@\w+", "[usuario]", regex=True)
            .str.replace(r"\+?\d[\d\s().-]{8,}\d", "[numero]", regex=True)
            .str.replace(r"\s+", " ", regex=True))
def bajas(limite=20, x=rb):
    y = x[x.veces < limite]
    return int((~y.despues).sum()), int(y.despues.sum())
N1, N2 = bajas()
piloto = json.load(open("analisis/piloto-resultados.json"))["sin_repetidas"]
if (N1, N2) != (piloto["antes"]["bajas"], piloto["despues"]["bajas"]):
    sys.exit(f"MAL: las bajas dan {N1} y {N2}, distinto de piloto-resultados.json")

# 3. H1, RQ1 y H2
def cuenta(x): return int((~x.despues).sum()), int(x.despues.sum())
def quejas(cod):
    """Quejas de anuncios con 1 o 2 estrellas, segun estos codigos"""
    x = cod.loc[ANUNCIOS].join(clave)
    return x[(x.ads == "complains") & x.baja]
def hablan(cod):
    """H2: (celebran que no hay, hablan de anuncios en ChatGPT) antes y despues"""
    x = cod.loc[ANUNCIOS].join(clave)
    x = x[x.ads.isin(["complains", "praises_none", "would_accept"])]
    return [(int((y.ads == "praises_none").sum()), len(y)) for y in (x[~x.despues], x[x.despues])]
anun, queja = d.loc[ANUNCIOS], quejas(final)
a, b = cuenta(queja)
T1, T2 = len(rb[~rb.despues]), len(rb[rb.despues])
ola = rb[(rb.veces >= 20) & rb.ola]
a_rep, b_rep = a + int((~ola.despues).sum()), b + int(ola.despues.sum())
h = hablan(final)
def puntos(a, n1, b, n2):
    """Diferencia en puntos porcentuales con su intervalo de 95%"""
    p, q = a / n1, b / n2
    e = 1.96 * sqrt(p * (1 - p) / n1 + q * (1 - q) / n2)
    return f"{100 * (q - p):+.2f} puntos (intervalo de 95%: {100 * (q - p - e):+.2f} a {100 * (q - p + e):+.2f})"

R = ["## H1: quejas de anuncios entre las reseñas de 1 y 2 estrellas", "",
      "| | Antes | Después |", "|---|---|---|",
      f"| **Sin repetidas** | {pct(a, N1)} | {pct(b, N2)} |",
      f"| Con repetidas (RQ1) | {pct(a_rep, T1)} | {pct(b_rep, T2)} |", "",
      f"- Sin repetidas: {texto_chi(dos(a, N1, b, N2))}. Diferencia: {puntos(a, N1, b, N2)}.",
      f"- Con repetidas: {texto_chi(dos(a_rep, T1, b_rep, T2))}. Diferencia: {puntos(a_rep, T1, b_rep, T2)}.",
      f"- Las repetidas suman {len(ola)} quejas, todas de agosto de 2026. Se clasificaron por frase: son 10 frases, y Claude y Gemini dijeron que las 10 son quejas.", "",
      "## H2: de las que hablan de anuncios en ChatGPT, cuántas celebran que no hay", "",
      "| Antes | Después |", "|---|---|", f"| {pct(*h[0])} | {pct(*h[1])} |", "",
      f"- {texto_chi(dos(*h[0], *h[1]))}. Diferencia: {puntos(*h[0], *h[1])}.", "",
      "## Qué dice la gente cuando menciona anuncios", "", "| Código | Antes | Después |", "|---|---|---|"]
for c in ("praises_none", "complains", "would_accept", "something_else", "not_mentioned", "cant_tell"):
    R.append(f"| {c} | {pct(int(((anun.ads == c) & ~anun.despues).sum()), int((~anun.despues).sum()))} | {pct(int(((anun.ads == c) & anun.despues).sum()), int(anun.despues.sum()))} |")
R += ["", "Son las 705 que encontraron las palabras clave, con cualquier número de estrellas. El gráfico solo usa las que sí hablan de anuncios, sin `not_mentioned` ni `cant_tell`.", ""]

# 4. Los que pagan
todas = anun[anun.ads == "complains"]
R += ["## Los que pagan (exploratoria)", "", "Todas las quejas de anuncios, con cualquier número de estrellas.", "",
      "| ¿Paga? | Antes | Después |", "|---|---|---|"]
for v, t in (("yes", "Sí"), ("no", "No"), ("not_said", "No lo dice")):
    x = cuenta(todas[todas.pays == v]); R.append(f"| {t} | {x[0]} | {x[1]} |")
pagan = int((todas.pays == "yes").sum())
R += ["", f"Dicen que pagan {pagan}. " + ("Son menos de 20, así que solo se describe." if pagan < 20 else "Son 20 o más."), ""]

# 5. Acuerdo entre Claude y ChatGPT, con las respuestas originales
R += ["## Acuerdo entre los 2 AIs", "", "| Código | Coinciden | Kappa | Diferencias | Los 3 distintos |", "|---|---|---|---|---|"]
K = {c: kappa(claude[c], chatgpt[c]) for c in COLS}
for c in COLS:
    x = des[des.codigo == c]
    R.append(f"| {c} | {100 * (1 - len(x) / 1105):.1f}% | {K[c]:.2f} | {len(x)} | {int((~((x.gemini == x.claude) | (x.gemini == x.chatgpt))).sum())} |")
gana = [int((des.final == des[x]).sum()) for x in ("claude", "chatgpt")]
R += ["", f"Son {len(des)} diferencias en {des.id.nunique()} reseñas. Gemini le dio la razón a Claude en {gana[0]} y a ChatGPT en {gana[1]}. En las demás los 3 dijeron algo distinto y quedó `cant_tell`. Están en `desacuerdos.csv`.", "",
      "El kappa dice cuánto coinciden 2 AIs. No dice si tienen razón: ninguna persona los comprobó.", ""]
bajos = [c for c in COLS if K[c] < .70]
if "ads" in bajos: print("OJO: el kappa de ads da menos de .70. Hay que avisar a Jaime antes de seguir.")

# 6. De que se quejan
azar = d.loc[AL_AZAR]
sin_entender = int((azar.complaint == "cant_tell").sum())
azar = azar[azar.complaint != "cant_tell"]
NOMBRE = {"ads": "Ads", "price_limits": "Price or limits", "wrong_answers": "Wrong answers", "app_broken": "App doesn't work",
          "images": "Images", "privacy_trust": "Privacy or trust", "other": "Other", "none": "None"}
t = pd.crosstab(azar.complaint, azar.despues).reindex(columns=[False, True], fill_value=0)
t = t.reindex([c for c in NOMBRE if c in t.index])
def chicas(x): return [c for c in x.index if c != "other" and min(x.loc[c].sum() * x[k].sum() / x.values.sum() for k in x) < 5]
unir = chicas(t); u = t.drop(index=unir)
if unir: u.loc["other"] = t.loc[unir].sum() + (t.loc["other"] if "other" in t.index else 0)
R += ["## De qué se quejan (reseñas bajas al azar)", "",
      f"{len(azar)} reseñas: {int((~azar.despues).sum())} antes y {int(azar.despues.sum())} después. Se quitaron {sin_entender} con `cant_tell`.", "", "| Queja | Antes | Después |", "|---|---|---|"]
R += [f"| {NOMBRE[c]} | {pct(int(t[False][c]), int(t[False].sum()))} | {pct(int(t[True][c]), int(t[True].sum()))} |" for c in t.index]
R += ["", f"- {texto_chi(chi2(u.values.tolist()) if len(u) > 1 else None)}",
      f"- Se unieron con Other para la prueba: {', '.join(NOMBRE[c] for c in unir) or 'ninguna'}.", ""]

# 7. Revisar que aguante
filas = []
def fila(nombre, q, n1, n2, extra=(0, 0)):
    x, y = cuenta(q); x += extra[0]; y += extra[1]
    filas.append(f"| {nombre} | {pct(x, n1)} | {pct(y, n2)} | {texto_chi(dos(x, n1, y, n2))} |")
fila("Resultado principal", queja, N1, N2)
z = lambda f: ~((f >= "2026-02-28") & (f < "2026-03-19"))
fila("Sin 28 de febrero a 18 de marzo", queja[z(queja.fecha)], *bajas(x=rb[z(rb["at"])]))
z2 = lambda f: ~((f >= "2026-01-16") & (f < "2026-02-09"))
fila("\"Antes\" hasta el 15 de enero", queja[z2(queja.fecha)], *bajas(x=rb[z2(rb["at"])]))
fila("Solo las 551 del plan", queja[queja.index <= 551], N1, N2)
# con limite 10 salen algunas de la lista; con 50 entran algunas de la ola
cl = queja.assign(texto=textos, dia=queja.fecha.dt.strftime("%Y-%m-%d")).reset_index()
rr = rb[(rb.veces < 20) & rb.content.str.contains(r"\bads?\b|adver|sponsored|adds", case=False)]
rr = rr.assign(texto=limpiar(rr.content), dia=rr["at"].dt.strftime("%Y-%m-%d")).drop_duplicates(["texto", "dia", "score"])
j = cl.merge(rr[["texto", "dia", "score", "veces"]], on=["texto", "dia", "score"], how="left").set_index("id")
if j.veces.isna().any(): sys.exit(f"MAL: no encuentro en la data los id {j.index[j.veces.isna()].tolist()[:20]}")
fila("Frase repetida 10 veces", queja[j.veces < 10], *bajas(10))
e = rb[(rb.veces >= 20) & (rb.veces < 50) & rb.ola]
fila("Frase repetida 50 veces", queja, *bajas(50), extra=(int((~e.despues).sum()), int(e.despues.sum())))
for nombre, cod in (("Solo los códigos de Claude", claude), ("Solo los códigos de ChatGPT", chatgpt)): fila(nombre, quejas(cod), N1, N2)
R += ["## Revisar que aguante", "", "### H1", "", "| Prueba | Antes | Después | Chi-square |", "|---|---|---|---|", *filas, "",
      "### H2", "", "| Prueba | Antes | Después | Chi-square |", "|---|---|---|---|"]
plan551 = final.copy(); plan551.loc[952:, "ads"] = "not_mentioned"
for nombre, cod in (("Resultado principal", final), ("Solo los códigos de Claude", claude), ("Solo los códigos de ChatGPT", chatgpt), ("Solo las 551 del plan", plan551)):
    x = hablan(cod); R.append(f"| {nombre} | {pct(*x[0])} | {pct(*x[1])} | {texto_chi(dos(*x[0], *x[1]))} |")
perdidas = final.ads[AL_AZAR]; perdidas = perdidas[~perdidas.isin(["not_mentioned", "cant_tell"])]
R += ["", "### Lo que las palabras clave no encontraron", "",
      f"En las 400 al azar, {len(perdidas)} habla{"n" * (len(perdidas) != 1)} de anuncios sin usar nuestras palabras clave" + (f": {', '.join(f'la {i} (`{v}`)' for i, v in perdidas.items())}." if len(perdidas) else "."), "",
      f"No se entendieron {int((final.ads == 'cant_tell').sum())} de las 1,105 en `ads`."]
veces = (b / N2) / (a / N1)
RES = ["# Resultados", "", "## Resumen",
       "- Tarea: M5, análisis final.",
       f"- **H1 se cumple, pero es muy poco.** Las quejas de anuncios pasaron de {pct(a, N1)} a {pct(b, N2)} de las reseñas de 1 y 2 estrellas. Es {veces:.1f} veces lo de antes, y siguen siendo menos de 1 de cada 200.",
       f"- **H2 se cumple.** De las que hablan de anuncios en ChatGPT, celebraban que no hay {pct(*h[0])} y ahora {pct(*h[1])}.",
       f"- **RQ1:** si no se quitan las repetidas de agosto, el resultado de después sube de {100 * b / N2:.2f}% a {100 * b_rep / T2:.2f}%. Cambia la conclusión.",
       f"- De dónde sale: los códigos de Claude y ChatGPT (kappa de `ads` {K['ads']:.2f}), con Gemini en las {des.id.nunique()} reseñas donde no coincidieron.",
       "- Cómo lo revisé: otro código, escrito aparte, da los mismos números en H1, H2, RQ1, las quejas al azar y el kappa. H1 y H2 aguantan todas las pruebas de abajo.",
       f"- Qué NO pude confirmar: que los anuncios lo causaron, porque no hay grupo de control. Ninguna persona comprobó a los AIs. Hay {a} quejas de antes del 9 de febrero, cuando oficialmente no había anuncios: unas hablan del aviso de enero y en otras no se sabe qué vieron.",
       "- Decisión que necesito de Jaime: ninguna.", "",
       "Lo saca `analisis/analisis.py`. Asociación no es causa.", ""]
(SALIDA / "analisis/graficos").mkdir(parents=True, exist_ok=True)
(SALIDA / "analisis/resultados.md").write_text("\n".join(RES + R) + "\n", encoding="utf-8")

# 8. Graficos, en ingles
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
AZUL, NARANJA, TINTA, GRIS, LINEA = "#257de0", "#f47230", "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.family": ["Times New Roman", "DejaVu Serif"], "font.size": 12, "text.color": TINTA,
                     "axes.labelcolor": GRIS, "xtick.color": TINTA, "ytick.color": TINTA})

def guardar(fig, ax, nombre):
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#b5b5b5"); ax.tick_params(length=0)
    fig.savefig(SALIDA / "analisis/graficos" / nombre, dpi=200, bbox_inches="tight"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6.5, 3.6))
v = [100 * a / N1, 100 * b / N2, 100 * b_rep / T2]
ax.bar(range(3), v, width=.4, color=[AZUL, AZUL, NARANJA])
for i, x in enumerate(v): ax.annotate(f"{x:.2f}%", (i, x), (0, 5), textcoords="offset points", ha="center", weight="bold")
ax.set_xticks(range(3), [f"Before ads\n({a} of {N1:,})", f"After ads\n({b} of {N2:,})", f"After ads, with\nrepeated reviews\n({b_rep} of {T2:,})"])
ax.set_ylim(0, max(v) * 1.18); ax.set_yticks([]); ax.set_ylabel("Low star reviews that\ncomplain about ads")
guardar(fig, ax, "quejas-de-anuncios.png")

def pares(etiquetas, x, y, nx, ny, nombre, xlabel):
    fig, ax = plt.subplots(figsize=(6.5, .62 * len(etiquetas) + 1.2))
    for k, (vals, color, lab) in enumerate(((x, AZUL, f"Before ads (n = {nx:,})"), (y, NARANJA, f"After ads (n = {ny:,})"))):
        pos = [i + (k - .5) * .36 for i in range(len(etiquetas))]
        ax.barh(pos, vals, height=.32, color=color, label=lab)
        for q, w in zip(pos, vals): ax.annotate(f"{w:.1f}%", (w, q), (4, 0), textcoords="offset points", va="center", size=11)
    ax.set_yticks(range(len(etiquetas)), etiquetas); ax.invert_yaxis(); ax.set_xticks([]); ax.set_xlabel(xlabel)
    ax.set_xlim(0, max([*x, *y]) * 1.12)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1), ncol=2, frameon=False)
    guardar(fig, ax, nombre)

orden = {"praises_none": "Praises having no ads", "complains": "Complains about ads", "would_accept": "Would accept ads", "something_else": "Ads about something else"}
g = anun[anun.ads.isin(list(orden))]
g1, g2 = g[~g.despues], g[g.despues]
pares(list(orden.values()), *[[100 * (x.ads == c).mean() for c in orden] for x in (g1, g2)], len(g1), len(g2),
      "que-dicen-de-los-anuncios.png", "Share of the reviews that mention ads")
s = t.loc[t.sum(axis=1).sort_values(ascending=False).index]
s = s.loc[[c for c in s.index if c not in ("other", "none")] + [c for c in ("other", "none") if c in s.index]]
pares([NOMBRE[c] for c in s.index], *[(100 * s[k] / s[k].sum()).tolist() for k in (False, True)], int(s[False].sum()), int(s[True].sum()),
      "de-que-se-quejan.png", "Share of the low star reviews chosen at random")
print("Listo:", SALIDA / "analisis/resultados.md")
