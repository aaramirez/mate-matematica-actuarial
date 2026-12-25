---
titulo: "Componentes del crecimiento: fecundidad, mortalidad y migración"
curso: "Matemática actuarial"
posicion: "Capítulo 02 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Componentes del crecimiento: fecundidad, mortalidad y migración

*El país del curso tenía 20 000 000 de habitantes el 1 de enero de 2020 y 20 116 187 un año después. Ese aumento de 116 187 personas es la suma de tres cosas: 260 880 nacimientos, menos 127 237 defunciones, y un saldo migratorio de −17 456 que nadie contó: sale de despejar la ecuación. El capítulo mide cada componente: la fecundidad, con la tasa global (1,823 hijos por mujer) y la neta de reproducción (0,870, bajo el nivel de reemplazo desde 1998); la mortalidad, donde el Sur parece el doble de mortal que el Norte (9,80 contra 5,10 por mil) y estandarizado resulta el más sano (6,09 contra 7,75); la mortalidad infantil (11,87 por mil) con su parte endógena, que el método de Bourgeois-Pichat estima en 62 %; y la migración, de la que solo se ve el saldo. Todo es ficticio.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html) contó la población en un instante. Este mide su **cambio**: una población solo crece por tres puertas, y cada una tiene sus propias tasas. Las de mortalidad son el material del que se hacen las tablas de los seguros desde el [capítulo 4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html); las de fecundidad y migración alimentan las proyecciones del [capítulo 3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html). Todo sale del país inventado del curso, con sus tablas de 1950 a 2024 (`act.poblacion()`, `act.nacimientos()`, `act.infantil2020()` y `act.regiones2020()`).

> **Imagínalo así.** Una bañera. El nivel del agua es la población. El grifo son los nacimientos y el desagüe, las defunciones. Y hay una puerta lateral por la que entra y sale gente sin que nadie lleve la cuenta: la migración. Si se mide el nivel al empezar y al terminar el año, y se miran el grifo y el desagüe, lo que falta para que la cuenta cierre es lo que pasó por la puerta. Esa es la ecuación del capítulo, y también su advertencia: lo que se obtiene así absorbe todos los errores de las otras tres medidas.

**Observación 2.1** (El caso de Emilia). Lara, la hija de Emilia Tobar, nació hacia 2019, cuando Emilia tenía 25 o 26 años: una de las 261 345 nacidas y nacidos de ese año, de una madre del grupo de 25 a 29 años, cuya tasa de fecundidad era de 104,97 por mil, casi la máxima (el grupo de 30 a 34 tenía 107,16). Emilia entra a este capítulo como una mujer en edad fértil que ya pasó los riesgos del primer año, que en 2020 mataron a 3 096 menores. Las tasas del país no son las de su póliza: la tabla de asegurados tiene menos mortalidad que la población.

## La ecuación compensadora: nacimientos, defunciones y saldo migratorio

Sea $P(t)$ la población al 1 de enero del año $t$. Durante el año ocurren cuatro hechos que la cambian: $B$ **nacimientos** (*births*), $D$ **defunciones** (*deaths*), $I$ **inmigrantes** (*immigrants*) y $E$ **emigrantes** (*emigrants*). Se escribe $M=I-E$ y se llama **saldo migratorio** (*net migration*).

**Definición 2.2** (ecuación compensadora). La **ecuación compensadora** (*balancing equation*, *demographic equation*) del año $t$ es

$$
P(t+1)=P(t)+B-D+M.\tag{2.1}
$$

$B-D$ es el **crecimiento natural** (*natural increase*) y $M$ el saldo migratorio. El **crecimiento total** es $P(t+1)-P(t)=(B-D)+M$.

Es una identidad contable, no una hipótesis. En la práctica no se miden las cuatro cantidades: los nacimientos y las defunciones salen del registro civil; las poblaciones, de los censos y sus actualizaciones. Y la migración, la más difícil de medir, se despeja:

$$
M=P(t+1)-P(t)-B+D,\tag{2.2}
$$

el **saldo migratorio implícito** (o *residual*). En 2020 el país tenía $P(2020)=20\,000\,000$, $B=260\,880$, $D=127\,237$ y $P(2021)=20\,116\,187$, de modo que

$$
M=20\,116\,187-20\,000\,000-260\,880+127\,237=-17\,456:
$$

salieron del país 17 456 personas más de las que entraron.

*Diagrama: **La ecuación compensadora de 2020.** La población del 1 de enero de 2020 (izquierda) recibe 260 880 nacimientos y pierde 127 237 defunciones; el saldo migratorio, −17 456, es lo que falta para que el total sea la población del 1 de enero de 2021 (derecha). Abajo, la suma de los cuatro términos.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-1))

### Tasas de crecimiento

Los números absolutos no se comparan entre países ni entre años. Se divide entre la población que estuvo expuesta, medida en **años-persona** (*person-years*): quien vive todo el año aporta un año y quien nace, muere o migra a mitad de año aporta medio. Se llama $E_t$ a esos años-persona. En las tablas del curso son casi $P(t)-D/2$ (quien muere en el año aporta, en promedio, medio año): en 2020, $E=19\,936\,466$. El promedio de las dos poblaciones, $20\,058\,093$, es otra aproximación y da otra tasa.

**Proposición 2.3** (descomposición del crecimiento en tasas). Con $E_t$ los años-persona del año,

$$
\frac{P(t+1)-P(t)}{E_t}=\underbrace{\frac{B}{E_t}}_{\text{natalidad}}-\underbrace{\frac{D}{E_t}}_{\text{mortalidad}}+\underbrace{\frac{M}{E_t}}_{\text{migración neta}}.\tag{2.3}
$$

**Demostración · [Proposición 2.3](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#mact02-tasas).** Se divide la ecuación [(2.1)](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#eq:mact02-comp) entre $E_t>0$; vale con cualquier denominador positivo, y el curso elige uno según la tasa (ver abajo). $\blacksquare$

∎

Las tasas se dan **por mil** habitantes. En 2020, con la población al 1 de enero, el crecimiento natural es $133\,643$, o $6{,}68$ por mil, la migración es $-0{,}87$ por mil y el total, $5{,}81$ por mil. Desde 1950 la natalidad cayó de 45,59 a 12,34 por mil en 2024, y la mortalidad bajó hasta un mínimo de 4,96 en 1993 y volvió a subir, a 6,78 en 2024, porque la población envejece ([transición demográfica](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html)).

**Observación 2.4** (el denominador cuenta). Las tasas por mil de este curso usan dos denominadores. La **natalidad** y los **crecimientos** se dividen entre la población al 1 de enero: en 2020, $260\,880/20\,000\,000=13{,}04$ y $133\,643/20\,000\,000=6{,}68$. Las **tasas de mortalidad**, entre los años-persona de las tablas: $127\,237/19\,936\,466=6{,}38$ (con la población al 1 de enero, $6{,}36$). Restar $13{,}04-6{,}38=6{,}66$ mezcla las dos bases; con una sola, $13{,}04-6{,}36=6{,}68$, el crecimiento natural.

*Diagrama: **Las tasas brutas del país, 1950 a 2023.** A la izquierda, natalidad, mortalidad y crecimiento total por mil habitantes: la natalidad cae de 45,6 a 12,3 y el crecimiento total, de 32,2 a 5,0. A la derecha, la migración neta, siempre negativa: entre −3,9 y −0,8 por mil.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-2))

