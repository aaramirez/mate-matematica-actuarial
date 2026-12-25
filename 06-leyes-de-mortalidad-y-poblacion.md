---
titulo: "Leyes de mortalidad y teoría de la población"
curso: "Matemática actuarial"
posicion: "Capítulo 06 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Leyes de mortalidad y teoría de la población

*Una tabla de mortalidad tiene cien filas; una ley de mortalidad la resume en dos o tres números. Ajustada a las mujeres del país en 2020 entre los 30 y los 90 años, la ley de Makeham da A = 0,000221, B = 7,87·10⁻⁶ y c = 1,1132 con un error cuadrático medio de 0,057 en log q, mientras Gompertz sola (error 0,117) y Weibull (0,343) se quedan cortas y De Moivre ni se acerca. La SULT de los seguros resulta ser exactamente una ley de Makeham: la razón de la tercera a la segunda diferencia de log l vale 0,124 = c − 1 en todas las edades. La segunda mitad del capítulo cambia de escala, de una vida a una población: la estacionaria, donde natalidad y mortalidad valen 1/e₀ (12,68 por mil con la mortalidad del país, contra 13,04 y 6,38 reales), y la estable de Lotka, cuya tasa intrínseca con la fecundidad de 2020 es −4,59 por mil al año aunque la población todavía crece 5,79 por mil. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta aquí la mortalidad vivió en una tabla: una fila por edad, con $q_x$, $l_x$ y $\mathring e_x$ ([cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)). Una tabla es fiel, pero es muda: no dice por qué la mortalidad sube como sube, no permite comparar dos poblaciones con dos números ni sirve para extrapolar. Una **ley de mortalidad** (*mortality law*) hace lo contrario: propone una forma para la fuerza de mortalidad $\mu_x$ con dos o tres parámetros, y de ella sale todo lo demás ([cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html)). La segunda mitad del capítulo sube de escala: si cada vida sigue la tabla y nacen personas cada año, ¿qué forma toma la población entera? Dos casos limpios, la **estacionaria** y la **estable**, explican de dónde vienen las tasas de natalidad y de mortalidad de un país y por qué una población puede crecer aunque su fecundidad esté bajo el reemplazo.

> **Imagínalo así.** Una ley de mortalidad es una receta, y una tabla es el plato servido. La tabla enumera cada edad; la ley dice «la mortalidad se duplica cada seis años y medio, más un fondo constante por accidentes». Con la receta se cocina para otra población o para otros años; con el plato solo se puede mirar. Y como toda receta, simplifica: al ajustarla se ve en qué ingredientes no alcanza.

**Observación 6.1** (El caso de Emilia). Emilia Tobar (35 años el 1 de marzo de 2028) contrata con la SULT (*Standard Ultimate Life Table*, la tabla de las personas aseguradas), que resulta ser exactamente una ley de Makeham. Con la mortalidad de las mujeres del país, la tabla del curso, Emilia tendría $\mathring e_{35}=48{,}35$ años por delante y no los $51{,}17$ de la SULT, y la probabilidad de llegar a los 65 sería $0{,}9225$ en lugar de $0{,}9500$. La diferencia no es un error: los asegurados son una población seleccionada y con mejor salud que el promedio. Este capítulo trata las dos tablas con la misma herramienta y deja ver la diferencia en tres números ($A$, $B$ y $c$).

## Las leyes de De Moivre, Gompertz, Makeham y Weibull

Cada ley propone una forma para $\mu_x$; la supervivencia desde el nacimiento sale de $s(x)={}_xp_0=\exp\bigl(-\int_0^x\mu_u\,du\bigr)$ ([cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html)). En la tabla, $l_x=l_0\,s(x)$. Las cuatro leyes del capítulo, de la más simple a la que mejor describe a los adultos (salvo Weibull, que viene de otro campo), son:

- **De Moivre** (1725): $\mu_x=\dfrac1{\omega-x}$ y $s(x)=1-\dfrac x\omega$ para $0\le x\le\omega$. Un parámetro: $\omega$, la edad máxima.
- **Gompertz** (1825): $\mu_x=Bc^x$ y $s(x)=\exp\!\Bigl(-\dfrac{B(c^x-1)}{\ln c}\Bigr)$. Dos parámetros: $B>0$ y $c>1$.
- **Makeham** (1860): $\mu_x=A+Bc^x$ y $s(x)=\exp\!\Bigl(-Ax-\dfrac{B(c^x-1)}{\ln c}\Bigr)$. Tres parámetros: $A\ge0$, $B>0$ y $c>1$.
- **Weibull** (1951): $\mu_x=\dfrac k\sigma\Bigl(\dfrac x\sigma\Bigr)^{k-1}$ y $s(x)=\exp\!\bigl(-(x/\sigma)^k\bigr)$. Dos parámetros: $k>0$ y $\sigma>0$.

**De Moivre** (*De Moivre's law*) dice que las muertes se reparten parejo entre el nacimiento y la edad $\omega$: la edad al morir es uniforme en $[0,\omega]$. Es la más simple y la menos realista, pero sirve para hacer cuentas a mano y para ver la idea de $\mu_x$ creciente: $\mu_x=1/(\omega-x)$ sube sin límite al acercarse a $\omega$. Con ella, $\mathring e_x=(\omega-x)/2$.

**Gompertz** (*Gompertz's law*) nació de la observación de que la mortalidad de los adultos se multiplica por un factor fijo cada año de edad. **Makeham** agrega una constante $A$ que no depende de la edad: la mortalidad por causas externas. **Weibull** (*Weibull distribution*) viene de la ingeniería de confiabilidad: con $k>1$ la fuerza crece como una potencia de la edad.

**Proposición 6.2** (supervivencia de Gompertz y Makeham). Si $\mu_x=A+Bc^x$ con $c>1$, entonces

$$
s(x)=\exp\Bigl(-Ax-\frac{B}{\ln c}\,(c^x-1)\Bigr),\qquad {}_tp_x=\exp\Bigl(-At-\frac{Bc^x}{\ln c}\,(c^t-1)\Bigr).\tag{6.1}
$$

Gompertz es el caso $A=0$. Además $\mu_{x+h}-A=c^h(\mu_x-A)$: el término de la edad se multiplica por $c^h$ al avanzar $h$ años, es decir, se duplica cada $\ln2/\ln c$ años.

**Demostración · [Proposición 6.2](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-gm).** Como $\int_0^x(A+Bc^u)\,du=Ax+B\,(c^x-1)/\ln c$ (porque $\tfrac d{du}c^u=c^u\ln c$), la fórmula de $s(x)$ sale de $s(x)=\exp(-\int_0^x\mu_u\,du)$. Para ${}_tp_x=s(x+t)/s(x)$, el exponente es $-A(x+t)-B(c^{x+t}-1)/\ln c+Ax+B(c^x-1)/\ln c=-At-Bc^x(c^t-1)/\ln c$. Por último, $\mu_{x+h}-A=Bc^{x+h}=c^h\,Bc^x$, y $c^h=2$ cuando $h=\ln2/\ln c$. $\blacksquare$

∎

Una propiedad útil de Gompertz y Makeham es la **edad modal** (*modal age at death*), la edad donde las muertes son más frecuentes.

**Proposición 6.3** (la moda de las muertes). Con $\mu_x=A+Bc^x$ la densidad de la edad al morir, $f(x)=s(x)\mu_x$, tiene su máximo adulto en la edad $M$ tal que $u=Bc^M$ resuelve $u^2+(2A-\ln c)\,u+A^2=0$, es decir $u=\tfrac12\bigl[\ln c-2A+\sqrt{\ln c\,(\ln c-4A)}\,\bigr]$. Si $A=0$ (Gompertz), $M=\dfrac1{\ln c}\ln\dfrac{\ln c}{B}$.

**Demostración · [Proposición 6.3](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-moda).** Como $s'=-\mu s$, la derivada de $f=s\mu$ es $f'=s(\mu'-\mu^2)$. Se anula donde $\mu'=\mu^2$. Aquí $\mu'=Bc^x\ln c=u\ln c$ y $\mu=A+u$, así que $(A+u)^2=u\ln c$, o sea $u^2+(2A-\ln c)u+A^2=0$. Las dos raíces son reales si $\ln c>4A$, y la mayor es la moda; la menor, del orden de $A^2/\ln c$, corresponde a una edad negativa y no cuenta. Con $A=0$, $u=\ln c$ y $Bc^M=\ln c$. $\blacksquare$

∎

Con los parámetros que se ajustan abajo para las mujeres del país, la moda de Makeham está en los $88{,}75$ años y la de Gompertz en los $89{,}13$. La SULT, con $c=1{,}124$, la tiene en los $91{,}30$.

*Diagrama: **Las cuatro leyes en escala logarítmica.** Fuerza de mortalidad de los 30 a los 100 años para las mujeres del país en 2020: los puntos son la tabla y las curvas, las cuatro leyes con los parámetros ajustados en la sección siguiente. Gompertz es una recta (la mortalidad se multiplica por $c$ cada año, $\ln\mu_x=\ln B+x\ln c$) y Makeham se curva hacia arriba a la izquierda por la constante $A$. Weibull, una potencia, se aplana y queda por debajo de la tabla desde los 80. De Moivre casi no sube.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-1))

*Diagrama: **La bañera de la mortalidad.** Logaritmo de la tasa central de mortalidad de 0 a 99 años para hombres y mujeres del país en 2020. Cae rápido en la infancia, tiene una pequeña joroba hacia los 20 años (accidentes y violencia, más alta en los hombres) y sube casi en línea recta desde los 30. La parte recta, sombreada de 30 a 90, es la que una ley de dos o tres parámetros describe bien; la línea discontinua es la Makeham de las mujeres prolongada fuera de su ventana.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-2))

