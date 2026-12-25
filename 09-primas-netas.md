---
titulo: "Prima natural, prima nivelada y la pérdida del asegurador"
curso: "Matemática actuarial"
posicion: "Capítulo 09 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Prima natural, prima nivelada y la pérdida del asegurador

*El capítulo 7 dijo que la promesa de Seguros Ejemplo a Emilia vale **939,68 dólares** de una vez. Nadie paga así: Emilia paga una cuota al inicio de cada año, mientras viva, y la cuota de equivalencia es de **72,15 dólares**, la misma los 20 años aunque el riesgo de morir se multiplique por cuatro entre el primer año y el último. Este capítulo explica por qué se cobra de más al principio y de menos al final (la **prima natural** frente a la **nivelada**), deriva el **principio de equivalencia**, calcula las primas de los seis seguros clásicos (temporal, vitalicio, pago limitado, mixto, capital diferido y término fijo), las pagadas por meses o de manera continua o creciente, y mira lo que el principio no dice: la **pérdida del asegurador** $L$ es una variable aleatoria que en promedio vale cero y tiene una varianza enorme. Con $L$ se miden tres riesgos y se construye otra prima, la **prima por percentil**, que cuesta 2,65 veces más en un vitalicio.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) calculó cuánto vale hoy un pago que depende de la vida de una persona (la prima única de un seguro) y el [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html), cuánto vale una sucesión de pagos mientras la persona viva (una renta). Ahora se juntan: la renta de **primas** que se paga a lo largo de la póliza financia el **seguro** que se cobra al final. Un seguro de vida casi nunca se compra de una vez, sino a cuotas, y de cuánto sean depende de qué se le pida: que en promedio no se pierda ni se gane, o que se pierda con poca probabilidad. Se usan las rentas ciertas de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/06-rentas-ciertas.html), la esperanza y la varianza de [Probabilidad](https://aaramirez.github.io/mate-probabilidad/07-esperanza-y-momentos.html) y los factores $A$, ${}^2A$ y $\ddot a$.

**Observación 9.1** (El caso de Emilia). El **1 de marzo de 2028** Emilia Tobar (ficticia) cumple 35 años, entra a Seguros Ejemplo y contrata una **temporal a 20 años de 100 000 dólares**: si muere antes de los 55, su familia cobra. El [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) calculó que su prima única sería $100\,000\cdot A^1_{35:\overline{20}|}=939{,}68$ dólares. Emilia no quiere pagar eso de una vez; prefiere una cuota al inicio de cada año, **mientras viva**, y quiere saber de cuánto es. Con la SULT (*Standard Ultimate Life Table*, la tabla de los seguros del curso) y el 5 % de tasa técnica la respuesta es **72,15 dólares al año**. El capítulo parte de esa cifra y se pregunta qué pasa con los demás seguros de Emilia, con los pagos por mes y con el riesgo que queda.

## Prima natural y prima nivelada: por qué se cobra de más al principio

> **Imagínalo así.** Ir al trabajo en bus se puede pagar de dos maneras: boleto por viaje o abono mensual. Si el precio del boleto subiera cada año porque cada vez se usa más, el abono sería más barato al principio y más caro al final de lo que costaría viaje a viaje. En seguros pasa igual: lo que cuesta cubrir a Emilia un año **crece con su edad**; una cuota igual los 20 años cobra de más los primeros y de menos los últimos, y la diferencia se acumula en un fondo.

Lo que cuesta cubrir a una persona de edad $x+t$ durante un año, con el beneficio al final del año, es el seguro temporal de un año: $b\,v\,q_{x+t}$.

**Definición 9.2** (prima natural). La **prima natural** (*natural premium*, también *prima de costo creciente*) del año $t+1$ de un seguro de suma $b$ para una persona de edad $x$ es el costo de cubrir ese año, el seguro temporal de un año de una persona de edad $x+t$:

$$
\pi^{N}_{t+1}=b\,v\,q_{x+t},\qquad t=0,1,2,\dots\tag{9.1}
$$

Con la SULT, para Emilia: 37,26 dólares el año 1 (edad 35, $q_{35}=0{,}000391$), 67,65 el año 10, 73,44 el año 11 y **171,18 el año 20** (edad 54). Se multiplica por 4,6 en 20 años. Si el seguro fuera vitalicio, sería peor: 323,64 a los 60, 3 110,33 a los 80 y 27 579,42 a los 100. Cobrar la natural haría el seguro impagable justo cuando más se necesita, y expulsaría a los sanos, que ven cada año más caro un seguro que les conviene menos (la **selección adversa**, *adverse selection*).

*Diagrama: **El seguro temporal de Emilia en el tiempo.** Hacia abajo, las 20 primas de 72,15 al inicio de cada año, mientras viva. Hacia arriba, el pago de 100 000 al final del año de la muerte, solo si ocurre antes de los 55; la altura de cada flecha es la probabilidad de morir en ese año, entre 0,000391 y 0,001770, y suman 0,017182. Ese 1,7 % es todo lo que la póliza paga con probabilidad: el resto del tiempo solo hay primas.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-1))

La alternativa es **nivelar**: una cuota igual todos los años de pago, que hace el mismo trabajo que las naturales en conjunto.

**Proposición 9.3** (el valor de las primas naturales es el del seguro). El valor actual actuarial de las primas naturales de un seguro de suma $b$ es exactamente el del seguro: $\sum_{t=0}^{n-1}v^t\,{}_tp_x\,\pi^{N}_{t+1}=b\,A^1_{x:\overline{n}|}$.

**Demostración · [Proposición 9.3](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#mact09-vaa-natural).** El término de la suma es $v^t\,{}_tp_x\,b\,v\,q_{x+t}=b\,v^{t+1}\,{}_tp_x\,q_{x+t}=b\,v^{t+1}\,P(K_x=t)$, porque morir en el año $t+1$ es vivir $t$ años y morir en el siguiente. Sumando sobre $t=0,\dots,n-1$ se obtiene $b\sum_{t<n}v^{t+1}P(K_x=t)=b\,A^1_{x:\overline{n}|}$, el valor actuarial del temporal del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html). $\blacksquare$

∎

Pagar año por año o nivelado vale lo mismo **hoy**; cambia el calendario. La prima nivelada $P$ es la que, pagada al inicio de cada año mientras la persona viva, tiene ese valor: $P\,\ddot a_{x:\overline{n}|}=b\,A^1_{x:\overline{n}|}$. Y es un promedio de las naturales.

**Proposición 9.4** (la nivelada es un promedio ponderado de las naturales). Si la prima se paga $n$ años, $P=\sum_{t=0}^{n-1}w_t\,\pi^{N}_{t+1}$, con pesos $w_t=v^t\,{}_tp_x/\ddot a_{x:\overline{n}|}$, que son positivos y suman 1.

**Demostración · [Proposición 9.4](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#mact09-promedio).** Los pesos suman 1 porque $\sum_tv^t\,{}_tp_x=\ddot a_{x:\overline{n}|}$ (la renta del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html)). Por la proposición anterior, $\sum_tw_t\pi^N_{t+1}=\dfrac{1}{\ddot a_{x:\overline{n}|}}\sum_tv^t\,{}_tp_x\pi^N_{t+1}=\dfrac{b\,A^1_{x:\overline{n}|}}{\ddot a_{x:\overline{n}|}}=P$. $\blacksquare$

∎

Como las naturales crecen con la edad, un promedio queda por encima de las primeras y por debajo de las últimas. En el temporal de Emilia, la nivelada (72,15) supera a la natural durante los **10 primeros años** y es superada desde el año 11 (73,44). Lo que sobra al principio se acumula, con intereses, **en un fondo** que paga el déficit del final. Por póliza vigente el fondo es de 177,49 dólares al final del año 5, 309,51 al 10, llega a 333,22 al 13 y vuelve a 0 al terminar. Ese fondo es la **reserva**, del capítulo 10.

*Diagrama: **Natural frente a nivelada.** A la izquierda, la prima natural de cada año (verde mientras es menor que la nivelada, roja cuando la supera) y la nivelada de 72,15. A la derecha, el fondo por póliza vigente: lo que sobró en los primeros años, con intereses y repartido entre los que siguen vivos, paga lo que falta al final. El valor de las dos formas de pago es el mismo, 939,68 hoy.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-2))

