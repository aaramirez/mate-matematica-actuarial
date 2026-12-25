---
titulo: "Reservas matemáticas"
curso: "Matemática actuarial"
posicion: "Capítulo 10 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Reservas matemáticas

*En marzo de 2038 Emilia Tobar lleva diez años pagando la prima de 72,15 dólares de su temporal de 100 000. Casi todo lo que ha pagado se fue en el riesgo de esos años, pero no todo: la aseguradora tiene guardados **309,51 dólares** por su póliza, la **reserva**, porque el seguro cuesta menos al principio que al final y la prima es la misma todos los años. La reserva es la pérdida esperada que le queda a la aseguradora por delante: lo que valen los 100 000 que pagaría si Emilia muere en los diez años que faltan, 892,13, menos lo que valen las diez primas que todavía cobrará, 582,62. El capítulo la calcula de tres maneras que dan lo mismo (mirando adelante, mirando atrás y por recurrencia año a año), la separa en prima de ahorro y prima de riesgo, explica por qué puede ser negativa, la lleva a un cierre de balance a mitad de año y a tiempo continuo con la ecuación de Thiele, demuestra que la reserva es el ahorro de cada año acumulado con interés (Lidstone) y termina con los seguros que devuelven las primas o la reserva. En el mixto de Emilia a los 65, la reserva llega a 19 102,10 a los diez años y a 93 747,81 a los veintinueve, en camino a los 100 000.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) fijó la **prima nivelada** de equivalencia: el asegurado paga lo mismo todos los años, aunque el seguro cueste cada vez más porque su edad sube. En los primeros años la prima sobra y en los últimos falta, y la pregunta del capítulo es dónde está lo que sobró. Está en la **reserva matemática** (*policy reserve*, *net premium reserve*): el dinero que la aseguradora debe tener apartado, póliza por póliza, para cumplir lo que prometió. Todo se calcula con la **SULT** (*Standard Ultimate Life Table*) del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) y $i=5\,\%$, con los seguros del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) y las rentas del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) como piezas. La reserva de *varios* estados (válido, inválido, muerto) es del [cap. 18](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html), y la que incluye gastos, del [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html).

> **Imagínalo así.** Una alcancía que se llena y se vacía. Una escuela pide cada año la misma cuota para pagar un gasto que crece: en los primeros años sobra dinero y se guarda; en los últimos falta y se saca de la alcancía. La reserva es lo que hay en la alcancía a mitad del camino. La cuota de equivalencia es la que la deja exactamente vacía al final.

**Observación 10.1** (El caso de Emilia). **Emilia Tobar** (35 años el 1-3-2028, **Seguros Ejemplo**) tiene la temporal a 20 años de 100 000 dólares del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html), con prima nivelada de **72,15 dólares** al inicio de cada año. En este capítulo se calcula lo que la aseguradora tiene apartado por esa póliza al final de cada año. Su otra póliza de referencia es el **mixto a los 65** (30 años), con prima de 1 490,29. Todo en dólares, SULT, 5 %.

## Concepto: la reserva como pérdida esperada futura

Del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html): la pérdida del asegurador en el momento de emitir la póliza es $L$, y con la prima de equivalencia su esperanza vale cero. Pasados $t$ años, si el asegurado vive, el asegurador se pregunta lo mismo mirando adelante.

**Definición 10.2** (pérdida futura y reserva). Sea una póliza sobre $(x)$ con beneficio por muerte $b_{k+1}$ al final del año $k+1$, a veces un beneficio por vida $b_n$ a los $n$ años, y prima nivelada $P$ al inicio de cada año mientras viva hasta el año $m$. Si $(x)$ vive $t$ años, la **pérdida futura** (*future loss*) en el momento $t$ es el valor actual en $t$ de los beneficios que faltan menos el de las primas que faltan, ${}_tL$. La **reserva** (*reserve*) al final del año $t$ es su esperanza condicionada a que viva, en términos de **VAA** (valor actual actuarial, *expected present value*):

$$
{}_tV=E\bigl[{}_tL\mid T_x>t\bigr]=\operatorname{VAA}_t(\text{beneficios futuros})-P\,\operatorname{VAA}_t(\text{renta de primas futuras}).\tag{10.1}
$$

Se dice **terminal** (*terminal reserve*) porque se toma justo antes de cobrar la prima siguiente: la que vence en $t$ aún es futura y se descuenta de la reserva.

Para las tres pólizas de Emilia, con $K'$ la vida futura de $(x+t)$, los dos VAA se escriben con las funciones del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) y del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) evaluadas en la edad $x+t$ y el plazo que queda:

- **temporal a $n$ años**: ${}_tV=b\,A^1_{x+t:\overline{n-t}|}-P\,\ddot a_{x+t:\overline{n-t}|}$;
- **mixto a $n$ años**: ${}_tV=b\,A_{x+t:\overline{n-t}|}-P\,\ddot a_{x+t:\overline{n-t}|}$;
- **vitalicio**: ${}_tV=b\,A_{x+t}-P\,\ddot a_{x+t}$.

Con ${}_0V=0$ por equivalencia, y al terminar el plazo ${}_nV=0$ en el temporal (se acabó el riesgo y no se debe nada) y ${}_nV=b$ en el mixto (se paga la suma asegurada al que vive).

*Diagrama: **La reserva de Emilia al cierre del año 10 (45 años).** Lo ocurrido en los diez años de la izquierda ya no entra. De ahí en adelante: hacia arriba, las diez primas de 72,15 que cobrará mientras ella viva; hacia abajo, los 100 000 que pagaría si muere, con la probabilidad de cada año (0,000771 el primero, 0,001779 el décimo). Valen hoy 892,13 y 582,62: la reserva es la diferencia, 309,51.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-1))

**Emilia a los diez años.** Al final del año 10 tiene 45 años: $100\,000\,A^1_{45:\overline{10}|}=892{,}13$, $\ddot a_{45:\overline{10}|}=8{,}075094$ y $P\,\ddot a=582{,}62$, de modo que ${}_{10}V=892{,}13-582{,}62=\mathbf{309{,}51}$ dólares. Es poco: 0,31 % de la suma asegurada. Para una cartera de 1 000 pólizas iguales vigentes al cierre del año 10, la aseguradora debe tener apartados 309 511,63 dólares. La pérdida ${}_{10}L$ de una póliza es muy dispersa: media 309,51, pero desviación de 8 201,35, porque con probabilidad 0,011993 Emilia muere en esos diez años y la pérdida es de casi 100 000.

| póliza de Emilia (35 años) | prima | reserva al final del año |
|---|---|---|
| temporal a 20 años | 72,15 | ${}_5V=177{,}49$; ${}_{10}V=309{,}51$; ${}_{15}V=308{,}14$; ${}_{19}V=99{,}03$ |
| mixto a los 65 | 1 490,29 | ${}_{10}V=19\,102{,}10$; ${}_{20}V=49\,862{,}61$; ${}_{29}V=93\,747{,}81$ |
| vitalicio | 508,81 | ${}_{10}V=6\,095{,}90$; ${}_{20}V=15\,353{,}09$; ${}_{30}V=28\,582{,}98$ |

*Diagrama: **Las reservas de tres pólizas de Emilia.** A la izquierda, el temporal: sube hasta 333,22 al final del año 13 y baja a cero en el 20. A la derecha, como porcentaje de la suma, el mixto (llega al 100 % en el año 30) y el vitalicio (a los 60 años de póliza lleva el 79,96 %). La forma de cada curva es el tipo de seguro: el temporal caduca, el mixto es ahorro y el vitalicio es un pago seguro que se acerca.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-2))

