---
titulo: "Grupos al primer y al último fallecimiento"
curso: "Matemática actuarial"
posicion: "Capítulo 12 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Grupos al primer y al último fallecimiento

*Los padres de Emilia, Alicia (60) y Ramón (65), quieren una renta que dure mientras viva alguno de los dos; Emilia (35) y Esteban (38) contratan un seguro sobre las dos vidas. ¿Cuánto cuesta pagar mientras vivan los dos, y cuánto mientras viva al menos uno? Con la SULT y el 5 %, un dólar al año vale **12,3738** mientras vivan Alicia y Ramón y **16,0801** mientras viva alguno; para Emilia y Esteban, **18,0900** y **19,5604**. Las dos rentas suman lo mismo que las dos vidas por separado, y ese hecho, con una idea de inclusión y exclusión, ordena todo el capítulo: la vida conjunta (el grupo termina al primer fallecimiento), el último sobreviviente (termina al segundo), los grupos intermedios con la fórmula de Schuette-Nesbitt, y una demostración de que, con Gompertz o Makeham, dos vidas equivalen a una sola de 42,56 años. El seguro vitalicio de 100 000 dólares sobre Emilia y Esteban cuesta 13 857,13 si paga al primer fallecimiento y 6 855,09 si paga al último.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta aquí cada seguro y cada renta dependían de una sola vida. Pero muchas promesas dependen de varias: un seguro que protege a una pareja mientras los dos vivan, una renta que sigue mientras viva alguno de los dos, una pensión de sobreviviente. La parte 4 construye esos contratos sobre lo ya hecho: la supervivencia ${}_tp_x$ del [cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html), la tabla SULT (*Standard Ultimate Life Table*, tabla de vida última estándar) del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) con $i=5\,\%$, los seguros del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) y las rentas del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html). Este capítulo da la base para los grupos (el estado conjunto, el último sobreviviente y los grupos intermedios); el [cap. 13](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html) estudia quién muere primero y el [cap. 14](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html), las rentas que empiezan cuando una persona muere. De Probabilidad solo se usa que, si dos variables son independientes, la probabilidad de que ocurran las dos es el producto ([vectores aleatorios](https://aaramirez.github.io/mate-probabilidad/10-vectores-aleatorios.html)).

> **Imagínalo así.** Dos amigos van a una cena y la anfitriona pide que nadie se vaya hasta que el último haya terminado. Si el trato es «la cena dura mientras estemos los dos», se acaba cuando el primero se levanta; si es «dura mientras quede alguno», se acaba cuando se levanta el último. La vida de cada uno es la hora a la que se levanta. El grupo «mientras estemos los dos» es la vida conjunta; el grupo «mientras quede alguno», el último sobreviviente. En un seguro, lo que dura es el contrato, y la hora que importa es la del primer o la del segundo fallecimiento.

**Observación 12.1** (El caso de Emilia). Con esta parte el hilo del curso pasa de una vida a dos. **Emilia Tobar** cumple 35 años el 1 de marzo de 2028 y entra a **Seguros Ejemplo**; su pareja **Esteban Lugo** tiene 38. Contratan juntos seguros sobre las dos vidas (sus primas y reservas, en este capítulo; el orden de las muertes, en el [cap. 13](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html); la pensión que quedaría para Esteban, en el [cap. 14](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html)). Los padres de Emilia, **Alicia Tobar** (60) y **Ramón Tobar** (65), son la pareja de los laboratorios. Todo usa la SULT con $i=5\,\%$, vidas independientes y dólares.

## Vidas independientes y la tabla de mortalidad de varias vidas

Un **grupo de vidas** (*group of lives*, también *status*, estado) es un conjunto de personas $(x_1),\dots,(x_n)$ y una regla que dice cuándo «sigue en pie». Cada persona tiene su vida futura $T_{x_i}$ (cap. 4) y se supone que **las vidas son independientes**. La hipótesis es una simplificación: una pareja vive en la misma casa, se contagia, viaja junta y sufre los mismos accidentes, y hay evidencia de que la muerte de uno aumenta el riesgo del otro (el *efecto viudez*, *widowhood effect*). Modelar esa dependencia (con cópulas, *copulas*, que unen las vidas en una distribución conjunta, o con choques comunes, *common shocks*, un accidente que mata a ambos) es un tema de [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html); en la práctica de la tarificación se trabaja con vidas independientes y se absorbe el resto en los márgenes.

Con dos vidas $(x)$ y $(y)$ hay dos reglas básicas.

**Definición 12.2** (vida conjunta y último sobreviviente). La **vida conjunta** $(xy)$ (*joint life status*) sigue en pie mientras viven **las dos** personas, y termina al primer fallecimiento: su vida futura es $T_{xy}=\min(T_x,T_y)$. El **último sobreviviente** $(\overline{xy})$ (*last survivor status*) sigue mientras vive **al menos una** y termina al segundo fallecimiento: $T_{\overline{xy}}=\max(T_x,T_y)$. Con $K_{xy}=\lfloor T_{xy}\rfloor$ y $K_{\overline{xy}}=\lfloor T_{\overline{xy}}\rfloor$ los años completos de cada grupo.

La **tabla de varias vidas** no es una tabla nueva de mortalidad, sino el producto de columnas de la tabla de una vida. Para dos personas de edades $x$ y $y$ se arma, año a año, con la supervivencia de cada una y sus combinaciones. Con Emilia y Esteban:

| $t$ | ${}_tp_{35}$ | ${}_tp_{38}$ | conjunta | último |
|---|---|---|---|---|
| 10 | 0,994749 | 0,993469 | 0,988252 | 0,999966 |
| 20 | 0,982818 | 0,977495 | 0,960700 | 0,999613 |
| 30 | 0,950008 | 0,932344 | 0,885734 | 0,996618 |
| 40 | 0,855828 | 0,804622 | 0,688618 | 0,971832 |
| 50 | 0,614573 | 0,503238 | 0,309277 | 0,808535 |

Las dos últimas columnas son ${}_tp_{35:38}$ y ${}_tp_{\overline{35:38}}$. En cada fila, la conjunta está por debajo de las dos individuales y el último sobreviviente por encima. A los 50 años la probabilidad de que sigan juntos es 30,93 % y la de que viva al menos uno, 80,85 %. En cualquier instante, el par está en uno de **cuatro estados**: viven los dos, vive solo uno, vive solo el otro, o no vive ninguno. La conjunta es el primero; el último sobreviviente, cualquiera menos el último.

*Diagrama: **Los cuatro estados de un par.** Con $t=20$ años: viven los dos (96,07 %), solo Esteban (1,68 %), solo Emilia (2,21 %), ninguno (0,039 %). Las flechas llevan la fuerza de mortalidad de quien muere. No hay flecha directa de arriba a abajo: dos muertes en el mismo instante tienen probabilidad cero.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-1))

*Diagrama: **Dos rentas en una línea de tiempo.** Una renta de 12 000 dólares al año para Emilia (35) y Esteban (38). Arriba, mientras vivan los dos: la probabilidad de cada pago baja de 100 % hoy a 30,93 % en el año 50. Abajo, mientras viva al menos uno: sigue en 99,96 % a los 20 años y 80,85 % a los 50. El alto de cada flecha es la probabilidad.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-2))

La SULT es una tabla de **asegurados** (cap. 5): las cifras de este capítulo son las de una cartera selecta, con menos mortalidad que la del país.

## El estado de vida conjunta: supervivencia y fuerza de mortalidad

**Teorema 12.3** (supervivencia y fuerza de la vida conjunta). Si $T_x$ y $T_y$ son independientes, entonces

1. ${}_tp_{xy}={}_tp_x\,{}_tp_y$;
2. $\mu_{xy}(t)=\mu_{x+t}+\mu_{y+t}$, la fuerza de mortalidad del grupo a los $t$ años;
3. la densidad de $T_{xy}$ es $f_{T_{xy}}(t)={}_tp_{xy}\,\bigl(\mu_{x+t}+\mu_{y+t}\bigr)$.

**Demostración · [Teorema 12.3](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-conj).** (1) El grupo sigue en pie a los $t$ años cuando las dos personas viven: $\{T_{xy}>t\}=\{T_x>t\}\cap\{T_y>t\}$, y por independencia

$$
P(T_{xy}>t)=P(T_x>t)\,P(T_y>t).
$$

(2) La fuerza de mortalidad es $\mu=-\frac{d}{dt}\ln S(t)$ para una supervivencia $S$ (cap. 4). Con $S(t)={}_tp_x\,{}_tp_y$, $\ln S=\ln{}_tp_x+\ln{}_tp_y$, y al derivar cada sumando se obtiene $\mu_{x+t}$ y $\mu_{y+t}$. (3) La densidad es $S(t)\,\mu_{xy}(t)$, también por el cap. 4. $\blacksquare$

