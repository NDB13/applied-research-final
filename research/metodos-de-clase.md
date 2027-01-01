# Los métodos de la clase y dónde se ven en el proyecto

El proyecto es el cierre del semestre. Tiene que mostrar que sabemos usar lo que vimos, aplicado a un caso real. No se explica la teoría, porque el profesor ya la sabe: se ve usada.

**Cómo se usa esta tabla:** el reporte tiene que cubrir todas las filas marcadas con R, y los slides, las marcadas con S. Si una fila no se ve en la entrega, falta.

## El proceso de investigación

| Lo que vimos | Cómo lo usamos | Dónde |
|---|---|---|
| Síntoma contra problema de fondo | Síntoma: el promedio de estrellas casi no se movió. Problema: OpenAI no puede saber por sus estrellas si los anuncios le cuestan confianza | R S |
| Qué decisión depende de esto | Si cambiar algo de los anuncios, y qué mirar para saberlo | R S |
| Hipótesis que salen de una teoría | H1 y H2 salen de estudios sobre anuncios y sobre precio justo | R |
| Datos secundarios y cómo evaluarlos | Usamos data que ya existía, y revisarla fue lo que encontró las repetidas | R S |
| No quedarse con una sola fuente (triangular) | Estrellas, texto, otra app y casos de otras empresas | R S |

## Lo cualitativo

| Lo que vimos | Cómo lo usamos | Dónde |
|---|---|---|
| Observar sin interrumpir | Las reseñas se escribieron solas, nadie preguntó nada | R |
| Lo que se observa dice qué pasa, no por qué | Sabemos de qué se quejan, no qué los llevó a eso. Haría falta preguntarles | R S |
| Redes sociales y netnography | Leemos lo que la gente publica. Es análisis de contenido, no netnography completa, porque no entramos en una comunidad | R |
| Codificar y pasar de códigos a temas | 5 variables por reseña, y qué códigos salen juntos | R S |
| Emociones | La variable `emotion` | R S |
| Métodos mixtos | Leer y clasificar primero, contar y probar después | R S |

## Muestreo y medición

| Lo que vimos | Cómo lo usamos | Dónde |
|---|---|---|
| Población y marco de muestreo | Población: gente que reseña ChatGPT en Android. Marco: el dataset, que no las trae todas | R |
| Tipos de muestra | Todas las que mencionan anuncios, más 400 al azar repartidas por igual entre antes y después | R S |
| Representar bien vale más que tener muchas | Con más de 1 millón de reseñas el resultado salía mal hasta limpiarlo | R S |
| Autoselección y no respuesta | Escribe más quien está muy contento o muy molesto | R |
| Confiabilidad | Kappa entre 2 AIs, y el análisis repetido con otro código | R S |
| Validez | Que 2 AIs coincidan no prueba que tengan razón. Las palabras clave también atrapan a quien celebra que no hay anuncios | R |
| Error de medición | Estrellas contra lo que dice el texto | R S |

## Lo cuantitativo

| Lo que vimos | Cómo lo usamos | Dónde |
|---|---|---|
| Estadística descriptiva | Promedios, porcentajes y reseñas por mes | R S |
| Valores raros: revisarlos antes de quitarlos | Agosto de 2026. No lo borramos: mostramos el resultado con y sin | R S |
| Tablas cruzadas y chi-square | H1 y H2. El profesor pidió al menos una en el proyecto | R S |
| Intervalos de confianza y tamaño del efecto | Con tanta data casi todo es significativo, así que importa el tamaño | R S |
| Análisis de sentimiento y sus fallas | Estrellas, emoción, sarcasmo y reseñas repetidas que inflan el resultado | R S |
| Asociación no es causa | No decimos que los anuncios lo causaron | R S |
| Grupo de control | No tenemos uno. Claude sirve de comparación, y recomendamos un experimento con grupos al azar | R S |

## Ética y AI