*Diagrama: **Las dos fuentes de Makeham.** $\mu_x=A+Bc^x$ separa una constante $A=0{,}000221$ (causas que no dependen de la edad) y un término $Bc^x$ que se duplica cada 6,47 años. En escala logarítmica la suma es casi $A$ en los jóvenes y casi $Bc^x$ en los viejos; se igualan a los $\ln(A/B)/\ln c=31{,}1$ años. En la SULT ($A=0{,}00022$, $B=0{,}0000027$, $c=1{,}124$) se igualan a los $37{,}6$ y el término de la edad se duplica cada 5,93 años.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-3))

## Ajuste de una ley a una tabla

Ajustar una ley es elegir sus parámetros para que la ley se parezca a la tabla. Hay que decidir tres cosas: cuál es la distancia, en qué edades se mide y cómo se maneja la ley en cada edad.

**La distancia.** La mortalidad varía en más de dos órdenes de magnitud entre los 30 y los 90 años ($q_{30}=0{,}0004$ y $q_{90}=0{,}124$). Medir el error en $q_x$ haría que los pocos puntos de la vejez decidieran todo el ajuste. Se mide en **escala logarítmica**, es decir, en error relativo: se minimiza

$$
\sum_{x=x_0}^{x_1}\bigl(\ln q_x^{\text{ley}}-\ln q_x\bigr)^2,\qquad q^{\text{ley}}_x=1-\frac{s(x+1)}{s(x)},\tag{6.2}
$$

con $q^{\text{ley}}_x$ **exacta** (sale de [(6.1)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-makeham)). Es el criterio del capítulo; con exposiciones muy distintas por edad se prefiere la máxima verosimilitud de Poisson, que se retoma en el cap. 15 y da casi lo mismo aquí ($A=0{,}000224$, $B=7{,}86\cdot10^{-6}$, $c=1{,}1132$ para las mujeres; la máxima verosimilitud en general está en [Inferencia](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html)).

**La ventana.** Las leyes describen a los adultos. Los datos son los del país en 2020, y la ventana es de los **30 a los 90 años**: antes están la mortalidad de la infancia y la joroba de los jóvenes, y después la de las edades extremas, con muy poca exposición (la figura de la bañera lo muestra).

*Diagrama: **El flujo del ajuste de una ley a una tabla.** Se lee de arriba abajo: elegir la tabla y la ventana de edades (30 a 90), pasar a logaritmos, dar valores iniciales con la pendiente de $\ln q_x$, minimizar la suma de cuadrados y mirar los errores edad por edad. Si los errores tienen un patrón, se vuelve a minimizar con otra ley u otra ventana; si no, se usa la ley. Abajo, los tres errores cuadráticos medios de las mujeres del país: Gompertz $0{,}117$, Makeham $0{,}057$ y Weibull $0{,}343$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-4))

**Cómo se ajusta.** Gompertz y Weibull se linealizan para obtener valores iniciales; Makeham se minimiza con un optimizador no lineal (`curve_fit`). De Moivre se ajusta a la supervivencia $s(x)/s(30)$ entre los 30 y los 100 años, porque en logaritmos su fuerza $1/(\omega-x)$ casi no cambia en la ventana y el ajuste daría $\omega=200$ años (en los hombres, $133$). Los parámetros son:

| ley | mujeres | hombres |
|---|---|---|
| Gompertz, $B$ y $c$ | $1{,}575\cdot10^{-5}$ y $1{,}10298$ | $3{,}498\cdot10^{-5}$ y $1{,}09806$ |
| Makeham, $A$, $B$ y $c$ | $0{,}000221$; $7{,}869\cdot10^{-6}$; $1{,}11317$ | $0{,}000464$; $1{,}584\cdot10^{-5}$; $1{,}10963$ |
| Weibull, $k$ y $\sigma$ | $6{,}4415$ y $91{,}16$ | $6{,}1819$ y $84{,}78$ |
| De Moivre, $\omega$ | $146{,}63$ | $124{,}99$ |
| error cuadrático medio (RMSE, *root mean square error*) de $\ln q$: Gompertz, Makeham, Weibull | $0{,}117$; $0{,}057$; $0{,}343$ | $0{,}121$; $0{,}047$; $0{,}337$ |

Makeham gana en los dos sexos: el término $A$ acomoda a la vez a los de 30 años y a los de 90. Con $A=0$, Gompertz ajusta la pendiente pero no puede doblar la curva a la izquierda. Weibull impone que $\ln\mu_x$ crezca como $(k-1)\ln x$ (una potencia, no una exponencial) y se aplana donde la tabla sigue subiendo. La tabla siguiente compara la probabilidad de morir $q_x$ de las mujeres con la de cada ley:

| $q_x$ | edad 30 | edad 65 | edad 80 | edad 90 |
|---|---|---|---|---|
| tabla | $0{,}00043$ | $0{,}00902$ | $0{,}04298$ | $0{,}12361$ |
| Gompertz | $0{,}00031$ | $0{,}00963$ | $0{,}04122$ | $0{,}10611$ |
| Makeham | $0{,}00043$ | $0{,}00901$ | $0{,}04335$ | $0{,}12107$ |
| Weibull | $0{,}00018$ | $0{,}01163$ | $0{,}03528$ | $0{,}06567$ |
| De Moivre | $0{,}00857$ | $0{,}01225$ | $0{,}01501$ | $0{,}01766$ |

La esperanza de vida a los 65 años lo confirma: tabla $20{,}64$ años; Makeham, $20{,}62$; Gompertz, $21{,}06$; Weibull, $23{,}36$; De Moivre, $40{,}8$.

### Dónde falla y por qué

Los errores de Makeham en $\ln q$ por tramos de edad (mujeres) son:

| edades | residuo medio | error mayor |
|---|---|---|
| 1 a 14 | $-0{,}064$ | $1{,}837$ |
| 15 a 29 | $-0{,}128$ | $0{,}471$ |
| 30 a 90 | $0{,}000$ | $0{,}162$ |
| 91 a 99 | $+0{,}033$ | $0{,}087$ |

En la ventana el residuo medio es cero por construcción y el mayor, $0{,}16$ (un 17 %), es el ruido de las defunciones, que son conteos. Fuera de ella la ley se equivoca por dos causas distintas. En la infancia y en la juventud porque aparecen fenómenos que la forma $A+Bc^x$ no contiene: la mortalidad infantil, que cae muy rápido, y la joroba de los jóvenes; la constante $A$ que ajusta a los adultos no tiene nada que ver con ellos. Pasados los 90, el error es pequeño pero tiene otra raíz: hay poca exposición (a los 99 años, $1\,248$ años-persona, contra $110\,331$ a los 60), cada tasa pesa menos y el ruido crece.