∎

Las probabilidades de morir se **suman** (la fuerza) y las de sobrevivir se **multiplican** (la supervivencia): son la misma ley vista en dos escalas. En el primer año, $q_{xy}=1-p_xp_y=q_x+q_y-q_xq_y$: con la SULT, $q_{35}=0{,}000391$ y $q_{38}=0{,}000463$ dan $q_{35:38}=0{,}000854$, casi la suma, porque la probabilidad de que mueran los dos en el mismo año es del orden de $10^{-7}$. Las fuerzas se suman exactamente: $\mu_{35}=0{,}000382$ y $\mu_{38}=0{,}000449$ dan $\mu_{35:38}(0)=0{,}000831$.

El resto se calcula como en el cap. 7 y 8, con ${}_kp_{xy}$ en lugar de ${}_kp_x$. La **renta vitalicia conjunta** anticipada de un dólar al año, mientras vivan los dos, es

$$
\ddot a_{xy}=\sum_{k=0}^{\infty}v^k\,{}_kp_{xy},\tag{12.1}
$$

y el **seguro conjunto** (*joint life insurance*), que paga 1 al final del año del primer fallecimiento, es $A_{xy}=\sum_{k\ge0}v^{k+1}\,P(K_{xy}=k)$. Como $P(K_{xy}=k)={}_kp_{xy}-{}_{k+1}p_{xy}$ (la misma cuenta del cap. 7 con $T_{xy}$ en lugar de $T_x$), la relación de la renta con el seguro se cumple igual:

**Proposición 12.4** (la relación A = 1 − d ä vale para cualquier grupo). $A_{xy}=1-d\,\ddot a_{xy}$, con $d=i/(1+i)$.

**Demostración · [Proposición 12.4](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-aaxy).** $A_{xy}=\sum_{k\ge0}v^{k+1}\,{}_kp_{xy}-\sum_{k\ge0}v^{k+1}\,{}_{k+1}p_{xy}=v\,\ddot a_{xy}-(\ddot a_{xy}-1)=1-(1-v)\,\ddot a_{xy}$, porque la segunda suma es $\ddot a_{xy}$ sin su primer término, ${}_0p_{xy}=1$, y $1-v=d$. $\blacksquare$

∎

Con la SULT: $\ddot a_{35:38}=18{,}090002$ y $A_{35:38}=1-0{,}047619\cdot18{,}090002=0{,}138571$, es decir, **13 857,13 dólares** por 100 000 pagados al primer fallecimiento de Emilia o Esteban. Cada uno solo: $A_{35}=0{,}096535$ y $A_{38}=0{,}110588$. El seguro conjunto es más caro que cualquiera de los dos porque paga en cuanto muera *alguno*.

El número de años que dura el grupo es la **esperanza de vida conjunta**, $\mathring e_{xy}=\int_0^\infty{}_tp_{xy}\,dt$ (el cap. 4 con ${}_tp_{xy}$): 43,56 años para Emilia y Esteban, frente a 51,17 de ella y 48,23 de él. Y para los padres, 19,46 años.

*Diagrama: **Alicia (60) y Ramón (65).** Las cuatro curvas de supervivencia a 50 años. A los 20 años: Alicia 78,29 %, Ramón 64,69 %, conjunta 50,65 % y último sobreviviente 92,34 %. Debajo, las esperanzas de vida: conjunta 19,46 y último sobreviviente 30,49, que suman 49,95, la suma de las dos vidas solas.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-3))

## El estado del último sobreviviente y su relación con el conjunto

El último sobreviviente sigue mientras viva al menos una de las dos personas. Su supervivencia sale de la inclusión y exclusión: para dos sucesos, $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.

**Proposición 12.5** (supervivencia del último sobreviviente). ${}_tp_{\overline{xy}}={}_tp_x+{}_tp_y-{}_tp_{xy}=1-{}_tq_x\,{}_tq_y$.

**Demostración · [Proposición 12.5](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-ultimo).** $\{T_{\overline{xy}}>t\}=\{T_x>t\}\cup\{T_y>t\}$, y $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ da la primera igualdad con ${}_tp_{xy}$ por la parte (1) del [Teorema 12.3](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-conj). Para la segunda, el complemento es que mueran los dos antes de $t$: $P(T_x\le t,\,T_y\le t)={}_tq_x\,{}_tq_y$ por independencia. $\blacksquare$

∎

En el caso de los padres, a los 20 años: ${}_{20}p_{60}=0{,}782924$, ${}_{20}p_{65}=0{,}646913$ y ${}_{20}p_{60:65}=0{,}506484$, así que la del último sobreviviente es $0{,}782924+0{,}646913-0{,}506484=0{,}923353$.

La **fuerza de mortalidad del último sobreviviente** no es una suma simple: es el cociente de la densidad entre la supervivencia,

$$
\mu_{\overline{xy}}(t)=\frac{f_x(t)+f_y(t)-f_{xy}(t)}{{}_tp_x+{}_tp_y-{}_tp_{xy}},\tag{12.2}
$$

porque su densidad es $-\frac{d}{dt}$ de la supervivencia, es decir, la suma de las densidades de $T_x$ y $T_y$ menos la de $T_{xy}$, con $f_x(t)={}_tp_x\,\mu_{x+t}$ y $f_{xy}(t)={}_tp_{xy}\,\mu_{xy}(t)$. Es una combinación de $\mu_{x+t}$ y $\mu_{y+t}$ con pesos que suman menos de 1 (los de $({}_tp_x-{}_tp_{xy})/{}_tp_{\overline{xy}}$ y su par), por eso con vidas iguales es menor que ambas (ejercicio 3), y **no** tiene la forma de una ley de Gompertz o Makeham (sección 6).

El resultado central del capítulo es que el último sobreviviente no necesita fórmulas propias: está determinado por la conjunta y las vidas individuales.

**Teorema 12.6** (conjunta más último sobreviviente = las dos vidas solas). Para cualquier plazo y cualquier tasa:

$$
\ddot a_{xy}+\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y,\qquad A_{xy}+A_{\overline{xy}}=A_x+A_y,\qquad \mathring e_{xy}+\mathring e_{\overline{xy}}=\mathring e_x+\mathring e_y.\tag{12.3}
$$

También valen para las rentas y seguros temporales.

**Demostración · [Teorema 12.6](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-suma).** Por [Proposición 12.5](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-ultimo), ${}_kp_{xy}+{}_kp_{\overline{xy}}={}_kp_x+{}_kp_y$ para cada $k$ (y para cada $t$ real). Multiplicando por $v^k$ y sumando, sale la de las rentas; sumando sobre $0\le k<n$, la de las temporales. La de los seguros sigue de $A=1-d\ddot a$ ([Proposición 12.4](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-aaxy), válida para cualquier grupo): $A_{xy}+A_{\overline{xy}}=2-d(\ddot a_{xy}+\ddot a_{\overline{xy}})=2-d(\ddot a_x+\ddot a_y)=A_x+A_y$. La de las esperanzas se obtiene al integrar ${}_tp_{xy}+{}_tp_{\overline{xy}}={}_tp_x+{}_tp_y$ en $t$. $\blacksquare$

∎

Hay una razón más profunda: de las dos edades de muerte, una es la primera y la otra es la última, y juntas son las mismas dos de siempre. Por eso, para cualquier beneficio que sume una cantidad por la primera muerte y la misma función por la segunda, el total es el de las dos vidas solas. Con Emilia y Esteban: $\ddot a_{\overline{35:38}}=18{,}972774+18{,}677659-18{,}090002=19{,}560431$ y $A_{\overline{35:38}}=0{,}096535+0{,}110588-0{,}138571=0{,}068552$ (con más cifras, $0{,}068551$), es decir, **6 855,09 dólares** por 100 000 pagados al segundo fallecimiento. Con los padres: $\ddot a_{60:65}=12{,}373812$ y $\ddot a_{\overline{60:65}}=16{,}080052$, que suman $28{,}453864=14{,}904074+13{,}549790$.

> **Laboratorio interactivo: Una pareja de 60 y 65 años: mira las supervivencias individual, conjunta y del último sobreviviente en la misma gráfica**
>
> Con los deslizadores de las dos edades (de 20 a 90) y el de los años desde hoy, el laboratorio dibuja con la SULT las curvas de supervivencia de cada vida, de la vida conjunta (el producto) y del último sobreviviente (uno menos el producto de las probabilidades de morir), y a la derecha los cuatro estados del par en áreas apiladas: viven las dos, solo la primera, solo la segunda y ninguna. La lectura da las probabilidades a los $t$ años, las esperanzas de vida conjunta y del último sobreviviente, y las rentas vitalicias de cada grupo. Empieza con Alicia (60) y Ramón (65). ¿En cuántos años baja por debajo del 50 % la probabilidad de que vivan los dos? ¿Cuánto vale la renta del último sobreviviente frente a la conjunta? ¿Qué le pasa a la distancia entre las dos curvas cuando las edades se parecen o se separan?
>
> SULT, i = 5 %, vidas independientes. La conjunta es el producto de las dos curvas; el último sobreviviente es uno menos el producto de las probabilidades de morir. A la derecha, los cuatro estados del par: la conjunta es el área de abajo, y el último sobreviviente, todo lo que no es «ninguna».
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-lab-1