### Crecimiento exponencial

Si la tasa de crecimiento se mantiene, la población crece de forma exponencial y se duplica en $\ln2/r$ años, con $r=\ln(1+g)$ la tasa continua que corresponde al crecimiento anual $g$; el [cap. 3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html) lo demuestra. Con el crecimiento de 2020 ($g=5{,}81$ por mil) la población tardaría $\ln2/\ln(1{,}00581)=119{,}7$ años en duplicarse; con el de 1950 (32,17 por mil), 21,9 años.

> **Laboratorio interactivo: Ecuación compensadora: ajusta nacimientos, defunciones y saldo migratorio y mira cuadrar la población del año siguiente**
>
> Elige un año de 1950 a 2023 (empieza en 2020) y mueve con tres deslizadores los nacimientos, las defunciones y el saldo migratorio. El laboratorio dibuja la cascada de los componentes, suma P(t) + B − D + M y la compara con la población observada del 1 de enero siguiente; el botón «Saldo que cuadra» despeja el saldo implícito. Un segundo gráfico avanza la población N años ignorando la migración, con los nacimientos y las defunciones observados, y muestra el error acumulado. ¿Cuánto vale el saldo que cuadra en 2020? ¿Qué error se comete si se ignora la migración 20 años desde 2000, hasta el 1 de enero de 2020?
>
> Población del país del curso al 1 de enero (ficticia). P(t+1) = P(t) + B − D + M. Sin migración, el segundo gráfico parte de la población observada en el año elegido y la avanza con los nacimientos y defunciones observados de cada año; el hueco con la población real es la suma de los saldos migratorios que se ignoraron.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-lab-1

## Natalidad y fecundidad: tasa bruta, general y por edad

La **tasa bruta de natalidad** (*crude birth rate*) divide los nacimientos entre toda la población: en 2020, $260\,880/20\,000\,000=13{,}04$ por mil. Es «bruta» porque el denominador incluye a quienes no pueden tener hijos: hombres, niñas, ancianas.

**Definición 2.5** (tasas de natalidad y de fecundidad). Sean $B$ los nacimientos del año, $P$ la población, $W$ las mujeres de 15 a 49 años, y para cada grupo de edad $g$ de la madre, $B_g$ los nacimientos y $W_g$ las mujeres. Entonces: - la **tasa bruta de natalidad** (*crude birth rate*) es $B/P$; - la **tasa general de fecundidad** (*general fertility rate*) es $B/W$; - la **tasa específica de fecundidad por edad** (*age-specific fertility rate*, ASFR) es $f_g=B_g/W_g$.

En 2020, $W=5\,007\,493$ y la tasa general es $260\,880/5\,007\,493=52{,}10$ por mil; en 1950 era de 189,45. Pero la general todavía mezcla edades: con muchas mujeres de 45 a 49 años, que casi no tienen hijos, una población parece menos fecunda sin serlo. Las tasas por edad no dependen de cuántas mujeres haya en cada grupo.

| grupo de la madre | nacimientos por mil mujeres, 2020 |
|---|---|
| 15-19 | 16,05 |
| 20-24 | 56,23 |
| 25-29 | 105,13 |
| 30-34 | 107,50 |
| 35-39 | 59,30 |
| 40-44 | 17,50 |
| 45-49 | 2,83 |

El 58,2 % de los nacimientos de 2020 son de madres de 25 a 34 años. Pero la curva ha cambiado: en 1950 el máximo estaba en los 25 a 29 años, con 364 nacimientos por mil mujeres; en 2020 es de 107,5, a los 30 a 34. La **edad media de la fecundidad** (*mean age at childbearing*), el promedio de las edades centrales ponderado por las tasas, pasó de 26,82 a 30,26 años.

*Diagrama: **Fecundidad por edad de la madre.** Las curvas de 1950, 1980, 2000 y 2020: la altura baja y el máximo se mueve de los 25 a 29 a los 30 a 34 años. Con cinco años por grupo, el área bajo cada curva, multiplicada por cinco, es la tasa global de fecundidad.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-3))

## Tasa global de fecundidad y tasas bruta y neta de reproducción

La tasa global resume la curva en un número: cuántos hijos tendría una mujer.

**Definición 2.6** (tasa global de fecundidad). La **tasa global de fecundidad** (*total fertility rate*, TGF) con grupos quinquenales es

$$
\text{TGF}=5\sum_g f_g,\tag{2.4}
$$

y con edades simples, $\sum_x f_x$.

**Proposición 2.7** (lectura de la TGF). La TGF es el número esperado de hijos de una mujer que viviera todos sus años fértiles con las tasas por edad de un año y no muriera antes de los 50.

**Demostración · [Proposición 2.7](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#mact02-tgf-lectura).** Una mujer sin mortalidad pasa un año en cada edad simple $x$ y, en ese año, tiene en promedio $f_x$ hijos (una tasa es nacimientos por mujer-año). Por linealidad de la esperanza, el número esperado de hijos es la suma de $f_x$ de 15 a 49. Si la tasa es constante en cada grupo de cinco años, la suma de cinco edades iguales es $5f_g$. $\blacksquare$

∎

Con las tasas de 2020, $\text{TGF}=5\cdot0{,}3646=1{,}823$ hijos por mujer (en 1950 era de 5,810). Es una cohorte **sintética** (*synthetic cohort*): resume un año, no sigue a nadie.

Si solo se cuentan las **hijas**, se tiene la **tasa bruta de reproducción** (*gross reproduction rate*, TBR): $\text{TBR}=a\cdot\text{TGF}$, con $a$ la proporción de nacimientos de niñas. En el país, $a=0{,}4878$ (105 niños por cada 100 niñas, $100/205$), así que $\text{TBR}_{2020}=0{,}4878\cdot1{,}823=0{,}8891$. Pero algunas hijas no llegarán a la edad en que sus madres las tuvieron. La **tasa neta de reproducción** (*net reproduction rate*, TNR) descuenta la mortalidad de la madre.

**Definición 2.8** (tasa neta de reproducción). Sea ${}_5L_g/l_0$ el número de años que una mujer recién nacida vive, en promedio, dentro del grupo $g$ (tabla de vida de las mujeres, [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)); si nadie muriera, valdría 5. La **TNR** es

$$
\text{TNR}=a\sum_g f_g\,\frac{{}_5L_g}{l_0}.\tag{2.5}
$$

Es el número esperado de hijas de una mujer recién nacida con las tasas y la mortalidad de ese año.

En 2020 el factor ${}_5L_g/l_0$ vale entre 4,92 (grupo de 15 a 19) y 4,82 (45 a 49), y la TNR es $0{,}8700$. La razón $\text{TNR}/\text{TBR}=0{,}9785$ es la **supervivencia media** de las madres hasta la edad en que tienen a sus hijas.

*Diagrama: **De las tasas por edad a la TNR, con las cifras de 2020.** Datos por grupo, tasa específica, TGF (1,823), TBR (0,8891, multiplicando por la proporción de niñas) y TNR (0,8700, ponderando por los años que la madre vive en cada edad). Al final, la pregunta: ¿TNR mayor o igual que 1?* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-4))