> **Laboratorio interactivo: Prima natural frente a nivelada: mira el excedente de los primeros años y quién lo financia después**
>
> Elige un temporal (a $n$ años) o un vitalicio, la edad al contratar y la duración. El laboratorio dibuja las primas naturales de cada año contra la nivelada, con los años de excedente en verde y los de déficit en rojo, y el fondo por póliza vigente que acumula la diferencia. Parte del caso de Emilia: 35 años, temporal a 20, prima nivelada de 72,15 y fondo de 309,51 al año 10. ¿En qué año la natural alcanza a la nivelada si empiezas a los 20 años? ¿Y a los 55? ¿Qué pasa con el fondo en un vitalicio?
>
> Prima natural del año t: 100 000 · v · q_x+t−1, lo que cuesta ese año el riesgo. Nivelada: la de equivalencia, 100 000 · A / ä. El fondo es la reserva por póliza vigente, calculada con la recurrencia V_t = ((V_t−1 + P)(1 + i) − 100 000 · q) / p; es el capítulo siguiente, aquí solo se mira. Tasa técnica 5 %, SULT.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-lab-1

## El principio de equivalencia

Una prima justa es, en su forma más antigua, la que hace que quien paga y quien cobra empaten **en promedio**. Eso exige una variable aleatoria: lo que la aseguradora paga menos lo que recibe, ambos a la fecha de firma.

**Definición 9.5** (pérdida del asegurador). La **pérdida del asegurador** (*loss at issue*, *prospective loss*) $L$ de una póliza es el valor actual del beneficio menos el valor actual de las primas pagadas, ambos a la fecha de emisión y ambos función de la vida futura $K_x$ de la persona: $L=\text{(valor actual del beneficio)}-\text{(valor actual de las primas)}$. Si $L>0$, la póliza le costó a la aseguradora; si $L<0$, le dejó una ganancia.

Para el vitalicio de suma $b$ con prima anual $P$ de por vida, $L=b\,v^{K_x+1}-P\,\ddot a_{\overline{K_x+1}|}$: si la persona vive $K_x$ años completos paga $K_x+1$ primas (la última, al inicio del año en que muere) y el beneficio se cobra al final de ese año.

**Definición 9.6** (principio de equivalencia). La **prima neta** (*net premium*) por el **principio de equivalencia** (*equivalence principle*) es la que hace $E[L]=0$: el valor actual actuarial de las primas es igual al valor actual actuarial de los beneficios. Es **neta** porque no incluye gastos, comisiones ni margen de seguridad: solo paga el riesgo de mortalidad con el interés técnico. La prima comercial es del [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html).

Despejar es inmediato. Si el beneficio es $b$ con valor actuarial $b\,A$ y las primas son una renta de $P$ por año con factor $\ddot a$ (el del tiempo de pago), $E[L]=bA-P\ddot a=0$ da

$$
P=\frac{b\,A}{\ddot a}\qquad\text{(ecuación de equivalencia)}.\tag{9.2}
$$

El numerador viene del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) y el denominador del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html), así que el capítulo no inventa fórmulas: pone un seguro sobre una renta. Para el temporal de Emilia: $A^1_{35:\overline{20}|}=0{,}009397$, de modo que el beneficio vale $100\,000\times0{,}009397=939{,}68$, la renta de primas $\ddot a_{35:\overline{20}|}=13{,}023976$ y

$$
P=\frac{939{,}68}{13{,}023976}=72{,}15\ \text{dólares al año}.\tag{9.3}
$$

*Diagrama: **La balanza de la equivalencia.** En un platillo, lo que se espera cobrar en primas, $P\cdot\ddot a_{35:\overline{20}|}$; en el otro, lo que se espera pagar en beneficio, $100\,000\cdot A^1_{35:\overline{20}|}$. Con $P=72{,}15$ pesan lo mismo, 939,68, y $E[L]=0$. Con una prima menor, el platillo del beneficio baja.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-3))

> **Laboratorio interactivo: Principio de equivalencia en una balanza: ajusta la prima hasta igualar el valor actual de primas y de beneficios**
>
> Elige uno de los seis seguros de Emilia y mueve la prima con el deslizador: la balanza se inclina hacia el platillo más pesado y una recta muestra $E[L]$ según la prima. Al abrirlo muestra el temporal a 20 años con $P=72{,}15$, en equilibrio. ¿Cuánto vale $E[L]$ si se cobra un 30 % menos? ¿Cuál es el seguro cuya prima de equivalencia es la más alta? ¿Por qué la recta de $E[L]$ siempre tiene pendiente negativa?
>
> Principio de equivalencia: el valor actual actuarial de las primas es igual al de los beneficios. El de las primas es P por la renta ä del tiempo de pago (el factor de la tabla); el de los beneficios es la suma asegurada por A. La diferencia entre las dos es E[L], la esperanza de la pérdida del asegurador.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-lab-2

*Diagrama: **El cálculo de una prima neta, paso a paso.** La tabla da las probabilidades; con ellas se obtienen el valor actual del beneficio (una suma con el descuento y la probabilidad de morir cada año) y el de la renta de primas (una suma con el descuento y la probabilidad de estar vivo); el cociente es la prima y la comprobación final es $E[L]=0$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-4))

Para el vitalicio y el mixto hay una forma todavía más corta, que sale de la identidad del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html).

**Proposición 9.7** (la prima como 1/ä − d). Por cada 1 de suma asegurada, el vitalicio con primas de por vida y el mixto a $n$ años con primas durante $n$ años tienen

$$
P_x=\frac1{\ddot a_x}-d,\qquad P_{x:\overline{n}|}=\frac1{\ddot a_{x:\overline{n}|}}-d.\tag{9.4}
$$

