---
titulo: "Contingencias simples y compuestas"
curso: "Matemática actuarial"
posicion: "Capítulo 13 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Contingencias simples y compuestas

*Emilia Tobar tiene 35 años y su pareja, Esteban Lugo, 38. ¿Cuál de los dos morirá primero? No hay certeza, pero sí una probabilidad exacta: **41,49 %** de que sea Emilia, a pesar de que es la más joven, y 58,51 % de que sea Esteban. Con sus padres, Alicia (60) y Ramón (65), el reparto es 35,91 % y 64,09 %. Esa pregunta, «quién muere antes», es una **contingencia**, y vale dinero: un seguro que paga 100 000 dólares a Esteban si Emilia muere antes que él cuesta **5 934,12 dólares** de una vez, o 328,03 al año mientras los dos vivan. El capítulo calcula estas probabilidades como una integral de la densidad de una vida por la supervivencia de la otra, las recorta a un plazo cierto, las resuelve con la fórmula exacta de Gompertz, $c^x/(c^x+c^y)$, y su corrección de Makeham, las extiende a un orden de tres muertes (Emilia, Esteban y Ramón) y les pone precio, prima anual y reserva.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 12](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html) trató los grupos de vidas por dos de sus eventos: que **todos vivan** (vida conjunta, ${}_tp_{xy}={}_tp_x\,{}_tp_y$) y que **alguien viva** (último sobreviviente). Ninguno de los dos dice *cuál* de las personas muere primero, y esa es justamente la información que decide un pago cuando un seguro o una pensión dependen del orden: la pensión de viudez se paga solo si el cónyuge sobrevive, el seguro de pareja solo si muere la persona asegurada antes que la otra. Aquí se calcula ese orden. Se usa lo mismo que en todo el curso: la SULT (*Standard Ultimate Life Table*, la tabla de vida última estándar de la Society of Actuaries del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)), la tasa técnica de 5 % y **vidas independientes**, y una sola herramienta, la integral de una densidad por una supervivencia. De la integral sale todo: la probabilidad, el recorte a un plazo, la fórmula con Gompertz y Makeham, los órdenes de tres muertes y el precio de los seguros.

> **Imagínalo así.** Dos corredores salen a la vez, pero no corren hacia una meta sino hacia un abismo: cada uno cae en un instante al azar, y de los dos cae primero el más «frágil». Para saber la probabilidad de que el corredor $x$ caiga primero no hace falta mirar todas las parejas de instantes: basta preguntar, para cada instante $t$, cuál es la probabilidad de que $x$ caiga **justo en $t$** y de que $y$ **todavía esté en pie** en ese $t$, y sumar sobre todos los $t$. Ese «justo en $t$, mientras el otro sigue» es toda la contingencia.

**Observación 13.1** (El caso de Emilia). **Emilia Tobar** (35 años el 1-3-2028, ya en Seguros Ejemplo) y su pareja **Esteban Lugo** (38) son la pareja de este capítulo; **Alicia Tobar** (60) y **Ramón Tobar** (65), los padres de Emilia, son la pareja de los laboratorios de la parte 4. Para la contingencia de tres muertes (sección «Contingencias compuestas») faltaría **Lara**, la hija, que en 2028 tiene 9 años; pero la tabla publicada de la SULT empieza a los 20 años y aquí no se extrapola (el [cap. 14](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html) sí la extiende hacia abajo, como supuesto de su ejemplo), de modo que este ejemplo usa a **Emilia, Esteban y Ramón**. Todo es independiente y en dólares. En el [cap. 12](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html) se calculó que la renta de vida conjunta de Emilia y Esteban vale $\ddot a_{35:38}=18{,}090002$; esa misma cifra sirve aquí para repartir en primas anuales el precio de un seguro.

> **En la práctica.** **Dónde vive esto.** Los seguros de pareja del tipo *second-to-die* o de segunda muerte (muy usados para pagar los impuestos de una sucesión) y los seguros «si una persona muere antes que otra» se calculan con estas integrales. Las pensiones de sobreviviente ([cap. 14](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html) y [cap. 19](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html)) dependen de la probabilidad de que el afiliado muera antes que el cónyuge. Las plataformas de modelación actuarial (Prophet de FIS, AXIS de Moody's, MG-ALFA de Milliman, RAFM) y las bibliotecas como `lifecontingencies` en R calculan estas probabilidades con la misma integral, y las simulaciones con *model points* (pólizas representativas que resumen grupos de pólizas parecidas, [cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html)) las sortean año a año cuando el producto tiene reglas demasiado complejas para una fórmula.

## Contingencia simple: probabilidad de que x muera antes que y

Sean $(x)$ e $(y)$ dos personas con vidas futuras independientes $T_x$ y $T_y$ (cap. 4). Como las vidas son continuas, nunca mueren en el mismo instante: $P(T_x=T_y)=0$. Una **contingencia** (*contingency*) es un evento que depende del orden en que ocurren las muertes; la más simple es «$(x)$ muere antes que $(y)$».

**Definición 13.2** (contingencia simple). La **probabilidad de que $(x)$ muera antes que $(y)$** (*probability that $(x)$ dies before $(y)$*) es

$$
q^{1}_{xy}=P(T_x<T_y),\tag{13.1}
$$

donde el «1» sobre la $x$ marca quién debe morir primero. Con **término cierto** (*term certain*, un plazo fijo) de $n$ años, ${}_nq^{1}_{xy}=P(T_x<T_y,\;T_x\le n)$: $(x)$ muere antes que $(y)$ y dentro de $n$ años.

**Teorema 13.3** (la contingencia es una integral). Con $T_x$ y $T_y$ independientes,

$$
q^{1}_{xy}=\int_0^\infty{}_tp_x\,\mu_{x+t}\;{}_tp_y\,dt=\int_0^\infty{}_tp_{xy}\,\mu_{x+t}\,dt .\tag{13.2}
$$

**Demostración · [Teorema 13.3](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-integral).** La densidad de $T_x$ en $t$ es ${}_tp_x\mu_{x+t}$ (cap. 4). Se condiciona en $T_x=t$: entonces $T_x<T_y$ equivale a $T_y>t$, que por independencia tiene probabilidad ${}_tp_y$. La ley de la probabilidad total, en su forma continua, da

$$
P(T_x<T_y)=\int_0^\infty P(T_y>t\mid T_x=t)\,f_{T_x}(t)\,dt=\int_0^\infty{}_tp_y\,{}_tp_x\,\mu_{x+t}\,dt .
$$

El segundo igual usa ${}_tp_x{}_tp_y={}_tp_{xy}$ (cap. 12). Con término cierto, la integral se corta en $n$: ${}_nq^1_{xy}=\int_0^n{}_tp_{xy}\mu_{x+t}\,dt$. $\blacksquare$

∎

La integral tiene tres factores, y son los del diagrama: que $(x)$ **sobreviva hasta $t$**, que **muera justo en $t$** (la fuerza $\mu_{x+t}$) y que $(y)$ **siga vivo** en ese $t$. La SULT termina en 120 años; la integral se corta ahí, y lo que queda es un residuo despreciable.

*Diagrama: **De la contingencia a la integral.** Se toma la densidad de la muerte de $x$ en $t$, se multiplica por la supervivencia de $y$ en $t$ y se suma sobre todos los $t$. Debajo, el integrando de Emilia y Esteban en $t=10$ años, con sus tres factores, y la suma, $0{,}414880$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-1))

