---
titulo: "Tablas de decrementos múltiples: muerte, invalidez y caída de cartera"
curso: "Matemática actuarial"
posicion: "Capítulo 17 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Tablas de decrementos múltiples: muerte, invalidez y caída de cartera

*La temporal de Emilia se calculó en el capítulo 9 como si la única forma de dejar la póliza fuera morir, y dio **72,15 dólares** al año. Pero una póliza real se pierde por varias puertas: la muerte, la invalidez y, sobre todo, la **caducidad** (*lapse*): con las tasas de este capítulo, de 100 000 pólizas iguales emitidas a los 35 años, a los 55 siguen en vigor **37 302**, **58 981** caducaron, **2 792** salieron por invalidez y solo **925** por muerte. Las causas **compiten**: la primera que ocurre manda. Este capítulo construye la tabla de decrementos múltiples, demuestra que las **fuerzas se suman y las probabilidades no**, enseña a pasar de las tablas de cada causa por separado a la tabla conjunta, y calcula qué le pasa a la prima de Emilia: baja a **64,16** si la caducidad no devuelve nada (para la prima se usan solo la muerte y la caducidad; con la invalidez como salida sin pago daría 63,72) y vuelve a **72,15** si el rescate es igual a la reserva.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta aquí una póliza terminaba de una sola manera: con la muerte del asegurado (o con el vencimiento). El [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) fijó la prima de Emilia con esa hipótesis y el [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html) calculó su reserva. Pero la causa más frecuente de salida no es la muerte: es que el cliente **deja de pagar**. Y hay otras, como quedar inválido. Cuando varias causas pueden terminar la póliza y solo una lo hace, el modelo de un solo fin ya no alcanza. Este capítulo lo extiende, con [variables aleatorias](https://aaramirez.github.io/mate-probabilidad/05-variables-aleatorias.html) y probabilidad condicional; la versión con estados y recuperación de una invalidez es el [cap. 18](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html).

**Observación 17.1** (El caso de Emilia). Emilia Tobar (ficticia) contrata el **1 de marzo de 2028**, a los 35 años, una temporal a 20 años de 100 000 dólares en Seguros Ejemplo; con la SULT (*Standard Ultimate Life Table*) y el 5 % de tasa técnica su prima sin caducidad es **72,15 dólares** al año (cap. 9). Ahora se agregan las demás puertas de salida. La **muerte** sigue la SULT. La **invalidez** usa la fuerza $\mu^{(i)}_x=0{,}0004+0{,}0000034674\,e^{0{,}138x}$ (en el [cap. 18](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html) se llama $\mu^{01}_x$), sin recuperación: aquí es solo una salida. La **caducidad** ocurre al final de cada año de póliza, cuando se vence la prima siguiente: 10 % de las pólizas el año 1, 8 % el 2, 6 % el 3, 5 % el 4 y 4 % del 5 al 19.

## Causas de salida que compiten: la vida futura y la causa como pareja aleatoria $(T, J)$

> **Imagínalo así.** Una sala de espera tiene tres puertas y se cierra cuando la primera persona sale. Importa **cuándo** se cierra y **por cuál puerta** salió. Si alguien sale por la puerta A, ya no puede salir por la B: las puertas compiten por la misma persona. Una póliza es la sala: se cierra por muerte, por invalidez o porque el cliente deja de pagar.

Para describirlo se necesita más que un tiempo: se necesita la pareja (tiempo, causa).

**Definición 17.2** (causa de salida y pareja (T, J)). Una póliza de una persona de edad $x$ puede terminar por una de $m$ **causas de salida** o **decrementos** (*causes of decrement*), numeradas $j=1,\dots,m$. El **tiempo hasta la salida** es $T$ (el primer instante en que ocurre cualquiera) y la **causa de salida** es $J\in\{1,\dots,m\}$ (la que ocurrió). La pareja aleatoria $(T,J)$ describe el fenómeno completo. Se escribe ${}_tp^{(\tau)}_x=P(T>t)$ (*permanencia*), con $\tau$ de «total», y $q^{(j)}_x=P(T\le1,\ J=j)$.

La descripción por una pareja es la de los **riesgos competitivos** (*competing risks*) de la estadística de supervivencia. La densidad de la pareja se escribe con la **fuerza de decremento** de cada causa.

**Definición 17.3** (fuerza de decremento por causa). La **fuerza de decremento** (*force of decrement*) de la causa $j$ a la edad $x+t$ es

$$
\mu^{(j)}_{x+t}=\lim_{h\to0^+}\frac{P(t<T\le t+h,\ J=j\mid T>t)}{h},\tag{17.1}
$$

la tasa instantánea de salir **por esa causa** entre quienes siguen en vigor. La densidad de la pareja es $f(t,j)={}_tp^{(\tau)}_x\,\mu^{(j)}_{x+t}$.

En el caso de Emilia son tres causas: muerte ($d$), invalidez ($i$) y caducidad ($w$). A los 35 años, $\mu^{(d)}_{35}=0{,}000382$ y $\mu^{(i)}_{35}=0{,}000834$: la invalidez es más probable que la muerte, y más aún con la edad (a los 54, 0,001708 frente a 0,006375). La caducidad no tiene fuerza continua: ocurre en las fechas de renovación, como un salto al final de cada año.

*Diagrama: **Una póliza, tres maneras de dejar de estar en vigor.** De la póliza de Emilia salen tres flechas: muerte (la SULT), invalidez (la fuerza del capítulo 18) y caducidad (al final de cada año de póliza). Cada salida es la pareja $(T,J)$: cuánto duró la póliza y por qué terminó. Si ocurre una causa, las otras ya no pueden ocurrir.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-1))

Una advertencia: este $T$ es el tiempo de la póliza, no la vida futura $T_x$ del [cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html); en un modelo de solo la muerte, $T=T_x$ y $J$ es constante. Y lo que se observa es la pareja: la probabilidad de cada causa **depende de las demás** (sección 3).

## La tabla de decrementos múltiples: $l^{(\tau)}_x$, $d^{(j)}_x$, $q^{(j)}_x$ y la fuerza total como suma de fuerzas

La tabla de decrementos múltiples (*multiple decrement table*) hace con la pareja $(T,J)$ lo que la tabla de mortalidad del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) hizo con la vida futura: empieza con una cohorte y cuenta, año por año, cuántos siguen y por qué puerta se fueron los demás.

**Definición 17.4** (tabla de decrementos múltiples). Sea $l^{(\tau)}_x$ el número esperado de pólizas en vigor a la edad $x$ de una cohorte que parte con $l^{(\tau)}_{x_0}$. Cada año salen $d^{(j)}_x=l^{(\tau)}_x\,q^{(j)}_x$ por la causa $j$, y los vigentes siguen la recurrencia

$$
l^{(\tau)}_{x+1}=l^{(\tau)}_x-\sum_{j=1}^m d^{(j)}_x=l^{(\tau)}_x\,p^{(\tau)}_x,\qquad p^{(\tau)}_x=1-\sum_{j}q^{(j)}_x.\tag{17.2}
$$

La probabilidad de salir por la causa $j$ dentro del año, $q^{(j)}_x$, es **dependiente**: es la de salir por $j$ **habiendo competido** con las demás.

La clave de toda la teoría es esta: las fuerzas se suman.

**Teorema 17.5** (la fuerza total es la suma de las fuerzas). Sea $\mu^{(\tau)}_{x+t}$ la fuerza de mortalidad de $T$, es decir, $\mu^{(\tau)}_{x+t}=\lim_{h\to0^+}P(t<T\le t+h\mid T>t)/h$. Entonces

