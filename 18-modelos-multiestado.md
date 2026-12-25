---
titulo: "Modelos multiestado: morbilidad, invalidez y las ecuaciones de Thiele y Kolmogorov"
curso: "Matemática actuarial"
posicion: "Capítulo 18 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Modelos multiestado: morbilidad, invalidez y las ecuaciones de Thiele y Kolmogorov

*El 1 de marzo de 2028, además de su temporal, Emilia Tobar contrata una cobertura de invalidez: **12 000 dólares al año** mientras esté inválida, hasta los 65, y una prima continua que paga solo mientras esté sana. Hasta aquí una persona estaba viva o muerta; ahora puede estar **sana, inválida o muerta**, y puede volver de la invalidez. El capítulo dibuja ese grafo de estados, escribe sus fuerzas de transición, resuelve las ecuaciones de Kolmogorov (a los 65 años, Emilia está sana con probabilidad 0,8183, inválida con 0,1301 y muerta con 0,0516) y calcula la prima: **278,18 dólares al año** con recuperación y **368,00** sin ella, un 32,29 % más. La reserva depende del estado: si Emilia se invalida a los 45 años, la reserva de su póliza salta de 1 788,14 a 103 983,81 dólares, un salto de 102 195,67 que la ecuación de Thiele para varios estados explica. El capítulo cierra con la caducidad como un estado más, que deja en la cartera a los peores riesgos, y con la estimación de las fuerzas a partir de datos.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta el [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html) una persona estaba viva o muerta. El [cap. 17](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html) agregó causas de salida que compiten (muerte, invalidez, caducidad), pero sin regreso. Los **modelos multiestado** (*multi-state models*) quitan esa restricción: una persona está en un estado de una lista y puede pasar de uno a otro, incluso volver. Con ellos se valoran la invalidez, las rentas de salud y el cuidado de largo plazo, y se ve por qué la reserva depende del estado del asegurado. La muerte sigue la **SULT** (*Standard Ultimate Life Table*) del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html), con $i=5\,\%$; la reserva de una vida es del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html) y aquí se generaliza.

**Observación 18.1** (El caso de Emilia). **Emilia Tobar** (35 años el 1-3-2028, **Seguros Ejemplo**) contrata, además de su temporal del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html), una **cobertura de invalidez**: la aseguradora le paga **12 000 dólares al año** (de forma continua) mientras esté inválida, hasta que cumpla 65 años; a cambio, ella paga una **prima nivelada continua** mientras esté sana, también hasta los 65. Los estados son **sano (0)**, **inválido (1)** y **muerto (2)**. La muerte sigue la SULT; la invalidez es la del [cap. 17](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html). Todo en dólares.

## Del modelo vivo-muerto a varios estados: grafos de transición

La tabla de mortalidad es el caso más simple: dos estados y una flecha, de **vivo** a **muerto**, con fuerza $\mu_x$. Un **grafo de transición** (*transition graph*) dibuja cada estado como un círculo y cada paso posible como una flecha rotulada con su fuerza. Al agregar estados y flechas cambia lo que se puede preguntar.

> **Imagínalo así.** Un edificio con pisos. En vivo-muerto el único movimiento es bajar al sótano, sin vuelta. Los riesgos que compiten agregan varias salidas del edificio, también sin vuelta. Un modelo multiestado tiene pisos intermedios: se puede pasar de «sano» a «inválido» y regresar, y cada piso paga o cobra distinto.

*Diagrama: **De la tabla de mortalidad a los modelos multiestado.** a) Vivo y muerto: una flecha, la tabla de los caps. 4 a 10. b) Riesgos que compiten: un estado de partida y varias salidas finales, sin regreso (cap. 17). c) Sano, inválido y muerto con recuperación: hay flechas en los dos sentidos entre sano e inválido; es el modelo de este capítulo. d) El mismo con un cuarto estado, caducado, al que solo se llega desde sano (sección 7).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-1))

Un estado es **absorbente** (*absorbing*) si de él no se sale: muerto lo es; caducado también. La diferencia con el cap. 17 es la flecha de regreso: allí la columna $l_x$ solo baja; aquí hay que llevar la cuenta de cuántas personas hay en *cada* estado.

Se pide además la **propiedad de Markov** (*Markov property*): dado el estado actual, el futuro no depende de cómo se llegó a él. Excluye, por ejemplo, que la probabilidad de recuperarse dependa de cuántos años lleva inválida la persona; para eso están los modelos *semi-Markov* (ver «Para investigar»).

## La cadena de Markov a tiempo continuo no homogénea: fuerzas de transición μᵢⱼ(x) (la teoría está en Procesos estocásticos, cap. 9)

La teoría está en [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/09-markov-en-tiempo-continuo.html); aquí las fuerzas dependen de la **edad**, no del tiempo en el estado, y por eso la cadena es **no homogénea** (*non-homogeneous*): el generador cambia con la edad $x+t$.

**Definición 18.2** (probabilidad de transición y fuerza de transición). Sea $S(x)$ el estado de una persona de edad $x$. La **probabilidad de transición** (*transition probability*) es ${}_tp^{ij}_x=P\bigl(S(x+t)=j\mid S(x)=i\bigr)$. La **fuerza de transición** (*transition intensity*) de $i$ a $j$, con $i\ne j$, es

$$
\mu^{ij}_x=\lim_{h\to0^+}\frac{{}_hp^{ij}_x}{h}.\tag{18.1}
$$

Para $h$ pequeño, ${}_hp^{ij}_x\approx\mu^{ij}_x\,h$: la probabilidad de pasar de $i$ a $j$ en un instante breve. La **fuerza total de salida** de $i$ es $\mu^{i\cdot}_x=\sum_{j\ne i}\mu^{ij}_x$.

La propiedad de Markov da la regla de composición, la **ecuación de Chapman-Kolmogorov** (*Chapman-Kolmogorov equation*): para llegar de $i$ a $j$ en $t+h$ años hay que estar en algún estado $k$ al cabo de $t$ y de ahí pasar a $j$ en $h$ años:

$$
{}_{t+h}p^{ij}_x=\sum_k{}_tp^{ik}_x\;{}_hp^{kj}_{x+t}.\tag{18.2}
$$

**Las fuerzas de Emilia.** Con tres estados hay seis flechas posibles y la cobertura usa cuatro:

- invalidez, de sano a inválido: $\mu^{01}_x=0{,}0004+0{,}0000034674\,e^{0{,}138\,x}$;
- recuperación, de inválido a sano: $\mu^{10}=0{,}05$, constante (en el modelo sin recuperación, $\mu^{10}=0$);
- muerte de un sano: $\mu^{02}_x$ es la fuerza de la SULT, $A+Bc^x$ del [cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html);
- muerte de un inválido: $\mu^{12}_x=1{,}5\,\mu^{02}_x$, porque un inválido tiene mayor mortalidad.

No hay flecha de muerto a nada. A los 35 años, $\mu^{01}=0{,}000834$, más del doble de la mortalidad de un sano ($0{,}000382$); a los 65 llega a $0{,}027666$ contra $0{,}005605$: la invalidez crece como una exponencial de pendiente $0{,}138$ por año de edad, más rápido que la mortalidad. La $\mu^{01}$ iguala a la recuperación ($0{,}05$) a los 69,34 años.

*Diagrama: **El modelo de Emilia con sus fuerzas a los 35 años.** Arriba, la invalidez (0,000834) y la recuperación (0,05); abajo, la muerte desde sano (0,000382, la SULT) y desde inválido (0,000572, una vez y media). La tabla da las tres fuerzas que dependen de la edad a los 35, 45, 55 y 65 años.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-2))