> **Laboratorio interactivo: Arrastra los parámetros de Gompertz y Makeham sobre los log q de la tabla del país y busca el mejor ajuste**
>
> Con los deslizadores de $\log_{10}B$, de $c$ y de $A$ (que se apaga con Gompertz) y con la ventana de edades, el laboratorio dibuja los $\log q_x$ de la tabla del país en 2020 (mujeres u hombres), tu curva, el mejor ajuste para la ventana y el error de la ley edad por edad, y calcula el error cuadrático medio (RMSE) de $\ln q$. El estado inicial es la SULT (A = 0,00022, B = 2,7·10⁻⁶, c = 1,124). El botón «Mejor ajuste» minimiza por Nelder-Mead y coloca los deslizadores; con «Predice» apuestas dónde caerá el mayor error. ¿Cuánto vale el error cuadrático medio con los parámetros de la SULT? ¿Cuánto se reduce con Gompertz solo? ¿Qué pasa con el mejor ajuste si la ventana empieza a los 20 años o termina a los 100?
>
> Se mide el error en log q_x, edad por edad, con q_x = 1 − S(x+1)/S(x) exacta para la ley. Es el mismo criterio con que el capítulo da sus parámetros (mínimos cuadrados, edades 30 a 90). Los valores iniciales son los de la SULT, la tabla de las personas aseguradas: no son los del país.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-lab-1

*Diagrama: **La SULT es una ley de Makeham: la prueba de las diferencias.** A la izquierda, el valor absoluto de la segunda diferencia de $\ln l_x$ en la SULT, en escala logarítmica: una recta, porque crece como $c^x$. A la derecha, la razón $\Delta^3\ln l_x/\Delta^2\ln l_x$, que vale $c-1=0{,}124$ en las 98 edades de la tabla (de $0{,}124000000$ a $0{,}124000000$ en nueve decimales).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-5))

### La SULT es exactamente una ley de Makeham

La SULT del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) se definió con $\mu_x=A+Bc^x$, de modo que es de Makeham por construcción. Falta mostrar algo más fuerte y útil: que **mirando solo la columna $l_x$** se puede reconocer que es de Makeham y recuperar $c$. Se usan las diferencias $\Delta y_x=y_{x+1}-y_x$.

**Proposición 6.4** (prueba de las diferencias de Makeham). Sea $y_x=\ln l_x$ y $c>1$. Si $\mu_x=A+Bc^x$ para $x\ge20$, entonces $\Delta^3y_x=(c-1)\,\Delta^2y_x$ para todo $x\ge20$. Recíprocamente, si $l_x>0$ cumple $\Delta^3y_x=(c-1)\Delta^2y_x$ para todo $x$, entonces $l_x=e^{\alpha+\beta x+\gamma c^x}$ para constantes $\alpha,\beta,\gamma$: es de Makeham con $A=-\beta$ y $B=-\gamma\ln c$ (positivos si $\beta,\gamma<0$).

**Demostración · [Proposición 6.4](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-sult).** Directa. Por [(6.1)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-makeham), $y_x=\ln l_{20}-A(x-20)-\kappa\,(c^{x-20}-1)$ con $\kappa=Bc^{20}/\ln c$. La diferencia de una función lineal es constante y su segunda diferencia es cero. Para $c^x$, $\Delta c^x=(c-1)c^x$, de donde $\Delta^2c^x=(c-1)^2c^x$ y $\Delta^3c^x=(c-1)^3c^x$. Entonces $\Delta^2y_x=-\kappa c^{-20}(c-1)^2c^x$ y $\Delta^3y_x=-\kappa c^{-20}(c-1)^3c^x=(c-1)\Delta^2y_x$.

Recíproca. Sea $z_x=\Delta^2y_x$. La hipótesis dice $z_{x+1}-z_x=(c-1)z_x$, es decir $z_{x+1}=c\,z_x$, y entonces $z_x=z_{20}\,c^{x-20}$. Se busca $y_x=\alpha+\beta x+\gamma c^x$: su segunda diferencia es $\gamma(c-1)^2c^x$. Eligiendo $\gamma=z_{20}c^{-20}/(c-1)^2$, la función $y_x-\gamma c^x$ tiene segunda diferencia cero en todas las edades, por lo que es lineal: $\alpha+\beta x$. Comparando con $\ln l_x=\ln l_{20}-Ax-\tfrac{B}{\ln c}c^x+\text{cte}$ se identifica $\beta=-A$ y $\gamma=-B/\ln c$. $\blacksquare$

∎

Con las cifras: en la SULT, $\Delta^2\ln l_{40}=-3{,}811\cdot10^{-5}$ y $\Delta^3\ln l_{40}=-4{,}726\cdot10^{-6}$, razón $0{,}124000$; en las 98 edades de 20 a 117 años la razón da $0{,}124000000$, y un ajuste de $A$, $B$ y $c$ por mínimos cuadrados sobre $\ln l_x$ devuelve $0{,}00022000$, $2{,}7\cdot10^{-6}$ y $1{,}12400000$ con error de $4\cdot10^{-15}$ (`recupera_sult` en el script del capítulo). La mortalidad de los asegurados es más baja que la del país: a los 35 años, $q=0{,}000391$ en la SULT frente a $0{,}000655$ en las mujeres del país, y la constante $A$ es casi la misma ($0{,}000220$ y $0{,}000221$); la diferencia está en $B$ y $c$. La SULT no es la mortalidad de un país: es la de una población seleccionada, y por eso en las comparaciones de este curso se declara cuál se usa.

> **Laboratorio interactivo: Cuatro leyes lado a lado: mueve la edad y compara μₓ y la supervivencia de De Moivre, Gompertz, Makeham y Weibull**
>
> Con el deslizador de la edad $x$ (30 a 90), el laboratorio dibuja la fuerza de mortalidad $\mu$ de las cuatro leyes ajustadas, en escala logarítmica o lineal, junto con los puntos de la tabla del país en 2020 (mujeres u hombres), y la probabilidad de vivir $t$ años más desde esa edad bajo cada ley y en la tabla. La lectura da, para la edad elegida, $\mu_x$, ${}_{10}p_x$ y $\mathring e_x$ de cada ley y de la tabla. Antes de mover nada, apuesta qué ley se equivoca más en ${}_{20}p_{65}$ y pulsa «Comprobar». ¿A qué edad es mayor la distancia de Weibull respecto de la tabla? ¿Cuánto vale el $\mathring e_x$ de De Moivre a los 65?
>
> Los parámetros salen del ajuste del capítulo: Gompertz, Makeham y Weibull por mínimos cuadrados sobre log q, edades 30 a 90; De Moivre sobre S(x)/S(30), edades 30 a 100. Se calculan al abrir el laboratorio. La «tabla» es la fuerza central mₓ observada.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-lab-2

### Práctica (en la terminal): Ajusta la ley de Makeham a la tabla del país con `scipy.optimize.curve_fit` y mira dónde falla

