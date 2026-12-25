---
titulo: "Primas comerciales, valores garantizados y reservas modificadas"
curso: "Matemática actuarial"
posicion: "Capítulo 11 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Primas comerciales, valores garantizados y reservas modificadas

*La prima neta de la temporal de Emilia, 72,15 dólares al año, paga exactamente los beneficios y nada más: ni la comisión de quien le vendió la póliza, ni la emisión, ni el sueldo de quien la administra. Por eso Seguros Ejemplo le cobra una **prima comercial** de **135,09 dólares**: el recargo de 62,94 es el 46,6 % del total. En el mixto a los 65 el mismo cálculo da 1 670,16 frente a 1 490,29 de prima neta, un recargo de apenas el 10,8 %. El capítulo arma la prima comercial con la misma idea de equivalencia del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html), ahora con un flujo que incluye gastos; calcula lo que se le devuelve a Emilia si cancela a los diez años (un rescate de 18 305,18 dólares, o un seguro saldado de 47 688,23, o la suma completa por 20 años más un dotal de 44 212,84); explica por qué la reserva de la temporal, cuya reserva neta es positiva, puede estimarse **negativa** los primeros cinco años cuando se reconoce el gasto inicial (método de Zillmer) y cómo la regla de los comisionados limita ese reconocimiento; resume lo que suele regular una ley de seguros y termina con la prueba de que la prima alcanza.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos [7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) a [10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html) trabajaron con la **prima neta** (*net premium*): la que paga los beneficios y nada más. Pero nadie vende, emite, cobra ni administra una póliza gratis. Este capítulo agrega los gastos: primero se cobran (prima comercial), después se explica qué se le devuelve al asegurado que abandona la póliza (valores garantizados) y por último se corrige la reserva para reconocer que los gastos se pagan por adelantado (reservas modificadas). Todo sale de la **SULT** (*Standard Ultimate Life Table*, la tabla de los seguros) del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) con $i=5\,\%$ y de las rentas del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html).

> **Imagínalo así.** Un pan que cuesta, en harina, lo que cuesta la prima neta. El precio debe cubrir también al panadero (administración), al repartidor (comisión) y la apertura del local, que se paga el primer día y se recupera poco a poco con las ventas. Si un cliente abandona el contrato a los tres meses, devolverle todo lo que pagó sería injusto con la panadería, que ya pagó el local; devolverle nada, injusto con él. Los valores garantizados son la regla del medio.

**Observación 11.1** (El caso de Emilia). **Emilia Tobar** (la de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/13-titulos-de-capitalizacion.html)) cumple 35 años el 1 de marzo de 2028 y entra a **Seguros Ejemplo**. Contrata una **temporal a 20 años** de 100 000 dólares (prima neta de 72,15) y, para comparar, un **mixto a los 65** (prima neta de 1 490,29). Los **gastos del curso**, fijos para todos los capítulos, son: comisión inicial del 50 % de la primera prima comercial $G$, comisión de renovación del 5 % de $G$ desde el año 2, gasto de emisión de 150 dólares al inicio y gasto de administración de 40 dólares al inicio de cada año. Todo en dólares, con la SULT al 5 %.

## Gastos de adquisición, de administración y de cobranza

Los gastos de una póliza de vida se agrupan por la etapa en que ocurren:

- **Gastos de adquisición** (*acquisition expenses*): lo que cuesta *conseguir* la póliza. La **comisión inicial** del agente (en vida suele ser la mayor), el examen médico, la suscripción y el **gasto de emisión** (*issue expense*). Se pagan **una vez, al principio**.
- **Gastos de administración** (*maintenance expenses*): lo que cuesta *mantenerla*: facturar, atender al cliente, sostener el sistema, calcular reservas. Son un monto por póliza cada año (el curso lo fija en 40 dólares al inicio de cada año).
- **Gastos de cobranza** (*collection expenses*): lo que cuesta *cobrar* cada prima, normalmente un porcentaje de lo cobrado: el banco o el cobrador, la comisión de renovación del agente. En el curso es la comisión de renovación del 5 % de $G$ desde el año 2.

Unos son dólares fijos por póliza y otros un porcentaje de la prima; como un gasto proporcional a $G$ crece con ella, $G$ aparece a los dos lados de la ecuación de equivalencia.

*Diagrama: **Los gastos del mixto a los 65, año por año.** Hacia arriba, la prima comercial de 1 670,16 dólares al inicio de cada uno de los 30 años. Hacia abajo, al emitir, 835,08 de comisión inicial y 150 de emisión (el gasto de adquisición, 985,08); desde el año 1, 40 de administración y, desde el año 2, 83,51 de renovación. El valor actual de todos ellos al emitir es de 2 877,01 dólares (985,08 + 1 252,15 + 639,78).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-1))

La adquisición es un golpe en el instante cero; la administración y la cobranza, un goteo. En planes cortos pesa el golpe; en planes largos, el goteo (laboratorio 1).

> **En la práctica.** **Dónde vive esto.** Los gastos salen de **estudios de gastos** (*expense studies*) que reparten el costo de la compañía entre adquisición y mantenimiento y entre productos. Las comisiones viven en los **sistemas de comisiones** del canal de ventas. Las plataformas comerciales de modelación actuarial (por ejemplo, Prophet) guardan los gastos como parámetros de cada producto y los proyectan póliza por póliza ([cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html)); el cobro y la administración están en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

## Prima comercial y recargo comercial

La **prima comercial** (*gross premium*, también *office premium*) es la que de verdad paga el asegurado. Se calcula igual que la neta: el **principio de equivalencia** del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html), valor actual de lo que entra igual al valor actual de lo que sale, solo que ahora lo que sale incluye los gastos.

**Definición 11.2** (prima comercial). La **prima comercial** $G$ de un seguro de suma asegurada $b$ sobre $(x)$, pagadera al inicio de cada año durante $n$ años, es la que cumple

$$
G\,\ddot a_{x:\overline{n}|}=b\,A+\underbrace{c_0\,G+e}_{\text{adquisición}}+\underbrace{c_r\,G\,(\ddot a_{x:\overline{n}|}-1)}_{\text{renovación o cobranza}}+\underbrace{m\,\ddot a_{x:\overline{n}|}}_{\text{administración}},\tag{11.1}
$$

donde $A$ es el valor de los beneficios por unidad de suma ($A^1_{x:\overline{n}|}$ para la temporal, $A_{x:\overline{n}|}$ para el mixto), $c_0$ la comisión inicial como fracción de $G$, $e$ el gasto de emisión, $c_r$ la comisión de renovación y $m$ el gasto anual de administración. En el curso: $c_0=0{,}5$, $e=150$, $c_r=0{,}05$ y $m=40$.

El lado derecho es un balance: lo que la aseguradora promete pagar (descontado y con probabilidad) más lo que promete gastar. La ecuación es lineal en $G$ y se despeja sin iterar.

**Teorema 11.3** (fórmula cerrada de la prima comercial)

$$
G=\frac{b\,A+e+m\,\ddot a_{x:\overline{n}|}}{\ddot a_{x:\overline{n}|}-c_0-c_r\,(\ddot a_{x:\overline{n}|}-1)}.\tag{11.2}
$$