> **Laboratorio interactivo: Mira la reserva de un mixto, de un vitalicio y de un temporal crecer o volver a cero a lo largo de la póliza**
>
> Con el selector de seguro, la edad de 20 a 60 años, el plazo de 5 a 45 y la tasa técnica de 1 % a 8 %, el laboratorio calcula con la SULT la prima nivelada de equivalencia y la reserva al final de cada año, por recurrencia hacia atrás. Arriba dibuja la póliza elegida; abajo, las tres pólizas de la misma edad como porcentaje de la suma asegurada. Los botones fijan el caso de Emilia: temporal a 20 años (72,15; reserva máxima 333,22 al año 13), mixto a 30 años (1 490,29; 19 102,10 a los 10 años) y vitalicio (508,81). ¿Qué pasa con el máximo de la reserva del temporal al subir la edad? ¿Por qué el mixto llega a la suma asegurada y el vitalicio no? ¿Qué le hace a la reserva bajar la tasa técnica del 5 % al 3 %?
>
> Reserva al final del año t, por póliza vigente y antes de la prima siguiente: *V_t* = VAA de los beneficios futuros − P · ä de las primas futuras, con la prima nivelada de equivalencia, suma asegurada de 100 000 y la SULT. La gráfica de abajo pone las tres pólizas en la misma escala (porcentaje de la suma asegurada, mismos x, n e i).
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-lab-1

## Métodos prospectivo y retrospectivo y su equivalencia (demostración)

La [Definición 10.2](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-reserva) mira *hacia adelante*: es el método **prospectivo** (*prospective method*). Hay otra forma de contar, mirando *hacia atrás*: lo que la aseguradora ha cobrado en $t$ años, llevado a $t$ con interés y con la supervivencia de los que quedan, menos lo que ya pagó. Es el método **retrospectivo** (*retrospective method*). Con la notación del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html), el factor ${}_tE_x=v^t\,{}_tp_x$ lleva un pago de hoy al futuro *para los que viven*: el **valor acumulado** (*accumulated value*) de una renta es $\ddot s_{x:\overline{t}|}=\ddot a_{x:\overline{t}|}/{}_tE_x$, y el **costo acumulado del seguro** (*accumulated cost of insurance*) es ${}_tk_x=A^1_{x:\overline{t}|}/{}_tE_x$.

**Teorema 10.3** (prospectiva = retrospectiva). Si $P$ es la prima de equivalencia, para $0\le t\le n$

$$
b\,A^1_{x+t:\overline{n-t}|}-P\,\ddot a_{x+t:\overline{n-t}|}=\frac{P\,\ddot a_{x:\overline{t}|}-b\,A^1_{x:\overline{t}|}}{{}_tE_x}=P\,\ddot s_{x:\overline{t}|}-b\,{}_tk_x.\tag{10.2}
$$

**Demostración · [Teorema 10.3](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-pr).** Se parte la renta y el seguro en el tramo $[0,t)$ y el tramo $[t,n)$, como en el [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html): $\ddot a_{x:\overline{n}|}=\ddot a_{x:\overline{t}|}+{}_tE_x\,\ddot a_{x+t:\overline{n-t}|}$ y $A^1_{x:\overline{n}|}=A^1_{x:\overline{t}|}+{}_tE_x\,A^1_{x+t:\overline{n-t}|}$ (llegar vivo a $x+t$ y empezar de nuevo). Multiplicando el miembro izquierdo de [(10.2)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-pr) por ${}_tE_x$:

$$
{}_tE_x\,{}_tV=b\bigl(A^1_{x:\overline{n}|}-A^1_{x:\overline{t}|}\bigr)-P\bigl(\ddot a_{x:\overline{n}|}-\ddot a_{x:\overline{t}|}\bigr)=\bigl(b\,A^1_{x:\overline{n}|}-P\,\ddot a_{x:\overline{n}|}\bigr)+P\,\ddot a_{x:\overline{t}|}-b\,A^1_{x:\overline{t}|}.
$$

El primer paréntesis es $E[{}_0L]=0$ por equivalencia. Queda ${}_tE_x\,{}_tV=P\,\ddot a_{x:\overline{t}|}-b\,A^1_{x:\overline{t}|}$; se divide entre ${}_tE_x$. $\blacksquare$

∎

La demostración dice también cuándo falla: si la prima no es la de equivalencia, el primer paréntesis es $E[{}_0L]\ne0$ y los dos métodos difieren en $E[{}_0L]/{}_tE_x$ (ejercicio 5), como pasa con la prima *comercial* del [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html).

Con Emilia a $t=10$: $\ddot a_{35:\overline{10}|}=8{,}092602$, ${}_{10}E_{35}=0{,}610689$, $P\ddot a=583{,}88$ y $100\,000\,A^1_{35:\overline{10}|}=394{,}86$, de modo que $(583{,}88-394{,}86)/0{,}610689=309{,}51$, igual que mirando adelante. Con las columnas del acumulado, $\ddot s_{35:\overline{10}|}=13{,}2516$ y ${}_{10}k_{35}=0{,}006466$: las diez primas acumuladas valen 956,10 por póliza que sigue viva y el costo del seguro de esos años, 646,59; **lo que quedó es la reserva**. En el mixto, la misma cuenta da 19 102,10.

*Diagrama: **Dos caminos a la misma reserva.** Retrospectivo: $(P\ddot a_{35:\overline{10}|}-100\,000\,A^1_{35:\overline{10}|})/{}_{10}E_{35}=(583{,}88-394{,}86)/0{,}610689$. Prospectivo: $892{,}13-582{,}62$. Los dos dan 309,51 porque la prima es la de equivalencia y el tramo ya vivido se cancela de los dos lados.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-3))

El método prospectivo es el que se programa, porque solo necesita la tabla y la póliza; el retrospectivo es el que explica *qué es* la reserva: un fondo de ahorro de los asegurados que sobreviven.

## La recurrencia de Fackler, prima de ahorro y prima de riesgo

Calcular cada reserva con dos VAA es lento en una cartera de millones de pólizas. Hay una forma que usa solo lo que pasó en *un año*.

**Teorema 10.4** (recurrencia de Fackler). Sea $P$ la prima de equivalencia, $b_{t+1}$ el beneficio por muerte del año $t+1$ y $q_{x+t}$, $p_{x+t}$ las probabilidades de morir y de sobrevivir ese año. Entonces

$$
\bigl({}_tV+P\bigr)(1+i)=q_{x+t}\,b_{t+1}+p_{x+t}\,{}_{t+1}V,\qquad {}_{t+1}V=\frac{({}_tV+P)(1+i)-q_{x+t}\,b_{t+1}}{p_{x+t}}.\tag{10.3}
$$

**Demostración · [Teorema 10.4](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-fackler).** La reserva ${}_tV$ es el VAA de lo que viene desde $t$, con la prima de $t$ todavía por cobrar. Se condiciona en el año $t+1$: ${}_tV=-P+v\,q_{x+t}\,b_{t+1}+v\,p_{x+t}\,{}_{t+1}V$, porque se cobra $P$ ahora (cuenta como menos reserva), con probabilidad $q_{x+t}$ se paga $b_{t+1}$ al final del año y con probabilidad $p_{x+t}$ se llega a $t+1$ con una reserva ${}_{t+1}V$ (esto es el VAA a $t+1$ y se descuenta un año). Se pasa $-P$ al otro lado y se multiplica por $1+i$. $\blacksquare$

∎

Se lee como una caja: la reserva y la prima, con interés, financian el pago a los que mueren, $q\,b$, y lo que queda se reparte entre los $p$ que siguen vivos.

