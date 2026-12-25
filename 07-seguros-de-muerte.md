---
titulo: "Primas únicas de los seguros de muerte y de vida"
curso: "Matemática actuarial"
posicion: "Capítulo 07 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Primas únicas de los seguros de muerte y de vida

*El 1 de marzo de 2028 Emilia Tobar cumple 35 años y contrata con Seguros Ejemplo una temporal a 20 años de 100 000 dólares: si muere antes de los 55, su familia cobra. ¿Cuánto vale hoy esa promesa? Con la tabla de los seguros (SULT) y una tasa técnica del 5 %, su prima única es de **939,68 dólares**: apenas el 0,94 % de la suma asegurada, porque con probabilidad 98,28 % no se pagará nada. El vitalicio de la misma edad vale 9 653,46; el dotal puro a 20 años, 37 041,39; el mixto, 37 981,07. Detrás de cada cifra hay la misma idea: el pago es una variable aleatoria $Z$, el valor actual de un beneficio cuyo momento depende de cuándo muera la persona, y la prima única es su esperanza. El capítulo define $Z$ para los cuatro seguros básicos y sus variantes, demuestra $\bar A=(i/\delta)A$ bajo distribución uniforme de muertes, arma las funciones conmutativas $D$, $N$, $C$ y $M$ que convierten una suma en un cociente, y calcula la varianza con el segundo momento ${}^2A$: la del vitalicio de Emilia es 8 181,40 dólares, casi tan grande como su media.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos 4 a 6 construyeron la tabla de mortalidad: la probabilidad de que una persona de edad $x$ viva $t$ años, ${}_tp_x$, y la de que muera en un año, ${}_{k|}q_x$ (el [cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html) las define y el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) las organiza en la tabla). Aquí empieza la parte 3: ponerle **precio** a un pago que depende de la vida de una persona. El interés viene de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/03-interes-compuesto.html): $v=(1+i)^{-1}$ es el factor que trae un dólar de dentro de un año al presente, y $\delta=\ln(1+i)$ es la [fuerza de interés](https://aaramirez.github.io/mate-matematica-financiera/04-fuerza-de-interes.html). La tabla es la **SULT** (*Standard Ultimate Life Table*, la tabla de vida última estándar de la Society of Actuaries) del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html), con $i=5\,\%$; con ella se prueban todos los valores. Como el cálculo es una suma, nada de esto exige herramientas nuevas: exige ver *qué se suma*.

> **Imagínalo así.** Un billete de lotería con un solo premio de 100 000 dólares cuyo día de cobro nadie conoce. Si sale el primer año, vale casi 95 000 hoy; si sale a los 30 años, vale 23 000; si nunca sale, vale cero. Para ponerle precio hoy se promedia lo que valdría hoy el premio según el día en que salga, ponderando cada día por su probabilidad. Ese promedio es la prima única. Un seguro de vida es ese billete, y el «día de cobro» es el de la muerte.

**Observación 7.1** (El caso de Emilia). **Emilia Tobar** (la de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/13-titulos-de-capitalizacion.html)) cumple 35 años el 1 de marzo de 2028 y entra al equipo de diseño de canales digitales de **Seguros Ejemplo**. Ese mismo día contrata **un seguro temporal a 20 años de 100 000 dólares**: si muere antes del 1-3-2048 (a los 55), su pareja Esteban y su hija Lara reciben la suma. En este capítulo se calcula lo que costaría pagarlo todo hoy, de una vez (la **prima única**); en el [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) se reparte en primas anuales. Todos los valores salen de la SULT con $i=5\,\%$ y están en dólares.

## Elementos económicos del seguro y los procesos actuariales (la teoría de la utilidad está en Teoría del riesgo)

Un **seguro de vida** (*life insurance*) es un contrato, la **póliza** (*policy*), por el que el asegurador (*insurer*) se obliga a pagar una **suma asegurada** (*sum insured*) a un beneficiario si ocurre un hecho que depende de la vida de una persona, el asegurado, a cambio de una **prima** (*premium*). El hecho puede ser su muerte dentro de un plazo, su muerte en cualquier momento, o su supervivencia hasta una fecha. Los elementos que fijan el precio son cuatro: la **suma y el plazo**, la **edad** del asegurado (y lo que se sepa de su salud), la **tasa técnica** (*technical interest rate*), con que se descuenta, y la **tabla de mortalidad** que da las probabilidades. La prima real agrega después gastos y un margen ([cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html)); aquí solo vale el cálculo puro.

La razón económica es el reparto del riesgo. Para una familia, la muerte de Emilia sería una pérdida enorme y rara; para una aseguradora con miles de asegurados iguales, el número de muertes del año es casi predecible. Cada uno paga una cantidad pequeña y la cartera paga a los pocos que sufren el hecho. Por qué una persona acepta pagar más que la pérdida promedio es el tema de la teoría de la utilidad, que está en [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html). Que el reparto *funciona* lo muestra el laboratorio 5 con mil asegurados simulados.

Un matiz sobre los datos: la SULT es una tabla de **asegurados**, personas que pasaron una selección y viven más que la población. A los 65 años su esperanza de vida es $\mathring e_{65}=22{,}74$ años; en el país del curso, la de la población es 17,21 (hombres) y 20,64 (mujeres) en 2020. Un seguro se prueba con la tabla de quienes lo compran.

Los **procesos actuariales** que rodean una póliza forman un ciclo, y este capítulo es su primer paso:

1. **Tarificación** (*pricing*): calcular lo que cuesta la promesa (cap. 7 a 9 y 11).
2. **Suscripción** (*underwriting*): decidir a quién se asegura y a qué precio, con la tabla selecta del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html).
3. **Reserva** (*reserving*): guardar lo necesario para cumplir lo prometido ([cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html)).
4. **Valuación y solvencia**: medir el pasivo de toda la cartera cada cierre ([cap. 20](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html)).
5. **Experiencia**: comparar lo que pasó con lo que la tabla esperaba y corregirla ([cap. 15](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html)).

> **En la práctica.** **Dónde vive esto.** Las plataformas de modelación actuarial son programas comerciales que guardan tablas, tasas y reglas de cada producto y proyectan millones de pólizas en cada cierre: Prophet (de FIS, *Fidelity National Information Services*, una empresa de tecnología financiera), AXIS (de Moody's, la agencia de calificación y análisis de riesgo), MG-ALFA (de Milliman, una consultora actuarial) y RAFM (de Willis Towers Watson, una consultora de seguros). Para que el cálculo sea rápido agrupan las pólizas parecidas en *model points* (puntos modelo), una póliza representativa por grupo; el [cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html) explica cómo. La administración de las pólizas está en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html). Para un cálculo propio basta `lifecontingencies` en R o `pymort` en Python, que lee las tablas de la SOA (*Society of Actuaries*).

## La variable Z: valor actual del pago y su esperanza

En un seguro con pago al final del año de la muerte, el pago llega en el instante $K+1$, con $K=K_x$ el número de años completos que vive la persona (cap. 4). Si el beneficio es $b_{K+1}$, su valor actual es una variable aleatoria.

**Definición 7.2** (valor actual del pago, Z). El **valor actual del pago** (*present value of the benefit*) de un seguro sobre $(x)$ con beneficio $b_{k+1}$ pagadero al final del año $k+1$ si la muerte ocurre en el año $k+1$ es

$$
Z=b_{K+1}\,v^{K+1}.\tag{7.1}
$$

Su esperanza $E[Z]$ es el **valor actual actuarial** (VAA, *expected present value*, EPV) y, si el seguro se paga de una vez, la **prima única neta**.

**Teorema 7.3** (el VAA es una suma sobre los años de muerte)

$$
E[Z]=\sum_{k=0}^{\infty}b_{k+1}\,v^{k+1}\,{}_{k}p_x\,q_{x+k},\tag{7.2}
$$

con ${}_kp_x\,q_{x+k}={}_{k|}q_x$ la probabilidad de que la muerte ocurra en el año $k+1$.

**Demostración · [Teorema 7.3](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-vaa).** $K=k$ equivale a $k\le T_x<k+1$, de modo que $P(K=k)={}_kp_x-{}_{k+1}p_x={}_kp_x(1-p_{x+k})={}_kp_x\,q_{x+k}$. Como $Z=g(K)$ es función de $K$, que es discreta, $E[Z]=\sum_kg(k)P(K=k)$. $\blacksquare$

∎

La suma tiene tres columnas, y son las del diagrama: el **flujo** $b_{k+1}$ (cuánto se paga), la **probabilidad** ${}_kp_xq_{x+k}$ (con qué probabilidad se paga en ese año) y el **descuento** $v^{k+1}$ (cuánto vale hoy). Cada seguro del capítulo es una elección distinta de $b_{k+1}$ y de qué años cuentan; el resto no cambia.

*Diagrama: **El valor actual actuarial, paso a paso.** Flujo, probabilidad, descuento y suma. Debajo, la primera fila de la temporal de Emilia: $100\,000\times0{,}000391\times0{,}952381=37{,}26$ dólares, y las 20 filas suman 939,68.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-1))

