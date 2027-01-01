# Resultados

## Resumen
- Tarea: M5, análisis final.
- **H1 se cumple, pero es muy poco.** Las quejas de anuncios pasaron de 32 de 27,251 (0.12%) a 52 de 11,172 (0.47%) de las reseñas de 1 y 2 estrellas. Es 4.0 veces lo de antes, y siguen siendo menos de 1 de cada 200.
- **H2 se cumple.** De las que hablan de anuncios en ChatGPT, celebraban que no hay 299 de 368 (81.25%) y ahora 75 de 158 (47.47%).
- **RQ1:** si no se quitan las repetidas de agosto, el resultado de después sube de 0.47% a 2.63%. Cambia la conclusión.
- De dónde sale: los códigos de Claude y ChatGPT (kappa de `ads` 0.94), con Gemini en las 331 reseñas donde no coincidieron.
- Cómo lo revisé: otro código, escrito aparte, da los mismos números en H1, H2, RQ1, las quejas al azar y el kappa. H1 y H2 aguantan todas las pruebas de abajo.
- Qué NO pude confirmar: que los anuncios lo causaron, porque no hay grupo de control. Ninguna persona comprobó a los AIs. Hay 32 quejas de antes del 9 de febrero, cuando oficialmente no había anuncios: unas hablan del aviso de enero y en otras no se sabe qué vieron.
- Decisión que necesito de Jaime: ninguna.

Lo saca `analisis/analisis.py`. Asociación no es causa.

## H1: quejas de anuncios entre las reseñas de 1 y 2 estrellas

| | Antes | Después |
|---|---|---|
| **Sin repetidas** | 32 de 27,251 (0.12%) | 52 de 11,172 (0.47%) |
| Con repetidas (RQ1) | 32 de 27,259 (0.12%) | 376 de 14,318 (2.63%) |

- Sin repetidas: χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034. Diferencia: +0.35 puntos (intervalo de 95%: +0.22 a +0.48).
- Con repetidas: χ²(1, N = 41,577) = 608.0, p < .001, phi = 0.121. Diferencia: +2.51 puntos (intervalo de 95%: +2.24 a +2.77).
- Las repetidas suman 324 quejas, todas de agosto de 2026. Se clasificaron por frase: son 10 frases, y Claude y Gemini dijeron que las 10 son quejas.

## H2: de las que hablan de anuncios en ChatGPT, cuántas celebran que no hay

| Antes | Después |
|---|---|
| 299 de 368 (81.25%) | 75 de 158 (47.47%) |

- χ²(1, N = 526) = 61.4, p < .001, phi = 0.342. Diferencia: -33.78 puntos (intervalo de 95%: -42.53 a -25.03).

## Qué dice la gente cuando menciona anuncios

| Código | Antes | Después |
|---|---|---|
| praises_none | 299 de 491 (60.90%) | 75 de 214 (35.05%) |
| complains | 54 de 491 (11.00%) | 76 de 214 (35.51%) |
| would_accept | 15 de 491 (3.05%) | 7 de 214 (3.27%) |
| something_else | 100 de 491 (20.37%) | 42 de 214 (19.63%) |
| not_mentioned | 19 de 491 (3.87%) | 8 de 214 (3.74%) |
| cant_tell | 4 de 491 (0.81%) | 6 de 214 (2.80%) |

Son las 705 que encontraron las palabras clave, con cualquier número de estrellas. El gráfico solo usa las que sí hablan de anuncios, sin `not_mentioned` ni `cant_tell`.

## Los que pagan (exploratoria)

Todas las quejas de anuncios, con cualquier número de estrellas.

| ¿Paga? | Antes | Después |
|---|---|---|
| Sí | 2 | 11 |
| No | 2 | 3 |
| No lo dice | 50 | 62 |

Dicen que pagan 13. Son menos de 20, así que solo se describe.

## Acuerdo entre los 2 AIs

| Código | Coinciden | Kappa | Diferencias | Los 3 distintos |
|---|---|---|---|---|
| ads | 95.8% | 0.94 | 46 | 2 |
| pays | 97.3% | 0.82 | 30 | 0 |
| complaint | 91.7% | 0.89 | 92 | 17 |
| emotion | 81.4% | 0.73 | 206 | 25 |
| action | 97.0% | 0.90 | 33 | 1 |

