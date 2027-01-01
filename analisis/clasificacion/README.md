# Clasificación

Las reglas están en [research/esquema.md](../../research/esquema.md).

| Reseñas (id) | Qué son |
|---|---|
| 1 a 551 | Mencionan anuncios |
| 552 a 951 | De 1 y 2 estrellas, al azar, sin mencionar anuncios |
| 952 a 1105 | Dicen "ad" o "no adds". Se agregaron después del plan |

| Archivo | Quién | Qué reseñas |
|---|---|---|
| `mark.csv` | Claude, menos la 1, que la leyó Mark | Todas |
| `nessim.csv` | ChatGPT | Todas |

En las del final hay gente que escribe "ad" en vez de "add" o "and". Esas van como `something_else`, o `not_mentioned` si no tienen nada que ver.
