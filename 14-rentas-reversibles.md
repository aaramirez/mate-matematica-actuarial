---
titulo: "Rentas reversibles"
curso: "Matemática actuarial"
posicion: "Capítulo 14 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Rentas reversibles

*Si Emilia muere antes que Esteban, ¿cuánto cuesta hoy asegurarle a él 12 000 dólares al año por el resto de su vida? Es una **renta reversible** (*reversionary annuity*): no se paga mientras viven los dos ni cuando muere Esteban primero; empieza el día en que muere Emilia y dura lo que dure Esteban. Con la SULT al 5 %, su valor actual actuarial es **ä₃₅|₃₈ = ä₃₈ − ä₃₅:₃₈ = 18,677659 − 18,090002 ≈ 0,587658**, es decir, **7 051,89 dólares** por 12 000 al año; con una prima anual de **389,82 dólares** mientras vivan los dos. La pareja de los padres de Emilia, Ramón (65) y Alicia (60), muestra la **pensión de sobreviviente**: reversión del 60 % de 12 000, 18 217,89 dólares extra sobre una renta de 162 597,48. El capítulo demuestra la fórmula básica, la ve como un **seguro de muerte** sobre uno que compra una renta para el otro, le pone términos ciertos (temporal, diferida, garantizada), la ubica entre las contingencias simples y compuestas y calcula primas y reservas, que saltan de 3 788,12 a 208 328,87 dólares al décimo año si muere el titular.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) una renta dependía de una vida, y en el [cap. 12](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html), de dos a la vez: la **conjunta** paga mientras viven las dos y la del **último sobreviviente** mientras vive alguna. Falta una tercera pregunta, la más frecuente en pensiones: *¿quién cobra después de quién?* Una **renta reversible** (*reversionary annuity*) empieza a pagarse a una persona $(y)$ en el momento en que muere otra $(x)$, y sigue mientras $(y)$ viva. Su valor depende del **orden** de las muertes y no solo de cuántas ocurrieron, y es la matemática de la **pensión de sobreviviente** (*survivor's pension*): el pago pasa de un titular a su cónyuge.

**Observación 14.1** (El caso de Emilia). **Emilia Tobar** (ficticia) cumple **35 años el 1 de marzo de 2028** y entra a **Seguros Ejemplo**. Su pareja, **Esteban Lugo** (38). Emilia quiere que, si ella muere primero, él reciba **12 000 dólares al año por adelantado mientras viva**. Esa promesa es una renta reversible con $x=35$ (quien muere) y $y=38$ (quien cobra). Los padres de Emilia, **Ramón Tobar (65)** y **Alicia Tobar (60)**, son la pareja de la pensión de sobreviviente: Ramón cobra una pensión y, si muere antes, parte de ella pasa a Alicia. Todo se calcula con la SULT (*Standard Ultimate Life Table*, tabla de vida última estándar de la Society of Actuaries, la de los seguros del curso, [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)), la tasa técnica del 5 % y vidas independientes, y en dólares.

> **Imagínalo así.** Un paraguas que se abre solo si llueve y solo sirve si hay alguien debajo. «Llueve» es que muera $x$; «alguien debajo» es que $y$ siga vivo. Mientras no llueva, el paraguas no cuesta nada que se vea, pero hay que comprarlo hoy: su precio es lo que se espera pagar, ponderado por la probabilidad de que llueva y por la de que haya alguien que lo use.

## La función básica: aₓ|ᵧ = aᵧ − aₓᵧ

Sean $T_x$ y $T_y$ las vidas futuras, independientes (cap. 4 y [cap. 12](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html)), $K_x=\lfloor T_x\rfloor$ y $K_y=\lfloor T_y\rfloor$ sus años completos, $v=(1+i)^{-1}$ y $d=iv$.

**Definición 14.2** (renta reversible). La **renta reversible anticipada** (*reversionary annuity-due*) de 1 al año paga 1 a $(y)$ en cada instante $k=1,2,\dots$ (el inicio del año $k+1$) en que $(x)$ ya murió y $(y)$ vive. Como $T_x<k$ equivale a $K_x<k$ y $T_y\ge k$ a $K_y\ge k$ (los empates tienen probabilidad cero), su valor actual es

$$
Y_{x|y}=\sum_{k=1}^{\infty}v^k\,\mathbf 1_{\{T_x<k\le T_y\}}=\sum_{k=K_x+1}^{K_y}v^k=\begin{cases}\ddot a_{\overline{K_y+1}|}-\ddot a_{\overline{K_x+1}|}&\text{si }K_y>K_x,\\[2pt] 0&\text{en otro caso.}\end{cases}\tag{14.1}
$$

Su valor actual actuarial (VAA, *expected present value*, EPV) se escribe $\ddot a_{x|y}=E[Y_{x|y}]$.

La segunda forma de [(14.1)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-Y) es la más útil para simular: dos vidas, una resta de rentas ciertas. La figura muestra, en el plano de las dos vidas, dónde existe el pago del instante $k$.

*Diagrama: **El plano de las dos vidas.** En el eje horizontal, el año de la muerte de $x$; en el vertical, el de $y$. El pago del instante $k$ existe en el rectángulo con $T_x$ entre 0 y $k$ y $T_y$ mayor que $k$, que cae por completo encima de la diagonal (los casos en que $x$ muere antes). Se dibujan los de $k=10$, 20 y 30 y un ejemplo en que $x$ muere en el año 25 y $y$ en el 33: se pagan los años 26 a 33. Con Emilia y Esteban, $P(T_x<T_y)=0{,}4149$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-1))

**Teorema 14.3** (la función básica). Con la renta conjunta $\ddot a_{xy}=\sum_{k\ge0}v^k\,{}_kp_{xy}$ (cap. 12),

$$
\ddot a_{x|y}=\ddot a_y-\ddot a_{xy}.\tag{14.2}
$$

**Demostración · [Teorema 14.3](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#mact14-basica).** Para cada $k\ge1$, si $y$ vive en $k$ ($T_y\ge k$), o bien $x$ ya murió ($T_x<k$) o bien sigue vivo ($T_x\ge k$), y no hay otra opción. Por eso $\mathbf 1_{\{T_x<k\le T_y\}}=\mathbf 1_{\{k\le T_y\}}-\mathbf 1_{\{k\le T_x\wedge T_y\}}$, y como el término $k=0$ de las dos rentas es 1 (ambas viven en el origen), se cancela. Se toma la esperanza: $E[\mathbf 1_{\{k\le T_y\}}]={}_kp_y$ y $E[\mathbf 1_{\{k\le T_x\wedge T_y\}}]={}_kp_{xy}$. Entonces $\ddot a_{x|y}=\sum_{k\ge1}v^k({}_kp_y-{}_kp_{xy})=\ddot a_y-\ddot a_{xy}$. $\blacksquare$

∎

Dos observaciones. La identidad se obtuvo sin usar independencia: vale para cualquier par de vidas, con tal de que $\ddot a_{xy}$ se defina como la renta que paga mientras viven las dos; la independencia solo entra al calcular ${}_kp_{xy}={}_kp_x\,{}_kp_y$. Y la anticipada y la vencida **coinciden**: $a_{x|y}=a_y-a_{xy}=(\ddot a_y-1)-(\ddot a_{xy}-1)=\ddot a_{x|y}$, porque en el instante 0 viven los dos y no se paga nada. Por eso el temario escribe $a_{x|y}$ y aquí se usa $\ddot a_{x|y}$ sin distinguir.

*Diagrama: **La renta reversible de Emilia y Esteban en una línea de tiempo.** Eje en años desde el 1-3-2028. Hacia arriba, el pago de 12 000 al año para Esteban: la altura de cada barra es la probabilidad de que ese pago exista (que Emilia ya haya muerto y Esteban viva): 0,005 en el año 10, 0,017 en el 20, 0,116 en el 40 y un máximo de 0,195 en el año 51. Hacia abajo, la prima anual de 389,82 mientras viven los dos, con su probabilidad (1 al inicio, 0,689 en el año 40).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-2))