El caso más simple es el seguro de 1 dólar pagadero al final del año de la muerte, sin límite de plazo.

**Definición 7.4** (seguro vitalicio, Aₓ). El **seguro vitalicio** (*whole life insurance*) paga 1 al final del año de la muerte. Su valor actual es $Z=v^{K+1}$ y su esperanza es

$$
A_x=E[v^{K+1}]=\sum_{k=0}^{\infty}v^{k+1}\,{}_kp_x\,q_{x+k}.\tag{7.3}
$$

Con la SULT, $A_{35}=0{,}096535$: el vitalicio de 100 000 de Emilia cuesta $9\,653{,}46$ dólares. Parece poco, y no lo es: casi seguro se pagará, pero lejos. La mediana de su vida futura es 53,07 años, es decir, la edad 88, y a esa distancia 100 000 dólares valen hoy 7 174,27.

**Proposición 7.5** (recurrencia de Aₓ). $A_x=v\,q_x+v\,p_x\,A_{x+1}$.

**Demostración · [Proposición 7.5](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-rec).** Se condiciona en el primer año. Si $(x)$ muere en él (probabilidad $q_x$), el pago es 1 al final del año, con valor actual $v$. Si sobrevive ($p_x$), el seguro que queda es el de una persona de $x+1$, que vale $A_{x+1}$ al comenzar el segundo año y $v\,A_{x+1}$ hoy. Se suman los dos casos. $\blacksquare$

∎

La recurrencia calcula $A_x$ de atrás hacia adelante: con $q_{35}=0{,}000391$ y $A_{36}=0{,}101010$ da $A_{35}=0{,}952381\,(0{,}000391+0{,}999609\cdot0{,}101010)=0{,}096535$. Es lo que hace una hoja de cálculo.

*Diagrama: **$A_x$ por edad y por tasa técnica.** A la izquierda, el vitalicio por unidad de suma asegurada de los 20 a los 100 años con el 5 %: sube de $0{,}0492$ a los 20 a $0{,}0965$ a los 35, $0{,}3548$ a los 65 y $0{,}8707$ a los 100, porque cada año que pasa acerca el pago. A la derecha, $A_{35}$ según la tasa: $0{,}2309$ al 3 %, $0{,}0965$ al 5 % y $0{,}0647$ al 6 %, mientras la temporal a 20 años casi no cambia.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-5))

## Seguro temporal, vitalicio, dotal puro y mixto

Los cuatro seguros básicos son cuatro formas de $b_{k+1}$ y de qué años cuentan. En todos, la suma asegurada es 1 por simplicidad; se multiplica por 100 000 al final.

*Diagrama: **La temporal de Emilia en una línea de tiempo.** Del 1-3-2028 al 1-3-2048. Hacia arriba, la prima única que recibe la aseguradora hoy (939,68). Hacia abajo, los 100 000 que pagaría al final del año en que muriera Emilia, con la probabilidad de cada año: 0,0391 % el primero, 0,0707 % el décimo, 0,1770 % el vigésimo. Con probabilidad 98,28 % llega viva a los 55 y no se paga nada.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-2))

**Definición 7.6** (los cuatro seguros básicos). Sea $(x)$ y un plazo de $n$ años.

- **Temporal** (*term insurance*): paga 1 si la muerte ocurre en los $n$ años; $Z=v^{K+1}$ si $K<n$ y $0$ si no. $A^1_{x:\overline{n}|}=\sum_{k=0}^{n-1}v^{k+1}{}_kp_xq_{x+k}$.
- **Vitalicio**: paga 1 siempre, al final del año de la muerte; $A_x$ de arriba.
- **Dotal puro** (*pure endowment*): paga 1 si la persona está viva dentro de $n$ años; $Z=v^n$ si $K\ge n$ y $0$ si no. ${}_nE_x=v^n\,{}_np_x$.
- **Mixto** (*endowment insurance*): paga 1 al morir dentro de los $n$ años, o al cumplirse $n$ si está viva; $Z=v^{\min(K+1,n)}$. $A_{x:\overline{n}|}=A^1_{x:\overline{n}|}+{}_nE_x$.

El **dotal puro** merece una nota: ${}_nE_x=v^n\,{}_np_x$ es el **factor de descuento actuarial**, el descuento financiero $v^n$ multiplicado por la probabilidad de estar para cobrar. Es lo que vale hoy 1 dólar que llegará dentro de $n$ años *si* la persona vive, y aparece en todo el curso. El mixto es la suma de los dos pedazos: la temporal protege a la familia y el dotal es el ahorro que cobra el propio asegurado.

Con la SULT y 100 000 de suma asegurada, Emilia a los 35 años:

| seguro | valor $A$ | prima única |
|---|---|---|
| temporal a 20 años | $0{,}009397$ | 939,68 |
| vitalicio | $0{,}096535$ | 9 653,46 |
| dotal puro a 20 años | $0{,}370414$ | 37 041,39 |
| mixto a 20 años | $0{,}379811$ | 37 981,07 |
| mixto a 30 años (a los 65) | $0{,}238362$ | 23 836,25 |

*Diagrama: **$Z$ según el año en que muere Emilia (35 años), en los cuatro seguros.** Cada barra es el valor actual del pago si la muerte ocurre en ese año de la póliza. Temporal: baja de 95 238 a 37 689 y vale cero después del año 20. Vitalicio: baja hasta casi cero. Dotal puro: cero si muere antes de los 55 y 37 689 si llega (barras verdes). Mixto: la temporal y luego el dotal.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-3))

El dotal puro cuesta casi 40 veces la temporal aunque pagan lo mismo: el dotal paga con probabilidad 98,28 % y la temporal con 1,72 %. **El precio de un seguro es su probabilidad de pagar por lo que vale el pago.**

*Diagrama: **La distribución de $Z$ para Emilia.** A la izquierda, la temporal: $Z=0$ con probabilidad 98,28 % (la barra se corta) y uno de 20 valores entre 37 689 y 95 238 con 1,72 %. Media 939,68, desviación 7 400,75. A la derecha, el vitalicio: un valor por cada año de muerte, con media 9 653,46 y desviación 8 181,40.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-4))

> **Laboratorio interactivo: Elige el tipo de seguro y mira la distribución de Z, su media y su desviación estándar**
>
> Con el selector de tipo (temporal, vitalicio, dotal puro, mixto o diferido), la edad de 20 a 80 y el plazo de 1 a 40 años, el laboratorio calcula con la fórmula de Makeham de la SULT la distribución de $Z$ para una suma de 100 000 y una tasa del 5 %. A la izquierda dibuja el histograma de $Z$ con la barra de $Z=0$ aparte, la media y la banda de una desviación; a la derecha, el valor actual del pago según el año de la muerte y la probabilidad de cada año. El botón «El caso de Emilia» fija la temporal a 20 años a los 35. ¿Qué tipo tiene la mayor probabilidad de que no se pague nada? ¿Cuál tiene la mayor desviación relativa a su media? ¿Qué le pasa a la media del dotal puro al subir el plazo de 20 a 40 años?
>
> Tabla SULT (fórmula de Makeham), tasa técnica 5 %, suma asegurada 100 000, pago al final del año de la muerte. A la izquierda, la distribución de Z: la media es la prima única y la desviación estándar mide cuánto puede alejarse un asegurado de ella. A la derecha, cuánto vale hoy el pago según el año en que ocurra la muerte, y la probabilidad de cada año.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-lab-1