> **Laboratorio interactivo: Conjunto y último sobreviviente: mueve las edades y comprueba que sus primas únicas suman lo mismo que las de las dos vidas por separado**
>
> Con el selector de producto (seguro vitalicio, renta vitalicia, seguro temporal o renta temporal), las dos edades, la tasa y el plazo, el laboratorio calcula con la SULT el valor de la vida conjunta, del último sobreviviente y de cada vida sola, y apila los dos primeros contra los dos últimos: las dos columnas miden lo mismo. A la derecha, los cuatro valores según la edad de la segunda vida. La lectura trae la diferencia entre las dos sumas, que es cero, y los montos en dólares. Comienza con Emilia (35) y Esteban (38). ¿Cuánto cuesta el seguro al primer fallecimiento y cuánto al último? ¿Qué ocurre con la diferencia al subir la tasa o al cambiar el plazo? ¿En qué producto el último sobreviviente vale menos que la conjunta?
>
> Un solo hecho explica la igualdad: de las dos edades de muerte, una es la primera y la otra es la última, y juntas son las mismas dos de siempre. Por eso conjunta + último sobreviviente = x sola + y sola, para cualquier producto, tasa y plazo.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-lab-2

## La variable Z para grupos, su densidad, posición y dispersión

Como en el cap. 7, el pago de un seguro es una variable aleatoria. Si el seguro paga 1 al final del año del primer fallecimiento, el valor actual es $Z_{xy}=v^{K_{xy}+1}$; si paga al del último, $Z_{\overline{xy}}=v^{K_{\overline{xy}}+1}$. Sus esperanzas son $A_{xy}$ y $A_{\overline{xy}}$. Para ver cómo se reparte, hace falta la distribución de los años:

**Proposición 12.7** (distribución de la duración de un grupo). $P(K_{xy}=k)={}_kp_{xy}-{}_{k+1}p_{xy}$ y $P(K_{\overline{xy}}=k)={}_kp_{\overline{xy}}-{}_{k+1}p_{\overline{xy}}$. Las densidades continuas son

$$
f_{T_{xy}}(t)={}_tp_{xy}\,(\mu_{x+t}+\mu_{y+t}),\qquad f_{T_{\overline{xy}}}(t)=f_{T_x}(t)+f_{T_y}(t)-f_{T_{xy}}(t),\tag{12.4}
$$

con $f_{T_x}(t)={}_tp_x\,\mu_{x+t}$.

**Demostración · [Proposición 12.7](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-kz).** El suceso $K=k$ es $k\le T<k+1$, de probabilidad ${}_kp-{}_{k+1}p$ con la supervivencia del grupo. La densidad es menos la derivada de la supervivencia: para $T_{xy}$ es ${}_tp_{xy}\,\mu_{xy}(t)$ por el [Teorema 12.3](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-conj), y para $T_{\overline{xy}}$ sale de derivar ${}_tp_x+{}_tp_y-{}_tp_{xy}$ ([Proposición 12.5](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-ultimo)). $\blacksquare$

∎

La **posición** de $T_{xy}$ y $T_{\overline{xy}}$ se resume con la media (la esperanza de vida del grupo), y la mediana; la **dispersión**, con la desviación. Con la SULT, para Emilia y Esteban:

|  | media | mediana | desviación |
|---|---|---|---|
| Emilia sola ($T_{35}$) | 51,17 | 53,07 | 11,15 |
| primer fallecimiento ($T_{xy}$) | 43,56 | 45,42 | 11,03 |
| último sobreviviente ($T_{\overline{xy}}$) | 55,84 | 56,61 | 7,26 |

El primer fallecimiento ocurre antes que la muerte de cualquiera de los dos solos y el último, después. Además, el último sobreviviente es **menos disperso** que una vida sola: las muertes tempranas de una persona quedan tapadas por la vida de la otra, y solo cuenta la segunda muerte.

*Diagrama: **El plano $(T_x,T_y)$.** La vida de Emilia en el eje horizontal, la de Esteban en el vertical. El cuadrante de arriba a la derecha de $(30,30)$ es «viven los dos» (88,57 %); el cuadrado de abajo a la izquierda, «murieron los dos» (0,34 %). El borde verde en forma de L es donde el mínimo vale 30; el naranja, donde el máximo vale 30.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-4))

*Diagrama: **Densidades de la vida futura.** Las de Emilia y Esteban solos (rayadas), la del primer fallecimiento (media 43,56, desviación 11,03) y la del último sobreviviente (media 55,84, desviación 7,26). Cada banda es la media más y menos una desviación; el punto sobre el eje es la mediana.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-5))

La dispersión de $Z$ sigue la misma regla que en el cap. 7: $\operatorname{Var}(Z)={}^2A-A^2$, con ${}^2A$ calculado con la tasa $i'=2i+i^2=10{,}25\,\%$. Para el vitalicio de 100 000 dólares de Emilia y Esteban (la desviación es la de $100\,000\,Z$):

|  | $A$ | prima única | ${}^2A$ | desviación | desv. / media |
|---|---|---|---|---|---|
| al primer fallecimiento | $0{,}138571$ | 13 857,13 | $0{,}030550$ | 10 652,47 | 0,77 |
| al último | $0{,}068551$ | 6 855,09 | $0{,}005580$ | 2 967,70 | 0,43 |

El seguro conjunto es más caro y más variable: paga pronto, y en 3,9 % de los casos ya en los primeros 20 años. El del último paga tarde, cuando el descuento es mayor, y casi siempre dentro de un rango estrecho. La variable de la renta, $Y=(1-Z)/d$, tiene $\operatorname{Var}(Y)=\operatorname{Var}(Z)/d^2$: 2,24 años de pago de desviación para la renta conjunta de Emilia y Esteban y 0,62 para la del último sobreviviente.

*Diagrama: **La distribución de $Z$ para Emilia y Esteban.** A la izquierda, el seguro vitalicio al primer fallecimiento: media 13 857,13 y desviación 10 652,47. A la derecha, al último: media 6 855,09 y desviación 2 967,70. Cada barra suma la probabilidad de los años de muerte cuyo valor actual cae en ese intervalo.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-6))

## Grupos intermedios: al menos k de n vivos y la fórmula de Schuette-Nesbitt

Con tres o más personas hay estados entre «viven todas» y «vive alguna». Los cuatro adultos de la familia de Emilia son $x_1=35$, $x_2=38$, $x_3=60$ y $x_4=65$. El estado **«al menos $k$ de $n$ vivos»** (*at least $k$ of $n$ survivors*) sigue mientras no hayan muerto más de $n-k$. Con $k=n$ es la vida conjunta; con $k=1$, el último sobreviviente. Sea $N_t$ el número de vivos a los $t$ años; el grupo sigue en pie si $N_t\ge k$.

La supervivencia del estado se arma con **sumas de vidas conjuntas**: para cada $j$, sea

$$
S_j(t)=\sum_{|J|=j}\;{}_tp_{J},\tag{12.5}
$$

donde ${}_tp_J$ es la probabilidad de que sigan vivas a los $t$ años todas las personas del subgrupo $J$ (la supervivencia conjunta del subgrupo), y la suma recorre los $\binom nj$ subgrupos de $j$ personas. Por ejemplo, $S_1$ es la suma de las $n$ supervivencias individuales, $S_n$ es la conjunta de todas.

**Teorema 12.8** (fórmula de Schuette-Nesbitt). Sea $N$ el número de sucesos $A_1,\dots,A_n$ que ocurren y $S_j=\sum_{|J|=j}P\bigl(\bigcap_{i\in J}A_i\bigr)$. Para cualquier sucesión de números $c_0,\dots,c_n$,

$$
E[c_N]=\sum_{j=0}^{n}\Delta^jc_0\;S_j,\qquad \Delta^jc_0=\sum_{m=0}^{j}(-1)^{j-m}\binom jm c_m,\tag{12.6}
$$

con $S_0=1$. En particular, para $c_m=\mathbf 1\{m\ge k\}$:

$$
P(N\ge k)=\sum_{j=k}^{n}(-1)^{j-k}\binom{j-1}{k-1}\,S_j.\tag{12.7}
$$

