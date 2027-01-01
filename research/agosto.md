## Resumen
- Tarea: H1 de Henry. Investigar la ola de reseñas de una estrella del 3 al 21 de agosto de 2026.
- Qué encontré: hay frases que se combinan como una plantilla. Ninguna de las fuentes consultadas explica quién las produjo ni cómo llegaron a la base.
- Dato clave: 2.003 de 3.146 reseñas marcadas (63,7 %) ya estaban fechadas antes del anuncio de expansión publicitaria del 11 de agosto. Fuente: Kaggle, versión 814.
- Cómo lo revisé: repetí el conteo desde el archivo original, lo contrasté con el piloto, hice 27 búsquedas y abrí cada enlace dos veces. La segunda lectura fue para comprobar la cita.
- Qué NO pude confirmar: si el patrón se originó en Google Play o al recopilar los datos, si hubo coordinación o si alguna persona vio anuncios.
- Decisión que necesito de Jaime: ninguna. Mantener los resultados con y sin repetidas según lo acordado.

## Qué pasó en la muestra

El máximo fue el **6 de agosto**, con **912** reseñas marcadas. El 11, OpenAI anunció que los anuncios ya habían llegado al Reino Unido, México, Brasil, Japón y Corea del Sur. Para entonces, 209 de las 324 reseñas marcadas que mencionaban publicidad ya tenían fecha anterior al anuncio. La publicación no precisa cuándo empezó a ver publicidad cada usuario. Tampoco sabemos su país. Por eso, la fecha del anuncio por sí sola no explica el inicio de la ola.

| Fechas de agosto, inclusive | Marcadas | De ellas, con mención de anuncios |
|---|---:|---:|
| 3 al 10 | 2.003 | 209 |
| 11 al 21 | 1.143 | 115 |
| Total | 3.146 | 324 |

Las 3.146 tenían una estrella, pero había **2.325 textos distintos** al pasar a minúsculas. La regla detecta frases compartidas dentro de reseñas diferentes. Por ejemplo, 293 contenían la misma frase sobre la dificultad de reportar un fallo. Las 324 que mencionaban anuncios compartían «there are too many ads to make it usable», con diez variantes de la frase completa. En conjunto, el patrón es compatible con una plantilla. No identifica a los autores ni demuestra automatización.

## Qué dicen las fuentes