> **Laboratorio interactivo: Mueve la tasa de interés y mira cuánto baja la prima única de un vitalicio frente a un temporal**
>
> Antes de moverlo, apuesta cuánto baja la prima única del vitalicio de Emilia cuando la tasa técnica pasa del 3 % al 6 %. Luego, con el deslizador de $i$ (de 1 % a 12 %), el de la edad y el del plazo, el laboratorio dibuja la prima única del vitalicio, de la temporal y del dotal puro en dólares y como índice con base 100 en el 5 %, y muestra cuántas veces cuesta el vitalicio la temporal. «Revelar» pone $i=6\,\%$ y compara con el 3 %. ¿Qué seguro es el más sensible a la tasa y por qué? ¿Y si la edad sube a 60 años? ¿Qué tasa técnica hace que el dotal puro a 20 años valga la mitad que con el 5 %?
>
> Prima única por 100 000 de suma asegurada, a la edad x, con la SULT. Un vitalicio paga lejos (la muerte llega a los 88 años como mediana) y por eso el interés lo descuenta mucho; una temporal paga solo en los primeros años del plazo. El dotal puro, que paga a los n años, es el más sensible al descuento por plazo.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-lab-2

## Seguros diferidos, de capital variable y de desgravamen hipotecario

Un **seguro diferido** (*deferred insurance*) cubre solo después de $m$ años: si la muerte ocurre antes no se paga, y si ocurre después sí. Su VAA se escribe ${}_{m|}A_x=\sum_{k=m}^\infty v^{k+1}{}_kp_xq_{x+k}$.

**Proposición 7.7** (el diferido, con el dotal puro). ${}_{m|}A_x={}_mE_x\,A_{x+m}$.

**Demostración · [Proposición 7.7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-dif).** Para $k\ge m$ se factoriza ${}_kp_x={}_mp_x\,{}_{k-m}p_{x+m}$ y $q_{x+k}=q_{(x+m)+(k-m)}$, y $v^{k+1}=v^m\,v^{(k-m)+1}$. Entonces

$$
\sum_{k\ge m}v^{k+1}{}_kp_xq_{x+k}=v^m{}_mp_x\sum_{j\ge0}v^{j+1}{}_jp_{x+m}q_{x+m+j}={}_mE_x\,A_{x+m},
$$

con $j=k-m$. $\blacksquare$

∎

La lectura es natural: hay que llegar vivo a los $x+m$ años (${}_mE_x$, el factor del dotal) y entonces el seguro que queda es un vitalicio de esa edad ($A_{x+m}$). Para Emilia, el diferido a 20 años vale ${}_{20}E_{35}A_{55}=0{,}370414\times0{,}235244=0{,}087138$, es decir, 8 713,78 dólares por 100 000.

El caso general no tiene fórmula cerrada porque no la necesita: es [(7.2)](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#eq:mact07-vaa) con un $b_{k+1}$ que cambia con el año. En un **seguro de capital variable** (*variable sum insured*) la suma sube o baja por escalones:

- **Creciente**: 5 000 el primer año, 10 000 el segundo, …, 100 000 el vigésimo ($b_{k+1}=5\,000\,(k+1)$). Cuesta 543,59 dólares, contra 939,68 de la temporal de nivel: la suma grande llega justo cuando el descuento es mayor.
- **Decreciente** ($b_{k+1}=100\,000-5\,000\,k$): cuesta 443,07.

El ejemplo más importante es el **seguro de desgravamen hipotecario** (*mortgage protection*, *credit life*): si el deudor muere, la aseguradora paga el saldo del préstamo y la familia no hereda la deuda. El beneficio es el saldo insoluto, que baja con el tiempo: justo el $b_{k+1}$ decreciente que se acaba de ver, pero con una forma que sale de la amortización ([Matemática financiera, cap. 9](https://aaramirez.github.io/mate-matematica-financiera/09-sistemas-de-amortizacion.html)).

**Ejemplo 7.8** (un desgravamen a 20 años). Un préstamo de 100 000 dólares a 20 años, al 9 % anual, con cuotas anuales iguales vencidas de 10 954,65. Si el deudor, de 35 años, muere durante el año $k+1$, el seguro paga al final del año el saldo que quedaría **después** de la cuota de ese año, $B_{k+1}$ (98 045,35 el primer año; 88 302,00 el quinto; 10 050,14 el decimonoveno; 0 el vigésimo). Su prima única es

$$
\sum_{k=0}^{19}B_{k+1}\,v^{k+1}\,{}_kp_{35}\,q_{35+k}=521{,}46\text{ dólares},
$$

frente a los 939,68 de una temporal de nivel: la suma baja y también el precio.

*Diagrama: **Cuatro formas de $b_{k+1}$.** El diferido paga 100 000 desde los 55 (8 713,78); el creciente sube de 5 000 a 100 000 (543,59); el desgravamen sigue el saldo del préstamo (521,46); el educacional de la última sección paga 10 000 en cada uno de los instantes $t=9$ a $12$ si Emilia murió antes (134,88).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-6))

## Pago en el momento de la muerte: Ā y la relación Ā = (i/δ) A bajo distribución uniforme

La convención «al final del año» es cómoda para las tablas, pero un seguro real paga cuando se reclama, pocos días después de la muerte. Se modela pagando en el momento exacto $T_x$.

**Definición 7.9** (seguro pagadero en el momento de la muerte, Āₓ). El **seguro vitalicio continuo** (*continuous whole life insurance*) paga 1 en el instante de la muerte. Su valor actual es $\bar Z=v^{T_x}=e^{-\delta T_x}$ y su esperanza es

$$
\bar A_x=E[v^{T_x}]=\int_0^\infty v^t\,{}_tp_x\,\mu_{x+t}\,dt,\tag{7.4}
$$

porque la densidad de $T_x$ es ${}_tp_x\mu_{x+t}$ (cap. 4). La barra marca el pago en el momento de la muerte.

Entre $\bar A_x$ y $A_x$ hay solo una diferencia de fecha: la muerte ocurre en promedio a mitad del año y $A_x$ paga a su final. El factor que las relaciona sale de una hipótesis del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html): la **distribución uniforme de muertes** (DUM, *uniform distribution of deaths*, UDD), según la cual dentro de cada año la muerte es igual de probable en cualquier momento: ${}_sq_x=s\,q_x$ para $0\le s\le1$.

**Teorema 7.10** (Ā = (i/δ) A bajo DUM). Si $T_x=K+S$ con $S$ la fracción del año en que ocurre la muerte, y la mortalidad es uniforme dentro de cada año, entonces $K$ y $U$ son independientes, $U\sim U(0,1)$ y

$$
\bar A_x=\frac{i}{\delta}\,A_x.\tag{7.5}
$$

**Demostración · [Teorema 7.10](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-dum).** Por el teorema «DUM y la parte fraccionaria de la vida futura» del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html), bajo la DUM $K$ y $U$ son independientes y $U\sim U(0,1)$. Entonces $\bar Z=v^{K+U}=v^K\,v^U$ y $\bar A_x=E[v^K]\,E[v^U]$. Pero $E[v^K]=(1+i)E[v^{K+1}]=(1+i)A_x$ y

$$
E[v^U]=\int_0^1e^{-\delta s}\,ds=\frac{1-e^{-\delta}}{\delta}=\frac{1-v}{\delta}=\frac{d}{\delta},
$$