*Diagrama: **Un año de la póliza de Emilia (año 11, de 45 a 46 años).** De ${}_{10}V=309{,}51$ se suman 72,15 de prima y se capitaliza (400,74); se resta lo que cuesta el beneficio, $q\cdot100\,000=77{,}11$; se divide entre $p=0{,}999229$ y sale ${}_{11}V=323{,}88$. Abajo, de dónde viene el cambio de la reserva: prima 72,15, interés 19,08 y costo del riesgo −76,86.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-4))

Con la recurrencia, la reserva se calcula año a año desde ${}_0V=0$, sin sumar nada. Para el primer año de Emilia, con $q_{35}=0{,}00039125$: ${}_1V=(0+72{,}1498)\cdot1{,}05=75{,}7573$; menos $39{,}125$ queda $36{,}6323$; dividido entre $0{,}99960875$ da **36,65**.

Hay una forma de leer la prima nivelada que sale de aquí. Cada año, la prima se parte en dos pedazos, y para verlos conviene despejar:

**Definición 10.5** (prima de riesgo y prima de ahorro). Se llama **capital en riesgo** (*net amount at risk*) del año $t+1$ a $b_{t+1}-{}_{t+1}V$, lo que la aseguradora pone de su bolsillo si la persona muere, porque la reserva ya cubre una parte. La **prima de riesgo** (*risk premium*) y la **prima de ahorro** (*savings premium*) son

$$
P^R_t=v\,q_{x+t}\,\bigl(b_{t+1}-{}_{t+1}V\bigr),\qquad P^S_t=v\,{}_{t+1}V-{}_tV,\qquad P=P^R_t+P^S_t.\tag{10.4}
$$

La suma es una identidad: de [(10.3)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-fackler), $P=v\,q\,b+v\,p\,{}_{t+1}V-{}_tV$, y con $p=1-q$ queda $P=v\,q\,(b-{}_{t+1}V)+v\,{}_{t+1}V-{}_tV$. La prima de riesgo **paga el seguro del año** (la mortalidad de ese año sobre el capital en riesgo) y coincide con la prima natural del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) solo cuando ${}_{t+1}V=0$; la de ahorro **va a la reserva** (el aumento de la reserva descontado un año). Con Emilia, temporal:

| año | edad | prima de riesgo | prima de ahorro | suma |
|---|---|---|---|---|
| 1 | 35 | 37,25 | 34,90 | 72,15 |
| 10 | 44 | 67,44 | 4,71 | 72,15 |
| 11 | 45 | 73,20 | −1,05 | 72,15 |
| 20 | 54 | 171,18 | −99,03 | 72,15 |

Al principio, la mitad de la prima va a la reserva; en el año 11 ya no hay ahorro (el riesgo cuesta más que la prima y la reserva baja) y en el año 20 la reserva entera, 99,03, se usa para pagar el riesgo. En el mixto el reparto es otro: la prima de riesgo es 36,69 el primer año, 54,73 el décimo, 85,82 el vigésimo y 0 el último (con 100 000 por pagar de todos modos, el capital en riesgo es cero), y el ahorro es casi toda la prima, 1 453,60 el primer año.

*Diagrama: **Del mixto a los 65, año por año.** Arriba, la prima de 1 490,29 dividida en prima de ahorro (verde) y de riesgo (rojo), que es pequeña porque casi todo se ahorra. Abajo, la reserva como una escalera: cada escalón es el ahorro del año más el interés, y llega a 100 000 en el año 30 (19 102,10 al año 10; 49 862,61 al año 20; 93 747,81 al año 29).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-5))

> **Laboratorio interactivo: Fackler paso a paso: separa cada prima en ahorro y riesgo y mira la reserva avanzar un año**
>
> Antes de ver nada, apuesta cuánto vale la reserva al final del año que elijas (el deslizador va de 1 al último año; por defecto, el año 11 del temporal de Emilia) y escríbela. «Comprobar» compara tu apuesta con el cálculo; «Revelar» muestra los cinco pasos con los números de la tabla: la reserva que había, más la prima, con interés, menos $q\,b$, entre $p$. A la izquierda, la cascada de ese año; a la derecha, las primas de riesgo y de ahorro de todos los años, con el año elegido resaltado. ¿En qué año el ahorro del temporal pasa a ser negativo? ¿Qué parte de la prima del mixto es ahorro el último año? ¿Cuánto vale el capital en riesgo del mixto en el año 29?
>
> Fackler: (V_t−1 + P)(1 + i) = q_x+t−1 · b + p_x+t−1 · V_t. Con la prima de riesgo v q (b − V_t) y la de ahorro v V_t − V_t−1, que suman P. Primero apuesta; después comprueba o revela.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-lab-2

## Reserva negativa: cuándo aparece y qué significa

El temporal de Emilia tiene reserva positiva todo el tiempo, y por eso la reserva suena a dinero «guardado». No siempre lo es. En la alcancía de la analogía, la reserva sería negativa si la escuela cobrara *de menos* al principio y *de más* al final, porque el gasto es grande temprano y chico después.

**Definición 10.6** (reserva negativa). Hay **reserva negativa** (*negative reserve*) en el año $t$ cuando ${}_tV<0$, es decir, cuando el VAA de las primas futuras supera al de los beneficios futuros: la póliza «debe» más de lo que «tiene».

Por Lidstone (más abajo), pasa cuando el tramo final de la póliza deja un ahorro positivo (la prima nivelada vuelve a sobrar) y pesa más que el tramo anterior, en el que se quedó corta. El ejemplo del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) lo muestra: el **desgravamen** de Emilia (un préstamo de 100 000 a 20 años al 9 %, cuota de 10 954,65) paga el saldo del préstamo, que baja cada año. Su prima anual nivelada es **40,04** (la prima única era 521,46). El costo natural de cada año empieza en 36,53, llega a 47,56 en el año 10 por la mortalidad y baja otra vez a cero porque el saldo se acaba. La reserva queda así: positiva los primeros años (máximo 8,13 al final del año 4), cambia de signo entre los años 7 (0,34) y 8 (−5,31), llega a **−73,93** al final del año 16 y vuelve a cero al 20.

*Diagrama: **El desgravamen de Emilia.** A la izquierda, el costo natural de cada año contra la prima nivelada de 40,04: sobra en los años 1 a 3 (verde), falta en los años 4 a 16 (rojo) y sobra otra vez al final, cuando el saldo casi no queda. A la derecha, la reserva: positiva hasta el año 7 y negativa después, con un mínimo de −73,93 en el año 16.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-6))

¿Qué significa una reserva negativa? Que las primas que todavía llegarán valen más que el seguro que todavía hay que pagar: el contrato es, para la aseguradora, un **activo**. Lo que suele regular la ley sobre reservas mínimas, y la reserva que se hace negativa *por diseño* con los gastos iniciales, son del [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html). Para la cobertura $b_{k+1}=100\,000\,(1+g\,k)$ de un temporal a 20 años de una persona de 35, la reserva es negativa en algún año si la pendiente es menor que $g^*=-3{,}98\,\%$ por año: con $g=-5\,\%$, la prima es 34,02 y el mínimo de la reserva, −62,08 (año 15); con $g=+10\,\%$, la prima es 148,41 y la reserva sube hasta 1 118,19.