Vas a calcular la tabla de mortalidad de las mujeres del país en 2020 con `act.poblacion()`, ajustar $\ln q_x$ con la ley de Makeham entre los 30 y los 90 años (con `curve_fit`, sin y con pesos por defunciones), ver el error por tramos de edad y comprobar que el mismo ajuste sobre la SULT devuelve sus parámetros exactos. No hace falta registrarse en la **HMD** (*Human Mortality Database*, base de datos de mortalidad humana): con la HMD, la misma idea se aplica a las tasas $m_x$ del país que se elija, y el [*World Population Prospects*](https://population.un.org/wpp/) de las Naciones Unidas tiene tablas de mortalidad por país. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado.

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

1. Guarda este programa como `leyes_de_mortalidad.py`.

```
# Cap. 6: ajustar la ley de Makeham a la tabla de mortalidad del país y ver en qué edades falla
# Uso: python leyes_de_mortalidad.py   (escribe leyes_de_mortalidad.png)
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import act

# 1. La tabla de las mujeres en 2020: tasas centrales m = defunciones / exposición y q = m / (1 + m/2)
d = act.poblacion().query("anio == 2020 and sexo == 'mujeres'").sort_values("edad")
m = (d.defunciones / d.exposicion).to_numpy()
q = m / (1 + m / 2)
edad = np.arange(101)

# 2. La ley de Makeham: mu(x) = A + B c^x. Su q_x exacta sale de la supervivencia exp(-A x - B (c^x - 1) / ln c)
def log_q(x, lnA, lnB, c):
    A, B = np.exp(lnA), np.exp(lnB)
    S = lambda t: np.exp(-A * t - B * (c ** t - 1) / np.log(c))
    return np.log(1 - S(x + 1) / S(x))

x = np.arange(30, 91)                       # las edades adultas
p0 = [np.log(1e-4), np.log(2e-5), 1.1]      # valores iniciales
par, _ = curve_fit(log_q, x, np.log(q[x]), p0=p0)
A, B, c = np.exp(par[0]), np.exp(par[1]), par[2]
err = log_q(edad[1:100], *par) - np.log(q[1:100])
print(f"Makeham, edades 30 a 90: A = {A:.6f}, B = {B:.3e}, c = {c:.5f}")
print(f"el término de la edad se duplica cada {np.log(2) / np.log(c):.2f} años; error medio (RMSE) de log q: {np.sqrt(np.mean(err[29:90] ** 2)):.4f}")
for a0, a1 in ((1, 15), (15, 30), (30, 91), (91, 100)):
    print(f"  edades {a0:2d} a {a1 - 1:2d}: residuo medio {err[a0 - 1:a1 - 1].mean():+.3f}, el mayor {np.abs(err[a0 - 1:a1 - 1]).max():.3f}")

# 3. El mismo ajuste ponderado: la varianza de log m es 1/defunciones, así que se pesa con sigma = 1/raíz(D)
parw, _ = curve_fit(log_q, x, np.log(q[x]), p0=p0, sigma=1 / np.sqrt(d.defunciones.to_numpy()[x]), absolute_sigma=False)
print(f"ponderado por defunciones: A = {np.exp(parw[0]):.6f}, B = {np.exp(parw[1]):.3e}, c = {parw[2]:.5f}")

# 4. La SULT es exactamente Makeham: el mismo ajuste sobre su columna q_x recupera A, B y c
s = act.sult()
s = s[s.x <= 100]
par_s, _ = curve_fit(log_q, s.x.to_numpy(), np.log(s.qx.to_numpy()), p0=p0)
print(f"SULT: A = {np.exp(par_s[0]):.6f}, B = {np.exp(par_s[1]):.3e}, c = {par_s[2]:.5f} (los verdaderos: 0.000220, 2.700e-06, 1.12400)")
print(f"a los 35: q de la SULT {act.sult().qx.to_numpy()[15]:.6f}; q del país (mujeres) {q[35]:.6f}")

# 5. La figura: los puntos, la ley y el error edad por edad
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
a1.semilogy(edad[1:100], q[1:100], "k.", label="tabla del país 2020, mujeres")
a1.semilogy(edad[5:100], np.exp(log_q(edad[5:100], *par)), color="tab:blue", label="Makeham (30 a 90)")
a1.axvspan(30, 90, color="tab:green", alpha=0.1)
a1.set_xlabel("edad"); a1.set_ylabel("q"); a1.legend()
a2.bar(edad[1:100], err, color="tab:blue")
a2.axhline(0, color="gray"); a2.axvspan(30, 90, color="tab:green", alpha=0.1)
a2.set_ylim(-0.8, 0.8); a2.set_xlabel("edad"); a2.set_title("log q de la ley menos log q de la tabla")
plt.tight_layout()
plt.savefig("leyes_de_mortalidad.png")
plt.show()
```

2. Córrelo:

```
python leyes_de_mortalidad.py
```

**Qué observar:** que la Makeham de las mujeres sale con $A=0{,}000221$, $B=7{,}87\cdot10^{-6}$ y $c=1{,}11317$ (el término de la edad se duplica cada $6{,}47$ años) y un error cuadrático medio de $0{,}0569$ en $\ln q$ dentro de la ventana; que el error fuera de ella es grande (el mayor, $1{,}84$, en la infancia) y en los 15 a 29 años es negativo en promedio ($-0{,}128$): la ley queda por debajo de la joroba de los jóvenes; que el ajuste ponderado por defunciones casi no cambia los parámetros ($A=0{,}000227$, $c=1{,}11322$), porque con los datos del país hay defunciones en toda la ventana; y que el mismo programa sobre la SULT devuelve $A=0{,}000220$, $B=2{,}700\cdot10^{-6}$ y $c=1{,}12400$ sin error, la prueba de que es de Makeham, con una mortalidad a los 35 años ($0{,}000391$) casi la mitad de la del país ($0{,}000655$).

## El modelo general de población

Hasta aquí se habló de una persona. Para una población hay que contar a todas las personas de cada edad a la vez, y la tabla de mortalidad es solo una pieza. Sea $B(t)$ la intensidad de **nacimientos** (*births*) en el instante $t$ (nacimientos por año), $l(a)=s(a)$ la probabilidad de llegar viva a la edad $a$, $m(a)$ la **fecundidad** por edad (hijas por mujer y por año, con $m(a)=0$ fuera de los 15 a 49 años; el modelo sigue a las mujeres) y $P(a,t)$ la **densidad por edad** (*age density*), de modo que $\int_{a_1}^{a_2}P(a,t)\,da$ son las personas con edad entre $a_1$ y $a_2$ en el tiempo $t$. Sin migración:

$$
P(a,t)=B(t-a)\,l(a),\qquad B(t)=\int_0^\infty P(a,t)\,m(a)\,da=\int_0^\infty B(t-a)\,l(a)\,m(a)\,da.\tag{6.3}
$$

La primera igualdad dice que los que tienen edad $a$ hoy nacieron hace $a$ años y sobrevivieron; la segunda, que los nacimientos de hoy son los hijos de las mujeres de cada edad. La segunda es la **ecuación de renovación** (*renewal equation*) de la población, con $\varphi(a)=l(a)m(a)$ como su núcleo.

La misma idea en forma diferencial. Como una persona de edad $a$ en el tiempo $t$ tendrá edad $a+h$ en $t+h$ y sobrevivirá con probabilidad $1-\mu(a)h+o(h)$, $P(a+h,t+h)=P(a,t)\,(1-\mu(a)h)+o(h)$. Restando $P(a,t)$ y dividiendo entre $h$,

$$
\frac{\partial P}{\partial t}+\frac{\partial P}{\partial a}=-\mu(a)\,P(a,t).\tag{6.4}
$$

Es la ecuación de McKendrick y von Foerster (*McKendrick-von Foerster equation*): la población envejece, avanzando por la diagonal del diagrama de Lexis ([cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)), y pierde a $\mu(a)$ por año. Si hay migración se agrega un término fuente $+G(a,t)$. La resolución por características (la solución es $B(t-a)l(a)$ para $a<t$) se puede ver en [Ecuaciones diferenciales ordinarias](https://aaramirez.github.io/mate-ecuaciones-diferenciales/temario.html); aquí basta comprobar que [(6.3)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-renov) la satisface, porque $l'(a)=-\mu(a)l(a)$.

*Diagrama: **El modelo general.** A la izquierda, el diagrama de Lexis: una cohorte nace en el tiempo $t-a$ con $B(t-a)$ personas y avanza por la diagonal; en el tiempo $t$ quedan $B(t-a)l(a)$ con edad $a$. A la derecha, el ciclo: los nacimientos, filtrados por la supervivencia $l(a)$, forman la población por edad; la población, con la fecundidad $m(a)$, produce los nacimientos siguientes; la migración neta entra por fuera.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-6))

Las tasas que se usan en demografía salen de aquí. Con $N(t)=\int P(a,t)\,da$ la población total y $D(t)=\int\mu(a)P(a,t)\,da$ las defunciones del año, la **tasa bruta de natalidad** (*crude birth rate*) es $b=B/N$, la de **mortalidad** (*crude death rate*) $d=D/N$ y la tasa de crecimiento $r=N'/N$:

**Proposición 6.5** (ecuación compensadora). Sin migración, $N'(t)=B(t)-D(t)$ y $r(t)=b(t)-d(t)$.

