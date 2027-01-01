## Resumen
- Tarea: H4 de Henry. Buscar una app de IA sin anuncios para comparar con ChatGPT.
- Qué encontré: ninguna de las fuentes revisadas cubre el periodo completo para una app comparable.
- Dato clave: las 2.558 reseñas de Claude en la base de Khairan7 son de octubre de 2026. No hay un «antes».
- Cómo lo revisé: volví a descargar tres archivos de Kaggle, comprobé que eran idénticos y repetí el conteo de identificadores únicos y las fechas extremas. Volví a abrir Mendeley y la declaración de Anthropic.
- Qué NO pude confirmar: la cobertura diaria de Mendeley ni la exposición individual a anuncios. La búsqueda no descarta que exista otra fuente.
- Decisión de Jaime: recomiendo dejar M6 fuera y explicar en el informe que falta una comparación externa.

## Qué necesitaba Mark

Según [el plan](../analisis/plan-de-analisis.md) y [el corte de la muestra](README.md), necesitamos reseñas de Google Play desde el 1 de enero de 2025 hasta el 23 de diciembre de 2026, con texto, estrellas y fecha. El corte entre antes y después es el 9 de febrero de 2026. Hay que poder aplicar las mismas palabras clave, el mínimo de cinco palabras y la misma regla de repetición.

Elegí Claude porque [Anthropic declaró el 4 de febrero de 2026](https://www.anthropic.com/news/claude-is-a-space-to-think) que mantendría el chat sin anuncios. Eso documenta la política del producto. No permite saber qué vio cada usuario.

## Fuentes comprobadas

Los enlaces de Kaggle descargan archivos ZIP. Las cifras son de Claude antes de aplicar los filtros del estudio. Las licencias son las declaradas por los autores.

| Fuente y archivo | App | Fechas de las reseñas | Reseñas | Licencia | ¿Anuncios en el chat? | ¿Sirve para M6? |
|---|---|---|---:|---|---|---|
| [Bagush](https://www.kaggle.com/api/v1/datasets/download/bagush/claude-mobile-app-reviews-google-play) · Claude.csv | Claude | 23 dic 2024 a 22 jun 2025 | 3.893 | MIT | Sin anuncios según Anthropic | No, solo antes |
| Bagush, mismo enlace · Claude_v2.csv | Claude | 23 jul a 22 dic 2025 | 5.977 | MIT | Misma política | No, solo antes |
| [Neevvv](https://www.kaggle.com/api/v1/datasets/download/neevvv/global-ai-assistant-reviews-dataset-20232026) · google_play_reviews.csv | Claude | 19 jun a 6 jul 2026 | 3.000 | CC BY 4.0 | Misma política | No, solo después |
| [Khairan7](https://www.kaggle.com/api/v1/datasets/download/khairan7/generative-ai-assistants-mobile-benchmark-2026) · ai_chatbot_reviews_october_2026.csv | Claude | 1 a 31 oct 2026 | 2.558 | MIT | Misma política | No, solo después |
| [Mendeley Data, versión 1](https://data.mendeley.com/datasets/dnkdxxdpzk/1) | Claude | Inicio sin confirmar. El [equipo](revision.md) indica fin en nov 2025 | 10.000 según la ficha | CC BY 4.0 | Misma política | No. Incluso la publicación del 22 oct 2026 precede al cierre del estudio |

## Cómo comprobarlo y qué cambia

En Bagush y Khairan7 conté valores distintos de `reviewId` y tomé el mínimo y máximo de `at`. En Neevvv usé `review_id` y `review_date`. En los archivos con varias apps agrupé por app antes de contar. Gemini y Copilot tampoco llegan a diciembre en esas dos bases. Mendeley declara 10.000 por app en inglés de la tienda estadounidense. No usé la fecha de publicación como fecha de reseña.

Unir las bases dejaría sin observaciones el lanzamiento de febrero y cambiaría la fuente justo al comparar los periodos. Además, la muestra de ChatGPT no identifica el país y las apps pueden diferir en usuarios y precios. No se podría separar un cambio de opinión de un cambio de muestra.

Podemos mostrar cuánto varía la frecuencia de menciones en ChatGPT al incluir las repetidas. Queda abierta otra pregunta: si también subieron las menciones en una app sin anuncios. Sin esa comparación, el estudio describe una asociación temporal y no demuestra causalidad.
