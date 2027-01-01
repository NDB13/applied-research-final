# Tareas

Cada tarea dice qué se entrega y cómo saber que está terminada.

Al terminar: `- [x] tarea (Nombre: 1 línea de qué quedó y dónde)`

## Reunión

**Motzae Shabbat, alrededor de las 9 PM, en el library.** Para entonces cada uno tiene todo lo suyo subido. La reunión es para revisar, no para terminar tareas.

1. Mark cuenta los resultados en 5 minutos.
2. Revisamos el reporte y los slides juntos.
3. Decidimos quién presenta qué.
4. Practicamos con las preguntas de H8. Cada uno contesta también sobre lo que hicieron los demás.

**Orden para que nadie espere a nadie:**

| Primero, todo a la vez | Después | Al final |
|---|---|---|
| M4, N3 | M5, M6 | N4 completo |
| H4, H1, H2, H3 | | H5, H6, H8 |
| N4 y H7: las partes que no necesitan resultados | | H7 completo |

Si lo que necesitas está en un pull request abierto, usa esa rama. No esperes el merge.

## Todos

- [ ] **T0. Entender el proyecto.** Tu AI te explica [PROYECTO.md](PROYECTO.md). Si algo no te cuadra, se lo dices a Jaime por WhatsApp. No hace falta subir nada.

## Mark: data y análisis

- [x] **M1. Volver a correr el código.** (Mark: los números dan igual, también con la búsqueda ampliada. Está en `analisis/verificacion.md`) Sigue `data/README.md`, corre `analisis/piloto.py` y confirma que te da los mismos números de `data/revision.md`. Busca errores en el código, sobre todo en cómo se detectan las reseñas repetidas.
  - Mark ya lo corrió y los números le dieron igual. Falta subir el archivo.
  - Entrega: `analisis/verificacion.md`, con qué coincidió, qué no y qué cambiarías.
- [x] **M2. Clasificar las primeras 100 reseñas** (Mark: leyó a mano la 1 y Claude clasificó las otras 99. Está en `analisis/clasificacion/mark.csv`, y la columna `coder` dice quién hizo cada una) (id 1 a 100) con [research/esquema.md](research/esquema.md), sin hablar con Nessim ni ver su archivo.
  - Entrega: `analisis/clasificacion/mark.csv`
- [x] **M3. Medir cuánto coinciden Mark y Nessim** (Mark: 4 códigos pasan de .70 y `pays` da .66. Está en `analisis/kappa.md`, con 4 decisiones para Jaime) en esas 100, con Cohen's kappa para cada código. Si alguno da menos de .70, digan qué definición hay que arreglar. _Necesita M2 y N2._
  - Entrega: `analisis/kappa.md` y el código.
- [x] **M4. Clasificar con Claude** (Mark: las 1,105 están en `analisis/clasificacion/mark.csv` y el resumen en `m4-resumen.md`) de la 101 a la 1105, con las reglas nuevas de [research/esquema.md](research/esquema.md). No mires `nessim.csv`.
  - Entrega: se agregan a `analisis/clasificacion/mark.csv`, con el modelo en la columna `coder`
- [x] **M5. Análisis final** (Mark: H1 y H2 se cumplen y las repetidas cambian la conclusión. Está en `analisis/resultados.md`) según [analisis/plan-de-analisis.md](analisis/plan-de-analisis.md). Incluye el kappa entre los 2 AIs, el desempate con un tercer AI y las 324 repetidas de RQ1. _Necesita M4 y N3._
  - Entrega: código, `analisis/desacuerdos.csv` (lo que decidió el tercer AI), `analisis/resultados.md` y los gráficos en `analisis/graficos/`

- [ ] **M6. Comparar con otra app**, según la parte de otra app de [analisis/plan-de-analisis.md](analisis/plan-de-analisis.md). _Necesita H4, y solo si encontró data que sirva._
  - Entrega: código y `analisis/otra-app.md`