> **Laboratorio interactivo: Contraejemplo: cambia la pendiente de la cobertura (creciente, o decreciente como la del desgravamen) y mira cuándo aparece una reserva negativa y qué la produce**
>
> Primero apuesta: ¿puede la reserva de un temporal con prima nivelada ser negativa? Después «Comprobar»: el laboratorio fija una pendiente de $-5\,\%$ y la compara con tu apuesta. Con el deslizador de la pendiente $g$ de la cobertura (de $-5\,\%$ a $+10\,\%$ por año de la suma inicial) o el selector «desgravamen», dibuja el costo natural de cada año contra la prima nivelada y la reserva, con lo negativo en el color de alerta. Los botones fijan los casos: nivel (Emilia, mínimo 0 y máximo 333,22), creciente (+10 %), decreciente ($-5\,\%$) y el desgravamen de Emilia (mínimo −73,93). ¿Desde qué pendiente deja de ser negativa la reserva? ¿Qué pasa con el costo natural del primer año cuando la cobertura crece? ¿Por qué con cobertura creciente la reserva no es nunca negativa?
>
> Cobertura del año k + 1: b_k+1 = 100 000 (1 + g k), temporal a 20 años, edad 35, i = 5 %, SULT; el desgravamen paga el saldo del préstamo de 100 000 a 20 años al 9 % (cap. 7). La reserva es negativa cuando el tramo final de la póliza deja un ahorro positivo (la prima nivelada vuelve a sobrar) y pesa más que el tramo anterior, en el que se quedó corta (teorema de Lidstone).
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-lab-3

## Reservas en períodos fraccionarios y reservas de balance

Hasta aquí, la reserva es una foto al *final de un año de póliza*. Pero el balance de una aseguradora se cierra el 31 de diciembre, y las pólizas se emiten todo el año. Emilia contrató el 1 de marzo de 2028: a fin de ese año ha transcurrido una fracción $s=10/12$ de su primer año de póliza, y la aseguradora necesita la reserva en ese punto.

**Proposición 10.7** (reserva a mitad de año). Para $0\le s<1$, con la prima de $t$ ya cobrada y la de $t+1$ por cobrar, la reserva en el momento $t+s$ es

$$
{}_{t+s}V=v^{1-s}\Bigl[{}_{1-s}q_{x+t+s}\,b_{t+1}+{}_{1-s}p_{x+t+s}\,{}_{t+1}V\Bigr]\tag{10.5}
$$

y se aproxima por **interpolación lineal** (*linear interpolation*) con $(1-s)\,({}_tV+P)+s\,{}_{t+1}V$.

**Demostración · [Proposición 10.7](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-frac).** Desde $t+s$ quedan $1-s$ años de año de póliza sin prima por cobrar; si $(x+t+s)$ muere antes de $t+1$ se paga $b_{t+1}$ al final del año de póliza, es decir, dentro de $1-s$ años; si vive, la reserva a $t+1$ vale ${}_{t+1}V$ (ya con la prima que vence ahí restada). Se descuenta $1-s$ años. Para $s=0$ la fórmula da $v[q\,b+p\,{}_{t+1}V]={}_tV+P$ por [(10.3)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-fackler); para $s\to1$ da ${}_{t+1}V$. La interpolación lineal une esos dos extremos con una recta. $\blacksquare$

∎

Con Emilia, **reserva de balance** (*balance sheet reserve*) al 31-12-2028: ${}_{10/12}V=42{,}9566$ exacta, y 42,5642 por interpolación lineal entre 72,15 (la prima del 1-3-2028) y 36,65 (el final del primer año). A mitad de año, $s=\tfrac12$, la lineal es la **reserva media** (*mean reserve*), $\tfrac12({}_tV+P+{}_{t+1}V)$: en el año 11, 352,77 contra 354,37 exacta; en el año 1, 54,40 contra 55,09. Para las pólizas de una misma edad de póliza emitidas de forma pareja durante el año, la reserva de balance por póliza es el promedio de ${}_{t+s}V$ para $s\in[0,1)$, que la reserva media aproxima.

*Diagrama: **Dentro del primer año de Emilia.** A la izquierda, la reserva exacta y la interpolada entre 72,15 al emitir y 36,65 al cumplir el año: a 10/12 del año valen 42,96 y 42,56. A la derecha, el calendario: emisión el 1-3-2028, cierre de balance el 31-12-2028 y segunda prima el 1-3-2029. La interpolación queda por debajo de la exacta en el temporal y por encima en el mixto, siempre por poco.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-7))

Si las primas se pagan **mensualmente**, el VAA de la renta cambia. Con el mismo VAA de beneficios y la renta fraccionada $\ddot a^{(12)}_{35:\overline{20}|}=12{,}7329$ del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html), el total anual pagado en 12 cuotas debe ser 73,80 (cuota de 6,15) y no 72,15: cobrar más tarde cuesta intereses y mortalidad. La reserva de balance con primas fraccionadas se calcula igual que antes con la renta fraccionada: al final del año 10, ${}_{10}V^{(12)}=892{,}13-73{,}80\cdot7{,}8932=309{,}62$ contra 309,51 con primas anuales.

## Reservas continuas: la ecuación diferencial de Thiele

Si el beneficio se paga en el momento de la muerte y la prima se cobra de forma continua, $\bar P$ por año, la recurrencia de Fackler de un año se convierte en una ecuación diferencial de un instante. Es la **ecuación de Thiele** (*Thiele's differential equation*), del actuario danés Thorvald Thiele, del siglo XIX.

**Teorema 10.8** (ecuación de Thiele). Sea ${}_t\bar V$ la reserva continua en $t$ de un seguro sobre $(x)$ con suma $b$ pagadera al morir, tasa $\delta$ y prima continua $\bar P$. Entonces

$$
\frac{d}{dt}\,{}_t\bar V=\delta\,{}_t\bar V+\bar P-\mu_{x+t}\bigl(b-{}_t\bar V\bigr).\tag{10.6}
$$

Con la condición final ${}_n\bar V=0$ en el temporal, ${}_n\bar V=b$ en el mixto, y ${}_{\omega-x}\bar V=b$ en el vitalicio (a la edad límite).

**Demostración · [Teorema 10.8](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-thiele).** La reserva es ${}_t\bar V=\dfrac{1}{v^t\,{}_tp_x}\Bigl[\displaystyle\int_t^nb\,v^s\,{}_sp_x\,\mu_{x+s}\,ds-\bar P\int_t^nv^s\,{}_sp_x\,ds+(\text{beneficio por vida})\Bigr]$. Sea $F(t)=v^t\,{}_tp_x\,{}_t\bar V$ el corchete. Se deriva con la regla de Leibniz: $F'(t)=-v^t\,{}_tp_x\,(b\,\mu_{x+t}-\bar P)$. Por otro lado, $\frac{d}{dt}\bigl(v^t\,{}_tp_x\bigr)=-(\delta+\mu_{x+t})\,v^t\,{}_tp_x$, así que $F'=v^t\,{}_tp_x\bigl[{}_t\bar V'-(\delta+\mu_{x+t}){}_t\bar V\bigr]$. Se igualan los dos $F'$, se divide entre $v^t\,{}_tp_x$ y se despeja la derivada: ${}_t\bar V'=(\delta+\mu_{x+t}){}_t\bar V-b\mu_{x+t}+\bar P$, que es [(10.6)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-thiele). La condición final sale de la definición: en $t=n$ ya no queda tiempo para pagar primas ni muertes, solo el beneficio por vida. $\blacksquare$

∎

Se lee igual que Fackler, pero por instante: la reserva crece por **el interés que gana** ($\delta\,V$) y **la prima** ($\bar P$) y se gasta en el **costo del riesgo**, $\mu_{x+t}(b-V)$, la mortalidad del instante por el capital en riesgo. Es una ecuación lineal de primer orden con condición *final* y no inicial: se resuelve **hacia atrás**, y por eso el programa parte de $t=n$. Para el temporal de Emilia con pago continuo, $\bar P=75{,}76$ al año; con la condición ${}_{20}\bar V=0$, la solución es ${}_5\bar V=181{,}87$, ${}_{10}\bar V=317{,}155$, ${}_{15}\bar V=315{,}75$ y ${}_{19}\bar V=101{,}47$, **idénticas** a la fórmula con integrales. Para el mixto: $\bar P=1\,530{,}75$ y ${}_{10}\bar V=19\,130{,}55$, ${}_{20}\bar V=49\,911{,}87$, ${}_{29}\bar V=93\,760{,}20$. Son algo mayores que las de fin de año (309,51 y 19 102,10), porque aquí el beneficio se paga al morir y la prima se cobra de forma continua, no al inicio del año.

*Diagrama: **Thiele como un depósito.** A la izquierda, la reserva recibe el interés $\delta V$ y la prima continua $\bar P=75{,}76$, y pierde el costo del riesgo $\mu(b-V)$; la velocidad con que cambia es la diferencia. A la derecha, la solución del temporal de Emilia, integrada hacia atrás desde ${}_{20}\bar V=0$: pasa por 181,872, 317,155 y 315,750 en los años 5, 10 y 15.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-8))