**Demostración · [Proposición 9.7](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#mact09-pda).** Si $T$ es el tiempo en años enteros hasta que termina el seguro (muerte o vencimiento, lo que ocurra primero), el beneficio de cualquiera de los dos seguros se paga en $T$ y las primas se pagan durante los mismos $T$ años, así que el valor actual del beneficio es $v^T$ y el de las primas, $P\,\ddot a_{\overline{T}|}=P\,(1-v^T)/d$. La equivalencia $E[v^T]=P\,E[(1-v^T)/d]$ da, con $A=E[v^T]$ y $\ddot a=E[(1-v^T)/d]=(1-A)/d$, que $A=1-d\,\ddot a$ y $P=A/\ddot a=(1-d\,\ddot a)/\ddot a=1/\ddot a-d$. $\blacksquare$

∎

Para Emilia, por 100 000 de suma, $P_{35}=100\,000\,(1/18{,}972774-0{,}047619)=508{,}81$ dólares al año si fuera un vitalicio, y el mixto a los 65, $P_{35:\overline{30}|}=1\,490{,}29$.

## Primas anuales: vida entera, pago limitado, mixto, capital diferido y término fijo

Todos los seguros del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) se pagan con la misma ecuación [(9.2)](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#eq:mact09-P); solo cambian $A$ y $\ddot a$. Si las primas se pagan hasta el fin del seguro, $\ddot a$ es el de ese plazo; si se pagan menos años (**pago limitado**, *limited-payment*), es una renta temporal más corta. Con $x=35$, $b=100\,000$ y la SULT:

| Seguro | Prima de equivalencia | Valor del beneficio | Renta de primas | Prima anual |
|---|---|---|---|---|
| Temporal a 20 años, $P^1_{x:\overline{20}\vert}$ | $b\,A^1_{x:\overline{20}\vert}/\ddot a_{x:\overline{20}\vert}$ | 939,68 | 13,023976 | **72,15** |
| Vitalicio, $P_x$ | $b\,A_x/\ddot a_x$ | 9 653,46 | 18,972774 | **508,81** |
| Vitalicio con pago a 30 años, ${}_{30}P_x$ | $b\,A_x/\ddot a_{x:\overline{30}\vert}$ | 9 653,46 | 15,994388 | **603,55** |
| Mixto a 30 años, $P_{x:\overline{30}\vert}$ | $b\,A_{x:\overline{30}\vert}/\ddot a_{x:\overline{30}\vert}$ | 23 836,25 | 15,994388 | **1 490,29** |
| Capital diferido a 20 años (dotal puro) | $b\,{}_{20}E_x/\ddot a_{x:\overline{20}\vert}$ | 37 041,39 | 13,023976 | **2 844,09** |
| Término fijo a 20 años | $b\,v^{20}/\ddot a_{x:\overline{20}\vert}$ | 37 688,95 | 13,023976 | **2 893,81** |

El **capital diferido** (*pure endowment*) paga 100 000 a los 55 años solo si Emilia vive; el **término fijo** (*fixed-term insurance*) paga 100 000 en la fecha de vencimiento, viva o no (si muere deja de pagar primas, pero el beneficio se paga igual). Es el más caro porque paga con certeza y en una fecha cercana (a los 55 años): el vitalicio y el mixto también pagan siempre, pero más tarde. Con los conmutativos del cap. 7, ${}_hP_x=M_x/(N_x-N_{x+h})$.

*Diagrama: **Seis pólizas de Emilia sobre el mismo eje.** Cada fila dibuja cuándo se pagan las primas (barra de abajo) y cuándo se cobra el beneficio (franja o punto de arriba). El temporal cobra solo si muere antes de los 55; el vitalicio, siempre, pero lejos; el mixto, a los 65 si vive; el capital diferido, solo si vive; el término fijo, siempre a los 55.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-5))

*Diagrama: **Las seis primas de equivalencia.** Cuanto más probable y más cercano es el pago, más alta la prima. El temporal (que paga con probabilidad 1,7 %) cuesta 72,15; el capital diferido (98,3 %), 2 844,09; el término fijo (100 %, a los 55 años), 2 893,81. En medio quedan el vitalicio, el vitalicio a pago limitado y el mixto.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-6))

Tres relaciones entre estas primas valen la pena. La primera: **el mixto es un temporal más un capital diferido** del mismo plazo.

**Proposición 9.8** (descomposición del mixto). Para el mismo plazo $n$, $P_{x:\overline{n}|}=P^1_{x:\overline{n}|}+P(\text{capital diferido a }n)$, es decir, $b\,A_{x:\overline{n}|}/\ddot a_{x:\overline{n}|}=b\,A^1_{x:\overline{n}|}/\ddot a_{x:\overline{n}|}+b\,{}_nE_x/\ddot a_{x:\overline{n}|}$.

**Demostración · [Proposición 9.8](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#mact09-mixto).** El mixto es la suma del temporal y del capital diferido, $A_{x:\overline{n}|}=A^1_{x:\overline{n}|}+{}_nE_x$ (cap. 7), y las tres primas se pagan sobre la misma renta de primas $\ddot a_{x:\overline{n}|}$. Se divide la igualdad de los numeradores entre ese denominador común. $\blacksquare$

∎

Con Emilia, $72{,}15+2\,844{,}09=2\,916{,}24$ es el mixto a 20 años, y $115{,}99+1\,374{,}30=1\,490{,}29$, el mixto a 30 (temporal y capital diferido a 30 años). La segunda: **pagar menos años cuesta más cada año**, porque la deuda total es la misma y la renta de primas es menor ($15{,}99<18{,}97$): 603,55 a 30 años frente a 508,81 de por vida, y 741,21 si se paga en 20 años y 1 192,87 en 10. En el extremo, pagar en un año (renta de 1) da la **prima única** (*single premium*), $b\,A_x=9\,653{,}46$. La tercera: la prima de un seguro es **lineal en la suma asegurada** (la de 200 000 vale el doble), de modo que se calcula por 1 000 o por 1 y se escala.

## Primas fraccionadas, continuas y variables

La mayoría de las pólizas se paga por mes. Si se pagan $m$ cuotas iguales al año, al inicio de cada período y mientras viva, la renta de primas es $\ddot a^{(m)}_{x:\overline{n}|}$, la renta fraccionada del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html), y la prima fraccionada es

$$
P^{(m)}=\frac{b\,A}{\ddot a^{(m)}_{x:\overline{n}|}}\ \text{al año},\qquad\text{de modo que cada cuota vale }P^{(m)}/m.\tag{9.5}
$$

Como $\ddot a^{(m)}<\ddot a$ (cada cuota llega, en promedio, más tarde), la prima anual **sube** al fraccionar. Con la SULT, para el temporal de Emilia (exactas): 72,15 con un pago, 73,04 con dos (36,52 cada uno), 73,50 con cuatro (18,37) y **73,80 con doce, de 6,15 al mes** (un 2,3 % más). En lugar de calcular la renta mensual con 240 términos se puede usar Woolhouse. Para la renta temporal se deduce igual que en la vitalicia: $\ddot a^{(m)}_{x:\overline{n}|}=\ddot a^{(m)}_x-{}_nE_x\,\ddot a^{(m)}_{x+n}$ y cada renta vitalicia se aproxima por $\ddot a-\frac{m-1}{2m}$, de modo que

$$
\ddot a^{(m)}_{x:\overline{n}|}\approx\ddot a_{x:\overline{n}|}-\frac{m-1}{2m}\bigl(1-{}_nE_x\bigr).\tag{9.6}
$$

Con $m=12$ y Emilia, $13{,}023976-\tfrac{11}{24}(1-0{,}370414)=12{,}735416$ (exacta, 12,732900) y la prima aproximada es 73,78 frente a 73,80. El recargo por fraccionar **no es un gasto**: es el interés perdido y la mortalidad de las cuotas que no llegan a pagarse; los gastos de cobranza van en el [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html).

*Diagrama: **Pagar en cuotas encarece la prima anual.** Prima de equivalencia del temporal de Emilia según los pagos al año $m$: 72,15; 73,04; 73,50; 73,80; y 73,95 en el límite continuo. A la derecha, la renta de primas exacta y la de Woolhouse, que se equivocan en menos de 0,003.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-7))