> **Laboratorio interactivo: Grafo de estados: activa o desactiva la recuperación y mira las probabilidades de cada estado en el tiempo**
>
> Dibuja el grafo de Emilia con sus fuerzas a la edad que elijas (de 35 a 95) y, al lado, las probabilidades de estar en cada estado, apiladas, en los años que siguen a los 35. Con el selector se quita la recuperación, con el deslizador se cambia su fuerza de 0 a 0,20, y con el otro selector se agrega el cuarto estado, caducado (4 % anual). El caso inicial es el de Emilia: a los 30 años de la contratación, sana 81,83 %, inválida 13,01 % y muerta 5,16 %. ¿Cuánto resta la recuperación a los inválidos a los 65? ¿Qué flecha se engrosa más al subir la edad dibujada? ¿Cuántos sanos quedan a los 65 si la caducidad es del 4 % anual?
>
> Cadena de Markov en tiempo continuo: μ₀₁(x) = 0,0004 + 0,0000034674 e^0,138x, μ₀₂(x) = la SULT (Makeham), μ₁₂(x) = 1,5 μ₀₂(x), μ₁₀ constante. Las probabilidades salen de las ecuaciones de Kolmogorov resueltas con Runge-Kutta de cuarto orden (paso de 0,1 años), empezando sana a los 35.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-lab-1

## Las ecuaciones de Kolmogorov hacia adelante y su solución numérica (demostración)

Las fuerzas son lo que se conoce; las probabilidades son lo que se quiere. Las **ecuaciones de Kolmogorov hacia adelante** (*Kolmogorov forward equations*) las ligan.

**Teorema 18.3** (Kolmogorov hacia adelante). Si las fuerzas $\mu^{kj}_y$ son continuas en la edad $y$, las probabilidades de transición cumplen, para cada par $i,j$,

$$
\frac{\partial}{\partial t}\,{}_tp^{ij}_x=\sum_{k\ne j}{}_tp^{ik}_x\,\mu^{kj}_{x+t}\;-\;{}_tp^{ij}_x\,\mu^{j\cdot}_{x+t},\qquad {}_0p^{ij}_x=\delta_{ij}.\tag{18.3}
$$

En forma matricial, $\partial_t P=P\,Q(x+t)$, con $P$ la matriz de probabilidades y $Q$ el **generador** (*generator*), de elementos $\mu^{kj}$ fuera de la diagonal y $-\mu^{k\cdot}$ en la diagonal. Cada fila de $Q$ suma cero.

**Demostración · [Teorema 18.3](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#mact18-kolm).** Se parte de la ecuación de Chapman-Kolmogorov [(18.2)](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#eq:mact18-ck) con el último tramo, el corto: ${}_{t+h}p^{ij}_x=\sum_k{}_tp^{ik}_x\,{}_hp^{kj}_{x+t}$. Para $h$ pequeño, ${}_hp^{kj}_{x+t}=\mu^{kj}_{x+t}\,h+o(h)$ si $k\ne j$, por la definición de fuerza; y la probabilidad de seguir en $j$ es ${}_hp^{jj}_{x+t}=1-\mu^{j\cdot}_{x+t}\,h+o(h)$, porque lo que no sale se queda. Se sustituye y se separa el término $k=j$:

$$
{}_{t+h}p^{ij}_x={}_tp^{ij}_x\bigl(1-\mu^{j\cdot}_{x+t}h\bigr)+\sum_{k\ne j}{}_tp^{ik}_x\,\mu^{kj}_{x+t}\,h+o(h).
$$

Se resta ${}_tp^{ij}_x$, se divide entre $h$ y se hace $h\to0^+$: queda [(18.3)](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#eq:mact18-kolm). La suma de las probabilidades de una fila se conserva: $\sum_j\partial_t\,{}_tp^{ij}_x=\sum_k{}_tp^{ik}_x\sum_j Q_{kj}=0$, porque cada fila de $Q$ suma cero, y como al inicio vale 1, vale 1 siempre. $\blacksquare$

∎

**Las ecuaciones de Emilia.** Con $p_0,p_1,p_2$ las probabilidades de estar sana, inválida y muerta, desde sana a los 35:

$$
\begin{aligned}
p_0'&=-(\mu^{01}+\mu^{02})\,p_0+\mu^{10}\,p_1,\\
p_1'&=\mu^{01}\,p_0-(\mu^{10}+\mu^{12})\,p_1,\\
p_2'&=\mu^{02}\,p_0+\mu^{12}\,p_1.
\end{aligned}\tag{18.4}
$$

Cada una es un balance de lo que entra y sale de un estado (figura, con las cifras de los 55 años).

*Diagrama: **Kolmogorov como balance de flujos, a los 55 años.** De los sanos (0,943725), salen por año 0,008638 (a inválido y a muerto) y entran 0,001947 de los inválidos que se recuperan; el estado sano cambia $-0{,}006691$. El inválido (0,038933) gana 0,006851 y pierde 0,002057: cambia $+0{,}004794$. El muerto solo gana, 0,001897. La suma de los tres cambios es cero.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-3))

Un detalle que confunde: la probabilidad de **seguir** sana sin haber dejado nunca el estado 0 es ${}_t\bar p^{\,00}_x=\exp\bigl(-\int_0^t\mu^{0\cdot}_{x+s}\,ds\bigr)$ (la *permanencia*), pero la de **estar** sana en $t$ es ${}_tp^{00}_x$, que cuenta también a los que se invalidaron y volvieron. Sin recuperación son iguales (0,772812 a los 30 años: la «tabla asociada» del cap. 17); con recuperación ${}_{30}p^{00}_{35}=0{,}818327$, y la diferencia, 0,045515, son los que se invalidaron y se recuperaron.

**Solución numérica.** Con una fuerza como $e^{0{,}138x}$ no hay fórmula cerrada; las ecuaciones se resuelven paso a paso. El **método de Euler** (*Euler method*) avanza con la pendiente del inicio de cada paso: $p_{k+1}=p_k+h\,p_kQ(x+t_k)$. El de **Runge-Kutta de cuarto orden** (*Runge-Kutta 4*, RK4) promedia cuatro pendientes por paso. Los dos conservan la suma de las probabilidades, porque cada pendiente que usan tiene suma cero; lo que cambia es el error. Para $p_{01}(30)$, cuyo valor casi exacto es $0{,}13011699$:

| paso $h$ (años) | Euler | error de Euler | RK4: error |
|---|---|---|---|
| 10 | 0,08178778 | $-4{,}83\cdot10^{-2}$ | $+9{,}45\cdot10^{-4}$ |
| 2 | 0,12116152 | $-8{,}96\cdot10^{-3}$ | $+1{,}40\cdot10^{-6}$ |
| 1 | 0,12571834 | $-4{,}40\cdot10^{-3}$ | $+8{,}45\cdot10^{-8}$ |
| 0,25 | 0,12903275 | $-1{,}08\cdot10^{-3}$ | $+3{,}20\cdot10^{-10}$ |
| 0,1 | 0,12968455 | $-4{,}32\cdot10^{-4}$ | $+8{,}18\cdot10^{-12}$ |

Dividir el paso entre dos divide el error de Euler entre dos (**orden 1**) y el de RK4 entre dieciséis (**orden 4**). Con $h=1$ año RK4 ya acierta siete decimales; Euler necesitaría más de un millón de pasos. La teoría está en [Ecuaciones diferenciales](https://aaramirez.github.io/mate-ecuaciones-diferenciales/temario.html) y [Análisis numérico](https://aaramirez.github.io/mate-analisis-numerico/temario.html) (temarios).

*Diagrama: **Euler y Runge-Kutta 4 contra la solución casi exacta.** A la izquierda, la probabilidad de estar inválida según la edad: la solución casi exacta (verde) y las de Euler con pasos de 10, 5 y 2 años, que se acercan. A la derecha, el error a los 30 años contra el paso, con escala logarítmica en los dos ejes: Euler baja con pendiente 1 y RK4 con pendiente 4.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-4))

