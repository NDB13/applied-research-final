## Resumen
- Tarea: H6 de Henry. Revisión del borrador N4 de Nessim en main, 9794ee1, frente a M5 del PR 11, 442bbbd.
- Qué encontré: el borrador tiene 19 marcadores pendientes. La tabla 1 confunde identificadores únicos con registros que tienen texto. Las tablas 2 y 3 son del piloto. Falta presentar los resultados clasificados.
- Dato clave: tras el inicio de la prueba, 52 de 11.172 reseñas bajas se quejan de anuncios (0,47 %). Con repetidas son 376 de 14.318 (2,63 %). Fuente: analisis/resultados.md, H1 y RQ1.
- Cómo lo revisé: recalculé la muestra y el piloto desde Kaggle v814, verifiqué el acuerdo inicial y cotejé M5 con H5. Revisé las 12 referencias, los 8 DOI, la figura y la estructura APA 7.
- Qué NO pude confirmar: el texto definitivo de N4, la aprobación de M5 y la paginación del documento final. El original sigue intacto.
- Decisión de Jaime: validar el cierre con Nessim, las referencias a clase, la portada y la recomendación. Mantener H6 abierta hasta revisar la versión que se va a entregar.

# Revisión para Nessim y Jaime

Las líneas corresponden a `reporte/reporte-borrador.md` de 9794ee1. Las citas breves son fragmentos literales para localizar el pasaje. Los textos en inglés son propuestas. No se aplicaron al archivo. Las cifras en inglés conservan punto decimal y coma de miles.

## 1. Correcciones de contenido prioritarias

