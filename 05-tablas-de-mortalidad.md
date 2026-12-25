---
titulo: "Tablas de mortalidad: construcción, edades fraccionarias y tablas selectas"
curso: "Matemática actuarial"
posicion: "Capítulo 05 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Tablas de mortalidad: construcción, edades fraccionarias y tablas selectas

*De 100 000 personas de 20 años, la tabla de los seguros del curso, la SULT, deja vivas a 99 556,7 cuando llegan a los 35 de Emilia, a 94 579,7 a los 65 y a la mitad a los 88. Este capítulo presenta esa tabla y sus columnas (lₓ, dₓ, qₓ, Lₓ, Tₓ y eₓ), construye paso a paso la tabla de los hombres y las mujeres del país en 2020 a partir de sus tasas centrales (esperanza de vida al nacer de 76,21 y 81,63 años), usa el diagrama de Lexis para distinguir una tabla de período de una de cohorte, deduce los tres supuestos para edades no enteras (la probabilidad exacta de vivir medio año más a los 80 años es 0,984009 y los supuestos dan 0,983671, 0,983535 y 0,983400) y explica por qué las personas recién aseguradas mueren menos que la tabla (0,000317 contra 0,000391 a los 35 años).*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html) dejó la edad de muerte como una variable aleatoria con su función de supervivencia y su fuerza de mortalidad. Una aseguradora, un instituto de estadística o un fondo de pensiones trabajan con una **tabla**, una lista de números por edad que cualquiera puede revisar y que el sistema de cálculo lee como un insumo más. Este capítulo muestra qué hay en esa lista, cómo se arma a partir de las defunciones y la población expuesta, qué hacer entre dos edades enteras y por qué un seguro recién emitido tiene su propia versión de la tabla.

**Observación 5.1** (El caso de Emilia). **Emilia Tobar** cumple 35 años el 1 de marzo de 2028, cuando entra al equipo de diseño de canales digitales de Seguros Ejemplo. Todos los seguros, rentas, primas y reservas que se calculan para ella en los capítulos 7 a 14 salen de **una** tabla, la **SULT** (*Standard Ultimate Life Table*, tabla estándar última de vida) de la **SOA** (*Society of Actuaries*, sociedad de actuarios de Estados Unidos), que se presenta aquí. De 100 000 personas de 20 años, a los 35 quedan vivas $l_{35}=99\,556{,}7$; de esas, $d_{35}=39{,}0$ mueren antes de los 36 y la probabilidad de que llegue a los 65 es $l_{65}/l_{35}=0{,}950008$. La tabla del país le daría a una mujer de 35 años 48,35 años de vida por delante y no 51,17: más abajo se ve por qué.

> **Imagínalo así.** Imagina una fila de 100 000 personas que nacieron el mismo día y que, año tras año, enfrentan los riesgos de **una sola fecha**: el año de calendario cuyas defunciones se contaron. Nadie vive así de verdad, pero la fila imaginaria es la mejor foto de cómo se muere en ese año: cuántos llegan a cada edad, cuántos caen en cada año y cuánto vivirán en promedio. Una tabla de mortalidad es esa fila.

## Las columnas: lₓ, dₓ, qₓ, Lₓ, Tₓ y eₓ

### La tabla del curso: la SULT

Todo el curso usa la SULT, que la SOA publica para sus exámenes. Es la ley de **Makeham** ([cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html)) con $\mu_x=A+Bc^x$, $A=0{,}00022$, $B=0{,}0000027$ y $c=1{,}124$, para las edades 20 a 120, con $l_{20}=100\,000$ y una **tasa técnica** (*technical interest rate*, la tasa de interés con que se descuentan los pagos) del $5\,\%$. Por ahora basta tomarla como un hecho. Dos cosas conviene saber desde el principio. Primero, es una tabla de **asegurados**: describe a personas que pasaron una revisión de salud para contratar un seguro (**vidas seleccionadas**), de modo que muere menos gente que en la población general; la sección final de este capítulo la parte en su versión **selecta**. Segundo, su mortalidad es una fórmula, así que se puede calcular a cualquier edad, entera o no, y comparar con lo que da la tabla de números: en Python, `act.sult()` devuelve la tabla, `act.tpx(t, x)` la supervivencia exacta y `act.mu(x)` la fuerza.

La **población del país** del curso (ficticia, la misma de los capítulos 1 a 3) tiene más mortalidad que la SULT, y se construye en la sección 3 a partir de sus defunciones.

### Qué es cada columna

**Definición 5.2** (tabla de mortalidad (*life table*)). Una **tabla de mortalidad** es la lista de las probabilidades de supervivencia de una **cohorte ficticia** que parte de una edad inicial $x_0$ con una **raíz** $l_{x_0}$ (100 000 en estas tablas): el número esperado de sobrevivientes a la edad $x$ es

$$
l_x=l_{x_0}\;{}_{x-x_0}p_{x_0}.\tag{5.1}
$$

A partir de $l_x$ se definen las demás columnas:

- $d_x=l_x-l_{x+1}$, las **defunciones** entre $x$ y $x+1$;
- $q_x=d_x/l_x$ y $p_x=1-q_x$, las probabilidades de morir y de sobrevivir en el año;
- $L_x=\int_0^1 l_{x+t}\,dt$, los **años vividos** por la cohorte entre $x$ y $x+1$ (personas-año);
- $T_x=\int_0^{\infty} l_{x+t}\,dt$, los **años por vivir** a partir de $x$;
- $\mathring e_x=T_x/l_x$, la **esperanza de vida** (*life expectancy*) a la edad $x$;
- $m_x=d_x/L_x$, la **tasa central de mortalidad** (*central death rate*, defunciones por persona-año vivida).

**Proposición 5.3** (identidades de la tabla). Para toda edad $x$ y enteros $n,m\ge0$:

1. ${}_np_x=l_{x+n}/l_x$;
2. ${}_{n|m}q_x=\dfrac{l_{x+n}-l_{x+n+m}}{l_x}$;
3. $T_x=\sum_{k\ge0}L_{x+k}$;
4. $\mathring e_x=T_x/l_x$ es la esperanza de vida completa $\int_0^\infty{}_tp_x\,dt$ del [cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html).