Si todos los gastos son cero, $G=b\,A/\ddot a_{x:\overline{n}|}=P$, la prima neta.

**Demostración · [Teorema 11.3](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-g).** En [(11.1)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-equiv) se pasan al lado izquierdo los términos que llevan $G$: $G\,\ddot a-c_0G-c_rG(\ddot a-1)=bA+e+m\ddot a$. Se saca $G$ como factor común: $G\,[\ddot a-c_0-c_r(\ddot a-1)]=bA+e+m\ddot a$, y se divide. El denominador vale $(1-c_0)+(1-c_r)(\ddot a-1)$, que es positivo porque $c_0$ y $c_r$ son menores que uno y $\ddot a\ge1$. Con gastos nulos queda $G\ddot a=bA$, la prima neta del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html). $\blacksquare$

∎

Para Emilia, con $b=100\,000$:

- **Temporal a 20 años.** $A^1_{35:\overline{20}|}=0{,}009397$ y $\ddot a_{35:\overline{20}|}=13{,}023976$. El numerador es $939{,}68+150+40\cdot13{,}023976=1\,610{,}64$ y el denominador, $13{,}023976-0{,}5-0{,}05\cdot12{,}023976=11{,}922777$. Entonces **$G=135{,}09$** dólares, frente a una prima neta de 72,15.
- **Mixto a los 65 (30 años).** $A_{35:\overline{30}|}=0{,}238362$ y $\ddot a_{35:\overline{30}|}=15{,}994388$. Numerador $23\,836{,}25+150+639{,}78=24\,626{,}02$, denominador $14{,}744668$: **$G=1\,670{,}16$** dólares, frente a 1 490,29 de neta.

**Definición 11.4** (recargo comercial). El **recargo comercial** (*loading*) es la diferencia $G-P$ entre la prima comercial y la neta. Como proporción, $(G-P)/G$.

El recargo se puede repartir por tipo de gasto. Dividiendo [(11.1)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-equiv) entre $\ddot a$:

**Proposición 11.5** (reparto del recargo)

$$
G-P=\underbrace{\frac{c_0G+e}{\ddot a}}_{\text{adquisición}}+\underbrace{\frac{c_rG(\ddot a-1)}{\ddot a}}_{\text{renovación}}+\underbrace{m}_{\text{administración}}.\tag{11.3}
$$

**Demostración · [Proposición 11.5](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-reparto).** Se divide [(11.1)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-equiv) entre $\ddot a$: $G=bA/\ddot a+(c_0G+e)/\ddot a+c_rG(\ddot a-1)/\ddot a+m$. Como $bA/\ddot a=P$, se pasa $P$ al lado izquierdo. $\blacksquare$

∎

Cada gasto queda así **anualizado con la renta** $\ddot a$: la adquisición, que se paga de una vez, se reparte en las primas de todos los años (pagarla en cuotas), y la administración ya es anual. Con Emilia:

|  | temporal a 20 años | mixto a los 65 |
|---|---|---|
| prima neta $P$ | 72,15 | 1 490,29 |
| adquisición (anualizada) | 16,70 | 61,59 |
| renovación (anualizada) | 6,24 | 78,29 |
| administración | 40,00 | 40,00 |
| **prima comercial $G$** | **135,09** | **1 670,16** |
| recargo $G-P$ | 62,94 (46,6 % de $G$) | 179,88 (10,8 % de $G$) |

*Diagrama: **La prima comercial como capas.** Dos columnas al 100 % de $G$. En la temporal de Emilia la prima neta es solo el 53,4 % y el recargo el 46,6 %, con 40,00 de administración (29,6 % de $G$). En el mixto la neta es el 89,2 % y las tres capas de gasto suman el 10,8 %.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-2))

En la temporal el recargo pesa casi tanto como la neta porque **la neta es muy pequeña** (72,15) y los gastos fijos no dependen del riesgo. Y con el plazo cambia el reparto: en un mixto a 10 años la adquisición es el 56,9 % del recargo y la administración el 4,2 %; a 30 años, 34,2 % y 22,2 % (laboratorio 1).

*Diagrama: **La balanza de la equivalencia.** Para cada plan, el valor actual de las primas comerciales ($G\,\ddot a$, 1 759,40 en la temporal; 26 713,26 en el mixto) iguala al de los beneficios (939,68; 23 836,25) más los tres gastos (adquisición 217,54 y 985,08; renovación 81,22 y 1 252,15; administración 520,96 y 639,78).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-3))

*Diagrama: **Del plan a la prima comercial, paso a paso.** Beneficios (A), renta de primas, gastos, ecuación de equivalencia, despeje de $G$ y recargo, con la temporal de Emilia como ejemplo: $G=135{,}09$ y recargo 62,94. Debajo, la comprobación $G\,\ddot a=1\,759{,}40$ como suma de beneficios y de los tres gastos.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-4))

*Diagrama: **El recargo según el plazo.** A la izquierda, el recargo anualizado del mixto en dólares y por partes, para plazos de 5 a 40 años: la adquisición domina cuando el plazo es corto y la administración fija pesa más cuando es largo. A la derecha, el recargo como porcentaje de $G$ para la temporal (cae de más del 60 % a menos del 40 %) y el mixto (entre 10 % y 15 %).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-5))

> **Laboratorio interactivo: Recargos: mueve los gastos de adquisición, de administración y de cobranza y mira la prima comercial armarse sobre la neta**
>
> Con el selector de producto (temporal, mixto o vitalicio) y los deslizadores de la comisión inicial (0 a 100 % de $G$), el gasto de emisión (0 a 500), la administración (0 a 150 al año), la comisión de renovación o cobranza (0 a 15 %) y el plazo (5 a 40 años), el laboratorio resuelve la ecuación de equivalencia con la SULT al 5 % y arma, en una cascada, la prima neta, las tres capas del recargo y la prima comercial. A la derecha, el recargo como porcentaje de $G$ según el plazo, para la temporal, el mixto y el vitalicio. El botón «El caso de Emilia» pone la temporal a 20 años; el otro, su mixto a los 65. ¿Qué gasto pesa más en la temporal de Emilia? ¿Y en el mixto? ¿Cuánto sube $G$ si la comisión inicial pasa de 50 % a 60 %? ¿A qué plazo del mixto el recargo es menor, como porcentaje de $G$?
>
> Edad 35, suma asegurada 100 000, SULT al 5 %. G sale de la ecuación de equivalencia con gastos: G·ä = 100 000·A + comisión inicial·G + emisión + renovación·G·(ä − 1) + administración·ä. Cada parte del recargo se anualiza con la renta ä del plan, de modo que P + adquisición + renovación + administración = G. La cobranza del curso es la comisión de renovación.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-lab-1

El efecto de la comisión inicial es modesto: en el mixto, pasar de 40 % a 60 % mueve $G$ de 1 658,91 a 1 681,57 (1,4 %), porque se reparte en 30 primas. La tarifa publicada no es la que sale de la fórmula, sino una con **márgenes de seguridad** de tasa y mortalidad; por qué cobrar más que el costo (beneficio y capital) es un tema de [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html), y construir una tarifa con datos propios, de [Ciencia de datos actuariales](https://aaramirez.github.io/actuaria/temario.html).

## Valores de rescate, seguro saldado y seguro prorrogado

Como la prima nivelada cobra más que el riesgo de los primeros años para cobrar menos que el de los últimos, la aseguradora **le debe algo al asegurado**: la reserva del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html). Si el asegurado deja de pagar (**caducidad**, *lapse*) o cancela (**rescate**, *surrender*), esa deuda no desaparece: las leyes de seguros suelen exigir que se le devuelva algo, de una de tres maneras llamadas **valores garantizados** o **no caducables** (*nonforfeiture benefits*).