| Línea y fragmento exacto | Qué hay que corregir | Redacción sugerida en inglés |
|---|---|---|
| 19 · “Working draft for team review.” | El documento se identifica como borrador. Retirar la advertencia solo después de completar los apartados y la revisión final. | Delete the draft notice after the team approves the results. |
| 23 · “These are not confirmed complaints.” | Es correcto para el piloto. En el resumen falta la respuesta que importa para Go. | Among low ratings, the share of reviews we classified as ad complaints rose from 0.12% to 0.47% (φ = .034). Including repeated reviews raised the later estimate to 2.63%. We recommend testing an ad-free Go option before changing the plan for everyone. |
| 27 · “for Free and Go users” | Precisar la elegibilidad de la prueba estadounidense y citar la fuente primaria. El precio de 8 dólares sí aparece en Perez. | On February 9, 2026, OpenAI began testing ads in the United States with signed-in adults on Free and Go (OpenAI, 2026). Go cost $8 per month in the United States (Perez, 2026a). |
| 48 y 50 · “After February 9, 2026” y “after February 9, 2026” | La clave incluye el propio día 9 en el segundo periodo. Ajustar las dos hipótesis sin cambiar la comparación. | Use “on or after February 9, 2026” in both hypotheses. |
| 62 y 71 · “Unique review IDs” | La fila mezcla dos filtros. Hay 1.267.390 ID distintos antes de excluir 22 registros sin texto. No cambia el resultado final. | Unique review IDs: 1,267,390. Unique reviews with text: 1,267,368. |
| 83 · “Only 156 remained.” | Aclarar que se cuentan reseñas de todas las longitudes. El filtro de 5 palabras se usa en otro punto. | Of all 3,302 August reviews, 156 remained after we removed flagged reviews, before applying the minimum length rule. |
| 83 · “0.56% versus 0.55%” | Son tasas correctas del piloto. Presentarlas separadas de la sensibilidad de las quejas clasificadas. | For coded complaints, the later rate was 0.47% at thresholds of 10 and 20 reviews per phrase and 1.18% at 50. |
| 87 · “Our population is Android users who post ChatGPT reviews” | Se cuentan reseñas, sin identificar usuarios únicos. La cobertura es incompleta. | We studied ChatGPT reviews that Android users posted on Google Play and that the dataset captured during the study period. |
| 89 · “The 705 keyword matches identify actual in-app ad complaints” | Las 705 son candidatas. Incluyen elogios, usos ajenos a ChatGPT y casos inciertos. Solo 130 se clasificaron como quejas a cualquier nivel de estrellas. | We classified 705 keyword matches and identified 130 ad complaints across all ratings. Of these, 84 had 1 or 2 stars and entered the H1 numerator. |
| 103 · “The AI files retain the exact coder model and a short supporting quotation.” | Mark y Nessim sí tienen columna de cita. El archivo del tercer modelo registra códigos y modelo, sin columna de cita. | The original coding files include supporting excerpts. The third file records Gemini’s labels and model information. |
| 105 · “651 manual reviews and 300 AI-coded random reviews” | Los totales son correctos. El plan también proponía que la IA clasificara las 951 y usar 300 solo si superaba la comprobación humana. | We planned human coding for 651 reviews and AI coding for all 951, using AI labels for 300 random reviews only after a human agreement check. |
| 107 · “Mark's remaining coding and final agreement calculations were not yet available.” | M4 y M5 ya están en la propuesta 11. Conservar la excepción de la primera reseña y la exposición a metadatos indicada en la nota de la tabla 2. | Mark coded the first review and Claude coded the other 1,104. ChatGPT coded all 1,105. We compared the original labels before resolving disagreements. |
| 109 y 125 · “the team will use a third AI” y “If the `ads` kappa” | El desempate ya se realizó. El acuerdo de pago superó .70. El grupo sigue siendo exploratorio por su tamaño y la falta de plan verificado. | Gemini independently coded 331 reviews with disagreements. We used the majority label for each variable and marked 45 three-way disagreements as unclear. Payment status remained exploratory because only 13 reviews with ad complaints stated that the author paid. |
| 129 · “The ad-keyword matches provide the numerator” | El numerador exige código de queja y 1 o 2 estrellas. No contar las menciones sin clasificar. | We counted keyword matches that received 1 or 2 stars and that we classified as complaints about ChatGPT ads. We divided this count by all eligible low ratings in each period. |
| 129 · “We will check expected cell counts” | Reportar lo hecho. Con la muestra al azar, la frecuencia esperada mínima es 7,83 y no se agruparon categorías. | Expected counts exceeded 5 in both main tests and in the complaint category analysis. We kept all 7 complaint categories in the latter test. |
| 131 · “The AIs will classify the 10 text variations” | Especificar cómo se contabilizaron las repeticiones. No hubo 324 decisiones independientes. | Claude and Gemini classified all 10 phrase variants as ad complaints. We counted the 324 reviews that contained them when we included repeated reviews. |
| 133 y 173 · “If available, a comparison app” y “potential comparison app” | H4 no encontró una serie adecuada. Confirmar con Jaime la decisión sobre M6. | We found no comparable Google Play dataset for an ad-free AI app covering the full study period. We therefore report a before-and-after comparison without a control group. |
| 137 · “across all reviews” | Delimitar el universo del promedio. Evita confundirlo con el de H1. | Across all review lengths in our study period, including repeated reviews, the mean rating went from 4.48 to 4.47 stars. |
| 165 · “must be completed before final analysis” | La secuencia ya ocurrió. La fecha de presentación coincide con BRIEF.md. Eliminar la coordinación interna y dejar a Jaime las fechas de trabajo. | We ran the keyword pilot, refined the coding rules, measured agreement, resolved disagreements and compared the two periods. |
| 173 · “Ads were announced earlier” | Falta una cita específica si se conserva la cronología. El 16 de enero es el anuncio, el 9 de febrero el inicio. | OpenAI announced plans for the test on January 16, 2026, before the February rollout (OpenAI, 2026a, 2026b). |
| 189 · “We will report which models were used and how many differences were resolved.” | Completar la declaración desde USO-DE-AI.md de M5 y los registros de Henry. No atribuir comprobación humana. | We used Claude Opus 5.6 and ChatGPT (GPT-6.2) for the original AI coding and Gemini (Neon, high reasoning) to resolve disagreements. Of 407 differing labels, Gemini agreed with Claude on 216 and ChatGPT on 146. The remaining 45 had no majority. We used Codex to repeat the analysis and check the report. No independent human sample validated the final labels. |