**Demostración · [Proposición 5.3](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-ident).** (1) Por [(5.1)](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#eq:mact05-lx),

$$
\frac{l_{x+n}}{l_x}=\frac{{}_{x+n-x_0}p_{x_0}}{{}_{x-x_0}p_{x_0}}={}_np_x.
$$

(2) La probabilidad de morir entre $x+n$ y $x+n+m$ sabiendo que se vive en $x$ es ${}_{n|m}q_x={}_np_x-{}_{n+m}p_x$, que por (1) es el cociente de la proposición. (3) Se parte la integral de $T_x$ en intervalos de un año:

$$
\begin{aligned}\int_0^\infty l_{x+t}\,dt&=\sum_{k\ge0}\int_k^{k+1}l_{x+t}\,dt\\ &=\sum_{k\ge0}L_{x+k}.\end{aligned}
$$

(4) Como ${}_tp_x=l_{x+t}/l_x$ para todo $t$, $\int_0^\infty{}_tp_x\,dt=T_x/l_x$. $\blacksquare$

∎

**Observación 5.4** (la columna l es una esperanza, no un conteo). Si $N$ recién nacidos tuvieran vidas independientes con la misma supervivencia, el número que llega vivo a $x$ sería binomial de parámetros $N$ y ${}_xp_0$, con media $N\,{}_xp_0=l_x$ cuando $N=l_0$. La tabla no dice cuántas personas morirán, sino cuántas se **esperan**: por eso hay decimales ($99\,556{,}7$ personas).

**Observación 5.5** (Un choque de notación: Tₓ). En el cap. 4, $T_x$ es la **vida futura** de $(x)$, una variable aleatoria. En la tabla, $T_x$ es una **columna**: el total de años que vivirá la cohorte a partir de $x$. Se relacionan por $T_x^{\text{columna}}=l_x\,E[T_x^{\text{vida}}]=l_x\mathring e_x$. Desde aquí el contexto decide cuál de las dos se lee, y la esperanza se escribe siempre $\mathring e_x$, nunca $T_x/l_x$ sin avisar.

Valores de la SULT, calculados con la fórmula de Makeham (la integral de $L_x$ y la de $T_x$, esta hasta la edad 121 donde ya no queda nadie), en dos tablas por el ancho de la página:

| $x$ | $l_x$ | $d_x$ | $q_x$ |
|---|---|---|---|
| 20 | 100 000,0 | 25,0 | 0,000250 |
| 35 | 99 556,7 | 39,0 | 0,000391 |
| 50 | 98 576,4 | 119,1 | 0,001209 |
| 65 | 94 579,7 | 559,4 | 0,005915 |
| 80 | 75 657,2 | 2 470,8 | 0,032658 |
| 100 | 6 248,2 | 1 809,4 | 0,289584 |

| $x$ | $L_x$ | $T_x$ | $\mathring e_x$ |
|---|---|---|---|
| 20 | 99 987,5 | 6 591 313,1 | 65,9131 |
| 35 | 99 537,4 | 5 094 402,1 | 51,1708 |
| 50 | 98 517,7 | 3 607 051,6 | 36,5914 |
| 65 | 94 305,0 | 2 150 896,1 | 22,7416 |
| 80 | 74 438,8 | 840 045,9 | 11,1033 |
| 100 | 5 309,6 | 15 001,8 | 2,4010 |

*Diagrama: **La SULT: sobrevivientes y defunciones.** Arriba, $l_x$ de los 20 a los 120 años: casi plana hasta los 60 y con una caída acelerada después; Emilia (35) y Ramón Tobar (65) marcados, y la edad 88, a la que sigue viva la mitad. Abajo, $d_x$: una campana con una cola larga a la izquierda y moda a los 91 años, donde mueren 4 238,7 de cada 100 000.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-2))

Tres lecturas. La columna $l_x$ casi no cambia entre los 20 y los 50 años y se desploma entre los 75 y los 100. La columna $d_x$ tiene una **edad modal de muerte**, la edad en que más gente muere: en la SULT es 91, más que la esperanza de vida a los 20 años (85,9 en total). Y $m_x$ y $q_x$ casi coinciden donde la mortalidad es baja y se separan donde es alta (a los 80, $m_{80}=0{,}033193$ y $q_{80}=0{,}032658$; a los 100, $0{,}3408$ y $0{,}2896$), porque $m_x$ divide entre los años **vividos** y $q_x$ entre los que **empiezan** el año.

*Diagrama: **$L_x$ y $T_x$ como áreas.** Bajo la curva $l_x$ de la SULT desde los 65 años: la franja de un año es $L_{65}$ (94 305,0, apenas más que $l_{65}-d_{65}/2$), el área total es $T_{65}$ (2 150 896,1) y un rectángulo de altura $l_{65}$ con la misma área tiene por base $\mathring e_{65}=22{,}74$ años.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-3))

Por eso $\mathring e_x=T_x/l_x$: la esperanza de vida es la base del rectángulo de altura $l_x$ que tiene el área $T_x$. Y por eso, cuando no se tiene $L_x$, se aproxima con un trapecio: $L_x\approx l_x-d_x/2$. En la SULT el error de esa aproximación es 0,2 a los 35 años, 5,0 a los 65 y 17,1 a los 80 (sobre un total de 74 438,8, el 0,02 %): muy pequeño mientras $l_x$ cae despacio dentro del año. La sección 4 dice exactamente qué supuesto vuelve exacta esa fórmula.

*Diagrama: **Emilia en la SULT.** Línea de tiempo desde el 1-3-2028 hasta los 65 años (2058). Cada flecha hacia arriba es un pago que se recibe solo si ella está viva; encima, su probabilidad de estar viva, ${}_np_{35}=l_{35+n}/l_{35}$: 0,9978 a los 40, 0,9902 a los 50, 0,9706 a los 60 y 0,9500 a los 65. Debajo, los sobrevivientes $l_x$ de la tabla.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-10))

La figura anterior es la idea que sostiene los capítulos siguientes: un pago futuro que depende de la vida vale lo que el pago multiplicado por la probabilidad de que la persona esté viva, y esa probabilidad es un cociente de dos números de la columna $l_x$. Por la misma razón, la probabilidad de que Emilia muera antes de los 40 es

$$
{}_5q_{35}=\frac{99\,556{,}7-99\,338{,}3}{99\,556{,}7}\approx0{,}0022.
$$

## El diagrama de Lexis: edades, años y cohortes

Hasta ahora la edad ha sido la única variable. Una población real, sin embargo, se mueve en **dos tiempos a la vez**: el calendario ($t$) y la edad ($x$). El **diagrama de Lexis** (*Lexis diagram*), del estadístico alemán Wilhelm Lexis, los pone en un plano: el calendario en el eje horizontal y la edad en el vertical.

**Definición 5.6** (diagrama de Lexis y línea de vida). En el plano $(t,x)$, una persona nacida en el instante $b$ tiene a la edad $x$ en el instante $t=b+x$: su **línea de vida** es la recta $x=t-b$, de pendiente $1$ (una diagonal a 45° si los dos ejes tienen la misma escala). Todas las personas nacidas en un mismo año $c$ forman una **cohorte** (*cohort*): sus líneas de vida llenan la franja diagonal $c\le t-x<c+1$.

*Diagrama: **Una muerte en el diagrama de Lexis.** El calendario de 2026 a 2032 y las edades de 33 a 39. La línea azul es la vida de Emilia (35 años el 1-3-2028) y la franja sombreada, la cohorte de 1993. El cuadrado rojo (edad 36, año 2029) se parte por su diagonal en dos triángulos; el punto es una muerte a los 36,75 años a comienzos de junio de 2029, de alguien nacido hacia septiembre de 1992: cae en el triángulo superior.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-4))

Un **evento** (una muerte, un cumpleaños, el inicio de una póliza) es un punto del plano. Dos clasificaciones lo ubican:

- por **edad y año de calendario**, en un cuadrado de lado 1: la clasificación de las estadísticas de **período**, la de una tabla de un año;
- por **edad y cohorte**, en un paralelogramo: la de un seguimiento de **cohorte**.

**Proposición 5.7** (los dos triángulos de un cuadrado). Sea un evento en $(t,x)$ con año de calendario $Y=\lfloor t\rfloor$, edad al último cumpleaños $a=\lfloor x\rfloor$ y cohorte $c=\lfloor t-x\rfloor$. Entonces $c\in\{Y-a-1,\;Y-a\}$, y $c=Y-a-1$ si y solo si $t-Y<x-a$, es decir, si la persona todavía no ha cumplido años en el año $Y$.

**Demostración · [Proposición 5.7](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-triangulos).** Como $Y\le t<Y+1$ y $a\le x<a+1$, el nacimiento $b=t-x$ cumple $Y-a-1<b<Y-a+1$, de modo que $\lfloor b\rfloor$ es $Y-a-1$ o $Y-a$. Se tiene $b=(Y-a)+(t-Y)-(x-a)$, así que $b<Y-a$ si y solo si $t-Y<x-a$; en ese caso $\lfloor b\rfloor=Y-a-1$, y en el otro, $Y-a$. Geométricamente, la diagonal $b=Y-a$ del cuadrado $[Y,Y+1)\times[a,a+1)$ lo parte en un triángulo superior (cohorte $Y-a-1$) y uno inferior (cohorte $Y-a$). $\blacksquare$

∎

