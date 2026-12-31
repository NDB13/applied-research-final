## Resumen
- Tarea: M3, medir cuánto coinciden los códigos de Mark y Nessim en las reseñas 1 a 100.
- Qué encontré: 4 de los 5 códigos pasan de .70. `pays` queda en .66, por 3 diferencias.
- El número más importante: `ads`, el que decide H1 y H2, da un kappa de .93. Sale de `python analisis/kappa.py analisis/clasificacion/mark.csv analisis/clasificacion/nessim.csv`.
- Cómo lo revisé: calculé el kappa con otro código, sin pandas, y da igual.
- Qué NO pude confirmar: que una persona llegue a los mismos códigos. Claude hizo 99 de las 100 de Mark y ChatGPT hizo las 100 de Nessim.
- Decisión que necesito de Jaime: las 4 del final.

# Resultado

Con las respuestas originales, antes de hablar las diferencias.

| Código | Coinciden | Kappa | Diferencias |
|---|---|---|---|
| `ads` | 96% | .93 | 4 |
| `pays` | 97% | **.66** | 3 |
| `complaint` | 98% | .96 | 2 |
| `emotion` | 94% | .88 | 6 |
| `action` | 97% | .89 | 3 |

**Por qué `pays` sale bajo si coinciden en 97:** casi todas dicen `not_said`, así que coincidir por suerte es muy fácil y cada diferencia pesa mucho. Este código solo se usa en la pregunta exploratoria.

**Qué mide este kappa:** cuánto coinciden 2 AIs distintos que no vieron las respuestas del otro. No mide si 2 personas coinciden. La única que leyó una persona es la 1, y ahí hay 3 de las 18 diferencias.

**Ojo:** antes de clasificar, Claude vio por error la fecha y las estrellas de las reseñas 1 a 4. De esas, solo la 1 tiene diferencias, y esa la leyó Mark.

# Las 18 diferencias

La última columna es una propuesta del AI de Mark. Falta que Mark y Nessim la acuerden.

| id | Código | Mark | Nessim | Propuesta | Por qué |
|---|---|---|---|---|---|
| 1 | `pays` | `no` | `not_said` | `not_said` | No dice si paga |
| 1 | `emotion` | `angry` | `worried` | `worried` | Habla de cuidar la privacidad |
| 1 | `action` | `leaves` | `none` | `none` | Se lo recomienda a otros, no dice que se va |
| 8 | `ads` | `praises_none` | `something_else` | `something_else` | Habla de la publicidad de otro AI |
| 15 | `emotion` | `happy` | `none` | `happy` | Dice que es buena |
| 19 | `emotion` | `happy` | `disappointed` | `happy` | Dice que es buena |
| 24 | `ads` | `something_else` | `complains` | `something_else` | Se queja de la suscripción. Los anuncios los menciona por VLC |
| 25 | `complaint` | `price_limits` | `app_broken` | `price_limits` | Casi todo es si vale lo que cuesta |
| 34 | `emotion` | `disappointed` | `none` | `none` | No usa palabras de emoción |
| 36 | `pays` | `no` | `not_said` | `not_said` | Solo dice que no pasó de la pantalla de pago |
| 43 | `pays` | `no` | `not_said` | `no` | Pide ver anuncios en vez de pagar |
| 43 | `emotion` | `angry` | `disappointed` | `angry` | Dice que le molesta |
| 44 | `action` | `none` | `asks_change` | `none` | Lo que pide no es sobre ChatGPT |
| 45 | `ads` | `praises_none` | `something_else` | `something_else` | Los anuncios son de otras apps |
| 46 | `action` | `none` | `asks_change` | `asks_change` | Pide que no dejen poner esos anuncios |
| 78 | `emotion` | `disappointed` | `angry` | `disappointed` | Dice que la están arruinando, sin insultos ni mayúsculas |
| 81 | `ads` | `complains` | `something_else` | `something_else` | Habla del AI en general, no de anuncios en ChatGPT |
| 81 | `complaint` | `other` | `privacy_trust` | `other` | Primero habla del planeta |

# Reglas que hay que aclarar en `esquema.md`

1. **`pays` = `no`:** solo si dice que no paga, que usa la versión gratis o que no quiere pagar. Que mencione límites o la pantalla de pago no alcanza.
2. **Anuncios de otras apps:** van como `something_else`, aunque ChatGPT salga ganando en la comparación.
3. **Promociones de Plus dentro de la app:** el esquema no dice qué hacer si alguien las llama "ads". Propongo `something_else`, porque no son los anuncios que empezaron en febrero.

# Decisiones para Jaime

1. **Lectura a mano.** El plan y `DECISIONES.md` dicen que lo que decide H1 y H2 lo leen personas, y ya no es así. Propongo que cada uno de los 4 lea 25 reseñas sin ver los códigos y que se mida el kappa contra el AI. Así el reporte puede decir con verdad que se comprobó con personas. Si no se hace, el reporte tiene que decir que todo lo clasificó un AI.
2. **`pays`.** El plan promete aclarar la definición y repetir si algo da menos de .70. Propongo repetir solo ese código, los 2, en las reseñas 101 a 150.
3. **Las 3 reglas de arriba.** Conviene aprobarlas antes de ver los resultados.
4. **Las 324 repetidas de RQ1**, que sigue pendiente de M1.