### El nivel de reemplazo

El **nivel de reemplazo** (*replacement level*) es la TGF con la que $\text{TNR}=1$: cada generación de madres deja una de hijas del mismo tamaño.

**Proposición 2.9** (TGF de reemplazo). Con la misma forma de las tasas por edad y la misma mortalidad, $\text{TNR}=1$ equivale a

$$
\text{TGF}_{\text{reemplazo}}=\frac{1}{a\,\bar S},\qquad \bar S=\frac{\text{TNR}}{\text{TBR}},\tag{2.6}
$$

con $\bar S$ la supervivencia media de las madres.

**Demostración · [Proposición 2.9](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#mact02-reemplazo).** Por definición $\text{TBR}=a\cdot\text{TGF}$ y $\bar S=\text{TNR}/\text{TBR}$, luego $\text{TNR}=a\bar S\cdot\text{TGF}$. Si $\bar S$ no cambia (misma forma de las tasas y misma mortalidad), $\text{TNR}=1$ exactamente cuando $\text{TGF}=1/(a\bar S)$. $\blacksquare$

∎

Con $a=0{,}4878$ y $\bar S=0{,}9785$ resulta $2{,}095$: el famoso «2,1» es un valor aproximado. La TGF del país cruzó su nivel de reemplazo de entonces (2,124) en 1998, con una TGF de 2,111 y una TNR de 0,9937, y desde entonces está por debajo.

*Diagrama: **La fecundidad cruza el reemplazo en 1998.** A la izquierda, la TGF del país y el nivel de reemplazo (línea de trazos, de 2,34 en 1950 a 2,09 en 2024). A la derecha, la TNR, que pasa por debajo de 1 y se estabiliza en 0,87.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-5))

Una TNR menor que 1 significa que cada generación de hijas es más chica que la de sus madres. ¿Cuánto cambia la población a largo plazo?

**Proposición 2.10** (crecimiento a largo plazo y TNR). Sean $R_0=\text{TNR}$ y $T$ la edad media de las madres al nacer sus hijas (con la ponderación de la supervivencia). La tasa de crecimiento $r$ de la población, si las tasas por edad se mantienen, satisface la ecuación de Lotka $\int e^{-ry}\varphi(y)\,dy=1$, con $\varphi(y)=a f(y)l(y)/l_0$ (el [cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html) estudia esa ecuación), y a primer orden

$$
r\approx\frac{\ln R_0}{T}.\tag{2.7}
$$