Por ejemplo, alguien que muere el 10 de agosto de 2031 a los 40 años y 3 meses ($t\approx2031{,}61$, $x=40{,}25$) tiene $Y=2031$, $a=40$ y fracciones $0{,}61>0{,}25$: ya cumplió años en 2031, está en el triángulo inferior y su cohorte es $2031-40=1991$ (nació hacia el 10 de mayo de 1991).

> **Laboratorio interactivo: Diagrama de Lexis: marca un evento y mira a qué edad, año y cohorte pertenece**
>
> Marcas un evento con el ratón, el dedo o los deslizadores: el laboratorio dibuja su línea de vida, la franja de su cohorte y el cuadrado edad × año con el triángulo al que pertenece, y escribe la edad exacta, la fecha, la cohorte y la fórmula $c=Y-a-1$ o $c=Y-a$. El estado inicial es Emilia cumpliendo 35 años el 1-3-2028. ¿Qué cambia en el triángulo cuando el evento cruza la diagonal del cuadrado? ¿Cuántos años seguidos permanece una persona dentro de la franja de su cohorte? ¿Qué cohorte y qué triángulo corresponden a una muerte a los 36,75 años en junio de 2029?
>
> Haz clic o arrastra sobre el diagrama (o usa los deslizadores) para marcar un evento: una muerte, un cumpleaños, una póliza. La edad crece al ritmo del calendario, por eso toda vida es una diagonal de 45°. El cuadrado de edad x y año Y se parte en dos triángulos; cada uno es una cohorte de nacimiento distinta.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-lab-1

### Tablas de período y de cohorte

Con el diagrama se aclara qué es una tabla. Una tabla **de período** (*period life table*) toma las tasas del cuadrado de **un** año $Y$ para cada edad (una fila horizontal del diagrama) y las encadena como si una misma cohorte las viviera todas: es la cohorte ficticia de la analogía. Una tabla **de cohorte** (*cohort life table*) sigue una diagonal real: a la edad 0 usa las tasas del año de nacimiento, a la edad 1 las del año siguiente, y así. Si la mortalidad no cambia en el tiempo, son la misma. Si cae, la de período **sobrestima** lo que vive cada generación real.

*Diagrama: **Período 2020 frente a cohorte 1950 (hombres del país).** La tabla de período de 2020 deja vivo al 67,6 % a los 74 años; la cohorte real nacida en 1950, que vivió cada edad con la mortalidad de su año, deja al 56,9 %. Casi toda la diferencia es la mortalidad infantil de 1950: 10,9 % moría antes del primer año contra 1,3 % en 2020.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-5))

Las cifras salen de las defunciones y la población de 75 años de datos del país (`act.poblacion()`): la cohorte nacida en 1950 tiene hoy 74 años y se puede seguir por su diagonal. Con Emilia pasa igual: la SULT supone que cada año de su vida futura tendrá la mortalidad de **una** tabla, y si la mortalidad sigue bajando vivirá más de lo que anuncia. La **mejora de mortalidad** es del [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html).

## Método clásico de construcción a partir de tasas centrales de mortalidad

La demografía observa **tasas**, no probabilidades: las defunciones $D_x$ de un año entre las personas-año de exposición $E_x$. Esa razón es la **tasa central** $m_x=D_x/E_x$ (el [cap. 15](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html) explica cómo se estima y se suaviza). Construir la tabla es pasar de $m_x$ a $q_x$ y de ahí a todas las columnas.

*Diagrama: **La construcción columna a columna.** De la tasa central $m_x$ a la probabilidad $q_x$, de ahí a los sobrevivientes $l_x$ y las defunciones $d_x$, a los años vividos $L_x$, a los años por vivir $T_x$ y a la esperanza $\mathring e_x$. Con el último grupo de edad abierto, donde todos mueren y $L_\omega=l_\omega/m_\omega$. Ejemplo: los hombres del país en 2020, edad 65.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-1))

El eslabón es la **fracción del año vivida** $a_x$ (en inglés, *separation factor*): el tiempo, como fracción de año, que viven en promedio dentro del intervalo $[x,x+1)$ quienes mueren en él. Si mueren repartidos parejo durante el año, $a_x=1/2$.

**Proposición 5.8** (de la tasa central a la probabilidad). Sea $a_x=\frac1{d_x}\int_0^1t\,l_{x+t}\mu_{x+t}\,dt$ el tiempo promedio vivido en el año por los que mueren en él. Entonces $L_x=l_{x+1}+a_xd_x$ y

$$
\begin{aligned}q_x&=\frac{m_x}{1+(1-a_x)\,m_x},\\ m_x&=\frac{q_x}{1-(1-a_x)\,q_x}.\end{aligned}\tag{5.2}
$$

**Demostración · [Proposición 5.8](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-qm).** Como $\frac{d}{dt}l_{x+t}=-l_{x+t}\mu_{x+t}$, integrando por partes, $L_x=\int_0^1l_{x+t}dt=\big[t\,l_{x+t}\big]_0^1+\int_0^1t\,l_{x+t}\mu_{x+t}dt=l_{x+1}+a_xd_x$. Con $l_{x+1}=l_x-d_x$ queda $L_x=l_x-(1-a_x)d_x$, y al dividir entre $l_x$, $L_x/l_x=1-(1-a_x)q_x$. Como $m_x=d_x/L_x=q_x\,l_x/L_x$, resulta $m_x=q_x/[1-(1-a_x)q_x]$. Despejando, $m_x\,[1-(1-a_x)q_x]=q_x$ da $m_x=q_x\,[1+(1-a_x)m_x]$, y de ahí la primera fórmula. $\blacksquare$

∎

Con $a_x=\tfrac12$, $q_x=m_x/(1+\tfrac12m_x)=2m_x/(2+m_x)$. Para los grupos de $n$ años de las tablas abreviadas la misma demostración da ${}_nq_x=n\,{}_nm_x/[1+n(1-{}_na_x)\,{}_nm_x]$.

### Las siete columnas, de principio a fin

1. $m_x=D_x/E_x$.
2. $q_x=m_x/[1+(1-a_x)m_x]$, con $a_x=\tfrac12$ en casi todas las edades.
3. $l_0=100\,000$ y $l_{x+1}=l_x(1-q_x)$.
4. $d_x=l_xq_x$ (y $\sum d_x=l_0$).
5. $L_x=l_x-(1-a_x)d_x$.
6. $T_x=L_x+L_{x+1}+\dots+L_\omega$, sumando **de abajo hacia arriba**.
7. $\mathring e_x=T_x/l_x$.

**La última edad es abierta.** En el grupo «100 y más» no se puede decir «hasta $x+1$»: allí mueren todos, así que $q_\omega=1$ y $d_\omega=l_\omega$. Pero $L_\omega$ no es $l_\omega/2$: la definición $m_\omega=d_\omega/L_\omega$ da $L_\omega=l_\omega/m_\omega$, que usa la tasa observada. Para los hombres del país, $l_{100}=687{,}5$ y $m_{100}=0{,}497564$ dan $L_{100}=1\,381{,}7$; con $l/2$ saldría $343{,}8$, y la esperanza de vida al nacer bajaría de 76,2090 a 76,1986 y la de los 65 años de 17,2107 a 17,1983. Poco, pero se nota en la segunda cifra decimal de $e_{65}$.

### La tabla de los hombres y las mujeres del país, 2020

Con las defunciones y la exposición de 2020 (`act.poblacion()`, edades 0 a 100) se calcula $m_x=D_x/E_x$ y se sigue la receta. Por ejemplo, los hombres a los 65 años: $m_{65}=0{,}015204$, $q_{65}=0{,}015204/1{,}007602=0{,}015089$; con $l_{65}=83\,498{,}8$, $d_{65}=83\,498{,}8\cdot0{,}015089=1\,259{,}9$ y $L_{65}=83\,498{,}8-\tfrac12\cdot1\,259{,}9=82\,868{,}9$. Sumando $L_{65}$ hasta $L_{100}$ queda $T_{65}=1\,437\,072{,}0$ y $\mathring e_{65}=1\,437\,072{,}0/83\,498{,}8=17{,}21$.

