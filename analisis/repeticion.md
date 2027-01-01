## Resumen
- Tarea: H5 de Henry, repetición independiente del análisis de M5, PR 11, versión 442bbbd.
- Qué hice: reconstruí la votación, los denominadores y las pruebas estadísticas. Coinciden los resultados publicados a la precisión de M5.
- Dato clave: en reseñas bajas, las quejas pasaron de 32/27.251 a 52/11.172. Son 0,35 puntos porcentuales más. Con las repetidas, la tasa posterior sube de 0,47 % a 2,63 %.
- Cómo lo revisé: partí de los votos originales y de Kaggle v814. Guardé los cálculos antes del cotejo. Las 5.525 etiquetas y los 407 desacuerdos coinciden. La segunda ejecución devolvió los mismos agregados.
- Qué NO pude confirmar: exposición a anuncios, causa del cambio o si las etiquetas reflejan lo que quisieron decir los autores. Ya conocía las cifras de M5 por H7. No consulté el código de análisis final de Mark.
- Decisión de Jaime: ninguna. Mantener las dos estimaciones y explicar la sensibilidad al filtro.

# ¿Cuánto cambia la conclusión?

La tasa de quejas se multiplicó por 4,0 tras el inicio de la prueba, pero quedó por debajo de 1 de cada 200 reseñas bajas. El tamaño de la asociación es pequeño (φ = 0,034). La caída en los elogios a la ausencia de anuncios fue más marcada. Usa otra población: reseñas que hablan de anuncios en ChatGPT con cualquier calificación.

En las tablas conservo el formato de M5 para facilitar el cotejo. La coma separa miles y el punto indica decimales. Cada par presenta primero el periodo anterior y después el posterior. Las diferencias están en puntos porcentuales.

## Resultados principales

H1 mide quejas entre reseñas de 1 y 2 estrellas. RQ1 incluye las repetidas. H2 mide elogios entre las menciones pertinentes.

| Medida | M5 | H5 | ¿Coincide? |
|---|---|---|---|
| H1 | 32 de 27,251 (0.12%) / 52 de 11,172 (0.47%) | 32 de 27,251 (0.12%) / 52 de 11,172 (0.47%) | Sí |
| H1 · prueba | χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034 | χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034 | Sí |
| H1 · diferencia e IC 95% | +0.35 puntos (intervalo de 95%: +0.22 a +0.48) | +0.35 puntos (intervalo de 95%: +0.22 a +0.48) | Sí |
| RQ1 | 32 de 27,259 (0.12%) / 376 de 14,318 (2.63%) | 32 de 27,259 (0.12%) / 376 de 14,318 (2.63%) | Sí |
| RQ1 · prueba | χ²(1, N = 41,577) = 608.0, p < .001, phi = 0.121 | χ²(1, N = 41,577) = 608.0, p < .001, phi = 0.121 | Sí |
| RQ1 · diferencia e IC 95% | +2.51 puntos (intervalo de 95%: +2.24 a +2.77) | +2.51 puntos (intervalo de 95%: +2.24 a +2.77) | Sí |
| H2 | 299 de 368 (81.25%) / 75 de 158 (47.47%) | 299 de 368 (81.25%) / 75 de 158 (47.47%) | Sí |
| H2 · prueba | χ²(1, N = 526) = 61.4, p < .001, phi = 0.342 | χ²(1, N = 526) = 61.4, p < .001, phi = 0.342 | Sí |
| H2 · diferencia e IC 95% | -33.78 puntos (intervalo de 95%: -42.53 a -25.03) | -33.78 puntos (intervalo de 95%: -42.53 a -25.03) | Sí |

## Acuerdo y desempate

Por fila: acuerdo observado, kappa, diferencias y casos sin mayoría.

| Medida | M5 | H5 | ¿Coincide? |
|---|---|---|---|
| action | 97.0% / 0.90 / 33 / 1 | 97.0% / 0.90 / 33 / 1 | Sí |
| ads | 95.8% / 0.94 / 46 / 2 | 95.8% / 0.94 / 46 / 2 | Sí |
| complaint | 91.7% / 0.89 / 92 / 17 | 91.7% / 0.89 / 92 / 17 | Sí |
| emotion | 81.4% / 0.73 / 206 / 25 | 81.4% / 0.73 / 206 / 25 | Sí |
| pays | 97.3% / 0.82 / 30 / 0 | 97.3% / 0.82 / 30 / 0 | Sí |
| Reseñas y diferencias | 331 / 407 | 331 / 407 | Sí |
| Gemini coincide con Claude / ChatGPT | 216 / 146 | 216 / 146 | Sí |
| Sin mayoría (por resta) | 45 | 45 | Sí |
| Frases de agosto / quejas repetidas | 10 / 324 | 10 / 324 | Sí |
| Código ads indeterminado sobre el total | 21 de 1,105 | 21 de 1,105 | Sí |

## Qué dicen las reseñas que contienen palabras clave