$$
\mu^{(\tau)}_{x+t}=\sum_{j=1}^m\mu^{(j)}_{x+t},\qquad{}_tp^{(\tau)}_x=\exp\Bigl(-\int_0^t\mu^{(\tau)}_{x+s}\,ds\Bigr),\qquad{}_tq^{(j)}_x=\int_0^t{}_sp^{(\tau)}_x\,\mu^{(j)}_{x+s}\,ds,\tag{17.3}
$$

y $\sum_j{}_tq^{(j)}_x=1-{}_tp^{(\tau)}_x$.

**Demostración · [Teorema 17.5](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#mact17-total).** El evento $\{t<T\le t+h\}$ es la unión disjunta de los eventos $\{t<T\le t+h,\ J=j\}$, $j=1,\dots,m$. Entonces $P(t<T\le t+h\mid T>t)=\sum_jP(t<T\le t+h,\ J=j\mid T>t)$; se divide entre $h$ y se pasa al límite $h\to0^+$ (la suma es finita, el límite de la suma es la suma de los límites), lo que da $\mu^{(\tau)}=\sum_j\mu^{(j)}$. La función de permanencia ${}_tp^{(\tau)}_x=P(T>t)$ cumple $\frac{d}{dt}{}_tp^{(\tau)}_x=-\mu^{(\tau)}_{x+t}\,{}_tp^{(\tau)}_x$ con ${}_0p^{(\tau)}_x=1$ (es el argumento del cap. 4), cuya solución es la exponencial. Por último, $P(t<T\le t+dt,\ J=j)={}_tp^{(\tau)}_x\,\mu^{(j)}_{x+t}\,dt$ por la definición [(17.1)](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#eq:mact17-fuerza), y se integra de 0 a $t$. La suma sobre $j$ da $P(T\le t)=1-{}_tp^{(\tau)}_x$. $\blacksquare$

∎

Con Emilia a los 35 años, $\mu^{(\tau)}_{35}=0{,}000382+0{,}000834=0{,}001216$; en el año completo, $p^{(\tau)}_{35}=0{,}998744$ y las probabilidades dependientes son $q^{(d)}_{35}=0{,}000391$ y $q^{(i)}_{35}=0{,}000865$. La tabla completa, por **100 000 pólizas** emitidas, con la caducidad al final de cada año (el año 20 el seguro vence y no hay caducidad):

| Año (edad) | En vigor al inicio | Muertes | Invalidez | Caducidad |
|---|---|---|---|---|
| 1 (35) | 100 000,0 | 39,1 | 86,5 | 9 987,4 |
| 2 (36) | 89 887,0 | 37,1 | 83,9 | 7 181,3 |
| 3 (37) | 82 584,7 | 36,0 | 83,6 | 4 947,9 |
| 5 (39) | 73 525,9 | 36,3 | 88,8 | 2 936,0 |
| 10 (44) | 59 337,9 | 42,1 | 119,2 | 2 367,1 |
| 15 (49) | 47 563,8 | 52,2 | 171,5 | 1 893,6 |
| 20 (54) | 37 624,1 | 67,4 | 255,0 | 0 |

Al terminar los 20 años quedan 37 301,6 en vigor; en total salieron 925,0 por muerte, 2 792,3 por invalidez y 58 981,0 por caducidad. La suma es 100 000. Las muertes crecen de 39,1 el año 1 a 67,4 el año 20, aunque quedan muchas menos pólizas, porque la fuerza de muerte se multiplicó por cuatro.

*Diagrama: **Las fuerzas de cada causa y la densidad de $(T,J)$.** A la izquierda, las fuerzas de muerte (SULT) e invalidez entre los 35 y los 55 años, y su suma, la fuerza total. A la derecha, la densidad de la pareja: cada fuerza multiplicada por la probabilidad de seguir en vigor. El área bajo cada curva es la probabilidad de salir por esa causa. Hasta los 55, de cada 1 000 salidas por muerte o invalidez, 242 son muertes y 758 invalidez.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-2))

*Diagrama: **De las tablas simples a la tabla de decrementos múltiples**, con las cifras de los 35 años. De cada tabla por separado se obtienen las fuerzas; se suman en la fuerza total; la exponencial da la probabilidad de seguir en vigor; con ella se arma la columna de vigentes y de cada decremento se reparte lo que sale del año por cada causa. Las probabilidades dependientes $q^{(j)}$ son menores que las de decremento único $q'^{(j)}$ (a los 80, 0,0292 frente a 0,0327 para la muerte).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-3))

> **Laboratorio interactivo: Tres salidas en competencia: mueve las fuerzas de muerte, invalidez y caducidad y mira repartirse la cohorte en el tiempo**
>
> Tres deslizadores multiplican la fuerza de muerte, la de invalidez y la caducidad. El laboratorio apila año por año lo que pasa con 100 000 pólizas de 35 años (en vigor, muertes, invalideces y caducidades acumuladas) y, al lado, de las que salen cada año, qué parte sale por cada causa. Arranca con el caso de Emilia: 37 302 en vigor a los 55, 58 981 caducadas, 2 792 por invalidez y 925 por muerte. ¿Qué pasa con las muertes si la caducidad se multiplica por 3? ¿Y si se elimina? ¿Qué causa domina las salidas del año 20, cuando ya no hay caducidad?
>
> Muerte: la fuerza de la SULT. Invalidez: la fuerza μ01 del capítulo 18, 0,0004 + 0,0000034674·e^0,138x. Caducidad: al final de cada año de póliza, 10 %, 8 %, 6 %, 5 % y 4 % desde el año 5, sobre las que siguen en vigor (el año 20 el seguro vence). Los factores multiplican cada salida. Las probabilidades de cada causa salen de integrar la fuerza por la probabilidad de seguir en vigor.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-lab-1

## Tablas de decremento único asociadas y sus probabilidades absolutas

Muchas veces se tiene información de una sola causa: la SULT, o una tabla de invalidez. Son las tablas de lo que pasaría **si esa causa actuara sola**.

**Definición 17.6** (tabla de decremento único asociada y tasa absoluta). La **tabla de decremento único asociada** (*associated single decrement table*) a la causa $j$ es la tabla que tendría una población en la que solo existiera esa causa, con la misma fuerza $\mu^{(j)}$:

$$
{}_tp'^{(j)}_x=\exp\Bigl(-\int_0^t\mu^{(j)}_{x+s}\,ds\Bigr),\qquad q'^{(j)}_x=1-p'^{(j)}_x,\tag{17.4}
$$

y $q'^{(j)}_x$ es la **tasa absoluta de decremento** (*absolute rate of decrement*), también llamada probabilidad de decremento único. La SULT es la tabla asociada de la muerte: $q'^{(d)}_{35}=0{,}000391$; la invalidez de Emilia, $q'^{(i)}_{35}=0{,}000865$.

Dos relaciones sostienen toda la sección: la permanencia total es el producto de las permanencias asociadas, y cada probabilidad dependiente es menor que su absoluta.

**Proposición 17.7** (producto de las permanencias y comparación). (a) ${}_tp^{(\tau)}_x=\prod_{j}{}_tp'^{(j)}_x$. (b) $q^{(j)}_x\le q'^{(j)}_x$ para cada $j$. (c) $q^{(\tau)}_x=1-\prod_jp'^{(j)}_x\le\sum_jq'^{(j)}_x$, con igualdad solo si a lo más una causa tiene $q'>0$.