**Demostración · [Proposición 2.10](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#mact02-r).** Sea $Y$ una variable con densidad $\varphi(y)/R_0$, media $T$ y varianza $\sigma^2$ (la edad de la madre al nacer una hija). La ecuación de Lotka dice $R_0\,E[e^{-rY}]=1$. Al tomar logaritmos, $\ln R_0=-\ln E[e^{-rY}]$, y el desarrollo de los cumulantes da $-\ln E[e^{-rY}]=rT-\tfrac12r^2\sigma^2+O(r^3)$. Si $r$ es pequeña, $\ln R_0\approx rT$. $\blacksquare$

∎

Con $\text{TNR}=0{,}8700$ y $T=30{,}25$ años, $r\approx\ln0{,}87/30{,}25=-0{,}46\,\%$ anual: la población, con la fecundidad y mortalidad de 2020 intactas, terminaría por decrecer. Hoy sin embargo crece 5,8 por mil: hay muchas mujeres jóvenes de cohortes grandes y su peso sigue empujando los nacimientos durante décadas (*population momentum*).

> **Laboratorio interactivo: Fecundidad por edad: arrastra las barras de las tasas por edad y mira la tasa global de fecundidad y la neta de reproducción**
>
> Arrastra con el ratón o con el dedo cada una de las siete barras (o usa los siete deslizadores) y mira la TGF, la TBR, la TNR, la edad media y el nivel de reemplazo. Los botones cargan la forma de 1950, 1980, 2000 y 2020 (con su propia mortalidad), y «Llevar la TNR a 1» escala las tasas hasta el reemplazo. Empieza en 2020: TGF 1,823 y TNR 0,8700. ¿Qué pasa con la TNR si bajas solo la barra de 15 a 19? ¿Y si desplazas la fecundidad a edades mayores sin cambiar la TGF? ¿Qué TGF da el reemplazo con la forma de 1950?
>
> Arrastra las barras (con el ratón o el dedo) o usa los deslizadores. TGF = 5 Σ f. TBR = 0,4878 · TGF. TNR = 0,4878 · Σ f · (años vividos por una mujer en el grupo, 5L/l₀), con la tabla de mujeres del año del modelo elegido. Edad media = promedio de las edades centrales ponderado por las tasas.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-lab-2

### Práctica (en la terminal): Calcula en pandas la tasa global de fecundidad desde las tasas por edad y compárala con el nivel de reemplazo

Vas a calcular con `pandas` la TGF del país del curso a partir de las tasas por edad, la TBR y la TNR de 2020, y, si bajas el archivo de las Naciones Unidas (83 MB), la TGF de cinco países reales. Trabajas en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado, y bajas `act.py` si no lo tienes.

```
# Windows
cd $HOME\actuarial
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-matematica-actuarial/datos/act.py
curl.exe -O "https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Fertility_by_Age5.csv.gz"

# macOS y Linux
cd ~/actuarial
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-matematica-actuarial/datos/act.py
curl -O "https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Fertility_by_Age5.csv.gz"
```

1. Guarda este programa como `fecundidad.py`. La segunda descarga es opcional: sin ella, el programa omite la parte 4. La Human Mortality Database pide registro, por eso aquí se usan las Naciones Unidas (*World Population Prospects*, sin registro).

```
"""Cap. 2: la tasa global de fecundidad con pandas, a partir de tasas por edad.
Uso: python fecundidad.py   (en la carpeta actuarial, con el entorno activado; escribe fecundidad.png)
Opcional: WPP2024_Fertility_by_Age5.csv.gz (Naciones Unidas) en la misma carpeta, para comparar con otros países."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import act

# 1. El país del curso: tasas de fecundidad por edad y tasa global de fecundidad (TGF) de cada año
nb = act.nacimientos()
nb["tasa"] = nb.nacimientos / nb.mujeres
tgf = 5 * nb.groupby("anio").tasa.sum()
print("TGF del país del curso")
print(tgf.loc[[1950, 1980, 2000, 2020, 2024]].round(3).to_string())

# 2. 2020: tasa bruta de reproducción (TBR) y neta (TNR). La supervivencia sale de la tabla de las mujeres del país.
f20 = nb[nb.anio == 2020].set_index("grupo").tasa
m = act.poblacion().query("anio == 2020 and sexo == 'mujeres'").sort_values("edad")
mx = (m.defunciones / m.exposicion).to_numpy()
qx = mx / (1 + 0.5 * mx)
qx[-1] = 1.0
lx = 100000 * np.concatenate([[1.0], np.cumprod(1 - qx)[:-1]])
Lx = lx * (1 - 0.5 * qx)
Lx[-1] = lx[-1] / mx[-1]
anios_vividos = np.array([Lx[g:g + 5].sum() / 100000 for g in range(15, 50, 5)])
fem = 0.4878  # proporción de nacimientos de niñas
tbr = fem * 5 * f20.sum()
tnr = fem * (f20.to_numpy() * anios_vividos).sum()
print(f"\n2020: TGF {tgf[2020]:.3f}, TBR {tbr:.4f}, TNR {tnr:.4f}")
print(f"TGF de reemplazo (la que daría TNR = 1 con estas tasas por edad): {tgf[2020] / tnr:.3f}")

# 3. El país en un gráfico: tasas por edad en cuatro años y la TGF en el tiempo
fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
for a in (1950, 1980, 2000, 2020):
    q = nb[nb.anio == a]
    ejes[0].plot(np.arange(7) * 5 + 17.5, 1000 * q.tasa, marker="o", label=f"{a}: TGF {tgf[a]:.2f}")
ejes[0].set_xlabel("edad de la madre (centro del grupo)")
ejes[0].set_ylabel("nacimientos por mil mujeres")
ejes[0].legend()
ejes[1].plot(tgf.index, tgf.values)
ejes[1].axhline(tgf[2020] / tnr, color="gray", linestyle="--")
ejes[1].set_title("TGF y nivel de reemplazo (línea punteada)")

# 4. Opcional: tasas por edad públicas de las Naciones Unidas (World Population Prospects 2024)
archivo = Path("WPP2024_Fertility_by_Age5.csv.gz")
if archivo.exists():
    w = pd.read_csv(archivo, usecols=["Location", "Variant", "Time", "AgeGrp", "ASFR"], low_memory=False)
    w = w[(w.Variant == "Medium") & (w.Time == 2023) & w.AgeGrp.isin(["15-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49"])]
    tgf_w = 5 * w.groupby("Location").ASFR.sum() / 1000  # ASFR viene por mil mujeres
    elegidos = ["Niger", "India", "Chile", "Spain", "Republic of Korea"]
    print("\nTGF de 2023 (Naciones Unidas, variante media)")
    for pais in elegidos:
        print(f"  {pais:20s} {tgf_w[pais]:.2f}  {'por encima' if tgf_w[pais] > 2.1 else 'por debajo'} de 2,1")
    print(f"Ubicaciones (países, regiones y grupos) con TGF bajo 2,1: {(tgf_w < 2.1).sum()} de {len(tgf_w)}")
else:
    print("\n(Sin WPP2024_Fertility_by_Age5.csv.gz: se omite la comparación con otros países.)")

plt.tight_layout()
plt.savefig("fecundidad.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python fecundidad.py

# macOS y Linux
python3 fecundidad.py
```

3. Cambia `fem` a 0,5 y mira qué le pasa a la TBR y al nivel de reemplazo; después cambia el año de la comparación de las Naciones Unidas (`Time == 2023`) por 1990.

**Qué observar:** que la TGF del país cae de $5{,}810$ en 1950 a $1{,}823$ en 2020 y que la TNR de 2020 es $0{,}8700$ (TBR $0{,}8891$), por debajo de 1; que el nivel de reemplazo con esas tasas es $2{,}095$, no exactamente $2{,}1$, y que ese es el valor que separa una población que a largo plazo crece de una que decrece: por encima, la TNR pasa de 1 y cada generación es mayor que la anterior. En las cifras de las Naciones Unidas de 2023, Níger ($6{,}03$) está muy por encima y la India ($1{,}98$), Chile ($1{,}17$), España ($1{,}21$) y Corea ($0{,}72$) por debajo. Con $a=0{,}5$ el reemplazo baja a $2{,}044$.

## Mortalidad: tasas brutas, específicas y estandarizadas

La mortalidad de una población se mide con **tasas centrales** (*central death rates*): defunciones entre años-persona. Para la edad $x$, $m_x=D_x/E_x$, donde $E_x$ es la **exposición** (*exposure*), los años vividos a esa edad en el año. La probabilidad $q_x$ de morir antes del siguiente cumpleaños es otra cosa, y el [capítulo 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) pasa de una a otra. Aquí, la **tasa bruta de mortalidad** (*crude death rate*, TBM) es $D/E$: en 2020, $127\,237$ defunciones entre $19{,}94$ millones de años-persona, $6{,}38$ por mil.

La tasa específica por edad muestra lo que la bruta esconde. En 2020 es de 12,20 por mil a los 0 años, 0,75 de 1 a 4, 0,29 de 5 a 14, 0,74 de 15 a 39, 3,83 de 40 a 64, 29,14 de 65 a 84 y 139,36 desde los 85. La curva humana es alta al nacer, mínima cerca de los 10 años y casi exponencial desde entonces.

*Diagrama: **La mortalidad por edad.** Tasas específicas del país en 2020, hombres y mujeres, y la fuerza de mortalidad de la tabla de asegurados SULT (*Standard Ultimate Life Table*). En escala logarítmica una exponencial es una recta: de los 20 años en adelante la curva es casi una recta. La población del país tiene más mortalidad que los asegurados: a los 35 años, 3,2 veces la probabilidad de la SULT en los hombres y 1,7 en las mujeres.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-6))

### Por qué no se comparan tasas brutas

La tasa bruta es un promedio de las tasas específicas, ponderado por la composición de edad.

**Proposición 2.11** (la tasa bruta es un promedio ponderado). Con grupos $g$, exposiciones $E_g$ y defunciones $D_g=m_gE_g$, sea $c_g=E_g/E$ la **composición** (la fracción de años-persona del grupo). Entonces

$$
\text{TBM}=\frac DE=\sum_g c_g\,m_g,\qquad c_g\ge0,\ \sum_gc_g=1.\tag{2.8}
$$