Casi nunca hay fórmula cerrada. Se integra con un método numérico: **Euler** da un paso por la pendiente del punto inicial, **Runge-Kutta de cuarto orden** (*fourth-order Runge-Kutta*, RK4) promedia cuatro pendientes por paso. Con pasos de un año, RK4 da ${}_{10}\bar V=317{,}1549$ (error de 0,0001 dólares) y Euler 367,77 (50,62 de error): RK4 gana. Las ecuaciones diferenciales ordinarias están en [su curso](https://aaramirez.github.io/mate-ecuaciones-diferenciales/temario.html) y el análisis del error numérico en [Análisis numérico](https://aaramirez.github.io/mate-analisis-numerico/temario.html). La ecuación de Thiele se generaliza a varios estados en el [cap. 18](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html).

> **Laboratorio interactivo: Thiele en vivo: resuelve la ecuación diferencial hacia atrás y compárala con la fórmula prospectiva**
>
> Con el selector de seguro (temporal a 20 años, mixto a 30 o vitalicio), el método (Euler o Runge-Kutta de cuarto orden) y el paso $h$ de 2 años a 0,02, el laboratorio calcula la prima continua $\bar P$, resuelve Thiele de $t=n$ a $0$ y dibuja la reserva contra la fórmula prospectiva por integración numérica, y el error de cada paso. El caso inicial es el temporal de Emilia con RK4 y $h=0{,}25$: $\bar P=75{,}76$ y ${}_{10}\bar V=317{,}155$. El botón «Euler con paso grande» fija el vitalicio con Euler y $h=2$, que falla por completo. ¿Cuánto vale el error con Euler y $h=1$ en el temporal? ¿Y con RK4? ¿Qué tiene el vitalicio que hace que Euler necesite un paso tan chico?
>
> Thiele: dV/dt = δ V + P̄ − μ_x+t (b − V), con V(n) = 0 en el temporal, b en el mixto y b en el vitalicio (en la edad límite 121). P̄ es la prima continua de equivalencia con el beneficio pagado en el momento de la muerte. Se integra de t = n hacia 0, y se compara con (b Ā + sb · E − P̄ ā) / (v^t _tp_x) calculado por integración numérica.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-lab-4

### Práctica (en la terminal): Resuelve la ecuación de Thiele con scipy.integrate.solve_ivp para un vitalicio con ley de Makeham

Vas a calcular la prima continua del vitalicio de Emilia, integrar la ecuación de Thiele *hacia atrás* desde la edad límite 121 con $V=100\,000$, y compararla con la reserva prospectiva calculada con integrales (`quad`). Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado y `act.py` descargado (si ya lo hiciste, sáltate las dos últimas líneas).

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

1. Guarda este programa como `reserva_thiele.py`.

```
# Cap. 10: la ecuación de Thiele de un vitalicio con ley de Makeham, resuelta hacia atrás y comparada con la reserva prospectiva
# Uso: python reserva_thiele.py   (escribe reserva_thiele.csv y reserva_thiele.png)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.integrate import quad, solve_ivp
from act import mu, tpx

b, x, i = 100_000, 35, 0.05
delta = np.log(1 + i)
omega = 121                       # edad límite de la SULT
n = omega - x                     # años hasta la edad límite

# 1. prima continua de equivalencia: P = b * Abar / abar (vitalicio, pago en el momento de la muerte)
Abar = quad(lambda t: np.exp(-delta * t) * tpx(t, x) * mu(x + t), 0, n, limit=300)[0]
abar = quad(lambda t: np.exp(-delta * t) * tpx(t, x), 0, n, limit=300)[0]
P = b * Abar / abar
print(f"Abar_35 = {Abar:.6f}  abar_35 = {abar:.6f}  prima continua P = {P:.4f}")

# 2. la ecuación de Thiele:  dV/dt = delta V + P - mu(x+t) (b - V),  con V(n) = b (a la edad límite se paga seguro)
def thiele(t, V):
    return delta * V + P - mu(x + t) * (b - V)

sol = solve_ivp(thiele, [n, 0], [b], method="Radau", rtol=1e-10, atol=1e-9, dense_output=True)

# 3. la reserva prospectiva en t: b Abar_(x+t) - P abar_(x+t)
def prospectiva(t):
    r = n - t
    A = quad(lambda s: np.exp(-delta * s) * tpx(s, x + t) * mu(x + t + s), 0, r, limit=300)[0]
    a = quad(lambda s: np.exp(-delta * s) * tpx(s, x + t), 0, r, limit=300)[0]
    return b * A - P * a

filas = []
for t in (0, 5, 10, 20, 30, 40, 50, 60, 70, 80):
    filas.append((t, x + t, float(sol.sol(t)[0]), prospectiva(t)))
df = pd.DataFrame(filas, columns=["t", "edad", "thiele", "prospectiva"])
df["diferencia"] = df.thiele - df.prospectiva
print(df.round(4).to_string(index=False))
print(f"\nV(0) = {sol.sol(0)[0]:.6f} (debe ser 0);  V({n}) = {sol.sol(n)[0]:.2f} (debe ser {b})")
print(f"diferencia máxima con la prospectiva en esos años: {df.diferencia.abs().max():.2e}")

# 4. y si se integra hacia adelante desde V(0) = 0 con el paso de Euler, que acumula el error y queda lejos
for h in (1.0, 0.1):
    V, t = 0.0, 0.0
    while t < 60 - 1e-9:
        V += h * thiele(t, V)
        t += h
    print(f"Euler hacia adelante, paso {h}: V(60) = {V:,.2f} (Thiele hacia atrás: {sol.sol(60)[0]:,.2f})")

df.to_csv("reserva_thiele.csv", index=False)
ts = np.linspace(0, 80, 161)
plt.figure(figsize=(7, 4))
plt.plot(ts, [sol.sol(t)[0] for t in ts], label="Thiele (hacia atrás)")
plt.plot(df.t, df.prospectiva, "o", label="prospectiva")
plt.axhline(b, color="k", lw=0.8, ls="--")
plt.xlabel("años desde la emisión (edad 35 + t)"); plt.ylabel("reserva (US$)")
plt.title("Reserva del vitalicio de 100 000 (SULT, 5 %)"); plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig("reserva_thiele.png", dpi=150)
plt.show()
```

2. Córrelo:

```
python reserva_thiele.py
```

**Qué observar:** que la prima continua de equivalencia es $\bar P=535{,}5568$ (con $\bar A_{35}=0{,}098910$ y $\bar a_{35}=18{,}468676$; la prima anual del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) era 508,81); que la solución de la ecuación de Thiele coincide con la reserva prospectiva en todos los años (6 262,44 a los 10 años, 15 772,83 a los 20 y 29 365,50 a los 30; la diferencia máxima es de centavos); que $V(0)=0$ y $V(86)=100\,000$: la reserva final es la suma asegurada, porque a la edad límite el beneficio se paga seguro; y que Euler hacia adelante con pasos de 1 año da 63 925,18 a los 60 años de póliza y con 0,1 da 79 862,74, lejos de los 82 226,03 de Thiele hacia atrás.