**Demostración · [Teorema 12.8](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-sn).** Sea $I_J$ el indicador de que ocurren todos los sucesos de $J$. Si ocurren exactamente $N$ sucesos, el número de subconjuntos $J$ de tamaño $j$ cuyos sucesos ocurren todos es $\binom Nj$ (se eligen $j$ de los $N$ que ocurrieron): $\binom Nj=\sum_{|J|=j}I_J$, de donde $E\binom Nj=S_j$. Ahora, con el operador de desplazamiento $\mathcal Ec_m=c_{m+1}$ y la diferencia $\Delta=\mathcal E-1$ (que conmutan), $c_N=\mathcal E^Nc_0=(1+\Delta)^Nc_0=\sum_{j}\binom Nj\Delta^jc_0$, la fórmula de Newton. Tomando esperanza, $E[c_N]=\sum_j\Delta^jc_0\,E\binom Nj=\sum_j\Delta^jc_0\,S_j$. Para $c_m=\mathbf 1\{m\ge k\}$, $\Delta^jc_0=\sum_{m=k}^{j}(-1)^{j-m}\binom jm=0$ si $j<k$. Si $j\ge k$, como $\sum_{m=0}^{j}(-1)^m\binom jm=0$ para $j\ge1$, se tiene $\sum_{m=k}^j(-1)^{j-m}\binom jm=-\sum_{m=0}^{k-1}(-1)^{j-m}\binom jm=(-1)^{j-k}\binom{j-1}{k-1}$, por la identidad $\sum_{m=0}^{k-1}(-1)^m\binom jm=(-1)^{k-1}\binom{j-1}{k-1}$, que sale de $\binom jm=\binom{j-1}{m}+\binom{j-1}{m-1}$ al telescopar. $\blacksquare$

∎

Los casos extremos son los ya vistos. Con $k=n$ la fórmula da $S_n$, la conjunta. Con $k=1$, $P(N\ge1)=S_1-S_2+S_3-\cdots$, la inclusión y exclusión: para dos vidas, ${}_tp_x+{}_tp_y-{}_tp_{xy}$, es decir, [Proposición 12.5](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-ultimo). La nueva información está en los $k$ intermedios.

**Ejemplo 12.9** (los cuatro adultos de la familia a 30 años). Con la SULT, a $t=30$ años: $S_1=2{,}539256$ (la suma de las cuatro supervivencias), $S_2=2{,}219213$ (las seis parejas), $S_3=0{,}764344$ (los cuatro tríos) y $S_4=0{,}085875$ (los cuatro). La probabilidad de que vivan al menos dos es

$$
P(N\ge2)=S_2-2S_3+3S_4=2{,}219213-1{,}528688+0{,}257626=0{,}948151,
$$

la misma que sale directo de la distribución del número de vivos. Al menos tres, $S_3-3S_4=0{,}506718$; los cuatro, $S_4=0{,}085875$; al menos uno, $S_1-S_2+S_3-S_4=0{,}998512$. A 20 años: al menos dos, 0,996827; al menos tres, 0,906774; los cuatro, 0,486579.

*Diagrama: **Schuette-Nesbitt con los cuatro adultos.** A la izquierda, la probabilidad de que vivan exactamente 0, 1, 2, 3 o 4 a los 20 y a los 30 años. A la derecha, la cuenta de $P(N\ge2)$ a 30 años con solo supervivencias conjuntas: $S_2-2S_3+3S_4=0{,}948151$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-7))

La misma fórmula calcula rentas y seguros. Una renta de 1 al año mientras vivan al menos $k$ de las $n$ personas vale $\ddot a^{[k]}=\sum_{t\ge0}v^t\,P(N_t\ge k)$. Con los cuatro adultos: $19{,}569245$ para $k=1$, $18{,}478075$ para $k=2$, $15{,}851998$ para $k=3$ y $12{,}204980$ para $k=4$. Su suma, $66{,}104297$, es la de las cuatro rentas individuales, porque $\sum_{k=1}^nP(N\ge k)=E[N]=S_1$: es la identidad de [Teorema 12.6](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-suma) para $n$ vidas. Una renta familiar de 12 000 dólares al año mientras vivan al menos dos de los cuatro vale $12\,000\cdot18{,}478075=221\,736{,}90$ dólares hoy.

> **Laboratorio interactivo: Schuette-Nesbitt: elige k y n y mira armarse con la fórmula la probabilidad de que al menos k sigan vivos**
>
> Con los deslizadores del número de vidas $n$ (de 2 a 5), de $k$ y de los años $t$, y las edades en cajas numéricas (empiezan con 35, 38, 60, 65 y 70), el laboratorio calcula las sumas $S_j$ de vidas conjuntas con la SULT. Antes de sumar, apuesta la probabilidad con el deslizador; luego «Sumar el siguiente término» agrega, uno por uno, los términos $(-1)^{j-k}\binom{j-1}{k-1}S_j$ y la suma parcial se acerca a la probabilidad directa, calculada con la distribución del número de vivos, que se muestra en el segundo gráfico. «Comprobar todo» muestra la diferencia, que es cero. ¿Cuántos términos entran para $k=2$ con cuatro vidas? ¿Qué pasa con los signos? ¿Para qué $k$ la fórmula tiene un solo término?
>
> S_j es la suma, sobre todos los grupos de j vidas, de la probabilidad de que las j sigan vivas a los t años (una vida conjunta de cada grupo). La fórmula P(N ≥ k) = Σ (−1)^(j−k)·C(j−1, k−1)·S_j, de j = k a n, arma la probabilidad con solo vidas conjuntas. Las edades iniciales son las de los cuatro adultos de la familia.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-lab-3

## Gompertz y Makeham: reemplazar un grupo por una sola vida equivalente (demostración)

Calcular una renta conjunta exige recorrer dos tablas a la vez. Con una ley de mortalidad que tenga forma exponencial hay un atajo: el grupo se **reemplaza por una sola vida de una edad equivalente**. La ley de Gompertz (cap. 6) es $\mu_x=Bc^x$ y la de Makeham, $\mu_x=A+Bc^x$; la SULT es de Makeham con $A=0{,}00022$, $B=0{,}0000027$ y $c=1{,}124$.

**Teorema 12.10** (la edad equivalente de Gompertz). Si $\mu_x=Bc^x$, la vida conjunta de $(x_1),\dots,(x_n)$ tiene la misma supervivencia que una sola vida de edad $w$ con

$$
c^w=c^{x_1}+\cdots+c^{x_n}.\tag{12.8}
$$

En particular, ${}_tp_{x_1\cdots x_n}={}_tp_w$ para todo $t$ y $\ddot a_{x_1\cdots x_n}=\ddot a_w$.

**Demostración · [Teorema 12.10](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-gomp).** Por el [Teorema 12.3](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-conj) (extendido a $n$ vidas), $\mu_{x_1\cdots x_n}(t)=\sum_iBc^{x_i+t}=B\,c^t\sum_ic^{x_i}=B\,c^t\,c^w=Bc^{w+t}=\mu_{w+t}$. Dos grupos con la misma fuerza de mortalidad en todo $t$ tienen la misma supervivencia, porque ${}_tp=\exp(-\int_0^t\mu)$ (cap. 4). Con la misma supervivencia, cualquier renta o seguro del grupo es igual al de la vida $w$. $\blacksquare$

∎

La SULT trae además la constante $A$. Con Makeham el resultado sigue siendo exacto, pero con un cambio:

**Teorema 12.11** (Makeham: la edad equivalente y el término doble). Si $\mu_x=A+Bc^x$, con $c^w=c^x+c^y$ se cumple $\mu_{xy}(t)=A+\mu_{w+t}$ y por tanto

$$
{}_tp_{xy}=e^{-At}\,{}_tp_w,\qquad \ddot a_{xy}=\ddot a_w\ \text{ calculada con }\ i'=(1+i)e^{A}-1.\tag{12.9}
$$

El seguro se obtiene de $A_{xy}=1-d\,\ddot a_{xy}$ con el $d$ de la tasa original. Con $n$ vidas, $c^w=\sum c^{x_i}$ y el factor es $e^{-(n-1)At}$.