> **Laboratorio interactivo: Kolmogorov paso a paso: reduce el paso de Euler y mira converger las probabilidades a la solución exacta**
>
> Elige el método (Euler o Runge-Kutta 4), el paso $h$ de 10 a 0,1 años y si hay recuperación; el laboratorio resuelve las ecuaciones de Kolmogorov de Emilia y dibuja a la izquierda la probabilidad de estar inválida con la solución casi exacta y los puntos del método, y a la derecha el error de $p_{01}(30)$ contra $h$ en escala logarítmica. Empieza con Euler y $h=10$: da 0,0818 en vez de 0,1301. ¿Cuántas veces baja el error de Euler al dividir el paso entre 2? ¿Y el de RK4? ¿Con qué paso baja el error de Euler de $10^{-3}$, y el de RK4 de $10^{-6}$?
>
> Se resuelve p′(t) = p(t) Q(35 + t) con p(0) = (1, 0, 0). Euler: p_k+1 = p_k + h f(t_k, p_k). Runge-Kutta 4: promedia cuatro pendientes por paso. El error es p₀₁(30) del método menos el casi exacto; a la derecha, los siete pasos de la lista para cada método.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-lab-2

## El modelo sano-inválido-muerto con y sin recuperación

Con las cuatro fuerzas del caso de Emilia, resolver [(18.4)](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#eq:mact18-emilia-kolm) da la probabilidad de cada estado a lo largo de los 30 años de la cobertura:

Con recuperación:

| años desde los 35 | sana | inválida | muerta |
|---|---|---|---|
| 10 | 0,983944 | 0,010790 | 0,005266 |
| 20 | 0,943725 | 0,038933 | 0,017342 |
| 30 | 0,818327 | 0,130117 | 0,051556 |

Sin recuperación:

| años desde los 35 | sana | inválida | muerta |
|---|---|---|---|
| 10 | 0,981548 | 0,013184 | 0,005268 |
| 20 | 0,930631 | 0,051979 | 0,017390 |
| 30 | 0,772812 | 0,175096 | 0,052093 |

A los 65 años Emilia está sana con probabilidad 81,83 % si hay recuperación y 77,28 % si no. La probabilidad de haber estado **alguna vez** inválida antes de los 65 es $0{,}181503$, con o sin recuperación. La de morir casi no cambia (5,16 % y 5,21 %); lo que cambia son los inválidos: 4,50 puntos más sin recuperación. Las vivas, $p_0+p_1=0{,}948444$, quedan por debajo de la supervivencia de la SULT, ${}_{30}p_{35}=0{,}950008$, porque los inválidos mueren a 1,5 veces la tasa.

*Diagrama: **Probabilidad de estar inválida (izquierda) y de haber muerto (derecha), con y sin recuperación.** A los 65 años, 13,01 % de inválidas con recuperación y 17,51 % sin ella (el área sombreada son los inválidos que la recuperación devuelve a sano); la probabilidad de muerte es 5,16 % frente a 5,21 %: casi la misma.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-5))

El **modelo sin recuperación** es el del [cap. 17](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html): con $\mu^{10}=0$ la invalidez es una salida más del estado sano y ${}_tp^{00}=\exp(-\int(\mu^{01}+\mu^{02}))$; la diferencia es que aquí el inválido sigue en la cuenta, cobra la renta y puede morir. El **modelo con recuperación** es el realista para invalideces temporales.

## Valores actuariales de beneficios por estado: rentas de invalidez y seguros de cuidado de largo plazo

Cada estado paga o cobra algo. Si en el estado $j$ se paga una renta continua $b_j$ por año, el **valor actual actuarial** (VAA, *expected present value*) de ese beneficio para una persona que hoy está en el estado $i$ es la suma, en cada instante, del pago por la probabilidad de estar en $j$ y por el factor de descuento. Con $v=1/(1+i)$,

$$
\bar a^{ij}_{x:\overline{n}|}=\int_0^n v^t\,{}_tp^{ij}_x\,dt,\qquad \operatorname{VAA}=\sum_j b_j\,\bar a^{ij}_{x:\overline{n}|}.\tag{18.5}
$$

Las integrales $\bar a^{ij}$ se obtienen agregando a cada ecuación de Kolmogorov una más, $\frac{d}{dt}\bar a(t)=v^t\,p(t)$. Un pago único $b_{kj}$ al pasar de $k$ a $j$ (por ejemplo, al diagnóstico de una enfermedad grave) vale $\int_0^n v^t\,{}_tp^{ik}\,\mu^{kj}\,b_{kj}\,dt$.

**La cobertura de Emilia.** La renta es $b_1=12\,000$ al año mientras esté inválida; la prima $\bar P$ es continua mientras esté sana, de modo que el principio de equivalencia del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) dice

$$
\bar P\;\bar a^{00}_{35:\overline{30}|}=12\,000\;\bar a^{01}_{35:\overline{30}|}\quad\Longrightarrow\quad \bar P=12\,000\,\frac{\bar a^{01}}{\bar a^{00}}.\tag{18.6}
$$

Con recuperación, $\bar a^{00}=15{,}245782$ y $\bar a^{01}=0{,}353421$, de modo que el VAA de la renta es $12\,000\times0{,}353421=4\,241{,}05$ dólares y la prima es **$\bar P=278{,}18$ dólares al año** (23,18 al mes). Sin recuperación, $\bar a^{00}=15{,}134440$ y $\bar a^{01}=0{,}464129$: el VAA de la renta es 5 569,54 y la prima es **368,00**, un **32,29 % más**. Las tres integrales suman $15{,}753637=(1-v^{30})/\delta$, porque las tres probabilidades suman uno.

*Diagrama: **Una trayectoria posible de Emilia.** Mientras está sana (verde) paga la prima de 278,18 al año; mientras está inválida (rojo) deja de pagar y cobra la renta de 12 000 al año; se invalida a los 47, se recupera a los 50, se vuelve a invalidar a los 58 y llega a los 65. Debajo, la probabilidad de cada estado a los 45, 55 y 65 años: la prima y la renta valen lo que valen porque la probabilidad de cada camino es la que da Kolmogorov.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-6))

La prima depende de las dos fuerzas que se supongan. Con $\mu^{10}$ en las filas y un multiplicador de $\mu^{01}$ en las columnas, la prima anual de la renta de 12 000 de los 35 a los 65 es:

| $\mu^{10}$ | $\mu^{01}\times0{,}5$ | $\times1$ | $\times1{,}5$ | $\times2$ |
|---|---|---|---|---|
| 0 | 185,23 | 368,00 | 548,37 | 726,36 |
| 0,025 | 159,73 | 317,32 | 472,80 | 626,23 |
| 0,05 | 140,02 | 278,18 | 414,52 | 549,09 |
| 0,10 | 111,85 | 222,29 | 331,36 | 439,10 |
| 0,20 | 79,37 | 157,87 | 235,53 | 312,36 |

Duplicar la invalidez casi duplica la prima (549,09 frente a 278,18); subir la recuperación del 5 % al 10 % la baja un 20 %. Con plazo de 20 años (de 35 a 55) la prima es 131,19 con recuperación y 165,71 sin ella.

> **Laboratorio interactivo: Renta de invalidez: mueve la fuerza de invalidez y la de recuperación y mira el valor del beneficio y la prima**
>
> Con los deslizadores se mueve el multiplicador de la fuerza de invalidez $\mu^{01}$ (0,5 a 2), la fuerza de recuperación $\mu^{10}$ (0 a 0,20), la renta (6 000 a 24 000) y la edad de contratación (25 a 55, con la cobertura hasta los 65). El laboratorio resuelve Kolmogorov y los valores actuales con RK4 y dibuja a la izquierda la prima contra la recuperación para tres multiplicadores y para el valor elegido, y a la derecha la probabilidad de estar inválido con y sin recuperación. El caso inicial es el de Emilia: renta de 12 000 desde los 35, $\bar P=278{,}18$ con recuperación y 368,00 sin ella. ¿Cuánto sube la prima al duplicar la invalidez con recuperación de 0,05? ¿Qué recuperación hace que la prima baje a la mitad de la de 368,00?
>
> Prima continua de equivalencia mientras esté sana: P̄ ā₀₀ = renta · ā₀₁, con ā₀ⱼ = ∫ v^t ₜp₀ⱼ dt hasta los 65 (i = 5 %), las probabilidades de Kolmogorov por Runge-Kutta 4 y la renta pagada en cada instante en que está inválida.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-lab-3