**Demostración · [Proposición 6.5](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-balance).** Integrando [(6.4)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-mckendrick) en $a$ de $0$ a $\infty$: $\int\partial_tP\,da=N'(t)$, $\int\partial_aP\,da=P(\infty,t)-P(0,t)=-B(t)$ (porque $P(0,t)=B(t)$ y nadie llega vivo al infinito) y $-\int\mu P\,da=-D(t)$. Entonces $N'+(-B)=-D$, o sea $N'=B-D$. Dividiendo entre $N$ sale $r=b-d$. $\blacksquare$

∎

La versión discreta, por edades y años, es la **matriz de Leslie** (*Leslie matrix*) del [cap. 3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html), donde también se enuncia el teorema de Perron-Frobenius que dice hacia dónde converge la proyección. Con $l$ y $m$ constantes en el tiempo, el modelo tiene solo dos comportamientos de largo plazo: la población crece (o decrece) a una tasa fija, o se queda quieta. Son los dos casos que siguen.

## La población estacionaria: tasa central de mortalidad, tiempo vivido y edad media al morir

Una población es **estacionaria** (*stationary population*) cuando la mortalidad $l(a)$ no cambia, los nacimientos son constantes ($B(t)=B$) y no hay migración. Por [(6.3)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-renov), $P(a)=B\,l(a)$: **la pirámide de población tiene exactamente la forma de la columna $l_x$ de la tabla**. Por eso se dice que la tabla de mortalidad *es* una población estacionaria: los $l_0$ nacimientos de una cohorte y los $l_0$ nacimientos que ocurren cada año en la estacionaria producen la misma estructura.

**Teorema 6.6** (tasas de la población estacionaria). En una población estacionaria con nacimientos $B$ y esperanza de vida al nacer $\mathring e_0$ se cumple: (i) la población total es $N=B\,\mathring e_0$; (ii) las defunciones anuales son $D=B$; (iii) la tasa de natalidad es igual a la de mortalidad y vale $1/\mathring e_0$; (iv) la edad media al morir es $\mathring e_0$; y (v) la edad media de la población es $\mathring e_0/2+\sigma^2/(2\mathring e_0)$, con $\sigma^2$ la varianza de la edad al morir.

**Demostración · [Teorema 6.6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-estac).** (i) $N=\int_0^\infty Bl(a)\,da=B\int_0^\infty s(a)\,da=B\,\mathring e_0$, la fórmula $\mathring e_0=\int s$ del [cap. 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html).

(ii) Las muertes a edad $a$ son $\mu(a)Bl(a)\,da$ y, como $\mu l=-l'$, $D=B\int_0^\infty(-l')\,da=B\,(l(0)-l(\infty))=B$.

(iii) $b=B/N=1/\mathring e_0$ y $d=D/N=B/(B\mathring e_0)=1/\mathring e_0$. Coinciden porque $N'=B-D=0$.

(iv) La densidad de la edad al morir es $f(a)=l(a)\mu(a)=-l'(a)$, y la edad media es $\int_0^\infty a\,(-l')\,da=[-al]_0^\infty+\int_0^\infty l\,da=\mathring e_0$, por partes y porque $al(a)\to0$ cuando $a\to\infty$.

(v) La edad media de la población es $\int_0^\infty a\,Bl(a)\,da\big/N$. Por partes, $\int_0^\infty al(a)\,da=\tfrac12\int_0^\infty a^2(-l')\,da=\tfrac12E[X^2]$, con $X$ la edad al morir. Luego la media es $E[X^2]/(2\mathring e_0)=(\sigma^2+\mathring e_0^2)/(2\mathring e_0)$. $\blacksquare$

∎

La parte (iii) da la tasa de referencia: con la tabla del país, las mujeres tienen $\mathring e_0=81{,}63$ y los hombres $76{,}21$; con $B=1\,000$ nacimientos al año la estacionaria de mujeres tiene $81\,633$ habitantes y una tasa de $12{,}25$ por mil. Para los dos sexos juntos ($51{,}22\,\%$ de niños) $\mathring e_0=78{,}85$ y la tasa es $12{,}68$ por mil. La varianza de la edad al morir de las mujeres es $264{,}3$ y la fórmula (v) da una edad media de $42{,}44$, igual a la calculada de la columna $L_x$.

### Tasa central de mortalidad, tiempo vivido y edad media

La tabla tiene tres columnas que son «cuántas personas hay» en la estacionaria. Con $l_x$ en lugar de $l(x)$:

- $L_x=\int_0^1l_{x+t}\,dt$ (aproximado en la tabla por $l_x-d_x/2$) es el **tiempo vivido** entre las edades $x$ y $x+1$ (*person-years lived*), es decir, las personas de edad $x$ en la estacionaria por cada $l_0$ nacimientos.
- $T_x=\sum_{k\ge x}L_k=\int_x^\infty l$ es el tiempo que les queda por vivir a los sobrevivientes de $x$, y $\mathring e_x=T_x/l_x$.
- La **tasa central de mortalidad** (*central death rate*) del intervalo $[x,x+n)$ es $_nm_x=\dfrac{l_x-l_{x+n}}{T_x-T_{x+n}}$, y para un año $m_x=d_x/L_x$.

La razón es que en la estacionaria, en un año, mueren $B(l_x-l_{x+n})/l_0$ personas con edad en $[x,x+n)$ y hay $B(T_x-T_{x+n})/l_0$ personas de esas edades: la tasa central de la tabla es la **tasa de mortalidad de la población estacionaria en ese tramo de edades**. Con las mujeres del país, $d_{80}/L_{80}=0{,}043924$, idéntica a la $m_{80}$ observada (D/E), y lo mismo en todas las edades: la tabla se construyó con $q_x=m_x/(1+m_x/2)$ ([cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)), el mismo supuesto con que $L_x=l_x(1-q_x/2)$.

*Diagrama: **La pirámide estacionaria tiene la forma de $l_x$.** A la izquierda, $l_x/l_0$ de las mujeres del país en 2020: el área total es $\mathring e_0=81{,}63$ y el área sombreada a la derecha de los 65 años es $T_{65}/l_0$, que dividida entre $l_{65}/l_0$ da $\mathring e_{65}=20{,}64$. A la derecha, la pirámide estacionaria con los 260 880 nacimientos de 2020 y la mortalidad de cada sexo, y el contorno de la población real de 2020.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-7))

> **Laboratorio interactivo: Población estacionaria: mira por qué su pirámide tiene la forma de la columna lₓ**
>
> Con el deslizador de nacimientos $B$ (de 50 000 a 500 000), el de un factor sobre toda la mortalidad (de 0,5 a 2) y el de la edad $x$, el laboratorio dibuja la pirámide estacionaria por edad simple (hombres y mujeres, con la mortalidad del país 2020 o la de un solo sexo), la curva $l_x/l_0$ con el área $T_x$ sombreada y la lectura de $N$, las defunciones, la tasa $1/\mathring e_0$, la edad media y, para la edad elegida, $l_x$, $q_x$, $d_x$, $L_x$, $T_x$, $\mathring e_x$ y $m_x=d_x/L_x$. Con «Mostrar la población real» se superpone el contorno de 2020. ¿Qué cambia en la forma de la pirámide cuando duplicas $B$? ¿Y cuando multiplicas la mortalidad por 2? ¿Cuánto vale $N\cdot(\text{tasa})$ siempre?
>
> En una población estacionaria nacen B personas cada año, ninguna entra ni sale por migración y la mortalidad no cambia: la población de edad a vale B·l(a) (por edad simple, B·Lₐ/l₀). Nacen 51,22 % de niños y 48,78 % de niñas, como en el país del curso. La escala horizontal de la pirámide es fija: mueve B y la forma no cambia, solo el ancho.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-lab-3

### El país no es una población estacionaria