La probabilidad opuesta sale con el papel de las dos personas cambiado, y juntas agotan todos los casos.

**Proposición 13.4** (alguien muere primero). $q^1_{xy}+q^1_{yx}=1$.

**Demostración · [Proposición 13.4](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-suma).** Se suman las dos integrales: $\int_0^\infty{}_tp_{xy}(\mu_{x+t}+\mu_{y+t})\,dt$. La suma de las fuerzas es la fuerza de la vida conjunta, $\mu_{xy}(t)=\mu_{x+t}+\mu_{y+t}$ (cap. 12), y ${}_tp_{xy}\mu_{xy}(t)=-\frac{d}{dt}{}_tp_{xy}$. Entonces la integral es ${}_0p_{xy}-{}_\infty p_{xy}=1-0=1$. $\blacksquare$

∎

Con la SULT, **Emilia (35) y Esteban (38)**: $q^1_{xy}=0{,}414880$ y $q^1_{yx}=0{,}585120$. Con **Alicia (60) y Ramón (65)**: $0{,}359122$ y $0{,}640878$. Dos observaciones. Primera: quien es mayor tiene ventaja de morir primero, pero la ventaja es modesta: tres años de diferencia son 8,5 puntos de probabilidad, porque las vidas futuras tienen mucha dispersión (la desviación de $T_{35}$ es 11,15 años, cap. 4) y tres años son poco frente a ella. Segunda: con la misma edad, el reparto es exactamente 50 % y 50 %, por simetría.

*Diagrama: **El plano $(T_x,T_y)$.** Cada punto es un par de vidas futuras posibles de Emilia (horizontal) y de Esteban (vertical); las curvas son niveles de la densidad conjunta. La diagonal $T_x=T_y$ separa la región en que Emilia muere primero (por encima, 41,49 %) de aquella en que muere primero Esteban (por debajo, 58,51 %).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-2))

> **Laboratorio interactivo: Mueve las edades de dos personas y mira la probabilidad de que cada una muera primero**
>
> Con las edades de $x$ y de $y$ (de 20 a 100 años), el laboratorio integra con la fórmula de Makeham de la SULT, en el navegador, la densidad de cada persona por la supervivencia de la otra. A la izquierda dibuja, año a año, lo que ya pasó: la probabilidad acumulada de que $x$ haya muerto primero, la de que haya muerto primero $y$ y la de que los dos vivan, apiladas hasta sumar 1. A la derecha, las dos probabilidades finales con la marca de la fórmula de Gompertz. Tres botones fijan los casos del capítulo: Emilia y Esteban, Alicia y Ramón, y dos personas de 40 años. ¿Cuánto vale la probabilidad de que muera primero la mayor cuando la diferencia es de 3 años? ¿Y de 25 años? ¿Qué pasa con las áreas apiladas cuando las dos edades suben? ¿Por qué, con edades iguales, no hay ventaja?
>
> Tabla SULT (fórmula de Makeham), vidas independientes. A la izquierda, hasta cada año t: el área de abajo es la probabilidad de que x ya haya muerto primero, la del medio la de que y ya haya muerto primero y el resto la de que los dos vivan. Con los años solo quedan las dos primeras. A la derecha, el reparto final: es la integral de la densidad de una vida por la supervivencia de la otra.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-lab-1

*Diagrama: **Lo que ha pasado al cabo de $t$ años.** Para Emilia y Esteban (izquierda) y para Alicia y Ramón (derecha): el área azul es la probabilidad de que $x$ ya haya muerto primero; la verde, la de que $y$ ya haya muerto primero; la gris, la de que ambos vivan. En cada pareja, el reparto final de las dos primeras áreas es el de la contingencia simple.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-3))

## Contingencias simples de grado n y con término cierto

Dos extensiones naturales de la contingencia simple: ponerle un **plazo** y sumarle **más vidas**. Se tratan por separado. Para no confundir las letras, el plazo se llama $n$ (años) y el **grado** (*degree*, el número de vidas que intervienen) se llama $r$; el temario lo nombra «grado $n$».

**Término cierto.** Cuando el seguro o la pensión solo cubre los próximos $n$ años, interesa ${}_nq^1_{xy}$, la contingencia recortada. Las dos personas pueden tener tres destinos dentro del plazo: que $x$ muera primero, que $y$ muera primero, o que ambas sigan vivas. Esos tres eventos son excluyentes y lo agotan todo.

**Proposición 13.5** (el reparto con término cierto). Para $n\ge0$:

1. ${}_nq^{1}_{xy}+{}_nq^{1}_{yx}+{}_np_{xy}=1$.
2. Si ${}_nq^{\ 2}_{xy}=P(T_x<T_y\le n)$ es la probabilidad de que $x$ muera primero y $y$ muera segundo, ambos dentro del plazo, entonces ${}_nq^{\ 2}_{xy}={}_nq_y-{}_nq^{1}_{yx}$.

**Demostración · [Proposición 13.5](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-plazo).** (1) Los eventos «$T_x<T_y$ y $T_x\le n$», «$T_y<T_x$ y $T_y\le n$» y «$T_x>n$ y $T_y>n$» son excluyentes (el primero y el segundo no pueden ocurrir a la vez, y el tercero niega que alguien muera en $n$ años) y exhaustivos: si alguien muere dentro de $n$ años, muere primero el que muere antes; si nadie, ambos pasan de $n$. La probabilidad del tercero es ${}_np_x{}_np_y={}_np_{xy}$. (2) El evento «$y$ muere dentro de $n$ años» se parte en «$y$ muere antes que $x$» (probabilidad ${}_nq^1_{yx}$) y «$x$ muere antes que $y$, y $y$ muere dentro de $n$ años», que es $T_x<T_y\le n$. Restando, sale la fórmula. $\blacksquare$

∎

Para Emilia y Esteban, el plazo de 20 años de la temporal: ${}_{20}q^1_{xy}=0{,}016992$ (Emilia muere primero y antes de los 55), ${}_{20}q^1_{yx}=0{,}022308$ y ${}_{20}p_{xy}=0{,}960700$; suman 1. La segunda contingencia, que Emilia muera primero y Esteban también dentro de los 20 años, es ${}_{20}q^{\ 2}_{xy}=0{,}022505-0{,}022308=0{,}000197$: casi nunca ocurre, y por eso la temporal «paga una vez» y no dos.

| plazo $n$ | ${}_nq^1_{xy}$ Emilia primero | ${}_nq^1_{yx}$ Esteban primero | ${}_np_{xy}$ ambos vivos |
|---|---|---|---|
| 5 | $0{,}002192$ | $0{,}002651$ | $0{,}995157$ |
| 10 | $0{,}005235$ | $0{,}006514$ | $0{,}988252$ |
| 20 | $0{,}016992$ | $0{,}022308$ | $0{,}960700$ |
| 30 | $0{,}048324$ | $0{,}065941$ | $0{,}885734$ |
| 40 | $0{,}130082$ | $0{,}181300$ | $0{,}688618$ |
| sin plazo | $0{,}414880$ | $0{,}585120$ | $0$ |

La tabla dice algo que la intuición suele negar: en 20 años solo ocurre el **4 %** de la contingencia total de Emilia ($0{,}016992/0{,}414880$). Dos personas jóvenes casi nunca se mueren pronto; la contingencia se resuelve cuando las dos son mayores. Con Alicia y Ramón, que ya están en la zona de mayor mortalidad, 20 años cubren el 49 % de la de Alicia ($0{,}177653/0{,}359122$) y el 49 % de la de Ramón ($0{,}315864/0{,}640878$).