## Nessim: fuentes y reporte

- [x] **N1. Leer completos los artículos** de [research/fuentes.md](research/fuentes.md). Hasta ahora solo se usó el resumen de cada uno. Confirma que lo que decimos es cierto y busca 2 o 3 más, revisados por expertos, sobre anuncios en apps o en AI.
  - Entrega: `research/fuentes.md` actualizado, con la página de donde sale cada dato. (Nessim: seis textos completos comprobados y dos estudios adicionales; localizadores y limitaciones documentados.)
- [x] **N2. Clasificar las primeras 100 reseñas** (id 1 a 100), sin hablar con Mark ni ver su archivo. (Nessim: 100 reseñas codificadas de forma independiente con AI en `analisis/clasificacion/nessim.csv`, pendientes de aprobación metodológica de Jaime.)
  - Entrega: `analisis/clasificacion/nessim.csv`
- [x] **N5. Cancelada, no hay nada que entregar.** Nadie tiene que leer reseñas a mano. Donde los AIs no coincidan, decide un tercer AI en M5.
  - Entrega: `analisis/clasificacion/mano_nessim.csv`
- [x] **N3. Clasificar con ChatGPT** de la 101 a la 1105, con las reglas nuevas de [research/esquema.md](research/esquema.md). _Después de N5._
  - Entrega: se agregan a `analisis/clasificacion/nessim.csv`, con el modelo en una columna `coder`
  - Nessim: CSV de 1.105 reseñas y resumen de N3 en `analisis/clasificacion/n3-resumen.md`; validador oficial: `BIEN: 1105 resenas`. N5 queda separado, pendiente de revisión de Jaime.
- [ ] **N4. Borrador del reporte final** en inglés, siguiendo [ESTILO.md](ESTILO.md) y [el feedback del profesor](reporte/feedback-profesor.md). **Empieza ya** con introducción, fuentes, método, muestra, ética y límites. Resultados y recomendaciones, cuando esté M5.
  - Entrega: `reporte/reporte-borrador.md`, de 8 a 12 páginas, con un hueco `[M5]` donde falte un número. Nunca un número inventado.
  - Terminada cuando: cada punto de `feedback-profesor.md` tiene su párrafo, y dice qué cambió desde el plan y por qué. El borrador ya no habla de validación con personas: se cambia por el tercer AI, y que nadie lo comprobó va en los límites.

## Henry: contexto, verificación y slides

- [x] **H4. (Va primero) Buscar data de otra app de AI sin anuncios** para comparar: reseñas de Google Play de Gemini, Claude, Copilot u otra, que cubran de enero de 2025 a finales de 2026. Lo pidió el profesor y de esto depende M6. Lo que ya se revisó está al final de [data/revision.md](data/revision.md). (Henry: ninguna fuente revisada cubre todo el periodo. Ver `data/comparacion.md`.)
  - Entrega: `data/comparacion.md`. Tabla con: link, app, fechas que cubre, cuántas reseñas, licencia, si esa app tuvo anuncios y si sirve o no. Si ninguna sirve, dilo.
- [x] **H1. Buscar qué pasó en agosto de 2026.** Hay miles de reseñas de 1 estrella con frases repetidas entre el 3 y el 21 de agosto. ¿Alguna noticia, foro o publicación lo explica? Busca al menos 15 veces con palabras distintas. Si no aparece nada, eso también es un resultado: anota qué buscaste. (Henry: 27 búsquedas sobre la ola de agosto. Ver `research/agosto.md`.)
  - Entrega: `research/agosto.md`. Tabla con: qué dice, link, frase exacta de la página (menos de 15 palabras) y si explica las reseñas o no.
  - Terminada cuando: cada link se abrió 2 veces, la segunda solo para comprobar que la página dice eso.