**Demostración · [Proposición 17.7](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#mact17-prod).** (a) Por el teorema anterior, ${}_tp^{(\tau)}_x=\exp(-\int\sum_j\mu^{(j)})=\prod_j\exp(-\int\mu^{(j)})=\prod_j{}_tp'^{(j)}_x$. (b) Como cada factor es $\le1$, ${}_sp^{(\tau)}_x=\prod_h{}_sp'^{(h)}_x\le{}_sp'^{(j)}_x$, y entonces $q^{(j)}_x=\int_0^1{}_sp^{(\tau)}_x\mu^{(j)}_{x+s}ds\le\int_0^1{}_sp'^{(j)}_x\mu^{(j)}_{x+s}ds=q'^{(j)}_x$, que es la probabilidad de salir por $j$ con $j$ actuando sola. (c) Se necesita la desigualdad $\prod_{j}(1-a_j)\ge1-\sum_ja_j$ para $a_j\in[0,1]$: para $m=1$ es una igualdad, y si vale para $m$, se multiplica por $1-a_{m+1}\ge0$: $\prod_{j\le m+1}(1-a_j)\ge(1-a_{m+1})(1-S)=1-S-a_{m+1}+a_{m+1}S\ge1-S-a_{m+1}$, con $S=\sum_{j\le m}a_j$. Con $a_j=q'^{(j)}$ se obtiene (c). $\blacksquare$

∎

El error de olvidar (c) tiene nombre: **sumar las $q$ de decremento único**. A los 35 años casi no se nota (0,001256 en los dos cálculos), pero a los 80 la suma de la muerte (0,032658) y la invalidez (0,207133) es 0,239792, frente a la probabilidad correcta de salir por cualquiera de las dos, 0,233027. Y desde los **95 años** la suma pasa de 1 (1,0142), que no es una probabilidad.

*Diagrama: **Sumar las $q$ de decremento único da probabilidades de más de 1.** La suma de las probabilidades absolutas de muerte e invalidez por edad, y la probabilidad correcta, $1-p'^{(d)}p'^{(i)}$. La suma cruza el 1 a los 95 años y a los 120 vale 1,97. La correcta nunca pasa de 1. La diferencia es el producto $q'^{(d)}q'^{(i)}$: morir y quedar inválido «las dos veces» no puede suceder.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-4))

> **Laboratorio interactivo: Contraejemplo: suma sin cuidado las q de decremento único y mira la probabilidad total pasar de uno a edades altas**
>
> Primero apuesta: ¿a qué edad la suma de las probabilidades de morir y de quedar inválido, cada una como si fuera la única causa, pasa de 1? Pulsa «Comprobar» y se dibujan la suma y la probabilidad correcta, con tu apuesta marcada. Después mueve la fuerza de invalidez y mira cómo se corre el cruce. Con la invalidez del caso de Emilia (× 1), el cruce está en los 95 años. ¿A qué edad cruza si la invalidez se duplica? ¿Cuánto vale el error a los 80?
>
> Aquí «decremento único» es la probabilidad que habría si solo existiera esa causa: de muerte, 1 − p′(d) con la SULT; de invalidez, 1 − p′(i) con μ01 del capítulo 18. La probabilidad correcta de salir por cualquiera de las dos es 1 − p′(d)·p′(i). Primero apuesta la edad y después comprueba: el gráfico se dibuja al comprobar.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-lab-2

En la vida real se observan los pares $(T,J)$, es decir, las dependientes $q^{(j)}$; las absolutas $q'^{(j)}$ son una construcción que exige un supuesto sobre cómo conviven las causas. Es el tema de la sección siguiente.

## Pasar de tablas simples a la múltiple y al revés: distribución uniforme y fuerzas constantes

Dos direcciones de trabajo: se tienen las tasas absolutas $q'^{(j)}$ (de las tablas simples) y se quiere la tabla múltiple, o se tienen las dependientes $q^{(j)}$ (de la experiencia de la cartera) y se quieren las absolutas. En los dos casos falta un supuesto dentro del año, porque la relación depende de **cuándo** ocurren las salidas.

El primer supuesto es el del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html): la **distribución uniforme** de cada causa en su tabla asociada, ${}_tq'^{(j)}_x=t\,q'^{(j)}_x$ para $0\le t\le1$.

**Teorema 17.8** (de las absolutas a las dependientes con distribución uniforme). Si cada causa sigue una distribución uniforme en su tabla asociada, la probabilidad dependiente de la causa $j$ es

$$
q^{(j)}_x=q'^{(j)}_x\int_0^1\prod_{h\ne j}\bigl(1-s\,q'^{(h)}_x\bigr)\,ds .\tag{17.5}
$$

Con dos causas, $q^{(1)}_x=q'^{(1)}_x\bigl(1-\tfrac12q'^{(2)}_x\bigr)$; con tres, $q^{(1)}_x=q'^{(1)}_x\bigl(1-\tfrac12(q'^{(2)}_x+q'^{(3)}_x)+\tfrac13q'^{(2)}_xq'^{(3)}_x\bigr)$.

