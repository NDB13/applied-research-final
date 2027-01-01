# N3 — Clasificación de ChatGPT

## Resumen
- Tarea: N3, clasificación con ChatGPT de las reseñas 101 a 1105.
- Qué hice: 1.005 reseñas nuevas codificadas por su significado (sin clasificador de palabras clave); añadí `coder` y `quote` a las 100 de N2 sin cambiar sus cinco códigos ni notas originales.
- Dato importante: `nessim.csv` contiene 1.105 ID únicos y completos; las nuevas tienen 105 quejas de anuncios, 317 elogios de la ausencia de anuncios, 21 que aceptarían anuncios, 152 referencias a otros anuncios, 390 sin mención y 20 que no se pueden interpretar con fiabilidad. Estos conteos no son porcentajes de la población.
- Cómo lo revisé: comprobé ID 1–1105, texto original, valores permitidos, citas literales de 2–8 palabras, modelo y conservación de N2; validé la salida con la lógica equivalente al validador del repo. Revisé las nuevas reglas de `pays`, las promociones de Plus y los anuncios de otras apps.
- Qué NO pude confirmar: no tuve acceso al entorno de ejecución para correr el script Python oficial; el control equivalente no arrojó errores. No he medido kappa ni consultado `clave.csv` o la clasificación de Mark. N5 queda separado, sujeto a revisión.
- Decisión de Jaime: confirmar N5 antes de usar los datos como validación humana independiente; ejecutar el comando oficial antes del merge.

## Revisión de calidad
- **Ambigüedad:** se conservaron 20 casos `cant_tell` en las cinco variables. Las citas permiten revisar el texto y algunos casos tienen notas de interpretación.
- **Distinción de anuncios:** se revisaron los casos donde se menciona publicidad externa, promociones de Plus, usos para crear publicidad y anuncios hipotéticos; también las quejas de precio o límites frente a las de anuncios.
- **Integridad:** no se consultaron fechas ni estrellas ni las respuestas del otro AI; las etiquetas nuevas no se ajustaron para coincidir con otra clasificación. Las etiquetas de N2 son las originales, aunque las citas se añadieron en esta etapa. Los conteos se verificaron contra el CSV.
- Clasificación y verificación por ChatGPT (OpenAI, GPT-6.2); se guardaron bloques de clasificación y se validaron los registros. Kappa, resolución de desacuerdos y análisis estadístico pertenecen a las tareas posteriores.

Comando pendiente de ejecutar desde la raíz del repo:

```bash
python analisis/revisar_clasificacion.py analisis/clasificacion/nessim.csv 1-1105
```