**Definición 11.6** (valor de rescate). El **valor de rescate** (*cash surrender value*) $CSV_t$ al final del año $t$ es el pago en efectivo que recibe el asegurado que cancela entonces. En el curso es la reserva de Zillmer (la sección siguiente la define), no negativa y menos un **cargo de rescate** (*surrender charge*) $r$ si lo hay:

$$
CSV_t=\max\bigl(0,\;{}_tV^{Z}\bigr)\,(1-r).\tag{11.4}
$$

El rescate es *menor* que la reserva neta, sobre todo al principio: el gasto de adquisición ya está pagado y aún no se ha recuperado con las primas. Con el mixto a los 65 de Emilia, al final del año 1 la reserva neta es 1 526,28 y el rescate 556,23 (el 36 %); al año 10, 18 305,18 frente a 19 102,10 (95,8 %); al año 20, 49 368,71 frente a 49 862,61 (99,0 %).

Si no quiere el dinero, el asegurado usa el rescate como **prima única** de otro seguro, sin más primas. Hay dos formas clásicas:

**Definición 11.7** (seguro saldado). El **seguro saldado** (*reduced paid-up insurance*) es un seguro del *mismo tipo y plazo* que el original, pero con **suma menor** $b_t$ y sin más primas. Su suma sale de gastar el valor de rescate como prima única:

$$
b_t\,A_{x+t:\overline{n-t}|}=CSV_t.\tag{11.5}
$$

**Definición 11.8** (seguro prorrogado). El **seguro prorrogado** (*extended term insurance*) conserva la **suma completa** $b$ pero acorta el plazo: es una temporal por $m$ años, con $m\le n-t$ el mayor entero que cumple $b\,A^1_{x+t:\overline{m}|}\le CSV_t$. Si el rescate no se gasta todo en la temporal (siempre sobra un poco, porque $m$ es entero), el sobrante compra un **dotal puro** a $m$ años de monto $F_t=\bigl(CSV_t-b\,A^1_{x+t:\overline{m}|}\bigr)/{}_mE_{x+t}$. Si el rescate alcanza para cubrir todo el plazo $n-t$ de un mixto, $m=n-t$.

**Teorema 11.9** (las tres opciones valen lo mismo). Por el principio de equivalencia, el valor actual de los beneficios de un seguro saldado o prorrogado, sin primas futuras, es igual a $CSV_t$.

**Demostración · [Teorema 11.9](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-equivalencia).** En [(11.5)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-saldado) el valor actual del seguro saldado es $b_t\,A_{x+t:\overline{n-t}|}=CSV_t$ por definición de $b_t$. El valor del prorrogado es $b\,A^1_{x+t:\overline{m}|}+F_t\,{}_mE_{x+t}=b\,A^1_{x+t:\overline{m}|}+CSV_t-b\,A^1_{x+t:\overline{m}|}=CSV_t$. Ninguno cobra primas futuras, de modo que su reserva inmediata es ese mismo valor. $\blacksquare$

∎

Con Emilia (mixto a los 65), si cancela al final del año 10 (45 años de edad, $CSV_{10}=18\,305{,}18$):

- **Rescate**: 18 305,18 dólares en efectivo.
- **Saldado**: un mixto a los 65 por $18\,305{,}18/0{,}383851=47\,688{,}23$ dólares (el 47,7 % de la suma original), pagadero al morir o al llegar a los 65.
- **Prorrogado**: los 100 000 por 20 años (hasta los 65, todo el plazo), más un dotal puro de **44 212,84** dólares si llega viva a los 65: la temporal completa cuesta menos que el rescate, y el sobrante compra el dotal.

*Diagrama: **Qué pasa si el asegurado deja de pagar al final del año 10.** Se calcula el valor de rescate (la reserva de Zillmer) y el asegurado elige: cobrar 18 305,18; un mixto saldado de 47 688,23; o la suma completa de 100 000 por 20 años más un dotal de 44 212,84. Las tres opciones valen lo mismo hoy.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-6))

El prorrogado se ve distinto según el año de cancelación (tabla con $CSV_t$ de Zillmer, sin cargo):

| año $t$ | reserva neta | rescate | saldado | prorrogado: $m$ y dotal |
|---|---|---|---|---|
| 1 | 1 526,28 | 556,23 | 2 225,03 | 12 años y 61,50 |
| 2 | 3 127,43 | 2 173,16 | 8 288,74 | 28 años y 859,81 |
| 5 | 8 417,02 | 7 514,85 | 24 844,98 | 25 años y 19 148,00 |
| 10 | 19 102,10 | 18 305,18 | 47 688,23 | 20 años y 44 212,84 |
| 20 | 49 862,61 | 49 368,71 | 79 867,22 | 10 años y 79 028,68 |
| 29 | 93 747,81 | 93 686,22 | 98 370,53 | 1 año y 98 361,87 |

En el año 1 la temporal prorrogada *no alcanza* para todo el plazo (12 años de 29); desde el año 2 sí, y el sobrante compra el dotal.

*Diagrama: **Rescate, saldado y prorrogado año por año.** A la izquierda, la reserva neta y el valor de rescate del mixto a los 65 de Emilia: el rescate arranca en cero, vale 556,23 al año 1, 18 305,18 al año 10 y 49 368,71 al año 20, y se junta con la neta en 100 000. A la derecha, la suma saldada como porcentaje de la suma original y el dotal del prorrogado.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-7))

> **Laboratorio interactivo: Cancela una póliza en el año que elijas y compara rescate, saldado y prorrogado**
>
> Con el deslizador del año de cancelación (1 a 29) y el del cargo de rescate (0 a 10 % de la reserva), el laboratorio calcula con la SULT al 5 % y los gastos del curso el valor de rescate del mixto a los 65 de Emilia y los dos seguros que se compran con él. A la izquierda, la reserva neta y el rescate año por año con una marca en el año elegido; a la derecha, lo que paga cada opción según la edad al morir: la póliza original, el saldado y el prorrogado. Los botones fijan los años 1, 10 y 25. ¿Qué porcentaje de la reserva neta se recupera en el año 1? ¿Y en el 10? ¿Desde qué año el prorrogado cubre todo el plazo? ¿Cuánto del rescate se pierde con un cargo del 5 % en el año 10?
>
> Mixto a los 65 de Emilia (35 años, 100 000, i = 5 %, prima comercial 1 670,16). El valor de rescate es la reserva de Zillmer (menos el cargo que pongas): lo que todavía no se ha amortizado del gasto inicial no se devuelve. El saldado compra con ese valor un mixto de suma menor, sin más primas. El prorrogado compra la suma completa como temporal durante m años (el mayor número entero que alcanza) y con lo que sobra, un dotal puro a esos m años.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-lab-2