El país en 2020 tiene $13{,}04$ nacimientos por mil y $6{,}38$ defunciones por mil, mientras que la estacionaria con la misma mortalidad tendría una sola tasa, $12{,}68$ por mil. Con los mismos $260\,880$ nacimientos tendría $20\,571\,676$ habitantes (casi los $20\,000\,000$ reales) pero $260\,880$ defunciones al año, el doble de las $127\,237$ observadas. La diferencia es la edad: la estacionaria tendría $22{,}8\,\%$ de las mujeres con 65 años o más y el país real, $13{,}1\,\%$. Comparar tasas brutas esconde la estructura por edad, el mismo problema de la tasa estandarizada del [cap. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html).

*Diagrama: **Real contra estacionaria.** A la izquierda, las tasas por mil: natalidad real $13{,}04$, mortalidad real $6{,}38$ y, en la estacionaria con la mortalidad del país, natalidad igual a mortalidad igual a $1/\mathring e_0=12{,}68$. A la derecha, la estructura de las mujeres por grandes grupos de edad: la real tiene menos de 65 y más ($13{,}1\,\%$) que la estacionaria ($22{,}8\,\%$), y por eso su mortalidad bruta es la mitad.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-8))

## La población estable y la tasa intrínseca de Lotka

La estacionaria exige que los nacimientos no cambien. Pero si la fecundidad y la mortalidad se mantienen fijas durante décadas, lo que se estabiliza no es el número de nacimientos sino su **crecimiento proporcional**. Una población es **estable** (*stable population*) cuando $l(a)$ y $m(a)$ son fijas y los nacimientos crecen a una tasa constante $r$: $B(t)=B_0e^{rt}$. La pregunta es qué valor puede tener $r$. Se sustituye en [(6.3)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-renov):

$$
B_0e^{rt}=\int_0^\infty B_0e^{r(t-a)}l(a)m(a)\,da\quad\Longrightarrow\quad \int_0^\infty e^{-ra}\,l(a)\,m(a)\,da=1.\tag{6.5}
$$

Es la **ecuación de Lotka** (*Euler-Lotka equation*) y su raíz $r$ es la **tasa intrínseca de crecimiento natural** (*intrinsic rate of natural increase*). La función de la izquierda, $\Phi(r)=\int e^{-ra}\varphi(a)\,da$, con $\varphi(a)=l(a)m(a)$ la **maternidad neta** (*net maternity function*), tiene en $r=0$ el valor $\Phi(0)=R_0=\int\varphi$, la **tasa neta de reproducción** (TNR, *net reproduction rate*): las hijas que tendría una mujer a lo largo de su vida.

**Teorema 6.7** (una sola raíz real). Sea $\varphi\ge0$ continua, no idénticamente nula y con soporte en un intervalo acotado $[\alpha,\beta]$ con $\alpha>0$. Entonces $\Phi(r)=\int e^{-ra}\varphi(a)\,da=1$ tiene **una y solo una raíz real** $r^*$, y $r^*>0$, $=0$ o $<0$ según $R_0=\Phi(0)$ sea mayor, igual o menor que 1.

**Demostración · [Teorema 6.7](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-raiz).** *Continuidad y derivada.* $\Phi$ es continua y derivable (el soporte es acotado), con $\Phi'(r)=-\int a\,e^{-ra}\varphi(a)\,da<0$, porque $a\ge\alpha>0$ y $\varphi\ge0$ no es nula: $\Phi$ es **estrictamente decreciente**.

*Límites.* Cuando $r\to+\infty$, $e^{-ra}\le e^{-r\alpha}$ en el soporte, así que $\Phi(r)\le e^{-r\alpha}\int\varphi\to0$. Cuando $r\to-\infty$, hay un intervalo $[a_1,a_2]\subset[\alpha,\beta]$ y $\delta>0$ con $\varphi\ge\delta$ en él, de modo que $\Phi(r)\ge\delta(a_2-a_1)\,e^{-ra_1}\to\infty$.

*Conclusión.* Por el teorema del valor intermedio, $\Phi$ cruza el nivel 1; por ser estrictamente decreciente, lo cruza una sola vez. Como $\Phi(0)=R_0$ y $\Phi$ decrece, $r^*>0$ si y solo si $\Phi(0)>1$, y $r^*<0$ si y solo si $R_0<1$. $\blacksquare$

∎

El teorema dice solo que hay una tasa real; los resultados siguientes (que la población converge a ella, y el papel de las raíces complejas) son el teorema de Lotka, cuya forma discreta es Perron-Frobenius para la matriz de Leslie del [cap. 3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html). Las demás raíces de $\Phi(z)=1$ en los complejos tienen parte real menor que $r^*$: producen oscilaciones amortiguadas, que son los ecos de los baby booms.

**Proposición 6.8** (la estructura estable). En la población estable de tasa $r$, la proporción de personas de edad $a$ es $c(a)=b\,e^{-ra}l(a)$, con tasa de natalidad $b=1\Big/\!\int_0^\infty e^{-ra}l(a)\,da$ y tasa de mortalidad $d=b-r$.

**Demostración · [Proposición 6.8](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-estable).** Por [(6.3)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-renov), $P(a,t)=B_0e^{r(t-a)}l(a)$, así que $N(t)=B_0e^{rt}\int e^{-ra}l(a)\,da$ y $c(a)=P/N=e^{-ra}l(a)\big/\int e^{-ra}l$. La natalidad es $b=B/N=1\big/\!\int e^{-ra}l$. Por la ecuación compensadora, $r=b-d$. $\blacksquare$

∎

Con $r<0$ el factor $e^{-ra}$ **crece** con la edad y favorece a los viejos: cada cohorte es menor que la anterior. Con $r>0$ favorece a los jóvenes. Con $r=0$ es la estacionaria.

*Diagrama: **Cómo se halla la tasa intrínseca.** Con la tabla de las mujeres y la fecundidad por edad de 2020 se forma la maternidad neta $\varphi(a)$ (con $R_0=0{,}8700$); se resuelve $\Phi(r)=1$ por bisección y sale $r=-4{,}59$ por mil; con ella se calculan la estructura estable, la natalidad y la mortalidad. A la derecha, $\varphi(a)$ por edad y la curva decreciente $\Phi(r)$, que cruza 1 una sola vez.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-9))

### Con los datos del país

Con la tabla de las mujeres de 2020 ($\mathring e_0=81{,}63$) y las tasas de fecundidad de 2020 por grupo de edad (la **TGF**, tasa global de fecundidad o *total fertility rate*, vale $1{,}8227$; $48{,}78\,\%$ de los nacimientos son niñas) la maternidad neta da $R_0=0{,}8700$ (la TNR del [cap. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html)) y la raíz de [(6.5)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-lotka) es

$$
r=-0{,}004590=-4{,}59\text{ por mil al año},\tag{6.6}
$$

resuelta por bisección con $\Phi(r)=\sum_{a=15}^{49}e^{-r(a+1/2)}\varphi(a)$ por edades simples (la fecundidad es constante dentro de cada grupo de cinco años). Si todo siguiera igual, las mujeres del país disminuirían $0{,}458\,\%$ al año. La tabla siguiente da $\Phi(r)$ y la TGF que haría falta (con la mortalidad de 2020) para sostener cada tasa:

| $r$ | $\Phi(r)$ | TGF necesaria |
|---|---|---|
| $-1{,}0\,\%$ | $1{,}1796$ | $1{,}545$ |
| $-0{,}5\,\%$ | $1{,}0126$ | $1{,}800$ |
| $0$ (reemplazo) | $0{,}8700$ | $2{,}095$ |
| $+0{,}5\,\%$ | $0{,}7483$ | $2{,}436$ |
| $+1{,}0\,\%$ | $0{,}6442$ | $2{,}829$ |
| $+2{,}0\,\%$ | $0{,}4790$ | $3{,}806$ |

La TGF de reemplazo con esta mortalidad es $1{,}8227/0{,}8700=2{,}095$, y que ronde $2{,}1$ no es casualidad: nacen $48{,}78\,\%$ de niñas (hacen falta $1/0{,}4878=2{,}05$ hijos para una hija) y casi todas llegan a la edad fértil.

**Una aproximación.** Con $\mu=30{,}244$ y $\sigma^2=40{,}12$ la edad media y la varianza de la maternidad neta, $\ln R_0=r\mu-\tfrac12r^2\sigma^2+\cdots$ da $r\approx\ln R_0/(\mu-r\sigma^2/2)=-0{,}004590$ (en primer orden, $-0{,}004604$), y $T=\ln R_0/r=30{,}34$ años es la duración de la generación.