**Demostración · [Teorema 17.8](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#mact17-udd).** Con distribución uniforme, ${}_sp'^{(h)}_x=1-s\,q'^{(h)}_x$, y la densidad de la causa $j$ en su tabla, ${}_sp'^{(j)}_x\mu^{(j)}_{x+s}=\frac{d}{ds}{}_sq'^{(j)}_x=q'^{(j)}_x$, es constante. Por el teorema, $q^{(j)}_x=\int_0^1{}_sp^{(\tau)}_x\mu^{(j)}_{x+s}ds$ y ${}_sp^{(\tau)}_x=\prod_h{}_sp'^{(h)}_x$ (proposición anterior), de modo que ${}_sp^{(\tau)}_x\mu^{(j)}_{x+s}=\bigl({}_sp'^{(j)}_x\mu^{(j)}_{x+s}\bigr)\prod_{h\ne j}{}_sp'^{(h)}_x=q'^{(j)}_x\prod_{h\ne j}(1-sq'^{(h)}_x)$; se integra de 0 a 1. Con una sola otra causa, $\int_0^1(1-sq')ds=1-q'/2$; con dos, $\int_0^1(1-sa)(1-sb)ds=1-\tfrac{a+b}{2}+\tfrac{ab}{3}$. $\blacksquare$

∎

El segundo supuesto es el de **fuerzas constantes** en el año: $\mu^{(j)}$ no cambia entre $x$ y $x+1$, de modo que $p'^{(j)}_x=e^{-\mu^{(j)}}$ y $\mu^{(j)}=-\ln p'^{(j)}_x$.

**Proposición 17.9** (fuerzas constantes). Si las fuerzas son constantes en el año, $q^{(j)}_x=\dfrac{\mu^{(j)}}{\mu^{(\tau)}}\bigl(1-p^{(\tau)}_x\bigr)=\dfrac{\ln p'^{(j)}_x}{\ln p^{(\tau)}_x}\,q^{(\tau)}_x$, es decir, cada causa se lleva la fracción $\mu^{(j)}/\mu^{(\tau)}$ de las salidas del año. Y de las dependientes a las absolutas, bajo este supuesto **y también bajo distribución uniforme en la tabla múltiple** (${}_tq^{(j)}_x=t\,q^{(j)}_x$),

$$
q'^{(j)}_x=1-\bigl(p^{(\tau)}_x\bigr)^{q^{(j)}_x/q^{(\tau)}_x}.\tag{17.6}
$$

**Demostración · [Proposición 17.9](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#mact17-cte).** Con $\mu^{(\tau)}$ constante, ${}_sp^{(\tau)}_x=e^{-\mu^{(\tau)}s}$ y $q^{(j)}_x=\mu^{(j)}\int_0^1e^{-\mu^{(\tau)}s}ds=\mu^{(j)}(1-e^{-\mu^{(\tau)}})/\mu^{(\tau)}$; como $p^{(\tau)}_x=e^{-\mu^{(\tau)}}$, $\mu^{(j)}/\mu^{(\tau)}=\ln p'^{(j)}_x/\ln p^{(\tau)}_x$ (cocientes de logaritmos de la proposición anterior). Para el camino de vuelta: bajo fuerzas constantes, $q^{(j)}_x/q^{(\tau)}_x=\mu^{(j)}/\mu^{(\tau)}$, así que $p'^{(j)}_x=e^{-\mu^{(j)}}=(e^{-\mu^{(\tau)}})^{\mu^{(j)}/\mu^{(\tau)}}=(p^{(\tau)}_x)^{q^{(j)}_x/q^{(\tau)}_x}$. Bajo distribución uniforme en la tabla múltiple, ${}_tq^{(j)}_x=t\,q^{(j)}_x$ implica ${}_tp^{(\tau)}_x=1-t\,q^{(\tau)}_x$ y la fuerza $\mu^{(j)}_{x+t}=q^{(j)}_x/(1-t\,q^{(\tau)}_x)$; entonces ${}_1p'^{(j)}_x=\exp(-\int_0^1\mu^{(j)})=\exp\bigl(\tfrac{q^{(j)}_x}{q^{(\tau)}_x}\ln(1-q^{(\tau)}_x)\bigr)=(p^{(\tau)}_x)^{q^{(j)}_x/q^{(\tau)}_x}$. $\blacksquare$

∎

Un ejemplo con tres salidas a los 80 años, con la muerte de la SULT ($q'=0{,}032658$), la invalidez ($q'=0{,}207133$) y una caducidad de 10 % repartida en el año:

| Supuesto | Muerte | Invalidez | Caducidad |
|---|---|---|---|
| Tasa absoluta $q'$ | 0,032658 | 0,207133 | 0,100000 |
| Distribución uniforme | 0,027869 | 0,193620 | 0,088236 |
| Fuerzas constantes | 0,027745 | 0,193941 | 0,088038 |
| Caducidad al final del año | 0,029176 | 0,203851 | 0,076697 |

Las dos primeras filas difieren poco (0,4 % en la muerte); la última, con la caducidad al final del año, cambia más: la muerte baja menos (0,0292 frente a 0,0279) porque la caducidad no le quita parte del año. La **hipótesis sobre cuándo ocurre cada salida pesa más que elegir entre uniforme y constante**. Desde aquí la caducidad es de fin de año de póliza, como corresponde a una prima anual.

*Diagrama: **De las tasas de decremento único a las probabilidades de la tabla múltiple a los 80 años.** Para cada causa, cuatro barras: la tasa absoluta, la probabilidad dependiente con distribución uniforme, con fuerzas constantes y con la caducidad al final del año. Todas las dependientes son menores que la absoluta; la diferencia entre uniforme y constante es pequeña, y la de ambas con el supuesto del final del año, más grande.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-5))

> **Laboratorio interactivo: De simple a múltiple: elige el supuesto (uniforme o fuerza constante) y compara las probabilidades absolutas que resultan**
>
> Elige la edad, la tasa de caducidad del año y el supuesto a destacar. El laboratorio muestra, para muerte, invalidez y caducidad, la tasa absoluta y las tres probabilidades dependientes (uniforme, fuerzas constantes y caducidad al final del año), y al lado la razón $q^{(j)}/q'^{(j)}$ por edad. Arranca con el caso de Emilia: 35 años, caducidad de 10 %. ¿Cuánto baja la muerte por competir? Sube a los 80 años. ¿Qué supuesto da más muertes en el año? ¿Qué pasa si la caducidad es 0?
>
> Se parte de las tasas de decremento único: q′(d) = 1 − p′(d) con la SULT, q′(i) = 1 − p′(i) con μ01 y la caducidad w. Uniforme: q(j) = q′(j)·E[∏(1 − q′(h)·U)] con U uniforme (cada causa repartida en el año). Fuerzas constantes: q(j) = [ln p′(j) / Σ ln p′(h)]·(1 − Π p′). Al final del año: muerte e invalidez con sus fuerzas reales y la caducidad, w por los que siguen en vigor.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-lab-3

## La caída de cartera (*lapse*) como decremento: tasas de caducidad por duración

La **caducidad** (*lapse*) o **caída de cartera** es que el asegurado deje de pagar la prima y la póliza termine; **persistencia** (*persistency*) es la fracción que sigue. A diferencia de la muerte, no depende de la edad sino de la **duración**: los primeros años concentran las caídas (el cliente se arrepiente, no entendía el producto, perdió el empleo), y después la tasa se estabiliza. Por eso la tasa se indexa por el año de póliza $t$, $w_t$, y no por la edad.

**Definición 17.10** (tasa de caducidad por duración). La **tasa de caducidad** (*lapse rate*) del año de póliza $t$ es $w_t$, la fracción de las pólizas en vigor al final del año $t$ que no se renuevan. Con prima anual, la caducidad ocurre en la fecha de renovación, es decir, **al final del año de póliza**, y solo la sufren quienes siguieron vivos y sanos. La recurrencia de la tabla es

$$
l^{(\tau)}_{t}=l^{(\tau)}_{t-1}\,p^{(\tau)}_{x+t-1}\,(1-w_{t}),\tag{17.7}
$$

con $p^{(\tau)}$ la permanencia por muerte e invalidez durante el año, y $d^{(w)}_t=l^{(\tau)}_{t-1}\,p^{(\tau)}_{x+t-1}\,w_t$ las caducidades.

Para Emilia la tasa es 10 % el año 1, 8 % el 2, 6 % el 3, 5 % el 4 y 4 % del año 5 al 19; el año 20 no hay caducidad porque el seguro vence. La salida de la cartera se concentra al principio: de 100 000 pólizas, caducan 9 987 en el primer año y 7 181 en el segundo, mientras que mueren 39 y 37. Tras 10 años siguen en vigor 56 810 (con invalidez), y tras 20, 37 302.

*Diagrama: **La caducidad por duración y la cartera de 100 000 pólizas.** A la izquierda, la tasa por año de póliza: 10, 8, 6, 5 y 4 %. A la derecha, la cohorte año por año: la capa verde son las que siguen en vigor; arriba se acumulan las caducadas, y en medio, delgadas, las salidas por muerte e invalidez. Sin caducidad quedarían 93 063 en vigor a los 55; con ella, 37 302.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-6))

Los que se van dejan a la compañía el sobrante de sus primeras primas, que no se les devuelve si no hay rescate: es el tema de la última sección. Además, quienes caducan suelen ser los más sanos, lo que deja en la cartera un riesgo peor: una **selección** que se modela con estados en el [cap. 18](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html); y la caducidad real reacciona a la economía (**caducidad dinámica**, *dynamic lapse*, [cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html)).

## Seguros con beneficio según la causa: muerte accidental, invalidez y rescate

Cuando las causas compiten, cada una puede traer **su propio beneficio**. Si $b^{(j)}_t$ es lo que se paga al final del año $t+1$ a quien sale por la causa $j$, el valor actual actuarial del beneficio por póliza emitida es

$$
A=\sum_{t}v^{t+1}\sum_jb^{(j)}_t\;\frac{d^{(j)}_t}{l^{(\tau)}_0}=\sum_t v^{t+1}\;{}_tp^{(\tau)}\sum_jb^{(j)}_t\,q^{(j)}_t .\tag{17.8}
$$

Es la construcción del cap. 7 con una suma más, sobre las causas. Hay tres variantes.

**Muerte accidental.** La **muerte accidental** (*accidental death*) es una causa (o un subconjunto de la muerte) con beneficio doble. Se supone, solo para el ejemplo, que el 10 % de las muertes de la SULT son accidentales, con indemnización de 200 000 (100 000 si es natural). El beneficio promedio por muerte es $100\,000\,(0{,}9+0{,}1\cdot2)=110\,000$ y la prima se multiplica por 1,1: sin caducidad pasa de 72,15 a **79,36**; con caducidad, de 64,16 a **70,58**.