Si las cuotas son **continuas** y el beneficio se paga al final del año, $P=b\,A^1/\bar a_{35:\overline{20}|}$ con $\bar a_{35:\overline{20}|}=12{,}706650$ da 73,95: el límite de las fraccionadas cuando $m\to\infty$. Si además el beneficio se paga en el momento de la muerte, la **prima continua** (*rate of continuous premium*) es

$$
\bar P\bigl(\bar A^1_{x:\overline{n}|}\bigr)=\frac{\bar A^1_{x:\overline{n}|}}{\bar a_{x:\overline{n}|}}=\frac{b\cdot0{,}009627}{12{,}706650}=75{,}76\ \text{por año},\tag{9.7}
$$

mayor porque el beneficio también llega antes ($\bar A\approx(i/\delta)A$, cap. 7).

Por último, las primas **no tienen por qué ser niveladas**. Con un calendario $\pi_t$ cualquiera, el principio de equivalencia exige $\sum_tv^t\,{}_tp_x\,\pi_t=b\,A$. Si crecen un 3 % al año, la primera cuota de Emilia es 56,36 y la última, 98,83; con un 5 %, 47,26 y 119,43. La natural es un extremo de este continuo: el calendario que **no** deja fondo. Cuanto más cargada al principio, más grande es el fondo, la reserva del cap. 10.

## La pérdida del asegurador $L$ y su varianza

La equivalencia habla del promedio. La variable $L$ de la sección anterior muestra qué pasa alrededor del promedio. Para el temporal de Emilia con $P=72{,}15$, la distribución de $L$ es dramática:

- con probabilidad **98,2818 %** sobrevive a los 55, no hay beneficio y $L=-72{,}15\cdot\ddot a_{\overline{20}|}=-944{,}10$: una ganancia de 944,10 dólares, el valor actual de todas las primas;
- con probabilidad **1,7182 %** muere antes y $L$ va de 36 744,84 (si muere el año 20) a **95 165,95** (si muere el primer año), una pérdida de casi toda la suma;
- en promedio, $0{,}982818\times(-944{,}10)+\sum_{k<20}P(K=k)\,L(k)=0$, y la desviación típica es **7 441,65** dólares, 103 veces la prima anual.

Para el vitalicio con prima de equivalencia de 508,81, la pérdida es **positiva con probabilidad 0,2918**: si Emilia muere antes de los 82 años cumplidos la aseguradora pierde, y de ahí en adelante gana.

*Diagrama: **La pérdida $L$ del temporal y del vitalicio.** A la izquierda, el temporal: una pérdida entre 36 745 y 95 166 con probabilidad 0,0172 y una pequeña ganancia (944,10) con probabilidad 0,9828. A la derecha, el vitalicio: la pérdida baja con la edad de muerte, se anula a los 82 años cumplidos y pasa a ganancia, hasta 9 018,41 si llega a los 120.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-8))

La varianza del vitalicio tiene una fórmula cerrada. Como $\ddot a_{\overline{K+1}|}=(1-v^{K+1})/d$, la pérdida es una función **lineal** de $Z=v^{K_x+1}$, la variable del cap. 7.

**Teorema 9.9** (varianza de la pérdida del vitalicio). Para el vitalicio de suma $b$ con prima $P$ de por vida,

$$
L=\Bigl(b+\frac Pd\Bigr)Z-\frac Pd,\qquad\operatorname{Var}(L)=\Bigl(b+\frac Pd\Bigr)^2\bigl({}^2A_x-A_x^2\bigr),\tag{9.8}
$$

con $Z=v^{K_x+1}$, y si $P$ es la de equivalencia, $E[L]=0$. La misma fórmula vale para el mixto con $Z=v^{\min(K_x+1,n)}$ y ${}^2A_{x:\overline{n}|}$.

