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
| H9 y N4 | M6 y H10 | H6 |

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

- [ ] **M6. Comprobar la comparación con otra app.** Saca los números de H9 con tu propio código, sin mirar el de Henry, y revisa que la conclusión no diga más de lo que dan los datos. _Necesita H9._
  - Entrega: `analisis/otra-app-verificacion.md`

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
  - Terminada cuando: cada punto de `feedback-profesor.md` tiene su párrafo, y dice qué cambió desde el plan y por qué. El borrador ya no habla de validación con personas: se cambia por el tercer AI, y que nadie lo comprobó va en los límites. **Ya se puede terminar:** los resultados están en `analisis/resultados.md` y las correcciones, con el texto sugerido, en [reporte/revision.md](reporte/revision.md). La comparación con otra app se agrega cuando esté H9.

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

- [ ] **H9. (Va primero) Comparar con otra app.** El profesor lo pidió, así que tiene que quedar hecha. H4 buscó una sola base que cubriera los 2 años, y no hace falta: basta con que cubra unos meses antes y después del 9 de febrero de 2026, si a ChatGPT se le ponen las mismas fechas.
  - **Base por donde empezar:** [generative-ai-reviews-50k](https://huggingface.co/datasets/jahnavik186/generative-ai-reviews-50k), licencia CC BY-NC 4.0. Trae 10,000 reseñas de cada una: ChatGPT, Claude, Gemini, Copilot y Perplexity, hasta el 31 de marzo de 2026. Las de Perplexity empiezan el 4 de octubre de 2025.
  - **Confirma primero:** que sean de Google Play, las fechas de cada app y cuántas reseñas quedan antes y después. Si Claude o Gemini cubren los 2 lados, úsalas también. Copilot no sirve de app sin anuncios.
  - **Compara igual con igual:** mismas fechas, mismas palabras clave y misma regla de repetidas en todas. Esa base solo trae reseñas de 10 palabras o más, así que a ChatGPT se le pone ese mismo mínimo. Usa nuestra data de ChatGPT, y la de esa base para ver si da parecido.
  - **Clasifica** las que mencionan anuncios con `research/esquema.md` y 2 AIs distintos.
  - **Reporta** cuánto cambió cada app y la diferencia entre esos cambios, con intervalo de 95%. Repítelo sin el 28 de febrero al 18 de marzo. Si hay menos de 5 casos en alguna casilla, usa Fisher y dilo.
  - **Di los límites:** solo hay unas 7 semanas de "después", y Perplexity también tuvo anuncios y los fue quitando a finales de 2025. Comprueba eso con una fuente. Ayuda a comparar, pero no prueba la causa.
  - Entrega: `analisis/otra-app.md`, `analisis/otra-app.py`, 1 gráfico en `analisis/graficos/` y `data/comparacion.md` corregido.
  - Terminada cuando: hay un número para al menos otra app. Si esta base falla, prueba otra o une 2 y explica por qué. "No encontré" ya no es una entrega.
- [ ] **H10. Segunda versión de los slides.** Los números están bien. Falta que cuenten mejor la historia:
  1. **La pregunta principal no puede ser Go.** El profesor dijo que eso es exploratorio, y no sabemos qué plan tiene cada quien. La pregunta es si OpenAI puede confiar en sus reseñas para saber cómo cayeron los anuncios. Go va en la recomendación.
  2. **Un slide principal** con las 3 barras juntas: 0.12% antes, 0.47% después y 2.63% después con las repetidas. Es lo que más tiene que recordar el profesor. Reemplaza a los 2 gráficos separados.
  3. **Agosto:** mostrar los 24 meses y no solo 3, para que se vea que es el único mes así.
  4. **Recomendación en 3 partes:** no decidir solo por las estrellas, quitar las repetidas y seguir las quejas de anuncios cada mes, y probar Go sin anuncios con grupos al azar.
  5. **Un slide con la comparación de H9** y uno corto con lo que hicieron otras empresas (H3).
  6. Letra de los gráficos de 14 puntos o más. Sigue siendo un máximo de 10 slides más el apéndice.
  - Entrega: `slides/presentacion.pptx` actualizado, y `preguntas.md` y `hojas.md` ajustados a los slides nuevos.
  - Terminada cuando: alguien que no conoce el proyecto entiende la respuesta con solo leer los títulos en orden.

## Jaime: dirección y revisión

- [x] Entregar el plan (Homework 12)
- [x] Pasar el feedback del profesor al repo
- [x] Contestar las 4 decisiones que pidió Mark en M3 (están en `DECISIONES.md`)
- [ ] Aprobar cada pull request
- [ ] Revisión final del reporte y los slides

## Al final, los 4

- [ ] **Practicar.** Cada uno explica su parte y responde preguntas de las partes de los otros.