**Cuidado de largo plazo.** El seguro de **cuidado de largo plazo** (*long-term care*, LTC) paga una renta mientras la persona no puede valerse por sí misma: es el mismo modelo con otras edades, sana a los 65 y renta mientras esté en el estado inválido (dependiente), hasta la muerte. Las fuerzas de este capítulo miden invalidez laboral, no dependencia; con ellas a los 65 en adelante, la prima única de 24 000 al año sería 103 854,43, porque $\mu^{01}$ llega a 0,43 por año a los 85. Para el ejemplo se supone la fuerza de dependencia igual a la cuarta parte de $\mu^{01}$. Entonces una renta de **24 000 dólares al año** para una persona sana de 65 años tiene prima única de **45 067,74** con recuperación y **53 648,71** sin ella (+19,04 %), o una prima nivelada hasta los 85 de 2 671,29 y 3 299,43 al año. Las coberturas reales agregan un **período de espera** (*elimination period*) y definen el estado por la incapacidad para actividades de la vida diaria (ver «Para investigar»).

## Reservas por estado y las ecuaciones de Thiele para varios estados (demostración)

La reserva de una póliza con varios estados depende de en cuál esté la persona. Es lo que le toca apartar a la aseguradora en cada instante, por póliza vigente.

**Definición 18.4** (reserva por estado). Sea $b_i$ la tasa de pago por año del beneficio mientras la persona está en el estado $i$ (positiva si el asegurador paga, negativa si cobra, como la prima), $b_{ij}$ un pago único al pasar de $i$ a $j$ y $T$ el final del contrato. La **reserva del estado $i$** (*reserve in state $i$*) en el instante $t$ es el VAA en $t$ de los pagos futuros, dado que en $t$ la persona está en $i$:

$$
{}_tV^{(i)}=E\Bigl[\textstyle\int_t^Te^{-\delta(s-t)}\,dB(s)\;\Big|\;S(x+t)=i\Bigr],\qquad {}_TV^{(i)}=0,\tag{18.7}
$$

con $B(s)$ lo acumulado de $b_i$ y de los $b_{ij}$ hasta $s$.

En la cobertura de Emilia, $b_0=-\bar P$ (el asegurador cobra), $b_1=12\,000$, $b_{ij}=0$, y la reserva de muerto es 0. Por la propiedad de Markov, la reserva de la póliza *solo depende del estado actual*, no del camino.

**Teorema 18.5** (ecuaciones de Thiele para varios estados). Si la reserva ${}_tV^{(i)}$ es derivable, cumple

$$
\frac{d}{dt}\,{}_tV^{(i)}=\delta\,{}_tV^{(i)}-b_i-\sum_{j\ne i}\mu^{ij}_{x+t}\bigl(b_{ij}+{}_tV^{(j)}-{}_tV^{(i)}\bigr),\qquad {}_TV^{(i)}=0.\tag{18.8}
$$

**Demostración · [Teorema 18.5](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#mact18-thiele).** Se miran los $h$ años siguientes a $t$ desde el estado $i$ y se condiciona en lo que pasa en ellos, hasta $o(h)$. Con probabilidad $\mu^{ij}_{x+t}\,h$ la persona pasa a $j$: cobra $b_{ij}$ y llega a $t+h$ con reserva ${}_{t+h}V^{(j)}$. Con probabilidad $1-\mu^{i\cdot}_{x+t}\,h$ no se mueve y llega con ${}_{t+h}V^{(i)}$. Mientras tanto se paga $b_i\,h$. Se descuenta lo que llega en $t+h$ con $e^{-\delta h}$:

$$
{}_tV^{(i)}=b_i\,h+e^{-\delta h}\Bigl[\bigl(1-\mu^{i\cdot}h\bigr){}_{t+h}V^{(i)}+\sum_{j\ne i}\mu^{ij}h\bigl(b_{ij}+{}_{t+h}V^{(j)}\bigr)\Bigr]+o(h).
$$

Se desarrolla $e^{-\delta h}=1-\delta h+o(h)$ y ${}_{t+h}V^{(i)}={}_tV^{(i)}+h\,\tfrac{d}{dt}{}_tV^{(i)}+o(h)$, se agrupa lo que multiplica a $h$, se pasa ${}_tV^{(i)}$ al otro lado, se divide entre $h$ y se hace $h\to0^+$. Queda $\tfrac{d}{dt}{}_tV^{(i)}=\delta\,{}_tV^{(i)}-b_i-\sum_{j\ne i}\mu^{ij}\bigl(b_{ij}+{}_tV^{(j)}-{}_tV^{(i)}\bigr)$, porque $\mu^{i\cdot}{}_tV^{(i)}$ del término «no se mueve» se combina con el $\sum_j\mu^{ij}{}_tV^{(i)}$. $\blacksquare$

∎

Para Emilia, con $b_{ij}=0$ y reserva cero de muerto, las dos ecuaciones son

$$
\begin{aligned}
\tfrac{d}{dt}V^{(0)}&=\delta V^{(0)}+\bar P-\mu^{01}\bigl(V^{(1)}-V^{(0)}\bigr)+\mu^{02}V^{(0)},\\
\tfrac{d}{dt}V^{(1)}&=\delta V^{(1)}-12\,000-\mu^{10}\bigl(V^{(0)}-V^{(1)}\bigr)+\mu^{12}V^{(1)},
\end{aligned}\tag{18.9}
$$

con $V^{(0)}(30)=V^{(1)}(30)=0$ (a los 65 acaba la cobertura), integradas **hacia atrás**. La prima $\bar P$ es la que hace $V^{(0)}(0)=0$; como las ecuaciones son lineales en $\bar P$, basta resolver dos veces. Cada una se lee como la de una vida del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html); lo nuevo es el término de cada transición posible: su fuerza por el **salto** $V^{(j)}-V^{(i)}$.

*Diagrama: **Thiele a los 45 años, estado por estado.** La reserva del sano (1 788,14) cambia $+149{,}50$ por año: interés 87,24, prima 278,18, menos 217,24 por el riesgo de saltar a inválido ($\mu^{01}\times102\,195{,}67$) y más 1,32 de la muerte. La del inválido (103 983,81) cambia $-1\,701{,}44$: interés 5 073,39, menos la renta de 12 000, más 5 109,78 de la recuperación y 115,39 de la muerte.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-8))

Resueltas con RK4 y paso de 0,05, las reservas por póliza vigente son:

| edad | $V^{(0)}$ (sano) | $V^{(1)}$ (inválido) | salto $V^{(1)}-V^{(0)}$ |
|---|---|---|---|
| 35 | 0,00 | 114 678,47 | 114 678,47 |
| 40 | 929,81 | 110 678,46 | 109 748,64 |
| 45 | 1 788,14 | 103 983,81 | 102 195,67 |
| 55 | 2 087,75 | 75 303,06 | 73 215,32 |
| 60 | 833,01 | 46 767,50 | 45 934,49 |
| 64 | −124,88 | 11 378,44 | 11 503,32 |

Tres lecturas. **Primera**: la reserva del sano es pequeña (máximo 2 342,53 a los 51,39 años) y la del inválido es enorme: quien ya cobra tiene por delante el valor de la renta que falta hasta los 65. **Segunda**: al invalidarse a los 45, la reserva de la póliza pasa de 1 788,14 a 103 983,81; ese salto de **102 195,67** es el costo de la transición y lo cubre la prima de riesgo, $\mu^{01}_{45}\times102\,195{,}67=217{,}24$ dólares por año por póliza sana (217 240 al año en 1 000 pólizas de sanos de 45 años). **Tercera**: la reserva del sano se vuelve **negativa** después de los 62 años y medio (mínimo $-124{,}88$ a los 64), como la del desgravamen del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html): ya pagó casi toda la prima y la renta que falta vale menos que las primas por cobrar. La regulación de reservas de cada país suele pedir que no se tomen reservas negativas por póliza; consulta la tuya.

