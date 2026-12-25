---
titulo: "Graduación de tasas brutas de mortalidad"
curso: "Matemática actuarial"
posicion: "Capítulo 15 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Graduación de tasas brutas de mortalidad

*Seguros Ejemplo observó su cartera de vida individual entre 2019 y 2023: 933 muertes en 280 027,9 años-persona de los 30 a los 90 años, contra 905,6 que daba la SULT, un A/E (*actual to expected*, razón entre muertes reales y esperadas) de 1,0303. Pero edad por edad las tasas brutas saltan: a los 40 años dos muertes dan un error relativo de 71 %, once edades tienen menos de cinco muertes y en 22 de 60 pasos la tasa baja respecto de la edad anterior, aunque la mortalidad verdadera nunca baja entre los 30 y los 90. Graduar es pasar de esos números ruidosos a una tabla suave sin perder lo que los datos sí dicen. El capítulo estima la fuerza de mortalidad por máxima verosimilitud de Poisson, deriva la solución de Whittaker-Henderson, ajusta Gompertz-Makeham (la Makeham sale con A = 1,98·10⁻⁴, B = 2,90·10⁻⁶ y c = 1,1235), mira los splines y aplica cinco pruebas de bondad. Termina con la graduación respecto de la SULT: el múltiplo estimado es 1,0303 con error estándar 0,034, y el 1,08 con que se simularon los datos cae a 1,44 errores estándar: la diferencia es ruido de Poisson. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta aquí la mortalidad vino dada: la SULT (*Standard Ultimate Life Table*, tabla de los seguros) ([cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)), la tabla del país para la población. Una aseguradora termina preguntándose si su cartera muere como dice la tabla con que fija las primas. Responderlo exige contar muertes y exposición edad por edad, y esos conteos son pocos y ruidosos, mientras que seguros, rentas y reservas ([cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) a [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html)) usan la tabla como una función suave de la edad. La **graduación** (*graduation*) es el paso de las tasas observadas a una tabla suave, y sus pruebas de bondad dicen si el paso fue honesto. Es la primera pieza de la parte 5; la proyección hacia el futuro es el [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html).

> **Imagínalo así.** Las tasas brutas son los puntos que marca un localizador satelital barato mientras alguien camina por una carretera: cada punto cae un poco a un lado y el trazo que los une parece un serrucho. Graduar es dibujar la carretera. Pegada a cada punto copia el temblor; recta de punta a punta ignora las curvas reales. Las pruebas de bondad dicen si la carretera dibujada pasa por donde pasó la persona.

**Observación 15.1** (El caso de Emilia). La temporal de Emilia Tobar (35 años el 1 de marzo de 2028, 100 000 dólares a 20 años) cuesta 72,15 dólares al año con la SULT, la tabla de los asegurados. **Tobías Olivares**, científico de datos del área actuarial de Seguros Ejemplo, prepara cada año el estudio de experiencia: cuántas muertes ocurrieron en la cartera y cuántas esperaba la SULT. Con los cinco años 2019-2023 el resultado es 933 muertes contra 905,6, un A/E (*actual to expected*, reales entre esperadas) de 1,0303. Si la cartera muriera de verdad un 3 % más que la tabla, la prima de Emilia subiría a 74,33; si fuera un 8 % más, a 77,91. ¿Cuál de las dos cosas está pasando, o ninguna? Responderlo bien es graduar bien, y el final del capítulo lo contesta.

*Diagrama: **El ciclo de graduación.** De la experiencia (61 edades, 933 muertes) salen las tasas brutas; un método (Whittaker-Henderson, una ley paramétrica como Gompertz-Makeham, un spline o un múltiplo de la SULT) produce una graduación; las pruebas de bondad la juzgan. Si pasa todas, se adopta la tabla; si no, se ajusta el método (λ y el orden, la forma de la ley, los nudos o el estándar) y se repite. Las ocho secciones siguientes recorren el ciclo en ese orden.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-1))

## Tasas brutas: muertes, exposición central e inicial, y por qué saltan de una edad a otra

Para cada edad $x$ la experiencia da dos números: las muertes $d_x$ y la **exposición** (*exposure*), el tiempo que las personas de esa edad estuvieron bajo observación. Hay dos formas de medirla. La **exposición central** (*central exposure*) $E^c_x$ suma el tiempo vivido, en años-persona, entre las edades $x$ y $x+1$: quien entra a mitad de año aporta medio año y quien muere o sale aporta lo que alcanzó. La **exposición inicial** (*initial exposure*) $E^i_x$ cuenta a las personas que empiezan el año de edad $x$, como si todas lo completaran. Si las muertes del año se reparten parejo, quien muere aporta en promedio medio año menos a la exposición central, de modo que $E^i_x\approx E^c_x+d_x/2$.

Cada exposición da su tasa bruta (*crude rate*). Con la central, $\hat m_x=d_x/E^c_x$ estima la fuerza de mortalidad a la mitad del año de edad, $\mu_{x+1/2}$; con la inicial, $\hat q_x=d_x/E^i_x$ estima la probabilidad de morir antes de $x+1$, y $\hat q_x=\hat m_x/(1+\hat m_x/2)$ ([cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)). A los 60 años la cartera tiene $E^c=6\,022{,}5$ años-persona y $d=22$ muertes: $\hat m=0{,}003653$ y, con $E^i=6\,033{,}5$, $\hat q=0{,}003646$, contra $q_{60}=0{,}003398$ de la SULT. En adelante $E_x$ es la exposición central.

La tabla da cuatro de las 61 edades que Tobías saca de `act.experiencia()`, de los 30 a los 90 años.

| edad | exposición $E_x$ | muertes $d_x$ | tasa bruta por mil | error relativo $1/\sqrt{d_x}$ | SULT por mil |
|---|---|---|---|---|---|
| 30 | $3\,720{,}3$ | 1 | $0{,}269$ | 100,0 % | $0{,}315$ |
| 40 | $8\,122{,}5$ | 2 | $0{,}246$ | 70,7 % | $0{,}527$ |
| 60 | $6\,022{,}5$ | 22 | $3{,}653$ | 21,3 % | $3{,}402$ |
| 80 | $565{,}5$ | 21 | $37{,}135$ | 21,8 % | $33{,}185$ |

La cartera se concentra en las edades medias (la mayor exposición es de $9\,333$ años-persona a los 47) y eso, no la mortalidad, hace inestables los extremos: de las 61 edades, 11 tienen menos de 5 muertes y las de 32 y 39 años, ninguna. Aunque la mortalidad verdadera crece sin parar, en 22 de los 60 pasos la tasa bruta baja respecto de la edad anterior: es ruido de conteo.

*Diagrama: **Las tasas brutas y su ruido.** A la izquierda, las tasas por mil en escala logarítmica con su intervalo exacto de Poisson al 95 %, y la SULT como referencia; entre los 30 y los 45 años los intervalos abarcan más de un orden de magnitud. A la derecha, las defunciones por edad: las 11 edades con menos de 5 muertes (en rojo) están todas por debajo de los 43 años; las 24 con 20 o más (en verde), entre los 57 y los 90. Cada tasa bruta tiene un error relativo de $1/\sqrt{d}$: 71 % con 2 muertes, 21 % con 22.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-2))

Se demuestra en la sección siguiente: una tasa con $d$ muertes tiene un error relativo de $1/\sqrt d$. Quien lea la tabla cruda a los 40 años concluirá que la mortalidad es $0{,}246$ por mil, menos de la mitad de la SULT ($0{,}527$), cuando con dos muertes el intervalo del 95 % va de $0{,}030$ a $0{,}889$ y contiene a ambas. El remedio es **usar lo que se sabe de la forma**: la mortalidad adulta es suave y las edades vecinas dicen algo sobre cada edad.

## Las muertes como variable de Poisson o binomial: el estimador de máxima verosimilitud de μₓ y su varianza (demostración)

Dos modelos cubren casi toda la práctica. Con la exposición central, las muertes de una edad se modelan como una variable de **Poisson** (*Poisson*): $D_x\sim\operatorname{Poisson}(\mu E_x)$, con $\mu$ la fuerza de mortalidad, constante dentro del año de edad. Con la exposición inicial, y sin retiros, son una **binomial** (*binomial*): $D_x\sim\operatorname{Bin}(n_x,q_x)$. La primera es la natural cuando hay entradas y salidas durante el año, que es lo habitual en una cartera de seguros; por eso el capítulo la usa.