con $d=i/(1+i)=1-v$. Así, $\bar A_x=(1+i)A_x\,d/\delta=(i/\delta)A_x$, porque $(1+i)d=i$. $\blacksquare$

∎

Con $i=5\,\%$, $\delta=0{,}048790$ e $i/\delta=1{,}024797$: pagar en el momento de la muerte cuesta un 2,48 % más que pagar a fin de año. Es casi el efecto de adelantar *medio año* el pago: $(1+i)^{1/2}=1{,}024695$. Se aplica igual a la temporal, $\bar A^1_{x:\overline{n}|}=(i/\delta)A^1_{x:\overline{n}|}$ (misma demostración, sumando hasta $n$), pero **no** al dotal puro, que paga en una fecha fija y no en el momento de morir.

*Diagrama: **Pagar al morir o a fin de año.** A la izquierda, $v^t$ (curva) contra $v^{k+1}$ (escalera): lo verde es lo que la escalera descuenta de más. A la derecha, $\bar A_x/A_x$ con la tabla SULT de 20 a 100 años, siempre entre $1{,}0246$ y $1{,}0261$, pegado a $i/\delta=1{,}024797$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-7))

¿Cuánto falla la DUM con la SULT, que no la cumple exactamente (es de Makeham)? Con la integral exacta de [(7.4)](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#eq:mact07-abar): $\bar A_{35}=0{,}098910$ (9 891,03 dólares) y $(i/\delta)A_{35}=0{,}098928$, una diferencia del 0,018 %; a los 80 años, el 0,001 %; a los 95, el 0,07 %. La aproximación es excelente. Para la temporal de Emilia: $\bar A^1_{35:\overline{20}|}=0{,}009627$ y $(i/\delta)A^1=0{,}009630$.

Con el laboratorio se ve dónde la fórmula $i/\delta$ acierta y dónde empieza a fallar:

> **Laboratorio interactivo: Discreto frente a continuo: compara A y Ā en una gráfica y comprueba la relación i/δ bajo distribución uniforme de muertes**
>
> Con el deslizador de la edad, el de la tasa y el de la forma de las muertes dentro del año $\gamma$ (1 es la distribución uniforme; menos de 1 concentra las muertes al principio del año y más de 1, al final), el laboratorio calcula $A_x$ y $\bar A_x$ exacta con la integral de la SULT (Simpson, 10 puntos por año) para las edades de 20 a 100, y compara el cociente $\bar A/A$ con $i/\delta$ y con el que daría la forma $\gamma$. La lectura trae $A_x$, $\bar A_x$, $(i/\delta)A_x$ y la edad a la que ocurre la mitad de las muertes del año. ¿Cuánto vale la diferencia entre $\bar A$ exacta y $(i/\delta)A$ a los 35 años? ¿Y a los 95? ¿Qué $\gamma$ hace que la fórmula $i/\delta$ falle más? ¿Qué le pasa al cociente al subir la tasa?
>
> γ = 1 es la distribución uniforme de muertes (DUM): tan probable morir al principio del año como al final. Con γ < 1 las muertes del año se concentran al principio; con γ > 1, al final. Para γ = 1 el cociente Ā/A es exactamente i/δ; para otra γ, no. La tabla SULT real queda casi sobre i/δ: es la prueba de que la aproximación es buena para estos seguros.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-lab-3

## Funciones conmutativas D, N, C y M

Calcular $A_x$ exige una suma de hasta 85 términos. Antes de las computadoras, para cientos de edades y plazos, hacía falta un truco: los **conmutativos** (*commutation functions*), cuatro columnas que se calculan *una vez* para la tabla y la tasa, y con las que cualquier seguro sale con dos consultas y una división.

**Definición 7.11** (funciones conmutativas). Con la tabla de vivos $l_x$ y de muertos $d_x$ y el factor $v=1/(1+i)$:

$$
D_x=v^x\,l_x,\qquad C_x=v^{x+1}\,d_x,\qquad N_x=\sum_{k\ge0}D_{x+k},\qquad M_x=\sum_{k\ge0}C_{x+k}.\tag{7.6}
$$

$D_x$ es el número de vivos de edad $x$, descontado a la edad cero; $C_x$, el de muertos del año $x$ a $x+1$, descontado al final de ese año.

**Teorema 7.12** (los seguros como cocientes)

$$
A_x=\frac{M_x}{D_x},\quad A^1_{x:\overline{n}|}=\frac{M_x-M_{x+n}}{D_x},\quad {}_nE_x=\frac{D_{x+n}}{D_x},\quad A_{x:\overline{n}|}=\frac{M_x-M_{x+n}+D_{x+n}}{D_x},\quad {}_{m|}A_x=\frac{M_{x+m}}{D_x}.\tag{7.7}
$$

**Demostración · [Teorema 7.12](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-cociente).** Como ${}_kp_x=l_{x+k}/l_x$ y $q_{x+k}=d_{x+k}/l_{x+k}$, resulta ${}_kp_xq_{x+k}=d_{x+k}/l_x$, y

$$
v^{k+1}{}_kp_xq_{x+k}=\frac{v^{x+k+1}\,d_{x+k}}{v^x\,l_x}=\frac{C_{x+k}}{D_x}.
$$

Sumando de $k=0$ a infinito sale $M_x/D_x$; sumando solo hasta $n-1$ sale $(M_x-M_{x+n})/D_x$ porque la diferencia de dos sumas hacia atrás deja los términos de $x$ a $x+n-1$. Del dotal, ${}_nE_x=v^n\,l_{x+n}/l_x=v^{x+n}l_{x+n}/(v^xl_x)=D_{x+n}/D_x$. El mixto es la suma de la temporal y el dotal, y el diferido sale de omitir los primeros $m$ términos. $\blacksquare$

∎

Con la SULT ($l_{20}=100\,000$, $i=5\,\%$), Emilia: $D_{35}=18\,048{,}67$, $M_{35}=1\,742{,}32$, $M_{55}=1\,572{,}72$ y $D_{55}=6\,685{,}48$. Entonces $A_{35}=1\,742{,}32/18\,048{,}67=0{,}096535$; la temporal, $(1\,742{,}32-1\,572{,}72)/18\,048{,}67=169{,}60/18\,048{,}67=0{,}009397$; el dotal, $6\,685{,}48/18\,048{,}67=0{,}370414$, y el mixto, la suma, $0{,}379811$. Los resultados son los de la suma directa.

*Diagrama: **De la tabla a la prima única.** Las columnas $l$ y $d$ se descuentan para dar $D$ y $C$, se suman hacia atrás para dar $M$ y $N$, y cada seguro es un cociente. Debajo, las filas de las edades 35, 36, 54 y 55 de la SULT con las cifras de Emilia.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-8))

> **Laboratorio interactivo: Funciones conmutativas: arma Mₓ y Dₓ desde la tabla y mira la prima única salir como un cociente**
>
> Con el selector de tipo de seguro, la edad (de 20 a 100) y el plazo, el laboratorio construye desde la fórmula de la SULT las columnas $l$, $d$, $D$ y $C$ con $i=5\,\%$, las suma hacia atrás para obtener $M$ y $N$, y calcula la prima única como cociente. A la izquierda, las barras de $C$ por edad con las que entran en la suma de $M$ resaltadas; a la derecha, la curva de $D$ con las marcas de la edad $x$ y de la edad $x+n$; debajo, la tabla de las primeras filas con las cifras exactas. Compara cada resultado con la suma directa de $v^{k+1}\,{}_kp_x\,q_{x+k}$. ¿Qué barras entran en $M_x-M_{x+n}$ para la temporal de Emilia? ¿Qué pasa con $D$ al subir la edad? ¿Por qué el diferido es $M_{x+m}/D_x$?
>
> Se arma todo desde la SULT (l₂₀ = 100 000) y i = 5 %: D = vˣ·lₓ, C = vˣ⁺¹·dₓ, M = suma de las C desde esa edad hasta el final de la tabla y N = suma de las D. Cada seguro es un cociente de dos de esas columnas; el laboratorio lo calcula y lo compara con la suma directa de v^k+1·_kp·q.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-lab-4