| Medida | M5 | H5 | ¿Coincide? |
|---|---|---|---|
| cant_tell | 4 de 491 (0.81%) / 6 de 214 (2.80%) | 4 de 491 (0.81%) / 6 de 214 (2.80%) | Sí |
| complains | 54 de 491 (11.00%) / 76 de 214 (35.51%) | 54 de 491 (11.00%) / 76 de 214 (35.51%) | Sí |
| not_mentioned | 19 de 491 (3.87%) / 8 de 214 (3.74%) | 19 de 491 (3.87%) / 8 de 214 (3.74%) | Sí |
| praises_none | 299 de 491 (60.90%) / 75 de 214 (35.05%) | 299 de 491 (60.90%) / 75 de 214 (35.05%) | Sí |
| something_else | 100 de 491 (20.37%) / 42 de 214 (19.63%) | 100 de 491 (20.37%) / 42 de 214 (19.63%) | Sí |
| would_accept | 15 de 491 (3.05%) / 7 de 214 (3.27%) | 15 de 491 (3.05%) / 7 de 214 (3.27%) | Sí |

## ¿Dice que paga? Todas las quejas de anuncios, con cualquier calificación

| Medida | M5 | H5 | ¿Coincide? |
|---|---|---|---|
| Sí | 2 / 11 | 2 / 11 | Sí |
| No | 2 / 3 | 2 / 3 | Sí |
| No lo dice | 50 / 62 | 50 / 62 | Sí |
| Dicen que pagan en total | 13 | 13 | Sí |

## Queja principal en la muestra al azar

| Medida | M5 | H5 | ¿Coincide? |
|---|---|---|---|
| Price or limits | 20 de 197 (10.15%) / 26 de 189 (13.76%) | 20 de 197 (10.15%) / 26 de 189 (13.76%) | Sí |
| Wrong answers | 28 de 197 (14.21%) / 45 de 189 (23.81%) | 28 de 197 (14.21%) / 45 de 189 (23.81%) | Sí |
| App doesn't work | 58 de 197 (29.44%) / 45 de 189 (23.81%) | 58 de 197 (29.44%) / 45 de 189 (23.81%) | Sí |
| Images | 33 de 197 (16.75%) / 14 de 189 (7.41%) | 33 de 197 (16.75%) / 14 de 189 (7.41%) | Sí |
| Privacy or trust | 4 de 197 (2.03%) / 12 de 189 (6.35%) | 4 de 197 (2.03%) / 12 de 189 (6.35%) | Sí |
| Other | 35 de 197 (17.77%) / 31 de 189 (16.40%) | 35 de 197 (17.77%) / 31 de 189 (16.40%) | Sí |
| None | 19 de 197 (9.64%) / 16 de 189 (8.47%) | 19 de 197 (9.64%) / 16 de 189 (8.47%) | Sí |
| Indeterminadas excluidas | 14 | 14 | Sí |
| Prueba global | χ²(6, N = 386) = 18.4, p = .005, V de Cramer = 0.218 | χ²(6, N = 386) = 18.4, p = .005, V de Cramer = 0.218 | Sí |

La frecuencia esperada mínima fue 7.83. No fue necesario agrupar categorías. Solo 13 reseñas indicaron que quien escribió pagaba. El dato es exploratorio y no identifica sus planes.

## Sensibilidad de H1

| Medida | M5 | H5 | ¿Coincide? |
|---|---|---|---|
| Resultado principal | 32 de 27,251 (0.12%) / 52 de 11,172 (0.47%) | 32 de 27,251 (0.12%) / 52 de 11,172 (0.47%) | Sí |
| Prueba | χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034 | χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034 | Sí |
| Sin 28 de febrero a 18 de marzo | 32 de 27,251 (0.12%) / 52 de 10,861 (0.48%) | 32 de 27,251 (0.12%) / 52 de 10,861 (0.48%) | Sí |
| Prueba | χ²(1, N = 38,112) = 46.1, p < .001, phi = 0.035 | χ²(1, N = 38,112) = 46.1, p < .001, phi = 0.035 | Sí |
| "Antes" hasta el 15 de enero | 27 de 26,309 (0.10%) / 52 de 11,172 (0.47%) | 27 de 26,309 (0.10%) / 52 de 11,172 (0.47%) | Sí |
| Prueba | χ²(1, N = 37,481) = 49.1, p < .001, phi = 0.036 | χ²(1, N = 37,481) = 49.1, p < .001, phi = 0.036 | Sí |
| Solo las 551 del plan | 29 de 27,251 (0.11%) / 47 de 11,172 (0.42%) | 29 de 27,251 (0.11%) / 47 de 11,172 (0.42%) | Sí |
| Prueba | χ²(1, N = 38,423) = 39.6, p < .001, phi = 0.032 | χ²(1, N = 38,423) = 39.6, p < .001, phi = 0.032 | Sí |
| Frase repetida 10 veces | 32 de 27,237 (0.12%) / 52 de 11,105 (0.47%) | 32 de 27,237 (0.12%) / 52 de 11,105 (0.47%) | Sí |
| Prueba | χ²(1, N = 38,342) = 44.4, p < .001, phi = 0.034 | χ²(1, N = 38,342) = 44.4, p < .001, phi = 0.034 | Sí |
| Frase repetida 50 veces | 32 de 27,259 (0.12%) / 142 de 12,064 (1.18%) | 32 de 27,259 (0.12%) / 142 de 12,064 (1.18%) | Sí |
| Prueba | χ²(1, N = 39,323) = 213.2, p < .001, phi = 0.074 | χ²(1, N = 39,323) = 213.2, p < .001, phi = 0.074 | Sí |
| Solo los códigos de Claude | 31 de 27,251 (0.11%) / 49 de 11,172 (0.44%) | 31 de 27,251 (0.11%) / 49 de 11,172 (0.44%) | Sí |
| Prueba | χ²(1, N = 38,423) = 40.2, p < .001, phi = 0.032 | χ²(1, N = 38,423) = 40.2, p < .001, phi = 0.032 | Sí |
| Solo los códigos de ChatGPT | 29 de 27,251 (0.11%) / 52 de 11,172 (0.47%) | 29 de 27,251 (0.11%) / 52 de 11,172 (0.47%) | Sí |
| Prueba | χ²(1, N = 38,423) = 48.6, p < .001, phi = 0.036 | χ²(1, N = 38,423) = 48.6, p < .001, phi = 0.036 | Sí |