**Demostración · [Proposición 2.11](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#mact02-promedio).** $D=\sum_gD_g=\sum_gm_gE_g$; se divide entre $E$. $\blacksquare$

∎

Dos poblaciones con tasas específicas idénticas pueden tener brutas muy distintas solo porque una es más vieja. Es lo que ocurre entre el Norte y el Sur en 2020. El Norte es joven (27,6 % de menores de 15 años y 7,3 % de 65 y más); el Sur es viejo (12,7 % y 19,1 %). La tasa bruta del Sur es de 9,80 por mil y la del Norte de 5,10, pero a casi todas las edades el Sur tiene la tasa más baja.

*Diagrama: **El Sur parece más mortal y es el más sano.** A la izquierda, la composición por edad del Norte y del Sur; a la derecha, sus tasas por edad. Abajo, las tasas brutas (5,10 y 9,80) y las estandarizadas con la población del país (7,75 y 6,09).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-7))

### La estandarización directa

**Definición 2.12** (tasa estandarizada directa). Dada una **población estándar** (*standard population*) con composición $w_g$ ($\sum w_g=1$), la **tasa estandarizada directa** (*directly standardized rate*) de una población con tasas $m_g$ es

$$
\text{TBM}^{\text{est}}=\sum_g w_g\,m_g.\tag{2.9}
$$

Es la tasa bruta que tendría la población si tuviera la composición por edad del estándar.

**Proposición 2.13** (propiedades de la estandarización). Sean $A$ y $B$ dos poblaciones con tasas $m^A_g$, $m^B_g$ y composiciones $c^A_g$, $c^B_g$. 1. $\text{TBM}^{\text{est}}$ es un promedio de las tasas específicas: queda entre $\min_gm_g$ y $\max_gm_g$. 2. Si $m^A_g=k\,m^B_g$ en todos los grupos, las tasas estandarizadas están en la razón $k$, sea cual sea el estándar. 3. (Descomposición) $\text{TBM}^A-\text{TBM}^B=\sum_g(c^A_g-c^B_g)\,\bar m_g+\sum_g(m^A_g-m^B_g)\,\bar c_g$, con $\bar m_g=\tfrac12(m^A_g+m^B_g)$ y $\bar c_g=\tfrac12(c^A_g+c^B_g)$: el primer sumando es el **efecto de composición** y el segundo, el **efecto de las tasas**. 4. Si $m^A_g<m^B_g$ en todos los grupos, entonces $\sum_gw_gm^A_g<\sum_gw_gm^B_g$ para todo estándar $w$.

**Demostración · [Proposición 2.13](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#mact02-prop-est).** (1) Los $w_g$ son no negativos y suman 1: la suma ponderada de números está entre su mínimo y su máximo. (2) $\sum_gw_gkm^B_g=k\sum_gw_gm^B_g$. (3) Se desarrolla $\sum_g\bigl(c^A_gm^A_g-c^B_gm^B_g\bigr)$ con la identidad $ab-cd=\tfrac12(a-c)(b+d)+\tfrac12(b-d)(a+c)$, que se comprueba abriendo los dos productos: $\tfrac12(ab+ad-cb-cd)+\tfrac12(ab+bc-ad-cd)=ab-cd$. Aplicada con $a=c^A_g$, $b=m^A_g$, $c=c^B_g$ y $d=m^B_g$ y sumada sobre $g$, da la fórmula. (4) Los $w_g$ son no negativos y suman 1, así que alguno es positivo y $\sum_gw_g(m^B_g-m^A_g)>0$. $\blacksquare$

∎

Con la población del país en 2020 como estándar, el Norte tiene $7{,}75$ por mil y el Sur, $6{,}09$: **el orden se invierte**. La descomposición dice por qué: de los $4{,}69$ por mil que el Sur tiene de más en la tasa bruta, $+6{,}58$ son efecto de la composición (es más viejo) y $-1{,}88$ el efecto de las tasas (es más sano). El estándar es una elección: la población del país es natural para comparar partes del país; para comparar países se usan estándares internacionales.

*Diagrama: **Estandarización directa, paso a paso.** Tasas específicas, pesos del estándar, suma de productos y comparación; con cinco grupos de edad para ver el cálculo, el Norte da 7,54 y el Sur 6,29 por mil (con 21 grupos de cinco años, 7,74 y 6,10; con edades simples, 7,75 y 6,09).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-8))

> **Laboratorio interactivo: Estandarización directa: compara la mortalidad de dos poblaciones con estructuras de edad distintas antes y después de estandarizar**
>
> Antes de ver nada, apuesta qué región tendrá la tasa estandarizada más baja con la población del país como estándar, y pulsa «Revelar». Después cambia el estándar (el país en 2020 o en 1950, el Norte, el Sur) y los grupos de edad (edades simples, grupos de cinco años, cinco grupos anchos, dos grupos o uno solo) y mira cómo se mueven las barras. Con un solo grupo, la estandarizada es la bruta. ¿Con cuántos grupos se invierte el orden? ¿Cambia el orden si el estándar es el Norte?
>
> Datos del país del curso en 2020 (ficticio). Tasa específica = defunciones / población del grupo. Estandarizada = Σ (peso del estándar × tasa específica). Con un solo grupo la estandarizada es la bruta: no se quitó nada. La tasa bruta usa la población al 1 de enero.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-lab-3

Cuando las tasas de una región tienen pocas defunciones y son inestables, o no se conocen por edad, se usa la **estandarización indirecta** (*indirect standardization*): se aplican las tasas del país a la población de la región para obtener las defunciones **esperadas**, y la **razón estandarizada de mortalidad** (*standardized mortality ratio*, SMR) es defunciones observadas entre esperadas. En 2020, el Norte esperaba 27 843 y observó 33 612 (SMR 1,207); el Sur esperaba 62 238 y observó 60 042 (0,965). Cuentan la misma historia. Una compañía de seguros hace lo mismo cuando compara las muertes de su cartera con las que daría una tabla ($A/E$, *actual/expected*, razón de observadas entre esperadas, que se retoma en la graduación de tasas).

## Mortalidad infantil y sus componentes endógeno y exógeno

La **tasa de mortalidad infantil** (*infant mortality rate*, TMI) mide las defunciones de menores de un año por cada mil nacidos vivos del mismo año:

$$
\text{TMI}=\frac{D_0}{B}.\tag{2.10}
$$

En 2020, $3\,096/260\,880=11{,}87$ por mil. Se separa en la **neonatal** (*neonatal*), del primer mes (1 966 defunciones, 7,54 por mil) y la **posneonatal** (*postneonatal*), del segundo al duodécimo (1 130, 4,33 por mil). El primer mes concentra el 63,5 % de las muertes del primer año. El denominador, los nacimientos del mismo año, es una simplificación: parte de las muertes de 2020 son de niños nacidos en 2019. La tasa central a los 0 años de los hombres pasó de 57,82 por mil en 1970 a 13,32 en 2020, y la de las mujeres, de 49,46 a 11,02.

