# Clasificación

Las reglas están en [research/esquema.md](../../research/esquema.md).

| Reseñas (id) | Qué son | A mano | Con AI |
|---|---|---|---|
| 1 a 100 | Mencionan anuncios | Mark y Nessim, cada uno por su lado | Sí |
| 101 a 325 | Mencionan anuncios | Mark | Sí |
| 326 a 551 | Mencionan anuncios | Nessim | Sí |
| 552 a 601 | Bajas al azar | Mark | Sí |
| 602 a 651 | Bajas al azar | Nessim | Sí |
| 652 a 951 | Bajas al azar | No | Sí |
| 952 a 1028 | Dicen "ad" o "no adds" | Mark | Sí |
| 1029 a 1105 | Dicen "ad" o "no adds" | Nessim | Sí |

En total son 1,105: 805 leídas a mano y 300 que solo lee el AI. Las últimas 154 se agregaron después del plan. Muchas no hablan de anuncios, porque hay gente que escribe "ad" en vez de "add" o "and". Esas van como `something_else`, o `not_mentioned` si no tienen nada que ver.

Archivos: `mark.csv`, `nessim.csv`, `ai_1.csv` y `ai_2.csv`. Si hay lectura a mano, manda la lectura a mano.
