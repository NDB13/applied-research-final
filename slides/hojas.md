## Resumen
- Tarea: H8 de Henry. Hojas de práctica.
- Qué hice: Propuse turnos para las 10 diapositivas principales. Cada persona practica también una pregunta de otra parte.
- Dato clave: 52 de 11.172 reseñas bajas (0,47 %) frente a 376 de 14.318 (2,63 %) al conservar las repetidas. Fuente: M5, PR 11, versión 442bbbd.
- Cómo lo revisé: cotejé las cifras con M5 y la repetición de H5, y los temas con las 14 diapositivas de H7.
- Qué NO pude confirmar: aprobación de M5 y reparto definitivo. No se ha comprobado el desempeño oral de cada integrante.
- Decisión de Jaime: acordar con el grupo quién presenta cada parte.

# Ensayo de los cuatro integrantes

Reparto provisional. Jaime abre y cierra. Mark, Henry y Nessim intervienen en ese orden. Los apéndices A a D son las diapositivas 11 a 14. Usen las preguntas de `slides/preguntas.md` y alternen quién responde. La exposición dura 20 minutos y hay 5 para preguntas según `BRIEF.md`.

## Jaime · La decisión sobre Go

**Diapositivas 1, 2 y 10.** Abre con la decisión, pasa a Mark y vuelve al final para cerrar.

### Para abrir

Imagine paying for Go and still seeing ads. We asked whether the reviews give OpenAI enough evidence to remove them. We recommend testing an ad-free option before changing the plan for everyone.

### Qué señalar

En la 2, distingue las 52 quejas entre 11.172 reseñas bajas de las 76 quejas con cualquier calificación. Solo 11 de esas 76 dicen que pagan. En la 10, propón asignación aleatoria, con el mismo precio y las mismas funciones.

### Frase clave

If users renew more often without ads, we should compare the value of those renewals with the revenue we lose. That is the business decision.

### Pase al siguiente

Mark, what did the star ratings tell us?

### Preguntas 1, 3, 4, 18 y 20

**Cruce 13 · ¿Cómo llega Henry al 2,63 %?**

Keeping repeated reviews adds 324 complaints and 3,146 low ratings. Both parts of the fraction change.

**Cuidado.** Evita atribuir las 11 quejas a Go. El archivo no identifica el plan.

---

## Mark · Estrellas y quejas reales

**Diapositivas 3 y 4.** Explica cómo cambia la pregunta al pasar de estrellas a texto. Apóyate en los apéndices A y C.

### Para abrir

Average ratings fell from 4.48 to 4.47 stars. That average includes short reviews and repeated phrases. To study complaints, we looked at longer reviews with 1 or 2 stars and read what they said.

### Qué señalar

En la 4, señala los dos denominadores. Antes, 32 de 27.251 (0,12 %). Después, 52 de 11.172 (0,47 %). La diferencia es de 0,35 puntos porcentuales. El intervalo del 95 % va de 0,22 a 0,48 puntos.

### Frase clave

The rate roughly quadrupled, but it stayed below half a percent. The effect was small, with phi of 0.034.

### Pase al siguiente

Henry, what happens if we keep the repeated reviews?

### Preguntas 3, 7, 9, 11 y 17

**Cruce 16 · ¿Cómo defendió Nessim la clasificación?**

The models agreed on most ad labels. We still lack an independent human check, so shared mistakes are possible.

**Cuidado.** El 0,55 % del piloto mide menciones. No restes 62 menos 52 para contar falsos positivos porque también se amplió la búsqueda.

---

## Henry · Agosto y la verificación

**Diapositivas 5 y 6.** Señala la caída de agosto, explica la regla y muestra ambas estimaciones. Usa el apéndice D si cuestionan el umbral.

### Para abrir

In August, 3,146 of 3,302 reviews shared repeated phrases. All 3,146 gave 1 star. We do not know who wrote them. We applied the same rule to every month and showed both results.

### Qué señalar

En la 5, el promedio de agosto pasa de 1,10 a 3,11 al filtrar. Quedan 156 reseñas. En la 6, al incluir las repetidas, suma 324 al numerador y 3.146 al denominador. El resultado cambia de 52/11.172 a 376/14.318.

### Frase clave

We independently reproduced the calculations from the original votes and data. That checks the arithmetic. It cannot tell us whether the reviews were genuine.

### Pase al siguiente

Nessim, what did people actually say about ads?

### Preguntas 2, 12, 13, 14 y 19

**Cruce 15 · ¿Por qué cambia la base de H2?**

H2 includes all star ratings that discuss ads in ChatGPT. It asks how many reviewers praised having no ads.

**Cuidado.** No digas que eran bots. Si preguntan por H5, aclara que el código se escribió con IA sin consultar el programa final de Mark, pero ya se conocían las cifras.

---

## Nessim · Qué significan las reseñas

**Diapositivas 7, 8 y 9.** Cambia de población explícitamente en cada lámina. Explica el método de clasificación con el apéndice B.

### Para abrir

Among reviews discussing ChatGPT ads, praise for having no ads fell from 81.25% to 47.47%. Some people would accept ads, so the rest were not all complaints.

### Qué señalar

En la 7, compara 299/368 con 75/158. En la 8, de 76 quejas posteriores, 11 dicen que pagan, 3 que no y 62 no lo aclaran. En la 9, entre 189 reseñas bajas al azar, 45 señalan errores de respuesta y otras 45 fallos de la app.

### Frase clave

We separated objections to ads from complaints about price or limits. That distinction matters because removing ads would not solve every problem.

### Pase al siguiente

Jaime, how could OpenAI test whether ads affect renewals?

### Preguntas 5, 6, 10, 15 y 16

**Cruce 8 · ¿Cómo aborda Mark las quejas anteriores?**

Some people may have reacted to the announcement. Ending the earlier period before it still gives a higher rate afterward.

**Cuidado.** Kappa de 0,94 mide acuerdo sobre anuncios. No equivale a 94 % de precisión. Gemini intervino en 331 reseñas con 407 diferencias entre códigos.

## Fuentes para repasar

`slides/presentacion.pptx` de H7 y sus notas. `analisis/resultados.md` del PR 11 para las tasas, los conteos, el acuerdo y las pruebas. `analisis/piloto-resultados.json` y `analisis/por-mes.csv` para estrellas y agosto. `analisis/repeticion.md` de H5 para la verificación. `DECISIONES.md` y `reporte/feedback-profesor.md` para los límites.