*Diagrama: **Término cierto.** Probabilidad de que cada persona muera primero dentro de $n$ años, para Emilia y Esteban (izquierda) y para Alicia y Ramón (derecha). Las rayas finas son los totales sin plazo. A los 20 años (línea naranja), Emilia primero vale 1,70 % y Esteban primero 2,23 %; para sus padres, 17,77 % y 31,59 %.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-5))

> **Laboratorio interactivo: Término cierto: limita la contingencia a n años y mira cómo cambia la probabilidad**
>
> Con el deslizador del plazo $n$ (de 1 a 60 años) y las edades de $x$ y de $y$, el laboratorio calcula ${}_nq^1_{xy}$, ${}_nq^1_{yx}$ y ${}_np_{xy}$ y los dibuja apilados hasta sumar 1, con la línea del plazo. A la derecha, qué fracción del total de cada contingencia cabe en el plazo. Los botones fijan Emilia y Esteban a 20 años y Alicia y Ramón a 20 años. ¿Cuánto vale ${}_{20}q^1_{xy}$ para Emilia y Esteban, y qué fracción de $q^1_{xy}$ es? ¿A qué plazo llega la contingencia de Alicia a la mitad de su total? ¿Qué le pasa a ${}_np_{xy}$ cuando $n$ crece, y por qué las dos primeras áreas se quedan con todo?
>
> El término cierto recorta la integral en n años. Con n = 0 no hay probabilidad alguna; cuando n crece, las dos primeras áreas tienden a los totales del laboratorio anterior y la tercera, a cero. A la derecha, qué parte del total de cada contingencia cabe en el plazo: para vidas jóvenes, casi todo ocurre después.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-lab-2

**Grado $r$.** Con más de dos personas, la pregunta natural es «quién muere primero de las $r$». Se generaliza la integral: para las vidas independientes $(x_1),\dots,(x_r)$,

$$
q^{1}_{x_1x_2\cdots x_r}=P\bigl(T_{x_1}<T_{x_j}\ \text{para todo }j\neq1\bigr)=\int_0^\infty{}_tp_{x_1x_2\cdots x_r}\,\mu_{x_1+t}\,dt,\tag{13.3}
$$

con ${}_tp_{x_1\cdots x_r}$ la supervivencia conjunta de todos (producto de las supervivencias). Las $r$ contingencias, una por persona, suman 1 por el mismo argumento de [Proposición 13.4](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-suma): la suma de las fuerzas es $\mu_{x_1\cdots x_r}$ y su integral contra la supervivencia conjunta da 1. Con las tres personas de este capítulo, el primer fallecimiento es el de Ramón con probabilidad $0{,}923594$; el de Emilia, $0{,}032416$, y el de Esteban, $0{,}043990$ (suman 1). El grado 2 es el caso del [cap. 12](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html) visto contra el reloj: la *primera* muerte de un grupo es la que ese capítulo trató por vida conjunta; aquí se pregunta además *de quién*.

## Cálculo con las leyes de Gompertz y Makeham

La integral [(13.2)](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#eq:mact13-integral) se calcula con un método numérico, y de hecho eso hacen los laboratorios y la práctica. Pero la ley de mortalidad de la SULT, la de Makeham ([cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html)), la deja en forma casi cerrada. Primero el caso más simple, el de **Gompertz** $\mu_x=Bc^x$ (Makeham sin el término constante $A$).

**Teorema 13.6** (Gompertz: la contingencia solo depende de las edades). Si $\mu_x=Bc^x$ para ambas personas, entonces

$$
q^{1}_{xy}=\frac{c^x}{c^x+c^y}=\frac{1}{1+c^{\,y-x}} ,\tag{13.4}
$$

que depende solo de la diferencia de edades $y-x$.

**Demostración · [Teorema 13.6](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-gompertz).** Con Gompertz, ${}_tp_x=\exp\!\bigl(-Bc^x(c^t-1)/\ln c\bigr)$ y lo mismo para $y$, de modo que

$$
{}_tp_{xy}=\exp\!\Bigl(-\frac{B(c^x+c^y)}{\ln c}\,(c^t-1)\Bigr),\qquad \mu_{x+t}=Bc^x c^t .
$$

Se hace el cambio de variable $u=B(c^x+c^y)(c^t-1)/\ln c$, que crece de $0$ a $\infty$ y cuyo diferencial es $du=B(c^x+c^y)c^t\,dt$. Entonces ${}_tp_{xy}\mu_{x+t}\,dt=e^{-u}\,\dfrac{Bc^xc^t\,dt}{1}=e^{-u}\,\dfrac{c^x}{c^x+c^y}\,du$, y

$$
q^1_{xy}=\frac{c^x}{c^x+c^y}\int_0^\infty e^{-u}\,du=\frac{c^x}{c^x+c^y}. \qquad\blacksquare
$$

∎

Es un resultado muy limpio: con Gompertz, el reparto de la primera muerte es una **función logística** de la diferencia de edades, y con $c=1{,}124$ cada año de diferencia multiplica por $1{,}124$ la razón entre las probabilidades de morir primero. Con tres años (Emilia y Esteban), $1/(1+1{,}124^3)=0{,}413217$; con cinco (Alicia y Ramón), $1/(1+1{,}124^5)=0{,}357905$; con diez, $0{,}237047$. Con término cierto, la misma sustitución da ${}_nq^1_{xy}=\frac{c^x}{c^x+c^y}\,{}_nq_{xy}$: el reparto es el mismo en cada plazo, y solo cambia cuánta probabilidad total entra en él.

La SULT no es Gompertz, tiene el término $A=0{,}00022$ que no depende de la edad (el riesgo de accidente o enfermedad que alcanza a cualquiera). Para Makeham la fórmula sigue siendo casi cerrada.

**Teorema 13.7** (Makeham: la corrección con la vida conjunta esperada). Si $\mu_x=A+Bc^x$ para ambas personas,

$$
q^{1}_{xy}=\frac{c^x}{c^x+c^y}+A\,\frac{c^y-c^x}{c^x+c^y}\;\mathring e_{xy},\qquad \mathring e_{xy}=\int_0^\infty{}_tp_{xy}\,dt .\tag{13.5}
$$

**Demostración · [Teorema 13.7](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-makeham).** La fuerza de $x$ en el tiempo $t$ es $A+Bc^{x+t}$ y la de la vida conjunta, $\mu_{xy}(t)=2A+B(c^x+c^y)c^t$. Se escribe la primera como una proporción de la segunda más un resto:

$$
\mu_{x+t}=\frac{c^x}{c^x+c^y}\,\mu_{xy}(t)+\Bigl(A-\frac{2Ac^x}{c^x+c^y}\Bigr)=\frac{c^x}{c^x+c^y}\,\mu_{xy}(t)+A\,\frac{c^y-c^x}{c^x+c^y}.
$$

Al multiplicar por ${}_tp_{xy}$ e integrar, el primer sumando da $\frac{c^x}{c^x+c^y}\int_0^\infty{}_tp_{xy}\mu_{xy}(t)\,dt=\frac{c^x}{c^x+c^y}\cdot1$, porque ${}_tp_{xy}\mu_{xy}(t)$ es la densidad del primer fallecimiento y suma 1; el segundo da $A\frac{c^y-c^x}{c^x+c^y}\int_0^\infty{}_tp_{xy}\,dt$. $\blacksquare$

∎

Con la SULT, para Emilia y Esteban, $\mathring e_{35:38}=43{,}5584$ años de vida conjunta esperada, el coeficiente $A(c^{38}-c^{35})/(c^{35}+c^{38})$ vale $3{,}818\cdot10^{-5}$, y

$$
0{,}413217+3{,}818\cdot10^{-5}\cdot43{,}5584=0{,}413217+0{,}001663=0{,}414880 .
$$

Es exactamente la integral numérica. La corrección es positiva porque $x$ es el más joven ($c^x<c^y$): el término $A$ es un riesgo igual para los dos, y un riesgo igual acerca el reparto a 50 %, de modo que sube la probabilidad del más joven (y bajaría la del mayor, con corrección negativa). Para Alicia y Ramón: $0{,}357905+0{,}001217=0{,}359122$. La corrección es de una milésima: **la fórmula de Gompertz sirve como aproximación para la contingencia, aunque la tabla sea de Makeham**. Con término cierto, la misma demostración da ${}_nq^1_{xy}=\frac{c^x}{c^x+c^y}\,{}_nq_{xy}+A\frac{c^y-c^x}{c^x+c^y}\int_0^n{}_tp_{xy}\,dt$; en 20 años, $0{,}016240+0{,}000753=0{,}016992$.

*Diagrama: **Gompertz frente a Makeham.** Probabilidad de que $x$ muera antes que $y$ según la edad de $y$, para $x$ de 35 años (izquierda) y de 60 (derecha). La curva azul es la integral exacta de la SULT; la naranja discontinua, $c^x/(c^x+c^y)$. En $y=38$ valen 41,49 % y 41,32 %; en $y=65$, 35,91 % y 35,79 %.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-4))