Bourgeois-Pichat (1951) observó, con datos de varios países, que se separan dos tipos de muertes.

- Las **endógenas** (*endogenous*) vienen de la gestación y el parto: malformaciones, prematuridad, traumas del nacimiento. Se concentran en los primeros días y pesan poco después.
- Las **exógenas** (*exogenous*) vienen del ambiente: infecciones, accidentes, desnutrición. Aparecen a cualquier edad del primer año, con una intensidad que depende de la higiene y la atención médica.

Su método, empírico: las defunciones **acumuladas** desde el primer mes hasta la edad $n$ crecen casi linealmente con $\bigl[\ln(n+1)\bigr]^3$, y la recta, prolongada hasta $n=0$, corta el eje vertical en el número de muertes endógenas. En símbolos, $D(n)\approx D_{\text{end}}+\beta\,[\ln(n+1)]^3$ para $n$ a partir del primer mes.

*Diagrama: **Bourgeois-Pichat con los datos del país.** A la izquierda, las defunciones de cada mes de edad (1 966 en el primero y entre 66 y 128 después). A la derecha, las acumuladas contra $[\ln(n+1)]^3$: del segundo mes en adelante son casi una recta, que corta el eje vertical en 1 931.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-9))

Con los datos del país (por mes y no por día), la recta de los meses 2 a 12 corta el eje vertical en 1 931: el $62{,}4\,\%$ de las 3 096 defunciones sería endógeno y 1 165 exógenas. Con los meses 3 a 12 el corte es de 1 927 ($62{,}2\,\%$). El modelo que simuló el país tiene 62 %: el método lo recupera.

> **Laboratorio interactivo: Mortalidad infantil: reparte las muertes del primer año por edad en días y mira separarse la componente endógena de la exógena**
>
> Primero, con los 12 puntos del país por mes, mueve el mes desde el que se ajusta la recta (2 a 6) y mira cambiar el intercepto. Después pasa a la simulación por días de edad con semilla: elige el total de defunciones, la porción endógena verdadera y cuántos días se concentran las endógenas (τ), y compara el intercepto estimado con la porción verdadera. «Otra semilla» repite el azar. ¿Con 3 096 defunciones, cuánto se equivoca la estimación según la semilla? ¿Qué pasa si las endógenas se reparten durante más días?
>
> Modo «por mes»: los 12 puntos del país. Modo «por días»: simulación con semilla (mulberry32): las endógenas decaen como exp(−día/τ) en el primer mes y las exógenas siguen la forma de Bourgeois-Pichat, acumuladas lineales en [ln(n+1)]³; cada día es Poisson. La recta se ajusta del día 30 en adelante, como pide el método.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-lab-4

La separación dice dónde actuar: lo exógeno baja con agua potable, vacunas y atención; lo endógeno, con control del embarazo y cuidados neonatales. Al asegurador la mortalidad infantil le pesa poco en las primas, pero mucho en la **esperanza de vida al nacer**: en el país, $e_0$ de los hombres pasó de 66,59 a 76,21 años entre 1970 y 2020, en buena parte por el primer año.

## Migración interna e internacional: medición y limitaciones

Se distinguen la **migración internacional** (*international migration*), que cruza una frontera, y la **interna** (*internal migration*), que cambia de residencia dentro del país, por ejemplo entre el Norte, el Centro y el Sur. Para la población total del país solo cuenta la primera; para cada región, las dos. Las tasas son las del resto del capítulo, divididas entre los años-persona:

$$
\text{tasa de inmigración}=\frac{I}{E},\quad\text{de emigración}=\frac{E_m}{E},\quad\text{neta}=\frac{I-E_m}{E},\tag{2.11}
$$

(con $E_m$ los emigrantes, para no confundirlos con los años-persona $E$), y la **eficacia migratoria** (*migration effectiveness*) $\dfrac{|I-E_m|}{I+E_m}$, entre 0 (muchos movimientos que se compensan) y 1 (todo va en una dirección).

Medir es más difícil que definir. Hay cuatro fuentes.

| fuente | qué da | su límite |
|---|---|---|
| censo | lugar de nacimiento; residencia cinco años antes | mide **personas**, no movimientos; no ve a quien se mueve varias veces o muere |
| registros administrativos (fronteras, permisos, padrones) | movimientos, con fecha | cubren mal la salida y la migración irregular |
| encuestas de hogares | motivos, redes, remesas | muestras pequeñas para un fenómeno raro |
| ecuación compensadora | el saldo total del período | absorbe todos los errores de las otras medidas |