**Demostración · [Teorema 12.11](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-make).** $\mu_{xy}(t)=\mu_{x+t}+\mu_{y+t}=2A+B\,c^t(c^x+c^y)=2A+Bc^{w+t}=A+(A+Bc^{w+t})=A+\mu_{w+t}$. Integrando de $0$ a $t$, ${}_tp_{xy}=\exp(-At-\int_0^t\mu_{w+s}ds)=e^{-At}\,{}_tp_w$. Entonces $\ddot a_{xy}=\sum_kv^ke^{-Ak}\,{}_kp_w=\sum_k(ve^{-A})^k\,{}_kp_w$, y $ve^{-A}=1/(1+i')$ con $1+i'=(1+i)e^{A}$. $\blacksquare$

∎

Para Emilia y Esteban: $c^{35}=59{,}8165$ y $c^{38}=84{,}9415$ suman $144{,}7580$, de donde $w=42{,}5606$. Las dos fuerzas de $0{,}000382+0{,}000449=0{,}000831$ son las de una sola vida de 42,56 años más $A$: $\mu_{42,56}+A=0{,}000831$. Es como si la pareja fuera una persona de 42,56 años (7,56 mayor que Emilia, 4,56 que Esteban) con el riesgo de accidente duplicado. La tasa es $i'=5{,}0231\,\%$ y

$$
\ddot a_{35:38}=\ddot a_{42{,}56}\ \text{ al }5{,}0231\,\%=18{,}090002,
$$

igual a la suma directa, en los seis decimales. Si se olvida el término $A$ y se calcula $\ddot a_{42,56}$ al 5 %, sale $18{,}146492$, un error de 0,31 %. Para los padres de Emilia, $w=68{,}7899$ ($c^{60}+c^{65}$), $\ddot a_w$ al 5 % da $12{,}396999$ (error de 0,19 %) y a $i'$ da $12{,}373812$, exacto.

*Diagrama: **De dos vidas a una.** La suma de las fuerzas de mortalidad, la edad equivalente $c^w=c^x+c^y$, el término $A$ de más y la renta de una sola vida con la tasa $i'=5{,}0231\,\%$. Debajo, los números de Emilia y Esteban: $w=42{,}5606$ y $\ddot a_{35:38}=18{,}090002$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-8))

El atajo vale exactamente con la SULT porque es de Makeham. Con una tabla observada (la del país, por ejemplo) es una aproximación, tan buena como el ajuste de Makeham; antes de las computadoras, una sola tabla de una vida con edades equivalentes bastaba para calcular las rentas de cualquier pareja. **No hay edad equivalente para el último sobreviviente**: su fuerza [(12.2)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-muultimo) no es de la forma Gompertz o Makeham. Pero no hace falta: se obtiene de la conjunta por [(12.3)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-suma).

> **Laboratorio interactivo: Con Gompertz, mueve las edades y mira la edad equivalente de una sola vida**
>
> Con los deslizadores de las dos edades (de 20 a 90), el laboratorio calcula $w$ con $c^w=c^x+c^y$ y compara, con la SULT, la renta conjunta exacta $\ddot a_{xy}$, la de la vida de edad $w$ al 5 % (con el error) y la de la misma vida con la tasa $i'$ que absorbe el término $A$ de Makeham. A la izquierda dibuja, en escala logarítmica, la fuerza de mortalidad del par y la de la vida equivalente más $A$, que coinciden. A la derecha, el error de olvidar el término $A$ según la edad de la segunda vida. Empieza con Emilia (35) y Esteban (38) y con $w=42{,}5606$. ¿Qué pasa con $w$ cuando las dos edades son iguales? ¿Cuánto mayor es $w$ que la edad mayor del par? ¿Con qué edades el error de ignorar $A$ es mayor?
>
> La fuerza de mortalidad de Gompertz y Makeham, μ = A + B·c^x, tiene una parte que crece exponencialmente. Sumar las fuerzas de dos vidas suma sus partes exponenciales: c^w = c^x + c^y. El término A se suma dos veces: el par equivale a una vida de edad w a la que se le agrega un A más. A la derecha: el error de ignorar ese A extra, con la primera vida fija en x.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-lab-4

## Funciones conmutativas, primas anuales y reservas de grupos

**Conmutativos de dos vidas.** Con una diferencia de edades fija $m=y-x$ (3 años para Emilia y Esteban, 5 para sus padres), las columnas de la tabla conjunta son

$$
l_{x:x+m}=\frac{l_x\,l_{x+m}}{l_{20}},\qquad D_{x:x+m}=v^x\,l_{x:x+m},\qquad N_{x:x+m}=\sum_{k\ge0}D_{x+k:x+k+m}.\tag{12.10}
$$

Como ${}_kp_{xy}=l_{x+k}l_{y+k}/(l_xl_y)$ y $v^k=v^{x+k}/v^x$, resulta ${}_kp_{xy}\,v^k=D_{x+k:y+k}/D_{x:y}$ y, sumando,

$$
\ddot a_{xy}=\frac{N_{x:x+m}}{D_{x:x+m}}.\tag{12.11}
$$

Con la SULT, para Emilia y Esteban: $l_{35:38}=98\,992{,}60$, $D_{35:38}=17\,946{,}40$ y $N_{35:38}=324\,650{,}36$, y $\ddot a_{35:38}=324\,650{,}36/17\,946{,}40=18{,}090002$. Diez años después, $\ddot a_{45:48}=16{,}508771$. Se necesita un juego de columnas por cada diferencia de edades; para el último sobreviviente no, porque $\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y-\ddot a_{xy}$ por [(12.3)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-suma), con los conmutativos de una vida del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html).

*Diagrama: **Del producto de dos columnas a la prima.** $l_xl_{x+3}$, el descuento $D$, la suma hacia atrás $N$ y la renta conjunta; el último sobreviviente por [(12.3)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-suma); los seguros por $A=1-d\ddot a$ y las primas anuales por cociente. Con Emilia y Esteban.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-9))

**Primas anuales.** La prima neta de un seguro de grupo sigue el principio de equivalencia (cap. 9): el valor actual de las primas iguala el del beneficio. Hay dos formas de cobrar, según *hasta cuándo* se pagan: mientras viva el grupo que se asegura, o solo mientras vivan los dos. Para el vitalicio de 100 000 dólares sobre Emilia y Esteban:

- **al primer fallecimiento**, con prima mientras vivan los dos: $P=100\,000\,A_{xy}/\ddot a_{xy}=766{,}01$ dólares al año;
- **al último**, con prima mientras vivan los dos: $100\,000\,A_{\overline{xy}}/\ddot a_{xy}=378{,}94$; con prima mientras viva alguno: $100\,000\,A_{\overline{xy}}/\ddot a_{\overline{xy}}=350{,}46$.

Para los padres, con prima mientras vivan los dos: 3 319,68 (conjunta) y 1 893,38 (último). Pagar la prima solo hasta el primer fallecimiento la hace más alta, porque deja menos años para cobrarla.

**Reservas de grupos.** La reserva depende de **en qué estado** está el grupo (cap. 10). Para el seguro al último sobreviviente con prima mientras vivan los dos, al tiempo $t$ hay tres posibilidades: viven los dos, vive solo $(x)$ o vive solo $(y)$. Con $P$ la prima:

**Proposición 12.12** (reservas de un seguro al último sobreviviente). Si viven los dos: ${}_tV=100\,000\,A_{\overline{x+t:y+t}}-P\,\ddot a_{x+t:y+t}$. Si ha muerto uno, no hay más primas y la reserva es la de un vitalicio de la persona que queda: $100\,000\,A_{y+t}$ si vive solo $(y)$, y $100\,000\,A_{x+t}$ si vive solo $(x)$. Para el seguro conjunto (que termina al primer fallecimiento), la reserva es $100\,000\,A_{x+t:y+t}-P\,\ddot a_{x+t:y+t}$ mientras viven los dos.

La primera fórmula es la reserva prospectiva del cap. 10 con la renta y el seguro del grupo a las edades $x+t$ e $y+t$; las otras dos son el hecho de que, al primer fallecimiento, el contrato se convierte en un seguro de una sola vida. Con Emilia y Esteban, la reserva con los dos vivos es 4 848,01 al año 10, 12 492,57 al 20 y 24 081,89 al 30. Si muere Emilia al año 10, la reserva salta a 17 329,81 (el vitalicio de Esteban a los 48 años); si muere Esteban, a 15 160,89 (el de Emilia a los 45). El salto es el pasivo que aparece de golpe al primer fallecimiento. Para el seguro conjunto, 8 740,91, 21 482,93 y 38 424,47 en los años 10, 20 y 30.

*Diagrama: **Reserva del seguro al último sobreviviente.** Tres curvas según el estado del par: con los dos vivos (sube de 0 a 24 081,89 en 30 años), con solo Emilia viva y con solo Esteban vivo (la de un vitalicio de esa edad). Prima de 378,94 dólares al año mientras vivan los dos.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#12-diagrama-10))

> **En la práctica.** **Dónde vive esto.** Las pensiones de sobreviviente, los seguros de vida de dos personas («segundo fallecimiento», *second-to-die*, usados en la planeación patrimonial, *estate planning*, para ordenar la herencia) y las rentas de jubilación conjuntas se valoran con estos grupos. En R, `lifecontingencies` trae `axyzn` y `Axyzn` con el argumento `status = "joint"` o `"last"`; en Python, las rentas de un grupo son un producto de vectores de `tpx` como se ve en la práctica. Las plataformas comerciales de modelación actuarial (por ejemplo, Prophet) calculan los beneficios de sobrevivientes dentro de la proyección de cada póliza, con edades de ambos miembros; la administración de las pólizas conjuntas está en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