Una consecuencia práctica: una pareja se reemplaza por dos vidas iguales («edad equivalente», cap. 12). El teorema muestra por qué en la contingencia eso funciona: solo la diferencia $y-x$ importa en la parte Gompertz, y la corrección de Makeham es pequeña.

La misma estructura sirve para **simular**. Una vida de Makeham es el **menor de dos tiempos independientes**: una exponencial de intensidad $A$ (la parte constante de la fuerza) y una de Gompertz. Como las fuerzas se suman, sus supervivencias se multiplican, y el menor de dos tiempos independientes tiene la supervivencia producto. Con dos uniformes $U_1,U_2$ independientes,

$$
T_x=\min\Bigl(-\frac{\ln U_1}{A},\ \frac{1}{\ln c}\ln\Bigl(1-\frac{\ln c\,\ln U_2}{Bc^x}\Bigr)\Bigr).\tag{13.6}
$$

Es el generador del laboratorio 3 y de la práctica.

## Contingencias compuestas: un orden de varias muertes

Una **contingencia compuesta** (*compound contingency*) es un evento que fija el **orden completo** de varias muertes: «primero muere $x$, después $y$, después $z$». Con tres vidas hay seis órdenes posibles; con $r$ vidas, $r!$.

**Teorema 13.8** (un orden de tres muertes). Con $T_x$, $T_y$ y $T_z$ independientes,

$$
P(T_x<T_y<T_z)=\int_0^\infty{}_tp_y\,\mu_{y+t}\;{}_tq_x\;{}_tp_z\,dt .\tag{13.7}
$$

**Demostración · [Teorema 13.8](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-orden).** Se condiciona en el instante $T_y=t$ de la muerte **del medio**, cuya densidad es ${}_tp_y\mu_{y+t}$. En ese instante el orden exige dos cosas: que $x$ ya haya muerto ($T_x<t$, con probabilidad ${}_tq_x=1-{}_tp_x$) y que $z$ todavía viva ($T_z>t$, con probabilidad ${}_tp_z$). Por independencia, las tres se multiplican, y la ley de la probabilidad total (como en [Teorema 13.3](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-integral)) da la integral. $\blacksquare$

∎

La clave está en la persona del medio: es la única que se trata con «densidad». La primera se vuelve «ya murió» y la última, «todavía vive», y los seis órdenes se calculan con una integral simple cada uno. Para $r$ vidas el mismo argumento exige $r-2$ integrales anidadas, y por eso en la práctica se simula.

*Diagrama: **Las tres vidas en un instante $t$.** Para el orden Ramón, Esteban, Emilia en $t=25$ años: Ramón ya murió (${}_{25}q_{65}=0{,}5576$), Esteban muere en $t$ (densidad ${}_{25}p_{38}\mu_{63}=0{,}004307$) y Emilia sigue viva (${}_{25}p_{35}=0{,}9706$); el producto vale $0{,}002331$. La integral suma ese producto sobre todos los $t$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-7))

**Los tres del caso.** Lara tiene 9 años y la tabla publicada empieza a los 20 (aquí no se extrapola), así que la contingencia compuesta usa a **Emilia (35), Esteban (38) y Ramón (65)**. Los seis órdenes y sus probabilidades, calculados con [(13.7)](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#eq:mact13-orden):

| orden de las muertes | probabilidad |
|---|---|
| Ramón, Esteban, Emilia | $0{,}541130$ |
| Ramón, Emilia, Esteban | $0{,}382465$ |
| Esteban, Ramón, Emilia | $0{,}042634$ |
| Emilia, Ramón, Esteban | $0{,}031037$ |
| Emilia, Esteban, Ramón | $0{,}001379$ |
| Esteban, Emilia, Ramón | $0{,}001356$ |
| **suma** | 1 (salvo redondeo) |

Casi todo está en los dos primeros: 92,36 % de que **Ramón muera primero**, y después el desempate entre Esteban y Emilia, donde pesa que Esteban sea mayor. Un contraste: la probabilidad de que mueran en el orden de edad creciente, Emilia, Esteban y Ramón, es de 0,14 %. Ramón casi nunca es el último (0,27 %); Emilia es la última con 58,4 % y Esteban con 41,4 %, y los órdenes «raros» solo aparecen con probabilidad de uno por mil. La contingencia compuesta incluye la simple como caso particular: «$x$ muere antes que $y$ y $y$ muere dentro de $n$ años» es ${}_nq^{\ 2}_{xy}$, del apartado anterior.

*Diagrama: **El árbol de los órdenes.** A la izquierda, quién muere primero entre Emilia (3,24 %), Esteban (4,40 %) y Ramón (92,36 %). A la derecha, los seis órdenes completos con su probabilidad. Las dos hojas de cada rama suman la probabilidad de esa primera muerte.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-6))

> **Laboratorio interactivo: Contingencia compuesta: elige un orden de tres muertes y mira su probabilidad junto a una simulación con semilla**
>
> Con las edades de Emilia, Esteban y Ramón (35, 38 y 65 al empezar) y el orden de las tres muertes (seis opciones), el laboratorio calcula la integral del orden y la compara con una simulación: cada réplica sortea las tres edades de muerte como el menor de una exponencial y una Gompertz, con la semilla 2026 (mulberry32; «Otra semilla» la cambia) y anota el orden. A la izquierda, los seis órdenes con su probabilidad teórica y su frecuencia simulada; a la derecha, la frecuencia del orden elegido a medida que crecen las réplicas, con su banda del 95 %. ¿Con cuántas réplicas el orden Ramón, Esteban, Emilia queda a menos de un error estándar de su valor teórico? ¿Por qué el orden Esteban, Emilia, Ramón casi nunca aparece con $N=1\,000$? ¿Qué pasa con los seis órdenes si Ramón tiene 35 años?
>
> Cada réplica sortea las edades de muerte de las tres personas (SULT, vidas independientes; azar con semilla mulberry32) y anota en qué orden murieron. La teoría de cada orden es una integral: P(a muere antes que b y b antes que c) = ∫ (densidad de b en t) · (a ya murió en t) · (c vive en t) dt. Los seis órdenes suman 1.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-lab-3