**La estructura estable.** Con $r=-4{,}59$ por mil, $c(a)\propto e^{-ra}l(a)$ da una población de mujeres con $15{,}34\,\%$ de menores de 15 años, $26{,}57\,\%$ de 65 o más y edad media de $45{,}41$ años (la estacionaria: $18{,}1\,\%$, $22{,}8\,\%$ y $42{,}4$). Natalidad $b=10{,}01$ por mil y mortalidad $d=b-r=14{,}60$ por mil. Las mujeres **reales** de 2020 tienen $19{,}50\,\%$ de menores de 15, $13{,}13\,\%$ de 65 o más y edad media $37{,}71$: no son una población estable, y su crecimiento real, $\ln(20\,116\,187/20\,000\,000)=5{,}79$ por mil entre 2020 y 2021, es **positivo** aunque la tasa intrínseca es negativa. La razón es la estructura: nacieron muchas más personas hace 40 años (362 124 en 1980 y 260 880 en 2020) y esas cohortes numerosas tienen hoy 40 años, todavía en edad de tener hijos y lejos de la edad en que mueren; mientras no envejezcan, la población no decrece. La tasa intrínseca es lo que pasaría **a la larga**, no lo que pasa hoy. La primera raíz compleja de [(6.5)](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#eq:mact06-lotka) da un ciclo de $31{,}5$ años, el tiempo de una generación, con el que se apagan esas oscilaciones.

*Diagrama: **Tres estructuras de las mujeres del país.** En verde, la estable con la $r=-4{,}59$ por mil de 2020; la línea discontinua, la estacionaria; la línea continua negra, la real de 2020. La estable es más vieja que la estacionaria y mucho más que la real. A la derecha, los porcentajes de menores de 15 y de 65 o más, y las tasas de natalidad y mortalidad de la estable.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-diagrama-10))

> **Laboratorio interactivo: Población estable de Lotka: cambia la tasa intrínseca y mira la pirámide estable rejuvenecer o envejecer**
>
> Con el deslizador de la tasa intrínseca $r$ (de −2 % a +3 % al año), el laboratorio dibuja la estructura estable de las mujeres ($e^{-ra}l(a)$ con la mortalidad de 2020), con el contorno de las mujeres reales de 2020 y el de la estacionaria, y la curva $\Phi(r)$ con la raíz de la fecundidad de 2020 marcada. La lectura da la TGF que haría falta para sostener esa $r$, la natalidad y mortalidad estables, la proporción de menores de 15 y de 65 o más y la edad media. Los botones fijan $r=-4{,}59$ por mil (la de 2020), $r=0$ (la estacionaria) y $\pm1\,\%$. ¿Qué TGF hace falta para crecer $1\,\%$ al año? ¿A partir de qué $r$ hay más menores de 15 años que mayores de 65? ¿Por qué la población real no coincide con ninguna estructura estable?
>
> Mujeres, con la mortalidad de 2020 y la fecundidad de 2020 por grupo de edad (hijas = 48,78 % de los nacimientos). Para cada r, la estructura estable es c(a) ∝ e^(−r·a)·l(a). La fecundidad que la sostiene es la real escalada por 1/Φ(r): su TGF aparece en la lectura. Φ(r) = Σ e^(−r(a+½))·φ(a), con φ(a) la función de maternidad neta.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#06-lab-4

> **En la práctica.** **Dónde vive esto.** Las leyes se ajustan hoy con bibliotecas: en R, `MortalityLaws` (de CRAN, *Comprehensive R Archive Network*, el repositorio de paquetes de R) ajusta Gompertz, Makeham y Heligman-Pollard con la distancia que se elija; en Python, `scipy.optimize.curve_fit`, la de la práctica. Las tablas de partida vienen de la *Human Mortality Database* (HMD), de las Naciones Unidas y de las tablas de la SOA (*Society of Actuaries*, sociedad de actuarios de Estados Unidos). La población estable aparece en las proyecciones de los institutos de estadística y en la valuación de pensiones, donde el cociente entre activos y jubilados depende de $r$.

## Ejercicios

**Ejercicio 6.1** ★☆☆. Con la SULT ($A=0{,}00022$, $B=2{,}7\cdot10^{-6}$, $c=1{,}124$), calcula $\mu_{65}$ y el tiempo en que se duplica el término de la edad. Compara con los de las mujeres del país ($c=1{,}11317$).

**Pista.** $\mu_{65}=A+Bc^{65}$ y el tiempo de duplicación es $\ln2/\ln c$.

**Solución.** $c^{65}=1{,}124^{65}=1\,994{,}4$, así que $\mu_{65}=0{,}00022+2{,}7\cdot10^{-6}\cdot1\,994{,}4=0{,}005605$. El término de la edad se duplica cada $\ln2/\ln1{,}124=5{,}93$ años. Con $c=1{,}11317$ se duplica cada $6{,}47$ años: la mortalidad del país sube más despacio por año, pero parte más alta.

**Ejercicio 6.2** ★★☆. Para Weibull con $\mu_x=(k/\sigma)(x/\sigma)^{k-1}$ demuestra que $s(x)=\exp(-(x/\sigma)^k)$ y que $\mu_x$ es creciente si y solo si $k>1$. ¿Qué ley es con $k=1$?

**Pista.** Integra $\mu$ y deriva $\mu$ respecto de $x$.

**Solución.** $\int_0^x(k/\sigma)(u/\sigma)^{k-1}du=(x/\sigma)^k$, de donde $s(x)=\exp(-(x/\sigma)^k)$. Además $\mu'_x=\dfrac{k(k-1)}{\sigma^2}\bigl(\dfrac x\sigma\bigr)^{k-2}$, positiva si y solo si $k>1$. Con $k=1$, $\mu_x=1/\sigma$ es constante: la vida es exponencial, sin envejecimiento. Con $k=2$ es una recta ($\mu_x=2x/\sigma^2$, distribución de Rayleigh).

**Ejercicio 6.3** ★★☆. Demuestra que, si $\mu_x=Bc^x$ (Gompertz), $s(x)$ tiene su máximo de muertes en $M=\ln(\ln c/B)/\ln c$. Con $B=1{,}575\cdot10^{-5}$ y $c=1{,}10298$ calcula $M$.

**Pista.** La densidad es $f=s\mu$ y $f'=s(\mu'-\mu^2)$.

**Solución.** $f'=0$ exige $\mu'=\mu^2$, es decir $Bc^x\ln c=B^2c^{2x}$, de donde $Bc^M=\ln c$ y $M=\ln(\ln c/B)/\ln c$. Con los valores: $\ln c=0{,}09802$; $\ln c/B=6\,223$; $\ln6\,223=8{,}736$; $M=8{,}736/0{,}09802=89{,}1$ años (la moda de la Makeham ajustada es $88{,}75$).

**Ejercicio 6.4** ★★☆. Con los valores de la SULT $l_{40}=99\,338{,}2563$, $l_{41}=99\,285{,}8831$, $l_{42}=99\,229{,}7556$ y $l_{43}=99\,169{,}4114$, calcula la razón $\Delta^3\ln l_{40}/\Delta^2\ln l_{40}$ y de ella la constante $c$.

**Pista.** $\Delta^2y_{40}=y_{42}-2y_{41}+y_{40}$ y $\Delta^3y_{40}=y_{43}-3y_{42}+3y_{41}-y_{40}$ con $y=\ln l$. Conviene usar muchos decimales.

**Solución.** Con $y_x=\ln l_x$ se obtiene $\Delta^2y_{40}=-3{,}811\cdot10^{-5}$ y $\Delta^3y_{40}=-4{,}726\cdot10^{-6}$. La razón es $0{,}1240$ y por la proposición [Proposición 6.4](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-sult), $c=1{,}1240$. Es el valor de la SULT, sacado solo de cuatro valores de la columna $l_x$ y sin saber nada de $\mu$.

**Ejercicio 6.5** ★★☆. Una población estacionaria tiene $B=1\,000$ nacimientos al año y $\mathring e_0=85$. Calcula $N$, las defunciones anuales y las tasas de natalidad y de mortalidad. Si $\mathring e_0$ sube a 90 con los mismos nacimientos, ¿qué le pasa a $N$ y a las tasas?