## Variación de la reserva y el teorema de Lidstone

La recurrencia de Fackler [Teorema 10.4](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-fackler) se reordena para ver **qué cambia la reserva** de un año al siguiente. Sumando $q\,{}_{t+1}V$ a los dos lados de [(10.3)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-fackler):

$$
{}_{t+1}V-{}_tV=P+i\,\bigl({}_tV+P\bigr)-q_{x+t}\bigl(b_{t+1}-{}_{t+1}V\bigr).\tag{10.7}
$$

La reserva sube por la **prima** y por el **interés** sobre la reserva más la prima, y baja por el **costo del riesgo**: la mortalidad del año por el capital en riesgo. Con Emilia, en el año 11: $72{,}15+19{,}08-76{,}86=14{,}37=323{,}88-309{,}51$.

Esa descomposición, acumulada año a año, da el teorema de **Lidstone**, en la forma que usa este curso: la reserva es el **ahorro neto** de cada año, acumulado con el interés.

**Teorema 10.9** (teorema de Lidstone). Con las primas de riesgo $P^R_h$ de [(10.4)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-pp),

$$
{}_tV=\sum_{h=0}^{t-1}\bigl(P-P^R_h\bigr)\,(1+i)^{t-h}=-\sum_{h=t}^{n-1}\bigl(P-P^R_h\bigr)\,(1+i)^{t-h}\qquad(\text{temporal, }{}_nV=0).\tag{10.8}
$$

**Demostración · [Teorema 10.9](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-lidstone).** De [(10.4)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-pp), $P-P^R_h=v\,{}_{h+1}V-{}_hV$, es decir, ${}_{h+1}V=\bigl({}_hV+P-P^R_h\bigr)(1+i)$: la reserva solo crece con interés más el ahorro neto, sin mortalidad en la fórmula (la mortalidad ya está dentro de $P^R_h$). Se itera desde ${}_0V=0$: ${}_tV=\sum_{h=0}^{t-1}(P-P^R_h)(1+i)^{t-h}$. Para el segundo miembro, en $t=n$ la suma vale ${}_nV=0$; multiplicada por $(1+i)^{t-n}$ queda $\sum_{h=0}^{n-1}(P-P^R_h)(1+i)^{t-h}=0$, y partiéndola en $h<t$ y $h\ge t$ se pasa el segundo tramo al otro lado. $\blacksquare$

∎

**Corolario 10.10** (el signo de la reserva). Sea un temporal (${}_nV=0$) y $s_h=P-P^R_h$ el ahorro neto del año $h+1$. Si $s_h\ge0$ para $h<m$ y $s_h\le0$ para $h\ge m$ (primero se ahorra y después se gasta), entonces ${}_tV\ge0$ para todo $t$. Si el patrón es el contrario (primero $s_h\le0$ y después $s_h\ge0$), entonces ${}_tV\le0$ para todo $t$.

**Demostración · [Corolario 10.10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-lid-signo).** Para $t\le m$, ${}_tV=\sum_{h<t}s_h(1+i)^{t-h}$ es suma de términos $\ge0$ (primer miembro de [(10.8)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-lid)). Para $t>m$, la segunda expresión de [(10.8)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-lid) da ${}_tV=-\sum_{h\ge t}s_h(1+i)^{t-h}\ge0$, porque en ese tramo $s_h\le0$. El caso contrario es igual con las desigualdades invertidas. $\blacksquare$

∎

Para el temporal de Emilia, el ahorro neto es $34{,}90$ el año 1, positivo hasta el año 10 (4,71) y negativo desde el 11 ($-1{,}05$, hasta $-99{,}03$ el año 20): el patrón de «primero se ahorra, después se gasta», y por Lidstone la reserva nunca es negativa, como se vio. Acumulando con el 5 %, $34{,}90\cdot1{,}05=36{,}65={}_1V$, y diez años después se llega a $309{,}51$. El **desgravamen** de la sección anterior tiene otro patrón: ahorro neto positivo en los años 1 a 3, negativo del 4 al 16 y positivo del 17 al 20. El corolario no se aplica a un patrón de tres tramos, y la reserva sube un poco, se hunde por debajo de cero y vuelve a cero.

*Diagrama: **Lidstone en el temporal de Emilia.** Arriba, el ahorro neto de cada año, $P-P^R_h$: positivo de 34,90 a 4,71 en los años 1 a 10 y negativo después, hasta −99,03. Abajo, la reserva como suma de esos ahorros acumulados con el 5 %: sube hasta 333,22 en el año 13 y vuelve a cero al año 20. El corolario dice por qué nunca es negativa.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-9))

## Seguros y rentas con devolución de la reserva o de las primas

Algunas pólizas prometen devolver dinero: las primas pagadas si el asegurado vive hasta el vencimiento (un temporal «con devolución de primas», *return of premium*) o la reserva si muere antes de cierta fecha. No son otra teoría; son otra $b_{k+1}$ en el mismo método.

**Temporal con devolución de primas al vencimiento.** Emilia paga $P$ al año; si vive a los 55 le devuelven las $20P$ pagadas (sin interés). La ecuación de equivalencia es $P\,\ddot a_{35:\overline{20}|}=100\,000\,A^1_{35:\overline{20}|}+20P\cdot{}_{20}E_{35}$, de donde

$$
P=\frac{100\,000\,A^1_{35:\overline{20}|}}{\ddot a_{35:\overline{20}|}-20\,{}_{20}E_{35}}=\frac{939{,}68}{13{,}023976-7{,}408286}=\mathbf{167{,}33}.\tag{10.9}
$$

Si llega viva a los 55 (98,28 %), recupera 3 346,61, pero paga 167,33 y no 72,15: más del doble, porque la póliza lleva dentro un dotal puro (*pure endowment*, el capital diferido del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html)): $20P\cdot{}_{20}E_{35}$ es lo que vale hoy recibir $20P$ al vencimiento, solo si vive. La reserva ya no vuelve a cero a mitad del camino: ${}_5V=730{,}50$, ${}_{10}V=1\,570{,}81$, ${}_{15}V=2\,479{,}29$, ${}_{19}V=3\,185{,}37$ y a los 20 años se paga la devolución de 3 346,61.

**Renta diferida con devolución de la reserva.** La renta de jubilación del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) (1 000 al mes desde los 65, 157 043,47 a los 65 de valor) con prima anual de 2 158,24 durante 30 años **no devuelve nada** si el asegurado muere antes de los 65: su prima paga la renta *y* la herencia de los que mueren se queda en el fondo de los que sobreviven. Si en cambio, al morir antes de los 65, se devuelve la **reserva** del momento (${}_{t+1}V$ al final del año de la muerte), la ecuación de Fackler se simplifica de forma notable:

$$
({}_tV+P)(1+i)=q\,{}_{t+1}V+p\,{}_{t+1}V={}_{t+1}V.
$$

La mortalidad desaparece, la reserva crece solo con el interés, ${}_tV=P\,\ddot s_{\overline{t}|}$, y la prima es $F/\ddot s_{\overline{30}|}$ con $F=157\,043{,}47$ y $\ddot s_{\overline{30}|}=69{,}7608$: **2 251,17** al año, 92,93 más que sin devolución. La reserva a los 10 años pasa de 28 600,16 a 29 730,74.

*Diagrama: **Dos formas de devolver dinero.** A la izquierda, el temporal de Emilia con devolución de primas: la prima sube de 72,15 a 167,33 y la reserva crece hasta 3 185,37 en el año 19, en vez de un máximo de 333,22. A la derecha, la renta de jubilación: con devolución de la reserva si muere antes de los 65 (prima 2 251,17) o sin ella (2 158,24), con casi la misma curva de reserva, que llega a 157 043,47 al año 30.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#10-diagrama-10))