## Seguros sobre contingencias: primas únicas, anuales y reservas

Un seguro sobre una contingencia paga solo si las muertes ocurren en cierto orden. La definición es el valor actual actuarial de la integral anterior, con el pago en el momento de la muerte.

**Definición 13.9** (seguro sobre una contingencia). El seguro que **paga 1 al morir $(x)$, solo si $(y)$ todavía vive**, tiene valor actual actuarial

$$
\bar A^{1}_{xy}=\int_0^\infty v^t\,{}_tp_{xy}\,\mu_{x+t}\,dt ,\tag{13.8}
$$

y el que **paga 1 al morir $(y)$, solo si $(x)$ ya murió** es $\bar A^{\ 2}_{xy}=\int_0^\infty v^t\,{}_tp_y\,\mu_{y+t}\,{}_tq_x\,dt$. Con plazo cierto de $n$ años, las integrales se cortan en $n$.

Es la contingencia [(13.2)](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#eq:mact13-integral) con un factor de descuento $v^t$ delante. Las dos relaciones básicas con los seguros que ya se conocen:

**Proposición 13.10** (relaciones entre los seguros de dos vidas)

$$
\bar A_{xy}=\bar A^1_{xy}+\bar A^1_{yx},\qquad \bar A_x=\bar A^1_{xy}+\bar A^{\ 2}_{yx},\qquad \bar A_{\overline{xy}}=\bar A^{\ 2}_{xy}+\bar A^{\ 2}_{yx},
$$

con $\bar A_{xy}$ el seguro que paga al primer fallecimiento y $\bar A_{\overline{xy}}$ el que paga al segundo (el del último sobreviviente, cap. 12).

**Demostración · [Proposición 13.10](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-rel).** (1) El primer fallecimiento es el de $x$ (si $x$ muere antes) o el de $y$: $\bar A_{xy}=\int v^t{}_tp_{xy}(\mu_{x+t}+\mu_{y+t})\,dt$, que es la suma de las dos integrales. (2) La muerte de $x$ ocurre con $y$ vivo (primero) o con $y$ ya muerto (segundo): $\mu_{x+t}\,{}_tp_x=\mu_{x+t}\,{}_tp_x({}_tp_y+{}_tq_y)$, y se integra con $v^t$. (3) El segundo fallecimiento es el de $y$ si $x$ ya murió, o el de $x$ si $y$ ya murió. $\blacksquare$

∎

**El seguro de Emilia y Esteban.** Si Emilia muere antes que Esteban, él recibe 100 000 dólares en el momento de su muerte: $\bar A^1_{35:38}=0{,}059341$, es decir, **5 934,12 dólares** de prima única. Es mucho menos que el seguro de vida entera de Emilia, $\bar A_{35}=0{,}098910$ (9 891,03): paga solo en 41,49 % de los desenlaces, y la diferencia, 3 956,91, es el valor del caso en que Esteban ya murió. El otro sentido, que Esteban muera antes que Emilia, vale 8 264,15. Las dos suman $\bar A_{xy}=14\,198{,}27$, el seguro que paga al primer fallecimiento **en el momento de la muerte** (el 13 857,13 del [cap. 12](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html) es con pago al final del año; el cociente, 1,0246, es casi $i/\delta$); con la aproximación del [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html), $(i/\delta)A_{xy}=0{,}142007$, que difiere de la exacta en 0,02 %. El seguro «Esteban muere segundo» (Emilia ya murió) es $\bar A^{\ 2}_{xy}=\bar A_y-\bar A^1_{yx}=0{,}113309-0{,}082641=0{,}030668$ (3 066,77). El cuadro reúne los cuatro.

*Diagrama: **Cuatro seguros sobre dos vidas.** Por fila, la muerte de cada uno: Emilia vale 9 891,03 y Esteban 11 330,92. Por columna, el orden: el primer fallecimiento vale 14 198,27 y el último sobreviviente, 7 023,68. Cada celda es un seguro de 100 000 que paga solo en ese orden.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-10))

**Prima anual y reservas.** Se paga una prima nivelada $P$ al principio de cada año mientras ambos vivan (el contrato termina cuando muere el primero, porque ya se pagó o ya no hay nada que pagar). El principio de equivalencia (cap. 9) da

$$
P\;\ddot a_{xy}=\bar A^1_{xy}\quad\Longrightarrow\quad P=\frac{\bar A^1_{xy}}{\ddot a_{xy}} .\tag{13.9}
$$

Con $\ddot a_{35:38}=18{,}090002$ del cap. 12, $P=5\,934{,}12/18{,}090002=328{,}03$ dólares al año. Si el seguro solo cubre 20 años, el precio baja a 953,76 y la renta de vida conjunta a 12,947146, de modo que la prima anual es **73,67 dólares**. Para Alicia y Ramón: 15 138,75 de prima única, 1 223,45 al año ($\ddot a_{60:65}=12{,}373812$) y, a 20 años, 9 981,00 y 882,18. La tasa pesa mucho en un seguro vitalicio sobre una contingencia lejana: a 3, 4, 5 y 6 % la prima única de Emilia y Esteban es 12 189,61, 8 417,45, 5 934,12 y 4 274,71.

*Diagrama: **El precio, año a año.** A la izquierda, el valor actual de lo que se espera pagar cada año si Emilia muere antes que Esteban: suman 5 934,12. A la derecha, el valor actual de 1 dólar de prima cada año mientras ambos viven: suma $\ddot a_{xy}=18{,}090002$. El cociente de las dos sumas es la prima anual, 328,03 dólares.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-8))

Para la **reserva** (cap. 10) se usa el **método prospectivo** (*prospective method*: valor actual de lo que falta pagar menos el de lo que falta cobrar), siempre que ambos estén vivos al cumplirse $t$ años:

**Proposición 13.11** (reserva con ambos vivos). ${}_tV=100\,000\,\bar A^1_{x+t:\,y+t}-P\;\ddot a_{x+t:\,y+t}$, con ${}_0V=0$. Si $y$ muere primero, la póliza termina y no hay reserva; si $x$ muere primero, se paga el beneficio.

**Demostración · [Proposición 13.11](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-reserva).** La pérdida futura en $t$, dado que ambos viven, es el valor actual del beneficio menos el de las primas que faltan, y como el contrato es el mismo con las edades $x+t$ y $y+t$, su esperanza es la que dice la fórmula (el mismo argumento prospectivo del cap. 10). En $t=0$, ${}_0V=100\,000\bar A^1_{xy}-P\ddot a_{xy}=0$ por [(13.9)](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#eq:mact13-prima). $\blacksquare$

∎

Con el vitalicio de Emilia y Esteban, la reserva con ambos vivos sube de cero a 1 661,19 en el año 5, 3 700,71 en el 10, 9 095,67 en el 20 y 16 269,57 en el 30. En la temporal a 20 años, 180,75, 315,52 y 314,78 en los años 5, 10 y 15, 101,47 en el 19, y **cero** en el 20, cuando el contrato termina. Tiene una consecuencia: la reserva es la de la póliza vigente: si Esteban muere primero, el contrato termina sin pago y su reserva se libera para el resto de la cartera, que ya contaba con ello al fijar la prima.

*Diagrama: **La reserva con ambos vivos.** A la izquierda, el vitalicio sobre la contingencia: sube sin parar (16 269,57 en el año 30). A la derecha, el mismo seguro limitado a 20 años: sube a 315,52 en el año 10 y vuelve a cero al llegar al fin del plazo.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-diagrama-9))