## 2. Texto propuesto para los huecos de M5

Los siguientes fragmentos reemplazarían los marcadores, no las cifras históricas del piloto. Los contrastes proceden de `analisis/resultados.md` y coinciden con la repetición de H5.

**L154–156 · “## Final Results [M5]” y “H1: [M5: report the confirmed counts and rates”**

> Among reviews with 1 or 2 stars, ad complaints rose from 32 of 27,251 (0.12%) to 52 of 11,172 (0.47%), χ²(1, *N* = 38,423) = 44.0, *p* < .001, φ = .034. The increase was 0.35 percentage points, 95% CI [0.22, 0.48]. The direction supports H1, but the association was small.

**L157 · “H2: [M5: report the confirmed eligible denominators”**

> Among reviews discussing ChatGPT ads at any rating, praise for having no ads fell from 299 of 368 (81.25%) to 75 of 158 (47.47%), χ²(1, *N* = 526) = 61.4, *p* < .001, φ = .342. This change of −33.78 percentage points, 95% CI [−42.53, −25.03], supports H2.

**L158 · “RQ1: [M5: report cleaned and retained-review rates”**

> Including repeated reviews changed the comparison to 32 of 27,259 (0.12%) versus 376 of 14,318 (2.63%), χ²(1, *N* = 41,577) = 608.0, *p* < .001, φ = .121. The increase was 2.51 percentage points, 95% CI [2.24, 2.77]. Repeated wording raises concerns about independence, so we treat this comparison as a sensitivity check.

No confundir los 2,51 puntos entre periodos con los 2,16 puntos que separan las dos estimaciones posteriores. Son preguntas diferentes.

**L159 · “Exploratory payment question”**

> Of 54 ad complaints before the test, 2 reviewers said they paid, 2 said they did not and 50 did not say. Of 76 afterward, the counts were 11, 3 and 62, respectively. We cannot estimate the complaint rate among Go subscribers.

**L160 · “Reliability and robustness”**. Sustituir el marcador con esta tabla de acuerdo final y los párrafos siguientes. Si se coloca después de la tabla inicial de acuerdo, actualizar la numeración posterior.

| Variable | Agreement | Cohen’s κ | Differences | No majority |
|---|---:|---:|---:|---:|
| Ads | 95.8% | .94 | 46 | 2 |
| Payment | 97.3% | .82 | 30 | 0 |
| Main complaint | 91.7% | .89 | 92 | 17 |
| Emotion | 81.4% | .73 | 206 | 25 |
| Action | 97.0% | .90 | 33 | 1 |

> The direction of both findings held when we analyzed each coding stream separately and when we used only the original 551 matches. Excluding February 28 through March 18 gave complaint rates of 0.12% and 0.48%. Ending the earlier period on January 15 gave 0.10% and 0.47%. We found 1 missed ad reference in the 400 random reviews. That reviewer would accept ads.

> We excluded 14 unclear cases from the random sample. The complaint mix differed across periods, χ²(6, *N* = 386) = 18.4, *p* = .005, Cramér’s *V* = .218. Wrong answers rose from 28 of 197 (14.21%) to 45 of 189 (23.81%). App failures accounted for 58 of 197 (29.44%) and 45 of 189 (23.81%). The test concerns the overall mix.

**L161 · “Context: [Henry H1/H2”**. Apoyar con las entregas de Henry y las fuentes primarias. No atribuir la ola a una campaña.

> We could not establish why the August reviews repeated the same phrases. The largest cluster came on August 6, before OpenAI’s August 11 update on international expansion. That update does not tell us when each reviewer first saw an ad.

**L177–181 · “The preliminary evidence shows why OpenAI should track confirmed ad complaints” y “[H3: relate verified company comparisons to the recommended action.]”**

> We recommend tracking ad complaints separately from general ratings and reporting results with and without repeated phrases. Disney+ let existing subscribers choose its ad-supported plan, while Prime Video added ads to the existing experience. OpenAI should distinguish new subscribers from existing Go customers when testing an ad-free option.

Si se integra H3, añadir citas y referencias de Disney y Amazon antes de publicar. Mantener el experimento de L181 como propuesta, sin presentar sus resultados como observados.

**L183–185 · “## Conclusion [M5]”**

> Ad complaints rose by 0.35 percentage points among low ratings but remained rare. Including repeated reviews raised the later estimate from 0.47% to 2.63%. We cannot attribute the change to ads or generalize it to all users. We recommend testing whether an ad-free Go plan improves renewals enough to offset lost ad revenue.

**Control de cierre.** Hay 13 marcadores de M5, incluidos 3 títulos, 3 de clase (L60, 103 y 169) y 3 de contexto (L133, 161 y 179). Jaime debe resolver o retirar los de clase sin inventar apuntes. Retirar también el comentario interno L1–9 de la copia de entrega.

## 3. Registro de comprobación numérica

Recalculé desde el ZIP de Kaggle v814, con un registro por ID y textos no vacíos. Para M5 usé los resultados de la propuesta 11 y la verificación independiente de H5. La tabla incluye las cifras correctas para evitar que se cambien por error.

| Líneas | Resultado del cotejo | Evidencia |
|---|---|---|
| 3–8, 17, 27, 48–54 | El resumen interno está desactualizado. La presentación es el 4 de enero de 2027. El inicio del piloto estadounidense fue el 9 de febrero de 2026. Go costaba $8 al mes. Son 4 objetivos, 2 hipótesis y 1 pregunta de investigación. | BRIEF, plan, OpenAI y Perez 2026a. |
| 62–79 | 1.278.681 filas, 1.267.390 ID, 1.267.368 con texto. Del 1 de enero de 2025 al 23 de diciembre de 2026 hay 954.666 reseñas. Con 5 palabras o más quedan 263.314. Se quitan 3.312 y quedan 260.002 = 188.965 + 71.037. Solo cambia el rótulo o desglose de L71. | Original v814, piloto-resultados.json, clave.csv. El campo resenas_unicas ya excluye textos faltantes. |
| 83 y 150–152 | Agosto: 3.146 de 3.302, todas las marcadas con 1 estrella. Quedan 156. Medias con y sin repetidas 1,100 y 3,109. Abril y junio de 2025 aportan 102 + 64 = 166, de ellas 90 + 58 = 148 de 5 estrellas. Figura correcta. | Original, por-mes.csv y estrellas-por-mes.png. |
| 83 | Piloto original posterior con umbral 10, 20 y 50: 62/11.105 = 0,56 %, 62/11.172 = 0,55 % y 152/12.064 = 1,26 %. No sustituir por M5 sin cambiar el título de la medida. | Recuento por frase y mes, verificacion.md. |
| 87–93, 105–109 | 376 + 175 = 551. Ampliación de 115 + 39 = 154. Quedan 491 + 214 = 705 coincidencias. Otras 200 + 200 = 400 reseñas al azar. Total 1.105. Plan original 651 + 300 = 951. Primeras 100, 1 de Mark y 99 de Claude frente a 100 de ChatGPT. Del ID 101 al 1.105 hay 1.005 adicionales. PR 6 corresponde a N3. | clave.csv, plan.md, clasificacion/README.md, mark.csv, nessim.csv y n3-resumen.md. |
| 93–103 | Los 5 campos coinciden con el esquema. Añadir una nota a la tabla sin número para aclarar que cualquier variable puede recibir un código indeterminado. | research/esquema.md y tercer_ai.csv. |
| 113–125 | Recalculé los primeros 100 ID. Anuncios 96 % y κ .93, pago 97 % y .66, queja 98 % y .96, emoción 94 % y .88, acción 97 % y .89. Diferencias 4 + 3 + 2 + 6 + 3 = 18. El incidente de metadatos para ID 1–4 consta en kappa.md. El límite de .70 es una regla del equipo. | Votos originales y analisis/kappa.md. Conservar separada la tabla inicial de la final. |
| 129–133 | Matrices 2 × 2, 400 al azar y criterio exploratorio de menos de 20. Con repetidas, 27.259 y 14.318. Diez frases y 324 quejas. Los cortes del 15 de enero y la exclusión del 28 de febrero al 18 de marzo coinciden con el plan. | plan-de-analisis.md, resultados.md, frases-agosto.csv y repeticion.md. |
| 137–148 | Medias 4,48356 y 4,46604, que redondean a 4,48 y 4,47. Piloto original: 72/27.251 = 0,26 %, 62/11.172 = 0,55 %, 386/14.318 = 2,70 %. Ampliado: 88/27.251 = 0,32 %, 72/11.172 = 0,64 %, 396/14.318 = 2,77 %. | Recuento original y piloto-resultados.json. Las 6 tasas coinciden. |
| 148 | χ² de 19,2735 y 19,7555, ambos con 1 grado de libertad y p < .001. φ = .0224 y .0227. Diferencia ampliada de 0,32 puntos. Razón posterior con/sin repetidas de 4,29, redondeada a 4,3. | Pruebas de Pearson sobre las dos filas limpias de la tabla del piloto. |
| 165–175 | 565 días con registros de 722 días del periodo. Faltan 157. El mínimo de 5 palabras y la falta de país, plan y exposición son límites reales. El enmascarado reduce el riesgo sin garantizar anonimato. | Fechas únicas de v814, data/revision.md y reglas de limpieza del piloto. |
| 189 | GPT-6.2, Opus 5.6 y Gemini Neon son las designaciones registradas por el equipo. Una reseña inicial humana no es una validación independiente. | Columnas coder de los 3 CSV y USO-DE-AI.md del PR 11. |

## 4. Citas y referencias, una por una

Las 12 entradas tienen una cita en el texto y las citas tienen entrada. Las 8 académicas corresponden a las de `research/fuentes.md`. Contrasté las afirmaciones con los pasajes y localizadores de esa ficha y los datos bibliográficos con los registros DOI. Algunos editores bloquearon el acceso automatizado al texto. No afirmo haber releído los 8 artículos íntegros. Los títulos de los artículos están en estilo oración. Los títulos de revistas y volúmenes aparecen en cursiva, con números de fascículo fuera de ella.

| Texto y entrada | Comprobación | Resultado o cambio |
|---|---|---|
| L33 y 195 · Goli et al. (2025) | DOI 10.1007/s11129-025-09294-7. Manuscrito pp. 1, 4, 13–16 y 31–32. Casi 35 millones. | Correcto. Menor escucha y mayor probabilidad de suscribirse. No estima los ingresos de Go. |
| L33 y 215 · Xia et al. (2004) | DOI 10.1509/jmkg.68.4.1.42733. Pp. 1–3, figura 1. | Correcto. La comparación de Go con Free es una aplicación hipotética del equipo. |
| L35 y 213 · Tang et al. (2025) | DOI 10.1145/3770640. Artículo 213, pp. 213:13, 213:16 y 213:19–23. | Correctos 179 participantes y anuncios dentro de la respuesta. Mantener la distinción con el formato de ChatGPT. |
| L35 y 193 · Gao et al. (2022) | DOI 10.1016/j.infsof.2021.106741. Artículo 106741, § 2 y resultados reseñados en fuentes.md. | Correctas las 32 apps, cantidad y frecuencia. El año 2021 en el DOI no cambia el año del volumen. |
| L35 y 197 · Gui et al. (2015) | DOI 10.1109/ICSE.2015.32. Actas pp. 100–110. Manuscrito pp. 3–8. | Correctos los costes técnicos y el análisis de reseñas negativas. Se trata de actas publicadas. |
| L37 y 201 · Hu et al. (2017) | DOI 10.25300/MISQ/2017/41.2.06. Pp. 450–453 y 469. | Correcta la distinción entre selección al adquirir y al publicar. |
| L37 y 199 · He et al. (2022) | DOI 10.1287/mksc.2022.1353. Manuscrito pp. 9–13. | Correcto el contexto de Amazon. No prueba manipulación en agosto. |
| L37 y 203 · Kozinets (2002) | DOI 10.1509/jmkr.39.1.61.18935. Registro de Crossref y copia de autor pp. 2–3 y 8–9. | Correcto el alcance ético. Mantener la descripción de análisis de contenido. |
| L62 y 205 · Kumar (2026) | La ficha de Kaggle identifica a Ashish Kumar y la licencia CC BY-NC-SA 4.0. Se usó v814. | Añadir versión en la referencia. El año de la versión se apoya en el registro del grupo. |
| L35 y 207 · OpenAI (2026) | La ficha de fuentes enlaza el anuncio en los apartados de Tang y Perez. La página distingue publicación original del 9 de febrero y actualización del 11 de agosto. | Correcta la separación de anuncios y respuestas. Conservar la fecha de actualización y aclarar la fecha del inicio en el texto. |
| L27 y 209 · Perez (2026a) | TechCrunch, 9 de febrero. Verificados autoría, precio y planes. | Correcto. Precisar adultos con sesión iniciada mediante OpenAI. |
| L173 y 211 · Perez (2026b) | TechCrunch, 2 de marzo. El salto de desinstalaciones es diario, en EE. UU., según Sensor Tower. | Correcto como contexto. No es un cambio en la tasa de reseñas ni prueba una causa. |

No es necesario añadir Kay solo por estar en la ficha interna. Si se incorporan las propuestas de L161, L173 y L179, añadir también estas fuentes y actualizar **todas** las citas de la página de agosto a OpenAI (2026b). Sin la de enero, conservar OpenAI (2026) sin sufijo.

- Amazon Staff. (2023, September 22). *An update on Prime Video*. About Amazon. https://www.aboutamazon.com/news/entertainment/prime-video-update-announces-limited-ads
- OpenAI. (2026a, January 16). *Our approach to advertising and expanding access to ChatGPT*. https://openai.com/index/our-approach-to-advertising-and-expanding-access/
- OpenAI. (2026b, August 11). *Testing ads in ChatGPT*. https://openai.com/index/testing-ads-in-chatgpt/
- The Walt Disney Company. (2022, December 8). *Ad-supported Disney+ plan now available in the U.S. with more than 100 advertisers across all major categories at launch* [Press release]. https://thewaltdisneycompany.com/press-releases/ad-supported-disney-plan-now-available-in-the-u-s-with-more-than-100-advertisers-across-all-major-categories-at-launch/

Citar el contraste empresarial como (Amazon Staff, 2023; The Walt Disney Company, 2022). En L161, atribuir el pico al recuento propio de la v814 y la expansión a OpenAI (2026b).

## 5. APA 7 y presentación académica

| Línea y fragmento exacto | Problema o control | Propuesta |
|---|---|---|
| 15 · “Yeshiva University · Applied Research” | La portada combina institución y curso. No aparecen docente ni código del curso. | Separar afiliación, curso y docente. Usar departamento y código oficiales si corresponden. Mantener los autores y la fecha confirmada. No inventar datos. |
| 21 y 25 · “Executive Summary” y “Introduction and Business Problem” | Confirmar si el profesor pide resumen ejecutivo. No equivale automáticamente a un abstract APA. | Si no hay formato especial, repetir el título del trabajo al iniciar el cuerpo y abrir con la introducción. Conservar el resumen ejecutivo si lo pide el curso. |
| 66 · “Sample construction” | Título de tabla en estilo oración. | *Sample Construction* |
| 95 · “Variable” y “Categories” | Tabla sin número ni título, entre las actuales tablas 1 y 2. | **Table 2** y, en otra línea, *Review Coding Categories*. Añadir debajo *Note.* We used an unclear code when we could not determine a label. |
| 111–113 · “Initial coding agreement (100 reviews; not a human reliability test)” | Renumerar y separar advertencia del título. | **Table 3** y *Initial Coding Agreement Across 100 Reviews*. Pasar el límite a la nota. |
| 139–141 · “Preliminary keyword mentions among negative reviews” | Renumerar y usar mayúsculas de título. | **Table 4** y *Preliminary Keyword Mentions Among Negative Reviews*. Si se inserta otra tabla antes, renumerar de nuevo por orden de aparición. |
| 79, 123 y 148 · “Counts are from the fixed analysis snapshot” y “From `analisis/kappa.md`” | Las rutas internas no bastan como atribución para el lector. Las tablas y la figura necesitan mención previa por número. | Introducir, por ejemplo, “Table 1 shows how we selected reviews.” Usar *Note.* We calculated these counts from Kumar (2026), Version 814. Para el acuerdo, indicar que el equipo lo calculó antes del desempate. |
| 148 · “chi-square statistics were 19.3 and 19.8” | Faltan grados de libertad y N. Aplicar cursiva a símbolos latinos estadísticos y mantener las letras griegas en redonda. | Original search, χ²(1, *N* = 38,423) = 19.3, *p* < .001, φ = .022. Expanded search, χ²(1, *N* = 38,423) = 19.8, *p* < .001, φ = .023. |
| 150–152 · “*Figure 1.* Preliminary monthly average ratings.” | El rótulo está después de la imagen y combina número y título. | Arriba, **Figure 1** y en línea aparte *Monthly Average Ratings With and Without Repeated Reviews*. Abajo, *Note.* The orange marker shows the August average after filtering. We calculated ratings from Kumar (2026). |
| 165 · “Dates for intermediate stages follow the team leader's schedule.” | Coordinación interna sin valor para el lector. | Retirar de la copia para el profesor. Solo Jaime añade hitos confirmados. |
| 205 · “*ChatGPT reviews [Daily updated]* [Data set].” | La referencia debe permitir identificar la versión analizada. | Kumar, A. (2026). *ChatGPT reviews [Daily updated]* (Version 814) [Data set]. Kaggle. https://www.kaggle.com/datasets/ashishkumarak/chatgpt-reviews-daily-updated |

**Control pendiente en Word o PDF.** Verificar el rango de 8 a 12 páginas del syllabus, no confirmado por el profesor. Comprobar márgenes de 1 pulgada, doble espacio del cuerpo, fuente permitida, numeración superior derecha desde portada, jerarquía de encabezados y sangría de primera línea de 0,5 pulgadas. Referencias en página aparte con encabezado centrado en negrita, orden alfabético, doble espacio y sangría francesa de 0,5 pulgadas. Evitar líneas verticales en tablas y comprobar que figura, títulos y notas no queden cortados. El Markdown no permite certificar esos aspectos.

**Guías oficiales consultadas:** [portada](https://apastyle.apa.org/style-grammar-guidelines/paper-format/title-page), [tablas](https://apastyle.apa.org/style-grammar-guidelines/tables-figures/tables), [figuras](https://apastyle.apa.org/style-grammar-guidelines/tables-figures/figures), [conjuntos de datos](https://apastyle.apa.org/style-grammar-guidelines/references/examples/data-set-references), [páginas web](https://apastyle.apa.org/style-grammar-guidelines/references/examples/webpage-website-references) y [ejemplo estudiantil](https://apastyle.apa.org/style-grammar-guidelines/paper-format/student-annotated.pdf).

## 6. Qué falta para cerrar H6

Nessim debe integrar los resultados y confirmar qué recomendaciones adopta. Jaime debe revisar las menciones a clase, resolver la comparación externa y validar la versión de M5. Al recibir el documento definitivo, revisar las nuevas citas y números contra esta auditoría y comprobar la maquetación. No se ha editado el reporte original.