**Invalidez.** El beneficio por invalidez puede ser un **anticipo de la suma asegurada** (*accelerated death benefit*; la póliza paga 100 000 y termina) o una renta (que es el [cap. 18](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html)). Con el anticipo, la invalidez cobra la suma como la muerte, y su valor actuarial es $100\,000\,A^{(i)}$ con $A^{(i)}=\sum_tv^{t+1}\,d^{(i)}_t/l_0$: sin caducidad vale 2 765,35, con caducidad, 1 570,59. La invalidez es más probable que la muerte a estas edades, así que es un seguro caro: la prima con anticipo es **286,62** sin caducidad y **247,01** con ella, casi cuatro veces la de la temporal sola. Sin anticipo, la invalidez solo termina la póliza (y deja de cobrar primas): la prima baja un poco, a **71,59** sin caducidad y **63,72** con ella.

**Rescate.** El rescate (*cash surrender value*, ya definido en el [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html), donde es la reserva de Zillmer, menor que la neta y nunca negativa) es lo que recibe el asegurado que caduca. Una temporal casi nunca lo tiene (su reserva es pequeña, cap. 10); un seguro con ahorro, sí. Se modela como una fracción $\alpha$ de la reserva ${}_tV$ del cap. 10, pagada al final del año de caducidad: $b^{(w)}_t=\alpha\,{}_{t+1}V$. Con $\alpha=1$ el rescate es igual a la reserva neta: un caso límite pedagógico; lo real es $\alpha<1$, porque el cap. 11 descuenta los gastos de adquisición. Con $\alpha=0$ no hay rescate.

*Diagrama: **La póliza de Emilia con caducidad en una línea de tiempo.** Hacia abajo, las primas al inicio de cada año, con una altura proporcional a la probabilidad de seguir en vigor (de 1 el año 1 a 0,39 el año 20). Hacia arriba, el pago de 100 000 si muere ese año (barras sólidas) y la caducidad al final del año (trazos): cada flecha lleva la probabilidad de que el evento ocurra en ese año. Con caducidad hay menos primas por cobrar y menos muertes por pagar.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-7))

## Primas y reservas con decrementos múltiples

Para la prima se usan solo la muerte y la caducidad (la invalidez como salida sin pago da 63,72). El principio de equivalencia del [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) no cambia: la prima neta es la que iguala el valor actuarial de las primas y el de los beneficios. Lo que cambia es el conjunto de pólizas que paga primas: solo las **en vigor**.

**Teorema 17.11** (prima de equivalencia con decrementos múltiples). Sea $\ddot a^{(\tau)}=\sum_tv^t\,l^{(\tau)}_t/l^{(\tau)}_0$ la renta de las primas de las pólizas en vigor al inicio de cada año, y $A$ el valor actuarial de los beneficios [(17.8)](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#eq:mact17-vaa) con los rescates incluidos. La prima nivelada es

$$
P=\frac{A}{\ddot a^{(\tau)}},\tag{17.9}
$$

y, si el único beneficio es la muerte y la caducidad ocurre al final del año, $P=\sum_t\pi_t\,\pi^N_{t+1}$ con $\pi^N_{t+1}=b\,v\,q_{x+t}$ la prima natural y pesos $\pi_t=v^t\,l^{(\tau)}_t/\ddot a^{(\tau)}$ que suman 1.

**Demostración · [Teorema 17.11](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#mact17-prima).** La pérdida del asegurador es una variable de $(T,J)$: el beneficio de la causa $J$ descontado a $T$ menos las primas pagadas hasta $T$. Su esperanza es $E[L]=A-P\,\ddot a^{(\tau)}$, porque la prima del año $t$ se paga si la póliza está en vigor al inicio (probabilidad $l^{(\tau)}_t/l^{(\tau)}_0$). Igualar a 0 despeja [(17.9)](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#eq:mact17-P). Si solo se paga la muerte, $A=\sum_tv^{t+1}\,l^{(\tau)}_t\,q_{x+t}\,b/l_0$ (la caducidad al final del año no altera la probabilidad condicional de morir durante el año, $q_{x+t}$), que es $\sum_tv^t\bigl(l^{(\tau)}_t/l_0\bigr)\,\pi^N_{t+1}$; se divide entre $\ddot a^{(\tau)}$. $\blacksquare$

∎

Para Emilia, con muerte y caducidad: $\ddot a^{(\tau)}=8{,}653309$ (sin caducidad, 13,023976) y el valor de las muertes es $100\,000\cdot0{,}005552=555{,}20$ (sin caducidad, 939,68). Sin rescate,

$$
P=\frac{555{,}20}{8{,}653309}=64{,}16\ \text{dólares al año},\tag{17.10}
$$

un **11 % menos** que los 72,15 sin caducidad. La causa está en los pesos: la caducidad mueve el peso de las primas hacia los primeros años, cuando la prima natural es barata (37,26 el año 1 y 171,18 el 20). El año 1 pasa de pesar 7,7 % a 11,6 % y los diez primeros años, de 62,1 % a 71,9 %; el promedio ponderado de las naturales baja de 72,15 a 64,16.

La rebaja tiene otra cara. Si cobrara los 72,15 y la caducidad ocurriera como se supone, sin rescate, la compañía **ganaría** $(72{,}15-64{,}16)\cdot8{,}653309=69{,}14$ dólares por póliza emitida: el sobrante de la prima nivelada que dejan los que caducan. Es una **ganancia por caducidad** (*lapse gain*): si el precio la cuenta y la persistencia resulta mejor, la compañía pierde.

Con rescate el sobrante se devuelve, en todo o en parte:

| Rescate (fracción $\alpha$ de la reserva) | Prima anual | Frente a ignorar la caducidad |
|---|---|---|
| Sin caducidad (cap. 9) | 72,15 | referencia |
| $\alpha=0$ | 64,16 | −11,07 % |
| $\alpha=0{,}5$ | 68,16 | −5,54 % |
| $\alpha=1$ | 72,15 | 0,00 % |

La última fila no es casualidad.

**Proposición 17.12** (si el rescate es la reserva, la caducidad no cambia la prima ni la reserva). Sea $P_0$ la prima de equivalencia sin caducidad y ${}_tV$ su reserva (cap. 10). Si el rescate pagado al caducar al final del año $t$ es ${}_tV$, entonces la prima de equivalencia con caducidad es $P_0$ y la reserva por póliza en vigor, ${}_tV$, **para cualquier tasa de caducidad** $w_t$.

**Demostración · [Proposición 17.12](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#mact17-resc).** La reserva prospectiva por póliza en vigor satisface, hacia atrás, $({}_tV^{(\tau)}+P)(1+i)=b\,q_{x+t}+p_{x+t}\bigl[w_{t+1}\,{}_{t+1}V+(1-w_{t+1})\,{}_{t+1}V^{(\tau)}\bigr]$ (paga $b$ si muere; si sobrevive, caduca con probabilidad $w_{t+1}$ y cobra el rescate, o sigue con su reserva). Con $P=P_0$ y la hipótesis de inducción hacia atrás ${}_{t+1}V^{(\tau)}={}_{t+1}V$ (cierta en $t+1=n$, donde ambas valen 0), el corchete es ${}_{t+1}V\,[w+(1-w)]={}_{t+1}V$, y la ecuación se reduce a la recurrencia de Fackler del cap. 10: $({}_tV+P_0)(1+i)=b\,q+p\,{}_{t+1}V$. Entonces ${}_tV^{(\tau)}={}_tV$ para todo $t$; en $t=0$, ${}_0V=0$, de modo que $P_0$ cumple la equivalencia. $\blacksquare$

∎

*Diagrama: **Cómo se calcula la prima de una póliza que puede caducar.** De la tabla de decrementos múltiples salen los vigentes de cada año; con ellos se calcula la renta de primas (8,653309), el valor actual de las muertes (555,20) y, si hay rescate, el de los rescates; se divide y se obtiene la prima: 64,16 sin rescate, 68,16 con la mitad de la reserva y 72,15 con la reserva completa. La reserva del cap. 10 sirve para fijar el rescate.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-8))

*Diagrama: **La prima de la temporal de Emilia según lo que se asuma y lo que se prometa.** Sin caducidad, 72,15; con caducidad y sin rescate, 64,16; con rescate de la mitad, 68,16; con rescate igual a la reserva, 72,15; con muerte accidental doble en un décimo de las muertes y caducidad, 70,58; con anticipo por invalidez, 286,62 sin caducidad y 247,01 con ella.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-9))