**Demostración · [Teorema 9.9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#mact09-var).** $L=b\,Z-P\,\ddot a_{\overline{K+1}|}=b\,Z-P\,\dfrac{1-Z}{d}=\Bigl(b+\dfrac Pd\Bigr)Z-\dfrac Pd$. Como $P/d$ es una constante, $\operatorname{Var}(L)=(b+P/d)^2\operatorname{Var}(Z)$ y $\operatorname{Var}(Z)=E[Z^2]-E[Z]^2={}^2A_x-A_x^2$, pues $Z^2=v^{2(K+1)}$ es el valor actual con la tasa $2\delta$ (la segunda esperanza ${}^2A$ del cap. 7). Además $E[L]=(b+P/d)A-P/d=0$ equivale a $P=b\,d\,A/(1-A)=b/\ddot a-b\,d$, la ecuación [(9.4)](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#eq:mact09-pda). Para el mixto, el beneficio y las primas terminan los dos en $T=\min(K+1,n)$ y se repite el cálculo con $Z=v^T$. $\blacksquare$

∎

Con Emilia (vitalicio): $b+P/d=100\,000+10\,684{,}92=110\,684{,}92$, ${}^2A_{35}-A_{35}^2=0{,}016012-0{,}009319=0{,}006694$ y la desviación es $110\,684{,}92\times\sqrt{0{,}006694}=110\,684{,}92\times0{,}081814=9\,055{,}58$; con el mixto a 30 años, $b+P/d=131\,296{,}05$ y la desviación es 6 175,66. El temporal no es lineal en $Z$: su varianza se suma sobre los valores de $K$ (7 441,65).

> **Laboratorio interactivo: Distribución de la pérdida L de un vitalicio: mueve la prima y mira la probabilidad de pérdida**
>
> Con los deslizadores de la edad y la prima, el laboratorio dibuja la probabilidad de morir a cada edad (en rojo si esa muerte le cuesta a la aseguradora, en verde si le deja ganancia), el valor de $L$ por edad de muerte, y calcula $E[L]$, la desviación típica y $P(L>0)$; un botón simula 1 000 pólizas con semilla fija. Parte del vitalicio de Emilia con su prima de equivalencia: 508,81, $E[L]=0$, desviación 9 055,58 y $P(L>0)=0{,}2918$. ¿Qué prima deja la probabilidad de pérdida en 10 %?
>
> L = 100 000 · v^K+1 − P · ä_K+1|, con K los años cumplidos que vive la persona. La distribución de K sale de la SULT. Con la prima de equivalencia el promedio de L es 0, pero casi un tercio de las veces el asegurador pierde y las pérdidas son enormes: eso es el riesgo.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-lab-3

Las pólizas se venden de a miles, y ahí es donde el principio de equivalencia funciona. Si una cartera tiene $N$ pólizas iguales con vidas independientes, la pérdida **promedio** $\bar L=\frac1N\sum L_i$ tiene esperanza 0 y desviación $\sigma/\sqrt N$: para 1 000 temporales de Emilia es $7\,441{,}65/\sqrt{1000}=235{,}33$ por póliza (la pérdida total, 235 325 de desviación). El riesgo por póliza pasa de 103 primas a 3,3: es la ley de los grandes números, y por eso un asegurador chico se reasegura (*reinsurance*: cede parte del riesgo a otro). La práctica lo muestra con datos simulados.

### Práctica (en la terminal): Simula en NumPy la pérdida de mil pólizas iguales con muertes generadas de la tabla SULT

Vas a generar 1 000 vidas de 35 años con las probabilidades $P(K=k)$ de la SULT, calcular la pérdida $L$ de cada una con la prima de equivalencia del temporal de Emilia, y repetirlo 5 000 veces para ver cómo se reparte el promedio de $L$ de una cartera; luego cobras un 20 % menos. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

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

1. Guarda este programa como `perdida.py`.

```
# Cap. 9: la pérdida de mil pólizas iguales con muertes simuladas de la tabla SULT (NumPy)
# Uso: python perdida.py   (escribe perdida.png)
import numpy as np
import matplotlib.pyplot as plt
import act

rng = np.random.default_rng(2026)
x, n, b, i = 35, 20, 100_000, 0.05
v = 1 / (1 + i)
d = i / (1 + i)

# 1. la distribución de K (años cumplidos que vive) y la prima de equivalencia del temporal a 20 años
k = np.arange(0, 86)
p = act.tpx(k, x) - act.tpx(k + 1, x)              # P(K = k)
p = p / p.sum()                                    # la suma es 1 menos una cola de 1e-15
A1 = (v ** (k[:n] + 1) * p[:n]).sum()              # valor actual actuarial del seguro temporal, por 1
renta = sum(v ** t * act.tpx(t, x) for t in range(n))
prima = b * A1 / renta
print(f"A1 = {A1:.6f}  renta de primas = {renta:.6f}  prima de equivalencia = {prima:.4f}")

# 2. la pérdida de cada póliza si muere después de K años cumplidos
def perdida(K, P):
    m = np.minimum(K + 1, n)                       # años de prima pagados
    beneficio = np.where(K < n, b * v ** (K + 1), 0.0)
    return beneficio - P * (1 - v ** m) / d

L_exacta = perdida(k, prima)
media = (p * L_exacta).sum()
sigma = np.sqrt((p * (L_exacta - media) ** 2).sum())
print(f"teoría: E[L] = {media:.4f}  desviación = {sigma:.2f}  P(L>0) = {p[:n].sum():.6f}")

# 3. una cartera de 1 000 pólizas
N = 1000
K = rng.choice(k, size=N, p=p)
L = perdida(K, prima)
print(f"\ncartera de {N}: {np.sum(K < n)} muertes en el plazo; promedio de L = {L.mean():.2f}; "
      f"desviación de una póliza = {L.std(ddof=1):.2f}; pérdida total = {L.sum():,.0f}")

# 4. 5 000 carteras de 1 000 pólizas: cómo se reparte el promedio de L
medias = np.array([perdida(rng.choice(k, size=N, p=p), prima).mean() for _ in range(5000)])
print(f"\n5 000 carteras: promedio de los promedios = {medias.mean():.2f}; desviación = {medias.std(ddof=1):.2f}; "
      f"sigma/raiz(N) = {sigma / np.sqrt(N):.2f}")
print(f"carteras con promedio de L positivo (pierde la aseguradora): {np.mean(medias > 0):.3f}")

# 5. y si se cobra un 20 % menos
P2 = 0.8 * prima
medias2 = np.array([perdida(rng.choice(k, size=N, p=p), P2).mean() for _ in range(5000)])
print(f"\ncon prima {P2:.2f}: promedio de los promedios = {medias2.mean():.2f}; carteras con pérdida = {np.mean(medias2 > 0):.3f}")

plt.figure(figsize=(7, 4))
plt.hist(medias, bins=50, alpha=0.7, label=f"prima de equivalencia {prima:.2f}")
plt.hist(medias2, bins=50, alpha=0.7, label=f"prima {P2:.2f} (20 % menos)")
plt.axvline(0, color="k", lw=1)
plt.xlabel("promedio de L en una cartera de 1 000 pólizas (US$)"); plt.ylabel("carteras"); plt.legend(); plt.tight_layout()
plt.savefig("perdida.png", dpi=130)
plt.show()
```

2. Córrelo:

```
# Windows
python perdida.py

# macOS y Linux
python3 perdida.py
```

**Qué observar:** que la prima de equivalencia sale 72,1498 y la desviación teórica de una póliza, 7 441,65, con $P(L>0)=0{,}017182$; que en la cartera simulada de 1 000 pólizas mueren 17 dentro del plazo (se esperan 17,18), el promedio de $L$ es −86,80 (una ganancia: salieron menos muertes de las esperadas) y la desviación de una póliza, 6 765,80; que en 5 000 carteras el promedio de los promedios es 1,03, cerca de 0, con una desviación de 237,14 que coincide con $\sigma/\sqrt N=235{,}33$; y que, pese a todo, **48,2 %** de las carteras pierde dinero, porque con $E[L]=0$ la mitad se queda a cada lado. Con la prima rebajada a 57,72 el promedio de los promedios es 192,20 y pierde el 79,4 % de las carteras.

## Riesgo medio lineal, cuadrático y máximo

La desviación típica es una de varias formas de resumir cuánto riesgo tiene $L$. La literatura actuarial usa tres nombres para tres resúmenes; aquí se fijan estas definiciones (otros autores varían algún detalle).

**Definición 9.10** (riesgo medio lineal, cuadrático y máximo). Sea $L$ la pérdida de una póliza con la prima de equivalencia ($E[L]=0$). El **riesgo medio cuadrático** (*root-mean-square risk*) es $\sigma_L=\sqrt{E[L^2]}$, su desviación típica. El **riesgo medio lineal** (*mean absolute risk*) es $E|L|$, el promedio del tamaño de la pérdida o ganancia. El **riesgo máximo** (*maximum risk*) es $\max L$, la mayor pérdida posible.

Entre los dos primeros hay una identidad y una desigualdad.

**Proposición 9.11** (el riesgo lineal es el doble de la pérdida esperada, y no supera al cuadrático). Si $E[L]=0$, entonces $E|L|=2\,E[L^+]$, con $L^+=\max(L,0)$, y $E|L|\le\sigma_L$.

**Demostración · [Proposición 9.11](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#mact09-lineal).** Con $L=L^+-L^-$ y $|L|=L^++L^-$, $E[L]=E[L^+]-E[L^-]=0$ da $E[L^-]=E[L^+]$, y $E|L|=E[L^+]+E[L^-]=2E[L^+]$. La segunda afirmación es la desigualdad de Cauchy-Schwarz con $|L|$ y 1: $E|L|=E[|L|\cdot1]\le\sqrt{E[L^2]\,E[1]}=\sigma_L$. $\blacksquare$

∎

Para el temporal de Emilia, $E[L^+]=927{,}88$ y $E|L|=1\,855{,}77$, el doble, mientras que $\sigma_L=7\,441{,}65$ y el máximo es 95 165,95: tres números muy distintos porque la distribución es de dos grupos (casi todos ganan un poco, poquísimos pierden mucho). La figura de los seis seguros muestra que el vitalicio tiene el riesgo más alto en los dos resúmenes de desvío (9 055,58 y 5 216,50), y que el **capital diferido** y el **término fijo** invierten el problema.

*Diagrama: **Tres medidas de riesgo para seis pólizas** con la prima de equivalencia (Emilia, 35 años, suma 100 000). El riesgo cuadrático (azul) y el lineal (verde) son más grandes en el vitalicio y el pago limitado; el máximo (rojo) es casi la suma asegurada en los seguros que pagan por muerte, y apenas 473,09 en el capital diferido, que casi siempre pierde un poco y gana mucho si el asegurado muere. La columna $P(L>0)$ recuerda que el máximo puede ser muy poco probable: 1,72 % en el temporal, 98,28 % en el capital diferido.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-9))