Un cargo de rescate del 5 % reduce el rescate del año 10 de 18 305,18 a 17 389,93 y el saldado de 47 688,23 a 45 303,82. No es un castigo: quien rescata suele ser quien está más sano (**selección adversa**, *anti-selection*), porque los que se sienten enfermos conservan la póliza y la cartera que queda es peor que la tabla; el cargo compensa esa pérdida. Y las pólizas suelen traer una **cláusula de no caducidad** (*nonforfeiture provision*) que convierte la póliza en saldada o prorrogada si el asegurado deja de pagar y no responde.

## Reservas modificadas: el método de Zillmer y el de los comisionados

La reserva neta de la temporal de Emilia al final del primer año es 36,65 dólares. Pero la aseguradora ya gastó 217,54 (67,54 de comisión y 150 de emisión) y cobró 135,09 de prima comercial, de los cuales 72,15 son prima neta. La reserva neta ignora el gasto inicial: supone que el recargo de cada año cubre los gastos de ese año, y no es así, porque el gasto inicial se paga hoy y se recupera en 20 años. Lo justo es reconocer un **activo diferido**: el gasto inicial que las primas futuras repondrán.

El método más antiguo para hacerlo es el de **Zillmer** (*Zillmerisation*), que lleva el nombre de un actuario alemán del siglo XIX: calcular la reserva *como si la prima neta fuera mayor*, justo en lo que paga el gasto inicial.

**Definición 11.10** (reserva de Zillmer). Sea $\alpha$ el **gasto de adquisición a reconocer** (la **tasa de Zillmer**) y $P^Z=P+\alpha/\ddot a_{x:\overline{n}|}$ la **prima de Zillmer**. La **reserva de Zillmer** (*Zillmerised reserve*) es la reserva prospectiva con esa prima:

$$
{}_tV^{Z}=b\,A_{x+t:\overline{n-t}|}-P^Z\,\ddot a_{x+t:\overline{n-t}|}.\tag{11.6}
$$

**Teorema 11.11** (la reserva de Zillmer es la neta menos el gasto sin amortizar)

$$
{}_tV^{Z}={}_tV-\alpha\,\frac{\ddot a_{x+t:\overline{n-t}|}}{\ddot a_{x:\overline{n}|}}.\tag{11.7}
$$

En particular ${}_0V^Z=-\alpha$ y ${}_nV^Z={}_nV$.

**Demostración · [Teorema 11.11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-zil-formula).** Se sustituye $P^Z=P+\alpha/\ddot a_{x:\overline{n}|}$ en [(11.6)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-zillmer): ${}_tV^Z=\bigl[b\,A_{x+t:\overline{n-t}|}-P\,\ddot a_{x+t:\overline{n-t}|}\bigr]-\alpha\,\ddot a_{x+t:\overline{n-t}|}/\ddot a_{x:\overline{n}|}$, y el corchete es la reserva neta ${}_tV$. En $t=0$ la reserva neta es cero y la razón de rentas es 1, de modo que ${}_0V^Z=-\alpha$. En $t=n$ no quedan primas y ${}_nV^Z={}_nV$. $\blacksquare$

∎

La razón de rentas es la fracción de las primas que *aún falta cobrar*; $\alpha$ por ella es **el gasto inicial aún sin recuperar**. En la temporal de Emilia, con $\alpha=0{,}5\cdot135{,}09+150=217{,}54$:

| año $t$ | reserva neta | reserva de Zillmer |
|---|---|---|
| 0 | 0,00 | −217,54 |
| 1 | 36,65 | −174,32 |
| 2 | 73,02 | −131,04 |
| 3 | 108,84 | −87,97 |
| 5 | 177,49 | −3,72 |
| 6 | 209,51 | 36,69 |
| 10 | 309,51 | 174,63 |
| 20 | 0,00 | 0,00 |

**La reserva de Zillmer es negativa del año 0 al 5**: se lee como «el asegurado todavía nos debe parte de lo que costó emitirle la póliza». En el mixto, que cobra mucha más prima, el gasto se recupera rápido: con $\alpha=985{,}08$ la reserva de Zillmer es 556,23 al año 1 (la neta, 1 526,28) y no vuelve a ser negativa.

*Diagrama: **La reserva que empieza negativa.** La temporal a 20 años de Emilia. A la izquierda, la reserva neta (con máximo de 309,51 al año 10) y la de Zillmer, que empieza en −217,54, cruza el cero entre los años 5 y 6 y se junta con la neta a los 20. A la derecha, la parte del gasto de adquisición que todavía no se ha recuperado, año por año.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-8))

> **Laboratorio interactivo: Mueve los gastos iniciales y mira la reserva zillmerizada volverse negativa en los primeros años**
>
> Con el selector de producto (temporal, mixto o vitalicio) y los deslizadores de la comisión inicial (0 a 100 % de $G$), el gasto de emisión (0 a 500) y el plazo (5 a 40 años), el laboratorio recalcula $G$ por equivalencia con esos gastos, toma $\alpha$ como el gasto de adquisición real y dibuja la reserva neta, la de Zillmer y la parte del gasto todavía sin recuperar. La casilla activa el piso en cero (la reserva a constituir no puede ser negativa). Los botones fijan la temporal a 20 años y el mixto a los 65 de Emilia. ¿Cuántos años es negativa la reserva de Zillmer de la temporal con comisión del 50 %? ¿Y con 100 %? ¿Qué pasa en el mixto? Con emisión de 0, ¿hasta qué comisión la reserva del año 1 de la temporal sigue siendo positiva?
>
> Tabla SULT, i = 5 %, edad 35, suma asegurada 100 000. G se recalcula con los gastos que pongas (por equivalencia) y la tasa de Zillmer es el gasto de adquisición real, α = comisión inicial × G + emisión. La reserva de Zillmer es la neta menos la parte del gasto de adquisición que todavía no se ha recuperado con las primas: α · ä(x+t) / ä(x).
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-lab-3

Como $\alpha$ es el gasto *real*, una comisión muy alta alarga la reserva negativa. Por eso muchas normas **limitan el $\alpha$** que se reconoce y exigen que la reserva a constituir no sea negativa (*zero floor*).

La **reserva de prima comercial** (*gross premium reserve*) ${}_tV^g$ es el valor actual de los beneficios y gastos futuros menos el de las primas comerciales futuras. Para $t\ge1$ todos los gastos futuros son de renovación y administración:

**Proposición 11.12** (la reserva de prima comercial es una reserva de Zillmer). Para $t\ge1$,

$$
{}_tV^g={}_tV-\bigl(\alpha-c_rG\bigr)\frac{\ddot a_{x+t:\overline{n-t}|}}{\ddot a_{x:\overline{n}|}},
$$

con $\alpha=c_0G+e$: la reserva de Zillmer con $\alpha-c_rG$ en lugar de $\alpha$.

**Demostración · [Proposición 11.12](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-comercial-zillmer).** Cada año futuro cuesta $m+c_rG$ al inicio y trae $G$, de modo que ${}_tV^g=b\,A_{x+t:\overline{n-t}|}-\bigl[G(1-c_r)-m\bigr]\ddot a_{x+t:\overline{n-t}|}$. De [(11.1)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-equiv): $G\ddot a(1-c_r)-m\ddot a=bA+(c_0-c_r)G+e$, de modo que $G(1-c_r)-m=P+(\alpha-c_rG)/\ddot a$. Se sustituye y queda [(11.7)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-zil) con $\alpha-c_rG$. $\blacksquare$