Los conmutativos dejaron de ser necesarios para calcular a mano, pero no han desaparecido: son la **suma acumulada de una columna**. En la práctica de este capítulo se calculan en una línea de NumPy, `np.cumsum(C[::-1])[::-1]`, y de ahí $A_x$ para *todas* las edades a la vez. Las columnas $N_x$ servirán en el [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) para las rentas. Cambiar la tasa obliga a rehacer las columnas; la tabla de mortalidad, no.

## Varianza del valor actual: el momento ²A

La prima única es una media, y una media no dice cuánto puede alejarse el pago de un asegurado concreto. Para medirlo hace falta la varianza $\operatorname{Var}(Z)=E[Z^2]-(E[Z])^2$, y la sorpresa es que $E[Z^2]$ no exige un cálculo nuevo.

**Teorema 7.13** (varianza y ²A). Para un seguro de 1 con $Z=v^{K+1}$ (vitalicio),

$$
\operatorname{Var}(Z)={}^2A_x-A_x^2,\qquad {}^2A_x=E[v^{2(K+1)}]=\sum_{k=0}^\infty v^{2(k+1)}{}_kp_xq_{x+k},\tag{7.8}
$$

y ${}^2A_x$ es el mismo $A_x$ **calculado con la tasa** $i'=2i+i^2$ (con $\delta'=2\delta$).

**Demostración · [Teorema 7.13](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-var).** La fórmula de la varianza es la definición. Como $Z^2=v^{2(K+1)}=(v^2)^{K+1}$, es el valor actual del mismo pago pero con factor de descuento $v^2$, y su esperanza es [(7.3)](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#eq:mact07-ax) con $v^2$ en lugar de $v$. Ese factor corresponde a una tasa $i'$ con $1+i'=(1+i)^2$, es decir, $i'=2i+i^2$. $\blacksquare$

∎

Con $i=5\,\%$, la tasa para el segundo momento es $i'=10{,}25\,\%$. Para el vitalicio de Emilia: $A_{35}=0{,}096535$, ${}^2A_{35}=0{,}016012$ y $\operatorname{Var}(Z)\approx0{,}016012-0{,}009319=0{,}006694$. En dólares, la desviación de $100\,000\,Z$ es 8 181,40, el 85 % de la prima única: un asegurado vale en promedio 9 653,46 pero su valor puede estar muy lejos. La probabilidad de que $Z$ supere su media es 29,2 %; la mediana de $Z$ es solo 7 174,27: la media se arrastra por los pocos que mueren pronto.

Los demás seguros salen igual, con una advertencia en el mixto. Para la temporal, ${}^2A^1_{x:\overline{n}|}$ es la temporal calculada con $i'$. Para el dotal puro, $Z=v^n\,\mathbf 1\{K\ge n\}$ y $\operatorname{Var}=v^{2n}\,{}_np_x\,{}_nq_x$, con ${}_nq_x=1-{}_np_x$ (es la varianza de una Bernoulli por $v^{2n}$). Para el mixto, $Z=Z_1+Z_2$ (temporal más dotal), y como **uno de los dos siempre vale cero**, $Z_1Z_2=0$ y $\operatorname{Cov}(Z_1,Z_2)=-E[Z_1]E[Z_2]$:

$$
\operatorname{Var}(Z)=\operatorname{Var}(Z_1)+\operatorname{Var}(Z_2)-2\,A^1_{x:\overline{n}|}\,{}_nE_x .\tag{7.9}
$$

Con Emilia, $0{,}005477+0{,}002399-2\cdot0{,}009397\cdot0{,}370414=0{,}000914$: la desviación del mixto es 3 023,84, **menor** que las de sus dos partes por separado, porque los pagos se compensan.

| seguro (Emilia, 35 años) | $A$ | prima única | ${}^2A$ | desviación de $100\,000\,Z$ |
|---|---|---|---|---|
| temporal a 20 años | $0{,}009397$ | 939,68 | $0{,}005565$ | 7 400,75 |
| vitalicio | $0{,}096535$ | 9 653,46 | $0{,}016012$ | 8 181,40 |
| dotal puro a 20 años | $0{,}370414$ | 37 041,39 | $0{,}139605$ | 4 897,60 |
| mixto a 20 años | $0{,}379811$ | 37 981,07 | $0{,}145171$ | 3 023,84 |
| mixto a 30 años | $0{,}238362$ | 23 836,25 | $0{,}059029$ | 4 703,61 |

La desviación de la temporal es 7,9 veces su media. Un asegurado individual de una temporal es casi puro riesgo, y es la razón de que la aseguradora necesite muchos: el promedio de $N$ asegurados independientes tiene desviación $\sigma/\sqrt N$. Con $N=1\,000$ temporales, la desviación del promedio es 234,03 (el 24,9 % de la prima); con 100 000, 2,49 %. En un vitalicio, 258,72 con mil y 0,27 % con cien mil.

*Diagrama: **De $Z$ a su varianza.** $Z=v^{K+1}$; $Z^2=(v^2)^{K+1}$ es el mismo seguro con $v^2$; ${}^2A$ es $A$ a la tasa $2i+i^2=10{,}25\,\%$; la varianza es ${}^2A-A^2$. A la derecha, media y desviación de los cuatro seguros de Emilia.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-9))

> **Laboratorio interactivo: Una cartera simulada: con semilla, simula mil asegurados y mira el promedio de Z acercarse a la prima única**
>
> Antes de simular, apuesta cuántos de 1 000 asegurados de 35 años morirán dentro de los 20 años de la temporal. El laboratorio sortea la edad de muerte de $N$ asegurados de la SULT con semilla 2026 (mulberry32; «Otra semilla» la cambia), calcula el valor actual $Z$ del seguro elegido (temporal, vitalicio, dotal puro o mixto, a los 35 años, 100 000, 5 %) y dibuja el promedio acumulado de $Z$ contra la prima única con su banda del 95 %, y el histograma de edades de muerte contra lo que la tabla espera. ¿Cuántos mueren en los 20 años con la semilla 2026? ¿A partir de cuántos asegurados el promedio del vitalicio queda siempre dentro del 10 % de la prima? ¿Y el de la temporal, aun con 5 000? ¿Qué ocurre con el mixto?
>
> Cada asegurado muere a una edad sorteada de la SULT (azar con semilla: mulberry32); el valor actual Z de su seguro se calcula con su año de muerte. La línea es el promedio de los primeros N asegurados; la banda es la prima única ± 1,96 desviaciones del promedio (σ/√N). Los mismos asegurados (misma semilla) se usan para los cuatro tipos de seguro.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-lab-5

### Práctica (en la terminal): Calcula Aₓ para todas las edades con NumPy y compárala con `lifecontingencies::Axn` en R

Vas a armar las columnas $D$, $C$ y $M$ de la SULT con tres líneas de NumPy, obtener $A_x$ de todas las edades a la vez, comprobar $A_{35}$ con la definición y con una cartera simulada de 100 000 asegurados con semilla 2026, y después calcular lo mismo en R con el paquete `lifecontingencies`. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado y `act.py` descargado (si ya lo hiciste, sáltate la última línea).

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

1. Guarda este programa como `seguros_de_muerte.py`.