| Qué dice | Fuente | Frase exacta | ¿Explica las reseñas? |
|---|---|---|---|
| El 3 de agosto hubo críticas a un viaje de creadores organizado por OpenAI. | [TechCrunch, 3 de agosto](https://techcrunch.com/2026/08/03/influencers-draw-backlash-for-attending-openais-first-luxury-trip/?trk=article-ssr-frontend-pulse_little-text-block) | «OpenAI’s first-ever influencer brand trip is sparking online backlash» | No. Coincide con el primer día, pero el artículo no vincula las críticas con textos repetidos en Android. |
| OpenAI comunicó la expansión de anuncios a cinco mercados. | [OpenAI, actualización del 11 de agosto](https://openai.com/index/testing-ads-in-chatgpt/) | «ChatGPT Ads has now launched in the United Kingdom» | No explica por sí sola el inicio. El pico es anterior y el aviso describe un despliegue ya realizado. |
| En agosto seguía circulando un boicot que promovía cancelar suscripciones. | [iTechGuides, 18 de agosto](https://www.itechguides.com/quitgpt-is-going-viral-but-how-many-people-are-really-cancelling-chatgpt/) | «QuitGPT is a real boycott campaign urging people to cancel ChatGPT subscriptions» | No. La cobertura no acredita una campaña de reseñas con esas frases. |
| La propia campaña había pedido escribir reseñas negativas en marzo. | [QuitGPT, 11 de marzo](https://quitgpt.substack.com/p/week-4-update-were-winning) | «Leave a negative review of ChatGPT on the appstore.» | Es un antecedente. El llamado no especifica Google Play, no proporciona las frases halladas ni fija una acción en agosto. |
| Hubo otro aumento de valoraciones negativas tras el acuerdo con el Pentágono. | [TechCrunch, 2 de marzo](https://techcrunch.com/2026/03/02/chatgpt-uninstalls-surged-by-295-after-dod-deal/) | «1-star reviews for ChatGPT surged 775% on Saturday» | No. El artículo describe un episodio anterior. No se puede trasladar ese aumento a agosto. |
| Google prohíbe manipular las valoraciones. | [Google Play, política para desarrolladores](https://support.google.com/googleplay/android-developer/answer/9898684?hl=en) | «We prohibit any manipulation of ratings, reviews, or install counts.» | No. La política no documenta una infracción concreta ni una retirada de reseñas de ChatGPT. |

## Cómo repetir la comprobación

Usé el archivo chatgpt_reviews.csv de Ashish Kumar, ChatGPT reviews (daily updated), Kaggle, versión 814, licencia CC BY-NC-SA 4.0. La fuente está en `data/README.md`. No se incluyen perfiles, identificadores ni archivos de reseñas.

1. Conservar la primera fila de cada reviewId, quitar textos vacíos y seleccionar agosto de 2026 según at, sin convertir la zona horaria. Quedan 3.302 reseñas de cualquier longitud.
2. Aplicar la regla de `analisis/piloto.py`: pasar a minúsculas, separar por espacios después de punto, interrogación o exclamación y conservar frases de cinco palabras o más. Contar cada frase una vez por reseña. Marcar una reseña si alguna frase aparece en al menos 20 reseñas del mes.
3. Contar por día y estrellas. Para la publicidad, usar las palabras del piloto original (ads, advert, adverts, advertisement, advertisements, advertising y sponsored). Contar por separado la secuencia textual sobre anuncios. Ambas vías dan 324.
4. Comparar con `analisis/piloto-resultados.json` y `analisis/verificacion.md`. Coinciden el total mensual, las marcadas, las de una estrella dentro de las marcadas y las menciones. El desglose diario es propio de H1.

## Qué cambia para el estudio

Las marcadas son el 95,3 % de las reseñas de agosto que contiene el archivo. Solo hay registros en 14 días del mes. Tras retirar las marcadas quedan 156 reseñas de cualquier longitud. No podemos estimar con ellas qué pensaban todos los usuarios en agosto ni interpretar un día sin datos como un día sin quejas.

En el periodo posterior completo, con el filtro de cinco palabras, las menciones de anuncios entre reseñas bajas pasan de 62/11.172 (0,55 %) sin repetidas a 386/14.318 (2,70 %) al incluirlas. La diferencia son exactamente 324 menciones y 3.146 reseñas bajas, según el piloto. Conviene mostrar ambos resultados y hablar de menciones hasta completar la clasificación.

## Registro de búsquedas

Consultas independientes. Las fechas escritas en una consulta no garantizan que el buscador devuelva publicaciones del periodo. Para la tabla usé las fechas de las páginas originales.

1. `"there are too many ads to make it usable" "ChatGPT"`
2. `"there are too many ads to make it usable" google play reviews`
3. `ChatGPT "review bombing" "August 2026" Google Play`
4. `"ChatGPT" "one-star reviews" August 2026 boycott Android`
5. `site:reddit.com ChatGPT August 2026 leave 1 star Play Store protest`
6. `site:community.openai.com ChatGPT August 2026 spam reviews Android Play Store`
7. `site:kaggle.com ashishkumarak chatgpt reviews fake duplicate August 2026`
8. `ChatGPT August 2026 Google Play negative ratings spike fake reviews bots`
9. `ChatGPT agosto 2026 campaña reseñas una estrella Google Play boicot`
10. `"ChatGPT" "August 3, 2026" backlash app changes OpenAI`
11. `site:openai.com ChatGPT August 2026 ads rollout August 2026`
12. `site:status.openai.com ChatGPT August 2026 August 3 Android errors`
13. `site:help.openai.com ChatGPT release notes August 2026 August 12`
14. `ChatGPT boycott August 2026 OpenAI cancel campaign August 3 21 after:2026-08-01 before:2026-08-23`
15. `site:reddit.com/r/ChatGPT "ads" after:2026-08-02 before:2026-08-22 android`
16. `site:support.google.com/googleplay fake reviews repetitive reviews policy ratings`
17. `"ChatGPT" "review bomb" Play Store August 2026 after:2026-08-01 before:2026-09-01`
18. `"ChatGPT" "1 star" August 2026 site:reddit.com after:2026-08-01 before:2026-08-23`
19. `"there is no way to report a bug from inside the app" "ChatGPT"`
20. `"the reviews here do not match my experience at all" "ChatGPT"`
21. `"it eats the battery like crazy" "will change the rating once it is fixed" ChatGPT`
22. `"August 6, 2026" ChatGPT Android Google Play 1 star ratings spam OpenAI`
23. `"ChatGPT" "August 2026" kaggle synthetic reviews data poisoning Google Play dataset github`
24. `"QuitGPT" "one star" Play Store August 2026 instructions leave review`
25. `site:quitgpt.substack.com "August" "2026" review ChatGPT August boycott negative reviews`
26. `site:quitgpt.org August 2026 Google Play leave review template ChatGPT one star`
27. `"QuitGPT" "there are too many ads" reviews Play store campaign August`