La solución de Thiele es la prospectiva: a los 45, $12\,000\,\bar a^{01}-\bar P\,\bar a^{00}$ con las integrales de 20 años desde (45) sano da 1 788,1385, y desde (45) inválido, 103 983,8062. Sin recuperación, $V^{(1)}(35)=186\,315{,}08$ (la renta de 12 000 con solo la mortalidad $\mu^{12}$) y $V^{(0)}(45)=1\,977{,}52$. Y con paso grande los errores se acumulan al integrar hacia atrás:

| paso | Euler: $V^{(1)}(35)$ | RK4: $V^{(1)}(35)$ |
|---|---|---|
| 5 | 119 284,19 | 114 662,60 |
| 1 | 115 652,66 | 114 678,45 |
| 0,1 | 114 776,44 | 114 678,47 |

*Diagrama: **Reservas de la cobertura de Emilia.** A la izquierda, la del inválido (roja, de 114 678,47 a 0 a los 65) y la del sano (verde, casi pegada al cero); a los 45 años la transición de sano a inválido hace saltar la reserva de la póliza 102 195,67. A la derecha, el zoom de la del sano: máximo de 2 342,53 a los 51 años y zona negativa al final.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-7))

> **Laboratorio interactivo: Thiele en varios estados: mira la reserva del sano y la del inválido; provoca una transición y mira saltar la reserva**
>
> El laboratorio resuelve las dos ecuaciones de Thiele hacia atrás con Euler o RK4 y el paso que elijas, calcula la prima que deja $V^{(0)}(35)=0$ y dibuja arriba las dos reservas y, en azul, la trayectoria de la póliza de una persona; abajo, el zoom de la reserva del sano. Elige el momento $t$ y pulsa «Se invalida», «Se recupera» o «Muere»: la línea salta al estado nuevo y la lectura da el tamaño del salto. El caso inicial es Emilia, que se invalida a los 45: el salto es de 102 195,67. ¿Cuánto salta la reserva si se recupera a los 50? ¿Y si muere sana a los 45? ¿Cuánto cambia $V^{(1)}(35)$ con Euler de paso 1?
>
> Thiele: dV⁽⁰⁾/dt = δV⁽⁰⁾ + P̄ − μ₀₁(V⁽¹⁾ − V⁽⁰⁾) + μ₀₂ V⁽⁰⁾; dV⁽¹⁾/dt = δV⁽¹⁾ − 12 000 − μ₁₀(V⁽⁰⁾ − V⁽¹⁾) + μ₁₂ V⁽¹⁾, con V(65) = 0 en los dos estados, integradas hacia atrás. La prima P̄ es la que hace V⁽⁰⁾(35) = 0. Al cambiar de estado, la reserva de la póliza salta a la del estado nuevo; al morir, a 0.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-lab-4

### Práctica (en la terminal): Resuelve las ecuaciones de Kolmogorov y de Thiele del modelo sano-inválido-muerto con scipy.integrate.solve_ivp y calcula la prima de una renta de invalidez

Vas a resolver en Python las probabilidades de estar sana, inválida y muerta desde los 35 con las fuerzas del capítulo, con y sin recuperación, integrar a la vez los valores actuales $\bar a^{0j}$, calcular la prima continua de la renta de invalidez de 12 000 y las reservas por estado con Thiele hacia atrás. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado y `act.py` descargado (si ya lo hiciste, sáltate las dos últimas líneas).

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

1. Guarda este programa como `multiestado.py`.

```
# Cap. 18: Kolmogorov y Thiele del modelo sano-inválido-muerto (SULT, 5 %), con scipy.integrate.solve_ivp
# Uso: python multiestado.py   (escribe multiestado_probabilidades.png y multiestado_reservas.png)
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from act import mu                      # fuerza de mortalidad de Makeham (SULT)

i = 0.05
delta = np.log(1 + i)
x0, n = 35, 30                          # Emilia a los 35; la cobertura termina a los 65
renta = 12_000                          # dólares al año mientras esté inválida

def mu01(x):                            # sano -> inválido
    return 0.0004 + 0.0000034674 * np.exp(0.138 * x)

def mu12(x):                            # inválido -> muerto
    return 1.5 * mu(x)

def kolmogorov(rec):
    """Probabilidades p00, p01, p02 desde los 35 (sana) y valores actuales a_ij = integral de v^t p0j dt."""
    def f(t, y):
        x = x0 + t
        p0, p1, p2 = y[:3]
        v = np.exp(-delta * t)
        return [-(mu01(x) + mu(x)) * p0 + rec * p1,
                mu01(x) * p0 - (rec + mu12(x)) * p1,
                mu(x) * p0 + mu12(x) * p1,
                v * p0, v * p1, v * p2]
    return solve_ivp(f, [0, n], [1, 0, 0, 0, 0, 0], rtol=1e-10, atol=1e-12, dense_output=True)

def thiele(rec, P):
    """Reservas V0 (sano) y V1 (inválido), integradas hacia atrás desde V(65) = 0."""
    def f(t, V):
        x = x0 + t
        v0, v1 = V
        return [delta * v0 + P - mu01(x) * (v1 - v0) + mu(x) * v0,
                delta * v1 - renta - rec * (v0 - v1) + mu12(x) * v1]
    return solve_ivp(f, [n, 0], [0, 0], rtol=1e-10, atol=1e-10, dense_output=True)

prima = {}
for rec in (0.05, 0.0):
    s = kolmogorov(rec)
    p = s.sol(n)[:3]
    a00, a01, a02 = s.y[3:, -1]
    prima[rec] = renta * a01 / a00      # prima continua de equivalencia: P * a00 = renta * a01
    print(f"recuperación {rec}: a los 65, sana {p[0]:.4f}, inválida {p[1]:.4f}, muerta {p[2]:.4f} (suman {p.sum():.4f})")
    print(f"   a00 = {a00:.4f}, a01 = {a01:.4f}; VAA de la renta = {renta * a01:,.2f}; prima anual = {prima[rec]:,.2f}")
print(f"Sin recuperación la prima sube {100 * (prima[0.0] / prima[0.05] - 1):.2f} %")

print("\nPrima según la recuperación (renta de 12 000 desde los 35 hasta los 65):")
for rec in (0.0, 0.025, 0.05, 0.10, 0.20):
    s = kolmogorov(rec)
    a00, a01 = s.y[3, -1], s.y[4, -1]
    print(f"   mu10 = {rec:5.3f}: prima = {renta * a01 / a00:8.2f}")

rec = 0.05
th = thiele(rec, prima[rec])
print("\nReservas con recuperación (V0 sano, V1 inválido) por póliza vigente:")
for t in (0, 10, 20, 29):
    v0, v1 = th.sol(t)
    print(f"   edad {x0 + t}: V0 = {v0:10.2f}   V1 = {v1:12.2f}   salto V1 - V0 = {v1 - v0:12.2f}")

ts = np.linspace(0, n, 301)
s = kolmogorov(rec)
plt.figure(figsize=(7, 4))
plt.stackplot(x0 + ts, *[s.sol(ts)[k] for k in range(3)], labels=["sano", "inválido", "muerto"])
plt.xlabel("edad"); plt.ylabel("probabilidad"); plt.legend(loc="center left"); plt.title("Emilia, sana a los 35 (con recuperación)")
plt.tight_layout(); plt.savefig("multiestado_probabilidades.png", dpi=150)

plt.figure(figsize=(7, 4))
plt.plot(x0 + ts, [th.sol(t)[1] for t in ts], label="inválido, V1")
plt.plot(x0 + ts, [th.sol(t)[0] for t in ts], label="sano, V0")
plt.xlabel("edad"); plt.ylabel("reserva (US$)"); plt.legend(); plt.grid(alpha=0.3)
plt.title("Reserva por estado de la renta de invalidez")
plt.tight_layout(); plt.savefig("multiestado_reservas.png", dpi=150)
plt.show()
```

