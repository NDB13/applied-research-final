# Tareas

Cada tarea dice qué se entrega y cómo saber que está terminada.

Al terminar: `- [x] tarea (Nombre: 1 línea de qué quedó y dónde)`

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
- [ ] **M4. Clasificar** de la 101 a la 325, de la 552 a la 601 y de la 952 a la 1028. _Cuando Jaime apruebe M3._
  - Entrega: se agregan a `analisis/clasificacion/mark.csv`
- [ ] **M5. Análisis final** según [analisis/plan-de-analisis.md](analisis/plan-de-analisis.md). Incluye medir cuánto coincide la clasificación con AI con la hecha a mano. _Necesita M4, N3 y H3._
  - Entrega: código, `analisis/resultados.md` y los gráficos en `analisis/graficos/`

- [ ] **M6. Comparar con otra app**, según la parte de otra app de [analisis/plan-de-analisis.md](analisis/plan-de-analisis.md). _Necesita H4, y solo si encontró data que sirva._
  - Entrega: código y `analisis/otra-app.md`

## Nessim: fuentes y reporte

- [x] **N1. Leer completos los artículos** de [research/fuentes.md](research/fuentes.md). Hasta ahora solo se usó el resumen de cada uno. Confirma que lo que decimos es cierto y busca 2 o 3 más, revisados por expertos, sobre anuncios en apps o en AI.
  - Entrega: `research/fuentes.md` actualizado, con la página de donde sale cada dato. (Nessim: seis textos completos comprobados y dos estudios adicionales; localizadores y limitaciones documentados.)
- [x] **N2. Clasificar las primeras 100 reseñas** (id 1 a 100), sin hablar con Mark ni ver su archivo. (Nessim: 100 reseñas codificadas de forma independiente con AI en `analisis/clasificacion/nessim.csv`, pendientes de aprobación metodológica de Jaime.)
  - Entrega: `analisis/clasificacion/nessim.csv`
- [ ] **N3. Clasificar** de la 326 a la 551, de la 602 a la 651 y de la 1029 a la 1105. _Cuando Jaime apruebe M3._
  - Entrega: se agregan a `analisis/clasificacion/nessim.csv`
- [ ] **N4. Borrador del reporte final** en inglés, siguiendo [ESTILO.md](ESTILO.md) y [el feedback del profesor](reporte/feedback-profesor.md). _Necesita M5._
  - Entrega: `reporte/reporte-borrador.md`

## Henry: contexto, clasificación con AI, verificación y slides

- [ ] **H4. (Va primero) Buscar data de otra app de AI sin anuncios** para comparar: reseñas de Google Play de Gemini, Claude, Copilot u otra, que cubran de enero de 2025 a finales de 2026. Lo pidió el profesor y de esto depende M6. Lo que ya se revisó está al final de [data/revision.md](data/revision.md).
  - Entrega: `data/comparacion.md`. Tabla con: link, app, fechas que cubre, cuántas reseñas, licencia, si esa app tuvo anuncios y si sirve o no. Si ninguna sirve, dilo.
- [ ] **H1. Buscar qué pasó en agosto de 2026.** Hay miles de reseñas de 1 estrella con frases repetidas entre el 3 y el 21 de agosto. ¿Alguna noticia, foro o publicación lo explica? Busca al menos 15 veces con palabras distintas. Si no aparece nada, eso también es un resultado: anota qué buscaste.
  - Entrega: `research/agosto.md`. Tabla con: qué dice, link, frase exacta de la página (menos de 15 palabras) y si explica las reseñas o no.
  - Terminada cuando: cada link se abrió 2 veces, la segunda solo para comprobar que la página dice eso.
- [ ] **H2. Línea de tiempo de ChatGPT** entre enero de 2025 y diciembre de 2026: anuncios, precios, versiones nuevas, caídas y polémicas. Sirve para saber qué más pudo mover las reseñas.
  - Entrega: `research/linea-de-tiempo.md`. Entre 20 y 30 eventos, cada uno con fecha, link y frase exacta. Al final, los meses de `analisis/por-mes.csv` donde cambiaron las estrellas y qué eventos coinciden. Coincidir no es causar.
  - Terminada cuando: cada fecha se comprobó en la página original.
- [ ] **H3. Clasificar las 1,105 con AI**, 2 veces, con las reglas de la sección "Clasificación con AI" de [research/esquema.md](research/esquema.md). _Cuando Jaime apruebe M3._
  - Entrega: `analisis/clasificacion/ai_1.csv` y `ai_2.csv`
  - Terminada cuando: `python analisis/revisar_clasificacion.py` dice BIEN en los 2 archivos.
- [ ] **H5. Repetir el análisis desde cero.** Escribe tu propio código a partir de `clasificacion/`, `data/clave.csv` y `analisis/plan-de-analisis.md`, sin mirar el de Mark. Después compara. _Necesita M5._
  - Entrega: `analisis/repeticion.py` y `analisis/repeticion.md`, con cada número lado a lado y si coincide.
- [ ] **H6. Revisar el reporte.** Cada número contra `analisis/resultados.md`, cada cita contra `research/fuentes.md`, y el formato APA 7. No cambies el texto. _Necesita N4._
  - Entrega: `reporte/revision.md`. Lista de errores con la frase exacta, qué está mal y cómo quedaría.
- [ ] **H7. Primera versión de los slides**, solo con lo que ya está en `analisis/resultados.md` y siguiendo [ESTILO.md](ESTILO.md) y [el feedback del profesor](reporte/feedback-profesor.md). _Necesita M5._
  - Entrega: `slides/presentacion.pptx`, máximo 10 slides más el apéndice, con notas de lo que se dice en cada uno.
  - Terminada cuando: cada número tiene su fuente en las notas y se revisó cada slide como imagen para ver que nada se monte ni se corte.
- [ ] **H8. Material para practicar.** 20 preguntas difíciles que haría el profesor con su respuesta corta, empezando por las de [PROYECTO.md](PROYECTO.md), y 1 hoja por persona con lo que le toca explicar. _Necesita M5._
  - Entrega: `slides/preguntas.md` y `slides/hojas.md`

## Jaime: dirección y revisión

- [x] Entregar el plan (Homework 12)
- [x] Pasar el feedback del profesor al repo
- [ ] Confirmar la fecha de la presentación con el profesor
- [ ] Aprobar cada pull request
- [ ] Revisión final del reporte y los slides

## Al final, los 4

- [ ] **Practicar.** Cada uno explica su parte y responde preguntas de las partes de los otros.