| Lo que vimos | Cómo lo usamos | Dónde |
|---|---|---|
| Que algo sea público no es consentimiento | Quitamos usuarios y parafraseamos | R S |
| AI responsable | Decimos qué hizo cada AI y que ninguna persona comprobó la clasificación | R |
| Datos sintéticos | No usamos. Hacía falta lo que la gente escribió de verdad | R |
| Integridad | Se dice que ya habíamos visto un primer conteo cuando escribimos las hipótesis, y todo lo que cambió desde el plan | R |

## Cómo se comunica

| Lo que vimos | Cómo lo usamos | Dónde |
|---|---|---|
| La respuesta primero | El slide 2 y el primer párrafo del reporte | R S |
| Data, historia y visuales juntos | Cada slide tiene un gráfico o un dibujo que cuenta 1 cosa | S |
| Un slide principal que se recuerde | 0.12%, 0.47% y 2.63% juntos | S |
| El método, al apéndice | Fórmulas, tablas y pruebas extra | S |
| Un resultado en contra también es un hallazgo | El aumento es real pero muy pequeño, y lo decimos así | R S |

## Cómo usar las clases

**La dirección ya está decidida.** Las tablas de arriba dicen qué métodos usamos y dónde. Los 3 AIs leen las clases para aplicar eso mejor, no para proponer otro camino. Así nadie llega a una conclusión distinta.

- **Sí:** usar el ejemplo, el orden o el criterio que dio el profesor para mejorar lo que ya toca hacer.
- **No:** cambiar hipótesis, métodos, números, recomendaciones ni la historia.
- **Si una clase contradice algo del repo,** no lo cambies. Ponlo en 1 línea en tu pull request y Jaime decide.

### Dónde está cada cosa

Son 2 grupos de archivos: `Clase mes-día` (transcripción) y `Laminas Week N` (lo que proyectó). Empieza por la lámina, que es corta y ordenada, y usa la transcripción para los ejemplos.

| Tema | Archivos | Para qué nos sirve | Quién lo aplica |
|---|---|---|---|
| Problema, decisión e hipótesis | Clase 09-03, 09-08 · Laminas Week 1, 2 | Introducción y problema | Nessim |
| Ética, sesgos y datos secundarios | Clase 09-08, 09-15 · Laminas Week 2, 3 | Evaluar la data, ética y límites | Nessim |
| Cualitativo, codificar y mixtos | Clase 10-6, 10-13, 10-15, 10-20 · Laminas Week 4, 6, 7 | Explicar el método y los códigos | Nessim |
| Muestreo y error | Clase 10-27, 10-29 · Laminas Week 8, 9 | Justificar las 1,105 | Mark |
| Confiabilidad y validez | Clase 11-3, 11-5 · Laminas Week 10 | Explicar el kappa y sus límites | Mark |
| Descriptiva, valores raros y gráficos | Clase 11-17, 11-19 | Agosto, y cómo se hace un buen gráfico | Mark y Henry |
| Correlación, control y causa | Clase 11-24 | Comparación con Claude y experimento | Mark y Henry |
| Chi-square y sentimiento | Clase 12-1, 12-3 | H1, H2 y emociones | Mark |
| AI y datos sintéticos | Clase 12-15 | Cómo declaramos el uso de AI | Nessim |
| Redes sociales y netnography | Clase 12-17 | Qué puede y qué no puede decir una reseña | Nessim y Henry |
| Cómo presentar, y qué espera del proyecto | Clase 12-22 · Clase 11-10 (repaso del midterm) | Historia, slides y preguntas | Henry, y los 4 para practicar |

### Cómo se cita

- Solo cosas que de verdad estén en la transcripción, sin fecha de la clase y sin nombrar a otros estudiantes.
- En el pull request, di de qué archivo y minuto sale, para que Jaime lo confirme.

Las clases vienen en el ZIP que manda Jaime. Súbelo a tu AI.