**Teorema 15.2** (el estimador de máxima verosimilitud de la fuerza de mortalidad). (a) Sean $n$ vidas observadas durante un año de edad, con tiempos de exposición $t_i\in(0,1]$ e indicadores $\delta_i$ de muerte ($\delta_i=1$ si la persona murió al tiempo $t_i$ y $0$ si salió viva). Si la fuerza de mortalidad es una constante $\mu$, la verosimilitud es $L(\mu)=\mu^{D}e^{-\mu E}$, con $D=\sum\delta_i$ las muertes y $E=\sum t_i$ la exposición central. (b) El estimador de máxima verosimilitud (*maximum likelihood estimator*, EMV) es $\hat\mu=D/E$. (c) Si además $D\sim\operatorname{Poisson}(\mu E)$ con $E$ fija, $\hat\mu$ es insesgado, $\operatorname{Var}(\hat\mu)=\mu/E$ y esa varianza es la mínima posible entre los estimadores insesgados (cota de Cramér-Rao). (d) Con $D\sim\operatorname{Bin}(n,q)$, $\hat q=D/n$, $E[\hat q]=q$ y $\operatorname{Var}(\hat q)=q(1-q)/n$.

**Demostración · [Teorema 15.2](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#mact15-emv).** (a) Una persona que muere al tiempo $t_i$ aporta la densidad $\mu e^{-\mu t_i}$ (sobrevivió $t_i$ con probabilidad $e^{-\mu t_i}$ y murió con intensidad $\mu$); una que sale viva al tiempo $t_i$ aporta $e^{-\mu t_i}$. El producto de las $n$ contribuciones es $\mu^{\sum\delta_i}e^{-\mu\sum t_i}=\mu^De^{-\mu E}$.

(b) La log-verosimilitud es $\ell(\mu)=D\ln\mu-\mu E$, con derivada $\ell'(\mu)=D/\mu-E$ y segunda derivada $\ell''(\mu)=-D/\mu^2<0$ si $D>0$. Se anula en $\hat\mu=D/E$, que es un máximo.

(c) Con $D\sim\operatorname{Poisson}(\mu E)$ se tiene $E[D]=\operatorname{Var}(D)=\mu E$, de donde $E[\hat\mu]=\mu E/E=\mu$ y $\operatorname{Var}(\hat\mu)=\operatorname{Var}(D)/E^2=\mu/E$. La información de Fisher es $I(\mu)=E[-\ell''(\mu)]=E[D]/\mu^2=E/\mu$ y la cota de Cramér-Rao dice que todo estimador insesgado tiene varianza al menos $1/I(\mu)=\mu/E$: la de $\hat\mu$ la alcanza.

(d) $E[D]=nq$ y $\operatorname{Var}(D)=nq(1-q)$ para una binomial; dividir entre $n$ da los dos resultados. $\blacksquare$

∎

La varianza $\mu/E$ se estima con $d/E^2$, y el **error estándar** (*standard error*) de la tasa bruta es $\sqrt d/E$: el error relativo $1/\sqrt d$ no depende de cuántas personas hay, sino de cuántas **muertes**. Un intervalo aproximado al 95 % es $\hat\mu\pm1{,}96\sqrt d/E$; con $d$ pequeño conviene el exacto de Poisson (de Garwood), que sale de las colas del $\chi^2$: $\bigl[\chi^2_{0,025;\,2d}/(2E),\ \chi^2_{0,975;\,2(d+1)}/(2E)\bigr]$. A los 60 años, $\hat\mu=3{,}653$ por mil con error estándar $0{,}779$ e intervalo exacto de $2{,}289$ a $5{,}531$. Con $D=0$ el estimador vale 0 y su error estándar también, lo que es absurdo; el intervalo exacto lo corrige ($[0;\,3{,}69/E]$). Con mortalidad baja los dos modelos coinciden: $q(1-q)\approx\mu$ y $E^i\approx E^c$.

*Diagrama: **La verosimilitud de Poisson.** A la izquierda, la log-verosimilitud relativa $d\,(\ln r-r+1)$, con $r=\mu/\hat\mu$, para tres edades: cuanto más muertes, más estrecha, y el corte 1,92 por debajo del máximo da el intervalo de confianza del 95 %. A la derecha, la distribución de las muertes a los 60 años si la mortalidad fuera la de la SULT ($\operatorname{Poisson}(20{,}49)$) con la observación de 22 marcada y la aproximación normal, $N(\lambda,\lambda)$, en línea discontinua.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-3))

> **Laboratorio interactivo: Tasas brutas con poca exposición: reduce el tamaño de la cartera y mira crecer las bandas de confianza de cada tasa**
>
> Con el deslizador de tamaño (de 100 % a 1 % de la cartera) el laboratorio quita al azar muertes de las reales, con el generador mulberry32 y la semilla 2026 («Otra semilla» la cambia), y dibuja las tasas brutas por mil en escala logarítmica con su intervalo exacto de Poisson al 95 % como banda, la SULT, la «verdad» 1,08 × SULT con que se simularon los datos y, si quieres, la graduación de Whittaker-Henderson. La segunda gráfica da el ancho de cada intervalo como porcentaje de la tasa graduada. El estado inicial es toda la cartera: 933 muertes. ¿A partir de qué tamaño más de la mitad de las edades tienen un intervalo más ancho que la propia tasa? ¿En cuántas edades el intervalo contiene a la verdad? ¿Cuánto mejor es la graduación que las tasas brutas cuando solo queda el 2 % de la cartera?
>
> La cartera reducida se simula quitando al azar defunciones de las reales (cada una se queda con probabilidad igual al tamaño) y dividiendo la exposición entre lo mismo, con el generador mulberry32 y la semilla que muestra la lectura (inicial 2026). Al 100 % son los datos reales. El intervalo es el exacto de Poisson (Garwood). La «verdad» 1,08 × SULT solo la conoce quien simuló los datos.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-lab-1

## Graduar es equilibrar ajuste y suavidad: el criterio de Whittaker-Henderson

Sea $u_1,\dots,u_n$ una sucesión de valores observados por edad (tasas brutas, o sus logaritmos) y $w_i>0$ un peso por edad que mide qué tan confiable es cada uno, en general el inverso de su varianza. Se busca una sucesión graduada $y_1,\dots,y_n$ que cumpla dos cosas a la vez. La primera es **ajuste** (*fidelity*): estar cerca de los datos, donde los datos más confiables cuentan más,

$$
F(y)=\sum_{i=1}^nw_i\,(y_i-u_i)^2.\tag{15.1}
$$

La segunda es **suavidad** (*smoothness*): que $y$ no tenga saltos. Con $\Delta y_i=y_{i+1}-y_i$, y $\Delta^z$ el operador aplicado $z$ veces (por ejemplo, $\Delta^2y_i=y_{i+2}-2y_{i+1}+y_i$), la suavidad se mide con la suma de las diferencias de orden $z$ al cuadrado,

$$
S(y)=\sum_{i=1}^{n-z}\bigl(\Delta^zy_i\bigr)^2.\tag{15.2}
$$

Las dos metas compiten: un $y$ muy cercano a $u$ hereda su ruido y un $y$ muy suave se aleja de los datos. El criterio de **Whittaker-Henderson** (WH, *Whittaker-Henderson graduation*) las combina con un parámetro $\lambda\ge0$ que fija el precio de la suavidad: se minimiza

$$
F(y)+\lambda\,S(y).\tag{15.3}
$$

Con $\lambda=0$ la solución es $y=u$: ajuste perfecto, ninguna suavidad. Con $\lambda\to\infty$ se impone $\Delta^zy_i=0$, y esas sucesiones son los polinomios de grado $z-1$: la solución es el que mejor ajusta los datos con los pesos $w$ (una constante con $z=1$, una recta con $z=2$, una parábola con $z=3$). El orden $z$ dice a qué forma «tira» la graduación.

Para mortalidad lo natural es graduar $\ln\mu_x$, que casi es una recta (Gompertz): con $z=2$ y $\lambda\to\infty$ se obtiene esa ley. Como las defunciones son conteos, se usa la versión de Poisson de la sección siguiente, con pesos iguales a las muertes esperadas. Para las 61 tasas de Seguros Ejemplo, con $z=2$ (el AIC, *Akaike information criterion*, criterio de información de Akaike, se explica abajo):

| $\lambda$ | parámetros efectivos | desviación | AIC |
|---|---|---|---|
| $1$ | $44{,}59$ | $11{,}60$ | $100{,}77$ |
| $10^3$ | $8{,}27$ | $43{,}76$ | $60{,}30$ |
| $10^5$ | $3{,}17$ | $48{,}24$ | $54{,}58$ |
| $10^8$ | $2{,}00$ | $54{,}09$ | $58{,}10$ |