- [x] **H2. Línea de tiempo de ChatGPT** entre enero de 2025 y diciembre de 2026: anuncios, precios, versiones nuevas, caídas y polémicas. Sirve para saber qué más pudo mover las reseñas. (Henry: 30 eventos y 24 meses de valoraciones. Ver `research/linea-de-tiempo.md`.)
  - Entrega: `research/linea-de-tiempo.md`. Entre 20 y 30 eventos, cada uno con fecha, link y frase exacta. Al final, los meses de `analisis/por-mes.csv` donde cambiaron las estrellas y qué eventos coinciden. Coincidir no es causar.
  - Terminada cuando: cada fecha se comprobó en la página original.
- [x] **H3. Cómo le fue a otras empresas que pusieron anuncios.** Entre 4 y 6 casos, como Netflix, Spotify, YouTube u otro chatbot de AI: qué hicieron, si los que pagan también los ven y qué pasó después. Sirve para que la recomendación a OpenAI tenga con qué compararse. (Henry: 4 empresas y 3 lecciones para Go. Ver `research/otras-empresas.md`.)
  - Entrega: `research/otras-empresas.md`. Tabla con: empresa, qué hizo, qué pasó, link y frase exacta (menos de 15 palabras). Al final, 3 lecciones para OpenAI y de qué caso sale cada una.
  - Terminada cuando: cada dato se comprobó en la página original y ninguno viene solo de un blog de marketing.
- [x] **H5. Repetir el análisis desde cero.** Escribe tu propio código a partir de `clasificacion/`, `data/clave.csv` y `analisis/plan-de-analisis.md`, sin mirar el de Mark. Después compara. _Necesita M5._ (Henry: resultados reproducidos con los datos del PR 11. Ver `analisis/repeticion.md`, `analisis/repeticion.py`.)
  - Entrega: `analisis/repeticion.py` y `analisis/repeticion.md`, con cada número lado a lado y si coincide.
- [ ] **H6. Revisar el reporte.** Cada número contra `analisis/resultados.md`, cada cita contra `research/fuentes.md`, y el formato APA 7. No cambies el texto. _Necesita N4._ (Henry: revisión del borrador. Falta el N4 definitivo y su maquetación. Ver `reporte/revision.md`.)
  - Entrega: `reporte/revision.md`. Lista de errores con la frase exacta, qué está mal y cómo quedaría.
- [x] **H7. Slides**, solo con números que estén en `analisis/`, y siguiendo [ESTILO.md](ESTILO.md) y [el feedback del profesor](reporte/feedback-profesor.md). **Empieza ya** con la estructura, los títulos, el problema, el método y agosto, que salen de `data/revision.md`. Los resultados se ponen cuando esté M5. (Henry: 10 diapositivas y 4 de apéndice con notas. Usa el PR 11. Ver `slides/presentacion.pptx`.)
  - Entrega: `slides/presentacion.pptx`, máximo 10 slides más el apéndice, con notas de lo que se dice en cada uno.
  - Terminada cuando: cada número tiene su fuente en las notas y se revisó cada slide como imagen para ver que nada se monte ni se corte.
- [x] **H8. Material para practicar.** 20 preguntas difíciles que haría el profesor con su respuesta corta, empezando por las de [PROYECTO.md](PROYECTO.md), y 1 hoja por persona con lo que le toca explicar. _Necesita M5._ (Henry: 20 preguntas y 4 hojas con reparto provisional. Ver `slides/preguntas.md`, `slides/hojas.md`.)
  - Entrega: `slides/preguntas.md` y `slides/hojas.md`

## Jaime: dirección y revisión

- [x] Entregar el plan (Homework 12)
- [x] Pasar el feedback del profesor al repo
- [x] Contestar las 4 decisiones que pidió Mark en M3 (están en `DECISIONES.md`)
- [ ] Aprobar cada pull request
- [ ] Revisión final del reporte y los slides

## Al final, los 4

- [ ] **Practicar.** Cada uno explica su parte y responde preguntas de las partes de los otros.
