# Cómo clasificar cada reseña

Es el instrumento del estudio. Se clasifica en inglés porque así va en el reporte.

## Quién clasifica

1. **Claude** (con Mark) y **ChatGPT** (con Nessim) clasifican las 1,105, cada uno sin ver lo del otro.
2. Donde no coincidan, decide un **tercer AI**.

## Clasificación con AI

En el reporte se dice que lo hicieron 2 AIs, cuáles, cuánto coincidieron entre ellos y que ninguna persona los comprobó.

1. Lee cada reseña y decide por lo que significa. **No uses un script con palabras clave**, que es justo el error que queremos corregir.
2. Ve en bloques de 25 y guarda después de cada bloque.
3. Usa las mismas columnas, `coder` con el modelo exacto y `quote`: de 2 a 8 palabras copiadas exactamente de la reseña, las que más pesaron en `ads` o en `complaint`.
4. No abras `data/clave.csv` ni los archivos de `clasificacion/` de otras personas.
5. No cambies códigos para que coincidan. Las diferencias son un resultado.
6. Corre `python analisis/revisar_clasificacion.py analisis/clasificacion/mark.csv 1-1105` (o `nessim.csv`). Corrige hasta que diga BIEN.
7. Anota el modelo exacto en `USO-DE-AI.md`.

## Valores

| Columna | Valores |
|---|---|
| `ads` | `complains` · `praises_none` · `would_accept` · `something_else` · `not_mentioned` |
| `pays` | `yes` · `no` · `not_said` |
| `complaint` | `ads` · `price_limits` · `wrong_answers` · `app_broken` · `images` · `privacy_trust` · `other` · `none` |
| `emotion` | `angry` · `disappointed` · `cheated` · `worried` · `happy` · `none` |
| `action` | `leaves` · `changes_app` · `asks_change` · `none` |

Si no se entiende la reseña, pon `cant_tell` en todas.

## Casos que confunden

Los ejemplos son inventados.

| La reseña dice algo como... | `ads` | Por qué |
|---|---|---|
| "Pago todos los meses y ahora me salen anuncios" | `complains`, y `pays` = `yes` | Es el caso que más nos interesa |
| "Buenísima, sin anuncios" | `praises_none` | Celebra que no hay |
| "Déjenme ver un anuncio para tener más fotos" | `would_accept` | Los aceptaría a cambio de algo |
| "Me hizo un anuncio horrible para mi negocio" | `something_else` | Usó ChatGPT para hacer un anuncio |
| "Vi la propaganda en YouTube y es mentira" | `something_else` | El anuncio es de ChatGPT, no está dentro de ChatGPT |
| "Si algún día ponen anuncios, me voy" | `complains` | Le molesta la idea. Anótalo en `notes` |
| "Tiene pocos anuncios, me gusta" | `something_else` | Ni se queja ni dice que no hay. Anótalo en `notes` |

## Reglas aclaradas después de las primeras 100

1. **`pays` = `no`** solo si dice que no paga, que usa la versión gratis o que no quiere pagar. Que mencione límites o la pantalla de pago no alcanza: eso es `not_said`.
2. **Anuncios de otras apps:** `something_else`, aunque ChatGPT salga ganando en la comparación.
3. **Promociones de Plus dentro de ChatGPT:** `something_else`. No son los anuncios que empezaron en febrero.

## Las 3 quejas que se confunden

El profesor pidió separarlas bien.

| Lo que molesta | `ads` | `complaint` | Ejemplo inventado |
|---|---|---|---|
| Los anuncios | `complains` | `ads` | "Está llena de anuncios" |
| El plan no vale lo que cuesta | `not_mentioned` | `price_limits` | "Pago y me siguen poniendo límites" |
| Las 2 cosas juntas | `complains` | La que ocupe más. Si están iguales, la primera que aparece | "Pago y aun así salen anuncios" |
| ChatGPT en general | `not_mentioned` | La que corresponda | "Me responde cualquier cosa" |

`ads` se llena siempre que hable de anuncios, aunque la queja principal sea otra.

## Si no coinciden

1. El kappa se mide con las respuestas originales. Ese es el que va en el reporte.
2. Un tercer AI clasifica solo esas reseñas con estas reglas, en un chat nuevo y sin ver lo que pusieron los otros 2, la fecha ni las estrellas. Lo mejor es uno de otra empresa, como Gemini. Si no hay, Claude con otro modelo.
3. Gana lo que digan 2 de 3. Si los 3 ponen algo distinto, va `cant_tell`.
4. Se anota cuántas diferencias hubo en cada columna.

## La versión en inglés, como va en el plan

| Code | Options | How to decide |
|---|---|---|
| 1. What it says about ads | A. Complains about ads in ChatGPT | The person saw ads in ChatGPT, or knows about them, and doesn't like it. Example: the app was better before it had ads. |
|  | B. Praises that there are no ads | Not having ads is a reason why they like it. Example: great app and no ads. |
|  | C. Would accept ads for something | They would watch ads to get more free use. Example: let me watch an ad to make another picture. |
|  | D. Ads about something else | They used ChatGPT to make an ad, saw an ad for ChatGPT in another app, or say "false advertising". |
|  | E. Doesn't mention ads | Use it for the 400 random reviews when it applies. |
| 2. Does the person pay? | Yes / No / Doesn't say | Only yes or no if the review says it. Don't guess. |
| 3. Main complaint | Ads / Price or limits / Wrong answers / App doesn't work / Images / Privacy or trust / Other / None | Choose only 1, the one that takes up most of the review. If 2 are equal, choose the first one mentioned. |
| 4. Emotion | Angry / Disappointed / Feels cheated / Worried / Happy / None | Use the words, capital letters and emojis. If it could be sarcasm, mark it in the notes. |
| 5. What they'll do | Leaves or uninstalls / Changes to another AI / Asks for a change / Nothing | Only if the review says it. |