Los **parámetros efectivos** (*effective parameters*) son la traza de la matriz sombrero de la sección siguiente: cuántos parámetros libres «gasta» la graduación, entre 2 (una recta) y 61 (copiar los datos). La **desviación** (*deviance*) de Poisson, $2\sum\bigl[d_x\ln(d_x/\hat e_x)-(d_x-\hat e_x)\bigr]$ con $\hat e_x=E_x\hat\mu_x$ las muertes esperadas con la graduación, mide la distancia a los datos; vale 0 si la graduación copia el ruido. El **AIC** es la desviación más dos veces los parámetros efectivos: castiga con 2 cada parámetro gastado y es mínimo, para $z=2$, en $\lambda=10^5$ (3,17 parámetros, AIC 54,58). Con $\lambda=10^8$ la graduación es una recta en $\ln\mu$ y su desviación, 54,09, es la de Gompertz (54,12, sección 5).

*Diagrama: **Tres $\lambda$ y el compromiso.** A la izquierda, las tasas brutas y tres graduaciones con $z=2$: con $\lambda=1$ la curva copia el ruido (44,6 parámetros efectivos, desviación 11,60); con $\lambda=1\,000$, sigue la forma (8,3 y 43,76); con $\lambda=100\,000$, es casi una recta en la escala logarítmica (3,2 y 48,24). A la derecha, el compromiso: la desviación (el ajuste) frente a la rugosidad $S$, al variar $\lambda$ de 0,1 a un millón; cada $\lambda$ es un punto y subir $\lambda$ cuesta ajuste y compra suavidad.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-4))

## La solución de Whittaker-Henderson como sistema lineal: (W + λ KᵀK) y = W x (demostración)