> **En la práctica.** **Dónde vive esto.** En cada cierre una aseguradora recalcula las reservas de todas sus pólizas con la tabla, la tasa técnica y las reglas de cada producto, y las suma en el pasivo del balance; las plataformas comerciales de modelación actuarial (por ejemplo, Prophet) lo hacen con la recurrencia de Fackler y *model points* (pólizas representativas, cada una en lugar de muchas parecidas; [cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html)). La administración de las pólizas está en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

## Ejercicios

**Ejercicio 10.1** ★☆☆. Con $100\,000\,A^1_{45:\overline{10}|}=892{,}13$, $\ddot a_{45:\overline{10}|}=8{,}075094$ y $P=72{,}1498$, calcula ${}_{10}V$ del temporal de Emilia. ¿Cuánto debe apartar la aseguradora por 1 000 pólizas iguales vigentes a esa edad?

**Pista.** ${}_{10}V=100\,000\,A^1_{45:\overline{10}|}-P\,\ddot a_{45:\overline{10}|}$; para 1 000 pólizas, multiplica por 1 000.

**Solución.** $P\,\ddot a=72{,}1498\times8{,}075094=582{,}62$ y ${}_{10}V=892{,}13-582{,}62=309{,}51$ dólares. Para 1 000 pólizas, 309 511,63 dólares (con las cifras sin redondear).

**Ejercicio 10.2** ★☆☆. Con $q_{35}=0{,}00039125$ y ${}_0V=0$, calcula ${}_1V$ del temporal de Emilia con la recurrencia de Fackler.

**Pista.** $({}_0V+P)(1+i)=q\cdot100\,000+p\,{}_1V$.

**Solución.** $(0+72{,}1498)(1{,}05)=75{,}7573$; $q\cdot100\,000=39{,}125$, y $75{,}7573-39{,}125=36{,}6323$; entre $p=0{,}99960875$ da ${}_1V=36{,}65$ dólares, el valor de la tabla.

**Ejercicio 10.3** ★☆☆. En el mixto a los 65, ${}_{29}V=93\,747{,}81$ y $P=1\,490{,}29$. Verifica con Fackler que ${}_{30}V=100\,000$. ¿Cuánto vale la prima de riesgo del año 30?

**Pista.** En el último año del mixto, con ${}_{30}V=100\,000$, el capital en riesgo es cero.

**Solución.** $({}_{29}V+P)(1{,}05)=(95\,238{,}10)(1{,}05)=100\,000{,}00=q\cdot100\,000+p\cdot{}_{30}V$, que se cumple con ${}_{30}V=100\,000$ porque $q+p=1$. La prima de riesgo es $v\,q\,(100\,000-100\,000)=0$ y la de ahorro es toda la prima, 1 490,29.

**Ejercicio 10.4** ★★☆. Demuestra que en un vitalicio con prima nivelada vitalicia, ${}_tV=b\,\bigl(1-\ddot a_{x+t}/\ddot a_x\bigr)$, y calcula ${}_{10}V$ de Emilia con $\ddot a_{35}=18{,}972774$ y $\ddot a_{45}=17{,}816213$.

**Pista.** Usa $A=1-d\,\ddot a$ y $P=b\,A_x/\ddot a_x=b\,(1/\ddot a_x-d)$.

**Solución.** ${}_tV=b\bigl(1-d\,\ddot a_{x+t}\bigr)-b\bigl(1/\ddot a_x-d\bigr)\ddot a_{x+t}=b-b\,\ddot a_{x+t}/\ddot a_x$, porque los términos con $d$ se cancelan. Con Emilia: $1-17{,}816213/18{,}972774=0{,}060959$, y ${}_{10}V=6\,095{,}90$ dólares, igual que en la tabla del capítulo.

**Ejercicio 10.5** ★★☆. Demuestra que, si $P'$ no es la prima de equivalencia, la reserva prospectiva y la retrospectiva difieren en $E[{}_0L]/{}_tE_x$. Calcula la diferencia para $P'=80$ en el temporal de Emilia a $t=10$ ($100\,000\,A^1_{35:\overline{20}|}=939{,}68$, $\ddot a_{35:\overline{20}|}=13{,}023976$, ${}_{10}E_{35}=0{,}610689$).