2. Córrelo:

```
python multiestado.py
```

3. Lo esencial en R con `deSolve` (el paquete corre también en webR, https://webr.r-wasm.org/latest/; instálalo con `install.packages("deSolve")`). Guarda este programa como `multiestado.R`:

```
# Cap. 18: Kolmogorov del modelo sano-inválido-muerto con deSolve (SULT, 5 %)
library(deSolve)
i <- 0.05; delta <- log(1 + i); x0 <- 35; n <- 30; renta <- 12000
mu   <- function(x) 0.00022 + 2.7e-6 * 1.124^x          # SULT (Makeham)
mu01 <- function(x) 0.0004 + 0.0000034674 * exp(0.138 * x)
mu12 <- function(x) 1.5 * mu(x)

kolm <- function(rec) {
  f <- function(t, y, parms) {
    x <- x0 + t; v <- exp(-delta * t)
    list(c(-(mu01(x) + mu(x)) * y[1] + rec * y[2],
           mu01(x) * y[1] - (rec + mu12(x)) * y[2],
           mu(x) * y[1] + mu12(x) * y[2],
           v * y[1], v * y[2], v * y[3]))
  }
  ode(y = c(1, 0, 0, 0, 0, 0), times = seq(0, n, by = 0.05), func = f, parms = NULL, method = "lsoda", rtol = 1e-10, atol = 1e-12)
}
for (rec in c(0.05, 0)) {
  s <- kolm(rec); u <- s[nrow(s), ]
  cat("recuperación", rec, ": sana", round(u[2], 4), "inválida", round(u[3], 4), "muerta", round(u[4], 4),
      "| prima anual =", round(renta * u[6] / u[5], 2), "\n")
}
```

```
Rscript multiestado.R
```

**Qué observar:** que a los 65 años Emilia está sana con probabilidad 0,8183, inválida 0,1301 y muerta 0,0516 con recuperación (suman 1), y 0,7728, 0,1751 y 0,0521 sin ella; que la prima anual es **278,18** con recuperación (VAA de la renta 4 241,05) y **368,00** sin ella, un 32,29 % más, y baja a 157,87 si la recuperación sube a 0,20; que las reservas por póliza son $V^{(0)}=0$ y $V^{(1)}=114\,678{,}47$ a los 35, 1 788,14 y 103 983,81 a los 45 (salto de 102 195,67) y $-124{,}88$ y 11 378,44 a los 64: la del sano se vuelve negativa; y que el programa de R da las mismas probabilidades y primas.

## La caducidad como un estado más y la selección que deja en la cartera

La **caducidad** (*lapse*) es la salida del contrato sin que ocurra el riesgo. En el cap. 17 era un decremento con tasas al final del año; aquí es un **estado**, **caducado** (3), absorbente, al que solo se llega desde sano (quien cobra una renta de invalidez no suele caducar). El estado nuevo no paga ni cobra.

Con una caducidad constante del 4 % anual de los sanos (fuerza $-\ln0{,}96=0{,}040822$), a los 30 años la cartera vigente (sanos más inválidos) es el 29,39 % de la inicial, y los caducados son **0,682901**. La prima de equivalencia **baja** a **230,64** (frente a 278,18, un 17,09 % menos): la caducidad saca a los sanos antes de la edad de mayor invalidez, y como la prima nivelada se cobra más en los años baratos, la aseguradora gana. Es un precio que se *apoya* en la caducidad, como la temporal de Emilia en el cap. 17. Esa ganancia desaparece si los que caducan no son al azar.

*Diagrama: **La selección que deja la caducidad.** A la izquierda, la fracción de la clase de alto riesgo entre los sanos que siguen: parte de 50 % y sube a 65,0 % a los 10 años, 77,2 % a los 20 y 85,0 % a los 30. A la derecha, la prima del grupo: 275,73 sin caducidad, 218,97 con caducidad uniforme del 5 % y 272,22 con caducidad selectiva (8 % y 2 %).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-9))

**Selección.** Un grupo tiene a mitades dos clases de sanos: de **bajo riesgo** (invalidez ×0,5) y de **alto riesgo** (×1,5). Los de bajo riesgo caducan el 8 % anual; los de alto riesgo, el 2 %. Entre los sanos que siguen, la proporción de alto riesgo es 57,72 % a los 5 años, 65,04 % a los 10, 77,23 % a los 20 y 85,05 % a los 30. Con **caducidad uniforme** del 5 % la prima del grupo sería **218,97**; con la selectiva es **272,22**, un 24,32 % más: quien tarifó con la uniforme queda corto un **19,56 %**. La caducidad deja de ayudar cuando se va primero el sano: *la cartera que se queda es peor que la que entró*.

La lección: la caducidad no es solo «cuántos se van» sino **quién se va**, y para saberlo hay que separar a los asegurados por riesgo, con estados o clases distintos.

## Estimación de las fuerzas de transición con datos: exposición por estado y máxima verosimilitud

Las fuerzas del capítulo salen de datos. Si se sigue a cada persona y se anota cuándo cambia de estado, lo que se tiene son dos cantidades por cada tipo de transición $i\to j$ y cada banda de edad: la **exposición** $R_i$ (*exposure*), los **años-persona** que pasan en el estado $i$, y el **número de saltos** $N_{ij}$.

**Proposición 18.6** (estimador de máxima verosimilitud de una fuerza constante). Si en una banda de edad cada fuerza $\mu^{ij}$ es constante, la verosimilitud del seguimiento completo se separa en un factor por cada tipo de transición, $\prod_{i\ne j}(\mu^{ij})^{N_{ij}}\,e^{-\mu^{ij}R_i}$, y cada factor es la verosimilitud de una fuerza constante con $N_{ij}$ saltos y $R_i$ años de exposición. Por eso el estimador de máxima verosimilitud es el del teorema del [cap. 15](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html), con $D=N_{ij}$ y $E=R_i$:

$$
\hat\mu^{ij}=\frac{N_{ij}}{R_i},\qquad \widehat{\operatorname{Var}}\bigl(\hat\mu^{ij}\bigr)=\frac{N_{ij}}{R_i^{\,2}}.\tag{18.10}
$$