Con su prima propia (64,16), la reserva por póliza en vigor arranca en 0, es **menor** hasta el año 13 (31,39 frente a 36,65 al final del año 1; 295,06 frente a 309,51 en el año 10) y **mayor** desde el año 14 (314,46 frente a 308,14 en el año 15): se cobra menos prima, así que lo que falta por pagar pesa más cuando ya queda poco por cobrar. Y con la prima de 72,15 pero **sin** rescate, la reserva inicial sale **negativa** (−69,14: la ganancia esperada de la caducidad) y se vuelve positiva en el año 3. Una reserva negativa no se reconoce como activo: se lleva a cero (un piso en cero); el [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html) muestra el mismo piso en la reserva de Zillmer.

*Diagrama: **La reserva por póliza en vigor, al final de cada año.** En verde, sin caducidad (cap. 10). En rojo, con caducidad y su prima de 64,16. Punteada en azul, con rescate de la mitad y prima 68,16 (casi sobre la verde). A trazos rojos, cobrando 72,15 con caducidad y sin rescate: empieza en −69,14, la ganancia esperada de la caducidad.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-diagrama-10))

> **Laboratorio interactivo: Caducidad y prima: sube la tasa de caída de los primeros años y mira qué pasa con la prima de un temporal y con la ganancia del asegurador**
>
> Un deslizador multiplica la caducidad de Emilia (10, 8, 6, 5 y 4 %); otro fija el rescate como fracción de la reserva; un selector agrega la invalidez como salida sin pago. El laboratorio dibuja la cartera en vigor con y sin caducidad y las reservas, y la lectura da la prima, la ganancia por caducidad y su monto con 1 000 pólizas. Arranca con el caso de Emilia: prima 64,16 contra 72,15, ganancia 69,14. ¿Cuál es la prima si la caducidad se duplica? ¿Qué rescate hace que la ganancia sea 0? ¿Qué pasa con la ganancia si la caducidad es 0?
>
> Temporal de 100 000 a 20 años de Emilia, SULT, i = 5 %. La prima con caducidad es la de equivalencia con los vigentes de cada año: (valor de las muertes + valor de los rescates) / (renta de primas de los vigentes). El rescate es α veces la reserva del capítulo 10 (calculada sin caducidad). Si se cobra la prima de la póliza sin caducidad y sin rescate, la compañía gana (prima sin caducidad − prima con caducidad) por cada año de prima esperado.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html#17-lab-4

### Práctica (en la terminal): Construye en pandas la tabla de decrementos de una temporal con muerte y caducidad y calcula su prima con rescate

Vas a armar con `pandas` la tabla de decrementos múltiples de la temporal de Emilia a partir de la SULT (muerte) y de la curva supuesta de caducidad (10, 8, 6, 5 y 4 %), calcular la prima sin caducidad, la reserva del cap. 10 y la prima con caducidad para tres valores de rescate, y mirar cuánto cambia al ignorar la caída de cartera. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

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

1. Guarda este programa como `decrementos.py`. La tabla pública es la SULT de `act.py`; la curva de caídas es un supuesto, no un dato.

```
# Cap. 17: tabla de decrementos múltiples (muerte y caducidad) y prima de un temporal con rescate (pandas)
# Uso: python decrementos.py   (escribe decrementos.png)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import act

x0, n, b, i = 35, 20, 100_000, 0.05
v = 1 / (1 + i)
w = np.array([0.10, 0.08, 0.06, 0.05] + [0.04] * 16)   # caducidad al final de cada año de póliza, 1 … 20
w[-1] = 0.0                                            # el año 20 el seguro vence: no hay caducidad

# 1. la tabla de decrementos múltiples, año por año (muerte por la SULT; caducidad al final del año)
k = np.arange(n)
q = 1 - act.tpx(1, x0 + k)                             # q de muerte de cada año (decremento único = dependiente)
t = pd.DataFrame({"año": k + 1, "edad": x0 + k, "q_muerte": q, "w_caducidad": w})
t["l"] = np.concatenate(([1.0], np.cumprod((1 - t.q_muerte) * (1 - t.w_caducidad))[:-1]))   # en vigor al inicio
t["muertes"] = t.l * t.q_muerte
t["caducan"] = t.l * (1 - t.q_muerte) * t.w_caducidad
print(t.round(6).head(6).to_string(index=False))
print(f"\nen vigor al final: {t.l.iloc[-1] * (1 - t.q_muerte.iloc[-1]):.4f}   muertes: {t.muertes.sum():.4f}   caducan: {t.caducan.sum():.4f}")

# 2. la prima sin caducidad (cap. 9) y la reserva del cap. 10 (recurrencia de Fackler)
l0 = np.concatenate(([1.0], np.cumprod(1 - q)[:-1]))
renta0 = (v ** k * l0).sum()
A0 = (v ** (k + 1) * l0 * q).sum()
P0 = b * A0 / renta0
V = [0.0]
for j in range(n):
    V.append(((V[j] + P0) * (1 + i) - b * q[j]) / (1 - q[j]))
V = np.array(V)
print(f"\nsin caducidad: renta = {renta0:.6f}  A = {A0:.6f}  prima = {P0:.4f}")

# 3. la prima con caducidad, para varios valores de rescate (fracción alfa de la reserva V)
renta_t = (v ** k * t.l).sum()
vaa_muerte = b * (v ** (k + 1) * t.muertes).sum()
for alfa in (0.0, 0.5, 1.0):
    rescate = (v ** (k + 1) * t.caducan * alfa * V[1:]).sum()
    P = (vaa_muerte + rescate) / renta_t
    print(f"rescate = {alfa:.0%} de la reserva: prima = {P:.4f}  ({P / P0 - 1:+.2%} frente a ignorar la caducidad)")
P_w = vaa_muerte / renta_t
print(f"\nrenta de primas con caducidad = {renta_t:.6f}  valor de las muertes = {vaa_muerte:.4f}")
print(f"si se cobra {P0:.2f} y nadie recibe rescate, la compañía gana {(P0 - P_w) * renta_t:.2f} por póliza emitida")

plt.figure(figsize=(7, 4))
plt.plot(t["año"], t.l, label="en vigor (con caducidad)")
plt.plot(t["año"], l0, label="en vigor (solo muerte)")
plt.xlabel("año de póliza"); plt.ylabel("fracción en vigor al inicio del año"); plt.legend(); plt.tight_layout()
plt.savefig("decrementos.png", dpi=130)
plt.show()
```

2. Córrelo:

```
# Windows
python decrementos.py

# macOS y Linux
python3 decrementos.py
```

**Qué observar:** que la tabla empieza con 1 en vigor, $q$ de muerte 0,000391 y caducidad 0,10 el año 1, con 0,099961 caducadas (0,10 por los que siguen vivos) y 0,000391 muertes, y que al final quedan **0,3939** en vigor, mueren 0,0094 y caducan **0,5966**; que la prima sin caducidad es **72,1498** (renta 13,023976), y con caducidad **64,1603** sin rescate (**−11,07 %** por ignorar la caída), **68,1551** con la mitad de la reserva (−5,54 %) y **72,1498** con la reserva completa (0,00 %: vuelve a la de antes); y que si se cobra 72,15 sin rescate, la compañía gana **69,14** por póliza emitida. Prueba con otra curva de caídas: cuanto más se concentre en los primeros años, más baja la prima sin rescate.