∎

Para la temporal de Emilia, $\alpha-c_rG=217{,}54-6{,}75=210{,}79$ y la reserva de prima comercial al año 5 es 1,90 (la de Zillmer, −3,72). Zillmer es, entonces, la reserva de prima comercial cuando $\alpha$ es el gasto inicial *neto de lo que ya cobra la renovación*.

El **método de los comisionados** (*Commissioners Reserve Valuation Method*, CRVM) nació en Estados Unidos, en la NAIC (*National Association of Insurance Commissioners*, la asociación de supervisores de seguros de los estados), para decir *cuánto* gasto inicial se puede reconocer. Esta es la versión del curso, simplificada (las normas vigentes la afinan):

**Definición 11.13** (reserva de los comisionados (versión del curso)). Sea $P_{20}=b\,A_x/\ddot a_{x:\overline{20}|}$ la prima neta de un **vitalicio a 20 pagos** a la misma edad. Se busca una prima modificada $\alpha_c$ para el primer año y $\beta_c$ para los demás con $\alpha_c+\beta_c(\ddot a-1)=b\,A$ (equivalencia):

- **Prima preliminar a un año** (*full preliminary term*, FPT), si $P\le P_{20}$: $\alpha_c=b\,v\,q_x$ (el costo del seguro del primer año) y $\beta_c=b\,A_{x+1:\overline{n-1}|}/\ddot a_{x+1:\overline{n-1}|}$, la prima neta del plan que *empieza un año después*.
- **Si $P>P_{20}$**: el margen permitido es $\beta_c-\alpha_c=P_{20}-b\,v\,q_x$, y entonces $\beta_c=(b\,A+P_{20}-b\,v\,q_x)/\ddot a$.

La **reserva de los comisionados** es ${}_tV^{C}=b\,A_{x+t:\overline{n-t}|}-\beta_c\,\ddot a_{x+t:\overline{n-t}|}$.

El FPT trata el primer año como un seguro de un año, con lo justo para pagar su riesgo, y la póliza *de verdad* empieza en el año 2 con la edad $x+1$. En los planes de prima alta (los de ahorro, como el mixto) se limita el margen para no reconocer un gasto excesivo.

**Proposición 11.14** (reserva de los comisionados y reserva neta). ${}_tV^C={}_tV-(\beta_c-P)\,\ddot a_{x+t:\overline{n-t}|}$, y en el FPT ${}_1V^C=0$.

**Demostración · [Proposición 11.14](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-crvm-formula).** Se restan las dos reservas prospectivas. En el FPT, ${}_1V^C=b\,A_{x+1:\overline{n-1}|}-\beta_c\,\ddot a_{x+1:\overline{n-1}|}=0$ por la definición de $\beta_c$. $\blacksquare$

∎

Con Emilia:

- **Temporal a 20 años.** $P=72{,}15\le P_{20}=741{,}21$: FPT. $\alpha_c=37{,}26$ y $\beta_c=75{,}05$; la reserva del año 1 es **0,00**, la del 2, 37,57 y la del 5, 146,01. El margen permitido (37,79) es mucho menor que el $\alpha$ de Zillmer (217,54): para la temporal, los comisionados reconocen *menos* gasto inicial.
- **Mixto a los 65.** $P=1\,490{,}29>741{,}21$: margen $741{,}21-37{,}26=703{,}95$, $\beta_c=1\,534{,}30$, $\alpha_c=830{,}36$. Reserva al año 1: **833,07** (Zillmer 556,23; neta 1 526,28); al año 10, 18 532,62 (Zillmer 18 305,18; neta 19 102,10).

*Diagrama: **Zillmer frente a comisionados en el mixto a los 65.** A la izquierda, la diferencia entre la reserva neta y cada reserva modificada durante los primeros 15 años: la de Zillmer (margen 985,08) queda más abajo que la de los comisionados (margen 703,95) y las dos se acercan a la neta. A la derecha, las cifras de los años 0, 1, 2, 5, 10 y 20.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-9))

> **Laboratorio interactivo: Zillmer frente a comisionados: compara las dos reservas modificadas año a año sobre la misma póliza**
>
> Con el selector de producto (temporal, mixto o vitalicio), el deslizador de la comisión inicial (que fija el $\alpha$ de Zillmer) y el plazo, el laboratorio calcula sobre la misma póliza la reserva neta, la de Zillmer y la de los comisionados con la regla del curso, y las muestra año a año con sus diferencias con la neta. La lectura dice qué regla se aplicó, el margen permitido $\beta-\alpha$ y cuál reserva es la más prudente. ¿Cuál reconoce más gasto inicial en la temporal de Emilia? ¿Y en el mixto? ¿Con qué comisión inicial coinciden las dos en el mixto? ¿Y en el vitalicio, qué regla se usa y por qué?
>
> Comisionados (versión simplificada del curso): si la prima neta no supera la del vitalicio a 20 pagos, el primer año solo se cobra el costo del seguro de ese año y la reserva del año 1 es cero (prima preliminar de un año, FPT); si la supera, el α permitido es la prima del vitalicio a 20 pagos menos el costo del primer año. Zillmer usa el gasto de adquisición real. Las dos reservas son más bajas que la neta y se juntan con ella al final del plazo.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-lab-4

Las dos reservas modificadas son *deliberadamente menores* que la neta. Una reserva menor es un pasivo menor, de modo que **el patrimonio de la aseguradora parece mayor**: por eso la norma limita cuánto se puede modificar. La consecuencia sobre los valores garantizados es directa: si el rescate saliera de la reserva neta, se le devolvería al asegurado un gasto inicial que la aseguradora todavía no ha recuperado. Que el rescate se calcule con la reserva modificada y no con la neta es una decisión de política, y las normas suelen fijar un mínimo.

## Lo que suele regular la ley de seguros: comisiones, rescates y reservas

Todo lo anterior es matemática. Las **reglas** que la hacen obligatoria vienen de la ley y del supervisor de seguros de cada país, y varían mucho; lo que sigue es el mapa general, sin referirse a ningún país en particular. Para un caso concreto manda la norma local vigente.