Con la SULT, $\ddot a_{35}=18{,}972774$, $\ddot a_{38}=18{,}677659$ y $\ddot a_{35:38}=18{,}090002$ (cap. 12), así que la renta reversible de Emilia para Esteban es

$$
\ddot a_{35|38}=18{,}677659-18{,}090002\approx0{,}587658,\qquad 12\,000\,\ddot a_{35|38}=\mathbf{7\,051{,}89}\ \text{dólares.}\tag{14.3}
$$

Es poco porque exige dos cosas improbables a la vez: que Emilia muera primero (probabilidad 0,4149) y que lo haga con tiempo suficiente para que quede mucha renta por pagar. Si se invierten los papeles, la renta de Emilia desde la muerte de Esteban vale $\ddot a_{38|35}=0{,}882772$, o 10 593,26 dólares con 12 000: más cara, porque Emilia es más joven, vivirá más y es más probable (0,5851) que Esteban muera primero. Las dos juntas suman $\ddot a_{35|38}+\ddot a_{38|35}=1{,}470430=\ddot a_{\overline{35:38}}-\ddot a_{35:38}$: la renta que se cobra mientras vive **exactamente uno** de los dos (ejercicio 7).

*Diagrama: **Cómo se calcula una renta reversible.** Cuatro pasos como en una renta de una vida: el flujo (1 en cada instante $k$), la probabilidad de que el pago exista (${}_kp_y(1-{}_kp_x)$: $x$ ya murió y $y$ vive), el descuento $v^k$ y la suma. En el año 20, con Emilia y Esteban: ${}_{20}p_{38}=0{,}977495$, ${}_{20}p_{35}=0{,}982818$, el pago existe con probabilidad 0,016795, $v^{20}=0{,}376889$ y el término vale 0,006330. A la derecha, la otra ruta: $\ddot a_{38}-\ddot a_{35:38}$ da el mismo 0,587658.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-3))

> **Laboratorio interactivo: Pensión de sobreviviente: mueve las edades de los cónyuges y mira el costo de la renta reversible**
>
> Con los deslizadores de edad del titular $x$ y del sobreviviente $y$ (de 25 a 90 años), de porcentaje que se revierte (de 10 a 100 %) y de tasa técnica (3 a 7 %), el laboratorio calcula el costo de revertir 12 000 dólares al año con la fórmula básica, dibuja ese costo según la edad de $y$ (con $x$ fija) y según la de $x$ (con $y$ fija) y muestra la probabilidad de que $x$ muera primero. El botón «El caso de Emilia y Esteban» pone 35, 38, 100 % y 5 %: 0,587658 y 7 051,89 dólares; el de Ramón y Alicia pone 65, 60 y 60 %. ¿Por qué baja el costo al subir la edad de $y$ y sube al subir la de $x$? ¿Qué pasa cuando los dos tienen la misma edad? ¿Cuánto encarece la reversión a una renta propia de $x$?
>
> La renta es de 12 000 dólares al año por adelantado, para el sobreviviente desde la muerte del titular, y se calcula con la SULT exacta, vidas independientes: costo = 12 000 × porcentaje × (ä_y − ä_xy). «Hoy» es el 1 de marzo de 2028.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-lab-1

El mapa de calor ordena los valores de $\ddot a_{x|y}$ para varias parejas.

*Diagrama: **Valor de la renta reversible por 1 dólar al año, según las edades.** Filas: edad de $x$ (35, 45, 55, 65, 75); columnas: edad de $y$ (38, 45, 55, 60, 65, 75). Va de 0,04 (titular de 35 y sobreviviente de 75) a 8,41 (titular de 75 y sobreviviente de 38). Están marcados Emilia y Esteban (0,5877) y Ramón y Alicia (2,5303).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-4))

**Ramón y Alicia: la pensión de sobreviviente.** Con $x=65$ (Ramón) e $y=60$ (Alicia), $\ddot a_{60}=14{,}904074$, $\ddot a_{60:65}=12{,}373812$ y $\ddot a_{65|60}=2{,}530262$: una reversión de 12 000 al año cuesta 30 363,15 dólares, mucho más que la de Emilia porque Ramón es más viejo (probabilidad 0,6409 de que muera antes que Alicia) y Alicia es más joven. En la práctica la pensión se revierte en parte. Si Ramón cobra 12 000 al año mientras viva y Alicia $r\cdot12\,000$ desde su muerte, el valor de toda la promesa es $12\,000\,(\ddot a_x+r\,\ddot a_{x|y})$, lineal en $r$:

*Diagrama: **Cuánto cuesta revertir.** Con 12 000 al año: a la izquierda, Ramón (65) con reversión a Alicia (60) sobre una renta de 162 597,48: 15 181,57 con 50 %, 18 217,89 con 60 %, 20 242,10 con 2/3 y 30 363,15 con 100 % (de 9,3 a 18,7 %). A la derecha, Emilia (35) con reversión a Esteban (38) sobre 227 673,28: de 3 525,95 a 7 051,89 (de 1,5 a 3,1 %).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-5))

Con el 60 %, la renta de Ramón con reversión a Alicia cuesta $12\,000\,(13{,}549790+0{,}6\times2{,}530262)=180\,815{,}37$ dólares contra 162 597,48 sin reversión: 18 217,89 más, el 11,2 %. Ese sobreprecio es lo que la pareja paga por la tranquilidad de Alicia. Cuanto mayor es el titular y más joven el beneficiario, más cara es la reversión; con un titular joven y un cónyuge mayor es casi gratis.

*Diagrama: **ä₃₅|₃₈ = ä₃₈ − ä₃₅:₃₈ en barras.** Arriba, una barra por año $k$: su altura total es $v^k\,{}_kp_{38}$, el pago de Esteban llevado a hoy; la parte de abajo ($v^k\,{}_kp_{35}\,{}_kp_{38}$) es lo que se cobra mientras Emilia también vive y la de arriba, lo que se cobra cuando ya murió: casi nada al principio. Abajo, la suma acumulada de la parte reversible: sube de 0 a 0,5877, la diferencia entre las rentas de 18,6777 y 18,0900 (el 3,1 % de la renta de Esteban).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-6))

