## Resumen
- Tarea: H8 de Henry. Preguntas difíciles.
- Qué hice: Preparé 20 respuestas breves en inglés. Las primeras 6 siguen el orden de PROYECTO.md.
- Dato clave: 52 de 11.172 reseñas bajas (0,47 %) frente a 376 de 14.318 (2,63 %) al conservar las repetidas. Fuente: M5, PR 11, versión 442bbbd.
- Cómo lo revisé: cotejé las cifras con M5 y la repetición de H5, y los temas con las 14 diapositivas de H7.
- Qué NO pude confirmar: aprobación de M5 y reparto definitivo. No se ha comprobado el desempeño oral de cada integrante.
- Decisión de Jaime: acordar con el grupo quién presenta cada parte.

# Preguntas para el ensayo

Una persona pregunta en inglés y otra responde sin mirar. Cambien de tema en la siguiente ronda. Si una respuesta incluye un porcentaje, pidan que se explique qué se contó y entre quiénes. H1 y H2 aquí son hipótesis del estudio.

## 1. How do you know ads caused the change?

We don’t. The rollout varied by country, and we cannot see who saw an ad. Other changes happened around the same time. We found an association among reviewers.

## 2. Did you remove reviews just to get the answer you wanted?

We applied the same rule to every month and rating. We flagged phrases of at least 5 words that appeared in at least 20 reviews that month. We show both estimates so you can judge the effect.

## 3. Does such a small increase matter, even if it is significant?

Complaints rose from 32 of 27,251 low ratings to 52 of 11,172. That is 0.12% to 0.47%, up 0.35 percentage points. The effect was small (phi = 0.034), so we recommend a test before changing Go.

## 4. Whose opinions do these reviews represent?

They represent people in our Google Play dataset who chose to post. The main analysis also requires at least 5 words. We cannot generalize to silent users, iPhone users or all Go subscribers.

## 5. How did you settle disagreements about a review?

Claude and ChatGPT coded independently without dates or ratings. Gemini reviewed disagreements. We used the majority for each label. When all 3 differed, we marked that label unclear.

## 6. Is it ethical to use reviews just because they are public?

Public comments can still identify someone. We left profile details out of the coding files and report results in groups. We avoid quoting distinctive personal stories that someone could search for.

## 7. If the average barely moved, why look any further?

The average went from 4.48 to 4.47 stars across all review lengths. A low score could reflect a wrong answer or a price limit. Reading the text lets us separate those reasons from ad complaints.

## 8. Why did you find 32 complaints before the ad test began?

OpenAI announced the test before it started. Some reviews may reflect that announcement. Ending the earlier period on January 15 still gives 0.10% before and 0.47% after. We cannot verify individual exposure.

## 9. Why not divide complaints by all 1,105 coded reviews?

We deliberately included 705 keyword matches plus 400 random low ratings without those words. That overrepresents ad language. For H1, we divide low-rated ad complaints by all eligible low ratings in each period.

## 10. How do you know the keyword search did not miss complaints?

We cannot guarantee complete coverage. We added 154 matches after the original plan. In the 400 random reviews we found 1 missed ad reference. That reviewer would accept ads. More misses are possible.

## 11. Why does the pilot say 0.55% when your slide says 0.47%?

The pilot counted 62 keyword matches among 11,172 low ratings. The expanded search and classification identified 52 complaints in that same denominator. A mention can even praise the absence of ads.

## 12. Were the August reviews fake?

We cannot establish that. Of 3,302 August reviews, 3,146 shared repeated phrases and all of those gave 1 star. Only 156 remained after filtering. The pattern could reflect posting behavior or data collection.

## 13. What exactly changes when you keep the repeated reviews?

We add 324 ad complaints and 3,146 low ratings after the cutoff. The result goes from 52 of 11,172 (0.47%) to 376 of 14,318 (2.63%). Repeated wording also makes independence doubtful.

## 14. What if the cutoff of 20 reviews per phrase is arbitrary?

We tried 10 and 50. The later rate was 0.47% at 10 and 1.18% at 50, versus 0.12% before in both checks. The direction held, but the estimated size changed.

## 15. Why does H2 use different denominators from H1?

H2 asks who praised having no ads among reviews discussing ChatGPT ads at any rating. Praise fell from 299 of 368 (81.25%) to 75 of 158 (47.47%). That does not mean everyone else complained.

## 16. Did people check the AI labels as the plan proposed?

Mark read the first pilot review. We changed the plan and used AI voting without independent human validation. Agreement on ads was 95.8% with kappa of 0.94. Two models can still make the same mistake.

## 17. Why use chi-square, and what could weaken the test?

We compared counts of complaints versus other low ratings across 2 periods. Pearson’s chi-square was 44.0 with 1 degree of freedom, p below .001. Related reviews can violate independence, and the test cannot establish cause.

## 18. Can you tell whether Go subscribers were more upset?

No. Of 76 later ad complaints across all ratings, 11 said they paid, 3 said they did not and 62 gave no payment information. We cannot identify Go or calculate a complaint rate for its subscribers.

## 19. Why didn’t you use another chatbot as a control?

We found no suitable comparison covering the full period with comparable Google Play data. Excluding February 28 through March 18 still gave 0.12% before and 0.48% after. That check cannot replace a control group.

## 20. What should OpenAI do, and what would change your recommendation?

Randomly offer eligible Go users the same plan with or without ads at the same price. Compare use and renewals. If extra renewals outweigh lost ad revenue, expand the ad-free option. Our reviews alone cannot settle that decision.

## Dónde comprobar las respuestas

- 1 a 6. `PROYECTO.md`, `AGENTS.md`, `DECISIONES.md`, `research/esquema.md` y `analisis/resultados.md`, H1 y acuerdo.
- 7 a 11. `analisis/piloto-resultados.json`, promedio_todas y sin_repetidas. `analisis/clasificacion/README.md` y `analisis/resultados.md`, pruebas de sensibilidad y omisiones.
- 12 a 14. `analisis/por-mes.csv`, agosto de 2026. `analisis/verificacion.md` y `analisis/resultados.md`, RQ1 y umbrales.
- 15 a 18. `analisis/resultados.md`, H2, acuerdo, H1 y pago. `reporte/feedback-profesor.md` y `DECISIONES.md`.
- 19 y 20. Entrega local H4, `data/comparacion.md`, y M5, exclusión de la ventana de febrero y marzo. La prueba de Go es una propuesta de H7, no un experimento realizado.