> **Laboratorio interactivo: Seguro sobre una contingencia: mueve la tasa y mira la prima única de pagar solo si x muere antes que y**
>
> Con el deslizador de la tasa técnica $i$ (de 1 a 12 %) y las edades de $x$ y $y$, el laboratorio calcula, con la SULT, la prima única de un seguro de 100 000 que paga al morir $x$ si $y$ vive (o al morir $y$ si $x$ vive, o al morir $y$ si $x$ ya murió), a plazo de 20 años o de toda la vida. A la izquierda, la curva de la prima única según la tasa; a la derecha, el valor actual esperado del pago de cada año. La lectura da la renta $\ddot a_{xy}$, la prima anual y el control $\bar A^1_{xy}+\bar A^1_{yx}=\bar A_{xy}$. Con el botón del caso (Emilia y Esteban, 5 %), ¿cuánto vale la prima única? ¿Y la anual? ¿Qué pasa con el precio al bajar la tasa del 5 % al 3 %? ¿Por qué el seguro «paga al morir $y$ si $x$ ya murió» es mucho más barato que los otros?
>
> El pago llega en el momento de la muerte. La prima única es la integral de v^t·(supervivencia de ambos)·(fuerza de mortalidad de quien debe morir). La anual se paga mientras ambos viven, con la renta anticipada de vida conjunta ä_xy, y es la prima única dividida entre ella.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#13-lab-4

**Una contingencia compuesta con precio.** Se puede asegurar un orden completo. Por ejemplo, un seguro de 100 000 que paga **al morir Ramón, solo si el orden fue Emilia, Esteban, Ramón**, vale $\int_0^\infty v^t\,{}_tp_z\,\mu_{z+t}\;P(T_x<T_y<t)\,dt$, y con la SULT cuesta 27,83 dólares: el orden tiene 0,14 % de probabilidad y el pago llega tarde, cuando Ramón muera.

### Práctica (en la terminal): Estima por simulación en NumPy la probabilidad de que x muera antes que y en n años y compárala con la integral de SciPy

Vas a calcular con SciPy la integral ${}_{20}q^1_{xy}$ de Emilia y Esteban, la probabilidad total sin plazo, y a estimarla por simulación con 100, 1 000, hasta 10 millones de réplicas (semilla 2026), usando que una vida de Makeham es el menor de una exponencial y una Gompertz. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado y `act.py` descargado (si ya lo hiciste, repite solo la entrada a la carpeta y la activación del entorno, y salta la descarga de `act.py`).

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

1. Guarda este programa como `contingencias.py`.

```
# Cap. 13: P(x muere antes que y en n años) por simulación y por integral
# Uso: python contingencias.py   (escribe contingencias.csv y contingencias.png)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.integrate import quad
from math import log
from act import tpx, mu, A, B, C

x, y, n = 35, 38, 20                      # Emilia, Esteban, plazo de 20 años

# 1. la integral: ∫ de 0 a n de  tpx · mu(x+t) · tpy  dt   (vidas independientes)
f = lambda t: tpx(t, x) * mu(x + t) * tpx(t, y)
exacta, _ = quad(f, 0, n)
total, _ = quad(f, 0, 121 - y)
print(f"integral: P(x muere antes que y y dentro de {n} años) = {exacta:.6f}; sin plazo = {total:.6f}")

# 2. la simulación: Makeham = el menor de una exponencial de intensidad A y una Gompertz (riesgos independientes)
rng = np.random.default_rng(2026)
def vida(edad, N):
    t_exp = -np.log(rng.random(N)) / A                                            # parte constante
    t_gom = np.log(1 - log(C) * np.log(rng.random(N)) / (B * C ** edad)) / log(C)  # parte de Gompertz
    return np.minimum(t_exp, t_gom)

filas = []
for N in (100, 1_000, 10_000, 100_000, 1_000_000, 10_000_000):
    tx, ty = vida(x, N), vida(y, N)
    est = np.mean((tx < ty) & (tx < n))
    ee = np.sqrt(exacta * (1 - exacta) / N)                                        # error estándar teórico
    filas.append((N, est, est - exacta, ee))
    print(f"N = {N:>10,}: estimación {est:.6f}  error {est - exacta:+.6f}  error estándar teórico {ee:.6f}")
tabla = pd.DataFrame(filas, columns=["N", "estimacion", "error", "error_estandar"])
tabla.to_csv("contingencias.csv", index=False)

# 3. el error baja como 1 / raíz de N
plt.figure(figsize=(7, 4))
plt.loglog(tabla.N, tabla.error.abs().clip(lower=1e-7), "o-", label="error de la simulación (valor absoluto)")
plt.loglog(tabla.N, tabla.error_estandar, "--", label="error estándar teórico  sqrt(p(1-p)/N)")
plt.xlabel("réplicas N")
plt.ylabel("error")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("contingencias.png", dpi=150, bbox_inches="tight")
plt.show()
```

2. Córrelo:

```
python contingencias.py
```

**Qué observar:** que la integral da $0{,}016992$ en 20 años y $0{,}414880$ sin plazo, los valores del capítulo; que con 100 réplicas la estimación es **cero** (el evento ocurre una vez de cada 59) y con 1 000 da $0{,}021000$, un 24 % de error relativo; que el error baja como $1/\sqrt N$ y siempre queda del orden del error estándar teórico (con 10 millones de réplicas, $+0{,}000044$ frente a $0{,}000041$); y que para un evento raro hacen falta muchas réplicas, de ahí que el método de integración sea mejor cuando hay una fórmula.

## Ejercicios

**Ejercicio 13.1** ★☆☆. Emilia y Esteban comparan dos pólizas. Con $q^1_{xy}=0{,}414880$, ¿cuál es la probabilidad de que Esteban muera antes que Emilia? ¿Y de que muera antes que ella y dentro de 20 años, si ${}_{20}q^1_{xy}=0{,}016992$ y ${}_{20}p_{xy}=0{,}960700$?

**Pista.** Usa [Proposición 13.4](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-suma) y [Proposición 13.5](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-plazo).

**Solución.** $q^1_{yx}=1-0{,}414880=0{,}585120$. Con término cierto, ${}_{20}q^1_{yx}=1-{}_{20}q^1_{xy}-{}_{20}p_{xy}=1-0{,}016992-0{,}960700=0{,}022308$: en 20 años es más probable que muera primero Esteban (2,23 %) que Emilia (1,70 %), pero con probabilidades chicas.

**Ejercicio 13.2** ★☆☆. Con la fórmula de Gompertz $c^x/(c^x+c^y)$ y $c=1{,}124$, calcula la probabilidad de que Alicia (60) muera antes que Ramón (65) y compárala con la exacta de la SULT, $0{,}359122$. Haz lo mismo para dos personas con 10 años de diferencia.

**Pista.** Con Gompertz solo importa la diferencia de edades: $1/(1+c^{\,y-x})$.