> **Laboratorio interactivo: aₓ|ᵧ = aᵧ − aₓᵧ en barras: mira la renta reversible como la renta de y menos la renta conjunta**
>
> Con los deslizadores de edad de $x$ y de $y$ (25 a 90) y de tasa técnica (3 a 7 %), el laboratorio dibuja, año a año, el pago de $y$ partido en la parte que se cobra mientras $x$ vive (renta conjunta) y la que se cobra cuando $x$ ya murió (renta reversible), y las tres rentas en barras. La lectura comprueba $\ddot a_{x|y}=\ddot a_y-\ddot a_{xy}$ con seis decimales. El botón «El caso de Emilia y Esteban» pone 35, 38 y 5 %; el otro, 65 y 60. ¿En qué años pesa más la parte reversible? ¿Qué pasa con ella si $x$ es mucho más joven que $y$? ¿Y si es mucho mayor?
>
> Cada barra del primer gráfico es un año k = 0, 1, 2, …: su altura total es v^k · _kp_y, el valor actual del pago de 1 de la renta de y; la parte de abajo, v^k · _kp_x · _kp_y, es el pago que existe solo si x también vive. La diferencia es el pago que existe solo si x ya murió.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-lab-2

**Renta fraccionada y continua.** Los mismos argumentos dan $\bar a_{x|y}=\bar a_y-\bar a_{xy}=\int_0^\infty v^t\,({}_tp_y-{}_tp_{xy})\,dt=0{,}587690$ y $\ddot a^{(m)}_{x|y}=\ddot a^{(m)}_y-\ddot a^{(m)}_{xy}$. Con Woolhouse ([cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html)) la fraccionada se obtiene sin probabilidades fraccionarias, y la corrección es más sencilla que la de una vida:

**Proposición 14.4** (Woolhouse para la reversible)

$$
\ddot a^{(m)}_{x|y}\approx\ddot a_{x|y}+\frac{m^2-1}{12m^2}\,\mu_x.\tag{14.4}
$$

**Demostración · [Proposición 14.4](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#mact14-wool).** Se aplica Woolhouse de dos términos a $\ddot a_y$ y a $\ddot a_{xy}$, cuyas fuerzas de mortalidad son $\mu_y$ y $\mu_{xy}=\mu_x+\mu_y$ (cap. 12): $\ddot a^{(m)}_y\approx\ddot a_y-\frac{m-1}{2m}-\frac{m^2-1}{12m^2}(\mu_y+\delta)$ y $\ddot a^{(m)}_{xy}\approx\ddot a_{xy}-\frac{m-1}{2m}-\frac{m^2-1}{12m^2}(\mu_x+\mu_y+\delta)$. Al restar, el adelanto medio $\frac{m-1}{2m}$ y el término de $\delta$ se cancelan y queda $\frac{m^2-1}{12m^2}\bigl[(\mu_x+\mu_y+\delta)-(\mu_y+\delta)\bigr]=\frac{m^2-1}{12m^2}\mu_x$. $\blacksquare$

∎

Pagar por mes casi no cambia una reversible: el retraso de los pagos que perjudica a la renta de $y$ perjudica igual a la conjunta, y el que queda es la corrección de $\mu_x$, minúscula. Con $m=12$: $0{,}587658+0{,}082755\times0{,}000382=0{,}587689$, idéntico al exacto, y 12 000 al año por mes valen 7 052,27 dólares contra 7 051,89 por año.

**Observación 14.5** (una resta amplifica el error). En el cap. 12 la pareja se sustituyó por una sola vida de **edad equivalente** (Gompertz, 42,56 años para Emilia y Esteban), con error de solo 0,312 % en $\ddot a_{xy}$. Pero $\ddot a_{x|y}$ se obtiene **restando** dos números casi iguales: $\ddot a_{38}-\ddot a_{42{,}56}=18{,}677659-18{,}146492=0{,}531167$, un error de $-9{,}6\,\%$ sobre 0,587658 (con la pareja de los padres, $-0{,}9\,\%$). La aproximación sirve para las rentas conjuntas y se debe evitar para las reversibles de pocos años de diferencia.

## La renta reversible como seguro de muerte

La definición dice cuándo se paga cada cuota; otra manera de verla es mirar **el día en que muere $x$**. Ese día, si $y$ vive, empieza para $y$ una renta vitalicia $\ddot a_{y+K_x+1}$: es un **seguro de muerte sobre $x$ cuya suma asegurada es una renta**.

**Teorema 14.6** (la reversible como seguro de muerte). Con ${}_{k|}q_x={}_kp_x\,q_{x+k}$ (la probabilidad de que $x$ muera en el año $k+1$),

$$
\ddot a_{x|y}=\sum_{k=0}^{\infty}v^{k+1}\;{}_{k|}q_x\;{}_{k+1}p_y\;\ddot a_{y+k+1}.\tag{14.5}
$$

**Demostración · [Teorema 14.6](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#mact14-seguro).** Se condiciona a la muerte de $x$: $Y_{x|y}=\sum_{k\ge0}\mathbf 1_{\{K_x=k\}}\sum_{j\ge0}v^{k+1+j}\,\mathbf 1_{\{T_y\ge k+1+j\}}$, porque si $K_x=k$ los pagos son en $k+1,k+2,\dots$ mientras $y$ viva. Por independencia, $E[\mathbf 1_{\{K_x=k\}}\mathbf 1_{\{T_y\ge k+1+j\}}]={}_{k|}q_x\,{}_{k+1+j}p_y={}_{k|}q_x\,{}_{k+1}p_y\,{}_jp_{y+k+1}$. Sumando sobre $j$, $\sum_jv^j\,{}_jp_{y+k+1}=\ddot a_{y+k+1}$, y queda [(14.5)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-seguro). $\blacksquare$

∎

Cada sumando tiene tres piezas, como un seguro de muerte común del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html): el descuento $v^{k+1}$ al final del año de la muerte, la probabilidad ${}_{k|}q_x$ de que ocurra y una **suma asegurada que no es fija**: es ${}_{k+1}p_y\,\ddot a_{y+k+1}$, el valor de la renta del sobreviviente en ese momento (y es cero si $y$ ya murió). Con Emilia y Esteban:

| año de la muerte de Emilia | P(muere ese año) | P(Esteban vive) | renta que compra, $\ddot a_{38+k+1}$ | aporte |
|---|---|---|---|---|
| 5 | 0,000492 | 0,997346 | 18,0895 | 0,006962 |
| 10 | 0,000707 | 0,993469 | 17,3607 | 0,007487 |
| 20 | 0,001770 | 0,977495 | 15,3901 | 0,010034 |
| 30 | 0,005050 | 0,932344 | 12,6456 | 0,013777 |
| 40 | 0,014305 | 0,804622 | 9,2598 | 0,015140 |

La columna «aporte» incluye el descuento. Sumada sobre los 82 años posibles da $0{,}587658$, idéntico al de la fórmula básica: dos rutas distintas al mismo número. El año que más aporta es el 38 (0,015367): a esa edad de Emilia (73) ya es probable que muera, y a Esteban (76) todavía le queda renta por pagar.

*Diagrama: **El seguro como producto de tres curvas.** Izquierda: la probabilidad de que Emilia muera en el año $k+1$, con máximo en el año 57. Centro: el valor de la renta que compra esa muerte, $v^{k+1}\,{}_{k+1}p_{38}\,\ddot a_{38+k+1}$, que baja de 17,7 a cero. Derecha: su producto, el aporte de cada año, cuya suma es 0,587658.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-7))

La relación con los seguros del cap. 12 da una tercera forma. Con $A=1-d\ddot a$ del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html), $\ddot a_{x|y}=\ddot a_y-\ddot a_{xy}=(A_{xy}-A_y)/d$:

$$
\ddot a_{35|38}=\frac{0{,}138571-0{,}110588}{0{,}047619}\approx0{,}5876\quad(0{,}587658\text{ con más decimales}).\tag{14.6}
$$

Es el sobreprecio de asegurar el **primer** fallecimiento (seguro conjunto) frente a asegurar solo la muerte de $y$, dividido por $d$. En continuo, $\bar a_{x|y}=\int_0^\infty v^t\,{}_tp_x\,\mu_{x+t}\,{}_tp_y\,\bar a_{y+t}\,dt$ (muere $x$ en $t$, y vive y compra una renta continua).

> **Laboratorio interactivo: Renta reversible como seguro de muerte: compara el costo de la renta con el de un seguro sobre x que compra una renta para y**
>
> Con los deslizadores de edad de $x$ y de $y$, de tasa técnica y de «año en que muere $x$», el laboratorio calcula la renta reversible por la fórmula básica y como seguro de muerte, sumando año a año el aporte $v^{k+1}\,{}_{k|}q_x\,{}_{k+1}p_y\,\ddot a_{y+k+1}$, y dibuja los aportes y su suma acumulada hasta alcanzar el valor de la fórmula básica. La lectura muestra, para el año elegido, la probabilidad, la renta que se compra y su peso en el costo. El botón «El caso de Emilia y Esteban» pone 35, 38 y 5 %. ¿En qué año aporta más? ¿Por qué baja el aporte al final aunque la probabilidad de muerte siga subiendo?
>
> El seguro paga al final del año de la muerte de x, si y vive, una renta anticipada de 1 al año para y: ä_y+k+1. Su costo es la suma sobre los años posibles k = 0, 1, 2, … de v^k+1 · _kp_x q_x+k · _k+1p_y · ä_y+k+1. Se calcula sin usar la fórmula básica y se compara con ella.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-lab-3

### Práctica (en la terminal): Calcula en Python la renta reversible con la fórmula básica y por simulación de las dos vidas

Vas a calcular $\ddot a_{x|y}$ para Emilia y Esteban con $\ddot a_y-\ddot a_{xy}$, a simular cuatrocientos mil pares de vidas de la SULT por inversión de la supervivencia y a ver cuánto pesa la edad del beneficiario. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

```
# Windows
cd $HOME\actuarial
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-matematica-actuarial/datos/act.py

# macOS y Linux
cd ~/actuarial
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-matematica-actuarial/datos/act.py
```

1. Guarda este programa como `reversibles.py`.

```
# Cap. 14: renta reversible por la fórmula básica y por simulación de las dos vidas (SULT, i = 5 %)
# Uso: python reversibles.py   (escribe reversibles.png)
import numpy as np
import matplotlib.pyplot as plt
import act

i = 0.05
v = 1 / (1 + i)
d = i / (1 + i)
OMEGA = 121                                    # la SULT termina en 120: nadie llega a 121
rng = np.random.default_rng(2026)

def renta(edades):
    """Renta anticipada de 1 al año mientras vivan todas las personas de la lista: suma exacta de v^k · kp."""
    k = np.arange(0, OMEGA - min(edades))
    s = np.ones(len(k))
    for x in edades:
        s = s * act.tpx(k, x)
    return float((s * v ** k).sum())

def reversible(x, y):
    """Fórmula básica: ä_x|y = ä_y − ä_xy (1 al año para y desde la muerte de x)."""
    return renta([y]) - renta([x, y])

def vida_futura(x, n):
    """n vidas futuras T_x de la SULT por inversión de la función de supervivencia (bisección)."""
    u = rng.random(n)
    lo, hi = np.zeros(n), np.full(n, OMEGA - x, dtype=float)
    for _ in range(60):
        m = (lo + hi) / 2
        vivo = act.tpx(m, x) > u               # sigue vivo en m si la supervivencia supera a u
        lo, hi = np.where(vivo, m, lo), np.where(vivo, hi, m)
    return (lo + hi) / 2

def simula(x, y, n):
    """Valor actual de la renta de y desde la muerte de x, en n pares de vidas. Devuelve la media y su error estándar."""
    kx, ky = np.floor(vida_futura(x, n)), np.floor(vida_futura(y, n))
    # se paga 1 en los instantes k = K_x + 1, …, K_y (x ya murió y y vive): suma de v^k
    pago = np.where(ky >= kx + 1, (v ** (kx + 1) - v ** (ky + 1)) / d, 0.0)
    return pago.mean(), pago.std() / np.sqrt(n), (pago > 0).mean()

# 1. el caso de Emilia (35) y Esteban (38)
x, y = 35, 38
media, ee, p0 = simula(x, y, 400_000)
print(f"ä_y = {renta([y]):.6f}; ä_xy = {renta([x, y]):.6f}")
print(f"fórmula básica ä_x|y = {reversible(x, y):.6f}  (12 000 al año: {12000 * reversible(x, y):,.2f})")
print(f"simulación (400 000 pares, semilla 2026): {media:.4f} ± {ee:.4f}; la renta se paga alguna vez en {100 * p0:.1f} % de los pares")

# 2. cuánto pesa la diferencia de edad: x = 65 fijo, y de 50 a 75
ys = np.arange(50, 80, 5)
exacta = np.array([reversible(65, b) for b in ys])
sim = [simula(65, int(b), 200_000) for b in ys]
print("\n  y    exacta    simulación ± error")
for b, e, (m, s, _) in zip(ys, exacta, sim):
    print(f"{b:3d}  {e:8.4f}  {m:8.4f} ± {s:.4f}")

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(ys, exacta, color="tab:blue", label="ä_x|y = ä_y − ä_xy")
ax.errorbar(ys, [m for m, _, _ in sim], yerr=[2 * s for _, s, _ in sim], fmt="o", color="tab:orange", label="simulación ± 2 errores")
ax.set(xlabel="edad de y (x = 65)", ylabel="valor actual de la renta de 1 al año", title="Renta reversible según la edad del beneficiario")
ax.legend()
plt.tight_layout()
plt.savefig("reversibles.png", dpi=130)
plt.show()
```

2. Córrelo:

```
python reversibles.py
```

**Qué observar:** que la fórmula básica da $\ddot a_y=18{,}677659$, $\ddot a_{xy}=18{,}090002$ y $\ddot a_{35|38}=0{,}587658$ (7 051,89 con 12 000 al año), y que la simulación con 400 000 pares y semilla 2026 da $0{,}5866\pm0{,}0024$: coincide dentro de un error estándar; que la renta se paga en el 40,0 % de los pares (menos que el 41,5 % de la probabilidad de que Emilia muera antes: si mueren los dos en el mismo año, no se paga nada); y que, con Ramón de 65 años, la renta del beneficiario baja de 3,9048 si $y=50$ a 0,8280 si $y=75$ y la simulación sigue a la curva exacta dentro de dos errores estándar. Pesa mucho la diferencia de edad: cada cinco años más en $y$ le quitan a la renta entre el 17 % y el 36 %, de modo que el beneficiario joven es mucho más caro.

## Rentas reversibles con términos ciertos

Las aseguradoras ponen **plazos** (*term certain*, términos ciertos) a la reversión: que dure solo $n$ años, que no empiece antes de $n$ años o que garantice un mínimo de pagos. Las tres variantes se obtienen con las herramientas de la sección anterior.

**Definición 14.7** (reversible temporal, diferida y garantizada)