| Hombres, 2020, $x$ | $m_x$ | $q_x$ | $l_x$ |
|---|---|---|---|
| 0 | 0,013323 | 0,013235 | 100 000,0 |
| 1 | 0,001719 | 0,001718 | 98 676,5 |
| 35 | 0,001249 | 0,001248 | 96 094,2 |
| 65 | 0,015204 | 0,015089 | 83 498,8 |
| 80 | 0,068162 | 0,065916 | 50 248,5 |
| 100+ | 0,497564 | 1,000000 | 687,5 |

| Hombres, 2020, $x$ | $d_x$ | $L_x$ | $T_x$ | $\mathring e_x$ |
|---|---|---|---|---|
| 0 | 1 323,5 | 99 338,3 | 7 620 900,0 | 76,21 |
| 1 | 169,5 | 98 591,8 | 7 521 561,8 | 76,22 |
| 35 | 119,9 | 96 034,2 | 4 204 929,2 | 43,76 |
| 65 | 1 259,9 | 82 868,9 | 1 437 072,0 | 17,21 |
| 80 | 3 312,2 | 48 592,5 | 392 195,6 | 7,81 |
| 100+ | 687,5 | 1 381,7 | 1 381,7 | 2,01 |

Para las mujeres: $\mathring e_0=81{,}63$, $\mathring e_{65}=20{,}64$ y $l_{65}=90\,090{,}5$. Las dos tablas cumplen $\sum d_x=100\,000$. El supuesto del primer año importa poco una vez dada la tasa $m_0$: la edad promedio de los menores de un año que mueren en 2020 en el país es 0,23 años (muchos mueren en el primer mes), y tomar $a_0=0{,}23$ o $a_0=0{,}10$ en lugar de $0{,}5$ cambia $\mathring e_0$ en menos de una milésima.

*Diagrama: **Asegurados frente a población.** $q_x$ en escala logarítmica de los 20 a los 99 años: los hombres del país (rojo), las mujeres (morado), la SULT última (verde) y la SULT en su primer año de selección (azul, punteada). A los 35, la SULT es 0,31 veces la de los hombres y 0,60 veces la de las mujeres; a los 80, 0,50 y 0,76.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-9))

La figura contesta lo que anunció el caso de Emilia: la SULT es la tabla de un grupo seleccionado y su mortalidad queda muy por debajo de la del país. Con las dos tablas, $e_{35}=48{,}35$ para la mujer del país contra $51{,}17$ de la SULT. Es la razón por la que una aseguradora no puede usar sin más la tabla de la población para fijar sus primas, y por la que una oficina de estadística no puede usar la de los asegurados para proyectar la población. Los capítulos 7 en adelante usan la SULT porque lo que calculan son seguros.

> **Laboratorio interactivo: Construye la tabla: introduce las tasas centrales y mira derivarse qₓ, lₓ, dₓ, Lₓ, Tₓ y eₓ columna por columna**
>
> Eliges la fuente de las tasas centrales (hombres o mujeres del país en 2020, la SULT, o una ley de Makeham con tus parámetros), las multiplicas por un factor, cambias la fracción $a_x$ y escribes a mano la tasa de una edad; con el deslizador de columnas, o el botón «Siguiente columna», la tabla se completa una columna a la vez, y dos gráficas muestran $l_x$ y $d_x$. Con todo en 1 salen los 76,21 años de los hombres. ¿Cuánto cambia $\mathring e_0$ al subir todas las tasas un 10 %? ¿Y si cambias solo la tasa de los 65 años? ¿Qué pasa con $\mathring e_0$ al mover $a_0$ de 0,5 a 0,1? ¿Cuánto queda de $\sum d_x$?
>
> Las tasas del país salen de defunciones entre años-persona de 2020 (la última edad, 100, es «100 y más», con q = 1 y L = l / m). La SULT parte de 100 000 a los 20 años; los tres deslizadores de la ley de Makeham construyen, desde el nacimiento, una tabla con μₓ = A + B·cˣ. Escribe una tasa en la edad elegida para cambiar sólo esa fila; mira cómo se propaga hacia abajo (l, d, L) y hacia arriba (T, e). Con m dada, aₓ casi no cambia la esperanza de vida.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-lab-2

### Práctica (en la terminal): Construye en pandas la tabla de mortalidad completa del país en 2020 y compárala con la SULT

La **Human Mortality Database** (HMD, *base de datos de mortalidad humana*) publica las tasas centrales $m_x$ de decenas de países, pero pide un registro gratuito; esta práctica usa los datos del país del curso, que traen lo mismo (defunciones y exposición por edad y sexo) sin registro. Si tienes cuenta en la HMD, descarga `Mx_1x1.txt`, léelo con `pd.read_csv("Mx_1x1.txt", sep=r"\s+", skiprows=2)` y pasa la columna `Female` o `Male` de un año a la función `tabla` (esa lectura no se probó aquí, porque exige el registro). Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado, y descarga `act.py`, que lee los datos del curso del sitio.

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

1. Guarda este programa como `tabla_de_vida.py`.

```
# Cap. 5: la tabla de mortalidad completa del país del curso en 2020, columna a columna, con pandas
# Uso: python tabla_de_vida.py   (escribe tabla_de_vida.png)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from act import poblacion, sult

def tabla(m, a0=0.5):
    """Tabla de mortalidad a partir de las tasas centrales m (edades 0 a 100, la última abierta)."""
    m = np.asarray(m, dtype=float)
    a = np.full(len(m), 0.5)
    a[0] = a0                                   # fracción del año que viven, en promedio, quienes mueren
    q = m / (1 + (1 - a) * m)
    q[-1] = 1.0                                 # en la última edad mueren todos
    l = np.concatenate([[100000.0], 100000 * np.cumprod(1 - q)[:-1]])
    d = l * q
    L = l - (1 - a) * d
    L[-1] = l[-1] / m[-1]                       # intervalo abierto: L = l / m
    T = L[::-1].cumsum()[::-1]
    return pd.DataFrame({"x": np.arange(len(m)), "m": m, "q": q, "l": l, "d": d, "L": L, "T": T, "e": T / l})

p = poblacion()
t20 = p[p.anio == 2020]
tablas = {}
for sexo in ("hombres", "mujeres"):
    r = t20[t20.sexo == sexo].sort_values("edad")
    tablas[sexo] = tabla(r.defunciones / r.exposicion)
    tb = tablas[sexo]
    print(sexo, "e0 =", round(tb.e[0], 2), " e65 =", round(tb.e[65], 2), " suma de d =", round(tb.d.sum(), 1))
print(tablas["hombres"].loc[[0, 1, 35, 65, 80, 100]].round({"m": 6, "q": 6, "l": 1, "d": 1, "L": 1, "T": 1, "e": 2}).to_string(index=False))

# La SULT frente al país: mismas edades, l normalizada a 100 000 a los 20 años
s = sult()
for sexo, tb in tablas.items():
    l20 = tb.l[20]
    for x in (35, 65, 80):
        print(sexo, x, "l/l20 del país =", round(tb.l[x] / l20, 5), " SULT =", round(float(s.lx[s.x == x].iloc[0]) / 1e5, 5))

# Con la tasa m0 dada, la hipótesis para a0 casi no cambia e0
for a0 in (0.5, 0.23, 0.10):
    r = t20[t20.sexo == "hombres"].sort_values("edad")
    print("a0 =", a0, "-> e0 =", round(tabla(r.defunciones / r.exposicion, a0).e[0], 4))

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for sexo, tb in tablas.items():
    ax[0].plot(tb.x, tb.l, label=sexo)
    ax[1].plot(tb.x[:100], tb.d[:100], label=sexo)
ax[0].set_title("l(x): sobrevivientes de 100 000"); ax[1].set_title("d(x): defunciones por edad")
ax[0].set_xlabel("edad"); ax[1].set_xlabel("edad"); ax[0].legend()
plt.tight_layout()
plt.savefig("tabla_de_vida.png")
plt.show()
```