- **Comisiones.** Muchas legislaciones ponen *topes* a las comisiones de vida, exigen que se divulguen al asegurado o que se devuelvan si la póliza cae pronto (*clawback*).
- **Valores mínimos de rescate.** Pasados los primeros años, una póliza de ahorro de largo plazo suele tener que ofrecer valores garantizados mínimos. El ejemplo público más conocido es el *Standard Nonforfeiture Law for Life Insurance* de la NAIC, un modelo de ley que varios estados de EE. UU. adoptaron: exige rescate y seguro saldado o prorrogado calculados con una tabla y una tasa máximas y un gasto limitado (la «prima ajustada»).
- **Reservas mínimas.** Las normas de valuación fijan la tabla de mortalidad y la tasa máxima con que se calcula la reserva y qué método se acepta (neto, Zillmer, comisionados). La otra pieza pública es la *Standard Valuation Law* de la NAIC, donde nacen los comisionados. Una tasa máxima baja y una tabla prudente obligan a guardar más.
- **Información y plazos.** La póliza suele traer su tabla de valores garantizados, un **período de gracia** tras un impago, un plazo de **reflexión** (*free look*) para devolverla sin costo y un plazo corto para pagar el rescate.
- **Solvencia y reporte.** Aparte de las reservas, el supervisor exige **capital**; los regímenes modernos de solvencia y las NIIF (*IFRS*, normas internacionales de información financiera), en particular la NIIF 17 ([cap. 20](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html)), piden estimaciones realistas en lugar de reservas con márgenes fijos. Las reservas modificadas de este capítulo son la herramienta del régimen tradicional.
- **Quién lo vigila.** El supervisor revisa las tarifas, recibe el informe actuarial anual y puede intervenir; el **actuario responsable** (*appointed actuary*) firma que las reservas son suficientes.

> **En la práctica.** **Dónde vive esto.** Los valores garantizados salen en la propia póliza como una tabla por año, que produce el área actuarial con su plataforma de modelación y revisa el supervisor; los simuladores de venta muestran el rescate año por año. Las reservas modificadas viven en el cierre contable y en el reporte regulatorio. Para un cálculo propio, `lifecontingencies` (R) trae primas y reservas, y Zillmer se arma con sus funciones de rentas.

## Pruebas de suficiencia de primas

La prima comercial se calcula una vez, con supuestos de tasa, mortalidad y gastos. Después la tasa que se gana se mueve, la mortalidad real cambia y los gastos suben con la inflación. Una **prueba de suficiencia de primas** (*premium sufficiency test*, o *loss recognition test*) pregunta si, con los supuestos *de hoy*, las primas que faltan alcanzan para los beneficios y gastos que faltan, contando la reserva ya constituida.

**Definición 11.15** (prima suficiente y razón de suficiencia). Sea $G^*$ la prima que resulta de [(11.1)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-equiv) recalculada con los **supuestos actuales** (tasa $i'$, mortalidad $q'$, gastos $c_0'$, $e'$, $c_r'$ y $m'$). La **razón de suficiencia** es $G/G^*$. Si es menor que 1, la prima es **insuficiente**: hay una pérdida esperada que la norma exige reconocer con una reserva adicional.

Es el mismo cálculo de la sección 2 con otros datos. Con Emilia, cobradas $G=135{,}09$ (temporal) y $G=1\,670{,}16$ (mixto):

| escenario | $G^*$ temporal | $G/G^*$ | $G^*$ mixto | $G/G^*$ |
|---|---|---|---|---|
| base (5 %, tabla) | 135,09 | 100,0 % | 1 670,16 | 100,0 % |
| tasa real 4 % | 136,62 | 98,9 % | 1 966,43 | 84,9 % |
| tasa real 3 % | 138,31 | 97,7 % | 2 309,57 | 72,3 % |
| mortalidad +20 % | 150,82 | 89,6 % | 1 682,58 | 99,3 % |
| mortalidad −20 % | 119,34 | 113,2 % | 1 657,74 | 100,7 % |
| 4 % y mortalidad +20 % | 152,87 | 88,4 % | 1 978,55 | 84,4 % |

Cada producto es sensible a lo suyo. La **temporal** paga por mortalidad y casi no depende de la tasa: con mortalidad 20 % más alta, la prima suficiente sube 11,6 %; con tasa del 3 %, apenas 2,4 %. El **mixto**, que es sobre todo ahorro (el dotal puro), depende de la tasa: al 4 %, la prima suficiente sube 17,7 %, y al 3 %, 38,3 %; la mortalidad le importa poco (0,7 %).

*Diagrama: **La prueba de suficiencia.** Con los supuestos actuales se recalcula $G^*$ y se compara con la prima cobrada. A la derecha, la razón $G/G^*$ de la temporal y del mixto de Emilia en cinco escenarios: la temporal es sensible a la mortalidad (89,6 % con mortalidad +20 %) y el mixto a la tasa (84,9 % con 4 % y 72,3 % con 3 %).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#11-diagrama-10))

La pide el actuario responsable, normalmente cada año en el cierre. Si falla hay tres salidas: **reserva adicional** (reconocer hoy una pérdida futura), **subir la prima de las pólizas nuevas** (las emitidas no se tocan si la prima es garantizada) o **mejorar los supuestos** con estudios de experiencia, como la razón entre muertes reales y esperadas (A/E, *actual to expected*) del [cap. 15](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html). El mixto es el caso típico de por qué los productos de ahorro con tasa garantizada preocupan a los supervisores cuando las tasas bajan. Medir ese riesgo con escenarios es el tema del [cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html).

### Práctica (en la terminal): Calcula en Python la prima comercial de un mixto con tres tipos de gasto y compárala con la prima neta

Vas a calcular con la SULT la prima neta, la comercial y el recargo de un mixto a 10, 20 y 30 años para Emilia, partir el recargo en adquisición, renovación y administración, y calcular después la reserva de Zillmer y el valor de rescate del mixto a los 65. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado y `act.py` descargado (si ya lo hiciste, sáltate las dos últimas líneas).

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

1. Guarda este programa como `primas_comerciales.py`.

```
# Cap. 11: prima comercial de un mixto con tres tipos de gasto, y su reserva de Zillmer con el rescate
# Uso: python primas_comerciales.py   (escribe recargo_por_plazo.csv y primas_comerciales.png)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from act import tpx

i, SA, x = 0.05, 100_000, 35
v = 1 / (1 + i)
COM0, COMR, EMI, ADM = 0.50, 0.05, 150.0, 40.0     # comisión inicial, comisión de renovación, emisión, administración

def mixto(x, n):
    k = np.arange(n)
    q = tpx(k, x) * (1 - tpx(1, x + k))
    A = np.sum(v ** (k + 1) * q) + v ** n * tpx(n, x)     # valor A del mixto
    a = np.sum(v ** k * tpx(k, x))                        # renta ä de las primas, al inicio de cada año
    return A, a

def gastos(x, n):
    A, a = mixto(x, n)
    P = SA * A / a                                                   # prima neta
    G = (SA * A + EMI + ADM * a) / (a - COM0 - COMR * (a - 1))       # prima comercial por equivalencia
    adq = (COM0 * G + EMI) / a                                       # los tres gastos, anualizados con la renta
    ren = COMR * G * (a - 1) / a
    adm = ADM
    return P, G, adq, ren, adm

filas = []
for n in (10, 20, 30):
    P, G, adq, ren, adm = gastos(x, n)
    r = G - P
    filas.append({"plazo": n, "neta": P, "comercial": G, "recargo": r, "recargo_pct_de_G": 100 * r / G,
                  "adquisicion": adq, "renovacion": ren, "administracion": adm,
                  "pct_adq": 100 * adq / r, "pct_ren": 100 * ren / r, "pct_adm": 100 * adm / r})
tab = pd.DataFrame(filas)
pd.set_option("display.width", 160)
print(tab.round(2).to_string(index=False))
tab.to_csv("recargo_por_plazo.csv", index=False)

# la reserva de Zillmer del mixto a los 65 (alfa = gasto de adquisición) y el valor de rescate
n = 30
P, G, *_ = gastos(x, n)
alfa = COM0 * G + EMI
A0, a0 = mixto(x, n)
print(f"\nmixto a los 65: P = {P:,.2f}  G = {G:,.2f}  alfa de Zillmer = {alfa:,.2f}")
for t in (1, 5, 10, 20):
    At, at = mixto(x + t, n - t)
    neta = SA * At - P * at                      # reserva neta al final del año t
    zill = neta - alfa * at / a0                 # menos el gasto de adquisición que falta por amortizar
    print(f"año {t:2d}: reserva neta {neta:10,.2f}   Zillmer = rescate {max(0, zill):10,.2f}   saldado {max(0, zill) / At:10,.2f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].bar(tab.plazo.astype(str), tab.adquisicion, label="adquisición")
ax[0].bar(tab.plazo.astype(str), tab.renovacion, bottom=tab.adquisicion, label="renovación")
ax[0].bar(tab.plazo.astype(str), tab.administracion, bottom=tab.adquisicion + tab.renovacion, label="administración")
ax[0].set_xlabel("plazo del mixto (años)")
ax[0].set_ylabel("recargo anual (dólares)")
ax[0].legend()
ax[1].plot(tab.plazo, tab.pct_adq, "o-", label="adquisición")
ax[1].plot(tab.plazo, tab.pct_ren, "o-", label="renovación")
ax[1].plot(tab.plazo, tab.pct_adm, "o-", label="administración")
ax[1].set_xlabel("plazo del mixto (años)")
ax[1].set_ylabel("% del recargo")
ax[1].legend()
plt.tight_layout()
plt.savefig("primas_comerciales.png", dpi=150)
plt.show()
```