**Solución.** La diferencia es 5 años: $1/(1+1{,}124^5)=1/(1+1{,}794038)=0{,}357905$. La exacta de la SULT es $0{,}359122$: la fórmula de Gompertz subestima en 0,001217 por el término $A$. Con 10 años de diferencia, $1/(1+1{,}124^{10})=1/(1+3{,}218571)=0{,}237047$: la mayor de dos personas con 10 años de diferencia muere primero con 76,3 % de probabilidad.

**Ejercicio 13.3** ★☆☆. Alicia contrata un seguro de 20 000 dólares que paga a Ramón al morir ella, solo si él vive todavía. Con $\bar A^1_{60:65}=0{,}151388$ y $\ddot a_{60:65}=12{,}373812$, ¿cuánto cuesta de una vez y cuánto al año mientras ambos vivan?

**Pista.** Prima única: suma asegurada por $\bar A^1$. Prima anual: la anterior dividida entre $\ddot a_{xy}$.

**Solución.** Prima única: $20\,000\times0{,}151388=3\,027{,}75$ dólares. Prima anual: $3\,027{,}75/12{,}373812=244{,}69$ dólares al año. Es una quinta parte del seguro de 100 000 de los apartados (15 138,75 y 1 223,45).

**Ejercicio 13.4** ★★☆. Demuestra que ${}_nq^{1}_{xy}=\frac{c^x}{c^x+c^y}\,{}_nq_{xy}$ con Gompertz y verifica con $x=35$, $y=38$ que la proporción de 20 años es 0,413217, la misma que sin plazo.

**Pista.** Repite la demostración de [Teorema 13.6](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-gompertz) integrando hasta $n$: en $u$ el límite superior es $u_n=-\ln{}_np_{xy}$.

**Solución.** Con el cambio $u$, la integral de 0 a $n$ es $\frac{c^x}{c^x+c^y}\int_0^{u_n}e^{-u}\,du=\frac{c^x}{c^x+c^y}(1-e^{-u_n})$, y $e^{-u_n}={}_np_{xy}$, de modo que $1-e^{-u_n}={}_nq_{xy}$. Con la SULT, ${}_{20}q_{xy}=1-0{,}960700=0{,}039300$ y la parte de Gompertz es $0{,}413217\times0{,}039300=0{,}016240$ (la exacta, $0{,}016992$, suma la corrección de Makeham). La proporción con respecto a la probabilidad de que alguien muera en 20 años es $0{,}413217$ en cualquier plazo.

**Ejercicio 13.5** ★★☆. Un seguro de 100 000 paga a Esteban 100 000 al morir Emilia solo si ella muere antes que él. Otro paga al morir Esteban, pero solo si Emilia ya murió. Con $\bar A_{38}=0{,}113309$ y $\bar A^1_{yx}=0{,}082641$, calcula el segundo y explica por qué es mucho más barato que el primero.

**Pista.** Usa $\bar A_y=\bar A^1_{yx}+\bar A^{\ 2}_{xy}$ de [Proposición 13.10](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-rel).

**Solución.** $\bar A^{\ 2}_{xy}=0{,}113309-0{,}082641=0{,}030668$, es decir, 3 066,77 dólares, contra 5 934,12 del primero. Paga cuando Esteban muere con Emilia ya muerta, es decir, en el segundo fallecimiento, que ocurre más tarde (se descuenta más) y con menos probabilidad. Los dos casos del seguro de vida entera de Esteban, $\bar A_y=11\,330{,}92$, son 8 264,15 (muere antes que Emilia) y 3 066,77 (muere después).