### Práctica (en la terminal): Calcula en R con lifecontingencies la renta conjunta y la de último sobreviviente de una pareja

Vas a calcular en Python la renta y el seguro de la vida conjunta y del último sobreviviente de Emilia y Esteban y de Alicia y Ramón, comprobar que su suma es la de las dos vidas solas, la edad equivalente de Gompertz con el término de Makeham, una cartera simulada con semilla 2026 y la fórmula de Schuette-Nesbitt con los cuatro adultos; después harás lo esencial en R con `lifecontingencies` (`axyzn` con `status = "joint"` y `"last"`). Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado y `act.py` descargado (si ya lo hiciste, sáltate las dos últimas líneas).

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

1. Guarda este programa como `grupos_de_vidas.py`.

```
# Cap. 12: rentas y seguros de dos vidas con la SULT, y las identidades del capítulo
# Uso: python grupos_de_vidas.py   (escribe grupos_de_vidas.csv y grupos_de_vidas.png)
from itertools import combinations
from math import comb, exp, log

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from act import tpx, A as A_MAKEHAM, C

i = 0.05
v = 1 / (1 + i)
d = i / (1 + i)

def probs(xs, tipo, k):
    """probabilidad de que el grupo siga 'en pie' k años: conjunta (todos viven) o último sobreviviente (alguno vive)"""
    vivos = [tpx(k, x) for x in xs]
    if tipo == "conjunta":
        return np.prod(vivos, axis=0)
    return 1 - np.prod([1 - p for p in vivos], axis=0)

def renta(xs, tipo):
    """renta vitalicia anticipada de 1 al año"""
    k = np.arange(121 - min(xs))
    return float((v ** k * probs(xs, tipo, k)).sum())

def seguro(xs, tipo):
    """seguro vitalicio de 1 al final del año de la muerte (el primer fallecimiento o el último): A = sum v^(k+1) (kp - k+1p)"""
    k = np.arange(121 - min(xs))
    return float((v ** (k + 1) * (probs(xs, tipo, k) - probs(xs, tipo, k + 1))).sum())

filas = []
for nombre, xs in (("Emilia y Esteban", (35, 38)), ("Alicia y Ramón", (60, 65))):
    ax, ay = renta([xs[0]], "conjunta"), renta([xs[1]], "conjunta")
    axy, abar = renta(xs, "conjunta"), renta(xs, "ultimo")
    print(f"{nombre}: ä_x = {ax:.6f}, ä_y = {ay:.6f}, ä_xy = {axy:.6f}, ä_último = {abar:.6f}")
    print(f"   suma de las dos individuales {ax + ay:.6f} = conjunta + último {axy + abar:.6f}")
    Axy, Ab = seguro(xs, "conjunta"), seguro(xs, "ultimo")
    print(f"   A_xy = {Axy:.6f} (1 - d ä = {1 - d * axy:.6f});  A_último = {Ab:.6f} (1 - d ä = {1 - d * abar:.6f})")
    filas.append({"par": nombre, "a_x": ax, "a_y": ay, "a_xy": axy, "a_ultimo": abar, "A_xy": Axy, "A_ultimo": Ab})

# edad equivalente de Gompertz: c^w = c^x + c^y, y el término de Makeham como una tasa distinta
x, y = 35, 38
w = log(C ** x + C ** y) / log(C)
ip = (1 + i) * exp(A_MAKEHAM) - 1
k = np.arange(121 - x)
exacta = float((v ** k * tpx(k, x) * tpx(k, y)).sum())
print(f"\nedad equivalente de (35, 38): w = {w:.4f}")
print(f"ä_w al 5 % = {(v ** k * tpx(k, w)).sum():.6f}  (error {100 * ((v ** k * tpx(k, w)).sum() / exacta - 1):.2f} %)")
print(f"ä_w a i' = {100 * ip:.4f} % = {((1 / (1 + ip)) ** k * tpx(k, w)).sum():.6f}  (exacta {exacta:.6f})")

# una cartera simulada con semilla: 100 000 parejas de 35 y 38 años
rng = np.random.default_rng(2026)
n = 100_000
kk = np.arange(0, 121 - 35)
Kx = (tpx(kk[1:], 35)[None, :] > rng.random(n)[:, None]).sum(axis=1)
Ky = (tpx(kk[1:], 38)[None, :] > rng.random(n)[:, None]).sum(axis=1)
Zxy, Zb = v ** (np.minimum(Kx, Ky) + 1), v ** (np.maximum(Kx, Ky) + 1)
print(f"\nsimulado: promedio de Z al primer fallecimiento {Zxy.mean():.6f} (teórico {seguro((35, 38), 'conjunta'):.6f}); "
      f"al último {Zb.mean():.6f} (teórico {seguro((35, 38), 'ultimo'):.6f})")

# Schuette-Nesbitt para los cuatro adultos de la familia, a 30 años
fam, t = (35, 38, 60, 65), 30
S = [sum(np.prod([tpx(t, fam[a]) for a in c]) for c in combinations(range(4), j)) for j in range(5)]
sn = sum((-1) ** (j - 2) * comb(j - 1, 1) * S[j] for j in range(2, 5))
dist = np.array([1.0])
for xv in fam:
    p = float(tpx(t, xv))
    dist = np.convolve(dist, [1 - p, p])
print(f"\nP(al menos 2 de 4 vivos a {t} años): Schuette-Nesbitt {sn:.6f}, directo {dist[2:].sum():.6f}")

pd.DataFrame(filas).to_csv("grupos_de_vidas.csv", index=False)
tt = np.arange(0, 51)
plt.figure(figsize=(7, 4))
for etiqueta, curva in (("Alicia (60)", tpx(tt, 60)), ("Ramón (65)", tpx(tt, 65)), ("conjunta", probs((60, 65), "conjunta", tt)),
                        ("último sobreviviente", probs((60, 65), "ultimo", tt))):
    plt.plot(tt, curva, label=etiqueta)
plt.xlabel("años desde hoy")
plt.ylabel("probabilidad de seguir en pie")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("grupos_de_vidas.png", dpi=150, bbox_inches="tight")
plt.show()
```

2. Córrelo:

```
python grupos_de_vidas.py
```

