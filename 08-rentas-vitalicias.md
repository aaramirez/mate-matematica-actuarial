---
titulo: "Rentas vitalicias"
curso: "Matemática actuarial"
posicion: "Capítulo 08 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Rentas vitalicias

*Emilia Tobar, de 35 años, quiere cobrar 1 000 dólares al mes desde los 65 mientras viva. Una renta cierta de ese tamaño es aritmética; una renta vitalicia es una variable aleatoria, porque nadie sabe cuántos pagos habrá. Con la tabla de los seguros del curso (la SULT, al 5 %), el valor actual esperado de la renta anual de 1 dólar que empieza a los 65 años es **ä₆₅ = 13,549790**; la renta mensual de 1 000 cuesta **157 043,47 dólares** el día en que empieza, y hoy, con 30 años de descuento y una probabilidad de 0,9500 de llegar con vida, **34 519,80** de una sola vez o **2 158,24** al año durante 30 años. El capítulo define la renta vitalicia como una renta cierta de duración aleatoria, demuestra la identidad **A = 1 − d·ä** (el seguro de muerte y la renta son la misma variable vista de dos lados), fracciona los pagos y los aproxima con la fórmula de **Woolhouse** (a los 65 años y con pagos mensuales, dos términos dan 13,0915 y tres dan 13,0870, igual al valor exacto), pasa a la renta continua y cierra con las rentas **garantizadas** (10 años ciertos a los 65 cuestan 1,95 % más; a los 85 años, 31,13 %) y las **completas**.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) el beneficio se pagaba una sola vez, el día de la muerte. Una **renta vitalicia** (*life annuity*) es lo contrario: se paga una y otra vez mientras la persona vive y se detiene el día en que muere. Si el número de pagos estuviera fijado de antemano sería la renta cierta de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/06-rentas-ciertas.html); la novedad de este capítulo es que **la vida decide cuántos pagos habrá**. Es el producto con que una aseguradora vende jubilación: la persona entrega un capital y recibe una renta hasta el final de su vida, sin importar cuánto viva.

**Observación 8.1** (El caso de Emilia). **Emilia Tobar** (ficticia) cumple **35 años el 1 de marzo de 2028** y entra a **Seguros Ejemplo**, la aseguradora ficticia del curso; su pareja es Esteban Lugo (38) y su hija, Lara. Además de su seguro temporal, Emilia planea su jubilación: quiere **1 000 dólares al mes desde los 65 años** (desde el 1 de marzo de 2058), mientras viva. Tres preguntas guían el capítulo: ¿cuánto cuesta esa renta el día en que empieza?, ¿cuánto vale hoy?, ¿y cuánto debe pagar cada año, durante 30 años, para tenerla? Todo se calcula con la SULT (la tabla de mortalidad de los seguros del curso, que se construye en el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)) y la tasa técnica del 5 %. Es una tabla de asegurados: una persona que compra una renta suele vivir más que el asegurado promedio, y en la práctica las aseguradoras usan tablas distintas para las rentas. Aquí se usa la misma, como en todo el curso.

> **Imagínalo así.** Una canilla que gotea mientras la persona viva y se cierra el día que muere. Para comprar toda el agua que va a gotear hay que guardar un tanque, y el tamaño del tanque depende de cuántos años se espera que la canilla siga abierta, pero también de cuánto se descuenta el agua que cae lejos en el futuro. Si se abriera por un número fijo de años, el tanque se calcularía con una resta. Como no se sabe cuándo se cierra, se calcula **el promedio de los tanques** que haría falta según cuánto dure: eso es el valor actual actuarial de la renta.

## La renta vitalicia como renta cierta de duración aleatoria

Sea $(x)$ una persona de edad $x$, con años completos de vida futura $K_x=\lfloor T_x\rfloor$ (cap. 4). Con $v=(1+i)^{-1}$ y $d=iv$, el valor actual de una renta cierta anticipada de $n$ pagos de 1 es $\ddot a_{\overline{n}|}=(1-v^n)/d$ ([Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/06-rentas-ciertas.html)).

**Definición 8.2** (renta vitalicia anticipada). La **renta vitalicia anticipada** (*whole life annuity-due*) de 1 al año para $(x)$ paga 1 al inicio de cada año en que $(x)$ está viva: en los instantes $0,1,\dots,K_x$. Su valor actual es la variable aleatoria

$$
Y_x=\ddot a_{\overline{K_x+1}|}=\sum_{k=0}^{K_x}v^k=\frac{1-v^{K_x+1}}{d}.\tag{8.1}
$$

Es una **renta cierta de duración aleatoria**: $K_x+1$ pagos. Su valor actual actuarial (VAA, *expected present value*, EPV) se escribe $\ddot a_x=E[Y_x]$.

**Proposición 8.3** (el valor de la renta es una suma de pagos descontados y ponderados)

$$
\ddot a_x=E[Y_x]=\sum_{k=0}^{\infty}v^k\,{}_kp_x.\tag{8.2}
$$

**Demostración · [Proposición 8.3](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#mact08-vaa).** El pago del año $k$ se hace si y solo si $(x)$ llega viva al instante $k$, es decir, si $K_x\ge k$. Con el indicador $\mathbf 1_{\{K_x\ge k\}}$ se puede escribir $Y_x=\sum_{k=0}^{\infty}v^k\,\mathbf 1_{\{K_x\ge k\}}$ (para $k>K_x$ el término es cero). La esperanza es lineal y $E[\mathbf 1_{\{K_x\ge k\}}]=P(T_x\ge k)={}_kp_x$, de modo que $E[Y_x]=\sum_kv^k\,{}_kp_x$. $\blacksquare$

∎

Lo mismo se obtiene promediando sobre la duración: $\ddot a_x=\sum_{k}P(K_x=k)\,\ddot a_{\overline{k+1}|}$. La suma de [(8.2)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-suma) es la forma de trabajo, porque necesita solo la columna ${}_kp_x$ de la tabla. Tiene tres pasos (figura): el flujo (1 en cada año), la probabilidad de estar viva para cobrarlo y el descuento. Cada término es un pago **pesado por la probabilidad de que exista**.

*Diagrama: **La renta de Emilia en una línea de tiempo.** Eje de los 35 a los 100 años. Hacia abajo, las 30 primas anuales de 2 158,24 dólares (35 a 64 años) o, de una vez, 34 519,80 hoy. Hacia arriba, desde los 65 años (1-3-2058), los pagos de 1 000 al mes agrupados por año; la altura de cada barra es la probabilidad de que Emilia esté viva en ese momento: 0,950 a los 65, 0,856 a los 75, 0,615 a los 85 y 0,213 a los 95.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-1))

Con la SULT, a los 65 años, $\ddot a_{65}=13{,}549790$: una renta anual de 1 al año desde los 65 vale 13,55 el día en que empieza. Es menos que el valor de 13,82 que tendría una renta **cierta** de 22 años, y mucho menos que la perpetuidad $1/d=21$ (la renta sin mortalidad ni fin).

*Diagrama: **La variable aleatoria $Y$ de una persona de 65 años.** A la izquierda, la probabilidad de vivir exactamente $k$ años completos más: crece hasta un máximo en $k=26$ (los 91 años) y cae. A la derecha, el valor de la renta en cada caso: $\ddot a_{\overline{k+1}|}$ va de 1 (muerte antes del primer año) a casi 20. En verde, los casos en que $Y$ supera su media $13{,}5498$: son los de $k\ge21$, con probabilidad $0{,}610$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-2))