El criterio [(15.3)](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#eq:mact15-WH) tiene solución explícita. Sea $K$ la matriz $(n-z)\times n$ de diferencias de orden $z$, tal que $(Ky)_i=\Delta^zy_i$; por ejemplo, con $z=2$ cada fila de $K$ es $(\dots,1,-2,1,\dots)$. Con $W=\operatorname{diag}(w_1,\dots,w_n)$ se tiene $F(y)=(y-u)^{\top}W(y-u)$ y $S(y)=y^{\top}K^{\top}Ky$.

**Teorema 15.3** (la solución de Whittaker-Henderson). Si todos los $w_i>0$ y $\lambda>0$, el criterio $F(y)+\lambda S(y)$ tiene un único mínimo, que es la solución del sistema lineal

$$
(W+\lambda K^{\top}K)\,y=W\,u.\tag{15.4}
$$

Es decir, $y=Hu$ con $H=(W+\lambda K^{\top}K)^{-1}W$ (la **matriz sombrero**, *hat matrix*). Además, cada fila de $H$ suma 1 (cada valor graduado es un promedio ponderado, con pesos que pueden ser negativos, de todos los datos) y, si los pesos son iguales, $\sum y_i=\sum u_i$.

**Demostración · [Teorema 15.3](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#mact15-wh).** El criterio es una función cuadrática de $y$: $Q(y)=(y-u)^{\top}W(y-u)+\lambda y^{\top}K^{\top}Ky$. Su gradiente es $2W(y-u)+2\lambda K^{\top}Ky=2\bigl[(W+\lambda K^{\top}K)y-Wu\bigr]$ y su matriz de segundas derivadas es $2(W+\lambda K^{\top}K)$. Para todo $y\neq0$, $y^{\top}(W+\lambda K^{\top}K)y=\sum w_iy_i^2+\lambda\|Ky\|^2\ge\sum w_iy_i^2>0$: la matriz es definida positiva, por lo que $Q$ es estrictamente convexa, tiene un único punto crítico y ese punto es el mínimo. Igualar el gradiente a cero da [(15.4)](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#eq:mact15-sistema).

Sea $\mathbf 1$ el vector de unos. Como $K\mathbf 1=0$ (las diferencias de una constante son nulas), $(W+\lambda K^{\top}K)\mathbf 1=W\mathbf 1$, de donde $H\mathbf 1=\mathbf 1$: cada fila suma 1. Si $W=wI$, multiplicar [(15.4)](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#eq:mact15-sistema) por $\mathbf 1^{\top}$ da $w\,\mathbf 1^{\top}y+\lambda(K\mathbf 1)^{\top}Ky=w\,\mathbf 1^{\top}u$, o sea $\sum y_i=\sum u_i$. $\blacksquare$

∎

Tres consecuencias. La matriz es de **banda** ($2z+1$ diagonales no nulas, figura siguiente) y se resuelve por Cholesky en tiempo proporcional a $n$. La **traza de $H$** es el número de parámetros efectivos: $n$ si $\lambda=0$ ($H=I$) y $z$ si $\lambda\to\infty$. Y una fila de $H$ es el **núcleo equivalente**: a los 60 años, con $\lambda=100$ la mitad del peso cae en 5 edades vecinas y con $\lambda=10\,000$, en 11; la graduación es un promedio móvil cuyo ancho decide $\lambda$.

*Diagrama: **El sistema de Whittaker-Henderson.** A la izquierda, la matriz $W+\lambda K^{\top}K$ para 8 edades con $W=I$, $z=2$ y $\lambda=1$: una matriz de banda con cinco diagonales, simétrica y definida positiva. A la derecha, la fila de $H$ a los 60 años en la graduación de Seguros Ejemplo: con $\lambda=100$ el promedio usa pocas edades vecinas, con $\lambda=10\,000$ muchas más. Los pesos suman 1 y tienen pequeños lóbulos negativos a los lados.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-5))

**Las muertes son conteos.** Hasta aquí el peso $w_i$ era una constante dada. Con conteos, la varianza de la tasa depende de la tasa, y la forma correcta es la verosimilitud de Poisson penalizada. Sea $v_x=\ln\mu_x$ y $e_x=E_xe^{v_x}$ las muertes esperadas; se maximiza

$$
\begin{aligned}\ell_p(v)&=\sum_x\bigl[d_xv_x-E_xe^{v_x}\bigr]\\&\quad-\frac\lambda2\,v^{\top}K^{\top}Kv.\end{aligned}\tag{15.5}
$$

**Proposición 15.4** (Whittaker-Henderson de Poisson). Cada paso del método de Newton para maximizar [(15.5)](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#eq:mact15-poisson) es una graduación de Whittaker-Henderson con pesos $W=\operatorname{diag}(e_x)$ y datos de trabajo $u_x=v_x+(d_x-e_x)/e_x$. En el máximo, $\sum_x(d_x-e_x)=0$: la graduación conserva el total de muertes.

**Demostración · [Proposición 15.4](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#mact15-irls).** El gradiente de $\ell_p$ es $d-e-\lambda K^{\top}Kv$ y su matriz de segundas derivadas es $-(\operatorname{diag}(e)+\lambda K^{\top}K)$, definida negativa. El paso de Newton $v^{+}=v+(\operatorname{diag}(e)+\lambda K^{\top}K)^{-1}(d-e-\lambda K^{\top}Kv)$ equivale a $(\operatorname{diag}(e)+\lambda K^{\top}K)\,v^{+}=\operatorname{diag}(e)\,v+(d-e)=\operatorname{diag}(e)\,u$, con $u=v+(d-e)/e$: el sistema [(15.4)](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#eq:mact15-sistema) con $W=\operatorname{diag}(e)$. Para la última afirmación, multiplica el gradiente nulo por $\mathbf 1^{\top}$: $\sum(d_x-e_x)=\lambda\,(K\mathbf 1)^{\top}Kv=0$. $\blacksquare$

∎

Por eso la graduación del laboratorio y de la práctica tiene $A/E=1$ exacto. Graduar $\ln\hat m_x$ con pesos $d_x$ es más simple pero sesga (con $z=3$ y $\lambda=10^4$ espera solo el 97,5 % de las muertes) y falla donde hay 0 muertes.

> **Laboratorio interactivo: Whittaker-Henderson: mueve λ y el orden de las diferencias y mira la curva pasar de copiar el ruido a volverse una recta**
>
> Con el deslizador de $\log_{10}\lambda$ (de −1 a 8) y el orden $z$ de las diferencias (1 a 4), el laboratorio dibuja las tasas brutas de Seguros Ejemplo en escala logarítmica con la graduación de Whittaker-Henderson de Poisson y, a la derecha, el AIC en función de $\lambda$ para el orden elegido, con tu posición y el mínimo. La lectura da los parámetros efectivos, la desviación, el AIC, el $\chi^2$, las rachas y la rugosidad. El estado inicial es el del capítulo: $z=2$ y $\lambda=10^5$ (3,17 parámetros efectivos, desviación 48,24, AIC 54,58). ¿Qué pasa con la curva y con las rachas cuando $\lambda=1$? ¿Cuántos parámetros efectivos tiene la curva cuando $\lambda$ es enorme, con $z=2$ y con $z=3$? ¿Cuánto vale el AIC mínimo con $z=3$ y por qué cae en el borde de la escala?
>
> Es la versión de Poisson de Whittaker-Henderson: se repite la solución de (W + λ KᵀK) y = W u con pesos W = defunciones esperadas hasta que no cambia, de modo que la graduación conserva exactamente el total de muertes (A/E = 1). El AIC es la desviación más dos veces los parámetros efectivos (la traza de la matriz sombrero).
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-lab-2

## Graduación paramétrica: Gompertz-Makeham y las fórmulas GM(r, s) ajustadas por máxima verosimilitud

En lugar de dejar la forma libre, se impone una **ley**. El [cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html) ajustó Gompertz y Makeham a la tabla del país por mínimos cuadrados de $\ln q$ y advirtió que, con exposiciones muy distintas por edad, lo que corresponde es la máxima verosimilitud de Poisson. Aquí se hace. Las **fórmulas GM(r, s)** (*Gompertz-Makeham formulas*) generalizan las dos leyes:

$$
\mu_x=\sum_{i=0}^{r-1}\alpha_i\,t^i+\exp\Bigl(\sum_{j=0}^{s-1}\beta_j\,t^j\Bigr),\tag{15.6}
$$

con $t=(x-60)/30$ y la suma de los $\alpha_i$ como parte aditiva (la de Makeham). Se usa $t$ centrado y escalado (no es una elegancia: sin ello el optimizador no converge, porque $c^x$ es enorme). Gompertz es GM(0, 2), $\mu=\exp(\beta_0+\beta_1t)$; Makeham es GM(1, 2), $\mu=\alpha_0+\exp(\beta_0+\beta_1t)$, con $c=e^{\beta_1/30}$. GM(1, 3) agrega una curvatura al exponente y GM(2, 2) una pendiente al término aditivo.

La log-verosimilitud de Poisson, con $\mu_x$ en la edad media $x+\tfrac12$, es

$$
\ell(\theta)=\sum_x\bigl[d_x\ln(E_x\mu_x)-E_x\mu_x\bigr],\tag{15.7}
$$

con $\mu_x=\mu_x(\theta)$ y con ecuaciones de puntuación $\sum_x(d_x/\mu_x-E_x)\,\partial\mu_x/\partial\theta=0$. No tienen solución cerrada (salvo en casos especiales, como Gompertz con $c$ fija); se resuelven por métodos numéricos, y el error estándar sale de la matriz de información esperada $I(\theta)=\sum_xE_x\,\dfrac{\partial\mu_x}{\partial\theta}\dfrac{\partial\mu_x}{\partial\theta^{\top}}\Big/\mu_x$, con covarianza $I^{-1}$. Gompertz es un modelo lineal generalizado de Poisson con enlace logarítmico y el logaritmo de la exposición como desplazamiento (*offset*); Makeham, no.

Los resultados con los datos de Seguros Ejemplo (desviación $+\,2k$ es el AIC de la sección anterior):

| modelo | parámetros | log-verosimilitud | desviación | AIC |
|---|---|---|---|---|
| Gompertz GM(0, 2) | 2 | $1\,779{,}567$ | $54{,}12$ | $58{,}12$ |
| Makeham GM(1, 2) | 3 | $1\,782{,}638$ | $47{,}98$ | $53{,}98$ |
| GM(1, 3) | 4 | $1\,782{,}838$ | $47{,}58$ | $55{,}58$ |

La Makeham sale con $A=1{,}98\cdot10^{-4}$ (error estándar $0{,}85\cdot10^{-4}$), $B=2{,}90\cdot10^{-6}$ ($0{,}84\cdot10^{-6}$) y $c=1{,}1235$ ($0{,}0043$): el término de la edad se duplica cada $5{,}95$ años. Es casi la SULT ($0{,}00022$; $2{,}7\cdot10^{-6}$; $1{,}124$). Los estimadores de $B$ y $c$ tienen correlación $-0{,}99$: dos juegos distintos de $(B,c)$ dan casi la misma curva, y por eso se lee la curva y no los parámetros por separado.

Para comparar modelos anidados se usa la **razón de verosimilitud** (*likelihood ratio*): $2(\ell_{\text{grande}}-\ell_{\text{chico}})$ se compara con una $\chi^2$ de tantos grados de libertad como parámetros de más. Makeham frente a Gompertz: $6{,}14$ con 1 grado, $p=0{,}013$: el término constante $A$ se justifica. GM(1, 3) frente a Makeham: $0{,}40$ ($p=0{,}53$); GM(2, 2) y GM(0, 3), lo mismo: no mejoran. Se elige el modelo más pequeño que no pierde. Desde los 45 años todos quedan a menos de 9 % de la Makeham; a los 30, con una sola muerte, Gompertz difiere 53 % (figura siguiente).

*Diagrama: **La familia GM(r, s).** A la izquierda, los modelos con sus parámetros y su log-verosimilitud, y la razón de verosimilitud de cada paso: Gompertz a Makeham sube 6,14 ($p=0{,}013$); de Makeham a los de cuatro parámetros sube 0,40 y 0,29, que no alcanzan el 3,84 de la $\chi^2$ con 1 grado de libertad. A la derecha, el cociente de cada modelo con la Makeham: a partir de los 45 años están todos a menos de 9 % de ella.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-6))

> **Laboratorio interactivo: Gompertz-Makeham por máxima verosimilitud: arrastra los parámetros, mira la log-verosimilitud y compárala con el óptimo**
>
> Con los deslizadores de $A$, $\log_{10}B$ y $c$ el laboratorio dibuja las muertes observadas por edad, las esperadas con tus parámetros y las del óptimo, y el perfil de la log-verosimilitud en $c$ (para cada $c$, el máximo sobre $A$ y $B$) con el corte de 1,92 del intervalo al 95 %. La lectura da la log-verosimilitud, la distancia $\Delta\ell$ al máximo y si $2\Delta\ell$ cae dentro de la región de confianza conjunta ($\chi^2$ con 3 grados de libertad, 7,81). El estado inicial son los parámetros de la SULT. ¿Qué tan lejos del óptimo está la SULT? ¿Qué pasa con la log-verosimilitud si fijas $A=0$ y buscas el mejor Gompertz? ¿Puedes mover $B$ y $c$ en direcciones opuestas sin que casi cambie la curva?
>
> La log-verosimilitud de Poisson es Σ [d log(E μ) − E μ] con μ = A + B c^x + 1/2 (la constante −Σ log d! se omite). El valor inicial es la SULT (A = 0,00022, B = 2,7·10⁻⁶, c = 1,124). La curva de la derecha es el perfil de c: para cada c se maximiza sobre A y B. Un punto con 2Δℓ menor que 7,81 (χ² con 3 grados de libertad al 95 %) está dentro de la región de confianza conjunta.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-lab-3

## Splines y modelos aditivos como graduación (la interpolación por splines está en Análisis numérico, cap. 7)

Una ley impone una forma; Whittaker-Henderson no impone ninguna y paga con un parámetro por edad. Los **splines** ocupan el medio. Un **spline cúbico** (*cubic spline*) une trozos de polinomios de grado 3 con derivadas continuas en unos **nudos** (*knots*); su interpolación está en [Análisis numérico](https://aaramirez.github.io/mate-analisis-numerico/temario.html) (cap. 7). Aquí es un modelo de regresión: con una base de **B-splines** $B_1(x),\dots,B_k(x)$ (funciones locales que suman 1 en cada edad) se modela

$$
\begin{aligned}\ln\mu_x&=\sum_{j=1}^ka_j\,B_j(x),\\D_x&\sim\operatorname{Poisson}(E_x\mu_x),\end{aligned}\tag{15.8}
$$

que es un **modelo aditivo** (*additive model*) de Poisson estimado por máxima verosimilitud. Con un nudo en los 60 años la base cúbica tiene $k=5$ funciones y la desviación es $47{,}50$ (AIC $57{,}50$); con dos nudos, en 50 y 70, 6 parámetros y $46{,}76$. Los nudos hacen el papel de $\lambda$: pocos dan una curva rígida y muchos, una que copia el ruido.

El **spline penalizado** (*P-spline*, de Eilers y Marx) usa muchos nudos (12 intervalos) y penaliza la rugosidad de los coeficientes, $\ell(a)-\tfrac\lambda2\sum(\Delta^za_j)^2$; con $\lambda=100$ y $z=2$ tiene $4{,}73$ parámetros efectivos y desviación $50{,}35$. **Whittaker-Henderson es el P-spline con una base de identidad**, un parámetro por edad. Un modelo aditivo más general suma funciones, como $\ln\mu_{x,t}=f(x)+g(t)$ con la edad y el año; la mejora de mortalidad del [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html) es de esa familia.

Todas las graduaciones de la sección están a menos de 6 puntos de AIC unas de otras (Makeham 53,98, Whittaker-Henderson 54,58, spline cúbico 57,50, P-spline 59,81, Gompertz 58,12) y a 1 % unas de otras desde los 45 años. La Makeham gana por ser la más pequeña que no pierde ajuste; los splines pagan una flexibilidad que estos datos no necesitan, y valen cuando la ley paramétrica falla (la joroba de los jóvenes, la mortalidad infantil).

*Diagrama: **Splines.** Arriba, las cinco funciones de la base de B-splines cúbicos con un nudo interior en 60: son locales, positivas y suman 1 en cada edad. Abajo, las tasas brutas y tres graduaciones: el spline cúbico de Poisson con un nudo (5 parámetros), el P-spline con $\lambda=100$ (4,7 efectivos) y la Makeham (3); las tres quedan casi una sobre otra.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-7))