## Sensibilidad de H2

| Medida | M5 | H5 | ¿Coincide? |
|---|---|---|---|
| Resultado principal | 299 de 368 (81.25%) / 75 de 158 (47.47%) | 299 de 368 (81.25%) / 75 de 158 (47.47%) | Sí |
| Prueba | χ²(1, N = 526) = 61.4, p < .001, phi = 0.342 | χ²(1, N = 526) = 61.4, p < .001, phi = 0.342 | Sí |
| Solo los códigos de Claude | 300 de 369 (81.30%) / 75 de 154 (48.70%) | 300 de 369 (81.30%) / 75 de 154 (48.70%) | Sí |
| Prueba | χ²(1, N = 523) = 56.9, p < .001, phi = 0.330 | χ²(1, N = 523) = 56.9, p < .001, phi = 0.330 | Sí |
| Solo los códigos de ChatGPT | 297 de 364 (81.59%) / 75 de 156 (48.08%) | 297 de 364 (81.59%) / 75 de 156 (48.08%) | Sí |
| Prueba | χ²(1, N = 520) = 60.2, p < .001, phi = 0.340 | χ²(1, N = 520) = 60.2, p < .001, phi = 0.340 | Sí |
| Solo las 551 del plan | 231 de 290 (79.66%) / 58 de 136 (42.65%) | 231 de 290 (79.66%) / 58 de 136 (42.65%) | Sí |
| Prueba | χ²(1, N = 426) = 58.1, p < .001, phi = 0.369 | χ²(1, N = 426) = 58.1, p < .001, phi = 0.369 | Sí |
| Mención fuera de las palabras clave | 1 de 400, ID 587, would_accept | 1 de 400, ID 587, would_accept | Sí |

## Interpretación y límites

Al subir el umbral de 20 a 50 reseñas por frase, quedan 90 quejas adicionales entre 892 reseñas bajas adicionales. Por eso la tasa posterior cambia de 0,47 % a 1,18 %. El sentido del cambio se mantiene. Su magnitud depende del filtro. Las frases repetidas también ponen en duda la independencia de las observaciones, por lo que la prueba con repetidas es descriptiva.

No hay un grupo de control. Quienes publican en Google Play no representan a todos los usuarios. Reproducir los votos comprueba la aplicación de las reglas, pero los modelos podrían compartir sesgos. El caso que escapó a las palabras clave expresa aceptación y no añade una queja a H1.

## Cómo repetirlo

Desde la raíz del repositorio con los archivos de M5 y Python 3.9 o superior, sin instalar paquetes:

```sh
python3 analisis/repeticion.py data/raw/chatgpt_reviews.csv
python3 analisis/repeticion.py data/raw/chatgpt_reviews.csv --comparar
```

También se admite el ZIP original de Ashish Kumar, ChatGPT reviews, Kaggle v814. Véase `data/README.md` para la fuente y licencia. No se distribuyen nombres, reseñas ni datos individuales.

La primera ejecución utiliza solo los CSV de Mark, Nessim, el tercer modelo y las frases de agosto, la clave y el original. Se eliminan identificadores duplicados y se conservan textos de al menos 5 palabras desde enero de 2025 hasta el 23 de diciembre de 2026. El corte es el 9 de febrero de 2026. Cada frase cuenta una vez por reseña y mes. La fecha, las estrellas y el texto permiten localizar las reseñas clasificadas en la base original. Se codifican las frases de agosto por separado.

El JSON muestra para cada contraste los casos, el total y el porcentaje de cada periodo, seguidos por N, χ² de Pearson sin corrección, p, φ, diferencia e intervalo de Wald del 95 %. En H1, inf incluye las repetidas. El acuerdo sigue el orden de la tabla. La opción --comparar coteja después las celdas de final.csv y los registros de desacuerdos.csv. Las tablas anteriores contrastan esos cálculos con analisis/resultados.md del PR 11. No se usó el código de M5.