**Ejemplo 8.4** (la media no es lo que pasa casi siempre). Para $x=65$: $P(K_{65}\ge21)={}_{21}p_{65}=0{,}6096$, así que seis de cada diez personas cobran, en valor actual, más de lo que costó la renta, y cuatro, menos. La mediana de $K_{65}$ es 23 (porque $P(K_{65}\le23)=0{,}5137$), de modo que la **mediana** de $Y$ es $\ddot a_{\overline{24}|}=14{,}4886$, mayor que la media. La distribución de $Y$ es asimétrica a la izquierda: pocos casos de muerte temprana (la probabilidad de morir antes de los 70 es 0,0370) tienen valores muy bajos y bajan el promedio. Y usar la duración esperada engaña: la esperanza de años completos de vida a los 65 es 22,2421, es decir 23,24 pagos; una renta cierta de 23 pagos vale $\ddot a_{\overline{23}|}=14{,}1630$, un 4,5 % más que $\ddot a_{65}$. La renta cierta es una función cóncava de la duración, y el promedio de una función cóncava es menor que la función del promedio (la desigualdad de Jensen, [Probabilidad](https://aaramirez.github.io/mate-probabilidad/07-esperanza-y-momentos.html)).

*Diagrama: **Cómo se calcula un valor actual actuarial de una renta.** Cuatro pasos: el flujo (1 al inicio de cada año $k$), la probabilidad ${}_kp_{65}$ de la tabla, el descuento $v^k$ y la suma. Abajo, las filas del ejemplo para 65 años con $i=5\,\%$: el término del año 10 vale $0{,}9009\times0{,}6139=0{,}5531$ y la suma de los 56 términos es $13{,}549790$. A la derecha, la recurrencia que calcula toda la columna desde la edad más alta.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-3))

## äₓ y aₓ, temporales y diferidas

*Diagrama: **Los términos de $\ddot a_{65}$ y su suma.** Arriba, cada pago vale hoy $v^k\,{}_kp_{65}$ (barras), menos que $v^k$ (línea punteada) porque puede no cobrarse. Abajo, la suma acumulada sube hasta $13{,}5498$ y se aplana: con 20 pagos ya vale $11{,}89$ y con 40, $13{,}55$. La perpetuidad $1/d=21$ queda muy por encima.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-4))

La renta **vencida** (*whole life annuity-immediate*) paga al final de cada año vivido, en $1,2,\dots,K_x$:

$$
a_x=\sum_{k=1}^{\infty}v^k\,{}_kp_x=\ddot a_x-1,\tag{8.3}
$$

porque el primer pago de la anticipada, el del instante 0, es seguro y vale 1. Con la SULT, $\ddot a_{65}=13{,}549790$ y $a_{65}=12{,}549790$. Las dos se relacionan por una **recurrencia** que permite construir la columna de rentas de la edad más alta hacia abajo:

**Proposición 8.5** (recurrencia de la renta). $\ddot a_x=1+v\,p_x\,\ddot a_{x+1}$.

**Demostración · [Proposición 8.5](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#mact08-rec).** Separando el primer término, $\ddot a_x=1+\sum_{k\ge1}v^k\,{}_kp_x$. Como ${}_kp_x=p_x\,{}_{k-1}p_{x+1}$, con $j=k-1$ queda $\sum_{k\ge1}v^k\,{}_kp_x=v\,p_x\sum_{j\ge0}v^j\,{}_jp_{x+1}=v\,p_x\,\ddot a_{x+1}$. $\blacksquare$

∎

La recurrencia se lee así: hoy cobro 1 seguro, y si llego a mañana (probabilidad $p_x$) tengo una renta nueva de un año más, descontada un año. Con la SULT: $\ddot a_{35}=18{,}9728$, $\ddot a_{55}=16{,}0599$, $\ddot a_{65}=13{,}5498$, $\ddot a_{75}=10{,}3178$ y $\ddot a_{85}=6{,}7993$: de los 55 a los 85 años cada década le quita al valor de la renta entre el 16 y el 34 %, porque quedan menos pagos por hacer.

La renta **temporal** (*temporary annuity*) limita los pagos a $n$ años, y la **diferida** (*deferred annuity*) los empieza a pagar después de $n$ años:

$$
\begin{aligned}
\ddot a_{x:\overline{n}|}&=\sum_{k=0}^{n-1}v^k\,{}_kp_x,\\
{}_{n|}\ddot a_x&=\sum_{k=n}^{\infty}v^k\,{}_kp_x={}_nE_x\,\ddot a_{x+n},
\end{aligned}\tag{8.4}
$$

con ${}_nE_x=v^n\,{}_np_x$ el dotal puro del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html). La igualdad de la derecha se ve con $k=n+j$: $v^{n+j}\,{}_{n+j}p_x=\bigl(v^n\,{}_np_x\bigr)\bigl(v^j\,{}_jp_{x+n}\bigr)$, y sumar sobre $j$ da $\ddot a_{x+n}$. Una diferida es un dotal puro que, al cumplirse, entrega una renta. Las dos piezas suman la vitalicia: $\ddot a_x=\ddot a_{x:\overline{n}|}+{}_{n|}\ddot a_x$.

Con los conmutativos del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) las tres rentas son cocientes, porque $v^k\,{}_kp_x=D_{x+k}/D_x$. Con $N_x=\sum_{k\ge0}D_{x+k}$ (la columna $D$ sumada hacia atrás):

$$
\ddot a_x=\frac{N_x}{D_x},\qquad \ddot a_{x:\overline{n}|}=\frac{N_x-N_{x+n}}{D_x},\qquad {}_{n|}\ddot a_x=\frac{N_{x+n}}{D_x}.\tag{8.5}
$$

Con la SULT al 5 %, $D_{65}=3\,967{,}29$, $N_{65}=53\,755{,}91$ y $N_{75}=22\,638{,}43$ dan $\ddot a_{65}=13{,}549790$, la temporal a 10 años $(53\,755{,}91-22\,638{,}43)/3\,967{,}29=7{,}843516$ y la diferida $22\,638{,}43/3\,967{,}29=5{,}706274$: los valores de la figura siguiente.

*Diagrama: **Temporal más diferida.** Arriba, la renta de Emilia a los 35 años: $\ddot a_{35}=18{,}9728$ se parte en la temporal a 30 años, $15{,}9944$, y la diferida a los 65, ${}_{30}|\ddot a_{35}={}_{30}E_{35}\,\ddot a_{65}=0{,}2198\times13{,}5498=2{,}9784$. Abajo, a los 65 años: la temporal a 10 años, $7{,}8435$, y la diferida, $5{,}7063$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-5))

**Ejemplo 8.6** (la renta de Emilia, primer intento (pagos anuales)). Si Emilia quisiera 12 000 dólares **al año**, el 1 de marzo de cada año desde los 65, el capital que necesita el día en que empieza es $12\,000\,\ddot a_{65}=162\,597{,}48$. Hoy, ${}_{30}E_{35}=0{,}219810$ (el 5 % y la probabilidad de llegar, que es 0,950008, hacen que cada dólar de los 65 valga hoy 22 centavos) y la prima única es $12\,000\cdot{}_{30|}\ddot a_{35}=12\,000\times2{,}978386=35\,740{,}63$. Pagos mensuales, como pide Emilia, valen algo menos: se verá en la sección de rentas fraccionadas.

## La identidad A = 1 − d ä (demostración)

La renta y el seguro de muerte de [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) parecen productos opuestos, pero dependen de la misma variable. El seguro de vida entera de 1 pagado al final del año de la muerte tiene valor actual $Z_x=v^{K_x+1}$ y VAA $A_x=E[Z_x]$.

**Teorema 8.7** (A = 1 − d ä). Para toda edad $x$ y toda tasa $i>0$,

$$
A_x=1-d\,\ddot a_x,\tag{8.6}
$$

o, lo que es igual, $d\,\ddot a_x+A_x=1$.