```
# Cap. 7: A_x de todas las edades con NumPy (sin bucles) y comparación con la definición
# Uso: python seguros_de_muerte.py   (escribe a_x_python.csv y seguros_de_muerte.png)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from act import sult, tpx

i = 0.05
v = 1 / (1 + i)
t = sult()                                   # edades 20 a 120: x, lx, dx, qx, px, mu
x = t.x.to_numpy()
D = v ** x * t.lx.to_numpy()                 # D_x = v^x l_x
C = v ** (x + 1) * t.dx.to_numpy()           # C_x = v^(x+1) d_x
M = np.cumsum(C[::-1])[::-1]                 # M_x = C_x + C_(x+1) + ... hasta el final de la tabla
A = M / D                                    # A_x para todas las edades, de una vez

for e in (20, 35, 50, 65, 80, 100):
    print(f"A_{e} = {A[x == e][0]:.6f}")

# la misma cuenta con la definición, para x = 35: suma de v^(k+1) * kp_x * q_(x+k)
k = np.arange(0, 121 - 35)
A35 = np.sum(v ** (k + 1) * tpx(k, 35) * (1 - tpx(1, 35 + k)))
print(f"definición: A_35 = {A35:.6f}  ->  {100000 * A35:,.2f} dólares")

# temporal a 20 años, dotal puro y mixto de Emilia, con los mismos vectores
i35 = int(np.where(x == 35)[0][0])
i55 = int(np.where(x == 55)[0][0])
temporal = (M[i35] - M[i55]) / D[i35]
dotal = D[i55] / D[i35]
print(f"temporal 20 = {temporal:.6f} ({100000 * temporal:,.2f});  dotal 20 = {dotal:.6f};  mixto 20 = {temporal + dotal:.6f}")

# una cartera simulada con semilla: 100 000 asegurados de 35 años
rng = np.random.default_rng(2026)
u = rng.random(100_000)
kp = tpx(np.arange(0, 121 - 35), 35)
K = (kp[1:][None, :] > u[:, None]).sum(axis=1)       # años completos vividos
Z = v ** (K + 1)
print(f"simulado: promedio de Z = {Z.mean():.6f}  (teórico {A35:.6f})")

pd.DataFrame({"x": x, "Ax": A}).to_csv("a_x_python.csv", index=False)
plt.figure(figsize=(7, 4))
plt.plot(x, A, color="tab:blue")
plt.scatter([35, 65], [A[x == 35][0], A[x == 65][0]], color="tab:red", zorder=3)
plt.xlabel("edad x")
plt.ylabel("A_x (vitalicio, 5 %)")
plt.title("Prima única por unidad de suma asegurada")
plt.grid(alpha=0.3)
plt.savefig("seguros_de_muerte.png", dpi=150, bbox_inches="tight")
plt.show()
```

2. Córrelo:

```
python seguros_de_muerte.py
```

3. En R, instala el paquete (una sola vez):

```
Rscript -e "install.packages('lifecontingencies', repos='https://cloud.r-project.org')"
```