**Ejercicio 13.6** ★★☆. Demuestra [(13.7)](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#eq:mact13-orden) para el orden Ramón, Esteban, Emilia (Esteban es el del medio) y calcula el integrando en $t=25$ años con ${}_{25}q_{65}=0{,}5576$, ${}_{25}p_{38}\mu_{63}=0{,}004307$ y ${}_{25}p_{35}=0{,}9706$. ¿Por qué ese orden es el más probable de los seis?

**Pista.** El del medio es el único con «densidad»; el primero ya murió y el último vive. Dibuja las tres vidas como en el diagrama 7.

**Solución.** Se condiciona en la muerte de Esteban en $t$: Ramón ya murió (${}_tq_{65}$) y Emilia vive (${}_tp_{35}$), y la probabilidad del orden es $\int_0^\infty{}_tp_{38}\mu_{38+t}\,{}_tq_{65}\,{}_tp_{35}\,dt$. En $t=25$ el producto vale $0{,}5576\times0{,}004307\times0{,}9706=0{,}002331$, y la suma sobre todos los $t$ es $0{,}541130$. Es el más probable porque encadena lo más probable de cada persona: Ramón, de 65 años, es quien se va primero (92,36 %), y entre los dos jóvenes le toca antes a Esteban, que es el mayor.

**Ejercicio 13.7** ★★★. Demuestra que las seis contingencias compuestas de tres vidas suman 1. (Pista: son los seis órdenes posibles y no pueden ocurrir a la vez.)

**Pista.** Con tres variables continuas, independientes, $P(T_x=T_y)=0$: los empates tienen probabilidad cero.

**Solución.** Los seis eventos $\{T_a<T_b<T_c\}$ para las seis permutaciones $(a,b,c)$ de $(x,y,z)$ son excluyentes, y su unión es el evento «no hay empates», que tiene probabilidad 1 porque $P(T_x=T_y)=0$ para variables continuas independientes (y lo mismo con los otros pares). Por tanto, las probabilidades suman 1. Con la SULT: $0{,}541130+0{,}382465+0{,}042634+0{,}031037+0{,}001379+0{,}001356=1{,}000001$, igual a 1 salvo el redondeo.

**Ejercicio 13.8** ★★★. Con Python y `np.random.default_rng(2026)`, simula $N=1\,000\,000$ de ternas (Emilia, Esteban, Ramón) con la ecuación [(13.6)](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#eq:mact13-sim), ordena sus tiempos y calcula la frecuencia de cada uno de los seis órdenes. Compáralos con la tabla del capítulo y calcula el error estándar de $0{,}541130$.

**Pista**

`np.argsort(T, axis=1)` devuelve, por fila, el orden de las muertes; cuenta con `collections.Counter`. El error estándar es $\sqrt{p(1-p)/N}$.

**Solución.** Con la semilla 2026 y un millón de réplicas: Ramón-Esteban-Emilia $0{,}541030$ (teoría $0{,}541130$); Ramón-Emilia-Esteban $0{,}382754$ ($0{,}382465$); Esteban-Ramón-Emilia $0{,}042762$ ($0{,}042634$); Emilia-Ramón-Esteban $0{,}030804$ ($0{,}031037$); Emilia-Esteban-Ramón $0{,}001377$ ($0{,}001379$); Esteban-Emilia-Ramón $0{,}001273$ ($0{,}001356$). El error estándar del primero es $\sqrt{0{,}5411\cdot0{,}4589/10^6}=0{,}000498$ y la diferencia fue de $0{,}0001$: dentro de lo esperado. Los órdenes raros (alrededor de 0,13 %) se estiman con un error relativo de unos pocos puntos porcentuales: con un millón solo se observan unas 1 300 veces.

**Ejercicio 13.9** ★★★. Demuestra que $\bar A_{xy}=\bar A^1_{xy}+\bar A^1_{yx}$ y justifica que $\bar A_{xy}\approx(i/\delta)A_{xy}$ como aproximación, con la relación del cap. 7 y suponiendo que el primer fallecimiento es uniforme dentro de cada año. Verifica con Emilia y Esteban, donde $A_{xy}=1-d\,\ddot a_{xy}=0{,}138571$.

**Pista.** El seguro que paga al primer fallecimiento es la suma de los dos «paga si muere $x$ antes» y «paga si muere $y$ antes»; para la aproximación, repite la demostración de $\bar A=(i/\delta)A$ con la vida conjunta.

**Solución.** La primera igualdad es [Proposición 13.10](https://aaramirez.github.io/mate-matematica-actuarial/13-contingencias.html#mact13-rel), punto 1. Para la segunda, la vida conjunta es una vida con fuerza $\mu_{xy}$; si se **supone** que su primer fallecimiento ocurre uniforme dentro de cada año (la distribución uniforme de muertes de cada vida por separado no lo implica exactamente), $\bar A_{xy}\approx(i/\delta)A_{xy}$ por el mismo argumento del cap. 7. Con $A_{xy}=0{,}138571$ y $i/\delta=1{,}024797$ da $0{,}142007$; la suma exacta de las dos integrales es $0{,}059341+0{,}082641=0{,}141983$ (una diferencia de 0,017 %).

## Con la IA

### Prompt para la IA: Revisa mi cálculo de una contingencia

```
Te paso dos edades, la tabla de mortalidad y mi resultado de la probabilidad de que la primera persona muera antes que la segunda. Dime, en orden: si usé la densidad de la primera por la supervivencia de la segunda (y no al revés); si mi resultado más el de la otra dirección suma 1; cómo comprobarlo con la fórmula de Gompertz $c^x/(c^x+c^y)$ y la corrección de Makeham; qué cambia con un plazo de $n$ años; y cuál es el error de una simulación de $N$ réplicas. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame el orden de tres muertes

```
Con tres personas de 35, 38 y 65 años, explícame con una analogía y con números por qué la probabilidad de un orden concreto de sus muertes se calcula con una sola integral sobre la persona «del medio», cuántos órdenes hay y por qué suman 1.
```

## La idea clave

Una contingencia es un evento sobre el **orden** de las muertes de varias personas, y su probabilidad es una integral: ${}q^1_{xy}=\int_0^\infty{}_tp_{xy}\,\mu_{x+t}\,dt$, la densidad de la muerte de $x$ en $t$ por la supervivencia de $y$ en $t$, sumada en el tiempo. Con plazo de $n$ años la integral se corta en $n$, y ${}_nq^1_{xy}+{}_nq^1_{yx}+{}_np_{xy}=1$. Con Gompertz sale cerrada, $c^x/(c^x+c^y)$, y con Makeham se le suma $A\frac{c^y-c^x}{c^x+c^y}\mathring e_{xy}$. Un orden de tres muertes es una integral sobre la persona del medio, con «ya murió» y «todavía vive» para las otras dos. Un seguro que paga solo en ese orden tiene valor actual actuarial $\bar A^1_{xy}=\int v^t\,{}_tp_{xy}\mu_{x+t}\,dt$: para Emilia y Esteban, 5 934,12 dólares de una vez o 328,03 al año, con reserva que vale cero al empezar y 16 269,57 en el año 30.

*Una contingencia es una integral de la densidad de una vida por la supervivencia de la otra.*

## Pruébate

### Pruébate

- **¿Qué es una contingencia?**
  Respuesta: Un evento que depende del orden en que mueren varias personas; la más simple es «$x$ muere antes que $y$», con probabilidad $q^1_{xy}=\int{}_tp_{xy}\mu_{x+t}\,dt$.
- **¿Por qué $q^1_{xy}+q^1_{yx}=1$?**
  Respuesta: Porque ${}_tp_{xy}(\mu_{x+t}+\mu_{y+t})$ es la densidad del primer fallecimiento, y la integral de una densidad es 1.
- **¿Qué cambia con término cierto de $n$ años?**
  Respuesta: La integral se corta en $n$, y se agrega el caso de que ambos sigan vivos: ${}_nq^1_{xy}+{}_nq^1_{yx}+{}_np_{xy}=1$.
- **¿Qué dice la fórmula de Gompertz?**
  Respuesta: Que $q^1_{xy}=c^x/(c^x+c^y)=1/(1+c^{\,y-x})$, que solo depende de la diferencia de edades.
- **¿Qué agrega Makeham?**
  Respuesta: Una corrección $A\frac{c^y-c^x}{c^x+c^y}\mathring e_{xy}$, positiva si $y$ es mayor y de una milésima con las edades del curso.
- **¿Por qué un orden de tres muertes es una sola integral?**
  Respuesta: Porque se condiciona en la muerte de la persona del medio: la primera ya murió (${}_tq_x$), la última vive (${}_tp_z$).
- **¿Por qué Lara no entra en la contingencia compuesta?**
  Respuesta: Porque tiene 9 años y la tabla publicada empieza a los 20: aquí no se extrapola (el [cap. 14](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html) sí la extiende, como supuesto).
- **¿Cómo se reparte la prima anual de un seguro sobre una contingencia?**
  Respuesta: $P=\bar A^1_{xy}/\ddot a_{xy}$, pagada mientras ambos viven, con $\ddot a_{35:38}=18{,}090002$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué cambia si las dos vidas no son independientes, por ejemplo por un accidente que las alcanza a ambas o por el «síndrome del corazón roto» (mayor mortalidad del viudo)?
   Pista: busca «common shock model joint life mortality» y «broken heart effect widowhood mortality».
2. ¿Cómo se modela la dependencia entre dos vidas con una cópula y qué le pasa a la probabilidad de que una muera antes que la otra?
   Pista: busca «copula joint life annuity Frees Carriere Valdez».
3. ¿Cómo se fija el precio comercial de un seguro de «segunda muerte» (*second-to-die*): qué recargos y qué criterios de selección de las dos vidas se agregan a la prima neta de este capítulo?
   Pista: busca «second-to-die life insurance pricing underwriting».
4. ¿Por qué el método de simulación necesita tantas réplicas para un evento raro, y qué técnicas lo reducen?
   Pista: busca «muestreo por importancia eventos raros» y «importance sampling rare events».
5. ¿Cuándo una contingencia puede tener varias soluciones o empates, y cómo se tratan las muertes simultáneas (por ejemplo, un accidente)?
   Pista: busca «commorientes rule» y «simultaneous death clause life insurance».

## Para saber más

### Para saber más

- [Actuarial notation](https://en.wikipedia.org/wiki/Actuarial_notation) · la notación de las contingencias de dos vidas, en inglés
- [Gompertz–Makeham law of mortality](https://en.wikipedia.org/wiki/Gompertz%E2%80%93Makeham_law_of_mortality) · la ley que da las fórmulas del capítulo, en inglés
- [Competing risks](https://en.wikipedia.org/wiki/Competing_risks) · el mínimo de dos tiempos independientes, en inglés
- [Seguro de vida](https://es.wikipedia.org/wiki/Seguro_de_vida) · el concepto, en español
- [scipy.integrate.quad](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html) · la integral numérica de la práctica
- [Generador de números aleatorios de NumPy](https://numpy.org/doc/stable/reference/random/generator.html) · default_rng y la semilla de la simulación
- [lifecontingencies](https://cran.r-project.org/package=lifecontingencies) · el paquete de R con seguros y rentas de varias vidas, en CRAN (Comprehensive R Archive Network, el repositorio oficial de paquetes de R)