**Demostración · [Teorema 8.7](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#mact08-A).** De [(8.1)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-Y), $d\,Y_x=1-v^{K_x+1}=1-Z_x$, una igualdad entre variables aleatorias que vale en todo resultado posible. Tomando esperanzas, $d\,E[Y_x]=1-E[Z_x]$, es decir, $d\,\ddot a_x=1-A_x$. $\blacksquare$

∎

Dos corolarios inmediatos. El primero permite calcular una renta a partir de un seguro y al revés: $\ddot a_x=(1-A_x)/d$. Con $A_{35}=0{,}096535$ del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) y $1/d=21$ (porque $i=5\,\%$), $\ddot a_{35}=21\,(1-0{,}096535)=18{,}9728$; con $A_{65}=0{,}354772$, $\ddot a_{65}=13{,}5498$. El segundo es la **varianza**: como $Y_x=(1-Z_x)/d$ es una función lineal de $Z_x$,

$$
\operatorname{Var}(Y_x)=\frac{\operatorname{Var}(Z_x)}{d^2}=\frac{{}^2A_x-A_x^2}{d^2}.\tag{8.7}
$$

Para Emilia, $\operatorname{Var}(Y_{35})=2{,}9518$ (desviación $1{,}7181$, el 9,1 % de la media) y para una persona de 65, $\operatorname{Var}(Y_{65})=12{,}4973$ (desviación $3{,}5352$, el 26 % de la media): **cuanto mayor es la persona, más incierto es el número de pagos** en proporción a lo que vale la renta.

**Observación 8.8** (dos caras de la misma variable). $Y_x$ y $Z_x$ están perfectamente correlacionadas (con signo opuesto): conocer el valor de una es conocer el de la otra. No son dos riesgos distintos. No cubre a una persona contra su propio riesgo: un seguro a una persona y una renta a otra de la misma edad no se compensan entre sí, porque cada una vive o muere por su cuenta. Lo que sí hacen es cubrir a la cartera frente a un **cambio general de la mortalidad**: si todos viven más de lo previsto, pierde la renta y gana el seguro de muerte, y al revés. Por la misma relación, el **precio por dólar** de uno determina el del otro. También permite anticipar el [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html): la prima nivelada de un seguro de vida entera es $P_x=A_x/\ddot a_x=1/\ddot a_x-d$; con Emilia, $1/18{,}972774-0{,}047619=0{,}005088$, es decir, 508,81 por 100 000 de suma asegurada.

*Diagrama: **A + d·ä = 1.** A la izquierda, para edades de 20 a 100 años y $i=5\,\%$, dos áreas apiladas que suman 1: el seguro $A_x$, que sube con la edad de 0,05 a 0,87, y la renta descontada $d\,\ddot a_x$, que baja. A la derecha, para Emilia (35 años), las dos piezas con tasas del 3, 5 y 7 %: $A$ vale 0,2309, 0,0965 y 0,0445.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-6))

> **Laboratorio interactivo: A = 1 − d ä: mueve la tasa y la edad y mira las dos piezas sumar siempre uno**
>
> Con los deslizadores de tasa técnica (1 a 10 %) y de edad (20 a 100), el laboratorio calcula $A_x$ por suma directa y $\ddot a_x$ por la recurrencia, sin usar la identidad, y las apila en dos gráficas: una por edad y otra por tasa. La lectura muestra que $A+d\ddot a=1$ con seis decimales. El botón «El caso de Emilia» pone 35 años y 5 %. ¿A qué edad el seguro pesa más que la renta descontada con $i=5\,\%$? ¿Por qué al subir la tasa baja $A$ y sube $d\ddot a$? ¿Qué pasa con $d\ddot a$ cuando la edad se acerca a 100?
>
> A se calcula directamente, sumando v^k+1 · ₖ|q; ä, por la recurrencia ä_x = 1 + v p_x ä_x+1, sin usar la identidad. Que sumen uno es el resultado de la demostración de la sección.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-lab-1

## Rentas fraccionadas y la aproximación de Woolhouse

Una renta de 1 000 al mes no es una renta anual: paga cada mes, por adelantado, y el dinero llega antes. La **renta fraccionada** (*annuity payable $m$ times a year*) de 1 al año, pagadera en $m$ cuotas de $1/m$ al inicio de cada $m$-ésimo de año, vale

$$
\ddot a^{(m)}_x=\frac1m\sum_{j=0}^{\infty}v^{j/m}\,{}_{j/m}p_x.\tag{8.8}
$$

Para evaluarla hacen falta las probabilidades de supervivencia en edades **fraccionarias**, ${}_{j/m}p_x$. Con una tabla por edades enteras se usa uno de los supuestos del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html): la distribución uniforme de muertes (DUM, *uniform distribution of deaths*, UDD), la fuerza constante o Balducci; con la SULT, que es una ley de Makeham, se calcula exacta con ${}_tp_x=\exp\bigl(-At-Bc^x(c^t-1)/\ln c\bigr)$. Para $x=65$: $\ddot a^{(2)}=13{,}2964$, $\ddot a^{(4)}=13{,}1705$ y $\ddot a^{(12)}=13{,}0870$, frente a $\ddot a_{65}=13{,}5498$ de la anual. Cuantos más pagos por año, menos vale la renta: la anual paga el 1 de cada año **de una vez, al inicio**, y la fraccionada reparte ese mismo 1 en cuotas de $1/m$ a lo largo del año, de modo que, en promedio, cada dólar se cobra más tarde y vale menos hoy.

*Diagrama: **Pagar por mes retrasa el dinero.** A la izquierda, cuatro años: la renta anual (flechas de 1 al inicio de cada año) y la mensual (doce cuotas de 1/12 por año). El pago de cada año llega en promedio 11/24 de año **después** que el único pago anual (pagos en $0,1/12,\dots,11/12$ del año: promedio $11/24$). A la derecha, la escalera de Woolhouse para $x=65$, $m=12$: $13{,}549790-0{,}458333=13{,}091457$ y, con el término de $\mu_{65}$, $13{,}086955$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-7))

Para no calcular con $\,{}_{t}p_x$ fraccionarias, **Woolhouse** propuso una aproximación que usa solo el valor anual $\ddot a_x$ y la fuerza de mortalidad en $x$.

**Teorema 8.9** (aproximación de Woolhouse). Con $\delta=\ln(1+i)$,

$$
\ddot a^{(m)}_x\approx\ddot a_x-\frac{m-1}{2m}-\frac{m^2-1}{12m^2}\,(\mu_x+\delta).\tag{8.9}
$$

Con el primer término se obtiene la aproximación de **dos términos** y con el segundo, la de **tres términos**.