```
python tabla_de_vida.py
```

**Qué observar:** que la esperanza de vida al nacer sale 76,21 años para los hombres y 81,63 para las mujeres (y $e_{65}$ 17,21 y 20,64), las cifras del capítulo, y que $\sum d_x$ da 100 000; que de cada 100 000 personas de 20 años llegan vivas a los 80 el 51,5 % de los hombres y el 66,8 % de las mujeres del país, contra el 75,7 % en la SULT; y que cambiar $a_0$ de 0,5 a 0,1 mueve $e_0$ de 76,209 a 76,2091: importa mucho menos que la propia tasa $m_0$. Los *World Population Prospects* de las Naciones Unidas (https://population.un.org/wpp/) publican tablas de vida de los países para comparar.

## Edades no enteras: distribución uniforme de muertes, fuerza constante y supuesto de Balducci

Una tabla de números da $l_x$ solo para $x$ entero. Pero hay pagos mensuales, pólizas que empiezan a los 35 años y 5 meses, rentas con pagos a mitad de año. Hace falta ${}_tp_x$ para $0<t<1$, y la tabla no lo trae. Se completa con un **supuesto** sobre cómo se reparten las muertes dentro del año.

**Definición 5.9** (los tres supuestos para edades no enteras). Sea $0\le s\le1$ y $p_x=1-q_x$. Dentro del año de edad $x$ a $x+1$ se supone, según el caso:

- **distribución uniforme de muertes** (DUM, *uniform distribution of deaths*, UDD): ${}_sq_x=s\,q_x$; es decir, $l_{x+s}$ baja en línea recta;
- **fuerza de mortalidad constante** (*constant force*): $\mu_{x+s}=\mu$ para $0\le s<1$;
- **supuesto de Balducci** (*Balducci assumption*, también llamado hiperbólico): ${}_{1-s}q_{x+s}=(1-s)\,q_x$; es decir, $1/l_{x+s}$ baja en línea recta.

**Teorema 5.10** (probabilidades y fuerza bajo cada supuesto). Para $0\le t\le1$:

- **DUM:** ${}_tp_x=1-t\,q_x$ y $\mu_{x+t}=\dfrac{q_x}{1-t\,q_x}$, creciente en $t$;
- **fuerza constante:** ${}_tp_x=p_x^{\,t}$ y $\mu_{x+t}=-\ln p_x$, constante;
- **Balducci:** ${}_tp_x=\dfrac{p_x}{1-(1-t)\,q_x}$ y $\mu_{x+t}=\dfrac{q_x}{1-(1-t)\,q_x}$, decreciente en $t$.

**Demostración · [Teorema 5.10](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-formulas).** **DUM.** ${}_tp_x=1-{}_tq_x=1-tq_x$, y $\mu_{x+t}=-\frac{d}{dt}\ln{}_tp_x=q_x/(1-tq_x)$, que crece con $t$ porque el denominador baja. **Fuerza constante.** Con $\mu_{x+s}=\mu$, ${}_tp_x=\exp(-\int_0^t\mu\,ds)=e^{-\mu t}$; en $t=1$, $p_x=e^{-\mu}$, así que $\mu=-\ln p_x$ y ${}_tp_x=p_x^t$. **Balducci.** Supón que $1/l_{x+s}$ es lineal: $1/l_{x+s}=(1-s)/l_x+s/l_{x+1}$. Entonces $l_{x+1}/l_{x+s}=(1-s)p_x+s=1-(1-s)q_x$, que equivale a ${}_{1-s}q_{x+s}=(1-s)q_x$ (la definición, de ida y de vuelta). Entonces $l_x/l_{x+t}=(1-t)+t/p_x$, y ${}_tp_x=l_{x+t}/l_x=1\big/\big[(1-t)+t/p_x\big]=p_x/[(1-t)p_x+t]=p_x/[1-(1-t)q_x]$. Su fuerza es $\mu_{x+t}=\frac{d}{dt}\ln[(1-t)p_x+t]=q_x/[1-(1-t)q_x]$, que **decrece** en $t$. $\blacksquare$

∎

Observa la consecuencia de Balducci: la fuerza de mortalidad **baja** dentro del año, de $q_x/p_x$ a $q_x$, lo contrario de lo que se espera de una población que envejece. Con DUM sube de $q_x$ a $q_x/p_x$. Con fuerza constante no se mueve.

*Diagrama: **La fuerza de mortalidad dentro del año bajo cada supuesto.** $1\,000\,\mu$ entre los 80 y los 84 años en la SULT. La exacta (negra, punteada) sube suave; la uniforme (verde) sube dentro de cada año y da un salto al empezar el siguiente; la de fuerza constante (azul) hace escalones; la de Balducci (roja) baja dentro del año.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-7))

**Proposición 5.11** (orden de los tres supuestos). Para $0<t<1$ y $0<q_x<1$: $\;1-tq_x\;\ge\;p_x^{\,t}\;\ge\;\dfrac{p_x}{1-(1-t)q_x}$, con igualdades solo si $t=0$ o $t=1$.

**Demostración · [Proposición 5.11](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-orden).** Para $0<s<1$ la función $u\mapsto u^s$ es cóncava, así que queda bajo su tangente en $u=1$: $u^s\le1+s(u-1)$. Con $u=p_x=1-q_x$, $p_x^s\le1-sq_x$. Con $s=t$ sale la primera desigualdad. Con $s=1-t$, $p_x^{1-t}\le1-(1-t)q_x$, y dividiendo $p_x$ entre cada lado, $p_x^t=p_x/p_x^{1-t}\ge p_x/[1-(1-t)q_x]$, la segunda. La concavidad es estricta, así que las igualdades solo ocurren en los extremos. $\blacksquare$

∎

En la SULT a los 80 años, con $q_{80}=0{,}032658$, la probabilidad exacta de vivir medio año más es ${}_{0,5}p_{80}=0{,}984009$ y los supuestos dan:

| $t=0{,}5$, $x=80$ | ${}_{0,5}p_{80}$ | error (aprox. − exacta) |
|---|---|---|
| exacta (Makeham) | 0,984009 | — |
| DUM | 0,983671 | −0,000338 |
| fuerza constante | 0,983535 | −0,000474 |
| Balducci | 0,983400 | −0,000610 |

El orden de la proposición se ve. Cuánto importa depende de $q_x$: a los 35 años ($q_{35}=0{,}000391$) los tres difieren de la exacta en menos de $3\cdot10^{-6}$, y a los 100 ($q_{100}=0{,}289584$) la exacta es ${}_{0,5}p_{100}=0{,}847079$ y los supuestos dan 0,855208 (DUM, 0,0081 por encima), 0,842862 (fuerza constante, 0,0042 por debajo) y 0,830694 (Balducci, 0,0164 por debajo). La diferencia sobre una póliza es despreciable en edades de seguro y no lo es en edades de renta vitalicia tardía.

*Diagrama: **Error de cada supuesto a lo largo del año, en diezmilésimas.** Aproximada menos exacta a los 80 años (izquierda; los tres quedan por debajo, entre $-3{,}4$ y $-6{,}1$ a mitad de año) y a los 100 años (derecha; la DUM sobrestima en 81,3 y las otras dos subestiman, en 42,2 y 163,9). Todos tocan cero en $t=0$ y $t=1$, donde la tabla es exacta.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-6))

Otra limitación: a los 80 años la probabilidad exacta de morir es $0{,}015991$ en el primer semestre y $0{,}016667$ en el segundo (la mortalidad crece), y la DUM reparte $0{,}016329$ a cada uno.