Hay que leerlos con cuidado. El **máximo** casi nunca sirve de precio: es lo que pierde la aseguradora si muere el primer día, 95 165,95 en el temporal. El **cuadrático** es el que se diversifica con $\sqrt N$ y fija los márgenes de seguridad. Y un seguro con $\sigma_L$ más chico no es mejor: el término fijo tiene $\sigma_L=1\,837{,}59$, pero su prima es 40 veces la del temporal. El riesgo relevante es **relativo a la prima**.

## La máxima pérdida probable y la prima por percentil

El riesgo cuadrático no dice cuál es la probabilidad de perder. Para eso se miran los **percentiles de $L$**.

**Definición 9.12** (máxima pérdida probable). Para un nivel $\beta$ cercano a 1 (por ejemplo, 95 % o 99 %), la **máxima pérdida probable** (*maximum probable loss*, en la práctica financiera *value at risk*, VaR) de $L$ es el percentil $\beta$: $\ell_\beta=\min\{\ell:\ P(L\le\ell)\ge\beta\}$. La pérdida supera a $\ell_\beta$ con probabilidad a lo más $1-\beta$.

Con la prima de equivalencia del vitalicio de Emilia, $\ell_{95\%}=13\,705{,}55$, $\ell_{99\%}=40\,021{,}12$ y $\ell_{99{,}9\%}=84\,928{,}88$. Para el temporal, $\ell_{95\%}=-944{,}10$ (es decir, **no hay pérdida** al 95 %: la pérdida del 1,7 % de los casos queda por debajo del umbral), $\ell_{99\%}=44\,990{,}11$ y $\ell_{99{,}9\%}=86\,177{,}45$. El mismo seguro no pierde nada al 95 % y casi la mitad de la suma al 99 %: el percentil que se elige importa tanto como el seguro.

En lugar de fijar la prima por equivalencia y mirar el percentil de la pérdida, se puede **invertir el problema**: fijar la probabilidad de pérdida que se acepta y buscar la prima que la cumple.

**Definición 9.13** (prima por percentil). La **prima por percentil** (*percentile premium*) de nivel $\alpha$ es la menor prima $P_\alpha$ para la que la probabilidad de que la póliza pierda dinero no supera $\alpha$: $P_\alpha=\min\{P:\ P(L>0)\le\alpha\}$.

Para calcularla hay que ver cómo cambia $L$ con la vida de la persona: con una prima fija, $L=(b+P/d)v^{K+1}-P/d$ **decrece** con $K$, porque cada año más que se vive el beneficio vale menos y las primas valen más. Entonces la póliza pierde dinero si y solo si la persona muere antes de cierto momento.

**Proposición 9.14** (prima por percentil del vitalicio). Sea $m=\min\{k:\ P(K_x\le k)>\alpha\}$. La prima por percentil de un vitalicio de suma $b$ pagadero de por vida es

$$
P_\alpha=\frac{b\,v^{m+1}}{\ddot a_{\overline{m+1}|}}=\frac{b\,d}{(1+i)^{m+1}-1}.\tag{9.9}
$$

**Demostración · [Proposición 9.14](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#mact09-pct-vit).** $L(k)=b\,v^{k+1}-P\,\ddot a_{\overline{k+1}|}$ es estrictamente decreciente en $k$ para $P>0$: $b\,v^{k+1}$ baja y $P\,\ddot a_{\overline{k+1}|}$ sube. Con la prima $P_\alpha$ definida arriba, $L(m)=0$, luego $L(k)\le0$ para $k\ge m$ y $L>0$ solo si $K\le m-1$, con probabilidad $P(K\le m-1)\le\alpha$ porque $m$ es el menor $k$ con $P(K\le k)>\alpha$. Es la menor: si $P<P_\alpha$ entonces $L(m)>0$ y también $L(k)>0$ para $k\le m$, y $P(L>0)\ge P(K\le m)>\alpha$. La segunda forma sale de $\ddot a_{\overline{m+1}|}=(1-v^{m+1})/d$: $b\,v^{m+1}d/(1-v^{m+1})=b\,d/((1+i)^{m+1}-1)$. $\blacksquare$

∎

Con la SULT y Emilia a los 35 años, el percentil $\alpha$ de $K$ y la prima:

| $\alpha$ | $m$ (años cumplidos) | $P_\alpha$ | $P_\alpha/P$ |
|---|---|---|---|
| 50 % | 53 | 368,04 | 0,72 |
| 25 % | 45 | 564,59 | 1,11 |
| 10 % | 36 | 937,12 | 1,84 |
| 5 % | 30 | 1 345,92 | **2,65** |
| 1 % | 15 | 4 025,71 | 7,91 |

La prima de equivalencia (508,81) tiene $P(L>0)=0{,}2918$, así que **cualquier** $\alpha$ mayor que 29,18 % da una prima **menor** que la de equivalencia (con $\alpha=50\,\%$, 368,04) y una pérdida esperada positiva: el criterio es de otra naturaleza, no de promedio. Para bajar la probabilidad de pérdida a 5 % hay que cobrar 2,65 veces más (1 345,92), porque el 5 % peor de los casos, quienes mueren antes de los 65, cuesta casi toda la suma asegurada.

*Diagrama: **La prima por percentil.** A la izquierda, la distribución de los años cumplidos al morir con la cola del 5 % en rojo: la póliza pierde solo si la persona muere antes de los 65 años ($K<30$, probabilidad 0,04999). A la derecha, la prima que deja la probabilidad de pérdida en $\alpha$, en escala logarítmica: baja al aceptar más riesgo y cruza la prima de equivalencia (508,81) cerca de $\alpha=29\,\%$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-diagrama-10))

El criterio tiene un defecto grave: **mide solo la probabilidad, no el tamaño de la pérdida**. En el temporal de Emilia la probabilidad de pérdida con cualquier prima positiva es a lo más 1,72 %, así que para $\alpha\ge1{,}72\,\%$ el criterio ya se cumple con prima cero, y para $\alpha=1\,\%$ la prima por percentil es 4 025,71, 55,8 veces la de equivalencia, para cubrir un riesgo de pérdida de apenas 1 %. Por eso se usan también medidas que miran la cola completa (el **déficit esperado**, *expected shortfall*); los regímenes de solvencia fijan el **capital** con un percentil de las pérdidas de un año (el 99,5 % de *Solvencia II*, el régimen de solvencia de la Unión Europea) y el ajuste por riesgo de la norma contable de seguros de las NIIF (*IFRS*, normas internacionales de información financiera), la NIIF 17 (cap. 20), se revela como un nivel de confianza. La teoría de la utilidad y los demás principios de cálculo de la prima están en [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html).

> **Laboratorio interactivo: Prima por percentil: elige la probabilidad de pérdida aceptable y mira la prima subir sobre la de equivalencia**
>
> Elige uno de cuatro seguros de Emilia y la probabilidad de pérdida aceptable $\alpha$ (de 0,25 % a 50 %); el laboratorio dibuja la prima por percentil contra $\alpha$ con la prima de equivalencia como referencia y la pérdida $L$ por edad de muerte con la zona de pérdida sombreada. Al abrirlo muestra el vitalicio de Emilia con $\alpha=5\,\%$: prima 1 345,92 (2,65 veces la de equivalencia). ¿Qué $\alpha$ da exactamente la prima de equivalencia? ¿Qué pasa en el temporal cuando $\alpha$ supera 1,72 %?
>
> Prima por percentil: la menor prima P con P(L > 0) ≤ α. Como L decrece con la edad al morir, hay pérdida solo si la persona muere antes de cierta edad; se elige la prima que deja esa edad en el percentil α de la distribución de K. Si α es mayor que P(L > 0) con la prima de equivalencia, la prima baja de la equivalencia y E[L] se vuelve positiva.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#09-lab-4