## Pruebas de bondad: chi cuadrado, desviaciones estandarizadas, signos, rachas y desviaciones acumuladas

Una graduación bonita puede ser mala. Las **pruebas de bondad de ajuste** (*goodness-of-fit tests*) comparan lo observado con lo que la graduación esperaba. Todas parten de la **desviación estandarizada** (*standardized deviation*) de cada edad,

$$
z_x=\frac{d_x-\hat e_x}{\sqrt{\hat e_x}},\qquad \hat e_x=E_x\hat\mu_x,\tag{15.9}
$$

que bajo el modelo es aproximadamente una normal estándar si $\hat e_x$ no es muy chica. Cada prueba mira un defecto distinto:

1. **$\chi^2$.** $\sum z_x^2$, con las edades agrupadas hasta tener al menos 5 muertes esperadas por grupo, contra una $\chi^2$ de (grupos $-$ parámetros) grados de libertad (los efectivos, en Whittaker-Henderson). Detecta errores **grandes**.
2. **Desviaciones individuales.** Con 61 edades se esperan $61\cdot0{,}0455=2{,}8$ con $|z_x|>2$; muchas más, o una sobre 3, delatan un tramo mal ajustado (binomial).
3. **Signos.** Las positivas son $\operatorname{Bin}(n,\tfrac12)$ si la graduación es buena. Detecta un **sesgo** de un lado.
4. **Rachas.** Una **racha** (*run*) es una sucesión de desviaciones del mismo signo. Con $n_+$ positivas y $n_-$ negativas, $n=n_++n_-$, el número de rachas $R$ tiene, si los signos están en orden aleatorio, media $2n_+n_-/n+1$ y varianza $2n_+n_-(2n_+n_--n)/\bigl(n^2(n-1)\bigr)$, y es casi normal ([Inferencia](https://aaramirez.github.io/mate-inferencia/11-rangos-y-rachas.html)). Demasiado pocas rachas (los signos vienen agrupados: la curva queda un tramo arriba y otro abajo) o demasiadas (alternan: copia el ruido) rechazan la graduación.
5. **Desviaciones acumuladas** (*cumulative deviations*). $\sum(d_x-\hat e_x)/\sqrt{\sum\hat e_x}$ es una normal estándar porque una suma de Poisson independientes es Poisson. Es el A/E de la graduación; detecta que en conjunto sobra o falta mortalidad.

Con los datos de Seguros Ejemplo:

| graduación | parám. | $\chi^2$ (gl), $p$ | $\lvert z\rvert>2$ | signos, $p$ | rachas (esp.), $p$ | acum. $p$ |
|---|---|---|---|---|---|---|
| Makeham | 3 | $36{,}8$ (50), $0{,}918$ | 1 | $29/32$, $0{,}798$ | $35$ ($31{,}4$), $0{,}355$ | $1{,}000$ |
| WH, $z=2$, $\lambda=10^5$ | $3{,}17$ | $32{,}8$ ($48{,}8$), $0{,}962$ | 1 | $31/30$, $1{,}000$ | $34$ ($31{,}5$), $0{,}517$ | $1{,}000$ |
| WH, $z=2$, $\lambda=1$ | $44{,}6$ | $2{,}9$ ($7{,}4$), $0{,}917$ | 0 | $31/30$, $1{,}000$ | $46$ ($31{,}5$), $<0{,}001$ | $1{,}000$ |
| WH, $z=1$, $\lambda=10^3$ | $4{,}06$ | $139{,}5$ ($53{,}9$), $<0{,}001$ | 9 | $21/40$, $0{,}020$ | $18$ ($28{,}5$), $0{,}003$ | $1{,}000$ |
| SULT sin ajustar | 0 | $38{,}6$ (53), $0{,}930$ | 1 | $32/29$, $0{,}798$ | $35$ ($31{,}4$), $0{,}355$ | $0{,}362$ |

La Makeham, Whittaker-Henderson con $\lambda=10^5$ y la SULT sin tocar pasan las cinco pruebas, y también Gompertz: **las pruebas no las distinguen**; lo hacen la razón de verosimilitud y el AIC. Con $\lambda=1$ el $\chi^2$ es excelente (2,9, porque casi no tiene grados de libertad) pero las rachas fallan, 46 contra 31,5: la curva cruza cada dato y los signos alternan, la señal del sobreajuste. La graduación rígida de orden 1 queda lejos de los datos y falla todo menos las acumuladas, porque Whittaker-Henderson de Poisson conserva el total de muertes.

*Diagrama: **Las desviaciones de la Makeham.** Una barra por edad, $(d-\hat e)/\sqrt{\hat e}$, con las positivas en azul (la tabla queda por debajo de los datos), las negativas en morado y la única mayor que 2 en rojo; las rachas de igual signo, como segmentos bajo el eje (35, contra 31,4 esperadas). Abajo, las cinco pruebas con su valor $p$: todas pasan.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-8))

> **Laboratorio interactivo: Pruebas de bondad: elige una graduación y mira las desviaciones estandarizadas, sus signos y sus rachas; encuentra las que pasan todas**
>
> El laboratorio ofrece nueve graduaciones (Makeham, Gompertz, tres de Whittaker-Henderson, la SULT sola, la SULT al 90 %, una Makeham ajustada solo hasta los 59 años y las tasas brutas) y dibuja las desviaciones estandarizadas por edad, con el signo en color y las rachas bajo el eje, y la desviación acumulada con su banda de dos errores estándar. La lectura da las cinco pruebas con su valor $p$ y su veredicto. El estado inicial es la Makeham del capítulo (pasa las cinco). ¿Cuáles de las nueve pasan todas y cuál lo logra con menos parámetros? ¿Cuál tiene el $\chi^2$ más bajo pero falla las rachas? ¿Qué prueba delata a la SULT al 90 %?
>
> Desviación estandarizada de la edad x: z = (d − e) / √e, con e = E · μ las muertes esperadas con la graduación. χ²: se agrupan edades hasta tener al menos 5 esperadas y los grados de libertad son los grupos menos los parámetros (efectivos, en WH). Signos: binomial (n, ½). Rachas: Wald-Wolfowitz, normal. Acumuladas: Σ(d − e) / √Σe. Nivel de significancia 5 %. Hay varias graduaciones que pasan todas: la mejor es la que lo logra con menos parámetros.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-lab-4

Una graduación puede pasar el $\chi^2$ y fallar las demás. El **contraejemplo** es la graduación *prudente*: la ley de Makeham hasta los 59 años y, desde los 60, las tasas brutas de cada edad rebajadas un 10 % (el margen de una tabla de rentas vitalicias). Su $\chi^2$ es $29{,}15$, menor que el de la Makeham ($36{,}8$), así que parece mejor; gasta además $3+31=34$ parámetros (la Makeham y las 31 edades copiadas) y, con los 19 grados de libertad honestos, el $p$ es $0{,}064$: apenas pasa. Pero tiene 46 desviaciones positivas contra 15 negativas ($p=0{,}00009$), 16 rachas contra 23,6 esperadas, con 31 positivas seguidas ($p=0{,}0076$), y una desviación acumulada de $z=2{,}41$ ($p=0{,}016$): espera 71 muertes menos de las que hubo.

La razón es que el $\chi^2$ mide el tamaño de los errores y no su lado. Cada desviación es de unos $+0{,}45$ errores estándar, pequeña, pero siempre del mismo lado en 31 edades seguidas. Quien use esa tabla para primas subestima la mortalidad de una zona entera. Hay que mirar el signo, el orden y la suma, no solo el tamaño.