**Pista.** Usa el teorema [Teorema 6.6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html#mact06-estac): $N=B\mathring e_0$, $D=B$ y $b=d=1/\mathring e_0$.

**Solución.** $N=85\,000$, $D=1\,000$ y $b=d=1/85=11{,}76$ por mil. Con $\mathring e_0=90$: $N=90\,000$ (sube un 5,9 %), $D$ sigue en $1\,000$ y las tasas bajan a $11{,}11$ por mil. Más años de vida significan una población más grande y vieja, y tasas brutas más bajas, con los mismos nacimientos.

**Ejercicio 6.6** ★★★. Con $R_0=0{,}8700$, $\mu=30{,}244$ y $\sigma^2=40{,}12$, calcula $r$ con $\ln R_0/\mu$ y después mejora con la varianza iterando $r=\ln R_0/(\mu-r\sigma^2/2)$ dos veces. Compara con $r=-0{,}004590$.

**Pista.** $\ln0{,}87=-0{,}13926$. Arranca con la primera aproximación.

**Solución.** $r_0=-0{,}13926/30{,}244=-0{,}004604$. Segunda: $\mu-r_0\sigma^2/2=30{,}244+0{,}0924=30{,}336$ y $r_1=-0{,}13926/30{,}336=-0{,}004591$. Tercera: $30{,}244+0{,}0921=30{,}336$ y $r_2=-0{,}004591$. Coincide con la raíz $-0{,}004590$; en la práctica, la aproximación de primer orden ya acierta a tres cifras.

## Con la IA

### Prompt para la IA: Ajusta una ley de mortalidad a mi tabla

```
Te paso una tabla de mortalidad (edad, $q_x$ y, si la tengo, la exposición). Ajusta Gompertz, Makeham y Weibull por mínimos cuadrados de $\ln q$ en las edades adultas y dime qué ventana conviene, los parámetros, el error de cada ley y en qué edades se equivoca la mejor. Dame el código en Python con `curve_fit`.
```

### Prompt para la IA: Explícame la población estable con un ejemplo

```
Con una vida media de 80 años, una fecundidad de 1,6 hijos por mujer y una edad media de la maternidad de 30, calcula a mano la tasa neta de reproducción, la tasa intrínseca aproximada $r\approx\ln R_0/\mu$ y la estructura estable por grupos de edad. Explica por qué una población puede crecer aunque su $r$ sea negativa y qué cambia si la fecundidad sube a 2,1.
```

## La idea clave

Con $\mu_x=A+Bc^x$ la supervivencia es $\exp(-Ax-B(c^x-1)/\ln c)$ y el término de la edad se duplica cada $\ln2/\ln c$ años. Ajustada a las mujeres del país entre los 30 y los 90 años, Makeham da $A=0{,}000221$, $B=7{,}87\cdot10^{-6}$ y $c=1{,}1132$ con error cuadrático medio $0{,}057$ (Gompertz, $0{,}117$; Weibull, $0{,}343$) y falla fuera de la ventana. La SULT es exactamente de Makeham: $\Delta^3\ln l_x=(c-1)\Delta^2\ln l_x$. Con nacimientos constantes la población es estacionaria: $P(a)=Bl(a)$, $N=B\mathring e_0$ y natalidad y mortalidad iguales a $1/\mathring e_0$; con nacimientos que crecen a la tasa $r$ es estable, y $r$ es la única raíz real de $\int e^{-ra}l(a)m(a)\,da=1$. Con la fecundidad de 2020, $r=-4{,}59$ por mil, y el país todavía crece $5{,}79$ por mil por inercia.

*Una ley de mortalidad comprime una tabla entera en dos o tres parámetros.*

## Pruébate

### Pruébate

- **¿Qué distingue a Makeham de Gompertz?**
  Respuesta: Makeham agrega una constante $A$ a la fuerza de mortalidad, $\mu_x=A+Bc^x$, que representa las causas que no dependen de la edad; Gompertz es el caso $A=0$.
- **¿Cada cuánto se duplica el término de la edad de $\mu_x=A+Bc^x$?**
  Respuesta: Cada $\ln2/\ln c$ años: 6,47 con $c=1{,}1132$ (mujeres del país) y 5,93 con $c=1{,}124$ (SULT).
- **¿Cómo se reconoce que una columna $l_x$ es de Makeham?**
  Respuesta: Porque $\Delta^3\ln l_x/\Delta^2\ln l_x$ es constante, igual a $c-1$ (0,124 en la SULT).
- **¿Cuánto vale la tasa de natalidad de una población estacionaria?**
  Respuesta: $1/\mathring e_0$, igual a la de mortalidad; con $\mathring e_0=78{,}85$ son $12{,}68$ por mil.
- **¿Por qué la ecuación de Lotka tiene una sola raíz real?**
  Respuesta: Porque $\Phi(r)=\int e^{-ra}\varphi(a)\,da$ es estrictamente decreciente, tiende a $\infty$ cuando $r\to-\infty$ y a 0 cuando $r\to\infty$.
- **¿Cómo puede crecer una población si su tasa intrínseca es negativa?**
  Respuesta: Porque su estructura por edad no es la estable: las cohortes numerosas del pasado todavía están en edad de tener hijos, y el crecimiento real ($+5{,}79$ por mil) es de inercia.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la desaceleración de la mortalidad en las edades muy avanzadas (*mortality plateau*) y por qué Gompertz y Makeham la sobrestiman después de los 100 años?
   Pista: busca «mortality deceleration late life Gompertz» y los datos de supercentenarios de la *International Database on Longevity*.
2. ¿Qué son las leyes de Heligman-Pollard y de Siler y qué fenómenos de la «bañera» describen que Makeham no?
   Pista: busca «Heligman Pollard 1980 mortality law» y la función `MortalityLaw` del paquete `MortalityLaws`.
3. ¿Cómo se calcula el *momentum* demográfico de una población, es decir, cuánto crecería todavía hasta estabilizarse si la fecundidad bajara hoy al nivel de reemplazo?
   Pista: busca «population momentum Keyfitz» y calcúlalo con la pirámide de 2020 y la estable.
4. ¿Cómo se ajusta una ley por máxima verosimilitud con defunciones de Poisson y exposición, y cuándo cambia el resultado frente a mínimos cuadrados de $\ln q$?
   Pista: busca «Poisson likelihood Gompertz Makeham exposure» y el cap. 15.

## Para saber más

### Para saber más

- [Gompertz–Makeham law of mortality](https://en.wikipedia.org/wiki/Gompertz%E2%80%93Makeham_law_of_mortality) · la ley y sus parámetros, en inglés
- [Distribución de Weibull](https://es.wikipedia.org/wiki/Distribuci%C3%B3n_de_Weibull) · la tercera ley del capítulo, en español
- [Euler–Lotka equation](https://en.wikipedia.org/wiki/Euler%E2%80%93Lotka_equation) · la ecuación de Lotka y la tasa intrínseca, en inglés
- [Lexis diagram](https://en.wikipedia.org/wiki/Lexis_diagram) · edades, años y cohortes, en inglés
- [Leslie matrix](https://en.wikipedia.org/wiki/Leslie_matrix) · la versión discreta del modelo, en inglés
- [MortalityLaws en CRAN](https://cran.r-project.org/package=MortalityLaws) · ajuste de leyes de mortalidad en R, con su documentación
- [scipy.optimize.curve_fit](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html) · el ajuste no lineal de la práctica
- [Human Mortality Database](https://www.mortality.org/) · tablas de mortalidad de muchos países, con registro gratuito
- [World Population Prospects](https://population.un.org/wpp/) · mortalidad y fecundidad por país, de las Naciones Unidas
- [Tablas de mortalidad de la SOA](https://mort.soa.org/) · repositorio de tablas de mortalidad de la Society of Actuaries
- [Demography: Measuring and Modeling Population Processes](https://www.wiley.com/en-us/Demography%3A+Measuring+and+Modeling+Population+Processes-p-9781557864512) · Preston, Heuveline y Guillot, el texto de referencia de la teoría de la población, en inglés