**Teorema 5.12** (DUM y la parte fraccionaria de la vida futura). Sea $K_x=\lfloor T_x\rfloor$ la vida futura entera y $U_x=T_x-K_x$ su parte fraccionaria. Se cumple la DUM en todos los años de edad si y solo si $U_x$ es uniforme en $(0,1)$ e independiente de $K_x$.

**Demostración · [Teorema 5.12](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-sk).** Para $k\ge0$ y $0\le s<1$, $P(K_x=k,\,U_x\le s)=P(k\le T_x\le k+s)={}_kp_x\,{}_sq_{x+k}$. Bajo la DUM, ${}_sq_{x+k}=s\,q_{x+k}$, y como $P(K_x=k)={}_kp_x\,q_{x+k}$, resulta $P(K_x=k,U_x\le s)=s\,P(K_x=k)$ para todo $k$: dado $K_x=k$, $U_x$ es uniforme, y como la distribución condicional no depende de $k$, es independiente de $K_x$. Recíprocamente, si $U_x$ es uniforme e independiente de $K_x$, $P(K_x=k,U_x\le s)=s\,P(K_x=k)$ y dividiendo entre ${}_kp_x$ se obtiene ${}_sq_{x+k}=s\,q_{x+k}$. $\blacksquare$

∎

**Corolario 5.13** (consecuencias exactas de la DUM). Bajo la DUM, $L_x=l_x-\tfrac12d_x$, $m_x=q_x/(1-\tfrac12q_x)$ y $\mathring e_x=e_x+\tfrac12$ (con $e_x=\sum_{k\ge1}{}_kp_x$ la esperanza abreviada del [cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html)).

**Demostración · [Corolario 5.13](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-dum).** Con $l_{x+t}=l_x-t\,d_x$, $L_x=\int_0^1(l_x-t\,d_x)dt=l_x-\tfrac12d_x$ y $m_x=d_x/L_x=q_x/(1-\tfrac12q_x)$ (es [(5.2)](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#eq:mact05-qm) con $a_x=\tfrac12$). Luego $T_x=\sum_{k\ge0}(l_{x+k}-\tfrac12d_{x+k})=\sum_{k\ge0}l_{x+k}-\tfrac12l_x$, porque $\sum_{k\ge0}d_{x+k}=l_x$; dividiendo entre $l_x$, $\mathring e_x=1+e_x-\tfrac12=e_x+\tfrac12$. $\blacksquare$

∎

En la SULT, $\mathring e_{35}=51{,}1708$ y $e_{35}+\tfrac12=51{,}1709$: la DUM es muy buena. Qué usar en la práctica: con tablas anuales y mortalidad creciente, la **DUM** es el supuesto por omisión y el que usan los capítulos siguientes cuando necesitan una edad fraccionaria (por ejemplo, ${}_{1/12}p_x\approx1-q_x/12$ para un pago mensual) y la de **Balducci**, cuya fuerza baja dentro del año, se usa poco.

> **Laboratorio interactivo: Entre dos edades enteras, compara ₜpₓ bajo los tres supuestos de interpolación**
>
> Con los deslizadores de la edad $x$ (de 20 a 115) y de la fracción del año $t$, el laboratorio dibuja ${}_tp_x$ exacta (Makeham) y bajo los tres supuestos, y a la derecha el error de cada uno en diezmilésimas, con los valores a 6 decimales. Antes de mover nada, apuesta cuál supuesto queda más cerca de la exacta a los 80 años con $t=0{,}5$ y revela. ¿Qué supuesto sobrestima y cuál subestima a los 100 años? ¿A partir de qué edad el error pasa de una diezmilésima? ¿Dónde el error es máximo dentro del año?
>
> Con q = 1 − pₓ (SULT, i = 5 %): uniforme, ₜpₓ = 1 − t·q; fuerza constante, ₜpₓ = pₓ^t; Balducci, ₜpₓ = pₓ / (1 − (1 − t)·q). A la derecha, aproximada − exacta en diezmilésimas (10⁻⁴).
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-lab-3

## Tablas selectas y últimas

### La selección y su desvanecimiento

Quien acaba de contratar un seguro de vida **pasó** un examen médico y una declaración de salud: quien estaba gravemente enfermo no está en la cartera. Por eso, durante los primeros años, muere menos gente de la cartera de la que indica la tabla de toda la población de la misma edad. Con el tiempo el efecto se disipa: los asegurados se enferman como todos. Es la **selección** (*selection*) y su desvanecimiento.

**Definición 5.14** (tabla selecta y tabla última). En una tabla **selecta y última** (*select and ultimate*), la probabilidad de morir depende de la edad $[x]$ **a la que la persona fue seleccionada** y de los años $j$ transcurridos desde entonces: $q_{[x]+j}$ es la probabilidad de morir en el año de edad $x+j$ de alguien seleccionado a la edad $x$. Pasado el **período de selección** de $r$ años, la selección ya no influye: $q_{[x]+j}=q_{x+j}$ para $j\ge r$, y las $q_{x+j}$ forman la tabla **última** (*ultimate*), que se lee solo por edad alcanzada.

La SULT selecta del curso tiene $r=2$ años:

$$
\begin{aligned}q_{[x]}&=0{,}9^2\,q_x=0{,}81\,q_x,\\ q_{[x]+1}&=0{,}9\,q_{x+1},\\ q_{[x]+j}&=q_{x+j}\quad(j\ge2).\end{aligned}\tag{5.3}
$$

*Diagrama: **La tabla selecta de la SULT.** Para las edades de selección 35 a 38, la probabilidad de morir en el primer año, en el segundo y la tasa última del tercero en adelante. Las tres celdas resaltadas de la diagonal son una misma persona de 37 años según cuándo pasó la selección: ahora (0,000353), hace un año (0,000393) o hace dos años o más (0,000436).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-diagrama-8))

La tabla se lee por **filas** (la historia de alguien seleccionado a la edad $[x]$) y por **diagonales** (todos los que hoy tienen la misma edad alcanzada): a los 37 años, el recién seleccionado muere con $0{,}81\,q_{37}=0{,}000353$, el seleccionado hace un año con $0{,}9\,q_{37}=0{,}000393$ y quien lleva dos o más años con $q_{37}=0{,}000436$. A los 35 años, el caso de Emilia, las tres cifras son $0{,}000317$, $0{,}000352$ y $0{,}000391$.

### Probabilidades de supervivencia con selección

**Proposición 5.15** (supervivencia con tabla selecta). Con período de selección $r=2$: ${}_2p_{[x]}=(1-q_{[x]})(1-q_{[x]+1})$ y, para $n\ge2$, ${}_np_{[x]}={}_2p_{[x]}\;{}_{n-2}p_{x+2}$.

**Demostración · [Proposición 5.15](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-selsup).** La supervivencia a dos años es el producto de sobrevivir al primer año y, sabiendo eso, al segundo. A partir de los dos años la persona ya está en la tabla última, y la supervivencia de $n-2$ años a la edad alcanzada $x+2$ es ${}_{n-2}p_{x+2}$ por el mismo argumento, de modo que el producto da ${}_np_{[x]}$. $\blacksquare$

∎

Para Emilia, ${}_2p_{[35]}=0{,}999312$ frente a ${}_2p_{35}=0{,}999196$ de la tabla última: la probabilidad de morir en dos años es $0{,}000688$ contra $0{,}000804$ (un $14\,\%$ menos). En veinte años, ${}_{20}q_{[35]}=0{,}017068$ frente a ${}_{20}q_{35}=0{,}017182$: la ventaja de la selección vive casi toda en los dos primeros años y apenas se nota en un horizonte largo.

Con la tabla última están calculados los valores de los capítulos 7 a 14: una aseguradora real usaría la selecta para las pólizas nuevas y la última para las antiguas, y la póliza de Emilia costaría un poco menos que lo que calcula el [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html). Quien compra una **renta vitalicia**, en cambio, se autoselecciona porque espera vivir mucho: sus tablas tienen mortalidad **menor** que la población. Las tablas del país no son selectas: describen a todos.

