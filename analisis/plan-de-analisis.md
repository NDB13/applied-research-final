# Plan de análisis

Se decide antes de ver los resultados de la clasificación, para no acomodar las pruebas a lo que salga. La forma de clasificar cambió después de las primeras 100, y el reporte lo dice. Si el profesor pide cambios, Jaime los anota en `DECISIONES.md`.

## Preparar

1. Unir los CSV de `clasificacion/` con `data/clave.csv` por `id`.
2. Medir 3 kappas por código, con las respuestas originales: Claude contra ChatGPT en las 1,105, y cada AI contra las 150 leídas a mano.
3. Armar `desacuerdos.csv` con las reseñas donde los AIs no coinciden, sin fecha ni estrellas. Una persona decide cada una (reglas en `research/esquema.md`).
4. Código final: lo leído a mano. Si no se leyó, lo que pusieron los 2 AIs cuando coinciden.
5. "Antes" es hasta el 8 de febrero de 2026. "Después", desde el 9.

## Pruebas

| Pregunta | Qué se compara | Prueba |
|---|---|---|
| **H1** | Quejas reales de anuncios (`complains`), sumando 1 a 551 y 952 a 1105, entre **todas** las reseñas de 1 y 2 estrellas: 27,251 antes y 11,172 después | Chi-square 2x2 |
| **H2** | `praises_none` entre las que hablan de anuncios en ChatGPT (sin `something_else`) | Chi-square 2x2 |
| **RQ1** | H1 con y sin las reseñas repetidas | Los 2 porcentajes, lado a lado. Con repetidas: las quejas de H1 más las 324, entre 14,318 |
| **Los que pagan (exploratoria)** | Cuántas quejas dicen que pagan | Conteo. Si son menos de 20, solo se describe |
| **De qué se quejan** | `complaint` en las 400 al azar, antes y después | Chi-square, uniendo categorías con pocos casos |

Con cada prueba van los conteos, el porcentaje, p y phi. Con tanta data casi todo sale significativo, así que lo que importa es el tamaño.

**Cuidado con H1:** las 1,105 no son una muestra pareja. Las que mencionan anuncios están todas (705) y las otras 400 son una muestra. Nunca se calcula un porcentaje sobre las 1,105 juntas.

**Las que se quitan del total de H1:** `complains` solo cuenta aquí si la reseña tiene 1 o 2 estrellas.

## Revisar que aguante

- H1 y H2 con los códigos de cada AI por separado. Si la conclusión cambia, se dice.
- Si `ads` da menos de .70 contra lo leído a mano, no se usan los códigos de los AIs para H1 y H2 y se avisa a Jaime.
- Sin las reseñas del 28 de febrero al 18 de marzo.
- Con "antes" hasta el 15 de enero, porque el 16 se avisó que venían los anuncios.
- Buscar en las 400 al azar si alguna habla de anuncios sin usar nuestras palabras clave.
- Solo con las 551 del plan, sin las 154 que se agregaron después.
- Con el límite de frases repetidas en 10 y en 50, en vez de 20.

## Comparar con otra app (M6)

Solo si H4 encuentra data que sirva. Se hace lo mismo en las 2 apps: mismas fechas, mismo mínimo de 5 palabras, misma regla para las repetidas y mismas palabras clave.

- Se compara **cuánto cambió** cada app, no cuál tiene más quejas.
- Es solo con palabras clave, así que se compara con nuestro conteo por palabras clave y no con lo leído a mano.
- Si la otra app también subió, lo de ChatGPT puede venir de otra cosa. Si no subió, la idea de los anuncios es más creíble, pero sigue sin ser prueba.
- Hay que decir en qué se diferencian las apps: usuarios, países y precio.

## Gráficos para el reporte

1. **El principal:** el porcentaje de quejas sobre anuncios antes, después y después con las repetidas.
2. Estrellas por mes, con agosto marcado. Ya hay una versión en `graficos/estrellas-por-mes.png`.
3. Qué dice la gente cuando menciona anuncios, antes y después.
4. De qué se queja la gente de verdad.