**Demostración · [Teorema 8.9](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#mact08-wool).** Se usa la **fórmula de Euler-Maclaurin**, que se enuncia sin demostrar (*Euler-Maclaurin formula*): si $f$ es suave y $f^{(k)}(t)\to0$ cuando $t\to\infty$, para un paso $h>0$

$$
h\sum_{j=0}^{\infty}f(jh)=\int_0^{\infty}f(t)\,dt+\frac h2f(0)-\frac{h^2}{12}f'(0)+\frac{h^4}{720}f'''(0)-\cdots\tag{8.10}
$$

(una serie asintótica: sus primeros términos dan una aproximación muy precisa). Sea $f(t)=v^t\,{}_tp_x$. Con $h=1$ la suma es $\ddot a_x$; con $h=1/m$, es $\ddot a^{(m)}_x$. Restando las dos expresiones, la integral (que no depende de $h$) se cancela:

$$
\ddot a^{(m)}_x-\ddot a_x=\Bigl(\frac1{2m}-\frac12\Bigr)f(0)-\Bigl(\frac1{12m^2}-\frac1{12}\Bigr)f'(0)+\cdots=-\frac{m-1}{2m}\,f(0)+\frac{m^2-1}{12m^2}\,f'(0)+\cdots.
$$

Pero $f(0)=1$ y, como $\dfrac{d}{dt}\,{}_tp_x=-\mu_{x+t}\,{}_tp_x$ y $\dfrac{d}{dt}v^t=-\delta v^t$, $f'(0)=-(\delta+\mu_x)$. Sustituyendo se obtiene [(8.9)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-wool). El término siguiente lleva $f'''(0)$ y el factor $(1-m^{-4})/720$: es de orden 10⁻⁷ a las edades usuales. $\blacksquare$

∎

El primer término, $(m-1)/(2m)$, es el que más pesa: es el adelanto promedio de los pagos, y para $m=12$ vale $11/24=0{,}458333$. El segundo corrige por la pendiente de $f$, y su factor es $143/1728=0{,}082755$ para $m=12$; con $\delta+\mu_{65}=0{,}054395$ aporta $0{,}004501$. Con la SULT y $x=65$:

| $m$ | exacta | dos términos | tres términos |
|---|---|---|---|
| 2 | 13,296391 | 13,299790 (error +0,003400) | 13,296390 |
| 4 | 13,170541 | 13,174790 (+0,004249) | 13,170540 |
| 12 | 13,086955 | 13,091457 (+0,004501) | 13,086955 |

Con tres términos el error es de menos de $2\cdot10^{-7}$ a los 65 años y se mantiene así hasta los 75; con dos términos el error crece con la edad, porque $\mu_x$ crece: con $m=12$ es $+0{,}004069$ a los 35 años, $+0{,}004501$ a los 65, $+0{,}006629$ a los 80 y $+0{,}012338$ a los 90. En dinero, con dos términos el capital de la renta de Emilia sale 54,02 dólares más alto: despreciable, pero sistemático.

*Diagrama: **El error de Woolhouse según la edad.** Con dos términos (izquierda, en milésimas) el error es positivo y crece con la edad: con $m=12$, de $4{,}1$ a los 25 años a $12{,}3$ a los 90. Con tres términos (derecha, en diezmillonésimas) ronda $-1{,}6$ a $-1{,}8$ hasta los 75 años y sube a 7,7 a los 90. Las curvas de $m=2$, 4 y 12 se parecen: el error casi no depende de $m$ cuando $m\ge2$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-8))

**Ejemplo 8.10** (la renta mensual de Emilia). Mil dólares al mes son 12 000 al año pagados en 12 cuotas por adelantado: el capital a los 65 años es

$$
12\,000\,\ddot a^{(12)}_{65}=12\,000\times13{,}086955=157\,043{,}47,
$$

que es **5 554,01 menos** que los 162 597,48 de la renta anual. Si los pagos fueran por mes **vencido**, $a^{(12)}_{65}=\ddot a^{(12)}_{65}-1/12=13{,}003622$ y el capital sería 156 043,47. Hoy, el 1 de marzo de 2028, la renta mensual diferida 30 años tiene factor ${}_{30|}\ddot a^{(12)}_{35}={}_{30}E_{35}\,\ddot a^{(12)}_{65}=0{,}219810\times13{,}086955=2{,}876650$ y la **prima única** es $12\,000\times2{,}876650=34\,519{,}80$. Si en vez de eso paga una prima al inicio de cada año, mientras viva, durante 30 años, la **prima anual** $\Pi$ cumple $\Pi\,\ddot a_{35:\overline{30}|}=34\,519{,}80$ (el principio de equivalencia que se desarrolla en el [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html)): $\Pi=34\,519{,}80/15{,}994388=2\,158{,}24$. Primera cuota el 1 de marzo de 2028, última el 1 de marzo de 2057, primer cobro el 1 de marzo de 2058.

> **Laboratorio interactivo: Woolhouse: cambia m y compara la renta fraccionada exacta con la aproximación**
>
> Con los deslizadores de edad (25 a 90), de pagos por año $m$ (1, 2, 4, 12, 52 o 365) y de tasa técnica, el laboratorio calcula la renta fraccionada exacta con la SULT, la aproximación de dos términos y la de tres, y dibuja el error de cada una según la edad, con la edad elegida marcada. El botón «El caso de Emilia» pone 65 años, $m=12$ y 5 %: exacta 13,086955, dos términos 13,091457 (error 0,004501) y tres términos 13,086955. ¿Con qué edades es peor la aproximación de dos términos? ¿Cambia mucho el error al pasar de $m=12$ a $m=365$? ¿Y la renta?
>
> Exacta: suma de v^j/m · ₍ⱼ/ₘ₎p_x / m con la SULT. Woolhouse, 2 términos: ä_x − (m − 1)/(2m). 3 términos: se resta además (m² − 1)/(12m²) · (δ + μ_x). Con m = 1 las tres coinciden: la renta anual.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-lab-2

### Práctica (en la terminal): Compara en Python la renta mensual exacta con Woolhouse de dos y de tres términos

Vas a calcular la renta mensual exacta con la SULT (la suma de [(8.8)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-frac) con las supervivencias de Makeham), a compararla con las dos aproximaciones de Woolhouse a varias edades, a obtener el capital de la renta de Emilia y a dibujar el error según la edad. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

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

1. Guarda este programa como `rentas.py`.

```
# Cap. 8: renta mensual exacta frente a la aproximación de Woolhouse (SULT, i = 5 %)
# Uso: python rentas.py   (escribe woolhouse.png)
import numpy as np
import matplotlib.pyplot as plt
import act

i = 0.05
v = 1 / (1 + i)
delta = np.log(1 + i)
OMEGA = 121                                    # la SULT termina en 120: nadie llega a 121

def renta(x, m=1):
    """Renta anticipada vitalicia de 1 al año, pagadera m veces al año: suma exacta de v^t · tpx / m."""
    t = np.arange(0, (OMEGA - x) * m) / m
    return float((act.tpx(t, x) * v ** t).sum() / m)

def woolhouse(x, m, terminos=2):
    w = renta(x) - (m - 1) / (2 * m)           # 2 términos: se quita el adelanto medio
    if terminos == 3:
        w -= (m * m - 1) / (12 * m * m) * (delta + act.mu(x))
    return w

print("Renta anual anticipada: ä35 = %.6f, ä65 = %.6f" % (renta(35), renta(65)))
print("\n  x   m   exacta      Woolhouse 2    error 2     Woolhouse 3    error 3")
for m in (4, 12):
    for x in (35, 50, 65, 80, 90):
        ex = renta(x, m)
        w2, w3 = woolhouse(x, m, 2), woolhouse(x, m, 3)
        print(f"{x:3d} {m:3d}  {ex:9.6f}  {w2:11.6f}  {w2 - ex:+10.6f}  {w3:11.6f}  {w3 - ex:+10.2e}")

# la renta de Emilia: 1 000 al mes desde los 65 (12 000 al año, mensual anticipada)
print("\nCapital a los 65: 12 000 · ä(12)65 = %.2f" % (12000 * renta(65, 12)))
print("Con la renta anual (12 000 de una vez cada año): %.2f" % (12000 * renta(65)))
print("Con Woolhouse de 2 términos: %.2f (se equivoca en %.2f)" % (12000 * woolhouse(65, 12), 12000 * (woolhouse(65, 12) - renta(65, 12))))

# el error por edad, m = 12
edades = np.arange(25, 91)
e2 = np.array([woolhouse(x, 12, 2) - renta(x, 12) for x in edades])
e3 = np.array([woolhouse(x, 12, 3) - renta(x, 12) for x in edades])
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(edades, 1000 * e2, color="tab:blue")
ax[0].set(title="Woolhouse, 2 términos (m = 12)", xlabel="edad", ylabel="error · 1 000")
ax[1].plot(edades, 1e7 * e3, color="tab:green")
ax[1].set(title="Woolhouse, 3 términos (m = 12)", xlabel="edad", ylabel="error · 10 000 000")
for a in ax:
    a.axhline(0, color="gray", lw=0.8)
plt.tight_layout()
plt.savefig("woolhouse.png", dpi=130)
plt.show()
```

2. Córrelo:

```
python rentas.py
```