> **Laboratorio interactivo: Selecta y última: mueve los años transcurridos desde la selección y mira qₓ unirse a la tabla última**
>
> Con los deslizadores de la edad a la selección $x$ (de 20 a 100) y de los años transcurridos $s$ (de 0 a 5), el laboratorio dibuja $q_{[x]+s}$ y $q_{x+s}$ y la razón entre las dos, que baja a 0,81 en el primer año, a 0,90 en el segundo y vale 1 desde el tercero, y muestra la probabilidad de muerte en 2 y en 20 años con y sin selección. El estado inicial es Emilia al contratar. ¿A qué edad la ventaja de la selección, en valor absoluto, es mayor? ¿Cuánto vale la razón de las probabilidades de muerte en 20 años? ¿Qué cambia si $s=2$?
>
> SULT selecta de 2 años: q[x] = 0,9² · qₓ = 0,81 qₓ y q[x]+1 = 0,9 · qₓ₊₁; desde el tercer año, q[x]+s = qₓ₊ₛ. A la izquierda, la tasa que enfrenta quien se seleccionó a la edad x, año tras año; a la derecha, cuánto menor es que la última.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#05-lab-4

> **En la práctica.** **Dónde vive esto.** La SOA publica sus tablas, selectas y últimas, en el repositorio público mort.soa.org; las tablas de población y sus métodos de construcción las publican la *Human Mortality Database* y las Naciones Unidas (*World Population Prospects*). En R, `lifecontingencies` representa una tabla con la clase `lifetable` y calcula supervivencia, esperanza y valores actuariales, y `demography` construye tablas de vida con la función `lifetable`; en Python, `pymort` lee tablas de la SOA. Las plataformas de modelación actuarial (las plataformas comerciales de modelación) reciben la mortalidad como un archivo de tasas por edad y duración, que el actuario carga, versiona y audita.

## Ejercicios

**Ejercicio 5.1** ★☆☆. Con la SULT, $l_{65}=94\,579{,}7$ y $l_{70}=91\,082{,}4$. ¿Cuántas de las que llegan a los 65 mueren antes de los 70, y cuál es ${}_5q_{65}$? ¿Y ${}_5q_{35}$ de Emilia, con $l_{35}=99\,556{,}7$ y $l_{40}=99\,338{,}3$?

**Pista.** ${}_5q_x=(l_x-l_{x+5})/l_x$.

**Solución.** $94\,579{,}7-91\,082{,}4=3\,497{,}3$ personas, y ${}_5q_{65}=3\,497{,}3/94\,579{,}7=0{,}036977$. Para Emilia, $(99\,556{,}7-99\,338{,}3)/99\,556{,}7=218{,}4/99\,556{,}7\approx0{,}0022$: unas diecisiete veces menos.

**Ejercicio 5.2** ★☆☆. Una tasa central es $m_x=0{,}02$. Calcula $q_x$ con $a_x=\tfrac12$ y con $a_x=0{,}3$.