> **En la práctica.** **Dónde vive esto.** El cálculo de primas netas es la primera línea de cualquier motor de tarificación: se carga la tabla (por ejemplo, las de la *Society of Actuaries*, SOA, en mort.soa.org), la tasa técnica y el plan, y el motor devuelve $A$, $\ddot a$ y la prima por producto, edad y sexo. En R, `lifecontingencies` calcula $A$ y $\ddot a$ con `Axn` y `axn`; las plataformas comerciales de modelación actuarial (por ejemplo, Prophet) calculan la prima por póliza y la contrastan con la pérdida simulada. La póliza ya emitida se administra como en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

## Ejercicios

**Ejercicio 9.1** ★☆☆. Con $\ddot a_{35}=18{,}972774$ y $d=0{,}047619$, calcula con la relación $P_x=1/\ddot a_x-d$ la prima nivelada del vitalicio de 100 000 de Emilia, y comprueba con $A_{35}=0{,}096535$.

**Pista.** Calcula $100\,000\,(1/\ddot a_{35}-d)$ y también $100\,000\,A_{35}/\ddot a_{35}$.

**Solución.** $1/18{,}972774=0{,}0527071$ y $0{,}0527071-0{,}0476190=0{,}0050881$, que por 100 000 es 508,81. Con la otra fórmula, $9\,653{,}46/18{,}972774=508{,}81$. Coinciden porque $A=1-d\,\ddot a$: $1-0{,}047619\times18{,}972774=0{,}096535$.

**Ejercicio 9.2** ★☆☆. El temporal a 30 años de Emilia cuesta 115,99 al año y el capital diferido a 30 años, 1 374,30. Calcula el mixto a 30 años y la prima única del vitalicio. ¿Qué relación hay entre las dos primas de pago limitado a 30 años y de por vida?

**Pista.** El mixto es la suma de los dos. La prima única es el valor actuarial del seguro, $b\,A_{35}$.

**Solución.** Mixto a 30 años: $115{,}99+1\,374{,}30=1\,490{,}29$. La prima única del vitalicio es $100\,000\times0{,}096535=9\,653{,}46$. Pagar 30 años cuesta 603,55 en vez de 508,81 de por vida, porque la renta de primas baja de 18,972774 a 15,994388 y la deuda es la misma.

**Ejercicio 9.3** ★☆☆. Emilia propone pagar 60 dólares al año por su temporal en lugar de 72,15. Calcula $E[L]$ con esa prima y cuánto debería subir para que la aseguradora no pierda en promedio.

**Pista.** $E[L]=939{,}68-P\cdot13{,}023976$.

**Solución.** $E[L]=939{,}68-60\times13{,}023976=158{,}24$ dólares: en promedio la aseguradora pierde 158,24 por póliza. Para que no pierda debe subir a 72,15: 12,15 más cada año.