- La **temporal** (*temporary*) a $n$ años paga solo en los instantes $k\le n$ (hasta el año $n$): $\ddot a_{x|y:\overline{n}|}=\ddot a_{y:\overline{n}|}-\ddot a_{xy:\overline{n}|}$.
- La **diferida** (*deferred*) $n$ años no paga antes de $n$: ${}_{n|}\ddot a_{x|y}=\ddot a_{x|y}-\ddot a_{x|y:\overline{n}|}={}_nE_y\,\ddot a_{y+n}-{}_nE_{xy}\,\ddot a_{x+n:y+n}$, con ${}_nE_y=v^n\,{}_np_y$ y ${}_nE_{xy}=v^n\,{}_np_{xy}$.
- La **garantizada** (*guaranteed*) a $n$ años paga, desde la muerte de $x$ (si $y$ vive en ese momento), al menos $n$ cuotas aunque $y$ muera en el plazo, y después, mientras viva: $\ddot a^{\,\mathrm{gar}(n)}_{x|y}$, el seguro de [(14.5)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-seguro) con la renta garantizada $\ddot a^{\,\mathrm{gar}(n)}_{y+k+1}$ en lugar de la vitalicia.

La temporal y la diferida suman la reversible ordinaria. Con Emilia y Esteban y 12 000 al año, para $n=20$: temporal $12\,000\times0{,}060677=728{,}12$, diferida $12\,000\times0{,}526981=6\,323{,}77$ y la suma, 7 051,89. La temporal vale muy poco porque en los primeros 20 años es raro que Emilia muera; casi todo el valor de la reversible está en la parte diferida.

El costo de la garantía se obtiene de la fórmula del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html), $\ddot a^{\,\mathrm{gar}(n)}_z=\ddot a_z+\sum_{j<n}v^j\,{}_jq_z$:

**Proposición 14.8** (costo de la garantía)

$$
\ddot a^{\,\mathrm{gar}(n)}_{x|y}=\ddot a_{x|y}+\sum_{k\ge0}v^{k+1}\,{}_{k|}q_x\;{}_{k+1}p_y\sum_{j=0}^{n-1}v^j\,{}_jq_{y+k+1}.\tag{14.7}
$$

**Demostración · [Proposición 14.8](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#mact14-gar).** En [(14.5)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-seguro) se reemplaza $\ddot a_{y+k+1}$ por $\ddot a^{\,\mathrm{gar}(n)}_{y+k+1}=\ddot a_{y+k+1}+\sum_{j<n}v^j\,{}_jq_{y+k+1}$ (cap. 8) y se separa la suma: el primer término da $\ddot a_{x|y}$. $\blacksquare$

∎

Con la SULT, la garantía a 10 años de la reversible de Emilia vale $12\,000\times0{,}662308=7\,947{,}69$ dólares, **895,80 más (12,70 %)**; a 5 años, 7 288,69 (+3,36 %) y a 15, 8 793,80 (+24,70 %). Para los padres, 10 años garantizados: 34 128,79 contra 30 363,15 (+12,40 %). Es un recargo mucho mayor que el del cap. 8 (1,95 % a los 65 años): aquí la garantía empieza cuando muere $x$, que ocurre en promedio cuando $y$ ya es mayor, y el sobreviviente tiene más probabilidad de morir en esos $n$ años.

*Diagrama: **Tres reversibles con plazo cierto.** Arriba, la temporal a 20 años de Emilia y Esteban (728,12 por 12 000 al año); en medio, la diferida 20 años (6 323,77): suman 7 051,89. Abajo, 10 años garantizados: si $x$ muere en el año 15 se pagan los años 16 a 25 aunque $y$ muera, y después mientras viva; vale 7 947,69.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-8))

## Rentas reversibles sujetas a contingencias simples y compuestas

El [cap. 13](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html) define la **contingencia** (*contingency*): simple es el orden de dos muertes, y compuesta, el orden completo de tres o más. Si el pago del instante $k$ depende de un evento $E_k$ de las vidas, su valor es $\sum_kv^k\,P(E_k)$. La reversible es una contingencia simple: $E_k=\{T_x<k\le T_y\}$, dos vidas y un orden ($x$ antes que $y$), con las probabilidades de orden $P(T_x<T_y)$ del cap. 13. La **pensión de orfandad** (*orphan's pension*) es la aplicación con tres vidas $(x)$, $(y)$ y una beneficiaria $(z)$:

**Proposición 14.9** (rentas de una tercera vida). La renta de 1 al año para $z$ **desde el primer fallecimiento** entre $x$ e $y$ y la renta **desde el último** valen

$$
\ddot a_{xy|z}=\ddot a_z-\ddot a_{xyz},\qquad \ddot a_{\overline{xy}|z}=\ddot a_z-\ddot a_{xz}-\ddot a_{yz}+\ddot a_{xyz}.\tag{14.8}
$$

**Demostración · [Proposición 14.9](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#mact14-tres).** El pago del año $k$ a partir del primer fallecimiento existe si $z$ vive y no viven los dos, $E_k=\{T_z\ge k\}\setminus\{T_x\ge k,T_y\ge k,T_z\ge k\}$, con probabilidad ${}_kp_z-{}_kp_{xyz}$. El del último fallecimiento exige que $x$ e $y$ hayan muerto y $z$ viva: $P=P(T_z\ge k)(1-{}_kp_x)(1-{}_kp_y)={}_kp_z-{}_kp_x{}_kp_z-{}_kp_y{}_kp_z+{}_kp_x{}_kp_y{}_kp_z$, por independencia. Multiplicando por $v^k$ y sumando se obtiene [(14.8)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-tres). $\blacksquare$

∎

**Lara y la pensión de orfandad.** Lara, de 9 años (la tabla publicada de la SULT empieza a los 20: en este ejemplo se extiende la fórmula de Makeham por debajo de esa edad, como supuesto), cobraría 12 000 al año hasta los 25 (16 pagos, de 0 a 15) si mueren sus dos padres. Con $\ddot a_{9:\overline{16}|}=11{,}362372$, $\ddot a_{35:9:\overline{16}|}=11{,}323411$, $\ddot a_{38:9:\overline{16}|}=11{,}313857$ y $\ddot a_{35:38:9:\overline{16}|}=11{,}275180$, la renta desde la muerte del **último** vale $0{,}000284$, es decir, **3,41 dólares**; desde la muerte del **primero**, $11{,}362372-11{,}275180=0{,}087192$, o **1 046,30 dólares**. La diferencia es enorme porque es muy raro que los dos mueran antes de que Lara cumpla 25 años. La compuesta con orden se separa por quién muere primero: $P(T_y<T_x<k\le T_z)={}_kp_z\int_0^kf_y(s)({}_sp_x-{}_kp_x)\,ds$ con $f_y(s)={}_sp_y\mu_{y+s}$. Si Esteban muere antes que Emilia, la renta vale $0{,}000140$ (1,67 dólares), y si Emilia muere antes que Esteban, $0{,}000144$ (1,73): suman $0{,}000284$ y es Emilia primero la que más pesa, porque el segundo en morir tiene que hacerlo antes de que Lara cumpla 25 años y eso es más probable para Esteban, de mayor edad.

*Diagrama: **Quién cobra en cada estado, a los 20 años (1-3-2048).** Los dos viven (0,9607): se paga la prima. Solo vive Esteban (0,0168): cobra la reversible de 12 000 al año. Solo vive Emilia (0,0221): no se paga nada. Ninguno vive (0,000387): empieza la pensión de orfandad de Lara. Abajo, la contingencia simple (la reversible) y la compuesta (la orfandad: 3,41 dólares desde la muerte del último de los padres y 1 046,30 desde la del primero).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-9))