**Pista.** Usa [(5.2)](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#eq:mact05-qm): $q=m/[1+(1-a)m]$.

**Solución.** Con $a=\tfrac12$: $q=0{,}02/1{,}01=0{,}019802$. Con $a=0{,}3$: $q=0{,}02/(1+0{,}7\cdot0{,}02)=0{,}02/1{,}014=0{,}019724$. Que la fracción cambie tanto como de 0,5 a 0,3 mueve $q$ en la cuarta cifra decimal.

**Ejercicio 5.3** ★☆☆. Una persona muere el 10 de agosto de 2031 a los 40 años y 3 meses. ¿Cuándo nació, a qué cohorte pertenece y en qué triángulo del cuadrado «edad 40, año 2031» está?

**Pista.** Aplica la proposición [Proposición 5.7](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#mact05-triangulos): compara las fracciones $t-Y$ y $x-a$.

**Solución.** Nació hacia el 10 de mayo de 1991 ($t\approx2031{,}61$, $x=40{,}25$, $b=t-x\approx1991{,}36$). Su cohorte es 1991 $=Y-a$, porque $t-Y=0{,}61>x-a=0{,}25$: ya cumplió años en 2031 y cae en el triángulo inferior.

**Ejercicio 5.4** ★★☆. Con $q_{100}=0{,}289584$, calcula ${}_{0,5}p_{100}$ bajo los tres supuestos y di cuál queda más cerca de la exacta, $0{,}847079$.

**Pista.** Las tres fórmulas son $1-tq$, $(1-q)^t$ y $(1-q)/(1-(1-t)q)$ con $t=0{,}5$.

**Solución.** DUM: $1-0{,}144792=0{,}855208$. Fuerza constante: $0{,}710416^{0{,}5}=0{,}842862$. Balducci: $0{,}710416/0{,}855208=0{,}830694$. Los errores son $+0{,}00813$, $-0{,}00422$ y $-0{,}01639$: la de fuerza constante queda más cerca (a los 80 años lo era la DUM): el supuesto «mejor» depende de la edad, y el orden $0{,}855\ge0{,}843\ge0{,}831$ es el de la proposición.

**Ejercicio 5.5** ★★☆. Demuestra que bajo fuerza constante $m_x=\mu$ y, bajo DUM, que $\mu_{x+t}$ es creciente en $t$ mientras que bajo Balducci es decreciente.

**Pista.** Para el primero, $L_x=\int_0^1l_xe^{-\mu t}dt$. Para lo demás, deriva $\mu_{x+t}$ de la tabla del teorema.

**Solución.** $L_x=l_x(1-e^{-\mu})/\mu=d_x/\mu$, de modo que $m_x=d_x/L_x=\mu$. Con DUM, $\mu_{x+t}=q/(1-tq)$ y su derivada $q^2/(1-tq)^2>0$. Con Balducci, $\mu_{x+t}=q/(1-(1-t)q)$ y su derivada $-q^2/(1-(1-t)q)^2<0$.

**Ejercicio 5.6** ★★☆. Con la SULT: $q_{35}=0{,}000391$, $q_{36}=0{,}000412$. Calcula $q_{[35]}$, $q_{[35]+1}$, $q_{[34]+1}$ y ${}_2p_{[35]}$.

**Pista.** Usa [(5.3)](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html#eq:mact05-sel): $q_{[x]}=0{,}81q_x$ y $q_{[x]+1}=0{,}9q_{x+1}$.

**Solución.** $q_{[35]}=0{,}81\cdot0{,}000391=0{,}000317$; $q_{[35]+1}=0{,}9\cdot0{,}000412=0{,}000371$; $q_{[34]+1}=0{,}9\,q_{35}=0{,}000352$ (alguien de 35 años seleccionado hace un año); ${}_2p_{[35]}=(1-0{,}000317)(1-0{,}000371)=0{,}999312$.

**Ejercicio 5.7** ★★☆. Con $l_{65}=90\,090{,}5$ y $l_{80}=65\,681{,}5$ para las mujeres del país (2020) y $l_{65}=94\,579{,}7$, $l_{80}=75\,657{,}2$ en la SULT, calcula ${}_{15}p_{65}$ en cada tabla e interpreta la diferencia.

**Pista.** ${}_{15}p_{65}=l_{80}/l_{65}$ en cada tabla (cada una con su raíz).

**Solución.** Mujeres del país: $65\,681{,}5/90\,090{,}5=0{,}7291$. SULT: $75\,657{,}2/94\,579{,}7=0{,}7999$. La SULT sobrevive casi siete puntos más porque describe asegurados seleccionados; si se usara la tabla de la población para una renta vitalicia comprada por personas sanas, se subestimaría lo que vivirán.

**Ejercicio 5.8** ★★★. Demuestra que en el último grupo abierto $L_\omega=l_\omega/m_\omega$ y calcula cuánto cambia $T_{65}$ de los hombres del país si por error se usa $L_{100}=l_{100}/2$ ($l_{100}=687{,}5$, $m_{100}=0{,}497564$, $l_{65}=83\,498{,}8$). ¿Cuánto cambia $\mathring e_{65}$?

**Pista.** En el último grupo mueren todos: $d_\omega=l_\omega$, y $m_\omega=d_\omega/L_\omega$ por definición.

**Solución.** De $m_\omega=d_\omega/L_\omega$ y $d_\omega=l_\omega$ sale $L_\omega=l_\omega/m_\omega=687{,}5/0{,}497564=1\,381{,}7$. Con $l_\omega/2=343{,}8$ el total $T_{65}$ baja $1\,381{,}7-343{,}8=1\,037{,}9$, y $\mathring e_{65}$ cae $1\,037{,}9/83\,498{,}8=0{,}0124$ años (de 17,2107 a 17,1983). Para $x=100$, $\mathring e_{100}$ pasaría de 2,01 a 0,5.

## Con la IA

### Prompt para la IA: Revisa mi construcción de una tabla de mortalidad

```
Te paso las defunciones y la exposición (personas-año) por edad de un año de calendario, y la tabla que construí con $m_x=D_x/E_x$, $q_x=m_x/(1+(1-a_x)m_x)$, $l_{x+1}=l_x(1-q_x)$, $L_x=l_x-(1-a_x)d_x$ y $T_x$ sumando de abajo hacia arriba. Dime, en orden: cómo calculé $L_\omega$ en la última edad abierta (debe ser $l_\omega/m_\omega$); si $\sum d_x=l_0$; si $a_0$ está justificado para los menores de un año; si la esperanza de vida al nacer coincide con la publicada; y qué supuesto de edades fraccionarias uso al tomar $a_x=\tfrac12$. Explica cada hallazgo con una cifra de mi tabla y no corrijas nada sin mi permiso.
```

## La idea clave

Una tabla de mortalidad es una **cohorte imaginaria**: $l_x$ es el número esperado de sobrevivientes a cada edad, $d_x$, $q_x$, $L_x$, $T_x$ y $\mathring e_x=T_x/l_x$ salen de $l_x$ por restas, cocientes y sumas, y se construye desde las tasas centrales con $q_x=m_x/[1+(1-a_x)m_x]$, dejando la última edad abierta con $L_\omega=l_\omega/m_\omega$. El diagrama de Lexis distingue la tabla de **período** (la mortalidad de un solo año) de la de **cohorte** (la de una diagonal real). Entre edades enteras, la distribución uniforme de muertes da ${}_tp_x=1-tq_x$, la fuerza constante $p_x^t$ y Balducci $p_x/[1-(1-t)q_x]$, siempre en ese orden. Y la tabla de los seguros es **selecta**: durante los dos primeros años la mortalidad es el $81\,\%$ y el $90\,\%$ de la última.

*Una tabla de mortalidad es una cohorte imaginaria que vive toda su vida con las tasas de un año.*

## Pruébate

### Pruébate

- **¿Qué es $l_x$ en una tabla de mortalidad?**
  Respuesta: El número esperado de sobrevivientes a la edad $x$ de una cohorte ficticia con raíz $l_{x_0}$ (100 000), $l_x=l_{x_0}\,{}_{x-x_0}p_{x_0}$.
- **¿Qué mide $L_x$ y qué mide $T_x$?**
  Respuesta: $L_x=\int_0^1l_{x+t}dt$ son los años vividos por la cohorte entre $x$ y $x+1$; $T_x$ es la suma de $L_{x+k}$ para todo $k\ge0$, los años por vivir desde $x$; y $\mathring e_x=T_x/l_x$.
- **¿Por qué $m_x$ y $q_x$ no son lo mismo?**
  Respuesta: $m_x$ divide las defunciones entre los años vividos ($L_x$) y $q_x$ entre los que empiezan el año ($l_x$); con $a_x=\tfrac12$, $q_x=m_x/(1+\tfrac12m_x)$.
- **¿Cómo se calcula $L$ en el último grupo abierto?**
  Respuesta: $L_\omega=l_\omega/m_\omega$, porque allí todos mueren ($d_\omega=l_\omega$) y $m_\omega=d_\omega/L_\omega$.
- **¿Qué diferencia hay entre una tabla de período y una de cohorte?**
  Respuesta: La de período encadena las tasas de un solo año de calendario; la de cohorte sigue la diagonal real de una generación. Si la mortalidad baja, la de período sobrestima lo que vive la generación.
- **¿Cuál es el orden de ${}_tp_x$ bajo los tres supuestos?**
  Respuesta: $1-tq_x\ge p_x^t\ge p_x/[1-(1-t)q_x]$, es decir, DUM $\ge$ fuerza constante $\ge$ Balducci.
- **¿Qué significa $q_{[x]+1}$ en la SULT selecta?**
  Respuesta: La probabilidad de morir en el segundo año de alguien seleccionado a la edad $x$: $0{,}9\,q_{x+1}$.
- **¿Qué tabla usa el curso, y por qué es distinta de la del país?**
  Respuesta: La SULT: describe asegurados seleccionados, con menos mortalidad que la población (a los 35, $0{,}31$ veces la de los hombres del país).

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo construyen las tablas de la Human Mortality Database las edades más altas, donde hay pocas defunciones y los datos son inestables?
   Pista: busca «HMD methods protocol Kannisto old age mortality».
2. ¿Qué fórmulas estiman $a_0$, la fracción del primer año que viven los menores de un año que mueren, cuando no se tienen las defunciones por mes, y cómo dependen de la tasa $m_0$?
   Pista: busca «Coale Demeny a0 formula infant separation factor».
3. ¿Cómo se construye una tabla abreviada, con grupos de cinco años, y qué métodos (Reed-Merrell, Greville) convierten ${}_5m_x$ en ${}_5q_x$?
   Pista: busca «abridged life table Greville Reed Merrell method».
4. ¿Cómo se estima la exposición $E_x$ (personas-año) cuando solo hay un censo cada diez años y no la población mes a mes?
   Pista: busca «person-years exposure estimation census mid-year population».

## Para saber más

### Para saber más

- [Life table](https://en.wikipedia.org/wiki/Life_table) · las columnas y la construcción de una tabla de vida, en inglés
- [Tablas de mortalidad](https://es.wikipedia.org/wiki/Tablas_de_mortalidad) · el concepto, en español
- [Diagrama de Lexis](https://es.wikipedia.org/wiki/Diagrama_de_Lexis) · edades, años y cohortes, en español
- [Actuarial notation](https://en.wikipedia.org/wiki/Actuarial_notation) · la notación internacional de las tablas, en inglés
- [Gompertz–Makeham law of mortality](https://en.wikipedia.org/wiki/Gompertz%E2%80%93Makeham_law_of_mortality) · la ley detrás de la SULT, que se estudia en el cap. 6
- [Human Mortality Database](https://www.mortality.org/) · tasas centrales y tablas de vida de decenas de países, con registro gratuito
- [HMD Methods Protocol](https://www.mortality.org/File/GetDocument/Public/Docs/MethodsProtocolV6.pdf) · cómo construye la HMD sus tablas de vida a partir de defunciones y exposición, en inglés
- [World Population Prospects](https://population.un.org/wpp/) · tablas de vida de las Naciones Unidas por país y período
- [SOA Mortality and Other Rate Tables](https://mort.soa.org/) · tablas selectas y últimas de la Society of Actuaries
- [lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete para tablas de vida y valores actuariales, en CRAN (Comprehensive R Archive Network, el repositorio oficial de paquetes de R)
- [demography](https://cran.r-project.org/package=demography) · el paquete de R para tablas de vida y proyección de mortalidad