**Ejercicio 9.4** ★★☆. Calcula la desviación típica de $L$ del mixto a 30 años de Emilia con la fórmula [(9.8)](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html#eq:mact09-var). Datos: $A_{35:\overline{30}|}=0{,}238362$, ${}^2A_{35:\overline{30}|}=0{,}059029$, $P=1\,490{,}29$.

**Pista.** $b+P/d$ con $d=0{,}047619$ y $\operatorname{Var}(Z)={}^2A-A^2$.

**Solución.** $P/d=31\,296{,}05$ y $b+P/d=131\,296{,}05$; $\operatorname{Var}(Z)=0{,}059029-0{,}238362^2=0{,}059029-0{,}056817=0{,}002212$ y $\sigma_Z=0{,}0470$. Entonces $\sigma_L\approx131\,296\times0{,}0470=6\,175$; con más decimales (${}^2A$ exacta), 6 175,66.

**Ejercicio 9.5** ★★☆. Encuentra la prima por percentil del vitalicio de Emilia con $\alpha=10\,\%$ sabiendo que $P(K_{35}\le36)=0{,}105213$ y $P(K_{35}\le35)<0{,}10$. Compárala con la de equivalencia.

**Pista.** $m=36$. Usa $P_\alpha=b\,v^{m+1}/\ddot a_{\overline{m+1}|}$ con $v^{37}=0{,}164436$ y $\ddot a_{\overline{37}|}=17{,}546852$.

**Solución.** $P_{10\%}=100\,000\times0{,}164436/17{,}546852=937{,}12$. Frente a 508,81 de equivalencia es 1,84 veces: una póliza que pierde solo si la persona muere antes de los 71 años (cumplidos) cuesta casi el doble.

**Ejercicio 9.6** ★★☆. ¿Cuántos temporales iguales (vidas independientes, prima de equivalencia) hacen falta para que la desviación de la pérdida **promedio** por póliza sea de 100 dólares? Usa $\sigma_L=7\,441{,}65$. ¿Y para que sea de 10?

**Pista.** La desviación de $\bar L$ es $\sigma/\sqrt N$.

**Solución.** $N=(7\,441{,}65/100)^2=5\,537{,}8$, es decir, 5 538 pólizas; para 10 dólares, $N=553\,781$: cada factor 10 que se quiere ganar en precisión cuesta 100 veces más pólizas.

**Ejercicio 9.7** ★★☆. Con Woolhouse, calcula la prima mensual del temporal de Emilia: $\ddot a^{(12)}_{35:\overline{20}|}\approx\ddot a_{35:\overline{20}|}-\tfrac{11}{24}(1-{}_{20}E_{35})$, con $\ddot a_{35:\overline{20}|}=13{,}023976$ y ${}_{20}E_{35}=0{,}370414$. Compárala con la exacta, 73,7992 al año.

**Pista.** La prima anual es $939{,}68/\ddot a^{(12)}$ y la cuota, ese valor entre 12.

**Solución.** $\tfrac{11}{24}\times0{,}629586=0{,}288560$, luego $\ddot a^{(12)}\approx12{,}735416$; la prima anual es $939{,}6777/12{,}735416=73{,}7846$ y la cuota mensual, 6,1487. La exacta es 73,7992 (6,1499 por mes): el error es 0,0146 al año, menos de 0,02 %.

**Ejercicio 9.8** ★★★. Demuestra que en el vitalicio con prima de equivalencia la pérdida es $L=b\,(Z-A_x)/(1-A_x)$, con $Z=v^{K_x+1}$, y que por tanto $L>0$ si y solo si $K_x<m$ para un entero $m$. Calcula $m$ y $P(L>0)$ para Emilia, con $A_{35}=0{,}096535$ y $P(K_{35}\le46)=0{,}2918$.

**Pista.** Usa $L=(b+P/d)Z-P/d$ y $P=b\,d\,A/(1-A)$.

**Solución.** Con esa prima, $P/d=b\,A/(1-A)$ y $b+P/d=b/(1-A)$, luego $L=\dfrac{b}{1-A}Z-\dfrac{bA}{1-A}=\dfrac{b\,(Z-A)}{1-A}$. Como $1-A>0$, $L>0\iff v^{K+1}>A\iff K+1<\ln(1/A)/\ln(1+i)$. Para Emilia es $\ln(10{,}3589)/\ln1{,}05=47{,}92$: $L>0$ si y solo si $K\le46$, es decir, $m=47$ y $P(L>0)=P(K_{35}\le46)=0{,}2918$. $\blacksquare$

## Con la IA

### Prompt para la IA: Revisa mi cálculo de una prima neta

```
Te paso el tipo de seguro, la edad, la suma asegurada, la tasa técnica, el plazo de pago y mi cálculo de la prima y de la varianza de L. Dime, en orden: si usé en el denominador la renta del tiempo de pago y no la del plazo del seguro; si el numerador es el valor actuarial del beneficio correcto; si mi prima da E[L] = 0; si apliqué (b + P/d)² (²A − A²) solo donde vale; y si escalé bien una prima fraccionada. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame la pérdida L con una analogía y dos números

```
Con la tabla SULT, el temporal de Emilia a 20 años tiene prima de equivalencia de 72,15 y una desviación de la pérdida L de 7 441,65. Explica en tres líneas, sin fórmulas, por qué una póliza con pérdida esperada cero puede hacer perder casi toda la suma asegurada, y por qué mil pólizas juntas son mucho menos riesgosas por póliza. Termina con una pregunta para que yo verifique si entendí.
```

## La idea clave

La prima **natural** de un año es el costo de cubrir ese año, $b\,v\,q_{x+t}$, y crece con la edad; la **nivelada** es un promedio ponderado de las naturales con el mismo valor actuarial, así que cobra de más al principio y deja un fondo. El **principio de equivalencia** fija la prima neta con $E[L]=0$: $P=b\,A/\ddot a$ (para Emilia, 939,68 entre 13,023976, o sea 72,15), y para el vitalicio y el mixto $P=1/\ddot a-d$. El temporal, el vitalicio, el pago limitado, el mixto, el capital diferido y el término fijo salen de cambiar $A$ y $\ddot a$; pagar por meses sube la prima anual (73,80) porque cada cuota llega más tarde. Pero $E[L]=0$ solo dice el promedio: $L$ del temporal de Emilia pierde hasta 95 165,95 con probabilidad 0,0172, y su desviación es 7 441,65. Para el vitalicio, $\operatorname{Var}(L)=(b+P/d)^2({}^2A-A^2)$. El riesgo se mide con el cuadrático (desviación), el lineal ($E|L|=2E[L^+]$) y el máximo, y se puede fijar una prima por percentil, $P_\alpha=b\,d/((1+i)^{m+1}-1)$, que a $\alpha=5\,\%$ cuesta 2,65 veces la de equivalencia.

*La prima neta hace que la pérdida esperada sea cero; el riesgo está en su varianza.*

## Pruébate

### Pruébate

- **¿Qué es la prima natural y por qué no se cobra?**
  Respuesta: El costo de cubrir un año, $b\,v\,q_{x+t}$; crece con la edad (de 37,26 a 171,18 en 20 años para Emilia) y haría impagable el seguro al envejecer.
- **¿Qué significa que la nivelada sea un promedio de las naturales?**
  Respuesta: Que $P=\sum w_t\pi^N_{t+1}$ con pesos positivos que suman 1: queda sobre las primeras (sobra) y bajo las últimas (falta).
- **¿Qué dice el principio de equivalencia?**
  Respuesta: Que la prima neta hace $E[L]=0$: el valor actuarial de las primas es igual al de los beneficios, $P=b\,A/\ddot a$.
- **¿Por qué el mixto cuesta un temporal más un capital diferido?**
  Respuesta: Porque su valor actuarial es la suma de los dos y las tres primas se dividen por la misma renta de primas.
- **¿Por qué el vitalicio a pago limitado cuesta más por año?**
  Respuesta: La deuda es la misma y la renta de primas es menor (15,99 contra 18,97).
- **¿Por qué sube la prima anual al pagarla por meses?**
  Respuesta: Cada cuota llega más tarde en promedio, el valor de las primas baja y la prima anual equivalente sube (73,80 frente a 72,15).
- **¿Cuánto vale $E[L]$ y por qué importa la varianza?**
  Respuesta: $E[L]=0$ con la prima de equivalencia, pero $L$ puede ser enorme con poca probabilidad: ese riesgo (σ = 7 441,65 en el temporal) es lo que la equivalencia no mide.
- **¿Qué fija la prima por percentil?**
  Respuesta: La menor prima con $P(L>0)\le\alpha$; en el vitalicio, $P_\alpha=b\,d/((1+i)^{m+1}-1)$, con $m$ el percentil $\alpha$ de $K$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo mide una aseguradora la selección adversa en su cartera?
   Pista: busca «adverse selection life insurance lapse» y el artículo de Akerlof, «The Market for Lemons».
2. ¿Qué otros principios de cálculo de la prima existen además de la equivalencia (valor esperado, varianza, utilidad exponencial) y en qué se diferencian?
   Pista: busca «premium calculation principles».
3. ¿Qué es el déficit esperado (*expected shortfall*, TVaR) y por qué se prefiere al valor en riesgo como medida de la cola?
   Pista: busca «expected shortfall coherent risk measure».
4. ¿Qué es la exoneración de primas (*waiver of premium*) y cómo cambia el cálculo de la prima de un seguro con ella?
   Pista: busca «waiver of premium rider disability actuarial».
5. ¿Qué es el reaseguro y cómo cambia el riesgo de una cartera?
   Pista: busca «quota share reinsurance retention».

## Para saber más

### Para saber más

- [Actuarial present value](https://en.wikipedia.org/wiki/Actuarial_present_value) · el valor actual actuarial que sostiene la prima, en inglés
- [Whole life insurance](https://en.wikipedia.org/wiki/Whole_life_insurance) · el seguro de vida entera y sus primas, en inglés
- [Term life insurance](https://en.wikipedia.org/wiki/Term_life_insurance) · el seguro temporal, en inglés
- [Endowment policy](https://en.wikipedia.org/wiki/Endowment_policy) · el seguro mixto, en inglés
- [Premium (insurance)](https://en.wikipedia.org/wiki/Premium_%28insurance%29) · la prima de un seguro, en inglés
- [Law of large numbers](https://en.wikipedia.org/wiki/Law_of_large_numbers) · por qué una cartera grande se acerca al promedio, en inglés
- [Cauchy–Schwarz inequality](https://en.wikipedia.org/wiki/Cauchy%E2%80%93Schwarz_inequality) · la desigualdad de la proposición sobre el riesgo lineal, en inglés
- [Value at risk](https://en.wikipedia.org/wiki/Value_at_risk) · el percentil de la pérdida, en inglés
- [Expected shortfall](https://en.wikipedia.org/wiki/Expected_shortfall) · la pérdida media en la cola, en inglés
- [Adverse selection](https://en.wikipedia.org/wiki/Adverse_selection) · la selección adversa, en inglés
- [Solvency II](https://en.wikipedia.org/wiki/Solvency_II) · el régimen europeo de solvencia de las aseguradoras, en inglés
- [Tablas de mortalidad de la Society of Actuaries](https://mort.soa.org/) · el repositorio público de tablas, con la SULT, en inglés
- [lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · paquete de R con Axn, axn y otras funciones actuariales, en inglés
- [Dickson, Hardy y Waters: Actuarial Mathematics for Life Contingent Risks](https://openlibrary.org/works/OL20746120W) · Cambridge University Press, cap. 6: el cálculo de primas con el principio de equivalencia y con la pérdida
- [Bowers y otros: Actuarial Mathematics](https://openlibrary.org/works/OL19618854W) · Society of Actuaries, cap. 6: las primas netas anuales y su varianza