Son 407 diferencias en 331 reseñas. Gemini le dio la razón a Claude en 216 y a ChatGPT en 146. En las demás los 3 dijeron algo distinto y quedó `cant_tell`. Están en `desacuerdos.csv`.

El kappa dice cuánto coinciden 2 AIs. No dice si tienen razón: ninguna persona los comprobó.

## De qué se quejan (reseñas bajas al azar)

386 reseñas: 197 antes y 189 después. Se quitaron 14 con `cant_tell`.

| Queja | Antes | Después |
|---|---|---|
| Price or limits | 20 de 197 (10.15%) | 26 de 189 (13.76%) |
| Wrong answers | 28 de 197 (14.21%) | 45 de 189 (23.81%) |
| App doesn't work | 58 de 197 (29.44%) | 45 de 189 (23.81%) |
| Images | 33 de 197 (16.75%) | 14 de 189 (7.41%) |
| Privacy or trust | 4 de 197 (2.03%) | 12 de 189 (6.35%) |
| Other | 35 de 197 (17.77%) | 31 de 189 (16.40%) |
| None | 19 de 197 (9.64%) | 16 de 189 (8.47%) |

- χ²(6, N = 386) = 18.4, p = .005, V de Cramer = 0.218
- Se unieron con Other para la prueba: ninguna.

## Revisar que aguante

### H1

| Prueba | Antes | Después | Chi-square |
|---|---|---|---|
| Resultado principal | 32 de 27,251 (0.12%) | 52 de 11,172 (0.47%) | χ²(1, N = 38,423) = 44.0, p < .001, phi = 0.034 |
| Sin 28 de febrero a 18 de marzo | 32 de 27,251 (0.12%) | 52 de 10,861 (0.48%) | χ²(1, N = 38,112) = 46.1, p < .001, phi = 0.035 |
| "Antes" hasta el 15 de enero | 27 de 26,309 (0.10%) | 52 de 11,172 (0.47%) | χ²(1, N = 37,481) = 49.1, p < .001, phi = 0.036 |
| Solo las 551 del plan | 29 de 27,251 (0.11%) | 47 de 11,172 (0.42%) | χ²(1, N = 38,423) = 39.6, p < .001, phi = 0.032 |
| Frase repetida 10 veces | 32 de 27,237 (0.12%) | 52 de 11,105 (0.47%) | χ²(1, N = 38,342) = 44.4, p < .001, phi = 0.034 |
| Frase repetida 50 veces | 32 de 27,259 (0.12%) | 142 de 12,064 (1.18%) | χ²(1, N = 39,323) = 213.2, p < .001, phi = 0.074 |
| Solo los códigos de Claude | 31 de 27,251 (0.11%) | 49 de 11,172 (0.44%) | χ²(1, N = 38,423) = 40.2, p < .001, phi = 0.032 |
| Solo los códigos de ChatGPT | 29 de 27,251 (0.11%) | 52 de 11,172 (0.47%) | χ²(1, N = 38,423) = 48.6, p < .001, phi = 0.036 |

### H2

| Prueba | Antes | Después | Chi-square |
|---|---|---|---|
| Resultado principal | 299 de 368 (81.25%) | 75 de 158 (47.47%) | χ²(1, N = 526) = 61.4, p < .001, phi = 0.342 |
| Solo los códigos de Claude | 300 de 369 (81.30%) | 75 de 154 (48.70%) | χ²(1, N = 523) = 56.9, p < .001, phi = 0.330 |
| Solo los códigos de ChatGPT | 297 de 364 (81.59%) | 75 de 156 (48.08%) | χ²(1, N = 520) = 60.2, p < .001, phi = 0.340 |
| Solo las 551 del plan | 231 de 290 (79.66%) | 58 de 136 (42.65%) | χ²(1, N = 426) = 58.1, p < .001, phi = 0.369 |

### Lo que las palabras clave no encontraron

En las 400 al azar, 1 habla de anuncios sin usar nuestras palabras clave: la 587 (`would_accept`).

No se entendieron 21 de las 1,105 en `ads`.