## Ejercicios

**Ejercicio 17.1** ★☆☆. En un año, tres causas actúan con fuerzas constantes de 0,02, 0,03 y 0,05. Calcula la probabilidad de salir por cualquiera de ellas y la de cada causa.

**Pista.** La fuerza total es la suma; cada causa se lleva la fracción $\mu^{(j)}/\mu^{(\tau)}$ de las salidas.

**Solución.** $\mu^{(\tau)}=0{,}10$ y $q^{(\tau)}=1-e^{-0{,}10}=0{,}095163$. Las tres causas: $0{,}2\cdot0{,}095163=0{,}019033$, $0{,}3\cdot0{,}095163=0{,}028549$ y $0{,}5\cdot0{,}095163=0{,}047581$; suman 0,095163. Las absolutas serían $q'=1-e^{-\mu}$: 0,019801, 0,029554 y 0,048771, mayores que las dependientes, y su suma, 0,098126, mayor que $q^{(\tau)}$.

**Ejercicio 17.2** ★☆☆. De la tabla de Emilia, el año 2 tiene 89 887,0 pólizas en vigor al inicio, $q^{(d)}=0{,}000412$, $q^{(i)}=0{,}000934$ y caducidad de 8 % al final del año. ¿Cuántas pólizas entran al año 3? ¿Cuántas caducan en el año 2?

**Pista.** Primero sobreviven al año ($1-q^{(d)}-q^{(i)}$) y después caducan el 8 % de las que sobreviven.

**Solución.** Sobreviven al año $89\,887{,}0\,(1-0{,}000412-0{,}000934)=89\,766{,}0$; caducan $0{,}08\times89\,766{,}0=7\,181{,}3$ y pasan al año 3 $89\,766{,}0\times0{,}92=82\,584{,}7$, que es la cifra de la tabla.

**Ejercicio 17.3** ★★☆. Dos causas con tasas absolutas $q'^{(1)}=0{,}10$ y $q'^{(2)}=0{,}05$. Calcula $q^{(1)}$, $q^{(2)}$ y $q^{(\tau)}$ con distribución uniforme y con fuerzas constantes, y comprueba que $q^{(\tau)}=1-0{,}9\cdot0{,}95$ en los dos.

**Pista.** Uniforme: $q^{(1)}=q'^{(1)}(1-q'^{(2)}/2)$. Constantes: $q^{(j)}=\ln p'^{(j)}/(\ln p'^{(1)}+\ln p'^{(2)})\cdot q^{(\tau)}$.

**Solución.** Uniforme: $q^{(1)}=0{,}10\,(1-0{,}025)=0{,}0975$ y $q^{(2)}=0{,}05\,(1-0{,}05)=0{,}0475$; su suma, $0{,}145=1-0{,}855$. Constantes: $\ln0{,}9=-0{,}105361$, $\ln0{,}95=-0{,}051293$, suma $-0{,}156654$, $q^{(\tau)}=0{,}145$, de donde $q^{(1)}=0{,}105361/0{,}156654\cdot0{,}145=0{,}097523$ y $q^{(2)}=0{,}047477$. El total es el mismo (0,145) porque solo depende de las $q'$; el reparto cambia en la cuarta cifra.

**Ejercicio 17.4** ★★☆. Sin caducidad, la probabilidad de que Emilia siga en vigor a los 55 años por muerte e invalidez es ${}_{20}p'^{(d)}_{35}\cdot{}_{20}p'^{(i)}_{35}=0{,}982818\times0{,}946901$. Calcula la probabilidad de salir antes de los 55 y compárala con la suma de las absolutas ($0{,}017182+0{,}053099$).

**Pista.** La probabilidad correcta es 1 menos el producto. La suma de las absolutas es mayor por el producto $q'^{(d)}q'^{(i)}$.

**Solución.** $0{,}982818\times0{,}946901=0{,}930631$ y la probabilidad de salir es $0{,}069369$. La suma de las absolutas es $0{,}070281$: se pasa por $0{,}000912=0{,}017182\times0{,}053099$, el producto de las dos. De esa probabilidad, 0,016762 corresponde a muerte y 0,052606 a invalidez (menores que las absolutas, por la proposición).

**Ejercicio 17.5** ★★☆. Con caducidad, la renta de primas de la temporal de Emilia es $\ddot a^{(\tau)}=8{,}653309$ y el valor de las muertes, $555{,}20$. ¿Cuánto debe valer hoy el conjunto de los rescates para que la prima sea 72,15? ¿Qué fracción de la reserva del cap. 10 se paga en ese caso?

**Pista.** $P\,\ddot a^{(\tau)}=555{,}20+R$ con $R$ el valor actual de los rescates.

**Solución.** $72{,}1498\times8{,}653309=624{,}33$, de modo que $R=624{,}33-555{,}20=69{,}14$. Es la ganancia por caducidad de la sección 7. Con rescate de la mitad de la reserva el valor es 34,57; con la reserva completa, 69,14: $\alpha=1$.

**Ejercicio 17.6** ★★☆. Se agrega a la temporal con caducidad una indemnización doble por muerte accidental, y el 10 % de las muertes son accidentales. Calcula la prima sin hacer la tabla de nuevo, sabiendo que sin la cobertura es 64,16. ¿Y si la proporción de accidentes fuera 25 %?

**Pista.** Lo único que cambia es el beneficio promedio por muerte.

**Solución.** El beneficio promedio por muerte se multiplica por $1+\rho$ y la renta de primas no cambia, de modo que $P=(1+\rho)\,64{,}16=70{,}58$ con $\rho=0{,}10$ y $80{,}20$ con $\rho=0{,}25$. La prima es lineal en el beneficio de cada causa porque la fuerza de muerte es la misma.

**Ejercicio 17.7** ★★★. Demuestra por inducción que $\prod_{j=1}^m(1-a_j)\ge1-\sum_ja_j$ si $0\le a_j\le1$, y deduce que $1-\prod_jp'^{(j)}\le\sum_jq'^{(j)}$. ¿Cuándo hay igualdad?

**Pista.** Multiplica la hipótesis de inducción por $1-a_{m+1}\ge0$ y descarta el término $a_{m+1}S\ge0$.

**Solución.** Para $m=1$ es una igualdad. Si vale para $m$, con $S=\sum_{j\le m}a_j$: $\prod_{j\le m+1}(1-a_j)\ge(1-a_{m+1})(1-S)=1-S-a_{m+1}+a_{m+1}S\ge1-S-a_{m+1}$. Con $a_j=q'^{(j)}$, $\prod p'^{(j)}\ge1-\sum q'^{(j)}$, o sea $1-\prod p'^{(j)}\le\sum q'^{(j)}$. La igualdad exige $a_{m+1}S=0$ en cada paso: a lo más una causa con $q'>0$.

**Ejercicio 17.8** ★★★. Demuestra que si el rescate al caducar al final del año $t$ es ${}_tV$ (la reserva sin caducidad) y la prima es $P_0$, la reserva por póliza en vigor con caducidad coincide con ${}_tV$, para cualquier tasa de caducidad. Usa solo la recurrencia de Fackler, ${}_{t}V$ y los vigentes.

**Pista.** Haz inducción hacia atrás desde $t=n$, donde las reservas valen 0.

**Solución.** Es la proposición de la sección 7. En $t=n$ ambas son 0. Si ${}_{t+1}V^{(\tau)}={}_{t+1}V$, la reserva con caducidad cumple $({}_tV^{(\tau)}+P_0)(1+i)=b\,q+p\,[w\,{}_{t+1}V+(1-w)\,{}_{t+1}V]=b\,q+p\,{}_{t+1}V$, que es la ecuación de Fackler de ${}_tV$. Como ambas son soluciones de la misma ecuación con el mismo valor final, son iguales y, en $t=0$, ${}_0V=0$ cumple la equivalencia con $P_0$.