4. Guarda este programa como `seguros_de_muerte.R`, en la misma carpeta. Si no tienes R, pégalo en [webR](https://webr.r-wasm.org/latest/) (instala el paquete con `webr::install("lifecontingencies")` y sube el archivo `a_x_python.csv`).

```
# Cap. 7: A_x con lifecontingencies y comparación con el resultado de Python
# Uso: Rscript seguros_de_muerte.R   (necesita a_x_python.csv, que escribe seguros_de_muerte.py)
library(lifecontingencies)
x <- 20:120
lx <- 100000 * exp(-0.00022 * (x - 20) - 2.7e-6 * 1.124^20 * (1.124^(x - 20) - 1) / log(1.124))
tabla <- new("actuarialtable", x = x, lx = lx, interest = 0.05, name = "SULT")

for (e in c(20, 35, 50, 65, 80, 100)) cat("A_", e, " = ", round(Axn(tabla, e), 6), "\n", sep = "")
cat("temporal 20:", round(Axn(tabla, 35, n = 20), 6), " dotal 20:", round(Exn(tabla, 35, 20), 6),
    " mixto 20:", round(AExn(tabla, 35, 20), 6), "\n")
cat("A_35 al 3 %:", round(Axn(tabla, 35, i = 0.03), 6), "\n")

py <- read.csv("a_x_python.csv")
edades <- 20:119                          # hasta 119: en la última edad de la tabla R cierra distinto
ar <- sapply(edades, function(e) Axn(tabla, e))
dif <- abs(ar - py$Ax[py$x %in% edades])
cat("máxima diferencia con Python en", length(edades), "edades:", format(max(dif), digits = 3), "\n")
plot(edades, ar, type = "l", xlab = "edad x", ylab = "A_x", main = "A_x con lifecontingencies")
lines(py$x, py$Ax, col = "red", lty = 2)
```

5. Córrelo:

```
Rscript seguros_de_muerte.R
```

**Qué observar:** que Python da $A_{35}=0{,}096535$ con las columnas $D$, $C$ y $M$ y con la definición (9 653,46 dólares), y la temporal a 20 años $0{,}009397$ (939,68); que $A_x$ crece con la edad, de $0{,}049219$ a los 20 a $0{,}354772$ a los 65 y $0{,}870684$ a los 100, porque cada año que pasa acerca el pago; que R con `Axn`, `Exn` y `AExn` da los mismos valores y la diferencia máxima con Python sobre 100 edades es del orden de $10^{-15}$; que la cartera simulada da $0{,}096223$ contra $0{,}096535$, a $1{,}2$ errores estándar ($0{,}0818/\sqrt{100\,000}=0{,}00026$); y que con `i = 0.03` el vitalicio de 35 años sube a $0{,}230901$.

## Relaciones entre seguros de muerte y de vida, y seguros educacionales

Los seguros no son independientes: unos se arman con otros. Las dos relaciones básicas ya se vieron como casos particulares, y se enuncian ahora juntas.

**Proposición 7.14** (descomposiciones). Para $(x)$ y $n\ge1$:

1. $A_{x:\overline{n}|}=A^1_{x:\overline{n}|}+{}_nE_x$ (el mixto es la temporal más el dotal).
2. $A_x=A^1_{x:\overline{n}|}+{}_nE_x\,A_{x+n}$ (el vitalicio es la temporal más el diferido).

**Demostración · [Proposición 7.14](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-rel).** (1) es la identidad entre las variables $Z_{mixto}=Z_{temporal}+Z_{dotal}$: si la muerte ocurre en los $n$ años solo el primer sumando es distinto de cero, y si no, solo el segundo, y vale $v^n$; se toma esperanza. (2) Se parte la suma [(7.3)](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#eq:mact07-ax) en $k<n$ y $k\ge n$: la primera parte es $A^1_{x:\overline{n}|}$ y la segunda es ${}_{n|}A_x={}_nE_xA_{x+n}$ por [Proposición 7.7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-dif). $\blacksquare$

∎

Con Emilia, a 20 años: $A_{35}=0{,}009397+0{,}087138=0{,}096535$; a 30 años: $0{,}018552+0{,}077983=0{,}096535$ (el diferido a 30 años es $0{,}219810\times0{,}354772$). La temporal crece con el plazo y el diferido decrece, y su suma no cambia.

*Diagrama: **Las dos descomposiciones.** A la izquierda, el mixto como temporal más dotal puro a 20 y a 30 años (37 981,07 y 23 836,25). A la derecha, el vitalicio como temporal más diferido a 20 y 30 años: siempre 9 653,46.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#07-diagrama-10))

Hay una tercera relación, con las rentas, que se demuestra en el [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html): $A_x=1-d\,\ddot a_x$. Para Emilia, $1-0{,}047619\cdot18{,}972774=0{,}096535$. Un seguro y una renta son dos caras de la misma moneda.

El **dotal puro** es el «seguro de vida» en sentido estricto (se cobra si se vive); su opuesto es la temporal, y el mixto mezcla protección y ahorro.

Un **seguro educacional** (*educational insurance*) combina las dos ideas. Lara cumplirá 18 años en 2037 y estudiará cuatro años; la familia quiere que su universidad esté pagada aunque Emilia ya no esté. El seguro paga 10 000 dólares en cada uno de los instantes $t=9$, $10$, $11$ y $12$ años desde hoy (cuando Lara tiene entre 18 y 21), **solo si Emilia murió antes de esa fecha**. Cada pago es un valor actual $v^t\,\mathbf 1\{T_{35}<t\}$, con esperanza $v^t\,{}_tq_{35}=v^t-{}_tE_{35}$: el valor de pagar siempre menos el de pagar si ella vive. Sumando:

$$
10\,000\sum_{t=9}^{12}\bigl(v^t-{}_tE_{35}\bigr)=29{,}29+32{,}24+35{,}19+38{,}16=134{,}88\text{ dólares}.\tag{7.10}
$$

Pagar los 24 000 sin condición costaría 24 000,39 en valor presente; el seguro cuesta el 0,56 % de eso, porque cada pago solo se activa si Emilia murió antes de su fecha, a los 44 a 47 años (probabilidad entre 0,45 % y 0,69 %). Es un seguro de pocos dólares para cubrir una pérdida de decenas de miles.

## Ejercicios

**Ejercicio 7.1** ★☆☆. Emilia compara un dotal puro a 30 años de 100 000 dólares con guardar su valor descontado sin mortalidad. ¿Cuánto cuesta cada uno? ¿Qué papel juega la probabilidad ${}_{30}p_{35}=0{,}950008$?

**Pista.** ${}_{30}E_{35}=v^{30}\,{}_{30}p_{35}$ con $v^{30}=1{,}05^{-30}=0{,}231377$.

**Solución.** El dotal puro cuesta $100\,000\cdot0{,}231377\cdot0{,}950008=21\,981{,}05$ dólares. Sin mortalidad se pagarían $100\,000\cdot0{,}231377=23\,137{,}74$. El dotal es más barato porque solo se paga si Emilia vive: la probabilidad $0{,}950008$ es el «descuento por mortalidad».

**Ejercicio 7.2** ★☆☆. Con $q_{35}=0{,}000391$ y $A_{36}=0{,}101010$, calcula $A_{35}$ con la recurrencia de [Proposición 7.5](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-rec) y compáralo con 0,096535. ¿Qué parte del valor viene del primer año?

**Pista.** $A_{35}=v\,(q_{35}+p_{35}A_{36})$, con $p_{35}=1-q_{35}$.

**Solución.** $A_{35}=0{,}952381\,(0{,}000391+0{,}999609\cdot0{,}101010)=0{,}952381\cdot0{,}101361=0{,}096535$. El primer año aporta solo $v\,q_{35}=0{,}000372$ (37,26 dólares por 100 000): el 0,4 % del valor. El resto, $v\,p_{35}A_{36}$, es el seguro del año siguiente en adelante.

**Ejercicio 7.3** ★☆☆. Ramón Tobar, de 65 años, quiere un seguro de gastos funerarios de 5 000 dólares, vitalicio, pagado de una vez. Con $A_{65}=0{,}354772$, ¿cuánto cuesta? ¿Y para Alicia, de 60 años, con $A_{60}=0{,}290282$?

**Pista.** La prima única es la suma asegurada por $A_x$.

**Solución.** Ramón: $5\,000\cdot0{,}354772=1\,773{,}86$ dólares. Alicia: $5\,000\cdot0{,}290282=1\,451{,}41$. Más edad, más caro, aunque pague lo mismo: el pago está más cerca.

**Ejercicio 7.4** ★★☆. Demuestra que la varianza del valor actual de un dotal puro es $v^{2n}\,{}_np_x\,{}_nq_x$ y calcula la desviación de $100\,000\,Z$ para el dotal a 20 años de Emilia.

**Pista.** $Z=v^n$ con probabilidad ${}_np_x$ y $0$ con ${}_nq_x$: es $v^n$ por una Bernoulli. Usa $\operatorname{Var}(cB)=c^2p(1-p)$.

**Solución.** Si $B=\mathbf 1\{K\ge n\}$ es Bernoulli con $P(B=1)={}_np_x$, entonces $Z=v^nB$ y $\operatorname{Var}(Z)=v^{2n}\,{}_np_x(1-{}_np_x)=v^{2n}\,{}_np_x\,{}_nq_x$. Con $v^{40}=0{,}142046$, ${}_{20}p_{35}=0{,}982818$ y ${}_{20}q_{35}=0{,}017182$: $0{,}142046\cdot0{,}982818\cdot0{,}017182=0{,}002399$. La desviación es $100\,000\sqrt{0{,}002399}=4\,897{,}60$ dólares.

**Ejercicio 7.5** ★★☆. Demuestra que $\bar A^1_{x:\overline{n}|}=(i/\delta)\,A^1_{x:\overline{n}|}$ bajo DUM y compara, para la temporal a 20 años de Emilia, el valor exacto con la aproximación.

**Pista.** Repite la demostración de [Teorema 7.10](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#mact07-dum) sumando solo hasta $n-1$. Los valores exactos están en el texto.

**Solución.** Con $T_x=K+S$, $\bar Z^1=v^{T_x}\mathbf 1\{K<n\}=v^K\,\mathbf 1\{K<n\}\;v^U$, y por independencia $E[\bar Z^1]=E[v^K\mathbf 1\{K<n\}]\,E[v^U]=(1+i)A^1_{x:\overline{n}|}\cdot d/\delta=(i/\delta)A^1_{x:\overline{n}|}$. Con Emilia: exacto $0{,}009627$ y aproximado $1{,}024797\cdot0{,}009397=0{,}009630$, una diferencia del 0,03 %: la tabla de Makeham no es uniforme dentro del año, pero casi.

**Ejercicio 7.6** ★★☆. Con $D_{35}=18\,048{,}67$, $M_{55}=1\,572{,}72$ y $D_{55}=6\,685{,}48$, calcula el diferido a 20 años, ${}_{20|}A_{35}$, de dos maneras: con conmutativos y con el factor ${}_{20}E_{35}\,A_{55}$ (usa $A_{55}=0{,}235244$).

**Pista.** ${}_{m|}A_x=M_{x+m}/D_x$ y ${}_mE_x=D_{x+m}/D_x$.

**Solución.** Con conmutativos: $M_{55}/D_{35}=1\,572{,}72/18\,048{,}67=0{,}087138$. Con el factor: $D_{55}/D_{35}=0{,}370414$ y $0{,}370414\cdot0{,}235244=0{,}087138$. Coinciden: 8 713,78 dólares por 100 000.

**Ejercicio 7.7** ★★★. Demuestra [(7.9)](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html#eq:mact07-mixto): $\operatorname{Var}(Z_{mixto})=\operatorname{Var}(Z_1)+\operatorname{Var}(Z_2)-2A^1_{x:\overline{n}|}\,{}_nE_x$, y verifica con Emilia que da $0{,}000914$. ¿Por qué el mixto es menos variable que sus dos partes?

**Pista.** $\operatorname{Var}(Z_1+Z_2)=\operatorname{Var}Z_1+\operatorname{Var}Z_2+2\operatorname{Cov}(Z_1,Z_2)$ y $Z_1Z_2=0$.

**Solución.** Como $Z_1$ (temporal) es distinto de cero solo si $K<n$ y $Z_2$ (dotal) solo si $K\ge n$, el producto es cero y $\operatorname{Cov}(Z_1,Z_2)=E[Z_1Z_2]-E[Z_1]E[Z_2]=-A^1_{x:\overline{n}|}\,{}_nE_x$, lo que da la fórmula. Con Emilia, $0{,}005477+0{,}002399-2\cdot0{,}009397\cdot0{,}370414=0{,}007876-0{,}006962=0{,}000914$ y la desviación es 3 023,84, menos que 7 400,75 y 4 897,60. La covarianza es negativa porque cuando uno de los dos pagos no ocurre, ocurre el otro: la suma queda casi constante (entre 37 689 y 95 238, con probabilidad casi toda en 37 689).

**Ejercicio 7.8** ★★★. Con Python y `np.random.default_rng(2026)`, simula 100 000 asegurados de 35 años y calcula el promedio y la desviación de $Z$ para el vitalicio y la temporal a 20 años. Compara el error relativo del promedio en cada caso con $\sigma/(A\sqrt N)$ y explica por qué la temporal se estima peor que el vitalicio.

**Pista.** Como en la práctica: $K$ = número de $k\ge1$ con ${}_kp_{35}>u$, y $Z=v^{K+1}$ (vitalicio) o $Z=v^{K+1}\mathbf 1\{K<20\}$ (temporal).

**Solución.** Con la semilla 2026: vitalicio, promedio $0{,}096223$ (teórico $0{,}096535$) y desviación $0{,}081328$; temporal, promedio $0{,}009123$ (teórico $0{,}009397$) y desviación $0{,}072975$ (teórica $0{,}074007$). El error relativo teórico del promedio con $N=100\,000$ es $0{,}27\,\%$ para el vitalicio y $2{,}49\,\%$ para la temporal: la desviación de la temporal es 7,9 veces su media (la del vitalicio, 0,85), y el error relativo vale $(\sigma/A)/\sqrt N$. La temporal es un evento raro (1,7 %), y estimar la media de un evento raro con una muestra exige muchas más observaciones. Con $N=1\,000$ serían 24,9 % (temporal) y 2,7 % (vitalicio).

## Con la IA

### Prompt para la IA: Revisa mi cálculo de una prima única

```
Te paso un seguro de vida: el tipo, la edad, el plazo, la suma asegurada, la tasa técnica, la tabla de mortalidad y mi resultado. Dime, en orden: qué variable aleatoria $Z$ define el pago y cuándo vale cero; si mi fórmula del VAA suma sobre los años correctos; cómo comprobarlo con una segunda ruta (recurrencia, conmutativos o mixto = temporal + dotal); qué cambia si el pago es en el momento de la muerte y cuánto vale $i/\delta$ con mi tasa; y qué dice la desviación estándar de $Z$ sobre el riesgo de la póliza. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame la prima única con una cartera

```
Con un seguro temporal a 20 años de 100 000 para una persona de 35 años y tasa técnica del 5 %, explícame con una analogía y con números por qué la prima única es la media de una variable que casi siempre vale cero, qué pasa con el promedio de $N$ asegurados cuando $N$ crece y por qué en la práctica la aseguradora no cobra solo la media.
```

## La idea clave

El pago de un seguro de vida es una variable aleatoria $Z=b_{K+1}v^{K+1}$: el valor actual del beneficio, que depende del año $K+1$ en que muere la persona. Su esperanza es el valor actual actuarial, $E[Z]=\sum b_{k+1}v^{k+1}{}_kp_xq_{x+k}$, y es la prima única. Elegir el seguro (temporal, vitalicio, dotal puro, mixto, diferido, de capital variable) es elegir $b_{k+1}$ y qué años cuentan. Con la SULT al 5 %, la temporal a 20 años de Emilia cuesta 939,68 dólares y el vitalicio 9 653,46. Si el pago es en el momento de la muerte, $\bar A=(i/\delta)A$ bajo distribución uniforme de muertes, un recargo del 2,48 % con 5 %. Las funciones conmutativas $D$, $C$, $M$ y $N$ convierten la suma en un cociente, y la varianza sale del segundo momento ${}^2A$, que es $A$ con la tasa $2i+i^2$: el vitalicio de Emilia tiene una desviación de 8 181,40, el 85 % de su precio.

*El valor de un seguro es la esperanza del valor actual de un pago cuyo momento es aleatorio.*

## Pruébate

### Pruébate

- **¿Qué es $Z$ en un seguro de vida?**
  Respuesta: El valor actual del pago, $Z=b_{K+1}v^{K+1}$, una variable aleatoria porque el año de la muerte lo es; su esperanza es la prima única.
- **¿Por qué la temporal de Emilia vale solo 939,68 si paga 100 000?**
  Respuesta: Porque con probabilidad 98,28 % no paga nada (llega viva a los 55) y lo que paga se descuenta: el precio es probabilidad de pagar por valor del pago.
- **¿Qué relaciona al mixto con la temporal?**
  Respuesta: $A_{x:\overline{n}|}=A^1_{x:\overline{n}|}+{}_nE_x$: el mixto es la temporal más el dotal puro.
- **¿Qué es ${}_nE_x$?**
  Respuesta: El factor de descuento actuarial $v^n\,{}_np_x$: lo que vale hoy 1 dólar que se pagará dentro de $n$ años si la persona vive.
- **¿Cuánto cuesta el diferido en función de $A_{x+m}$?**
  Respuesta: ${}_{m|}A_x={}_mE_x\,A_{x+m}$: se llega vivo a $x+m$ y ahí empieza un vitalicio.
- **¿Por qué $\bar A=(i/\delta)A$ bajo DUM?**
  Respuesta: Porque $T=K+S$ con $U$ uniforme e independiente, $E[v^U]=d/\delta$ y $E[v^K]=(1+i)A$, y $(1+i)d=i$.
- **¿Qué calculan los conmutativos?**
  Respuesta: Columnas que se arman una vez: $D_x=v^xl_x$, $C_x=v^{x+1}d_x$ y sus sumas hacia atrás $N_x$ y $M_x$; cada seguro es un cociente, por ejemplo $A_x=M_x/D_x$.
- **¿Cómo se calcula ${}^2A$?**
  Respuesta: Como $A$ con la tasa $i'=2i+i^2$ (el factor $v^2$ en lugar de $v$), y la varianza es ${}^2A-A^2$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué cubre y qué excluye en la práctica una póliza de desgravamen hipotecario (período de carencia, preexistencias, suicidio) y quién paga su prima?
   Pista: busca «seguro de desgravamen hipotecario condiciones generales exclusiones» y «credit life insurance exclusions».
2. ¿Qué es un seguro de vida universal o *unit linked* y en qué se parece a un mixto?
   Pista: busca «universal life insurance» y «unit-linked insurance» y mira cómo se separa ahorro de riesgo.
3. ¿Cómo se fija el límite de la tasa técnica que puede usar una aseguradora y quién lo vigila?
   Pista: busca «tasa de interés técnica máxima seguros de vida regulación» y «maximum valuation interest rate».
4. ¿Qué es un seguro de vida con participación en utilidades (*participating* o *with-profits*) y cómo cambia el cálculo de la prima?
   Pista: busca «participating life insurance dividends» y «with-profits policy».
5. ¿Qué es la regla de Simpson y por qué basta con 10 puntos por año para calcular la integral exacta de $\bar A_x$ en el laboratorio 3?
   Pista: busca «Simpson's rule numerical integration error» y compara con 2 y con 50 puntos por año.

## Para saber más

### Para saber más

- [Actuarial present value](https://en.wikipedia.org/wiki/Actuarial_present_value) · el valor actual actuarial y sus fórmulas, en inglés
- [Life insurance](https://en.wikipedia.org/wiki/Life_insurance) · tipos de seguro y su historia, en inglés
- [Term life insurance](https://en.wikipedia.org/wiki/Term_life_insurance) · el seguro temporal, en inglés
- [Whole life insurance](https://en.wikipedia.org/wiki/Whole_life_insurance) · el seguro vitalicio, en inglés
- [Endowment policy](https://en.wikipedia.org/wiki/Endowment_policy) · el seguro mixto o dotal, en inglés
- [Credit life insurance](https://en.wikipedia.org/wiki/Credit_life_insurance) · el seguro de desgravamen, en inglés
- [Seguro de vida](https://es.wikipedia.org/wiki/Seguro_de_vida) · el concepto, en español
- [lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete de la práctica, en CRAN (Comprehensive R Archive Network, el repositorio oficial de paquetes de R)
- [Introducción a lifecontingencies](https://cran.r-project.org/web/packages/lifecontingencies/vignettes/an_introduction_to_lifecontingencies_package.pdf) · el manual del paquete, de libre acceso, en inglés
- [lifecontingencies en GitHub](https://github.com/spedygiorgio/lifecontingencies) · el código fuente del paquete
- [pymort en PyPI](https://pypi.org/project/pymort/) · lectura de las tablas de la SOA desde Python