**Pista.** Repite la demostración de [Teorema 10.3](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#mact10-pr) sin anular el primer paréntesis.

**Solución.** Tal como allí, ${}_tE_x\,{}_tV^{pros}-{}_tE_x\,{}_tV^{retro}=b\,A^1_{x:\overline{n}|}-P'\,\ddot a_{x:\overline{n}|}=E[{}_0L]$, de donde se divide entre ${}_tE_x$. Con $P'=80$: $E[{}_0L]=939{,}68-80\cdot13{,}023976=-102{,}24$ y la diferencia a $t=10$ es $-102{,}24/0{,}610689=-167{,}42$: la prospectiva da 246,12 y la retrospectiva 413,54.

**Ejercicio 10.6** ★★☆. A mitad del año 11 del temporal de Emilia, calcula la reserva por interpolación lineal ($s=\tfrac12$) con ${}_{10}V=309{,}51$, $P=72{,}15$ y ${}_{11}V=323{,}88$, y compárala con la exacta, 354,37.

**Pista.** $(1-s)({}_tV+P)+s\,{}_{t+1}V$ con $s=\tfrac12$.

**Solución.** $\tfrac12(309{,}51+72{,}15)+\tfrac12\,323{,}88=190{,}83+161{,}94=352{,}77$ dólares, 1,60 por debajo de la exacta (354,37), un 0,45 %. La diferencia es la curvatura de la reserva dentro del año.

**Ejercicio 10.7** ★★☆. Resuelve la ecuación de Thiele del temporal de Emilia ($\bar P=75{,}76$, ${}_{20}\bar V=0$) con Euler y con RK4 y paso de un año (con el laboratorio 4 o con Python) y compara ${}_{10}\bar V$ con 317,155.

**Pista.** Integra hacia atrás desde $t=20$ con $h=1$; la ecuación es ${\bar V}'=\delta\bar V+\bar P-\mu_{35+t}(100\,000-\bar V)$.

**Solución.** Con paso de un año: Euler da ${}_{10}\bar V=367{,}77$ (error 50,62) y RK4, 317,1549 (error $-0{,}0001$). Con Euler y $h=0{,}25$ el error baja a 12,24: el error de Euler es proporcional a $h$, mientras que el de RK4 lo es a $h^4$.

**Ejercicio 10.8** ★★★. Demuestra la fórmula [(10.9)](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html#eq:mact10-dev) de la prima del temporal con devolución de primas al vencimiento y calcula la reserva al final del año 10, con 20 primas de 167,33 por devolver al vencimiento. ¿Por qué es mayor que la del temporal sin devolución?

**Pista.** La equivalencia es $P\,\ddot a=b\,A^1+20P\,{}_{20}E$. La reserva a 10 años: beneficios futuros (temporal, 10 años más devolución de $20P$ a los 20) menos $P\,\ddot a_{45:\overline{10}|}$.

**Solución.** De $P\,\ddot a=b\,A^1+20P\,{}_{20}E_{35}$ se despeja $P(\ddot a-20\,{}_{20}E_{35})=b\,A^1$, y con los valores del capítulo $P=939{,}68/5{,}615698=167{,}33$. A los 10 años la reserva incluye el valor de la devolución, $20P\cdot v^{10}\,{}_{10}p_{45}$, que sube con los años: ${}_{10}V=1\,570{,}81$ contra 309,51. Es mayor porque el asegurador debe apartar además lo que devolverá: la parte del seguro de muerte es pequeña frente a la devolución.

**Ejercicio 10.9** ★★★. Demuestra que si el beneficio por muerte antes de la jubilación es la reserva del final de año, ${}_tV=P\,\ddot s_{\overline{t}|}$ (no hay mortalidad en la reserva), y calcula la prima de la renta de Emilia: $F=157\,043{,}47$ a los 65, $\ddot s_{\overline{30}|}=69{,}7608$.

**Pista.** Con el beneficio por muerte igual a ${}_{t+1}V$, la recurrencia de Fackler queda $({}_tV+P)(1+i)={}_{t+1}V$.

**Solución.** $({}_tV+P)(1+i)=q\,{}_{t+1}V+p\,{}_{t+1}V={}_{t+1}V$; iterando desde ${}_0V=0$, ${}_tV=P\bigl[(1+i)+\dots+(1+i)^t\bigr]=P\,\ddot s_{\overline{t}|}$. La condición ${}_{30}V=F$ da $P=157\,043{,}47/69{,}7608=2\,251{,}17$ dólares, contra 2 158,24 sin devolución: 92,93 más al año.

## Con la IA

### Prompt para la IA: Revisa mi reserva

```
Te paso una póliza (tipo de seguro, edad, plazo, suma asegurada, prima nivelada, tabla y tasa técnica) y mi reserva al final del año $t$. Dime, en orden: si la prima que usé es la de equivalencia; si mi reserva prospectiva y la retrospectiva coinciden; si la recurrencia de Fackler con $q_{x+t}$ y ${}_{t+1}V$ cuadra con el año siguiente; cuánto valen la prima de riesgo y la de ahorro de ese año y si alguna es negativa; y si la reserva debería ser cero, positiva o negativa al final del plazo según el tipo de póliza. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame Thiele con un ejemplo

```
Con un seguro temporal a 20 años de una persona de 35 años, explícame con una analogía y con números por qué la reserva continua cumple $dV/dt=\delta V+\bar P-\mu(b-V)$, qué significa cada término, por qué se integra hacia atrás desde el final del plazo y qué cambia en la condición final si el seguro es un mixto o un vitalicio.
```

## La idea clave

La reserva ${}_tV$ es la pérdida esperada futura del asegurador cuando el asegurado ha vivido $t$ años: el VAA de los beneficios que faltan menos el de las primas que faltan, ${}_tV=b\,A_{x+t}-P\,\ddot a_{x+t}$ en un vitalicio, igual en los demás con su plazo. Con la prima de equivalencia, el método prospectivo y el retrospectivo coinciden. La recurrencia de Fackler, $({}_tV+P)(1+i)=q\,b+p\,{}_{t+1}V$, la calcula año a año y reparte cada prima en **ahorro** (lo que sube la reserva) y **riesgo** (lo que paga el seguro del año). La reserva puede ser **negativa** cuando el ahorro del tramo final pesa más que el del tramo anterior; a mitad de año se **interpola** o se calcula exacta; en tiempo continuo satisface la **ecuación de Thiele**, $dV/dt=\delta V+\bar P-\mu(b-V)$, que se resuelve hacia atrás desde la condición final; y por **Lidstone** es el ahorro neto de cada año acumulado con interés. La temporal de Emilia llega a 309,51 a los diez años y a un máximo de 333,22 al año 13; el mixto, a 19 102,10 a los diez y a 93 747,81 a los veintinueve.

*La reserva crece con la prima de ahorro y se consume con la prima de riesgo: Thiele lo escribe como una ecuación diferencial.*

## Pruébate

### Pruébate

- **¿Qué es la reserva de una póliza?**
  Respuesta: La esperanza de la pérdida futura del asegurador, dado que el asegurado vive: el VAA de los beneficios que faltan menos el de las primas que faltan.
- **¿Por qué la reserva inicial de una póliza con prima de equivalencia es cero?**
  Respuesta: Porque la prima de equivalencia hace que el VAA de las primas sea igual al de los beneficios: la pérdida esperada es cero.
- **¿Cuándo coinciden el método prospectivo y el retrospectivo?**
  Respuesta: Cuando la prima es la de equivalencia; si no, difieren en $E[{}_0L]/{}_tE_x$.
- **¿Qué dice la recurrencia de Fackler?**
  Respuesta: $({}_tV+P)(1+i)=q\,b+p\,{}_{t+1}V$: la reserva y la prima de un año, con interés, pagan a los que mueren y lo demás se reparte entre los que sobreviven.
- **¿Qué pagan la prima de riesgo y la de ahorro?**
  Respuesta: La de riesgo paga el seguro del año, $v\,q\,(b-{}_{t+1}V)$; la de ahorro, $v\,{}_{t+1}V-{}_tV$, aumenta la reserva.
- **¿Cuándo puede ser negativa la reserva?**
  Respuesta: Cuando el tramo final, en que la prima nivelada vuelve a sobrar, pesa más que el tramo anterior, en que se quedó corta: ocurre en un desgravamen o con cobertura decreciente.
- **¿Qué dice la ecuación de Thiele y con qué condición se resuelve?**
  Respuesta: $dV/dt=\delta V+\bar P-\mu(b-V)$ con condición final: 0 en el temporal, $b$ en el mixto y en el vitalicio a la edad límite.
- **¿Qué dice el teorema de Lidstone?**
  Respuesta: Que la reserva es la suma de los ahorros netos de cada año, $P-P^R_h$, acumulados con el interés.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué diferencia hay entre la reserva matemática, la reserva técnica y la provisión técnica en el balance de una aseguradora, y quién fija su mínimo?
   Pista: busca «reservas técnicas seguros de vida superintendencia de seguros» y «technical provisions life insurance».
2. ¿Qué son los métodos adaptativos de Runge-Kutta (RK45, *Dormand-Prince*) y cuándo conviene el paso variable?
   Pista: busca «adaptive step size Runge-Kutta Dormand-Prince» y mira cómo eligen $h$ según el error estimado.
3. ¿Qué garantiza que la ecuación de Thiele con una condición final tiene una única solución?
   Pista: busca «Picard-Lindelöf theorem» y «existence and uniqueness linear ordinary differential equation».
4. ¿Qué otras formulaciones del teorema de Lidstone hay en la bibliografía actuarial y qué relaciona cada una?
   Pista: busca «Lidstone theorem actuarial reserves» y compara con el teorema de este capítulo.
5. ¿Qué es una póliza de vida universal y cómo se calcula el «costo del seguro» que se descuenta de su cuenta de ahorro?
   Pista: busca «universal life insurance cost of insurance net amount at risk».
6. ¿Cómo se construye la reserva de una cartera de millones de pólizas sin calcular una por una?
   Pista: busca «model points actuarial valuation» y revisa el cap. 21 de este curso.

## Para saber más

### Para saber más

- [Actuarial reserves](https://en.wikipedia.org/wiki/Actuarial_reserves) · reservas actuariales: definición y métodos, en inglés
- [Net premium valuation](https://en.wikipedia.org/wiki/Net_premium_valuation) · el método de la prima neta, en inglés
- [Return of premium life insurance](https://en.wikipedia.org/wiki/Return_of_premium_life_insurance) · el seguro con devolución de primas, en inglés
- [Thorvald N. Thiele](https://en.wikipedia.org/wiki/Thorvald_N._Thiele) · el actuario danés de la ecuación diferencial de la reserva, en inglés
- [Runge-Kutta methods](https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods) · los métodos numéricos de la sección de Thiele, en inglés
- [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) · la función de SciPy de la práctica, en inglés
- [lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete de R para valuación actuarial, en CRAN (Comprehensive R Archive Network)