*Diagrama: **Desviaciones acumuladas y el contraejemplo.** A la izquierda, la suma $\sum(d-\hat e)$ por edad con su banda de $\pm2$ errores estándar: la Makeham y la SULT se quedan dentro; la graduación prudente se sale por arriba hacia los 81 años y termina 71 muertes por encima de lo esperado. A la derecha, el valor $p$ de las cinco pruebas para la Makeham (azul) y la prudente (rojo): el $\chi^2$ de la prudente es menor, pero falla signos, rachas y acumuladas.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-9))

> **Laboratorio interactivo: Contraejemplo: una graduación con χ² excelente que falla la prueba de rachas porque queda siempre por debajo en las edades altas**
>
> El laboratorio construye la graduación prudente (Makeham hasta cierta edad y, desde ahí, las tasas brutas rebajadas un cierto porcentaje) y muestra primero solo su $\chi^2$, menor que el de la Makeham. Con el menú apuestas qué pasará con las demás pruebas y con «Revelar las pruebas» se dibujan las desviaciones y se calculan signos, rachas y acumuladas. Los deslizadores de la rebaja (0 a 25 %) y de la edad de inicio siguen activos. El estado inicial es 10 % desde los 60 años. ¿A partir de qué rebaja falla la prueba de las acumuladas? ¿Por qué las de signos y rachas fallan aun con una rebaja de 2 %, si el $\chi^2$ casi no cambia? ¿Qué pasa con la rebaja en 0 %?
>
> Graduación del contraejemplo: la ley de Makeham ajustada hasta la edad elegida y, desde ahí, las tasas brutas de cada edad rebajadas un cierto porcentaje (por ejemplo, el margen de prudencia de una tabla para rentas vitalicias). Los grados de libertad del χ² descuentan los 3 parámetros de la Makeham y una cifra por cada edad copiada: la graduación los gasta.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-lab-5

### Práctica (en la terminal): Gradúa la experiencia de Seguros Ejemplo por Whittaker-Henderson y por Gompertz-Makeham, y aplícales las pruebas de bondad