## Con la IA

### Prompt para la IA: Revisa mi tabla de decrementos múltiples

```
Te paso las tasas absolutas de cada causa a una edad, el supuesto dentro del año (distribución uniforme o fuerzas constantes) y mi tabla de dependientes. Dime, en orden: si la suma de mis dependientes es igual a 1 menos el producto de las permanencias; si cada dependiente es menor que su absoluta; si apliqué la fórmula correcta del supuesto elegido; si la caducidad la puse al final del año y la saqué de los que seguían vivos y sanos; y si la tabla cierra (vigentes más salidas = cohorte inicial). Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame por qué la prima baja con la caducidad

```
Con la temporal a 20 años de Emilia (35 años, SULT, 5 %), la prima nivelada es 72,15 sin caducidad y 64,16 con caducidad y sin rescate, y 72,15 de nuevo si el rescate es la reserva. Explica en tres líneas, sin fórmulas, por qué la caducidad abarata la prima y por qué un rescate igual a la reserva la devuelve a su valor, y por qué la compañía ganaría dinero si cobrara 72,15 sin rescate. Termina con una pregunta para que yo verifique si entendí.
```

## La idea clave

Cuando una póliza puede terminar por varias causas, cada salida es una pareja $(T,J)$ (cuándo y por qué). Las **fuerzas se suman**, $\mu^{(\tau)}=\sum_j\mu^{(j)}$, y de ahí sale la permanencia ${}_tp^{(\tau)}=\prod_j{}_tp'^{(j)}$. Las **probabilidades no**: cada dependiente $q^{(j)}$ es menor que su absoluta $q'^{(j)}$, y $\sum_jq'^{(j)}\ge1-\prod_jp'^{(j)}$ (a los 95 años, para muerte e invalidez, la suma pasa de 1). Para ir de las tablas simples a la múltiple hace falta un supuesto dentro del año (uniforme o fuerzas constantes, que difieren poco; la fecha de la caducidad pesa más). La caducidad cae por duración (10, 8, 6, 5 y 4 % para Emilia: de 100 000 pólizas quedan 37 302 a los 55) y baja la prima de la temporal de 72,15 a 64,16 si no devuelve nada, a 68,16 con la mitad de la reserva y la deja en 72,15 con la reserva completa. Con el principio de equivalencia, $P=A/\ddot a^{(\tau)}$.

*Las causas de salida compiten: las fuerzas se suman, las probabilidades no.*

## Pruébate

### Pruébate

- **¿Qué es la pareja $(T,J)$?**
  Respuesta: El tiempo hasta salir de la póliza y la causa por la que se sale; las causas compiten y la primera que ocurre manda.
- **¿Por qué se suman las fuerzas y no las probabilidades?**
  Respuesta: El evento «sale en $(t,t+h]$» es la unión disjunta de las causas, así que las tasas instantáneas se suman; las probabilidades de un año dependen de cuántos siguen en vigor, y sumar las $q'$ cuenta dos veces a quien podría salir por las dos.
- **¿Qué es una tabla de decremento único asociada?**
  Respuesta: La que tendría una población en la que solo actuara esa causa, con la misma fuerza; da la tasa absoluta $q'^{(j)}$.
- **¿Por qué $q^{(j)}\le q'^{(j)}$?**
  Respuesta: Porque en la tabla múltiple hay menos pólizas en vigor en cada instante, ya que las otras causas se llevan parte.
- **¿Qué pasa con $\sum q'$ a edades altas?**
  Respuesta: Puede pasar de 1: para muerte e invalidez de Emilia, a los 95 años vale 1,0142; la probabilidad correcta, $1-\prod p'$, nunca pasa de 1.
- **¿Qué diferencia hay entre distribución uniforme y fuerzas constantes?**
  Respuesta: Que la primera reparte uniformemente las salidas de cada causa en su tabla y la segunda supone fuerza constante; difieren en la cuarta cifra, y las dos dan el mismo $q^{(\tau)}$.
- **¿Por qué la caducidad baja la prima sin rescate?**
  Respuesta: Porque desplaza el peso de las primas a los años baratos y deja a la compañía el sobrante que los que caducan no recuperan: 64,16 frente a 72,15.
- **¿Cuándo no cambia la prima por caducidad?**
  Respuesta: Cuando el rescate es igual a la reserva: la prima sigue siendo la de equivalencia sin caducidad y la reserva también.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. En las tablas asociadas se supone que cada causa actúa con su propia fuerza y que las demás no la afectan. ¿Qué dice el resultado de no identificabilidad de los riesgos competitivos (Tsiatis, 1975) sobre lo que se puede saber con solo los pares $(T,J)$?
   Pista: busca «Tsiatis nonidentifiability competing risks».
2. ¿Qué es la función de incidencia acumulada (*cumulative incidence function*) y por qué no es lo mismo que $1-$ la función de Kaplan-Meier de una sola causa?
   Pista: busca «cumulative incidence competing risks Kaplan-Meier bias».
3. ¿Qué funciones se usan para modelar la caducidad dinámica: cuánto sube la tasa de caducidad cuando el rendimiento de mercado supera al que da la póliza?
   Pista: busca «dynamic lapse behaviour interest rates life insurance».
4. ¿Cómo mide la industria la persistencia (*persistency*) de los 13 y 25 meses y quiénes publican estudios de caducidad?
   Pista: busca «13-month persistency ratio life insurance».
5. ¿Cómo fija una norma de supervisión de seguros el valor mínimo de rescate (*nonforfeiture*) y qué tablas y tasas obliga a usar?
   Pista: busca «nonforfeiture law minimum cash surrender value».

## Para saber más

### Para saber más

- [Competing risks](https://en.wikipedia.org/wiki/Competing_risks) · el marco de la pareja (T,J) en estadística de supervivencia, en inglés
- [Failure rate](https://en.wikipedia.org/wiki/Failure_rate) · la tasa instantánea de salida, la fuerza de decremento, en inglés
- [Life table](https://en.wikipedia.org/wiki/Life_table) · las tablas de vida y de decrementos, en inglés
- [Cash surrender value](https://en.wikipedia.org/wiki/Cash_surrender_value) · el valor de rescate de una póliza, en inglés
- [Disability insurance](https://en.wikipedia.org/wiki/Disability_insurance) · el seguro de invalidez, en inglés
- [Accidental death and dismemberment insurance](https://en.wikipedia.org/wiki/Accidental_death_and_dismemberment_insurance) · el seguro de muerte e invalidez accidental, en inglés
- [Double indemnity](https://en.wikipedia.org/wiki/Double_indemnity_%28insurance%29) · la indemnización doble por muerte accidental, en inglés
- [Boole's inequality](https://en.wikipedia.org/wiki/Boole%27s_inequality) · la cota de la unión: la probabilidad de una unión no supera la suma, en inglés
- [Kaplan–Meier estimator](https://en.wikipedia.org/wiki/Kaplan%E2%80%93Meier_estimator) · el estimador de supervivencia con censura, en inglés
- [Cumulative incidence](https://en.wikipedia.org/wiki/Cumulative_incidence) · la probabilidad acumulada de cada causa en riesgos competitivos, en inglés
- [lifelines](https://lifelines.readthedocs.io/en/latest/) · biblioteca de Python de análisis de supervivencia, en inglés
- [Tablas de mortalidad de la Society of Actuaries](https://mort.soa.org/) · el repositorio público de tablas, con la SULT, en inglés
- [Life Insurance Marketing and Research Association (LIMRA)](https://www.limra.com/) · asociación de investigación de la industria, con estudios de persistencia, en inglés