## Primas anuales y reservas

Emilia no quiere pagar 7 051,89 de una vez. La **prima nivelada** (*level premium*) $P$ se paga **mientras vivan los dos**, porque después no hay nada que financiar: si muere $x$ la renta ya empezó (y es la aseguradora la que paga), y si muere $y$ el contrato termina sin beneficio. Por el principio de equivalencia, $P\,\ddot a_{xy}=12\,000\,\ddot a_{x|y}$. Como $\ddot a_{x|y}=\ddot a_y-\ddot a_{xy}$,

$$
\frac{P}{12\,000}=\frac{\ddot a_{x|y}}{\ddot a_{xy}}=\frac{\ddot a_y}{\ddot a_{xy}}-1,\qquad P=12\,000\left(\frac{18{,}677659}{18{,}090002}-1\right)=389{,}82.\tag{14.9}
$$

Es decir, **389,82 dólares al año**.

Limitada a 20 años, la prima sube a 544,67 ($\ddot a_{35:38:\overline{20}|}=12{,}947146$). Para Ramón y Alicia: 2 453,82 al año.

La **reserva** (*reserve*) es el valor actual de los beneficios futuros menos el de las primas futuras, y depende del **estado** de las dos vidas.

**Proposición 14.10** (reserva de la reversible). Tras $t$ años, por 1 al año de renta y con $P_1=P/12\,000$ la prima por 1 al año:

$$
{}_tV=\begin{cases}\ddot a_{x+t|y+t}-P_1\,\ddot a_{x+t:y+t}&\text{si los dos viven,}\\ \ddot a_{y+t}&\text{si murió }x\text{ y vive }y,\\ 0&\text{si murió }y,\end{cases}\tag{14.10}
$$

Con ${}_tV^{(2)}$ la reserva con los dos vivos, cumple la recurrencia

$$
\bigl({}_tV^{(2)}+P_1\bigr)(1+i)=p_{x+t}\,p_{y+t}\;{}_{t+1}V^{(2)}+q_{x+t}\,p_{y+t}\;\ddot a_{y+t+1}.\tag{14.11}
$$

**Demostración · [Proposición 14.10](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#mact14-reserva).** Las tres líneas de [(14.10)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-V) son el valor actual actuarial de lo que falta en cada estado: si murió $x$ no quedan primas y los beneficios son la renta de $y$; si murió $y$ no hay nada. En [(14.11)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-rec), el lado izquierdo es la reserva más la prima, capitalizada un año. Al final del año, con probabilidad $p_{x+t}p_{y+t}$ siguen vivos los dos y la reserva es ${}_{t+1}V^{(2)}$; con probabilidad $q_{x+t}p_{y+t}$ murió $x$ y vive $y$, y la reserva es $\ddot a_{y+t+1}$; si murió $y$ (cualquiera de los otros casos) la reserva es cero. La reserva es la esperanza de la reserva del año siguiente, descontada: esta es la recurrencia de Fackler del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html). $\blacksquare$

∎

Con Emilia y Esteban, por 12 000 al año: al empezar, ${}_0V=0$ (la prima se calculó así) y la recurrencia da $389{,}82\times1{,}05=409{,}3138=0{,}999146\times322{,}44+0{,}000391\times0{,}999537\times222\,841{,}72$ (con ${}_1V^{(2)}=322{,}44$ y $222\,841{,}72=12\,000\,\ddot a_{39}$). A los 5, 10, 20 y 30 años, con los dos vivos: 1 736,45; 3 788,12; 8 699,69 y 13 736,86 dólares; si ha muerto Emilia, la reserva salta a **217 074,12; 208 328,87; 184 681,49 y 151 747,28**. Para los padres, a los 10 años: 14 490,10 con los dos vivos y 144 099,64 si murió Ramón.

*Diagrama: **La reserva de la reversible según el estado.** Izquierda: con los dos vivos (acento), pequeña; si murió Emilia (verde), la renta de Esteban, de 224 131 al empezar; si murió Esteban (naranja), cero. A los 10 años, de 3 788,12 a 208 328,87: ese salto es el costo de la muerte de Emilia. Derecha: la reserva con los dos vivos, ampliada: sube hasta 16 571 hacia el año 41 y baja.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-diagrama-10))

El salto es el **capital en riesgo** (*net amount at risk*): la aseguradora paga esa diferencia si ocurre algo que solo tiene probabilidad 0,000391 en el año (la de Emilia a los 35 años). Se financia con la **prima de riesgo** de todas las pólizas vigentes (cap. 10): el que muere recibe lo que cobran todos los que no mueren.

> **Laboratorio interactivo: Reserva de la renta reversible: avanza el tiempo y mira saltar la reserva cuando muere x**
>
> Con los deslizadores de edad de $x$ y de $y$ (25 a 60) y de años transcurridos $t$, el laboratorio dibuja la reserva de la renta reversible de 12 000 al año en los tres estados (los dos viven, murió $x$, murió $y$), con la prima nivelada que se paga mientras viven los dos. Los botones «Los dos viven», «Muere x en el año t» y «Muere y en el año t» cambian el estado y muestran el salto de la reserva. El botón «El caso de Emilia y Esteban» pone 35, 38 y $t=10$: 3 788,12 con los dos vivos y 208 328,87 si murió Emilia. ¿Por qué la reserva con los dos vivos sube al principio y baja después? ¿Qué pasa con la reserva si muere $y$ y por qué el contrato termina sin pagar nada?
>
> Renta reversible de 12 000 al año, comprada hoy (1-3-2028) con una prima anual nivelada que se paga al inicio de cada año mientras vivan los dos (la póliza termina al primer fallecimiento). Reserva por el método prospectivo: valor actual de los beneficios futuros menos valor actual de las primas futuras.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#14-lab-4