**Demostración · [Proposición 18.6](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#mact18-mv).** Una persona que está $r$ años en $i$ antes de saltar a $j$ aporta a la verosimilitud la densidad de permanecer $r$ años, $\exp(-\mu^{i\cdot}r)$, por la fuerza del salto, $\mu^{ij}$; una que no ha saltado al final aporta solo $\exp(-\mu^{i\cdot}r)$. Lo propio de varios estados está en el exponente: como $\mu^{i\cdot}=\sum_{j\ne i}\mu^{ij}$, el tiempo $r$ pasado en $i$ resta a cada flecha que sale de $i$, y al multiplicar sobre las personas queda $\prod_{i\ne j}(\mu^{ij})^{N_{ij}}\exp(-\mu^{ij}R_i)$, con $R_i$ la suma de los tiempos pasados en $i$. Cada flecha $i\to j$ aparece en un solo factor, que depende solo de $\mu^{ij}$: se maximizan por separado. Cada una es la verosimilitud del [cap. 15](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html), $\mu^{D}e^{-\mu E}$, cuyo máximo es $D/E$ y cuya varianza estimada es $D/E^2$. $\blacksquare$

∎

Un intervalo aproximado del 95 % es $\hat\mu\pm1{,}96\,\hat\mu/\sqrt{N_{ij}}$: lo que importa es el **número de eventos**, no el de personas. Se simularon 20 000 vidas sanas a los 35 con las fuerzas del capítulo (semilla 2026, paso 0,02 años): 570 039,2 años-persona de sanos y 20 769,6 de inválidos, con 3 708 invalidaciones, 1 037 recuperaciones, 912 muertes de sanos y 81 de inválidos. En tres bandas de 10 años:

| banda | años-persona de sanos | invalidaciones | $\hat\mu^{01}$ (± intervalo del 95 %) | $\mu^{01}$ verdadera de la banda |
|---|---|---|---|---|
| 35 a 45 | 198 446,1 | 256 | 0,001290 ± 0,000158 | 0,001334 |
| 45 a 55 | 193 194,1 | 821 | 0,004250 ± 0,000291 | 0,004103 |
| 55 a 65 | 178 399,0 | 2 631 | 0,014748 ± 0,000564 | 0,014956 |

La recuperación sale $\hat\mu^{10}=1\,037/20\,769{,}6=0{,}04993\pm0{,}00304$, con 0,05 dentro del intervalo; la mortalidad de los inválidos, con 81 muertes, es mucho más incierta ($\hat\mu^{12}$ sale 1,3977 veces la $\mu^{02}$ contra 1,5 verdadero). Dos lecciones. **Primera**: con bandas anchas de 10 años y fuerza constante, la prima sale 315,67 aun con la fuerza verdadera promediada por banda (contra 278,18, un sesgo del 13,5 %), porque la invalidez crece exponencialmente dentro de la banda; con un modelo log-lineal ajustado por Poisson a las edades de a un año, sale 277,80, a 0,14 % de la verdadera. **Segunda**: con pocos datos la fuerza se suaviza o se gradúa, como en el [cap. 15](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html); en R, `msm` y `mstate` ajustan modelos multiestado.

*Diagrama: **De las trayectorias a las fuerzas.** Datos por persona, exposición por estado, conteo de saltos, $\hat\mu=N/R$ con su intervalo, suavizado y, con las fuerzas, Kolmogorov y Thiele. A la derecha, con 20 000 vidas simuladas, la fuerza de invalidez estimada por banda con su intervalo frente a la verdadera, y la recuperación estimada, 0,0499, con intervalo que contiene al 0,05.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-diagrama-10))

> **Laboratorio interactivo: Simulación de trayectorias: con semilla, simula mil vidas en la cadena y compara las frecuencias con las ecuaciones**
>
> Cada vida parte sana a los 35 y se simula con paso de 0,05 años usando las fuerzas del capítulo (azar con semilla 2026 y botón «Otra semilla»). Se dibuja la proporción de vidas en cada estado contra la solución de Kolmogorov y, al tiempo que elijas, una barra por estado con la probabilidad teórica y una banda de ± 2 errores estándar. La lectura calcula $\hat\mu^{10}$ y $\hat\mu^{01}$ con lo simulado. El caso inicial, mil vidas y semilla 2026: a los 65 años quedan 812 sanas, 136 inválidas y 52 muertas (Kolmogorov: 81,83 %, 13,01 % y 5,16 %) y $\hat\mu^{10}=59/1\,181{,}05=0{,}0500$. ¿Qué pasa con el error con 100 vidas y con 3 000? ¿Cae dentro de la banda la barra de cada estado? ¿Cuánto mide la banda de los inválidos con 100 y con 3 000 vidas?
>
> Cada vida parte sana a los 35 y se simula con paso de 0,05 años: en cada paso sale de su estado con probabilidad 1 − exp(−Σ μ·dt) y elige destino en proporción a las fuerzas. Azar con mulberry32, semilla inicial 2026. Debajo, la estimación de máxima verosimilitud de las fuerzas con lo simulado: μ̂ = saltos / años-persona.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#18-lab-5