**Qué observar:** que la renta anual es $\ddot a_{35}=18{,}972774$ y $\ddot a_{65}=13{,}549790$, y que a los 65 años con $m=12$ la exacta es $13{,}086955$, Woolhouse de dos términos $13{,}091457$ (error $+0{,}004501$) y de tres $13{,}086955$ (error de $-1{,}8\cdot10^{-7}$); que el error de dos términos crece con la edad, de $+0{,}0041$ a los 35 años a $+0{,}0123$ a los 90, mientras el de tres términos se mantiene por debajo de $10^{-6}$ entre los 25 y los 90 años; que el capital de la renta de Emilia es $157\,043{,}47$ con pagos mensuales y $162\,597{,}48$ con pagos anuales, y que la aproximación de dos términos lo deja $54{,}02$ por encima. Compara con la figura de esta sección.

> **Laboratorio interactivo: Mueve la edad de jubilación y mira el valor de la renta y el capital que hace falta para comprarla**
>
> Con los deslizadores de edad de jubilación (de 50 a 80 años), de renta mensual (de 200 a 3 000 dólares) y de tasa técnica (3 a 7 %), el laboratorio calcula el factor de la renta mensual anticipada, el capital que hace falta el día en que empieza y, con la edad de Emilia de 35 años, la prima única de hoy y la prima anual durante los años que faltan, con dos curvas que se mueven con la edad. El factor mensual es el de esta sección: el de una renta pagada cada mes por adelantado. El botón «El caso de Emilia» pone 65 años, 1 000 dólares y 5 %: 157 043,47 de capital, 34 519,80 de prima única y 2 158,24 de prima anual. ¿Cuánto baja el capital por cada año que se retrasa la jubilación de 65 a 66? ¿Por qué la prima única de hoy baja mucho más rápido que el capital? ¿Qué pasa con la renta cuando la tasa baja de 5 % a 3 %?
>
> La renta es mensual anticipada y vitalicia; el valor es el exacto con la SULT (la ley de Makeham, sin aproximar), tasa técnica i. «Hoy» es el 1 de marzo de 2028, cuando Emilia cumple 35 años; la prima única es el valor de la renta a los 35 años, descontado y ponderado por la probabilidad de llegar con vida, y la anual se paga al inicio de cada año, mientras viva, hasta los r − 1 años.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-lab-3

## Rentas continuas

En el límite $m\to\infty$ los pagos se vuelven un caudal: la renta **continua** (*continuous annuity*) de 1 al año paga $dt$ en cada instante en que la persona vive, y su valor es

$$
\bar a_x=\int_0^{\infty}v^t\,{}_tp_x\,dt=E\bigl[\bar a_{\overline{T_x}|}\bigr],\qquad \bar a_{\overline{t}|}=\frac{1-v^t}{\delta}.\tag{8.11}
$$

Es la renta cierta continua de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/07-rentas-fraccionadas-y-continuas.html) con duración $T_x$ aleatoria. Se usa en teoría (las ecuaciones diferenciales del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html) y los modelos multiestado del cap. 18 son continuos) y como aproximación a pagos muy frecuentes.

**Teorema 8.11** (Ā = 1 − δ ā). Con $\bar A_x=E[v^{T_x}]$, el seguro pagadero en el momento de la muerte,

$$
\bar A_x=1-\delta\,\bar a_x.\tag{8.12}
$$

**Demostración · [Teorema 8.11](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#mact08-Abar).** El valor actual de la renta continua es $\bar Y_x=(1-v^{T_x})/\delta$. Despejando, $\delta\bar Y_x=1-v^{T_x}$ en todo resultado posible. Se toman esperanzas: $\delta\,\bar a_x=1-\bar A_x$. $\blacksquare$

∎

Es la versión continua de $A=1-d\ddot a$, con $\delta$ en lugar de $d$, y lleva a la misma pareja: lo que se calcula en uno se calcula en el otro. Con la SULT y 35 años, $\bar a_{35}=18{,}468676$, y $1-\delta\bar a_{35}=0{,}098910$, el valor **exacto** de $\bar A_{35}$ del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html). Si se usa la DUM de ese capítulo, $\bar A_{35}\approx(i/\delta)A_{35}=0{,}098928$ y entonces $\bar a_{35}\approx18{,}468306$: una diferencia de 0,0004 sobre 18,47 (dos cienmilésimas en términos relativos).

Con $m\to\infty$ en [(8.9)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-wool), $(m-1)/(2m)\to1/2$ y $(m^2-1)/(12m^2)\to1/12$, de modo que

$$
\bar a_x\approx\ddot a_x-\frac12-\frac{\mu_x+\delta}{12},\tag{8.13}
$$

con la que $\bar a_{65}\approx13{,}549790-0{,}5-0{,}004533=13{,}045257$, idéntico al exacto $13{,}045257$ a seis decimales. Una renta de 12 000 al año pagada de manera continua costaría $12\,000\,\bar a_{65}=156\,543{,}09$ a los 65 años, 500,38 menos que la mensual: pagar cada vez más seguido retrasa, en promedio, cada pago respecto del anticipado. La figura de la sección de rentas completas muestra cómo $\ddot a^{(m)}_{65}$ converge a $\bar a_{65}$ a medida que $m$ crece.

## Rentas garantizadas y rentas con términos ciertos

Una persona que compra una renta vitalicia y muere al día siguiente pierde su capital. Para quitar ese temor, las aseguradoras venden rentas **garantizadas** (*guaranteed annuities*, también *certain-and-life annuities*): se pagan los primeros $n$ años **vivo o muerto** (a la persona o a sus herederos) y, pasados esos $n$ años, mientras la persona viva. Son rentas «con términos ciertos»: los primeros pagos son ciertos, como los de una renta cierta, y los siguientes dependen de la vida.

**Definición 8.12** (renta garantizada). La **renta anticipada con $n$ años garantizados** para $(x)$ es la suma de una renta cierta de $n$ pagos y una renta vitalicia diferida $n$ años:

$$
\ddot a^{\,\mathrm{gar}(n)}_x=\ddot a_{\overline{n}|}+{}_{n|}\ddot a_x=\ddot a_{\overline{n}|}+{}_nE_x\,\ddot a_{x+n}.\tag{8.14}
$$

El costo de la garantía es el valor actual de los pagos que se hacen **aunque la persona haya muerto**:

**Proposición 8.13** (lo que cuesta la garantía)

$$
\ddot a^{\,\mathrm{gar}(n)}_x=\ddot a_x+\sum_{k=0}^{n-1}v^k\,{}_kq_x.\tag{8.15}
$$

**Demostración · [Proposición 8.13](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#mact08-costo).** De [(8.4)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-td), $\ddot a_x=\ddot a_{x:\overline{n}|}+{}_{n|}\ddot a_x$, de modo que ${}_{n|}\ddot a_x=\ddot a_x-\sum_{k=0}^{n-1}v^k\,{}_kp_x$. Además $\ddot a_{\overline{n}|}=\sum_{k=0}^{n-1}v^k$. Sumando, $\ddot a^{\,\mathrm{gar}(n)}_x=\ddot a_x+\sum_{k=0}^{n-1}v^k\bigl(1-{}_kp_x\bigr)=\ddot a_x+\sum_{k=0}^{n-1}v^k\,{}_kq_x$. $\blacksquare$

∎

Cada término $v^k\,{}_kq_x$ es un pago de los $n$ años ciertos descontado y ponderado por la probabilidad de que la persona **ya haya muerto** en ese momento: eso es lo que paga de más la aseguradora. Con la SULT, a los 65 años, 10 años garantizados cuestan $\ddot a^{\,\mathrm{gar}(10)}_{65}=\ddot a_{\overline{10}|}+{}_{10}E_{65}\,\ddot a_{75}=8{,}107822+0{,}553052\times10{,}317785=13{,}814095$ contra $13{,}549790$ sin garantía: $0{,}264305$ más, el $1{,}95\,\%$. A los 85 años, con los mismos 10 años, el costo sube a $31{,}13\,\%$, porque la probabilidad de morir en esos 10 años es 0,6539 (a los 65 años es 0,0991).

*Diagrama: **Diez años garantizados a los 65.** A la izquierda, la línea de tiempo: los 10 primeros pagos se hacen vivo o muerto (renta cierta, $8{,}1078$) y a partir de los 75 años solo si vive (diferida, $5{,}7063$); en total $13{,}8141$ contra $13{,}5498$. A la derecha, cuánto encarece la garantía según los años ciertos $n$ y la edad: a los 65 años y $n=10$, 1,95 %; a los 85, 31,13 %.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-9))