El **método residual** (*residual method*) es [(2.2)](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#eq:mact02-saldo). Una variante por edades, la de **supervivencia censal** (*census survival*), aplica la tabla de mortalidad a cada edad de un censo y compara con el siguiente: $M_x=P_{x+1}(t+1)-P_x(t)\,l_{x+1}/l_x$. Con ella el saldo de 2020 se reparte por edad: los emigrantes netos son adultos jóvenes, con el máximo a los 26 años (−823 personas) y el 71 % del saldo entre los 20 y 34. La suma por edades es $-14\,258$ frente a los $-17\,456$ de la ecuación.

*Diagrama: **La migración del país.** A la izquierda, el saldo de 2020 por edad de partida (método de supervivencia censal): emigración neta concentrada en los 20 a 34 años. A la derecha, el saldo implícito de cada año de 1950 a 2023: siempre negativo, entre −14 156 y −32 932, con el máximo de emigración en 2005.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#02-diagrama-10))

Esa diferencia de 3 198 personas muestra las **limitaciones**. Primero, el residuo absorbe todos los errores: un error de cobertura de solo $0{,}087\,\%$ en la población de 2021 (17 456 personas, de 20 116 187) vale tanto como todo el saldo. Segundo, los métodos por edad usan una tabla de período para seguir cohortes, y dejan fuera a los de 99 años y más. Tercero, las definiciones difieren: quien se va un mes no es emigrante para un registro y sí para otro. Cuarto, los censos no dicen cuándo ocurrió el movimiento. De ahí la regla: la migración se informa como un **saldo con margen de error** y se contrasta con varias fuentes.

Pesa igual: de 1950 a 2023 el saldo medio es de $-21\,616$ personas por año, y 1980–1999 y 2000–2019 suman $-480\,864$ y $-524\,766$. Proyectar 20 años sin migración, del 1 de enero de 2000 al de 2020, sobrestima la población en 524 766 personas, el 2,62 %. Quien proyecta ([cap. 3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html)) debe suponer una migración.

> **En la práctica.** **Dónde vive esto.** *World Population Prospects* trae fecundidad, mortalidad y migración neta de casi todos los países desde 1950, y la *Human Mortality Database*, exposiciones y defunciones por edad. En R, `demography` y `DemoTools` calculan tasas y tablas; en Python, `pandas`. El actuario usa estas tasas para elegir la tabla base de la población que asegura y para comparar grupos con la misma estandarización de sus razones $A/E$.

## Ejercicios

**Ejercicio 2.1** ★☆☆. En 2019 el país tenía $19\,879\,075$ habitantes al 1 de enero; hubo $261\,345$ nacimientos y $124\,612$ defunciones; la población del 1 de enero de 2020 fue $20\,000\,000$. Calcula el saldo migratorio implícito y las tasas de crecimiento natural, migratorio y total, por mil.

**Pista.** Despeja $M$ en [(2.1)](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#eq:mact02-comp) y divide cada término entre la población inicial.

**Solución.** $M=20\,000\,000-19\,879\,075-261\,345+124\,612=-15\,808$. Crecimiento natural: $136\,733/19\,879\,075=6{,}88$ por mil; migratorio, $-0{,}80$; total, $6{,}08$ por mil.

**Ejercicio 2.2** ★☆☆. Calcula la tasa bruta de mortalidad de 2020 ($127\,237$ defunciones) con tres denominadores: la población al 1 de enero ($20\,000\,000$), los años-persona ($19\,936\,466$) y el promedio de las dos poblaciones ($20\,058\,093$). ¿Cuál usan las tablas del curso?

**Pista.** Divide las defunciones entre cada denominador y multiplica por mil.

**Solución.** $6{,}36$, $6{,}38$ y $6{,}34$ por mil; las tablas usan los años-persona. La diferencia es pequeña, pero al restarla de la natalidad ($13{,}04$) da $6{,}66$ o $6{,}68$: por eso hay que fijar la base.

**Ejercicio 2.3** ★☆☆. Las tasas de fecundidad de 1980 (por mil) fueron 71,02; 163,38; 232,95; 180,13; 77,49; 17,06 y 2,28, de los 15-19 a los 45-49. Calcula la TGF y la TBR con $a=0{,}4878$, y compara con 2020.

**Pista.** $\text{TGF}=5\sum f_g$, con las tasas en hijos por mujer (divide entre 1 000).

**Solución.** $\sum f_g=0{,}74431$, $\text{TGF}=3{,}722$ y $\text{TBR}=0{,}4878\cdot3{,}722=1{,}815$. En 2020, 1,823 y 0,8891: la TGF se redujo a la mitad.

**Ejercicio 2.4** ★★☆. Demuestra que si $m^A_g=k\,m^B_g$ en cada grupo y la población $A$ tiene la composición de $B$, entonces $\text{TBM}^A=k\,\text{TBM}^B$; y que si las composiciones difieren, la razón de tasas brutas puede ser distinta de $k$. Da un ejemplo con dos grupos.

**Pista.** Usa [(2.8)](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#eq:mact02-tbm). Para el ejemplo, toma $k=1$: tasas idénticas y composiciones distintas.

**Solución.** Con la misma composición $c$, $\text{TBM}^A=\sum_gc_gkm^B_g=k\,\text{TBM}^B$. Con $k=1$, tasas $m=(1;\,20)$ por mil y composiciones $A=(0{,}9;\,0{,}1)$, $B=(0{,}5;\,0{,}5)$: $\text{TBM}^A=2{,}9$ y $\text{TBM}^B=10{,}5$. Las tasas son iguales y las brutas están en razón $3{,}6$.

**Ejercicio 2.5** ★★☆. Dos poblaciones tienen tasas (por mil) $A=(2;\,20)$ y $B=(3;\,12)$ en jóvenes y viejos. Calcula las tasas estandarizadas con los estándares $(0{,}9;\,0{,}1)$ y $(0{,}5;\,0{,}5)$. ¿Qué enseña?

**Pista.** Es $\sum w_gm_g$ con cada estándar.

**Solución.** Con $(0{,}9;\,0{,}1)$: $A=1{,}8+2=3{,}8$ y $B=2{,}7+1{,}2=3{,}9$; $A$ es menor. Con $(0{,}5;\,0{,}5)$: $A=1+10=11$ y $B=1{,}5+6=7{,}5$; $B$ es menor. Las curvas de tasas se cruzan, y el orden depende del estándar. Cuando una población tiene tasas menores en todas las edades, gana con cualquier estándar (propiedad 4 de la proposición). El Norte y el Sur se cruzan en unas pocas edades, así que esa propiedad no los cubre: el orden se calcula, y con el estándar del país el Sur sale más sano.

**Ejercicio 2.6** ★★☆. Calcula la TGF de reemplazo con $a=100/205$ si la supervivencia media de las madres es 0,99 y 0,90. ¿Qué dice sobre los países con alta mortalidad?

**Pista.** Usa [(2.6)](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html#eq:mact02-reemplazo).

**Solución.** Con 0,99: $1/(0{,}4878\cdot0{,}99)=2{,}071$; con 0,90: $2{,}278$. Un país con mortalidad alta necesita más hijos por mujer para reemplazarse, y por eso «2,1» es una cifra de países de baja mortalidad.

**Ejercicio 2.7** ★★☆. Con las defunciones acumuladas del país por mes ($1\,966;\ 2\,032;\ 2\,127;\ 2\,221;\ 2\,322$ y los demás), ajusta la recta de Bourgeois-Pichat con los meses 3 a 12 y estima las endógenas. Compáralas con las del ajuste desde el mes 2 (1 931).

**Pista.** Con `numpy.polyfit(np.log(n + 1) ** 3, acumuladas, 1)`, el intercepto es el segundo coeficiente. Las defunciones por mes están en `act.infantil2020()`.

**Solución.** El intercepto es de 1 927 ($62{,}2\,\%$ de 3 096), cuatro menos que con el mes 2. La estimación casi no depende de dónde empieza el ajuste, lo que apoya la linealidad.

**Ejercicio 2.8** ★★★. Aplica la descomposición de la propiedad 3 a la mortalidad del Norte ($A$) y el Sur ($B$) en 2020 con dos grupos: menores de 40 años y de 40 en adelante. Con tasas (por mil) $N=(1{,}096;\,13{,}055)$ y $S=(0{,}803;\,16{,}584)$ y composiciones $N=(0{,}665;\,0{,}335)$, $S=(0{,}430;\,0{,}570)$, calcula las dos tasas brutas y comprueba que los efectos suman la diferencia.

**Pista.** Calcula las dos tasas brutas y, para cada efecto, los promedios $\bar m_g$ y $\bar c_g$.

**Solución.** $\text{TBM}^N=0{,}665\cdot1{,}096+0{,}335\cdot13{,}055=5{,}10$ y $\text{TBM}^S=0{,}430\cdot0{,}803+0{,}570\cdot16{,}584=9{,}80$; la diferencia $N-S$ es $-4{,}70$. Composición: $(0{,}235)(0{,}9495)+(-0{,}235)(14{,}82)=-3{,}26$. Tasas: $(0{,}293)(0{,}5475)+(-3{,}529)(0{,}4525)=-1{,}44$. Suma: $-4{,}70$. Casi toda la diferencia es de composición. Con dos grupos tan anchos, la tasa del Sur a los 40 y más (16,58) supera a la del Norte (13,06) porque tiene más gente de 65 y más: los grupos anchos dejan estructura sin controlar, y conviene estandarizar con grupos finos.

**Ejercicio 2.9** ★★★. Un censo de 2021 sobrestima la población en $\epsilon$ (error relativo). ¿Qué $\epsilon$ borra por completo el saldo migratorio de 2020 ($-17\,456$)? ¿Y si $\epsilon=0{,}5\,\%$? Explica por qué el saldo implícito es poco fiable para países chicos.

**Pista.** La población observada pasa a ser $P(2021)(1+\epsilon)$ y el saldo implícito cambia en $\epsilon P(2021)$.

**Solución.** El saldo cambia en $\epsilon\cdot20\,116\,187$, que vale $17\,456$ cuando $\epsilon=0{,}087\,\%$. Con $\epsilon=0{,}5\,\%$ el saldo cambia en $100\,581$, cinco veces y media (5,8) el saldo verdadero. Los errores de cobertura de un censo son del orden de 1 % o más: el saldo implícito, que es una diferencia de números enormes, tiene un error relativo gigante.

## Con la IA

### Prompt para la IA: Revisa mi estandarización

```
Te paso las defunciones y la población por grupo quinquenal de dos regiones (o dos años) y una población estándar. Calcula las tasas brutas, las específicas y las estandarizadas directas y la razón estandarizada de mortalidad; descompón la diferencia en efecto de composición y de tasas; dime si el orden cambia con otro estándar o con grupos más anchos. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame la TNR con un ejemplo

```
Con las tasas de fecundidad por edad de un país que te doy, calcula la TGF, la TBR y la TNR, explica qué significa que la TNR sea 0,87 y qué TGF daría el reemplazo, y por qué la población puede crecer aunque la TNR sea menor que 1.
```

## La idea clave

La población cambia por tres puertas y la ecuación compensadora $P(t+1)=P(t)+B-D+M$ las junta: lo que no se mide se despeja, y el saldo migratorio absorbe los errores de todo lo demás. La fecundidad se resume en la TGF ($5\sum f_g=1{,}823$), la TBR ($0{,}8891$) y la TNR ($0{,}8700$), que descuenta la mortalidad: el reemplazo exige $\text{TGF}=1/(a\bar S)=2{,}095$, y con TNR menor que 1 la población termina por decrecer ($r\approx\ln\text{TNR}/T=-0{,}46\,\%$) aunque hoy crezca por su estructura. La tasa bruta de mortalidad es un promedio de las específicas ponderado por la composición, y por eso el Sur parece más mortal (9,80 contra 5,10) y estandarizado es el más sano (6,09 contra 7,75). La mortalidad infantil (11,87 por mil) se separa en endógena (62 %) y exógena con la recta de Bourgeois-Pichat, y la migración solo se ve como saldo.

*Comparar tasas brutas de poblaciones distintas engaña: hay que quitar el efecto de la estructura por edad.*

## Pruébate

### Pruébate

- **¿Qué dice la ecuación compensadora?**
  Respuesta: $P(t+1)=P(t)+B-D+M$: la población crece con los nacimientos y el saldo migratorio y decrece con las defunciones.
- **¿Cómo se obtiene el saldo migratorio en la práctica?**
  Respuesta: Se despeja: $M=P(t+1)-P(t)-B+D$; por eso absorbe todos los errores de las otras medidas.
- **¿Qué mide la TGF y por qué es una cohorte sintética?**
  Respuesta: Los hijos que tendría una mujer con las tasas por edad de un año; no sigue a ninguna generación real.
- **¿Por qué el reemplazo no es exactamente 2,1?**
  Respuesta: Porque depende de la proporción de niñas y de la supervivencia: $1/(a\bar S)$; con $a=0{,}4878$ y $\bar S=0{,}9785$ vale 2,095.
- **¿Por qué la tasa bruta de mortalidad engaña al comparar?**
  Respuesta: Es un promedio de las tasas específicas ponderado por la composición de edad: una población vieja parece más mortal sin serlo.
- **¿Qué es una tasa estandarizada directa?**
  Respuesta: La tasa bruta que tendría una población con la composición por edad de un estándar: $\sum w_gm_g$.
- **¿Qué separa Bourgeois-Pichat en la mortalidad infantil?**
  Respuesta: Las defunciones endógenas (el intercepto de la recta de las acumuladas contra $[\ln(n+1)]^3$) de las exógenas.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el efecto de calendario (*tempo effect*) en la TGF de período y cómo lo corrigen Bongaarts y Feeney?
   Pista: busca «Bongaarts Feeney tempo-adjusted total fertility rate».
2. ¿Cómo se estima la fecundidad pasada con un solo censo, por el método de los hijos propios (*own children*)?
   Pista: busca «own-children method fertility estimation census».
3. ¿Cómo se calcula la tasa de mortalidad infantil exacta con triángulos de Lexis, separando las generaciones de dos años?
   Pista: busca «infant mortality rate Lexis triangles cohort denominator».
4. ¿Qué es la razón de mortalidad materna y por qué se mide por 100 000 nacidos vivos y no por mil?
   Pista: busca «maternal mortality ratio definition WHO».
5. ¿Qué es el modelo logit de Brass para tablas de mortalidad con datos deficientes?
   Pista: busca «Brass relational logit life table model».

## Para saber más

### Para saber más

- [World Population Prospects](https://population.un.org/wpp/) · estimaciones y proyecciones de fecundidad, mortalidad y migración de las Naciones Unidas, de libre acceso, en inglés
- [Human Mortality Database](https://www.mortality.org/) · exposiciones y defunciones por edad de países con buenos registros, con registro gratuito, en inglés
- [Protocolo de métodos de la Human Mortality Database](https://www.mortality.org/File/GetDocument/Public/Docs/MethodsProtocolV6.pdf) · cómo se calculan tasas y tablas con exposiciones, en inglés
- [Total fertility rate](https://en.wikipedia.org/wiki/Total_fertility_rate) · la TGF, el nivel de reemplazo y los datos por país, en inglés
- [Age adjustment](https://en.wikipedia.org/wiki/Age_adjustment) · la estandarización por edad directa e indirecta, en inglés
- [Standardized mortality ratio](https://en.wikipedia.org/wiki/Standardized_mortality_ratio) · la razón observadas entre esperadas, en inglés
- [Preston, Heuveline y Guillot: Demography, Measuring and Modeling Population Processes](https://www.wiley.com/en-us/Demography%3A+Measuring+and+Modeling+Population+Processes-p-9781557864512) · el texto de referencia de la demografía formal