Vas a leer `act.experiencia()` (61 edades, 933 muertes), graduar las tasas por Whittaker-Henderson de Poisson y por Gompertz-Makeham (con `scipy.optimize.minimize`) y aplicarles chi cuadrado, signos, rachas y acumuladas. La misma idea se aplica a un país con la HMD (*Human Mortality Database*, base de datos de mortalidad humana), que pide registro, o con el [*World Population Prospects*](https://population.un.org/wpp/) de las Naciones Unidas, que trae tablas por país sin él. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado.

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

1. Guarda este programa como `graduacion_de_tasas.py`.

```
# Cap. 15: graduar la experiencia de Seguros Ejemplo por Whittaker-Henderson y por Gompertz-Makeham, y aplicarles pruebas de bondad
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.optimize import minimize
import act

# 1. La experiencia: edad, exposición central (años-persona) y defunciones, de los 30 a los 90 años
df = act.experiencia()
x, E, d = df.edad.to_numpy(float), df.exposicion.to_numpy(), df.defunciones.to_numpy(float)
xm = x + 0.5                                   # la tasa central m = d/E es la fuerza de mortalidad en x + 1/2
m = d / E
esp_sult = E * act.mu(xm)
print(f"{len(x)} edades, {d.sum():.0f} muertes, A/E con la SULT = {d.sum() / esp_sult.sum():.4f}")

# 2. Whittaker-Henderson de Poisson: log mu graduada, con diferencias de orden z y peso lambda
def wh(lam, z, it=100):
    n = len(x)
    K = np.diff(np.eye(n), z, axis=0)
    v = np.full(n, np.log(d.sum() / E.sum()))
    for _ in range(it):
        ex = E * np.exp(v)
        u = v + (d - ex) / ex                    # datos de trabajo
        A = np.diag(ex) + lam * K.T @ K          # W + lambda K'K, con W = muertes esperadas
        vn = np.linalg.solve(A, ex * u)
        if np.abs(vn - v).max() < 1e-12:
            v = vn
            break
        v = vn
    ex = E * np.exp(v)
    tr = np.trace(np.linalg.solve(np.diag(ex) + lam * K.T @ K, np.diag(ex)))   # parámetros efectivos
    return np.exp(v), tr

# 3. Gompertz-Makeham por máxima verosimilitud de Poisson: mu = a + exp(b0 + b1 t), t = (x - 60)/30 (a = 0 es Gompertz)
t = (xm - 60) / 30
def mu_gm(p, makeham):
    return (p[0] * 1e-4 if makeham else 0.0) + np.exp(p[-2] + p[-1] * t)

def ajusta(makeham):
    f = lambda p: -np.sum(d * np.log(E * mu_gm(p, makeham)) - E * mu_gm(p, makeham)) if np.all(mu_gm(p, makeham) > 0) else 1e12
    p0 = [1.0, -6.0, 3.0] if makeham else [-6.0, 3.0]
    r = minimize(f, p0, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 20000})
    r = minimize(f, r.x, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 20000})
    return r.x, -r.fun

mu_wh, tr = wh(1e5, 2)
p_mak, ll_mak = ajusta(True)
p_gom, ll_gom = ajusta(False)
mu_mak, mu_gom = mu_gm(p_mak, True), mu_gm(p_gom, False)
c = np.exp(p_mak[2] / 30)
print(f"WH (z = 2, lambda = 1e5): {tr:.2f} parámetros efectivos")
print(f"Makeham: A = {p_mak[0] * 1e-4:.3e}, B = {np.exp(p_mak[1] - 2 * p_mak[2]):.3e}, c = {c:.5f}; log-verosimilitud {ll_mak:.3f}")
print(f"Gompertz: log-verosimilitud {ll_gom:.3f}; razón de verosimilitud contra Makeham: {2 * (ll_mak - ll_gom):.2f} (p = {stats.chi2.sf(2 * (ll_mak - ll_gom), 1):.3f})")

# 4. Pruebas de bondad: chi cuadrado (grupos con al menos 5 esperadas), signos, rachas y desviaciones acumuladas
def pruebas(mu, npar):
    ex = E * mu
    z = (d - ex) / np.sqrt(ex)
    gd, ge, cd, ce = [], [], 0.0, 0.0
    for di, ei in zip(d, ex):
        cd, ce = cd + di, ce + ei
        if ce >= 5:
            gd.append(cd); ge.append(ce); cd = ce = 0.0
    gd[-1] += cd; ge[-1] += ce
    gd, ge = np.array(gd), np.array(ge)
    chi = np.sum((gd - ge) ** 2 / ge)
    gl = len(gd) - npar
    pos, neg = int((z > 0).sum()), int((z < 0).sum())
    p_sig = min(1.0, 2 * stats.binom.cdf(min(pos, neg), pos + neg, 0.5))
    s = np.sign(z)
    r = 1 + int((s[1:] != s[:-1]).sum())
    mr = 2 * pos * neg / (pos + neg) + 1
    vr = 2 * pos * neg * (2 * pos * neg - pos - neg) / ((pos + neg) ** 2 * (pos + neg - 1))
    p_run = 2 * stats.norm.sf(abs((r - mr) / np.sqrt(vr)))
    zc = (d.sum() - ex.sum()) / np.sqrt(ex.sum())
    return dict(chi=chi, gl=gl, p_chi=stats.chi2.sf(chi, gl), signos=(pos, neg), p_sig=p_sig, rachas=r, p_run=p_run, p_cum=2 * stats.norm.sf(abs(zc)), z=z)

print(f"{'graduación':<24}{'chi2 (gl)':>14}{'p':>7}{'signos':>10}{'p':>7}{'rachas':>8}{'p':>7}{'p acum.':>9}")
for nombre, mu, npar in (("Whittaker-Henderson", mu_wh, tr), ("Makeham", mu_mak, 3), ("Gompertz", mu_gom, 2)):
    q = pruebas(mu, npar)
    print(f"{nombre:<24}{q['chi']:>8.1f} ({q['gl']:4.1f}){q['p_chi']:>7.3f}{q['signos'][0]:>5d}/{q['signos'][1]:<4d}{q['p_sig']:>7.3f}{q['rachas']:>8d}{q['p_run']:>7.3f}{q['p_cum']:>9.3f}")

# 5. ¿En qué edades se separan las graduaciones?
rel = mu_wh / mu_mak - 1
print(f"WH frente a Makeham: la mayor diferencia es {100 * rel[np.abs(rel).argmax()]:+.1f} % a los {x[np.abs(rel).argmax()]:.0f} años; a los 60 años, {100 * rel[30]:+.2f} %")
print(f"Gompertz frente a Makeham: la mayor diferencia es {100 * (mu_gom / mu_mak - 1)[np.abs(mu_gom / mu_mak - 1).argmax()]:+.1f} % a los {x[np.abs(mu_gom / mu_mak - 1).argmax()]:.0f} años")

# 6. La figura: tasas brutas y las tres graduaciones, y las desviaciones estandarizadas de la Makeham
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
a1.semilogy(xm, 1000 * np.where(m > 0, m, np.nan), "k.", label="tasas brutas")
a1.semilogy(xm, 1000 * mu_wh, color="tab:blue", label="Whittaker-Henderson")
a1.semilogy(xm, 1000 * mu_mak, color="tab:green", ls="--", label="Makeham")
a1.semilogy(xm, 1000 * mu_gom, color="tab:red", ls=":", label="Gompertz")
a1.set_xlabel("edad"); a1.set_ylabel("tasa por mil"); a1.legend()
a2.bar(x, pruebas(mu_mak, 3)["z"], color="tab:blue")
a2.axhline(0, color="gray"); a2.axhline(2, color="gray", ls=":"); a2.axhline(-2, color="gray", ls=":")
a2.set_xlabel("edad"); a2.set_title("desviación estandarizada de la Makeham")
plt.tight_layout()
plt.savefig("graduacion_de_tasas.png")
plt.show()
```

2. Córrelo:

```
python graduacion_de_tasas.py
```

**Qué observar:** que la cartera tiene 61 edades, 933 muertes y un A/E de 1,0303; que la Makeham sale con $A=1{,}980\cdot10^{-4}$, $B=2{,}900\cdot10^{-6}$ y $c=1{,}12348$ y que Gompertz queda 3,07 por debajo en log-verosimilitud (razón 6,14, $p=0{,}013$); que Whittaker-Henderson gasta $3{,}17$ parámetros efectivos; y que las tres graduaciones pasan las pruebas (la Makeham: $\chi^2=36{,}8$ con 50 grados de libertad, $p=0{,}918$). Se separan solo en las edades jóvenes, de pocas muertes (a los 30 años, Whittaker-Henderson queda $36{,}7\,\%$ y Gompertz $53{,}2\,\%$ por debajo de la Makeham) y coinciden desde los 45. Las pruebas no eligen entre ellas: eso lo hacen la razón de verosimilitud y el criterio de información.

## La graduación respecto de una tabla estándar: ajustar un múltiplo o un desplazamiento de edad

Una aseguradora rara vez gradúa sus tasas desde cero, porque casi nunca tiene la exposición para hacerlo. Lo normal es partir de una **tabla estándar** (*standard table*), como la SULT, que condensa mucha más experiencia, y estimar con los datos propios solo **cuánto se aparta** la cartera de ella con muy pocos parámetros. Es la graduación con más fuerza porque pide poco a los datos.

**El múltiplo.** Se supone $\mu_x=\theta\,\mu^{S}_{x}$, con $\mu^S$ la fuerza de la SULT. La log-verosimilitud [(15.7)](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#eq:mact15-ll) es $\ell(\theta)=D\ln\theta-\theta\sum e^S_x+\text{cte}$, con $e^S_x=E_x\mu^S_{x+1/2}$ las esperadas con la SULT, y se maximiza en

$$
\hat\theta=\frac{\sum d_x}{\sum e^S_x}=\frac{933}{905{,}56}=1{,}0303,\tag{15.10}
$$

es decir, **el A/E global es el estimador de máxima verosimilitud del múltiplo**, con varianza $\theta/\sum e^S_x\approx\hat\theta^2/D$ (por el teorema [Teorema 15.2](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#mact15-emv), con $E=\sum e^S$) y error estándar $1{,}0303/\sqrt{933}=0{,}0337$. El intervalo del 95 % es de $0{,}964$ a $1{,}096$ y contiene a **1** y a **1,08**: las pruebas de $\theta=1$ y de $\theta=1{,}08$ dan $z=0{,}91$ ($p=0{,}36$) y $z=-1{,}44$ ($p=0{,}15$), con 978,0 muertes esperadas si fuera 1,08 contra 933 observadas.

Los datos del curso se simularon con $1{,}08\times$ SULT. El 1,0303 no la «recupera», y no hay por qué esperarlo: con 933 muertes el error estándar es de 3,4 puntos y 1,08 queda a 1,44 errores estándar. **La diferencia entre 1,03 y 1,08 es ruido de Poisson.** Con esta experiencia no hay evidencia de que la cartera muera más ni menos que la SULT, y la prima de Emilia (72,15, 74,33 con 1,0303, 77,91 con 1,08) queda dentro de lo que el ruido explica. La **credibilidad de fluctuación limitada** lo formaliza: para estar a $\pm5\,\%$ con 90 % de probabilidad hacen falta $(1{,}645/0{,}05)^2=1\,082$ muertes, con 933 el peso de la experiencia propia es $Z=\sqrt{933/1\,082}=0{,}93$ y el múltiplo creíble es $0{,}93\cdot1{,}0303+0{,}07=1{,}028$.

**El desplazamiento de edad.** Otra forma de apartarse es suponer que los asegurados se comportan como si tuvieran $k$ años más: $\mu_x=\mu^S_{x+k}$. Para Makeham, $\mu^S_{x+k}=A+c^kBc^x$: se multiplica el **término de la edad** por $c^k$, no toda la fuerza. La máxima verosimilitud da $\hat k=0{,}28$ años ($c^{\hat k}=1{,}0335$), con log-verosimilitud $1\,782{,}603$; el múltiplo da $1\,782{,}573$ y la SULT sola, $1\,782{,}162$. Una razón log-lineal en la edad, $\mu_x=\mu^S_x\exp(a+b\,t)$, da una pendiente $b=0{,}017$ con error estándar $0{,}073$: sin tendencia de la razón con la edad. Un Whittaker-Henderson de la razón con $z=1$ y $\lambda=10^4$ (1,58 parámetros, AIC 51,06) no mejora al múltiplo (AIC 50,11).

A los 40 años la tasa bruta tiene un error relativo de 71 % y el múltiplo, de 3,3 %: esa es la fuerza de pedir poco a los datos. Así se publican las tablas de experiencia: «el 85 % de la tabla X».

*Diagrama: **Graduación respecto de la SULT.** A la izquierda, las muertes observadas entre las esperadas con la SULT en cada edad, con la banda de $\pm2$ errores estándar: oscilan alrededor de un nivel; $\hat\theta=1{,}0303$ (A/E), la SULT (1,00) y la verdad con que se simularon los datos (1,08) caen dentro de la banda. A la derecha, la log-verosimilitud de cuatro graduaciones respecto de la SULT (sin ajustar, múltiplo, desplazamiento de edad, razón log-lineal) y de la Makeham libre: están todas entre 1 782,16 y 1 782,64.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#15-diagrama-10))

> **En la práctica.** **Dónde vive esto.** La graduación y el estudio de experiencia son trabajo anual de las áreas actuariales. En R, `MortalityLaws` ajusta leyes por máxima verosimilitud, `mgcv` modelos aditivos y splines penalizados; en Python, `scipy.optimize`, `statsmodels` (Poisson con desplazamiento) y `pygam`. En el estudio anual de experiencia, el A/E por edad y por año es el indicador que se vigila.

## Ejercicios

**Ejercicio 15.1** ★☆☆. A los 70 años la cartera tiene $E=2\,442{,}6$ años-persona y $d=23$ muertes. Calcula la tasa bruta por mil, su error estándar y el intervalo normal del 95 %. ¿Contiene la tasa de la SULT a esa edad, $10{,}462$ por mil?

**Pista.** $\hat\mu=d/E$ y el error estándar es $\sqrt d/E$.

**Solución.** $\hat\mu=23/2\,442{,}6=9{,}416$ por mil, con error estándar $\sqrt{23}/2\,442{,}6=1{,}963$ por mil. El intervalo, $9{,}416\pm1{,}96\cdot1{,}963$, va de $5{,}57$ a $13{,}26$ por mil y contiene a $10{,}462$.

**Ejercicio 15.2** ★☆☆. La experiencia da 933 muertes y 905,56 esperadas con la SULT. Prueba $\theta=1$ con $(D-\sum e^S)/\sqrt{\sum e^S}$ y da el intervalo del 95 % para $\theta$.

**Pista.** Bajo $\theta=1$, $D$ es Poisson con media $\sum e^S$, casi normal.

**Solución.** $z=27{,}44/30{,}09=0{,}91$, $p=0{,}36$: no se rechaza. El error estándar de $\hat\theta=1{,}0303$ es $1{,}0303/\sqrt{933}=0{,}0337$ y el intervalo va de $0{,}964$ a $1{,}096$.

**Ejercicio 15.3** ★★☆. Demuestra que, si las $D_x$ son Poisson independientes de medias $E_x\mu_x$, el total $\sum D_x$ es Poisson de media $\sum E_x\mu_x$, y úsalo para justificar la prueba de las desviaciones acumuladas.

**Pista.** La generadora de probabilidad de una Poisson es $E[s^D]=\exp(\lambda(s-1))$.

**Solución.** Por independencia, $E[s^{\sum D_x}]=\prod_x\exp(\lambda_x(s-1))=\exp\bigl((\sum\lambda_x)(s-1)\bigr)$, la generadora de una Poisson de media $\sum\lambda_x$. Así $\sum D_x$ tiene varianza igual a su media y $(\sum d_x-\sum\hat e_x)/\sqrt{\sum\hat e_x}$ es casi normal estándar.

**Ejercicio 15.4** ★★☆. Gradúa los datos $u=(1,3,2)$ con pesos 1, $z=1$ y $\lambda=1$, y comprueba que $\sum y_i=\sum u_i$.

**Pista.** Con $z=1$, $K^{\top}K=\begin{pmatrix}1&-1&0\\-1&2&-1\\0&-1&1\end{pmatrix}$.

**Solución.** $W+\lambda K^{\top}K$ da $2y_1-y_2=1$, $-y_1+3y_2-y_3=3$ y $-y_2+2y_3=2$. Resulta $y_2=2{,}25$, $y_1=1{,}625$ y $y_3=2{,}125$, con suma $6=1+3+2$, como dice el teorema [Teorema 15.3](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html#mact15-wh). La graduación aplana el pico.

**Ejercicio 15.5** ★★☆. Una graduación tiene 29 desviaciones positivas, 32 negativas y 35 rachas. Calcula las rachas esperadas, el estadístico $z$ y el valor $p$.

**Pista.** $E[R]=2n_+n_-/n+1$ y $\operatorname{Var}(R)=2n_+n_-(2n_+n_--n)/(n^2(n-1))$.

**Solución.** $E[R]=2\cdot29\cdot32/61+1=31{,}43$ y $\operatorname{Var}(R)=14{,}92$ (desviación estándar $3{,}86$). Entonces $z=(35-31{,}43)/3{,}86=0{,}92$ y $p=0{,}355$: no se rechaza.

**Ejercicio 15.6** ★★★. Demuestra que el estimador de máxima verosimilitud de Gompertz, $\mu_x=\exp(\beta_0+\beta_1t_x)$, cumple $\sum(d_x-E_x\hat\mu_x)=0$. ¿Se cumple para Makeham?

**Pista.** Deriva la log-verosimilitud respecto de $\beta_0$.

**Solución.** $\partial\ell/\partial\beta_0=\sum(d_x-E_xe^{\beta_0+\beta_1t_x})=\sum(d_x-E_x\mu_x)$, que se anula en el máximo. Para Makeham la derivada es $\sum(d_x/\mu_x-E_x)e^{\beta_0+\beta_1t_x}$, que no es esa suma. Pero el total sí se conserva mientras $A$ sea un parámetro libre con óptimo interior ($A>0$): la ecuación de puntuación en $A$ es $\sum(d_x/\mu_x-E_x)=0$, y restarla de la de $\beta_0$ da $\sum(d_x-E_x\mu_x)=0$ exacto, de modo que el A/E vale 1 por construcción (con estos datos, $1{,}0000$). Si el óptimo cae en la frontera, $A=0$, no hay garantía.

**Ejercicio 15.7** ★★★. Un asegurador quiere el múltiplo de su tabla a $\pm5\,\%$ del verdadero con 95 % de probabilidad. ¿Cuántas muertes necesita? Usa que el error relativo de $\hat\theta$ es $1/\sqrt D$.

**Pista.** $1{,}96/\sqrt D\le0{,}05$.

**Solución.** $\sqrt D\ge39{,}2$, de donde $D\ge1\,537$. Con 933 se cubre el $61\,\%$: el error de $\hat\theta$ es $1{,}96/\sqrt{933}=6{,}4\,\%$.

## Con la IA

### Prompt para la IA: Gradúa mis tasas y dime si la graduación es buena

```
Te paso, por edad, la exposición central y las defunciones de mi cartera y la tabla estándar que uso. Gradúa por Whittaker-Henderson de Poisson (eligiendo $\lambda$ con el AIC) y por Gompertz-Makeham, aplica chi cuadrado, signos, rachas y acumuladas, y dime cuál elegirías. Estima además un múltiplo de mi tabla con su error estándar. Dame el código en Python.
```

### Prompt para la IA: Explícame por qué un $\chi^2$ bueno no basta

```
Con una analogía y sin fórmulas, explica por qué una graduación puede quedar siempre un poco por debajo de lo observado y aun así tener un $\chi^2$ excelente. Termina con una pregunta para que yo verifique si entendí.
```

## La idea clave

La tasa bruta $d_x/E_x$ es el estimador de máxima verosimilitud de Poisson, con error relativo $1/\sqrt d$ (71 % a los 40 años, 21 % a los 60). Whittaker-Henderson minimiza $F+\lambda S$, resuelve $(W+\lambda K^{\top}K)y=Wu$ y, con $z=2$ y $\lambda=10^5$, gasta $3{,}17$ parámetros. Gompertz-Makeham da $A=1{,}98\cdot10^{-4}$, $B=2{,}90\cdot10^{-6}$ y $c=1{,}1235$. Cinco pruebas juzgan una graduación y ninguna basta sola. Respecto de la SULT, $\hat\theta=1{,}0303$ con error estándar $0{,}034$: 1 y 1,08 caben, y la diferencia es ruido de Poisson.

*Graduar es pagar un poco de ajuste a cambio de suavidad, y las pruebas de bondad dicen si el precio fue justo.*

## Pruébate

### Pruébate

- **¿Por qué las tasas brutas saltan de una edad a otra?**
  Respuesta: Porque cada una es $d/E$ con pocas muertes: su error relativo es $1/\sqrt d$ y la mortalidad real es suave.
- **¿Cuánto vale la varianza del estimador de máxima verosimilitud de $\mu_x$?**
  Respuesta: $\mu/E$; $\hat\mu=D/E$ es insesgado y alcanza la cota de Cramér-Rao.
- **¿Qué dos metas compiten en Whittaker-Henderson?**
  Respuesta: El ajuste $\sum w(y-u)^2$ y la suavidad $\sum(\Delta^zy)^2$; $\lambda$ es el precio de la suavidad.
- **¿Qué son los parámetros efectivos?**
  Respuesta: La traza de la matriz sombrero $H$: vale $n$ si $\lambda=0$ y tiende a $z$ si $\lambda\to\infty$.
- **¿Por qué un $\chi^2$ bueno no basta?**
  Respuesta: Mide el tamaño de los errores y no su signo ni su orden: lo demás lo ven los signos, las rachas y las acumuladas.
- **¿Qué estima el A/E como múltiplo de una tabla estándar?**
  Respuesta: $\hat\theta=D/\sum e^S=1{,}0303$, con error estándar $\hat\theta/\sqrt D=0{,}034$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué relación tiene el AIC con la divergencia de Kullback-Leibler, y en qué se diferencia del BIC (*Bayesian information criterion*, criterio de información bayesiano)?
   Pista: busca «AIC BIC Kullback-Leibler».
2. ¿Cómo se declara el *offset* en un modelo de Poisson de `statsmodels` o de `glm` en R, y qué cambia en las estimaciones si en su lugar se incluye el logaritmo de la exposición como una variable más con coeficiente libre?
   Pista: busca «Poisson regression offset exposure».
3. ¿Qué describe la fórmula de Heligman-Pollard que Gompertz-Makeham no?
   Pista: busca «Heligman Pollard mortality».
4. ¿Qué interpretación bayesiana tiene la penalización de Whittaker-Henderson?
   Pista: busca «Whittaker smoother Bayesian prior».

## Para saber más

### Para saber más

- [Gompertz–Makeham law of mortality](https://en.wikipedia.org/wiki/Gompertz%E2%80%93Makeham_law_of_mortality) · la ley de las fórmulas GM, en inglés
- [Tablas de la Society of Actuaries](https://mort.soa.org/) · el repositorio público de tablas, con la SULT, en inglés
- [MortalityLaws](https://cran.r-project.org/package=MortalityLaws) · paquete de R que ajusta leyes de mortalidad, en inglés
- [Eilers y Marx: Flexible smoothing with B-splines and penalties](https://projecteuclid.org/euclid.ss/1038425655) · Statistical Science 11 (1996): el P-spline
- [Dickson, Hardy y Waters: Actuarial Mathematics for Life Contingent Risks](https://openlibrary.org/works/OL20746120W) · Cambridge University Press: la estimación de modelos de supervivencia