3. En R, instala el paquete (una sola vez) con el comando de tu sistema y guarda este programa como `grupos_de_vidas.R`, en la misma carpeta. Si no tienes R, pégalo en [webR](https://webr.r-wasm.org/latest/) (instala el paquete con `webr::install("lifecontingencies")`).

```
Rscript -e "install.packages('lifecontingencies', repos='https://cloud.r-project.org')"
```

```
# Cap. 12: renta conjunta y de último sobreviviente con lifecontingencies
# Uso: Rscript grupos_de_vidas.R   (la tabla SULT se arma con la fórmula de Makeham)
library(lifecontingencies)
x <- 20:120
lx <- 100000 * exp(-0.00022 * (x - 20) - 2.7e-6 * 1.124^20 * (1.124^(x - 20) - 1) / log(1.124))
tabla <- new("actuarialtable", x = x, lx = lx, interest = 0.05, name = "SULT")
tablas <- list(tabla, tabla)                     # una tabla por vida (aquí la misma)

for (par in list(c(35, 38), c(60, 65))) {
  axy  <- axyzn(tablas, par, i = 0.05, status = "joint")      # por omisión, renta anticipada (ä)
  abar <- axyzn(tablas, par, i = 0.05, status = "last")
  ax   <- axn(tabla, par[1])
  ay   <- axn(tabla, par[2])
  cat(sprintf("(%d, %d): conjunta %.6f, último sobreviviente %.6f; suma %.6f; las dos solas %.6f\n",
              par[1], par[2], axy, abar, axy + abar, ax + ay))
  cat(sprintf("   A conjunto %.6f, A último %.6f\n",
              Axyzn(tablas, par, i = 0.05, status = "joint"), Axyzn(tablas, par, i = 0.05, status = "last")))
}

# diferencia de edades fija: la renta conjunta de dos edades con 3 años de diferencia, edad por edad
edades <- 20:100
conj <- sapply(edades, function(e) axyzn(tablas, c(e, e + 3), i = 0.05, status = "joint"))
plot(edades, conj, type = "l", xlab = "edad de la primera vida", ylab = "renta conjunta ä",
     main = "Renta conjunta con 3 años de diferencia")
cat(sprintf("renta conjunta de (35, 38): %.6f\n", conj[edades == 35]))
```

4. Córrelo:

```
Rscript grupos_de_vidas.R
```

**Qué observar:** que la renta conjunta de Emilia y Esteban es $18{,}090002$ y la del último sobreviviente $19{,}560431$, y que su suma, $37{,}650433$, es la de las dos rentas individuales ($18{,}972774+18{,}677659$); lo mismo para los padres: $12{,}373812+16{,}080052=28{,}453864$; que $A_{xy}=0{,}138571$ y $A_{\overline{xy}}=0{,}068551$ coinciden con $1-d\,\ddot a$; que la edad equivalente es $w=42{,}5606$ y la renta de esa vida da $18{,}146492$ al 5 % (error de 0,31 %) y $18{,}090002$ a $i'=5{,}0231\,\%$; que la cartera simulada de 100 000 parejas da $0{,}138158$ frente a $0{,}138571$ (primer fallecimiento) y $0{,}068318$ frente a $0{,}068551$ (último); que la fórmula de Schuette-Nesbitt y el cálculo directo dan $0{,}948151$ para «al menos 2 de 4 vivos a 30 años»; y que R con `axyzn` y `Axyzn` da las mismas rentas y los mismos seguros, $18{,}090002$ y $19{,}560431$ para Emilia y Esteban.

## Ejercicios

**Ejercicio 12.1** ★☆☆. Con ${}_{30}p_{35}=0{,}950008$ y ${}_{30}p_{38}=0{,}932344$, calcula la probabilidad de que Emilia y Esteban vivan los dos 30 años y la de que viva al menos uno. ¿Cuál es la probabilidad de que haya muerto exactamente uno?

**Pista.** Conjunta: producto. Último: ${}_tp_x+{}_tp_y-{}_tp_{xy}$. Exactamente uno: último menos conjunta.

**Solución.** Conjunta: $0{,}950008\cdot0{,}932344=0{,}885734$. Último sobreviviente: $0{,}950008+0{,}932344-0{,}885734=0{,}996618$ (o $1-0{,}049992\cdot0{,}067656$). Exactamente uno ha muerto: $0{,}996618-0{,}885734=0{,}110884$, un 11,09 %; han muerto los dos: $1-0{,}996618=0{,}003382$.

**Ejercicio 12.2** ★☆☆. Alicia (60) y Ramón (65) quieren una renta de 12 000 dólares al año, anticipada, mientras viva al menos uno de los dos. Con $\ddot a_{60}=14{,}904074$, $\ddot a_{65}=13{,}549790$ y $\ddot a_{60:65}=12{,}373812$, ¿cuánto cuesta? ¿Y si la renta termina al primer fallecimiento?

**Pista.** El último sobreviviente se obtiene de [(12.3)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-suma).

**Solución.** $\ddot a_{\overline{60:65}}=14{,}904074+13{,}549790-12{,}373812=16{,}080052$, y la renta cuesta $12\,000\cdot16{,}080052=192\,960{,}63$ dólares. Hasta el primer fallecimiento: $12\,000\cdot12{,}373812=148\,485{,}74$. La diferencia, 44 474,89, es lo que vale el derecho a seguir cobrando después del primer fallecimiento.

**Ejercicio 12.3** ★★☆. Demuestra que la fuerza de mortalidad del último sobreviviente es el cociente [(12.2)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-muultimo) y comprueba que con vidas idénticas ($x=y$) vale $\mu_{x+t}\,\dfrac{2\,{}_tq_x}{1+{}_tq_x}$.

**Pista.** $\mu=f/S$, con $S={}_tp_{\overline{xy}}$ y $f=f_x+f_y-f_{xy}$. Con $x=y$, $S=2p-p^2$ y $f_{xy}=p^2\cdot2\mu$.

**Solución.** La densidad de $T_{\overline{xy}}$ es menos la derivada de ${}_tp_x+{}_tp_y-{}_tp_{xy}$, es decir, ${}_tp_x\mu_{x+t}+{}_tp_y\mu_{y+t}-{}_tp_{xy}(\mu_{x+t}+\mu_{y+t})$; dividida entre ${}_tp_x+{}_tp_y-{}_tp_{xy}$ da [(12.2)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-muultimo). Con $x=y$ y $p={}_tp_x$: numerador $2p\mu-2p^2\mu=2p\mu(1-p)$; denominador $2p-p^2=p(2-p)$. Entonces $\mu_{\overline{xx}}(t)=\mu_{x+t}\,2(1-p)/(2-p)$. Como ${}_tq_x=1-p$, es $\mu_{x+t}\cdot2\,{}_tq_x/(1+{}_tq_x)$. Cuando $t\to0$, la fuerza del último sobreviviente tiende a $0$: con las dos vivas, la probabilidad de que mueran las dos «ahora» es casi nula.

**Ejercicio 12.4** ★★☆. Demuestra con $A=1-d\ddot a$ que $A_{xy}+A_{\overline{xy}}=A_x+A_y$ y verifícalo con Emilia y Esteban ($A_{35}=0{,}096535$, $A_{38}=0{,}110588$, $A_{35:38}=0{,}138571$). ¿Cuánto cuesta, en dólares por 100 000, el seguro al último fallecimiento?

**Pista.** Usa $\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y-\ddot a_{xy}$ en $A_{\overline{xy}}=1-d\ddot a_{\overline{xy}}$.

**Solución.** $A_{\overline{xy}}=1-d(\ddot a_x+\ddot a_y-\ddot a_{xy})=(1-d\ddot a_x)+(1-d\ddot a_y)-(1-d\ddot a_{xy})=A_x+A_y-A_{xy}$. Con las cifras: $0{,}096535+0{,}110588-0{,}138571=0{,}068552$ (por redondeo; con más cifras, $0{,}068551$), es decir, $6\,855{,}09$ dólares por 100 000.

**Ejercicio 12.5** ★★☆. Generaliza [Teorema 12.10](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-gomp) a tres vidas y calcula la edad equivalente de Emilia (35), Esteban (38) y Ramón (65). Con $\ddot a_{35:38:65}=13{,}319783$, ¿qué tasa hay que usar con la vida equivalente para obtenerla exacta con la SULT?

**Pista.** $\mu=3A+Bc^{w+t}$: el término $A$ aparece tres veces y hay que dejar uno en la vida $w$.

**Solución.** $\mu_{xyz}(t)=3A+Bc^t(c^{35}+c^{38}+c^{65})=3A+Bc^{w+t}=2A+\mu_{w+t}$, con $c^w=59{,}8165+84{,}9415+c^{65}$, de donde $w=65{,}5994$. Entonces ${}_tp_{xyz}=e^{-2At}\,{}_tp_w$ y $\ddot a_{xyz}=\ddot a_w$ con $1+i''=(1+i)e^{2A}$, $i''=5{,}0462\,\%$. Con esa tasa, $\ddot a_{65{,}5994}=13{,}319783$, exacto; al 5 % sale $13{,}374391$, un error de 0,41 %.

**Ejercicio 12.6** ★★☆. Con $S_1=2{,}106272$, $S_2=1{,}307231$ y $S_3=0{,}198334$ para Emilia, Esteban y Ramón a 30 años, calcula $P(N\ge1)$, $P(N\ge2)$ y $P(N=3)$ con Schuette-Nesbitt y comprueba que $P(N\ge1)$ es la supervivencia del último sobreviviente de los tres.

**Pista.** Usa [(12.7)](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#eq:mact12-snk) con $n=3$: $P(N\ge1)=S_1-S_2+S_3$, $P(N\ge2)=S_2-2S_3$.

**Solución.** $P(N\ge1)=2{,}106272-1{,}307231+0{,}198334=0{,}997375$; $P(N\ge2)=1{,}307231-0{,}396668=0{,}910563$; $P(N=3)=S_3=0{,}198334$. La supervivencia del último sobreviviente de tres vidas es $1-\prod(1-{}_tp)$; con las de 30 años (0,950008; 0,932344 y 0,223920 para Ramón, que tendría 95) da $1-0{,}049992\cdot0{,}067656\cdot0{,}776080=0{,}997375$, igual.

**Ejercicio 12.7** ★★★. Demuestra que, para $n$ personas, $\sum_{k=1}^{n}\ddot a^{[k]}=\sum_{i=1}^{n}\ddot a_{x_i}$, donde $\ddot a^{[k]}$ es la renta mientras vivan al menos $k$. Comprueba con los cuatro adultos ($19{,}569245+18{,}478075+15{,}851998+12{,}204980=66{,}104297$).

**Pista.** $\sum_{k=1}^{n}\mathbf 1\{N_t\ge k\}=N_t$, y $E[N_t]=\sum_i{}_tp_{x_i}$.

**Solución.** Para cada $t$, $\sum_{k=1}^n\mathbf 1\{N_t\ge k\}=N_t$ (si hay $N_t$ vivos, cuenta los $k\le N_t$). Tomando esperanza, $\sum_kP(N_t\ge k)=E[N_t]=\sum_i{}_tp_{x_i}$. Multiplicando por $v^t$ y sumando en $t$: $\sum_k\ddot a^{[k]}=\sum_i\ddot a_{x_i}$. Con los cuatro adultos, $\ddot a_{35}+\ddot a_{38}+\ddot a_{60}+\ddot a_{65}=18{,}972774+18{,}677659+14{,}904074+13{,}549790=66{,}104297$. Es el caso $n=2$ de [Teorema 12.6](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html#mact12-suma).

**Ejercicio 12.8** ★★★. Los padres de Emilia contratan un seguro de 100 000 dólares al último fallecimiento con prima de 1 893,38 al año mientras vivan los dos. Al año 10 la reserva con los dos vivos es 19 407,78. Si ese año muere Ramón, ¿cuánto vale la reserva de Alicia sola (70 años) y cuánto aumenta el pasivo? Interpreta el salto y di por qué no hay un salto de reserva en el seguro conjunto.

**Pista.** Tras el primer fallecimiento no hay más primas: la reserva es $100\,000\,A_{70}$. Con $A_{70}=0{,}428176$.

**Solución.** Con Ramón muerto, el seguro es un vitalicio de Alicia a los 70 años: $100\,000\cdot0{,}428176=42\,817{,}60$ dólares. El pasivo aumenta en $42\,817{,}60-19\,407{,}78=23\,409{,}82$. Mientras viven los dos, el pago está lejos y se financia con primas; al morir uno, el pago depende de una sola vida, sin primas, y su valor presente es mucho mayor: el pasivo aparece de golpe. En el seguro conjunto no hay ese estado intermedio: el contrato termina al primer fallecimiento, que es cuando se paga el beneficio.

## Con la IA

### Prompt para la IA: Revisa mi cálculo de un grupo de vidas

```
Te paso dos edades, la tabla, la tasa y mi resultado de una renta o un seguro. Dime, en orden: si usé la conjunta (el grupo termina al primer fallecimiento) o el último sobreviviente (al segundo), y si coincide con lo que el contrato promete; cómo obtener una de las dos de la otra con ${}_tp_{\overline{xy}}={}_tp_x+{}_tp_y-{}_tp_{xy}$ y comprobar que $\ddot a_{xy}+\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y$; qué supuesto de independencia hice y qué pasaría con un accidente común; y, si uso Gompertz o Makeham, si el término $A$ está bien tratado. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame Schuette-Nesbitt con un ejemplo

```
Con cuatro personas de 35, 38, 60 y 65 años y una tasa del 5 %, explícame con una analogía y con números por qué la probabilidad de que vivan al menos dos a 30 años es $S_2-2S_3+3S_4$ y no $S_2$, qué cuenta cada $S_j$ y por qué los coeficientes son $(-1)^{j-k}\binom{j-1}{k-1}$.
```

## La idea clave

Dos vidas independientes tienen cuatro estados y dos grupos básicos: la vida conjunta, que termina al primer fallecimiento y cuya supervivencia es el producto ${}_tp_{xy}={}_tp_x\,{}_tp_y$ (con fuerzas que se suman), y el último sobreviviente, que termina al segundo y se obtiene por inclusión y exclusión, ${}_tp_{\overline{xy}}={}_tp_x+{}_tp_y-{}_tp_{xy}$. De ahí, $\ddot a_{xy}+\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y$ y lo mismo para seguros: del último sobreviviente no hace falta fórmula propia. La fórmula de Schuette-Nesbitt arma «al menos $k$ de $n$ vivos» con las supervivencias conjuntas de los subgrupos. Con Gompertz o Makeham, dos vidas equivalen a una de edad $w$ ($c^w=c^x+c^y$), con un término $A$ extra que se absorbe en la tasa: para Emilia y Esteban, $w=42{,}56$ y $\ddot a_{35:38}=18{,}090002$. Un seguro vitalicio de 100 000 sobre ellos cuesta 13 857,13 al primer fallecimiento y 6 855,09 al último.

*El último sobreviviente se obtiene de las vidas individuales y de la conjunta por inclusión y exclusión.*

## Pruébate

### Pruébate

- **¿Cuál es la vida futura de la vida conjunta y la del último sobreviviente?**
  Respuesta: $T_{xy}=\min(T_x,T_y)$ y $T_{\overline{xy}}=\max(T_x,T_y)$: el grupo termina al primer o al segundo fallecimiento.
- **¿Qué se suma y qué se multiplica en la vida conjunta?**
  Respuesta: Se suman las fuerzas de mortalidad, $\mu_{xy}=\mu_{x+t}+\mu_{y+t}$, y se multiplican las supervivencias, ${}_tp_{xy}={}_tp_x\,{}_tp_y$ (con independencia).
- **¿Cómo se obtiene la supervivencia del último sobreviviente?**
  Respuesta: ${}_tp_{\overline{xy}}={}_tp_x+{}_tp_y-{}_tp_{xy}=1-{}_tq_x\,{}_tq_y$, por inclusión y exclusión.
- **¿Qué suma da lo mismo que las dos vidas solas?**
  Respuesta: La del grupo conjunto más la del último sobreviviente: $\ddot a_{xy}+\ddot a_{\overline{xy}}=\ddot a_x+\ddot a_y$ y $A_{xy}+A_{\overline{xy}}=A_x+A_y$.
- **¿Por qué el seguro al último fallecimiento vale menos que al primero?**
  Respuesta: Porque paga más tarde, cuando el descuento es mayor y la probabilidad de que el grupo siga en pie es más alta; 6 855,09 frente a 13 857,13 para Emilia y Esteban.
- **¿Qué es $S_j$ en la fórmula de Schuette-Nesbitt?**
  Respuesta: La suma, sobre todos los subgrupos de $j$ personas, de la probabilidad de que las $j$ vivan todas al tiempo $t$.
- **¿Cuál es la edad equivalente de Gompertz?**
  Respuesta: La edad $w$ con $c^w=c^x+c^y$: el par se comporta como una sola vida de edad $w$ (con Makeham, más un término $A$ que se absorbe en la tasa).
- **¿Cuánto cambia la reserva del seguro al último sobreviviente cuando muere uno de los dos?**
  Respuesta: Salta a la de un vitalicio de la persona que queda, sin más primas; con Emilia y Esteban a los 10 años pasa de 4 848,01 a 15 160,89 o 17 329,81.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cuánto aumenta, según los estudios, la mortalidad de una persona en el año posterior a la muerte de su cónyuge, y cómo se mide ese aumento?
   Pista: busca «widowhood effect mortality» y «excess mortality after bereavement».
2. ¿Qué es una cópula (*copula*) y cómo se usa para modelar vidas dependientes en lugar de independientes?
   Pista: busca «copula joint life mortality» y «Frees Carriere Valdez annuity valuation dependent».
3. ¿Qué es un modelo de choque común (*common shock*) y qué accidentes hace que dos vidas mueran juntas?
   Pista: busca «common shock model joint life» y «common disaster».
4. ¿Cómo se tarifa un seguro de «segundo fallecimiento» y cuánto pesa la hipótesis de independencia en su prima?
   Pista: busca «second-to-die life insurance pricing dependence» y «survivorship life insurance».
5. ¿Qué diferencia hay entre una renta conjunta y una «conjunta y sobreviviente» (*joint and survivor annuity*) con porcentaje de reversión?
   Pista: busca «joint and survivor annuity reduction percentage».

## Para saber más

### Para saber más

- [Gompertz–Makeham law of mortality](https://en.wikipedia.org/wiki/Gompertz%E2%80%93Makeham_law_of_mortality) · la ley de la edad equivalente, en inglés
- [Life annuity](https://en.wikipedia.org/wiki/Life_annuity) · rentas vitalicias y de varias vidas, en inglés
- [Inclusion–exclusion principle](https://en.wikipedia.org/wiki/Inclusion%E2%80%93exclusion_principle) · el principio detrás del último sobreviviente, en inglés
- [Principio de inclusión-exclusión](https://es.wikipedia.org/wiki/Principio_de_inclusi%C3%B3n-exclusi%C3%B3n) · el mismo, en español
- [Widowhood effect](https://en.wikipedia.org/wiki/Widowhood_effect) · la dependencia entre cónyuges, en inglés
- [Copula (statistics)](https://en.wikipedia.org/wiki/Copula_%28statistics%29) · cómo se modela la dependencia, en inglés
- [Actuarial notation](https://en.wikipedia.org/wiki/Actuarial_notation) · la notación de varias vidas, en inglés
- [Seguro de vida](https://es.wikipedia.org/wiki/Seguro_de_vida) · el concepto, en español
- [lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete de la práctica, en CRAN (Comprehensive R Archive Network, el repositorio oficial de paquetes de R)
- [Introducción a lifecontingencies](https://cran.r-project.org/web/packages/lifecontingencies/vignettes/an_introduction_to_lifecontingencies_package.pdf) · el manual del paquete, de libre acceso, en inglés
