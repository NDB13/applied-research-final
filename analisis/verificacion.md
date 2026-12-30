## Resumen
- Tarea: M1, volver a correr el código y buscar errores.
- Qué encontré o hice: los números de `data/revision.md` dan igual, también los de la búsqueda ampliada. No hay errores que cambien el resultado principal.
- El número más importante: 0.26% antes y 0.55% después con las palabras del plan, y 0.32% y 0.64% con la búsqueda ampliada. Sale de `piloto.py` y `verificacion.py`.
- Cómo lo revisé: corrí `piloto.py` con la misma versión de la data (814 de Kaggle), comparé los 4 archivos que crea y repetí los conteos con código aparte.
- Qué NO pude confirmar: quién escribió las reseñas de agosto.
- Decisión que necesito de Jaime: cómo contar en RQ1 las 324 reseñas repetidas que mencionan anuncios, porque no están en las 1,105 que se leen. Propongo leer sus 10 frases y contarlas como un solo grupo.

# Qué coincidió

| Archivo | Resultado |
|---|---|
| `analisis/por-mes.csv` | Idéntico |
| `data/para-clasificar.csv` | Idéntico. Los id 1 a 951 no se movieron |
| `data/clave.csv` | Idéntico (comparado por programa) |
| `analisis/piloto-resultados.json` | Igual. Solo cambia el último decimal de 6 valores p |

- **Con las palabras del plan:** 72 de 27,251 (0.26%) antes y 62 de 11,172 (0.55%) después. χ²(1) = 19.3, phi = .02. Con las repetidas, 2.70%.
- **Con la búsqueda ampliada:** 88 (0.32%) antes y 72 (0.64%) después. χ²(1) = 19.8, phi = .02. Con las repetidas, 2.77%.
- **Días sin reseñas:** 157 de 722. **Promedio con todas las reseñas:** 4.48 antes y 4.47 después.

El dataset trae filas con el mismo id. El código guarda la primera, que siempre es la versión más nueva. Está bien.

# Las reseñas repetidas

Con las palabras del plan. "Antes" da 0.26% en las 4.

| Regla | Marcadas | En agosto | Después |
|---|---|---|---|
| **La actual (20 veces)** | 3,312 | 3,146 | 0.55% |
| 10 veces | 3,925 | 3,211 | 0.56% |
| 50 veces | 2,254 | 2,254 | **1.26%** |
| 20 veces, sin contar la puntuación | 3,744 | 3,146 | 0.56% |

1. **La regla de 20 funciona.** Bajarla a 10 casi no cambia nada. Subirla a 50 deja pasar 892 reseñas de la ola y por eso sube a 1.26%. El reporte tiene que decirlo.
2. **Las 166 de abril y junio de 2025 parecen gente real.** Las marcó por frases como "this app is very good", y 148 son de 5 estrellas. Es un error de la regla, pero no cambia el resultado.
3. **La puntuación cuenta.** Para el código, "good app." y "good app!" son frases distintas. Tampoco cambia el resultado.

# Lo que falta para RQ1

El plan de análisis compara H1 con y sin las repetidas, y H1 usa las quejas leídas a mano. Pero la lista para clasificar se armó sin las repetidas, así que nadie va a leer esas 324.

Las 324 dicen lo mismo: "there are too many ads to make it usable". Solo cambia cómo empieza la frase, y hay 10 versiones. Basta con leer las 10 y decidir si son `complains`.

- **Sin repetidas:** quejas leídas a mano, entre 11,172.
- **Con repetidas:** esas mismas quejas más las 324, entre 14,318.

En el reporte hay que decir que las 324 se clasificaron por frase y no una por una.

# Qué cambiaría

1. Agregar la regla de RQ1 a `plan-de-analisis.md`, antes de ver los resultados.
2. Dejar la regla de 20 y reportar también 10 y 50, como ya dice el plan.

Nota: al leer el repo, el AI vio en `clave.csv` la fecha y las estrellas de los id 1 a 4. No se le dijeron a Mark.