Sobreprecio de la garantía (porcentaje sobre $\ddot a_x$; renta anual anticipada, SULT, 5 %):

| edad | 5 años | 10 años | 15 años | 20 años |
|---|---|---|---|---|
| 55 | 0,12 | 0,55 | 1,34 | 2,56 |
| 65 | 0,42 | 1,95 | 4,71 | 8,81 |
| 75 | 1,70 | 7,63 | 17,50 | 30,27 |
| 85 | 7,71 | 31,13 | 62,25 | 92,57 |

**Ejemplo 8.14** (Emilia pide 10 años ciertos). Con la renta mensual, 10 años garantizados a los 65 años valen $\ddot a^{(12),\mathrm{gar}(10)}_{65}=13{,}379062$ contra $13{,}086955$ sin garantía: el capital pasa de 157 043,47 a **160 548,74** (3 505,28 más, el 2,23 %). Hoy, la prima única sube de 34 519,80 a **35 290,30** y la prima anual durante 30 años, de 2 158,24 a **2 206,42**: 48,18 dólares al año más por asegurar que si Emilia muere a los 66, la renta se pague hasta los 75 a quien ella designe. Esa garantía vale poco porque a los 65 años es improbable morir pronto; a los 85 valdría casi un tercio del precio.

> **Laboratorio interactivo: Renta garantizada: agrega años ciertos y mira cuánto encarece la renta según la edad**
>
> Antes de mover nada hay que apostar: ¿cuánto más cuesta a los 85 años una renta con 10 años garantizados? Con los deslizadores de edad (50 a 90) y de años ciertos (0 a 25), el laboratorio calcula el precio de la renta con garantía ($\ddot a_{\overline n|}+{}_nE_x\ddot a_{x+n}$), el sobreprecio y la probabilidad de morir dentro de los $n$ años, y dibuja el precio según los años ciertos y el sobreprecio porcentual para las edades 55, 65, 75 y 85. El botón «Revelar» pone 85 años y 10 años. El botón «El caso de Emilia» pone 65 y 10 años: 13,814095 y 1,95 %. ¿A qué edad la garantía de 5 años ya cuesta más del 5 %? ¿Por qué la curva se acelera?
>
> Precio = ä_n| + ₙE_x · ä_x+n: los n primeros pagos se hacen vivo o muerto y a partir de entonces, solo si vive. La renta mensual de la lectura usa los pagos mensuales exactos con la SULT, con i = 5 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-lab-4

## Rentas completas

En una renta vencida o anticipada, el último pago se hace entero o no se hace. Si la persona muere a mitad del año o del mes, queda un tramo sin pagar (en la vencida) o ya pagado (en la anticipada). Las **rentas completas** (*complete annuities*) y **prorrateables** (*apportionable annuities*) corrigen eso con un pago proporcional al tiempo vivido:

- la **renta completa vencida** $\mathring a_x$ paga 1 al final de cada año vivido y, además, en el momento de la muerte, la parte devengada del año en curso: $T_x-K_x$;
- la **renta anticipada prorrateable** (*apportionable annuity-due*) $\ddot a^{\,\mathrm{ap}}_x$ paga 1 al inicio de cada año y, a la muerte, devuelve la parte no devengada: $K_x+1-T_x$.

Con $S=T_x-K_x\in(0,1)$ la fracción de año vivida en el año de la muerte, sus valores son

$$
\mathring a_x=a_x+E\bigl[v^{T_x}\,S\bigr],\qquad \ddot a^{\,\mathrm{ap}}_x=\ddot a_x+E\bigl[v^{T_x}\,(1-S)\bigr].\tag{8.16}
$$

Se calculan con la integral de $v^t\,{}_tp_x\,\mu_{x+t}\,dt$ ponderada por la fracción. Con la DUM, $S$ es uniforme en $(0,1)$ e independiente de $K_x$, y $v^{T_x}=v^{K_x+1}(1+i)^{1-S}$, de modo que

$$
E\bigl[v^{T_x}S\bigr]=A_x\int_0^1s\,(1+i)^{1-s}\,ds=A_x\,\frac{i-\delta}{\delta^2},\qquad E\bigl[v^{T_x}(1-S)\bigr]=A_x\,\frac{(1+i)(\delta-1)+1}{\delta^2}.\tag{8.17}
$$

(La primera integral sale con $u=1-s$ y por partes: $\int_0^1(1-u)e^{\delta u}\,du=(e^\delta-1-\delta)/\delta^2=(i-\delta)/\delta^2$; la segunda es $\int_0^1u\,e^{\delta u}du=\bigl(e^\delta(\delta-1)+1\bigr)/\delta^2$.) Con $i=5\,\%$ los coeficientes valen $0{,}508232$ y $0{,}516565$: cerca de $\tfrac12(1+i)^{1/2}=0{,}512348$, el adelanto que da suponer que la muerte llega a mitad de año.

Con la SULT a los 65 años, $A_{65}=0{,}354772$, y los valores exactos por integración son $\mathring a_{65}=12{,}731083$ y $\ddot a^{\,\mathrm{ap}}_{65}=13{,}732017$; con la DUM salen $12{,}730096$ y $13{,}733053$. La figura ordena todas las rentas de los 65 años:

$$
a_{65}=12{,}5498<\mathring a_{65}=12{,}7311<\bar a_{65}=13{,}0453<\ddot a_{65}=13{,}5498<\ddot a^{\,\mathrm{ap}}_{65}=13{,}7320.
$$

La completa vencida queda entre la vencida y la continua porque paga lo devengado **al morir** y no minuto a minuto; la prorrateable queda por encima de la anticipada, porque devuelve parte del último pago. En una renta mensual el tramo en juego es de un mes y no de un año, así que el ajuste es aproximadamente un doceavo del anual: por eso el último pago de una pensión se prorratea por los días del mes vividos, y los sistemas de nómina de pensiones lo hacen como parte del cálculo.

*Diagrama: **De pagar por años a pagar sin parar, y el orden de las rentas.** A la izquierda, $\ddot a^{(m)}_{65}$ según los pagos por año: 13,550 con 1, 13,296 con 2, 13,171 con 4, 13,087 con 12, 13,055 con 52 y 13,047 con 365, que se acerca a la renta continua $\bar a_{65}=13{,}0453$ (línea punteada). A la derecha, las cinco rentas del asegurado de 65 años en orden: vencida, completa vencida, continua, anticipada y anticipada prorrateable.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#08-diagrama-10))