2. Córrelo:

```
python primas_comerciales.py
```

**Qué observar:** que el mixto a 30 años da $P=1\,490{,}29$ y $G=1\,670{,}16$, un recargo de 179,88 (10,8 % de $G$), y el de 10 años, $7\,595{,}06$ y $8\,557{,}30$ (11,2 %); que **la parte del recargo que más pesa cambia con el plazo**: la adquisición es el 56,9 % con 10 años y el 34,2 % con 30, la administración pasa de 4,2 % a 22,2 % y la renovación se queda entre 39 % y 46 %; que la reserva de Zillmer del año 1 es 556,23 contra 1 526,28 de la neta, y que a los 10 años el rescate es 18 305,18 y el seguro saldado, 47 688,23 dólares.

## Ejercicios

**Ejercicio 11.1** ★☆☆. Con $A^1_{35:\overline{20}|}=0{,}009397$ y $\ddot a_{35:\overline{20}|}=13{,}023976$, calcula la prima comercial de la temporal de Emilia y comprueba que $G\ddot a$ es la suma de beneficios y gastos.

**Pista.** Usa [(11.2)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-g). Los gastos en valor actual son $c_0G+e$, $c_rG(\ddot a-1)$ y $m\ddot a$.

**Solución.** $G=(939{,}68+150+40\cdot13{,}023976)/(13{,}023976-0{,}5-0{,}05\cdot12{,}023976)=1\,610{,}64/11{,}922777=135{,}09$. Entonces $G\ddot a=1\,759{,}40$ = beneficios 939,68 + adquisición 217,54 + renovación 81,22 + administración 520,96.

**Ejercicio 11.2** ★☆☆. El mixto a los 65 de Emilia tiene $G=1\,670{,}16$. Si cancela al final del año 1, ¿qué parte de lo que pagó recupera con el rescate de 556,23? ¿Por qué tan poco?

**Pista.** Divide el rescate entre $G$. El gasto de adquisición es 985,08.

**Solución.** $556{,}23/1\,670{,}16=33{,}3\,\%$. De esa prima, 985,08 se fueron en comisión y emisión, ya pagadas y no recuperables; la reserva de Zillmer descuenta el gasto inicial que falta amortizar.

**Ejercicio 11.3** ★★☆. Demuestra que ${}_tV^Z={}_tV-\alpha\,\ddot a_{x+t:\overline{n-t}|}/\ddot a_{x:\overline{n}|}$ y calcula ${}_{10}V^Z$ del mixto de Emilia con $\alpha=985{,}08$, $\ddot a_{45:\overline{20}|}=12{,}939124$, $\ddot a_{35:\overline{30}|}=15{,}994388$ y ${}_{10}V=19\,102{,}10$.

**Pista.** La demostración es [Teorema 11.11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-zil-formula). Calcula primero la razón de rentas.

**Solución.** La razón es $0{,}808979$ y $985{,}08\cdot0{,}808979=796{,}91$, de modo que ${}_{10}V^Z=19\,102{,}10-796{,}91=18\,305{,}18$, el valor de rescate del año 10.

**Ejercicio 11.4** ★★☆. El rescate del año 10 es 18 305,18 y $A_{45:\overline{20}|}=0{,}383851$. Calcula la suma del seguro saldado y demuestra que su valor actual es el rescate. Con un cargo de rescate del 5 %, ¿cuánto baja la suma saldada?

**Pista.** $b_{10}A_{45:\overline{20}|}=CSV_{10}$, y con cargo el rescate se multiplica por $0{,}95$.

**Solución.** $b_{10}=18\,305{,}18/0{,}383851=47\,688{,}23$; su valor actual es el rescate por construcción ([Teorema 11.9](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-equivalencia)). Con cargo, $CSV=17\,389{,}93$ y $b=45\,303{,}82$, un 5 % menos, porque $b$ es proporcional al rescate.

**Ejercicio 11.5** ★★☆. Demuestra [Proposición 11.12](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-comercial-zillmer) y calcula la reserva de prima comercial de la temporal de Emilia al año 5, con ${}_5V=177{,}49$, $\alpha-c_rG=210{,}79$ y $\ddot a_{40:\overline{15}|}/\ddot a_{35:\overline{20}|}=0{,}83298$. Compárala con la de Zillmer con $\alpha=217{,}54$.

**Pista.** Cada año futuro cuesta $m+c_rG$ al inicio y trae $G$ de prima.