> **En la práctica.** **Dónde vive esto.** Una pensión de sobreviviente es lo primero que calcula el sistema de una aseguradora de rentas al emitir una renta con reversión, y lo que valora un plan de pensiones de beneficio definido ([cap. 19](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html)) con la tabla de cónyuges del plan. En R, `lifecontingencies` tiene `axn` para una vida y `axyn` para las conjuntas, y la reversible sale como su diferencia; las plataformas de modelación actuarial (Prophet, de la empresa FIS, *Fidelity National Information Services*; AXIS, el sistema de Moody's, y MG-ALFA, el de Milliman) proyectan póliza a póliza las dos vidas con su estado. Las tablas de la SOA (*Society of Actuaries*, la sociedad de actuarios de Estados Unidos; [mort.soa.org](https://mort.soa.org/)) traen tablas separadas por sexo y la base de los beneficiarios. En los sistemas de seguridad social, la pensión de sobreviviente (viudez, orfandad, ascendientes) es una renta reversible con porcentajes que fija la ley. La administración de las pólizas está en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

## Ejercicios

**Ejercicio 14.1** ★☆☆. Con $\ddot a_{38}=18{,}677659$ y $\ddot a_{35:38}=18{,}090002$, calcula $\ddot a_{35|38}$ y el costo de 12 000 al año.

**Pista.** Usa [(14.2)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-basica).

**Solución.** $\ddot a_{35|38}=18{,}677659-18{,}090002=0{,}587657$ (0,587658 con más decimales) y $12\,000\times0{,}587658=7\,051{,}89$ dólares.

**Ejercicio 14.2** ★☆☆. Calcula la renta reversible para Emilia (35) desde la muerte de Esteban (38) y explica por qué es mayor que la de Esteban desde la muerte de Emilia. Usa $\ddot a_{35}=18{,}972774$.

**Pista.** Ahora el beneficiario es la vida de 35 años: $\ddot a_{38|35}=\ddot a_{35}-\ddot a_{35:38}$.

**Solución.** $\ddot a_{38|35}=18{,}972774-18{,}090002=0{,}882772$, o 10 593,26 con 12 000 al año, contra 7 051,89. Emilia es más joven: es más probable que Esteban muera primero (0,5851 contra 0,4149) y a Emilia le quedan más años de renta.

**Ejercicio 14.3** ★★☆. Demuestra que $\ddot a_{x|y}=(A_{xy}-A_y)/d$ y comprueba con $A_{35:38}=0{,}138571$ y $A_{38}=0{,}110588$.

**Pista.** Usa $A=1-d\ddot a$ para la vida $y$ y para el estado conjunto (cap. 8 y 12).

**Solución.** $A_y=1-d\ddot a_y$ y $A_{xy}=1-d\ddot a_{xy}$, así que $A_{xy}-A_y=d(\ddot a_y-\ddot a_{xy})=d\,\ddot a_{x|y}$. Numéricamente, $(0{,}138571-0{,}110588)/0{,}047619=0{,}587643$ con estos seis decimales y $0{,}587658$ con los exactos.

**Ejercicio 14.4** ★★☆. Ramón (65) cobra 12 000 al año mientras viva y, si muere antes, Alicia (60) cobra el 60 % de esa suma mientras viva. Calcula el costo total y el de la reversión con $\ddot a_{65}=13{,}549790$ y $\ddot a_{65|60}=2{,}530262$.

**Pista.** El valor es $12\,000\,(\ddot a_x+r\,\ddot a_{x|y})$ con $r=0{,}6$.

**Solución.** $12\,000\,(13{,}549790+0{,}6\times2{,}530262)=12\,000\times15{,}067947=180\,815{,}37$ dólares. La reversión cuesta $0{,}6\times30\,363{,}15=18\,217{,}89$, el 11,2 % de los 162 597,48 de la renta sin reversión.

**Ejercicio 14.5** ★★☆. Demuestra [(14.4)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-wool) y calcula $\ddot a^{(12)}_{35|38}$ con $\mu_{35}=0{,}000382$.

**Pista.** Aplica Woolhouse de dos términos a $\ddot a_{38}$ y a $\ddot a_{35:38}$, con $\mu_{xy}=\mu_x+\mu_y$.

**Solución.** La demostración está en el texto. Con $m=12$, $(m^2-1)/(12m^2)=143/1728=0{,}082755$, así que $\ddot a^{(12)}_{35|38}\approx0{,}587658+0{,}082755\times0{,}000382=0{,}587690$, que es el valor exacto (0,587689).

**Ejercicio 14.6** ★★☆. Con $\ddot a_{x|y:\overline{20}|}=0{,}060677$ y $\ddot a_{x|y}=0{,}587658$, calcula la diferida 20 años de Emilia y Esteban. Compruébala con ${}_{20}E_y\ddot a_{58}-{}_{20}E_{xy}\ddot a_{55:58}$.

**Pista.** ${}_{n|}\ddot a_{x|y}=\ddot a_{x|y}-\ddot a_{x|y:\overline{n}|}$.

**Solución.** $0{,}587658-0{,}060677=0{,}526981$, o $12\,000\times0{,}526981=6\,323{,}77$ dólares. La comprobación con las dos rentas diferidas da el mismo 0,526981.

**Ejercicio 14.7** ★★★. Demuestra $\ddot a_{x|y}+\ddot a_{y|x}=\ddot a_x+\ddot a_y-2\ddot a_{xy}=\ddot a_{\overline{xy}}-\ddot a_{xy}$ y verifícalo con Emilia y Esteban ($\ddot a_{\overline{35:38}}=19{,}560431$). Interpreta el resultado.

**Pista.** Suma las dos fórmulas básicas y usa $\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y-\ddot a_{xy}$ (cap. 12).

**Solución.** $\ddot a_{x|y}+\ddot a_{y|x}=(\ddot a_y-\ddot a_{xy})+(\ddot a_x-\ddot a_{xy})=\ddot a_x+\ddot a_y-2\ddot a_{xy}$, y como $\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y-\ddot a_{xy}$, es $\ddot a_{\overline{xy}}-\ddot a_{xy}$. Numéricamente, $0{,}587658+0{,}882772=1{,}470430=19{,}560431-18{,}090002$. Es la renta que se cobra mientras vive **exactamente uno** de los dos.

**Ejercicio 14.8** ★★★. Demuestra la recurrencia [(14.11)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-rec) con $t=0$ para Emilia y Esteban: $p_{35}=0{,}999609$, $p_{38}=0{,}999537$, $\ddot a_{39}=18{,}570144$, ${}_1V^{(2)}=322{,}44/12\,000$ y $P_1=389{,}82/12\,000$. Comprueba que ambos lados valen 409,31 por 12 000.

**Pista.** La reserva en 0 es cero; el lado derecho es la esperanza de la reserva en 1.

**Solución.** Lado izquierdo: $(0+389{,}82)\times1{,}05=409{,}31$. Lado derecho: $0{,}999146\times322{,}44+0{,}000391\times0{,}999537\times222\,841{,}72=322{,}17+87{,}15=409{,}31$ (con todos los decimales, 409,3138 en los dos lados). La reserva a fin de año es una esperanza (con probabilidad 0,000391 el que cobra es Esteban con 222 841, y con probabilidad cercana a 1 nada cambia).

**Ejercicio 14.9** ★★★. Calcula la renta de orfandad de Lara (9 años, hasta los 25) desde la muerte del último de sus padres con $\ddot a_{9:\overline{16}|}=11{,}362372$, $\ddot a_{35:9:\overline{16}|}=11{,}323411$, $\ddot a_{38:9:\overline{16}|}=11{,}313857$ y $\ddot a_{35:38:9:\overline{16}|}=11{,}275180$. Expresa el resultado en dólares para 12 000 al año y compáralo con el de la renta desde el primer fallecimiento.

**Pista.** Usa [(14.8)](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html#eq:mact14-tres) con la inclusión-exclusión.

**Solución.** Último: $11{,}362372-11{,}323411-11{,}313857+11{,}275180=0{,}000284$, o $12\,000\times0{,}000284=3{,}41$ dólares. Primero: $11{,}362372-11{,}275180=0{,}087192$, o 1 046,30 dólares: 300 veces más, porque el primer fallecimiento de los dos es mucho más probable que el segundo.

## Con la IA

### Prompt para la IA: Explícame la pensión de sobreviviente de mi pareja

```
Mi pareja tiene [edad] años y yo [edad]. Si ella muere antes, quiero cobrar [monto] al año de por vida. Supón una tabla de mortalidad típica de asegurados, una tasa técnica del 5 % y vidas independientes. Dime, en orden: qué fórmula da el valor hoy de esa renta; por qué es la renta mía menos la que se paga mientras vivimos los dos; cómo cambia el valor si tenemos casi la misma edad o si ella es mucho mayor; qué prima anual pagaríamos mientras vivamos los dos; y qué pasa con la reserva el día que ella muere. No uses números de una tabla real: explica la lógica con números redondos.
```

### Prompt para la IA: Revisa mi demostración de la función básica

```
Te paso mi demostración de que $\ddot a_{x|y}=\ddot a_y-\ddot a_{xy}$ (pégala aquí). Léela como un revisor de matemática actuarial: dime si usé independencia entre $x$ e $y$ donde no hacía falta, si el término $k=0$ está bien tratado y si la fórmula vale igual para la renta vencida. Después revisa si mi lectura de la reversible como seguro de muerte sobre $x$ con suma asegurada $\ddot a_{y+k+1}$ es consistente con la fórmula básica.
```

## La idea clave

Una renta reversible paga a $y$ solo cuando $x$ ya murió: su valor es $\ddot a_{x|y}=\ddot a_y-\ddot a_{xy}$, la renta de $y$ menos la parte que se cobra mientras viven los dos; con la SULT, Emilia (35) le asegura a Esteban (38) 12 000 al año por 7 051,89 dólares (0,587658 por dólar al año). Se lee también como un seguro de muerte sobre $x$ cuya suma asegurada es la renta del sobreviviente, $\ddot a_{x|y}=\sum v^{k+1}\,{}_{k|}q_x\,{}_{k+1}p_y\,\ddot a_{y+k+1}$, y con términos ciertos se vuelve temporal, diferida o garantizada. Es una contingencia simple, y las compuestas (orfandad, orden de muertes) siguen la misma lógica con tres vidas. La prima de Emilia es 389,82 al año mientras vivan los dos, y la reserva salta de 3 788,12 a 208 328,87 a los 10 años si ella muere.

*Una renta reversible es la renta del beneficiario menos la parte que se paga mientras ambos viven.*

## Pruébate

### Pruébate

- **¿Cuándo se paga una renta reversible?**
  Respuesta: Al inicio de cada año en que $x$ ya murió y $y$ vive, es decir, cuando $T_x<k\le T_y$; no se paga mientras viven los dos ni cuando $y$ muere primero.
- **¿Cómo se demuestra $\ddot a_{x|y}=\ddot a_y-\ddot a_{xy}$?**
  Respuesta: Si $y$ vive en $k$, $x$ ya murió o sigue vivo, así que el indicador de «$x$ murió y $y$ vive» es el de «$y$ vive» menos el de «viven los dos»; se toma la esperanza.
- **¿Por qué la reversible anticipada es igual a la vencida?**
  Respuesta: Porque en el instante 0 viven los dos y no se paga nada: $a_{x|y}=a_y-a_{xy}=\ddot a_y-\ddot a_{xy}$.
- **¿Por qué se puede ver la reversible como un seguro de muerte?**
  Respuesta: Porque el día que muere $x$, si $y$ vive, empieza una renta vitalicia para $y$: es un seguro sobre $x$ con suma asegurada $\ddot a_{y+k+1}$.
- **¿Por qué es mala idea usar la edad equivalente de Gompertz para una reversible?**
  Respuesta: Porque la reversible es una resta de dos rentas casi iguales y el error relativo de la edad equivalente se amplifica (9,6 % en el caso de Emilia y Esteban).
- **¿Qué diferencia hay entre una reversible temporal y una diferida?**
  Respuesta: La temporal paga hasta el año $n$ y la diferida desde el año $n$; juntas son la reversible vitalicia.
- **¿Qué cuesta una garantía de $n$ años en una reversible?**
  Respuesta: $\sum v^{k+1}\,{}_{k|}q_x\,{}_{k+1}p_y\sum_{j<n}v^j\,{}_jq_{y+k+1}$: los pagos de los $n$ años que se harían aunque el sobreviviente muera.
- **¿Cuál es la prima nivelada de una reversible y quién la paga?**
  Respuesta: $P=R\,(\ddot a_y/\ddot a_{xy}-1)$, mientras vivan los dos.
- **¿Qué diferencia hay entre una renta *joint and survivor* del 50 %, del 66,7 % y del 100 %?**
  Respuesta: Qué fracción de la renta se le sigue pagando al sobreviviente: con más reversión la renta sube de precio (en el capítulo, de 15 181,57 con 50 % a 30 363,15 con 100 % para Ramón y Alicia, sobre 12 000 al año).
- **¿Qué pasa con la reserva cuando muere $x$?**
  Respuesta: Salta de la reserva con los dos vivos a $R\,\ddot a_{y+t}$, la renta del sobreviviente; si muere $y$, se libera a cero.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué porcentajes de reversión fija la ley de tu país para el cónyuge y los hijos en la pensión de sobreviviente de la seguridad social?
   Pista: busca «pensión de sobrevivientes porcentaje cónyuge hijos» en la página de tu país y «survivor benefits» en inglés.
2. ¿Qué es una renta *pop-up* y por qué cuesta más que una renta con reversión que se queda reducida?
   Pista: busca «pop-up pension option joint and survivor».
3. ¿Qué pasa con una pensión de viudez si el cónyuge se vuelve a casar (*remarriage*) y cómo entra esa salida en el cálculo actuarial?
   Pista: busca «remarriage widow pension actuarial valuation».
4. ¿Cómo se hacen las pensiones de orfandad con la mortalidad de los hijos y cuándo termina la edad límite?
   Pista: busca «pensión de orfandad edad límite estudios» en la web de la seguridad social de tu país.

## Para saber más

### Para saber más

- [Widow's pension](https://en.wikipedia.org/wiki/Widow%27s_pension) · la pensión de viudez, el caso más común de renta reversible, en inglés
- [Life annuity](https://en.wikipedia.org/wiki/Life_annuity) · rentas vitalicias, con el caso de la renta con reversión, en inglés
- [Actuarial notation](https://en.wikipedia.org/wiki/Actuarial_notation) · la notación \ddot a_{x|y}, \ddot a_{xy} y las demás, en inglés
- [Actuarial present value](https://en.wikipedia.org/wiki/Actuarial_present_value) · el valor actual actuarial de rentas y seguros, en inglés
- [Widowhood effect](https://en.wikipedia.org/wiki/Widowhood_effect) · el aumento de la mortalidad tras la muerte del cónyuge, en inglés
- [Longevity risk](https://en.wikipedia.org/wiki/Longevity_risk) · el riesgo de que el beneficiario viva más de lo esperado, en inglés
- [Defined benefit pension plan](https://en.wikipedia.org/wiki/Defined_benefit_pension_plan) · los planes de pensiones donde viven las reversiones, en inglés
- [Paquete lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete de R para rentas y seguros de vida, en CRAN (Comprehensive R Archive Network, el repositorio oficial de paquetes de R)
- [An introduction to the lifecontingencies package](https://cran.r-project.org/web/packages/lifecontingencies/vignettes/an_introduction_to_lifecontingencies_package.pdf) · la guía del paquete, con ejemplos de rentas conjuntas, en inglés
- [Mortality tables de la Society of Actuaries](https://mort.soa.org/) · tablas públicas de mortalidad, en inglés