> **En la práctica.** **Dónde vive esto.** Los seguros de **invalidez** (*disability income*), de **enfermedades graves** (*critical illness*) y de **cuidado de largo plazo** se valoran con cadenas de Markov como esta: el software actuarial de proyección del mercado (Prophet, de FIS, *Fidelity National Information Services*; AXIS, de Moody's; MG-ALFA y RAFM, de Milliman) proyecta cada póliza por estados, con fuerzas que salen de tablas de invalidez y recuperación de las asociaciones actuariales. En R, `msm` y `mstate` ajustan las fuerzas a los datos; en Python, `scipy.integrate` resuelve las ecuaciones. La administración de las pólizas, con su estado (vigente, en reclamación, caducada), está en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

## Ejercicios

**Ejercicio 18.1** ★☆☆. Demuestra que en el modelo sin recuperación la probabilidad de seguir sana es ${}_tp^{00}_x=\exp\bigl(-\int_0^t(\mu^{01}_{x+s}+\mu^{02}_{x+s})\,ds\bigr)$, y calcula el valor para Emilia a los 30 años, junto con el de la probabilidad de estar sana con recuperación de 0,05.

**Pista.** Con $\mu^{10}=0$ la primera ecuación de [(18.4)](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#eq:mact18-emilia-kolm) queda $p_0'=-(\mu^{01}+\mu^{02})p_0$, con $p_0(0)=1$.

**Solución.** Es de variables separables: $p_0'/p_0=-(\mu^{01}+\mu^{02})$, se integra y $p_0(0)=1$ da la exponencial. A los 30 años vale **0,772812**. Con recuperación no hay fórmula así, porque $\mu^{10}p_1$ devuelve probabilidad al estado sano; la solución numérica es **0,818327**.

**Ejercicio 18.2** ★★☆. Calcula con el laboratorio 3 o con la práctica la prima de la renta de Emilia con plazo de 20 años (de 35 a 55), con y sin recuperación. ¿Por qué es menos de la mitad de la de 30 años?

**Pista.** Cambia $n=20$ en el programa; la invalidez es mucho más probable en los últimos años del plazo.

**Solución.** Con 20 años la prima es **131,19** con recuperación y **165,71** sin ella (+26,31 %), contra 278,18 y 368,00 a 30 años. Los 10 años que se quitan (de los 55 a los 65) son los de más invalidez, con $\mu^{01}$ de 0,0073 a 0,0277, y por eso la prima es el 47 % de la de 30 años.

**Ejercicio 18.3** ★★☆. Demuestra que el método de Euler conserva la suma de las probabilidades de [(18.4)](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html#eq:mact18-emilia-kolm), y calcula, con el laboratorio 2, el error de $p_{01}(30)$ con $h=1$ y $h=0{,}5$ y su cociente.

**Pista.** Mira que cada fila de $Q$ suma cero, y por tanto $\sum_j(pQ)_j=0$ para cualquier vector $p$.

**Solución.** Un paso es $p_{k+1}=p_k+h\,p_kQ$ y la suma de $p_kQ$ es cero, de modo que la suma de $p_{k+1}$ es la de $p_k$. Los errores son $-4{,}40\cdot10^{-3}$ con $h=1$ y $-2{,}18\cdot10^{-3}$ con $h=0{,}5$: cociente 2,02, porque el error de Euler es proporcional al paso.

**Ejercicio 18.4** ★★☆. Comprueba la reserva a los 45 años con la fórmula prospectiva: calcula $12\,000\,\bar a^{01}-\bar P\,\bar a^{00}$ con las integrales de 20 años desde (45) sano y compáralo con la de Thiele; haz lo mismo con la del inválido a los 45.

**Pista.** Resuelve Kolmogorov y los valores actuales desde 45 años con $n=20$ y partiendo de sano (estado 0) o de inválido (estado 1); con prima 278,18.

**Solución.** Desde (45) sano, $12\,000\,\bar a^{01}-278{,}18\,\bar a^{00}=1\,788{,}14$, igual que Thiele, y desde (45) inválido, $12\,000\,\bar a^{11}-\bar P\,\bar a^{10}=103\,983{,}81$, también igual a Thiele.

**Ejercicio 18.5** ★★★. Demuestra que, sin recuperación, la reserva del inválido es $V^{(1)}(t)=12\,000\,\bar a_{x+t:\overline{n-t}|}$ calculada con la fuerza de mortalidad $\mu^{12}$ (una renta vitalicia temporal de inválido), y comprueba el valor de $V^{(1)}(35)=186\,315{,}08$.

**Pista.** Con $\mu^{10}=0$ el inválido solo puede morir, y la ecuación de $V^{(1)}$ no incluye a $V^{(0)}$.

**Solución.** La ecuación es $\tfrac{d}{dt}V^{(1)}=\delta V^{(1)}-12\,000+\mu^{12}V^{(1)}$, con $V^{(1)}(30)=0$: la de una renta continua de 12 000 con la fuerza $\mu^{12}$, cuya solución es $12\,000\int_0^{30-t}e^{-\delta s}\exp\bigl(-\int_0^s\mu^{12}_{x+t+u}du\bigr)ds$. Para $t=0$ la integral numérica da $186\,315{,}08$.

**Ejercicio 18.6** ★★★. Con los 1 037 saltos de inválido a sano y los 20 769,6 años-persona del capítulo, calcula $\hat\mu^{10}$ y su intervalo del 95 %. ¿Cuántos saltos, y cuántos años-persona de inválidos, harían falta para un intervalo de ± 0,001?

**Pista.** El semiancho del intervalo es $1{,}96\,\hat\mu/\sqrt N$; despeja $N$ y divide entre $\mu$ para los años-persona.

**Solución.** $\hat\mu^{10}=1\,037/20\,769{,}6=0{,}04993$ y el semiancho es $1{,}96\sqrt{1\,037}/20\,769{,}6=0{,}00304$. Para ± 0,001 hace falta $\sqrt N=1{,}96\cdot0{,}05/0{,}001=98$, es decir, $N=9\,604$ saltos (9,26 veces más), que con $\mu^{10}=0{,}05$ son unos 192 000 años-persona de inválidos.

**Ejercicio 18.7** ★★★. Explica por qué una caducidad constante del 4 % anual de los sanos baja la prima de Emilia de 278,18 a 230,64 (un 17,09 %), y qué pasaría con ese efecto si los que caducan fueran los de menor riesgo.

**Pista.** Compara cómo cambia $\bar a^{00}$ y $\bar a^{01}$ con la caducidad, y recuerda que la prima es el cociente.

**Solución.** Con la caducidad, $\bar a^{00}$ baja de 15,245782 a 10,182247 (−33 %) y $\bar a^{01}$ baja de 0,353421 a 0,195700 (−45 %): la renta se concentra en los últimos años, cuando ya se fue parte de la cartera, y las primas se cobran desde el principio, con casi todos presentes; el numerador baja más y el cociente baja. A los 30 años queda el 29,39 % de la cartera (sanos 24,41 % más inválidos 4,98 %). Si se van los de menor riesgo, la cartera restante es peor: con las clases de la sección 7 la prima sube 24,32 % y la tarifa sin selección queda 19,56 % corta.

## Con la IA

### Prompt para la IA: Revisa mi modelo multiestado

```
Te paso un grafo de transición con sus estados, las fuerzas $\mu^{ij}_x$ de cada flecha, el beneficio por estado, la tasa técnica y el plazo. Dime si cada fila del generador suma cero, qué estados son absorbentes, si la propiedad de Markov es razonable o hace falta un modelo semi-Markov, las ecuaciones de Kolmogorov y de Thiele con mis fuerzas y la condición final de cada estado, y qué debo comprobar (probabilidades que suman 1, reserva inicial cero con la prima de equivalencia, Euler y RK4 que coinciden con paso chico).
```

### Prompt para la IA: Explícame Thiele con salto

```
Con una cobertura de invalidez de una persona de 35 años (prima mientras está sana, renta mientras está inválida), explícame con una analogía y con números por qué la reserva salta al pasar de sano a inválido y por qué la del sano se vuelve negativa al final del plazo.
```

## La idea clave

En un modelo **multiestado** una persona está en un estado (sano, inválido, muerto, caducado) y pasa de uno a otro con **fuerzas de transición** $\mu^{ij}_x$ que dependen de la edad. Las **ecuaciones de Kolmogorov hacia adelante** dan la probabilidad de cada estado: sube por lo que entra y baja por lo que sale, y se resuelve con Euler o Runge-Kutta. El principio de equivalencia da la prima de una renta de invalidez, $\bar P=12\,000\,\bar a^{01}/\bar a^{00}$: 278,18 dólares al año con recuperación y 368,00 sin ella. Las **reservas dependen del estado** y cumplen las **ecuaciones de Thiele**, que se integran hacia atrás; al invalidarse a los 45, la de Emilia salta de 1 788,14 a 103 983,81. La **caducidad** es un estado más, y lo que importa es quién se va; las fuerzas se **estiman** como saltos entre años-persona.

*Con varios estados, cada uno tiene su reserva, y Thiele dice cómo cambia cada una y cuánto salta en cada transición.*

## Pruébate

### Pruébate

- **¿Qué distingue un modelo multiestado de uno de decrementos múltiples?**
  Respuesta: Que se puede volver (de inválido a sano); por eso hay que llevar la cuenta de cuántas personas hay en cada estado.
- **¿Qué es la fuerza de transición $\mu^{ij}_x$?**
  Respuesta: El límite de ${}_hp^{ij}_x/h$ cuando $h\to0$: para $h$ pequeño, ${}_hp^{ij}_x\approx\mu^{ij}_xh$.
- **¿Qué dicen las ecuaciones de Kolmogorov hacia adelante?**
  Respuesta: Que la probabilidad de un estado sube por lo que entra desde los otros y baja por lo que sale; en forma matricial, $\partial_tP=PQ$.
- **¿Por qué las probabilidades suman 1 en todo momento?**
  Respuesta: Porque cada fila del generador suma cero: lo que sale de un estado entra a otro.
- **¿Qué orden de error tienen Euler y RK4?**
  Respuesta: Orden 1 y orden 4: al dividir el paso entre 2, el error de Euler baja a la mitad y el de RK4 a la dieciseisava parte.
- **¿Cómo se calcula la prima de la renta de invalidez de Emilia?**
  Respuesta: Por equivalencia, $\bar P\,\bar a^{00}=12\,000\,\bar a^{01}$: 278,18 con recuperación y 368,00 sin ella.
- **¿Qué es el salto de reserva en una transición?**
  Respuesta: La diferencia $V^{(j)}-V^{(i)}$ (más el pago único, si lo hay): lo que debe apartar de más la aseguradora al ocurrir el cambio.
- **¿Cómo se estima una fuerza constante?**
  Respuesta: Con $\hat\mu^{ij}=N_{ij}/R_i$, saltos entre años-persona en $i$; su varianza estimada es $N_{ij}/R_i^2$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un modelo semi-Markov y en qué se diferencia de uno de Markov para la recuperación de una invalidez?
   Pista: busca «semi-Markov multi-state model disability insurance».
2. ¿Qué es el período de espera (*elimination period*) de un seguro de invalidez y cómo se agrega a un modelo así?
   Pista: busca «disability income insurance deferred period actuarial model».
3. ¿Cómo se define el estado «dependiente» en un seguro de cuidado de largo plazo y qué son las actividades de la vida diaria?
   Pista: busca «long-term care insurance activities of daily living trigger».
4. ¿Qué garantiza que las ecuaciones de Kolmogorov con fuerzas continuas tienen una única solución?
   Pista: busca «Picard-Lindelöf theorem».

## Para saber más

### Para saber más

- [Kolmogorov equations](https://en.wikipedia.org/wiki/Kolmogorov_equations) · las ecuaciones hacia adelante y hacia atrás, en inglés
- [Continuous-time Markov chain](https://en.wikipedia.org/wiki/Continuous-time_Markov_chain) · la cadena de Markov a tiempo continuo y su generador, en inglés
- [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) · la función de SciPy de la práctica, en inglés
- [deSolve](https://cran.r-project.org/package=deSolve) · el paquete de R para ecuaciones diferenciales, en CRAN (Comprehensive R Archive Network)
- [msm](https://cran.r-project.org/package=msm) · modelos multiestado de Markov a tiempo continuo ajustados a datos, en CRAN