**Solución.** La demostración es la de [Proposición 11.12](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#mact11-comercial-zillmer). ${}_5V^g=177{,}49-210{,}79\cdot0{,}83298=1{,}90$; con Zillmer, $177{,}49-217{,}54\cdot0{,}83298=-3{,}72$. La diferencia, $c_rG\cdot0{,}83298=5{,}62$, es la renovación, que ya se cobra año a año.

**Ejercicio 11.6** ★★★. Demuestra que en la prima preliminar a un año ${}_1V^C=0$ y $\alpha_c=b\,v\,q_x$, y calcula $\alpha_c$ y $\beta_c$ de la temporal de Emilia (usa $\ddot a_{36:\overline{19}|}=12{,}630116$).

**Pista.** La recurrencia $A^1_{x:\overline{n}|}=v\,q_x+v\,p_x\,A^1_{x+1:\overline{n-1}|}$.

**Solución.** La equivalencia es $\alpha_c+\beta_c\,v\,p_x\,\ddot a_{x+1:\overline{n-1}|}=b\,A^1_{x:\overline{n}|}$. Como $\beta_c\,\ddot a_{x+1:\overline{n-1}|}=b\,A^1_{x+1:\overline{n-1}|}$, la recurrencia da $\alpha_c=b\,v\,q_x$, y ${}_1V^C=b\,A^1_{x+1:\overline{n-1}|}-\beta_c\,\ddot a_{x+1:\overline{n-1}|}=0$. Con Emilia: $\alpha_c=37{,}26$ y $\beta_c=100\,000\,A^1_{36:\overline{19}|}/12{,}630116=75{,}05$ (frente a $P=72{,}15$).

**Ejercicio 11.7** ★★★. Con Python, calcula $G^*$ del mixto a los 65 con tasa real del 4 % y explica por qué $G/G^*$ cae 15 puntos mientras la de la temporal cae 1,1.

**Pista.** Recalcula $A$ y $\ddot a$ con $v=1/1{,}04$ y aplica [(11.2)](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html#eq:mact11-g). Mira el peso del dotal puro en $A_{x:\overline{n}|}$.

**Solución.** $G^*=1\,966{,}43$ y $G/G^*=84{,}9\,\%$ (temporal: $136{,}62$, 98,9 %). En el mixto, el dotal puro es 0,2198 de $A=0{,}2384$ (92 %) y $v^{30}$ pasa de 0,2314 a 0,3083, un 33 % más; la temporal paga casi todo en los primeros años, donde $v^k$ apenas cambia.

## Con la IA

### Prompt para la IA: Revisa mi cálculo de una prima comercial

```
Te paso un seguro de vida (tipo, edad, plazo, suma, tabla, tasa), mis gastos (comisión inicial, emisión, renovación, administración) y mi resultado $G$. Dime si mi ecuación de equivalencia pone cada gasto en su momento y la comisión como proporción de $G$; cuánto vale el recargo y qué parte es de cada gasto; cómo comprobar con $G\ddot a=bA+$ gastos; y qué pasaría si la comisión inicial subiera diez puntos.
```

### Prompt para la IA: Explícame los valores garantizados

```
Con un mixto a 30 años de 100 000 para una persona de 35 años, tasa del 5 % y gasto de adquisición de 985 dólares, explícame con una analogía y con números qué es el valor de rescate, por qué es menor que la reserva neta al principio y cómo salen de él el seguro saldado y el prorrogado.
```

## La idea clave

La prima comercial es la de equivalencia con gastos: $G\,\ddot a=b\,A+c_0G+e+c_rG(\ddot a-1)+m\,\ddot a$, con $G=(bA+e+m\ddot a)/(\ddot a-c_0-c_r(\ddot a-1))$. Con los gastos del curso, la temporal de Emilia pasa de 72,15 a **135,09** (recargo del 46,6 %) y su mixto a los 65 de 1 490,29 a **1 670,16** (10,8 %). Si cancela, recibe el valor de rescate (la reserva de Zillmer: lo que falta amortizar del gasto inicial no se devuelve) o lo convierte en un seguro saldado (menor suma) o prorrogado (menor plazo); las tres opciones valen lo mismo. La reserva de Zillmer, ${}_tV^Z={}_tV-\alpha\,\ddot a_{x+t}/\ddot a_x$, empieza en $-\alpha$; los comisionados limitan cuánto gasto se reconoce. La prueba de suficiencia compara $G$ con la prima que exigen los supuestos de hoy: el mixto es sensible a la tasa y la temporal, a la mortalidad.

*La prima comercial es la prima de equivalencia de un flujo que incluye los gastos.*

## Pruébate

### Pruébate

- **¿Qué distingue a la prima comercial de la neta?**
  Respuesta: Que su ecuación de equivalencia incluye los gastos; la diferencia $G-P$ es el recargo.
- **¿Por qué $G$ aparece en los dos lados de la ecuación?**
  Respuesta: Porque las comisiones son proporcionales a $G$; se despeja porque la ecuación es lineal en $G$.
- **¿Por qué el recargo de la temporal de Emilia (46,6 %) es mucho mayor que el del mixto (10,8 %)?**
  Respuesta: Porque su prima neta es pequeña y los gastos fijos no dependen del riesgo.
- **¿Qué es el valor de rescate?**
  Respuesta: El pago al cancelar; en el curso, la reserva de Zillmer (no negativa) menos un cargo de rescate si lo hay.
- **¿En qué se distinguen el seguro saldado y el prorrogado?**
  Respuesta: Valen lo mismo (el rescate); el saldado conserva el plazo y baja la suma, el prorrogado conserva la suma y acorta el plazo, con un dotal para el sobrante.
- **¿Por qué la reserva de Zillmer de la temporal es negativa al principio?**
  Respuesta: Porque reconoce el gasto inicial (217,54) como activo que las primas futuras recuperarán.
- **¿Qué limita el método de los comisionados?**
  Respuesta: El gasto inicial que se reconoce: FPT (reserva cero al año 1) si la prima neta es baja y, si no, el margen del vitalicio a 20 pagos menos el costo del primer año.
- **¿Qué mide $G/G^*$?**
  Respuesta: La suficiencia de la prima frente a la que resultaría con los supuestos actuales; menos de 100 % es insuficiencia.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un seguro de vida universal y en qué se diferencia de un mixto en cómo se cargan los gastos y se devuelve el ahorro?
   Pista: busca «universal life insurance cost of insurance charge» y «expense charge».
2. ¿Qué son los gastos de adquisición diferidos (*deferred acquisition costs*, DAC) en la contabilidad de una aseguradora y cómo se parecen a la reserva negativa de Zillmer?
   Pista: busca «deferred acquisition costs life insurance amortization».
3. ¿Cómo funciona un préstamo sobre la póliza (*policy loan*) y qué relación tiene con el valor de rescate?
   Pista: busca «policy loan cash value life insurance».
4. ¿Cómo se mide la caducidad en una cartera (por pólizas, por suma asegurada o por prima) y cómo cambia con los años de la póliza?
   Pista: busca «lapse rate life insurance experience study».
5. ¿Cómo entra en la prima y en las reservas el costo de las pólizas que se devuelven dentro del período de reflexión?
   Pista: busca «free look period life insurance lapse cost».
6. ¿Por qué los seguros de vida con participación en utilidades devuelven al asegurado parte del recargo no gastado?
   Pista: busca «participating policy dividends expense margin».

## Para saber más

### Para saber más

- [Surrender value](https://en.wikipedia.org/wiki/Surrender_value) · el valor de rescate, en inglés
- [Zillmerisation](https://en.wikipedia.org/wiki/Zillmerisation) · el método de Zillmer, en inglés
- [Cash value](https://en.wikipedia.org/wiki/Cash_value) · el valor en efectivo de una póliza, en inglés
- [Premium (insurance)](https://en.wikipedia.org/wiki/Premium_%28insurance%29) · la prima y su composición, en inglés
- [Prima (seguros)](https://es.wikipedia.org/wiki/Prima_%28seguros%29) · el concepto, en español
- [Seguro de vida](https://es.wikipedia.org/wiki/Seguro_de_vida) · el concepto, en español
- [lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete de R para primas y reservas, en CRAN (Comprehensive R Archive Network, el repositorio oficial de paquetes de R)
- [Solvencia II](https://en.wikipedia.org/wiki/Solvency_II) · un régimen moderno de solvencia, en inglés