> **En la práctica.** **Dónde vive esto.** Los precios de las rentas vitalicias se calculan con factores por edad y sexo que sacan de tablas de mortalidad de rentistas y de curvas de tasas: eso es lo que consulta el módulo de cotización de una aseguradora, y lo que usa el motor de pagos de pensiones al calcular el último pago proporcional. En R, el paquete `lifecontingencies` (`axn` calcula rentas vitalicias, temporales y diferidas sobre una tabla de mortalidad); las tablas públicas de la Society of Actuaries están en [mort.soa.org](https://mort.soa.org/); las plataformas de modelación actuarial de la industria (Prophet, de la empresa FIS, *Fidelity National Information Services*; AXIS (el sistema de Moody's) y MG-ALFA (el de Milliman)) proyectan los pagos de rentas póliza por póliza. En varios países de América Latina con cuentas individuales de pensión (como Chile y Perú) el afiliado puede usar su saldo para comprar una renta vitalicia a una aseguradora: el precio es exactamente lo que este capítulo calcula, más los gastos. La administración de las pólizas de renta está en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

## Ejercicios

**Ejercicio 8.1** ★☆☆. Con $A_{65}=0{,}354772$ y $i=5\,\%$, calcula $\ddot a_{65}$ y $a_{65}$.

**Pista.** Con $i=5\,\%$, $d=1/21$. Usa [(8.6)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-A).

**Solución.** $\ddot a_{65}=21\,(1-0{,}354772)=13{,}5498$ y $a_{65}=\ddot a_{65}-1=12{,}5498$.

**Ejercicio 8.2** ★☆☆. ¿Cuánto cuesta hoy una renta vitalicia de 12 000 dólares al año para Emilia, de 35 años, pagada **por adelantado** y que empieza hoy? ¿Y si se paga al final de cada año? Usa $\ddot a_{35}=18{,}972774$.

**Pista.** Anticipada: $12\,000\,\ddot a_{35}$. Vencida: $12\,000\,a_{35}$.

**Solución.** Anticipada: $12\,000\times18{,}972774=227\,673{,}28$. Vencida: $12\,000\times17{,}972774=215\,673{,}28$. La diferencia, 12 000, es el primer pago, que el que paga por adelantado cobra hoy con seguridad.

**Ejercicio 8.3** ★★☆. Con $q_{64}=0{,}005288$, $i=5\,\%$ y $\ddot a_{65}=13{,}549790$, calcula $\ddot a_{64}$ con la recurrencia.

**Pista.** $\ddot a_{64}=1+v\,p_{64}\,\ddot a_{65}$, con $p_{64}=1-q_{64}$ y $v=1/1{,}05$.

**Solución.** $\ddot a_{64}=1+\dfrac{0{,}994712}{1{,}05}\times13{,}549790=1+0{,}947345\times13{,}549790=13{,}8363$, que coincide con el valor directo $13{,}836323$.

**Ejercicio 8.4** ★★☆. Demuestra que ${}_{n|}\ddot a_x={}_nE_x\,\ddot a_{x+n}$ y calcula ${}_{10|}\ddot a_{65}$ con ${}_{10}E_{65}=0{,}553052$ y $\ddot a_{75}=10{,}317785$. Comprueba que, con $\ddot a_{65:\overline{10}|}=7{,}843516$, la suma da $\ddot a_{65}$.

**Pista.** En $\sum_{k\ge n}v^k\,{}_kp_x$ pon $k=n+j$ y usa ${}_{n+j}p_x={}_np_x\,{}_jp_{x+n}$.

**Solución.** ${}_{n|}\ddot a_x=\sum_jv^{n+j}\,{}_{n+j}p_x=v^n\,{}_np_x\sum_jv^j\,{}_jp_{x+n}={}_nE_x\,\ddot a_{x+n}$. Numéricamente, $0{,}553052\times10{,}317785=5{,}706274$, y $7{,}843516+5{,}706274=13{,}549790=\ddot a_{65}$.

**Ejercicio 8.5** ★★☆. Aproxima $\ddot a^{(4)}_{65}$ con Woolhouse de dos y de tres términos y compara con el valor exacto $13{,}170541$. Usa $\ddot a_{65}=13{,}549790$ y $\mu_{65}+\delta=0{,}054395$.

**Pista.** Con $m=4$: $(m-1)/(2m)=3/8$ y $(m^2-1)/(12m^2)=15/192$.

**Solución.** Dos términos: $13{,}549790-0{,}375=13{,}174790$ (error $+0{,}004249$). Tres términos: $13{,}174790-\tfrac{15}{192}\times0{,}054395=13{,}174790-0{,}004250=13{,}170540$ (error $-0{,}000001$, es decir, de orden $10^{-7}$).

**Ejercicio 8.6** ★★☆. Con $\bar a_{65}=13{,}045257$ y $\delta=0{,}048790$, calcula $\bar A_{65}$ por [(8.12)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-Abar) y compáralo con la aproximación $(i/\delta)A_{65}=0{,}363569$ de la DUM.

**Pista.** $\bar A_{65}=1-\delta\,\bar a_{65}$.

**Solución.** $\bar A_{65}=1-0{,}048790\times13{,}045257=1-0{,}636480=0{,}363520$. La DUM da $0{,}363569$: cinco cienmilésimas más, es decir, $0{,}014\,\%$ de diferencia relativa.

**Ejercicio 8.7** ★★★. Demuestra [(8.15)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-costo) y úsala para calcular el costo de 10 años garantizados a los 65. Interpreta cada sumando.

**Pista.** Parte de $\ddot a_x=\ddot a_{x:\overline{n}|}+{}_{n|}\ddot a_x$ y de $\ddot a_{\overline{n}|}=\sum_{k<n}v^k$.

**Solución.** La demostración está en el texto. Numéricamente, $\sum_{k=0}^{9}v^k\,{}_kq_{65}=0{,}264305$, que sumado a $\ddot a_{65}=13{,}549790$ da $13{,}814095$, el valor de ${\ddot a}_{\overline{10}|}+{}_{10}E_{65}\ddot a_{75}$. Cada sumando es un pago de la renta cierta ($v^k$) por la probabilidad de que la persona ya haya muerto (${}_kq_x$): lo que la garantía paga **de más**. Crece con $k$ porque ${}_kq_x$ crece, pero se descuenta con $v^k$.

**Ejercicio 8.8** ★★★. Demuestra [(8.7)](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html#eq:mact08-var) y calcula con la SULT la desviación estándar de $Y_{35}$, con $\operatorname{Var}(Z_{35})=0{,}006694$ del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html). Dilo en proporción a la media $\ddot a_{35}=18{,}9728$.

**Pista.** $Y=(1-Z)/d$ y $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$; $1/d^2=441$.

**Solución.** $\operatorname{Var}(Y_{35})=\operatorname{Var}(Z_{35})/d^2=441\times0{,}006694\approx2{,}95$, desviación $\approx1{,}72$ (con más decimales, $2{,}9518$ y $1{,}7181$). En proporción a la media: $1{,}72/18{,}97=9{,}1\,\%$.

**Ejercicio 8.9** ★★★. Emilia pide 10 años garantizados a los 65. Con el factor mensual garantizado $\ddot a^{(12),\mathrm{gar}(10)}_{65}=13{,}379062$, calcula el capital a los 65, la prima única de hoy y la prima anual durante 30 años ($\ddot a_{35:\overline{30}|}=15{,}994388$, ${}_{30}E_{35}=0{,}219810$). Explica por qué las tres suben el mismo porcentaje.

**Pista.** El capital es $12\,000\times13{,}379062$; la prima única, $12\,000\,{}_{30}E_{35}$ por el factor; la anual, la única entre $\ddot a_{35:\overline{30}|}$.

**Solución.** Capital: $12\,000\times13{,}379062=160\,548{,}74$ (contra $157\,043{,}47$). Prima única: $12\,000\times0{,}219810\times13{,}379062=35\,290{,}30$. Prima anual: $35\,290{,}30/15{,}994388=2\,206{,}42$. Las tres suben $13{,}379062/13{,}086955-1=2{,}23\,\%$: las tres son el mismo factor por números que no dependen de la garantía (12 000, ${}_{30}E_{35}$ y $\ddot a_{35:\overline{30}|}$).

**Ejercicio 8.10** ★★★. Demuestra con la DUM que $\mathring a_x=a_x+\dfrac{i-\delta}{\delta^2}A_x$ y calcula $\mathring a_{65}$ con la SULT. Compara con el exacto $12{,}731083$.

**Pista.** $\mathring a_x=a_x+E[v^{T_x}S]$. Con DUM, $S$ es uniforme e independiente de $K_x$, y $v^{T_x}=v^{K_x+1}(1+i)^{1-S}$.

**Solución.** $E[v^{T}S]=E[v^{K+1}]\,E[S(1+i)^{1-S}]=A_x\int_0^1s\,e^{\delta(1-s)}ds=A_x\,(e^\delta-1-\delta)/\delta^2=A_x\,(i-\delta)/\delta^2$. Con $A_{65}=0{,}354772$ y $(i-\delta)/\delta^2=0{,}508232$: $\mathring a_{65}=12{,}549790+0{,}508232\times0{,}354772=12{,}730096$, contra $12{,}731083$ exacto: diferencia de $0{,}001$, porque la DUM no es exacta con la ley de Makeham.

## Con la IA

### Prompt para la IA: Explícame mi renta de jubilación

```
Quiero una renta de [monto] al mes desde los [edad] años, mientras viva. Tengo [edad actual] años. Supón una tabla de mortalidad típica de asegurados y una tasa técnica del 5 %. Dime, en orden: qué fórmula da el capital que necesito el día en que empiezo a cobrar; cómo cambia si la renta es anual, mensual anticipada o mensual vencida; cuánto cuesta hoy comprarla de una vez y cuánto pagar cada año hasta jubilarme; y qué cambia si pido 10 años garantizados. No uses números de una tabla real: explica la lógica con números redondos y dime qué tabla usaría una aseguradora.
```

### Prompt para la IA: Revisa mi demostración de A = 1 − d ä

```
Te paso mi demostración de que $A_x=1-d\ddot a_x$ (pégala aquí). Léela como un revisor de matemática actuarial: dime si cada igualdad vale para todo resultado posible o solo en esperanza; si mezclé $K_x$ con $T_x$; y si la extensión a la renta continua, $\bar A_x=1-\delta\bar a_x$, sale cambiando solo la variable. Si hay un paso que no justifiqué, señálalo.
```

## La idea clave

Una renta vitalicia es una renta cierta cuya duración, $K_x+1$ pagos, es aleatoria: su valor es el promedio $\ddot a_x=\sum_kv^k\,{}_kp_x$, y a los 65 años con la SULT vale 13,549790 por cada dólar anual. Como $d\,\ddot a_x+A_x=1$ (en continuo, $\delta\bar a_x+\bar A_x=1$), el seguro de muerte y la renta son la misma variable vista de dos lados. Los pagos mensuales valen menos que los anuales (13,086955 a los 65) y se aproximan con Woolhouse sin necesitar probabilidades fraccionarias; la renta de Emilia de 1 000 al mes cuesta 157 043,47 a los 65, y hoy 34 519,80 (o 2 158,24 al año, 30 años). Las garantías y los pagos proporcionales ajustan el último tramo: 10 años ciertos suman 1,95 % a los 65 y 31,13 % a los 85.

*Una renta vitalicia y un seguro de muerte son las dos caras de la misma variable: A = 1 − d ä.*

## Pruébate

### Pruébate

- **¿Por qué una renta vitalicia es una renta cierta de duración aleatoria?**
  Respuesta: Porque, dada la duración $K_x$, es una renta cierta de $K_x+1$ pagos, $Y_x=\ddot a_{\overline{K_x+1}|}$; la aleatoriedad está solo en cuántos pagos hay.
- **¿Qué tres piezas tiene cada término de $\ddot a_x=\sum v^k\,{}_kp_x$?**
  Respuesta: El pago de 1, el descuento $v^k$ y la probabilidad ${}_kp_x$ de estar viva para cobrarlo.
- **¿Qué relación hay entre $a_x$ y $\ddot a_x$?**
  Respuesta: $a_x=\ddot a_x-1$: la anticipada tiene un primer pago seguro de 1 en el instante 0.
- **¿Qué es una renta diferida y cómo se calcula?**
  Respuesta: Una renta que empieza a pagar después de $n$ años: ${}_{n|}\ddot a_x={}_nE_x\,\ddot a_{x+n}$, el dotal puro por la renta a la edad de inicio.
- **¿Cómo se demuestra $A_x=1-d\ddot a_x$?**
  Respuesta: Con $d\,Y_x=1-v^{K_x+1}=1-Z_x$ en todo resultado y tomando esperanzas.
- **¿Por qué la renta mensual vale menos que la anual?**
  Respuesta: Porque reparte el pago de cada año en cuotas de $1/m$ al inicio de cada $m$-ésimo de año: en promedio, cada dólar llega $(m-1)/(2m)$ años más tarde.
- **¿Qué término de Woolhouse pesa más, y por qué?**
  Respuesta: El primero, $(m-1)/(2m)$, porque es el retraso medio de los pagos; el segundo corrige por la pendiente de $v^t\,{}_tp_x$ en 0 y vale unas milésimas.
- **¿Cuánto cuesta la garantía de $n$ años ciertos?**
  Respuesta: $\sum_{k<n}v^k\,{}_kq_x$: el valor de los pagos que se hacen aunque la persona ya haya muerto; crece con la edad porque ${}_kq_x$ crece.
- **¿Cuál es la diferencia entre la renta completa vencida y la anticipada prorrateable?**
  Respuesta: La completa paga a la muerte la parte devengada del último período; la prorrateable devuelve a la muerte la parte no devengada del último pago, que se había hecho por adelantado.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Por qué las aseguradoras usan una tabla de mortalidad distinta para las rentas que para los seguros de muerte, y qué es la selección adversa en este caso?
   Pista: busca «annuitant mortality tables adverse selection» y compara una tabla de rentistas con una de asegurados en mort.soa.org.
2. ¿Qué es el riesgo de longevidad y cómo lo cubren un reasegurador o un *longevity swap*?
   Pista: busca «longevity risk longevity swap pension» y «longevity risk transfer».
3. ¿Por qué la serie de Euler-Maclaurin es asintótica y no convergente, y qué tienen que ver los números de Bernoulli?
   Pista: busca «Euler Maclaurin asymptotic series Bernoulli numbers».
4. ¿Qué es el *annuity puzzle*: por qué tanta gente rechaza comprar una renta vitalicia aunque la teoría dice que le conviene?
   Pista: busca «annuity puzzle Yaari» y «longevity insurance».
5. ¿Qué es una renta variable o *variable annuity* y en qué cambia el cálculo si los pagos dependen de un fondo de inversión?
   Pista: busca «variable annuity guaranteed minimum income benefit».

## Para saber más

### Para saber más

- [Life annuity](https://en.wikipedia.org/wiki/Life_annuity) · definición, tipos de rentas vitalicias y su historia, en inglés
- [Actuarial present value](https://en.wikipedia.org/wiki/Actuarial_present_value) · el valor actual actuarial de rentas y seguros, en inglés
- [Actuarial notation](https://en.wikipedia.org/wiki/Actuarial_notation) · la notación \ddot a_x, {}_{n|}\ddot a_x, \bar a_x y las demás, en inglés
- [Annuity](https://en.wikipedia.org/wiki/Annuity) · rentas ciertas y vitalicias, en inglés
- [Anualidad](https://es.wikipedia.org/wiki/Anualidad) · las rentas ciertas de las que parte este capítulo, en español
- [Euler–Maclaurin formula](https://en.wikipedia.org/wiki/Euler%E2%80%93Maclaurin_formula) · la fórmula con la que se deduce Woolhouse, en inglés
- [Fórmula de Euler-Maclaurin](https://es.wikipedia.org/wiki/F%C3%B3rmula_de_Euler-Maclaurin) · la misma fórmula, en español
- [Paquete lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete de R para rentas y seguros de vida, en CRAN (Comprehensive R Archive Network, el repositorio oficial de paquetes de R)
- [An introduction to the lifecontingencies package](https://cran.r-project.org/web/packages/lifecontingencies/vignettes/an_introduction_to_lifecontingencies_package.pdf) · la guía del paquete, con ejemplos de rentas, en inglés
- [Mortality tables de la Society of Actuaries](https://mort.soa.org/) · tablas públicas de mortalidad de asegurados y de rentistas, en inglés
