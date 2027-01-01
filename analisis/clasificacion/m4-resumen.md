# M4: clasificación con Claude

## Resumen
- Tarea: M4, clasificar con Claude de la 101 a la 1105 con las reglas nuevas de `research/esquema.md`.
- Qué hice: agregué 1,005 reseñas a `mark.csv`, que ahora tiene las 1,105. Las leyó Claude Opus 5.6 (`claude-opus-5-6`), no una persona.
- El dato más importante: de la 101 a la 1105 hay 106 quejas de anuncios, 318 que celebran que no hay, 20 que los aceptarían, 128 que hablan de otros anuncios, 415 que no los mencionan y 18 que no se entienden. Sale de `mark.csv` y no es un porcentaje de todas las reseñas.
- Cómo lo revisé: el revisor del repo dice `BIEN: 1105 resenas`. Comprobé que los códigos de la 1 a la 100 son los mismos de M2.
- Qué NO pude confirmar: ninguna persona revisó estos códigos. De la 101 a la 325, de la 552 a la 601 y de la 952 a la 1028 se leyeron antes de las 3 reglas nuevas. Al salir las reglas cambié 6 por ser promociones (194, 198, 202, 214, 272 y 292).
- Decisión que necesito de Jaime: ninguna.

## Notas
- No abrí `nessim.csv` ni `data/clave.csv` mientras clasificaba.
- En los últimos bloques guardé 2 o 3 grupos de 25 a la vez, en vez de uno por uno.
- Un script propuso la cita de las que ya estaban clasificadas. No decidió ningún código.
- Las promociones de Plus cuentan como `something_else`. Si eso era lo que molestaba, `complaint` va como `other`, porque `ads` es solo para anuncios.
- La 587 es la única de las 400 al azar que habla de anuncios: pide verlos a cambio de más uso.
