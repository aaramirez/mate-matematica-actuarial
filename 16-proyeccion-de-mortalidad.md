---
titulo: "Proyección de mortalidad y riesgo de longevidad"
curso: "Matemática actuarial"
posicion: "Capítulo 16 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Proyección de mortalidad y riesgo de longevidad

*La tabla de mortalidad con que se vende una renta de jubilación se construyó con el pasado, pero la renta se paga en el futuro, y la mortalidad no se queda quieta. En el país del curso, la tasa de mortalidad a los 65 años cayó de 19,7 a 11,2 por mil entre 1970 y 2024, y la esperanza de vida a esa edad subió de 15,9 a 19,3 años, unas tres semanas por año. El modelo de **Lee-Carter**, log mₓ,ₜ = aₓ + bₓ kₜ, resume los 55 años de la superficie de mortalidad (55 años por 101 edades) en un solo índice kₜ: un componente explica el **92,47 %** de la variación, k baja casi en línea recta con una deriva de **−1,1340** por año y una desviación de **1,0731**, y la esperanza de vida a los 65 años pasa de **19,30 en 2024 a 20,52 en 2044** (intervalo del 95 %: 20,02 a 21,02). El capítulo estima el modelo con la descomposición en valores singulares, proyecta el índice como un paseo aleatorio con deriva, presenta a Cairns-Blake-Dowd, y mide qué le hace esa mejora a la renta de Emilia: su ä₆₅ con la SULT, 13,549790 sin mejora, pasa a **14,347186** si la mortalidad mejora al ritmo del país hasta 2058, y la prima única de hoy sube de 34 519,80 a **37 058,86** dólares (7,36 %). Cierra con la diferencia entre el riesgo de cada persona, que se diversifica con más vidas, y el de la tendencia, que no.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores usaron una **tabla de período**: una foto de la mortalidad de un año. Una persona de 65 años no vivirá, sin embargo, con la mortalidad de este año, sino con la del año siguiente a los 66, la de dos años después a los 67, y así hasta el final. Si la mortalidad no cambiara, daría lo mismo; pero baja, y baja de forma sostenida, de modo que una tabla fija **subestima cuánto vivirá la gente** y, con ella, el valor de una renta vitalicia. Este capítulo trata de cómo se proyecta esa baja y de cuánto cuesta equivocarse.

**Observación 16.1** (El caso de Emilia). **Emilia Tobar** (ficticia) cumple 35 años el 1 de marzo de 2028 y entra a **Seguros Ejemplo**. Su renta de jubilación del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html), 1 000 dólares al mes desde los 65 años (el 1-3-2058), se calculó con la SULT (*Standard Ultimate Life Table*, la tabla de asegurados de la *Society of Actuaries*), que es una foto: con ella, $\ddot a_{65}=13{,}549790$ y la renta cuesta 157 043,47 dólares el día en que empieza. Pero Emilia cumplirá 65 años dentro de treinta años, y para entonces la mortalidad habrá mejorado. La pregunta del capítulo es cuánto sube el costo de su renta si esa mejora sigue el ritmo del país, y qué parte de la incertidumbre se puede diversificar. Aquí se usa la superficie de mortalidad del país ficticio de 1970 a 2024, y la SULT para la renta de Emilia.

> **Imagínalo así.** El nivel de un río durante una sequía larga. Una tabla de período es la foto del nivel de hoy; se planea el riego como si no cambiara. Pero el río baja un poco cada año, con sobresaltos. Proyectar es dibujar la línea de tendencia y un abanico alrededor, que se abre con la distancia. Y hay dos incertidumbres distintas: cuánto agua tomará cada vecino (que se compensa entre muchos vecinos) y cuánto bajará el río (que le toca a todos a la vez).

## Tablas de período y de cohorte: la superficie de mortalidad sobre el diagrama de Lexis

La mortalidad depende de dos relojes a la vez: la **edad** $x$ y el **año** $t$. La tasa central de mortalidad $m_{x,t}$ (defunciones sobre años-persona vividos, [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)) es entonces una superficie sobre el plano edad-año, el **diagrama de Lexis** (*Lexis diagram*): una persona es una línea diagonal que sube un año de edad por cada año calendario. Con los datos del país (ambos sexos, 1970 a 2024, edades 0 a 100) esa superficie es una matriz de 55 por 101 números.

*Diagrama: **Período y cohorte en el diagrama de Lexis.** A la izquierda, el plano año-edad entre 2021 y 2036 y entre los 62 y los 78 años; hasta 2024 hay datos y desde 2025 las tasas son proyectadas con Lee-Carter. La columna verde es la tabla de período de 2024; la diagonal roja es la cohorte de 1959, que cumple 65 años en 2024. A la derecha, la probabilidad de morir en el año a cada edad de 65 a 95 con las dos tablas: la de cohorte, que recorre años futuros de mortalidad menor, queda por debajo, y su esperanza de vida a los 65 años es de 20,09 frente a 19,33.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-1))

Hay dos maneras de cortar la superficie. Una **tabla de período** (*period life table*) toma una columna: las tasas de todas las edades de un mismo año $t$, y calcula con ellas $l_x$, $\mathring e_x$ y lo demás como si esa mortalidad fuera a durar para siempre. Una **tabla de cohorte** (*cohort life table*) toma una diagonal: las tasas $m_{x_0+k,\,t_0+k}$ que enfrenta una misma generación año tras año. La de período es observable; la de cohorte, para quien aún vive, requiere **proyectar** las celdas de años futuros. La esperanza de vida a los 65 años del país es de $19{,}33$ con la tabla de período de 2024, pero la cohorte nacida en 1959, que cumple 65 en 2024, vivirá con tasas cada año menores y llega a $20{,}09$: 0,75 años más. El cálculo de una renta es siempre un cálculo de cohorte.

*Diagrama: **La superficie vista desde arriba.** Isolíneas suavizadas de la tasa de mortalidad $m$ (de 2 a 200 por mil) para las edades 30 a 100 entre 1970 y 2024. Todas suben hacia la derecha: la misma tasa se alcanza cada año a una edad más alta. La vertical verde es el período 2024 y la diagonal roja la cohorte de 1959; la línea de puntos señala los 65 años, donde la tasa pasa de 19,7 a 11,2 por mil.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-2))

> **Laboratorio interactivo: Superficie de mortalidad: recorre años y edades sobre el diagrama de Lexis y sigue una cohorte en diagonal**
>
> Con los deslizadores de año (1970 a 2024) y de edad (0 a 100), el laboratorio dibuja el mapa de calor de log m con los datos del país, marca la tabla de período (vertical), la edad (horizontal) y la cohorte que pasa por la celda (diagonal), y compara abajo la curva log m por edad del año elegido, la de 1970 y la de la cohorte observada. Antes de mover nada, apuesta en cuánto cayó la mortalidad a la edad elegida entre 1970 y 2024 y revela la respuesta. El botón «El caso» pone 65 años en 2024: m = 11,231 por mil, e₆₅ de período 19,33. ¿A qué edades cayó más la tasa? ¿Por qué no se puede completar la tabla de cohorte de quien tiene 65 años en 2024 con solo los datos observados? ¿Cuántos años de la cohorte de 1959 se observan?
>
> Datos del país (ambos sexos, edades 0 a 100). En el mapa, cada celda es una edad y un año; cuanto más oscura, mayor es log m. La vertical verde es una tabla de período, la diagonal roja es una cohorte. El año de nacimiento de la cohorte es t − x. La esperanza de vida de período usa las tasas centrales del año con a = ½ y el intervalo abierto en los 100 años.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-lab-1

## Factores de mejora de mortalidad y las escalas de mejora

La baja de la mortalidad se mide con el **factor de mejora** (*mortality improvement factor*): la reducción relativa anual de la tasa de una edad,

$$
r_{x,t}=1-\frac{m_{x,t+1}}{m_{x,t}}.\tag{16.1}
$$

Si $r$ es constante, $m_{x,t+s}=m_{x,t}\,(1-r)^s$: una mejora del 1 % anual reduce la tasa a la mitad en unos 69 años. Con los datos del país, la tasa media geométrica de mejora entre 1970 y 2024 fue de 3,0 % anual en el primer año de vida, 1,0 % a los 20, 1,1 % a los 40, 1,0 % a los 65, 0,7 % a los 80 y 0,5 % a los 95: **no es la misma para todas las edades** y baja con la edad. Una **escala de mejora** (*improvement scale*) es una tabla de esos porcentajes por edad (y a veces por año) que se aplica a una tabla base para llevarla al futuro; las publican las sociedades de actuarios (la *Society of Actuaries*, SOA, en Estados Unidos, y el *Continuous Mortality Investigation*, CMI, en el Reino Unido) y dan lugar a las **tablas generacionales** (*generational life tables*).

*Diagrama: **La mortalidad baja casi en todas las edades, a ritmos distintos.** A la izquierda, log m por edad en 1970, 1990, 2010 y 2024, con la forma de bañera: cada curva queda por debajo de la anterior. A la derecha, la mejora anual por edad entre 1970 y 2024: puntos observados y, en línea, la que implica Lee-Carter. Esa curva es una escala de mejora.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-3))

En este capítulo se fija una escala única, que sale del modelo de la sección siguiente. **La escala del país** es $r_y=1-\exp(-1{,}1340\,b_y)$, con $b_y$ el coeficiente de Lee-Carter de la edad $y$: 1,12 % a los 65 años, 0,99 % a los 20, 1,16 % a los 40, 0,71 % a los 80 y 0,46 % a los 95. Para aplicarla a la SULT se toma la SULT como la mortalidad de 2028 (la fecha del hilo del curso) y se multiplica la fuerza de mortalidad de la edad $y$ en el año calendario $s$ por el factor

$$
f(y,s)=\exp\!\bigl(-b_y\cdot1{,}1340\,(s-2028)\bigr),\tag{16.2}
$$

para $s\ge2028$ (y por $(1-g)^{s-2028}$ si se prefiere una mejora uniforme $g$). Es una convención didáctica: la SULT es una tabla «última» de asegurados y no tiene año; el cap. 19 y el 21 vuelven a usar esta escala.

## El modelo de Lee-Carter: log mₓ,ₜ = aₓ + bₓ kₜ y sus restricciones de identificación

Lee y Carter (1992) propusieron explicar toda la superficie con **un solo índice del tiempo**. El **modelo de Lee-Carter** (*Lee-Carter model*) escribe

$$
\log m_{x,t}=a_x+b_x\,k_t+\varepsilon_{x,t},\tag{16.3}
$$

con tres piezas: $a_x$, la **forma media** de la mortalidad por edad (el promedio de $\log m_{x,t}$ en el tiempo); $k_t$, el **índice de mortalidad** del año $t$, que baja cuando la mortalidad mejora; y $b_x$, la **sensibilidad** de la edad $x$ al índice: cuánto cambia $\log m$ en esa edad cuando $k$ cambia en una unidad. El error $\varepsilon_{x,t}$ es lo que el modelo no explica. La mejora anual de la edad $x$ resulta constante en el tiempo, $1-e^{b_x\Delta k}$ con $\Delta k<0$ el cambio anual de $k$, y mayor donde $b_x$ es mayor.

**Definición 16.2** (restricciones de identificación). Los parámetros de [(16.3)](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#eq:mact16-lc) no están identificados: para cualquier constante $c\ne0$, $(a_x,\,b_x/c,\,c\,k_t)$ y $(a_x-b_x c,\,b_x,\,k_t+c)$ dan exactamente las mismas tasas. Se fijan con

$$
\sum_x b_x=1,\qquad \sum_t k_t=0.\tag{16.4}
$$

La primera fija la escala de $k$ y la segunda su origen.

Con $\sum_tk_t=0$, $a_x$ es exactamente el promedio de $\log m_{x,t}$ sobre los años (se verá en la sección siguiente). Con los datos del país, $a_x$ va de $-3{,}72$ al nacer a $-0{,}87$ a los 100 años, con el mínimo en la adolescencia; $b_x$ es máximo al nacer (0,02628) y baja a 0,00992 a los 65 y 0,00395 a los 100; y $k_t$ baja de $29{,}226$ en 1970 a $-32{,}008$ en 2024.

*Diagrama: **Lee-Carter, de los datos al pronóstico de la renta.** Los datos son la matriz de log m; se resta el promedio por edad y se descompone por valores singulares; el primer par de vectores da $b_x$ y $k_t$ con $\sum b=1$ y $\sum k=0$; opcionalmente se reestima $k_t$ año a año para que las muertes esperadas igualen las observadas; se proyecta $k_t$ como paseo con deriva; se reconstruyen las tasas $\exp(a_x+b_xk_T)$ y se calcula $e_{65}$ y la renta. Abajo, las cifras del país en cada paso y las dos restricciones.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-4))

*Diagrama: **Los tres parámetros del país.** $a_x$ (la bañera media, de $-3{,}72$ a $-0{,}87$), $b_x$ (la sensibilidad, que baja con la edad con una joroba entre los 40 y los 60 años) y $k_t$ (el índice, casi una recta con deriva $-1{,}134$ por año).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-5))

## Estimación por descomposición en valores singulares: por qué el primer vector singular da bₓ y kₜ (demostración)

Se estima el modelo ajustando $a_x$, $b_x$ y $k_t$ a la matriz $Y$ de los $\log m_{x,t}$ por mínimos cuadrados. El centro es $a_x$: si $\sum_tk_t=0$, derivar $\sum_t(Y_{t,x}-a_x-b_xk_t)^2$ respecto de $a_x$ da $a_x=\frac1T\sum_tY_{t,x}$, el promedio de la columna. Queda la matriz **centrada** $Z_{t,x}=Y_{t,x}-a_x$, cuyas columnas suman cero, y hay que aproximarla por un producto $k_t b_x$: una matriz de **rango 1**. La **descomposición en valores singulares** (SVD, *singular value decomposition*; se desarrolla en [Álgebra lineal avanzada](https://aaramirez.github.io/mate-algebra-lineal-avanzada/12-valores-singulares.html)) escribe $Z=\sum_j\sigma_j\,u_jv_j^{\top}$ con $\sigma_1\ge\sigma_2\ge\dots\ge0$ y vectores $u_j$ (de años) y $v_j$ (de edades) ortonormales.

**Teorema 16.3** (el mejor rango 1). Sea $Z$ una matriz real de $T\times X$ con valores singulares $\sigma_j$ y vectores $u_j$, $v_j$ como arriba, y $\sigma_1>\sigma_2$. Entre todos los vectores $u\in\mathbb R^T$, $v\in\mathbb R^X$, la suma de cuadrados $\|Z-uv^{\top}\|_F^2=\sum_{t,x}(Z_{t,x}-u_tv_x)^2$ se minimiza en $u v^\top=\sigma_1u_1v_1^{\top}$. Además, $\|Z\|_F^2=\sum_j\sigma_j^2$ y el error mínimo es $\sum_{j\ge2}\sigma_j^2$.

**Demostración · [Teorema 16.3](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#mact16-svd).** Fija $v$ con $\|v\|=1$ (la escala se absorbe en $u$). Para ese $v$, el $u$ que minimiza $\|Z-uv^\top\|^2$ es el de mínimos cuadrados, $u=Zv$ (cada fila $Z_t$ se aproxima por $u_tv^\top$ con $u_t=Z_tv$). Con él, $\|Z-Zvv^{\top}\|^2=\|Z\|^2-\|Zv\|^2$, porque $vv^\top$ es una proyección. Minimizar el error es entonces **maximizar** $\|Zv\|^2=v^\top Z^\top Zv$ sobre los $v$ unitarios. La matriz $Z^\top Z$ es simétrica con autovalores $\lambda_j=\sigma_j^2$ y autovectores $v_j$; escribiendo $v=\sum_jc_jv_j$ con $\sum c_j^2=1$, queda $v^\top Z^\top Zv=\sum_j\sigma_j^2c_j^2\le\sigma_1^2$, con igualdad si y solo si $v=\pm v_1$ (aquí se usa $\sigma_1>\sigma_2$). Entonces $u=Zv_1=\sigma_1u_1$ y la mejor aproximación es $\sigma_1u_1v_1^\top$. Por último, $\|Z\|_F^2=\operatorname{tr}(Z^\top Z)=\sum_j\sigma_j^2$, y al restar $\sigma_1^2$ queda el error. $\blacksquare$

∎

De aquí salen los estimadores: $k_tb_x=\sigma_1u_{1,t}v_{1,x}$ y, para cumplir $\sum_xb_x=1$, se toma

$$
\hat b_x=\frac{v_{1,x}}{\sum_{x'}v_{1,x'}},\qquad \hat k_t=\sigma_1\,u_{1,t}\sum_{x'}v_{1,x'}.\tag{16.5}
$$

La otra restricción se cumple sola: como cada columna de $Z$ suma cero, $\mathbf 1^\top Z=0$; y $\mathbf 1^\top u_1=\mathbf 1^\top Zv_1/\sigma_1=0$, es decir, $\sum_t\hat k_t=0$.

*Diagrama: **Un componente se lleva casi todo.** A la izquierda, el porcentaje de la variación que explica cada componente: 92,47 % el primero y menos de 0,6 % cada uno de los siguientes. En el centro, el error cuadrático medio de log m con 0 a 4 componentes: 0,1956 con solo $a_x$, 0,0537 con uno y 0,0482 con cuatro. A la derecha, el log m a los 65 años observado y su ajuste con un componente.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-6))

Con los datos del país, el primer componente explica **92,47 %** de la variación de $\log m$ después de quitar $a_x$; $\sigma_1=14{,}0161$ y $\sigma_2=1{,}0655$. Los siguientes explican 0,53 %, 0,47 % y 0,45 %: bajar el error de 0,0537 a 0,0482 con tres componentes más no justifica los parámetros extra.

**Cómo se calcula.** La **iteración de potencias** (*power iteration*) multiplica un vector por $Z^\top Z$ y lo normaliza una y otra vez; converge a $v_1$ a la velocidad $(\sigma_2/\sigma_1)^2=0{,}0058$ por paso, de modo que bastan seis pasos. Con $v_1$ se obtiene $u_1=Zv_1/\sigma_1$, y restando $\sigma_1u_1v_1^\top$ («deflación») se sigue con el siguiente: es lo que hace el laboratorio; `numpy.linalg.svd` usa otro algoritmo. Lee y Carter agregan un segundo paso: reestimar cada $k_t$ para que las defunciones esperadas $\sum_xE_{x,t}\,e^{a_x+b_xk}$ igualen las observadas. Con los datos del país mueve $k_{2024}$ de $-32{,}008$ a $-32{,}655$ y $e_{65}$ de 19,30 a 19,34, que coincide con lo observado (19,33).

> **Laboratorio interactivo: Lee-Carter por SVD: descompón una matriz de log-tasas y mira aₓ, bₓ y kₜ; cambia el número de componentes y mira el error**
>
> El laboratorio toma los datos de la superficie del país (55 años por 101 edades), calcula $a_x$, centra la matriz y obtiene la descomposición por iteración de potencias con deflación (hasta cuatro componentes). Con el deslizador de componentes usadas (1 a 4) y el de año, dibuja el log m observado, el ajustado y $a_x$ de ese año; el índice $k_t$ junto a las componentes siguientes, que son pequeñas; y el error cuadrático medio para 0 a 4 componentes. La lectura da el porcentaje explicado, $\sigma_1$, los pasos de la iteración, $k_{1970}$, $k_{2024}$, la deriva y la desviación. El botón «El caso del país» pone un componente: 92,47 %, $k_{1970}=29{,}226$ y $k_{2024}=-32{,}008$. ¿Cuánto baja el error al pasar de uno a dos componentes? ¿Cuál es la edad con mayor $b_x$ y qué dice de la mejora de esa edad? ¿Con qué año el ajuste de $e_{65}$ está más lejos de lo observado?
>
> Se arma la matriz Z = log m − aₓ (55 años × 101 edades) y se halla su descomposición en valores singulares por iteración de potencias con deflación: v ← ZᵀZv normalizado hasta que deje de cambiar, y luego se resta σ·u·vᵀ y se repite. El primer componente da bₓ = v₁/Σv₁ y kₜ = σ₁·u₁·Σv₁. Los datos tienen log m redondeado a 4 decimales: las cifras difieren de las del script en la cuarta cifra.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-lab-2

## El índice kₜ como paseo aleatorio con deriva: pronóstico e intervalos

Una vez estimados $a_x$ y $b_x$, todo el futuro está en $k_t$, una serie de tiempo. Su gráfica es casi una recta; las diferencias $\Delta k_t=k_t-k_{t-1}$ oscilan alrededor de $-1{,}134$. Lee y Carter la modelaron como un **paseo aleatorio con deriva** (*random walk with drift*, ARIMA(0,1,0) con constante; ARIMA, *AutoRegressive Integrated Moving Average*, modelo autorregresivo integrado de medias móviles, está en [Series de tiempo](https://aaramirez.github.io/mate-series-de-tiempo/07-arima.html)):

$$
k_{t}=k_{t-1}+\varphi+\sigma\,Z_t,\qquad Z_t\ \text{independientes},\ N(0,1).\tag{16.6}
$$

Con $T=55$ años hay $T-1=54$ diferencias.

**Proposición 16.4** (la deriva estimada y el error del pronóstico). (a) El estimador de máxima verosimilitud de $\varphi$ es $\hat\varphi=(k_T-k_1)/(T-1)$ y $\operatorname{Var}(\hat\varphi)=\sigma^2/(T-1)$. (b) Con $\sigma$ conocida, el valor $k_{T+h}$ tiene, dado el pasado, distribución $N\bigl(k_T+h\varphi,\ h\sigma^2\bigr)$, y el error de pronóstico con $\hat\varphi$ en lugar de $\varphi$ tiene varianza $h\sigma^2+h^2\sigma^2/(T-1)$.

**Demostración · [Proposición 16.4](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#mact16-deriva).** (a) Las diferencias $\Delta k_t$ son independientes $N(\varphi,\sigma^2)$. La verosimilitud en $\varphi$ es máxima donde $\sum_t(\Delta k_t-\varphi)^2$ es mínima, es decir, en el promedio $\hat\varphi=\frac1{T-1}\sum_{t=2}^T\Delta k_t$; la suma se telescopa y da $(k_T-k_1)/(T-1)$. Su varianza es $(T-1)\sigma^2/(T-1)^2=\sigma^2/(T-1)$. (b) Por [(16.6)](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#eq:mact16-rw), $k_{T+h}=k_T+h\varphi+\sigma\sum_{j=1}^hZ_{T+j}$, y la suma de $h$ normales independientes es $N(0,h)$. Con $\hat\varphi$ en lugar de $\varphi$, el error de pronóstico es $\sigma\sum_jZ_{T+j}-h(\hat\varphi-\varphi)$: los dos términos son independientes (el primero usa el futuro y el segundo el pasado), de modo que las varianzas suman, $h\sigma^2+h^2\sigma^2/(T-1)$. $\blacksquare$

∎

Con los datos del país, $\hat\varphi=(-32{,}008-29{,}226)/54=-1{,}1340$ y $\hat\sigma=1{,}0731$ (con el divisor $T-2$ de las diferencias menos su promedio). El **pronóstico** de $k_{2044}$ es $-32{,}008-20\cdot1{,}1340=-54{,}687$, con intervalo del 95 % $\pm1{,}96\,\hat\sigma\sqrt{20}=\pm9{,}406$, de $-64{,}093$ a $-45{,}281$. Con la incertidumbre de $\hat\varphi$, el intervalo sube a $\pm11{,}011$. Con las tasas $m_{x,2044}=\exp(a_x+b_xk_{2044})$ se arma la tabla de período de 2044: **$e_0$ pasa de 79,53 a 81,87 años y $e_{65}$ de 19,30 a 20,52** (intervalo del 95 %: 20,02 a 21,02; con la incertidumbre de la deriva, 19,93 a 21,10). Son unos 0,06 años por año, tres semanas: la esperanza de vida a los 65 años del país subió 0,063 años por año entre 1970 y 2024 y el modelo supone que seguirá igual. Los valores de 2024 que da el modelo (79,53 y 19,30) difieren un poco de los observados (79,59 y 19,33): $k_{2024}$ viene de la SVD y no de las defunciones del año.

*Diagrama: **El abanico.** A la izquierda, $k_t$ observado, cuarenta trayectorias simuladas con deriva $-1{,}134$ y desviación $1{,}073$, y la banda del 95 % que se abre como $\sqrt h$ hasta $-64{,}1$ a $-45{,}3$ en 2044. A la derecha, $e_{65}$: 15,90 en 1970, 19,30 en 2024 y 20,52 en 2044, con banda de 20,02 a 21,02, mucho más estrecha en proporción porque $e_{65}$ es una función suave de $k$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-7))

> **Laboratorio interactivo: Abanico de kₜ: mueve la deriva y la volatilidad del paseo aleatorio y mira abrirse el intervalo de pronóstico y de la esperanza de vida a los 65**
>
> Con los deslizadores de deriva $\varphi$ (de $-3$ a $0{,}5$), de volatilidad $\sigma$ (0 a 3) y de horizonte (5 a 40 años), el laboratorio ajusta Lee-Carter en el navegador, simula 40 trayectorias del paseo con la semilla 2026 («Otra semilla» las cambia) y dibuja la banda del 95 % de $k_t$ y la de $e_{65}$, calculada con $a_x$ y $b_x$ del país. El botón «El caso del país» pone $\varphi=-1{,}1340$, $\sigma=1{,}0731$ y 20 años: $e_{65}$ de 20,52 con intervalo 20,02 a 21,02. ¿Qué pasa con la banda de $e_{65}$ si $\sigma=0$? ¿Qué horizonte duplica el ancho de la banda de $k$? ¿Cuántos años gana $e_{65}$ en 20 años si la deriva fuera la mitad?
>
> Paseo con deriva: k(T+h) = k(T) + h·φ + σ·√h·Z. El intervalo del 95 % es φh ± 1,96·σ·√h y no incluye la incertidumbre de estimar φ ni la de aₓ y bₓ. La esperanza de vida se calcula con aₓ y bₓ del país: m(x) = exp(aₓ + bₓ·k). Las 40 trayectorias salen de mulberry32 con la semilla indicada.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-lab-3

## Cairns-Blake-Dowd a nivel de idea: dos factores, el logit de qₓ lineal en la edad

Lee-Carter tiene un solo factor, y por eso todas las edades se mueven en bloque, perfectamente correlacionadas: si el índice baja, baja la mortalidad a los 40 y a los 90 a la vez. El modelo de Cairns, Blake y Dowd (2006), **CBD** (*Cairns-Blake-Dowd model*), se diseñó para las edades de jubilación y usa **dos factores** por año. Para las edades altas el logit de la probabilidad de morir, $\operatorname{logit}q=\log\frac q{1-q}$, es casi una recta en la edad:

$$
\operatorname{logit}q_{x,t}=\kappa^{(1)}_t+\kappa^{(2)}_t\,(x-\bar x).\tag{16.7}
$$

$\kappa^{(1)}$ es el **nivel** (baja cuando la mortalidad mejora en todas las edades) y $\kappa^{(2)}$ la **pendiente**: cuánto más pesa la edad. Como $q/(1-q)$ son las odds de morir, $e^{\kappa^{(2)}}$ es el factor por el que se multiplican las odds por cada año de edad. Se ajusta año por año con una regresión por mínimos cuadrados sobre las edades $55$ a $99$, y los dos factores se proyectan como un paseo aleatorio bivariante con deriva. Con los datos del país, $\kappa^{(1)}$ baja de $-2{,}7482$ en 1970 a $-3{,}2235$ en 2024 (deriva $-0{,}00880$ por año) y $\kappa^{(2)}$ sube de $0{,}09326$ a $0{,}10462$ (deriva $0{,}000210$): las edades altas mejoran menos que las bajas, y el modelo lo capta con la pendiente creciente. En 2024 las odds de morir se multiplican por $e^{0{,}10462}=1{,}1103$ cada año de edad, y entre los 65 y los 75 años por $2{,}85$.

*Diagrama: **CBD.** A la izquierda, el logit de $q$ por edad entre 55 y 99 años en 1970 y 2024: puntos observados y la recta de cada año; la de 2024 está debajo y es más empinada. A la derecha, los dos factores en el tiempo: el nivel baja y la pendiente sube.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-8))

Frente a Lee-Carter, CBD tiene menos parámetros (dos por año y ninguno por edad), puede darle correlaciones distintas de uno entre edades, y se ajusta solo a las edades de jubilación; no sirve para toda la superficie. Ninguno recoge por sí solo el **efecto cohorte** (*cohort effect*: generaciones con mejora distinta), que sus extensiones agregan con un tercer término. Con la renta de los 65 años del país dan casi lo mismo, como se verá en la práctica.

### Práctica (en la terminal): Ajusta Lee-Carter por SVD y CBD sobre los datos del país y compara la renta de los 65 años

Vas a estimar $a_x$, $b_x$, $k_t$ con `numpy.linalg.svd`, a ajustar el paseo con deriva con `statsmodels`, a ajustar CBD año por año y a calcular la renta vitalicia anticipada de una persona que cumple 65 años en 2024 (tasa técnica 5 %) con tres mortalidades: la de 2024 sin cambio, Lee-Carter y CBD. La *Human Mortality Database* ([mortality.org](https://www.mortality.org/)) es la fuente de referencia, pero pide registro gratuito: aquí se usan los datos del país del curso, que no lo piden. En R, el paquete `StMoMo` hace lo mismo con `lc()`, `cbd()`, `fit()` y `forecast()`; no está en webR (se probó) y hay que instalarlo en un R local, por eso el guion que se prueba y se muestra es el de Python. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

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

1. Guarda este programa como `lee_carter.py`.

```
# Cap. 16: Lee-Carter por SVD y CBD sobre la superficie del país (1970-2024)
# Uso: python lee_carter.py   (escribe lee_carter.png)
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import act

# 1. La superficie: log m(x, t) con ambos sexos, edades 0-100, años 1970-2024
pb = act.poblacion()
s = pb[pb.anio >= 1970].groupby(["anio", "edad"])[["defunciones", "exposicion"]].sum().reset_index()
m = (s.defunciones / s.exposicion).values.reshape(-1, 101)      # filas: años; columnas: edades
m = np.where(m <= 0, np.nan, m)                                  # edades muy altas sin defunciones
lm = np.log(m)
lm = np.where(np.isnan(lm), np.nanmean(lm, axis=0)[None, :], lm)  # se rellenan con el promedio de la edad
anios = np.arange(1970, 2025)
print("superficie:", lm.shape, "(55 años x 101 edades)")

# 2. Lee-Carter: ax, SVD de log m menos ax, bx y kt con suma de b = 1 y suma de k = 0
ax = lm.mean(axis=0)
U, S, Vt = np.linalg.svd(lm - ax, full_matrices=False)
bx = Vt[0] / Vt[0].sum()
kt = U[:, 0] * S[0] * Vt[0].sum()
print(f"primer componente: {100 * S[0]**2 / (S**2).sum():.2f} % de la variación; suma de b = {bx.sum():.4f}; suma de k = {kt.sum():.1e}")
print(f"k1970 = {kt[0]:.3f}; k2024 = {kt[-1]:.3f}")

def e65(k, edad=65):
    """Esperanza de vida de período a la edad dada con las tasas exp(ax + bx k)."""
    mx = np.exp(ax + bx * k)
    q = mx / (1 + 0.5 * mx); q[-1] = 1.0
    l = np.concatenate([[1.0], np.cumprod(1 - q)[:-1]])
    L = l * (1 - 0.5 * q); L[-1] = l[-1] / mx[-1]
    return L[edad:].sum() / l[edad]

# 3. kt como paseo aleatorio con deriva: ARIMA(0,0,0) con constante sobre las diferencias
dk = np.diff(kt)
ajuste = ARIMA(dk, order=(0, 0, 0), trend="c").fit()
deriva = float(ajuste.params[0])
sigma = float(np.sqrt(((dk - dk.mean()) ** 2).sum() / (len(dk) - 1)))
print(f"deriva (statsmodels) = {deriva:.4f} por año (error típico {float(ajuste.bse[0]):.4f}); sigma con n-1 = {sigma:.4f}; sigma de maxima verosimilitud = {float(np.sqrt(ajuste.params[1])):.4f}")
h = 20
k44 = kt[-1] + deriva * h
lo, hi = k44 - 1.96 * sigma * np.sqrt(h), k44 + 1.96 * sigma * np.sqrt(h)
print(f"k2044 = {k44:.3f} (IC 95 %: {lo:.3f} a {hi:.3f})")
print(f"e65: 2024 {e65(kt[-1]):.2f}; 2044 {e65(k44):.2f} (IC 95 %: {e65(hi):.2f} a {e65(lo):.2f})")

# 4. CBD a mano: para cada año, logit q = k1 + k2 (x - xbar) por minimos cuadrados, edades 55-99
edades = np.arange(55, 100)
q = m[:, edades] / (1 + 0.5 * m[:, edades])
logit = np.log(q / (1 - q))
xbar = edades.mean()
X = np.column_stack([np.ones(len(edades)), edades - xbar])
kap = np.linalg.lstsq(X, logit.T, rcond=None)[0]                  # 2 x 55
d_kap = (kap[:, -1] - kap[:, 0]) / (len(anios) - 1)               # deriva de cada factor
print(f"CBD: kappa1 de {kap[0, 0]:.4f} a {kap[0, -1]:.4f}; kappa2 de {kap[1, 0]:.5f} a {kap[1, -1]:.5f}; derivas {d_kap[0]:.5f} y {d_kap[1]:.6f}")

# 5. La renta vitalicia anticipada de quien cumple 65 en 2024 (tasa técnica 5 %), con tres mortalidades
v = 1 / 1.05

def renta(qs):
    """a = suma de v^k · kp con q por edad desde los 65 (el último año cierra con q = 1)."""
    p = np.concatenate([[1.0], np.cumprod(1 - qs)[:-1]])
    return float((v ** np.arange(len(qs)) * p).sum())

# a) la tabla de 2024 sin cambio
mx = m[-1, 65:100]
q_fija = np.append(mx / (1 + 0.5 * mx), 1.0)
# b) Lee-Carter: la cohorte recorre la diagonal, con kt proyectado por la deriva
q_lc = []
for j, x in enumerate(range(65, 100)):
    k = kt[-1] + deriva * j
    mm = np.exp(ax[x] + bx[x] * k)
    q_lc.append(mm / (1 + 0.5 * mm))
q_lc = np.append(q_lc, 1.0)
# c) CBD: logit q = k1 + k2 (x - xbar) con los dos factores proyectados por su deriva
q_cbd = []
for j, x in enumerate(range(65, 100)):
    z = (kap[0, -1] + d_kap[0] * j) + (kap[1, -1] + d_kap[1] * j) * (x - xbar)
    q_cbd.append(1 / (1 + np.exp(-z)))
q_cbd = np.append(q_cbd, 1.0)
a_fija, a_lc, a_cbd = renta(q_fija), renta(q_lc), renta(q_cbd)
print(f"ä65 con la tabla de 2024 fija: {a_fija:.4f}")
print(f"ä65 con Lee-Carter: {a_lc:.4f} (+{100 * (a_lc / a_fija - 1):.2f} %)")
print(f"ä65 con CBD: {a_cbd:.4f} (+{100 * (a_cbd / a_fija - 1):.2f} %)")
print(f"diferencia CBD menos Lee-Carter: {a_cbd - a_lc:+.4f}; con 12 000 al año de renta: {12000 * (a_cbd - a_lc):+,.0f}")

# 6. Figuras
fig, ax_ = plt.subplots(2, 2, figsize=(10, 7))
ax_[0, 0].plot(range(101), ax); ax_[0, 0].set(title="ax: promedio de log m", xlabel="edad")
ax_[0, 1].plot(range(101), bx, color="tab:orange"); ax_[0, 1].set(title="bx: sensibilidad por edad", xlabel="edad")
ax_[1, 0].plot(anios, kt, color="black")
fut = np.arange(2024, 2045)
ax_[1, 0].plot(fut, kt[-1] + deriva * (fut - 2024), color="tab:blue")
ax_[1, 0].fill_between(fut, kt[-1] + deriva * (fut - 2024) - 1.96 * sigma * np.sqrt(fut - 2024), kt[-1] + deriva * (fut - 2024) + 1.96 * sigma * np.sqrt(fut - 2024), alpha=0.25)
ax_[1, 0].set(title="kt y su pronóstico", xlabel="año")
ax_[1, 1].bar(["período 2024", "Lee-Carter", "CBD"], [a_fija, a_lc, a_cbd], color=["gray", "tab:blue", "tab:green"])
ax_[1, 1].set(title="ä65 con tres mortalidades", ylim=(11, 13))
plt.tight_layout()
plt.savefig("lee_carter.png", dpi=130)
plt.show()
```

2. Córrelo:

```
python lee_carter.py
```

**Qué observar:** que el primer componente explica $92{,}47\,\%$, que $k_{1970}=29{,}226$ y $k_{2024}=-32{,}008$ y que la deriva es $-1{,}1340$ por año con $\sigma=1{,}0731$ (la máxima verosimilitud de `statsmodels` da 1,0631 porque divide por $n$ y no por $n-1$); que $e_{65}$ pasa de 19,30 en 2024 a 20,52 en 2044, con intervalo de 20,02 a 21,02; que CBD baja el nivel de $-2{,}7482$ a $-3{,}2235$; y que la renta de los 65 años del país vale $12{,}2160$ con la tabla de 2024 fija, $12{,}4509$ con Lee-Carter (1,92 % más) y $12{,}4687$ con CBD (2,07 % más): los dos modelos difieren en $0{,}0178$ (214 dólares sobre 12 000 al año), mucho menos que lo que cambia el no proyectar.

## Riesgo de longevidad: la renta vitalicia con mortalidad proyectada y la sensibilidad de la reserva a la mejora

El **riesgo de longevidad** (*longevity risk*) es el riesgo de que las personas vivan más de lo previsto, y lo corre quien paga rentas: cada año de vida extra es otro pago. La renta con mortalidad proyectada es la del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) con probabilidades que dependen del año calendario: para una persona de edad $x$ en el año $s_0$,

$$
\ddot a_x^{[s_0]}=\sum_{k\ge0}v^k\,{}_kp_x^{[s_0]},\qquad {}_kp_x^{[s_0]}=\prod_{j=0}^{k-1}p_{x+j}^{\,f(x+j,\,s_0+j+\frac12)},\tag{16.8}
$$

donde se usa que, con la fuerza de mortalidad multiplicada por un factor $f$ constante durante el año, $p=\exp(-f\int\mu)=p_{\text{SULT}}^{\,f}$. Hay dos preguntas distintas: para la renta de **quien se jubila hoy** solo cuenta la mejora futura; para la de **quien se jubila dentro de décadas**, cuenta además toda la que ocurre antes.

Con el país, la renta anticipada de los 65 años (tasa técnica 5 %) vale $12{,}2160$ con la tabla de 2024 sin cambio, $12{,}4509$ con Lee-Carter para la cohorte de 1959 y $12{,}4687$ con CBD. Con la SULT y la escala del país [(16.2)](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#eq:mact16-f):

| Pieza | Sin mejora | Con la escala del país |
|---|---|---|
| $\ddot a_{65}$, quien se jubila hoy | 13,549790 | 13,798274 (+1,83 %) |
| $\ddot a_{65}$, Emilia en 2058 | 13,549790 | 14,347186 (+5,88 %) |
| $\ddot a^{(12)}_{65}$ de Emilia | 13,086955 | 13,884447 |
| Capital a los 65 (1 000 al mes) | 157 043,47 | 166 613,37 (+9 569,90) |
| Prima única de hoy | 34 519,80 | 37 058,86 (+7,36 %) |
| Prima anual, 30 años | 2 158,24 | 2 313,80 (+7,21 %) |

La escala está fijada: la del país, aplicada desde 2028. Con una mejora uniforme del 1 % anual en todas las edades, $\ddot a_{65}$ de Emilia es 14,672144 (+8,28 %), el capital a los 65 es 170 516,25 y la renta de quien se jubila hoy sube 2,81 %; con 2 %, 5,82 % hoy y 16,48 % para Emilia. La conclusión práctica: **cada punto de mejora anual sube el costo de la renta en unos 3 % hoy y en unos 8 % para quien se jubilará dentro de 30 años**, porque llega con 30 años de mejora acumulada. Para una cartera de 1 000 rentistas de 65 años con 12 000 dólares al año cada uno, la reserva con la escala del país es de 165 579 289 y no de 162 597 480: 2 981 809 más (1,83 %), que es lo que cuesta ignorar la mejora de aquí en adelante.

*Diagrama: **La renta de los 65 años y la mejora.** A la izquierda, $\ddot a_{65}$ según la mejora anual uniforme de 0 a 3 %, para quien tiene 65 años hoy (azul) y para Emilia en 2058 (rojo); los puntos son la escala del país: 13,798 y 14,347, frente a 13,5498 sin mejora. A la derecha, el aumento porcentual de $\ddot a$ por edad de jubilación de 50 a 85 años: crece mucho más para la cohorte de Emilia que para quien se jubila hoy.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-9))

> **Laboratorio interactivo: Renta con mejora: aplica una mejora anual de la mortalidad y mira cuánto sube äₓ a cada edad de jubilación**
>
> Con el deslizador de edad de jubilación (50 a 80), la elección entre la escala del país (con un multiplicador de 0 a 3) y una mejora uniforme (0 a 3 % al año), el laboratorio calcula con la SULT y la fórmula [(16.8)](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#eq:mact16-renta) el valor de la renta anual a cada edad de 50 a 85 años: sin mejora, para quien se jubila hoy y para la cohorte de Emilia, y el aumento porcentual. La lectura da, a la edad elegida, el capital de una renta mensual de 1 000 dólares, la prima única de hoy y la prima anual. El botón «El caso de Emilia» pone 65 años y la escala del país: 13,549790 sin mejora, 13,798274 hoy y 14,347186 para Emilia; capital de 166 613,37 (157 043,47 sin mejora); prima única de 37 058,86. ¿A qué edad la mejora pesa más para quien se jubila hoy? ¿Por qué la curva de Emilia se separa más de las demás con la edad? ¿Qué mejora uniforme reproduce la escala del país a los 65?
>
> La SULT se toma como la mortalidad de 2028. Con mejora, la fuerza de mortalidad de la edad y en el año s se multiplica por f(y, s): en la escala del país, f = exp(−k·bᵧ·1,1340·(s − 2028)), con bᵧ de Lee-Carter; en la uniforme, f = (1 − g)^(s − 2028). La cohorte de Emilia cumple r años en 2028 + (r − 35); quien se jubila hoy, en 2028. Renta mensual anticipada vitalicia y tasa técnica del 5 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-lab-4

> **En la práctica.** **Dónde vive esto.** Las aseguradoras y los fondos de pensiones fijan sus rentas con tablas **generacionales**: una tabla base y una escala de mejora que se publica y se revisa cada año (la SOA y el CMI). Lee-Carter y CBD se ajustan con `StMoMo` y `demography` (R, con datos de la *Human Mortality Database*) o con `numpy` y `statsmodels` (Python). Las plataformas de valuación (Prophet, de FIS; AXIS, de Moody's; MG-ALFA, de Milliman) aplican la escala año por año a cada póliza. Las rentas en curso de pago se administran en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html).

## Riesgo de tendencia y riesgo idiosincrático: cuál se diversifica con más vidas y cuál no (demostración)

El costo de una cartera de rentas tiene dos fuentes de azar de naturaleza distinta. El **riesgo idiosincrático** (*idiosyncratic risk*) es el de cada persona: cuánto vive cada una, dado un modelo de mortalidad. Es independiente entre personas y por eso se **diversifica**: el promedio de muchas vidas se parece cada vez más a su valor esperado, como en el cap. 7 con los seguros. El **riesgo de tendencia** (*trend risk* o *systematic longevity risk*) es el de la mortalidad futura en sí, el $k_t$ de Lee-Carter: es **común a todos** los rentistas, y no se compensa de una persona a otra. Con la SULT y la escala del país, una persona de 65 años que cobra desde hoy tiene un valor de renta cuya desviación idiosincrática es $\sigma_Y=3{,}5650$ (la desviación de $Y_{65}$ ya era 3,5352 sin mejora, [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html)).

**Teorema 16.5** (lo que no se diversifica). Sea $\theta$ la trayectoria de mortalidad (el índice $k$ futuro), con $m(\theta)=E[Y\mid\theta]$ y $v(\theta)=\operatorname{Var}(Y\mid\theta)$ la media y la varianza del valor actual $Y$ de la renta de una persona. Si, dado $\theta$, las $N$ vidas son independientes con la misma distribución, el valor medio $\bar Y_N=\frac1N\sum_iY_i$ cumple

$$
\operatorname{Var}(\bar Y_N)=\operatorname{Var}\bigl(m(\theta)\bigr)+\frac{E[v(\theta)]}{N}.\tag{16.9}
$$

Cuando $N\to\infty$, la varianza tiende a $\operatorname{Var}(m(\theta))$, que es cero solo si $m(\theta)$ es constante (no hay riesgo de tendencia).

**Demostración · [Teorema 16.5](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#mact16-trend).** Por la ley de la varianza total, $\operatorname{Var}(\bar Y_N)=\operatorname{Var}\bigl(E[\bar Y_N\mid\theta]\bigr)+E\bigl[\operatorname{Var}(\bar Y_N\mid\theta)\bigr]$. Dado $\theta$, $E[\bar Y_N\mid\theta]=m(\theta)$ porque cada $Y_i$ tiene media $m(\theta)$. Y por independencia condicional, $\operatorname{Var}(\bar Y_N\mid\theta)=\frac1{N^2}\sum_i\operatorname{Var}(Y_i\mid\theta)=v(\theta)/N$. Sustituyendo se obtiene [(16.9)](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#eq:mact16-var). El primer término no depende de $N$; el segundo es $E[v]/N\to0$. Además, la ley de los grandes números condicional da $\bar Y_N\to m(\theta)$ con probabilidad 1: con infinitas vidas se sabe el costo **dado** el escenario, pero no cuál escenario ocurrirá. $\blacksquare$

∎

Con el país: si el índice sigue un paseo con la deriva $-1{,}1340$ (incierta en $\pm\sigma/\sqrt{54}=\pm0{,}146$) y desviación $1{,}0731$, el valor esperado $m(\theta)=\ddot a_{65}$ de una persona de 65 años que cobra desde hoy varía entre escenarios con una desviación de **0,0613** (0,44 % de su valor, 13,798) y un 90 % de los casos entre 13,70 y 13,90. El riesgo idiosincrático por rentista es $3{,}5650/\sqrt N$. Con 10 rentistas es 1,127 y el de tendencia es irrelevante; con 1 000 es 0,113 y la tendencia ya lo hace subir a 0,128; con 100 000 es 0,011 y el total es 0,062: **la tendencia es casi todo lo que queda**. Los dos riesgos se igualan con $N^\ast=\sigma_Y^2/\operatorname{Var}(m(\theta))=12{,}7094/0{,}003764\approx3\,400$ rentistas: por encima de ese tamaño, agregar clientes casi no baja el riesgo total.

*Diagrama: **Cuál riesgo desaparece con más vidas.** A la izquierda, la desviación del valor medio por rentista según el número de rentistas, en escala logarítmica: la azul (solo azar de cada vida) baja como $\sigma_Y/\sqrt N$; la roja (con tendencia) deja un piso de 0,061 y se separa de la azul hacia los 3 400 rentistas. A la derecha, la distribución del valor medio con 100 rentistas (ancha) y con 100 000 o infinitos (angosta, del ancho de la tendencia).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-diagrama-10))

La tendencia **no se diversifica pero se puede gestionar**: con capital adicional (la fórmula estándar de Solvencia II en Europa aplica a la mortalidad una baja permanente del 20 %, que con la SULT subiría $\ddot a_{65}$ un 4,03 % y el capital de la renta de Emilia a 163 601,61), con **reaseguro** (*reinsurance*) o con un **seguro de longevidad** (*longevity swap*), en que otra institución asume la tendencia a cambio de una prima. Quien paga seguros de muerte gana cuando la gente vive menos: la cobertura natural del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html). El capital y la solvencia son tema de [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html).

> **Laboratorio interactivo: Diversificación: aumenta el número de rentistas y mira el riesgo idiosincrático desaparecer mientras el de tendencia se queda**
>
> Con el deslizador del número de rentistas (de 10 a 100 000, escala logarítmica) y el de la volatilidad de la tendencia (de 0 a 3 veces la del país), el laboratorio simula 150 réplicas de una cartera de rentistas de 65 años con la SULT y la mejora del país: en cada réplica sortea un escenario de tendencia (paseo con la deriva incierta del país) y las vidas de los rentistas, con la semilla 2026. Dibuja dos histogramas del valor medio por rentista, con la tendencia fija (solo el azar de cada vida) y con tendencia aleatoria, y la desviación según N con el piso de la tendencia. La lectura compara lo medido con lo teórico, $\sigma_Y/\sqrt N$ y $\sqrt{\sigma_Y^2/N+\operatorname{Var}(m)}$, y da el N en que se igualan. El botón «El caso» pone 1 000 rentistas y la tendencia del país: 0,113 de riesgo individual y alrededor de 0,128 con tendencia. ¿A partir de qué N el histograma de la tendencia deja de angostarse? ¿Qué pasa si la volatilidad es 0? ¿Y si es el triple?
>
> Cada réplica sortea una trayectoria del índice de mortalidad (paseo con la deriva del país, incierta por ± σ/√54, y la volatilidad elegida; mejora de la SULT desde 2028) y luego las vidas de N personas de 65 años con esas tasas; el valor de cada una es la renta anticipada cierta hasta su muerte, al 5 %. Hasta N = 2 000 se simulan las vidas; para N mayor, el promedio de las N vidas se toma normal con la media y la varianza exactas del escenario (teorema central del límite). 150 réplicas, mulberry32.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#16-lab-5

## Ejercicios

**Ejercicio 16.1** ★☆☆. La tasa central de mortalidad a los 65 años de 2024 es $m_{65}=11{,}231$ por mil y $b_{65}\hat\varphi=-0{,}01125$. ¿Qué tasa da Lee-Carter para 2034? ¿Y cuál es la mejora anual implícita?

**Pista.** $m_{65,2034}=m_{65,2024}\,e^{10\,b_{65}\hat\varphi}$, y la mejora anual es $1-e^{b_{65}\hat\varphi}$.

**Solución.** El factor de diez años es $e^{-0{,}1125}=0{,}8936$, de modo que $m_{65,2034}=11{,}231\times0{,}8936=10{,}036$ por mil. La mejora anual es $1-e^{-0{,}01125}=1{,}12\,\%$.

**Ejercicio 16.2** ★☆☆. Con $k_{2024}=-32{,}008$ y deriva $-1{,}1340$, calcula $k_{2034}$ y el intervalo del 95 % de $k_{2034}$ con $\sigma=1{,}0731$ (sin incertidumbre de la deriva). La esperanza de vida a los 65 años que da $k_{2034}$ es 19,92: ¿cuánto gana por año entre 2024 y 2034?

**Pista.** $k_{2034}=k_{2024}+10\varphi$ y el intervalo es $\pm1{,}96\,\sigma\sqrt{10}$.

**Solución.** $k_{2034}=-32{,}008-11{,}340=-43{,}348$, con $\pm1{,}96\times1{,}0731\times\sqrt{10}=\pm6{,}651$: de $-49{,}999$ a $-36{,}697$. La esperanza de vida pasa de 19,30 a 19,92: $0{,}62$ años en diez, es decir, 0,062 años por año (unas 3 semanas).

**Ejercicio 16.3** ★★☆. Demuestra que $(a_x,b_x,k_t)$ y $(a_x+b_xc,\ b_x,\ k_t-c)$ dan las mismas tasas. Úsalo para mostrar que, dados $a_x$, $b_x$ y $k_t$ cualesquiera, existe una elección con $\sum_tk_t=0$ y que entonces $a_x$ es el promedio de $\log m_{x,t}$ sobre $t$ (suponiendo $\varepsilon$ con promedio cero).

**Pista.** $a_x+b_xc+b_x(k_t-c)=a_x+b_xk_t$. Elige $c=\bar k=\frac1T\sum_tk_t$.

**Solución.** La primera parte es la cuenta de la pista. Con $c=\bar k$, los índices $\tilde k_t=k_t-\bar k$ suman cero y $\tilde a_x=a_x+b_x\bar k$. Promediando sobre $t$: $\frac1T\sum_t\log m_{x,t}=\tilde a_x+0+0=\tilde a_x$.

**Ejercicio 16.4** ★★☆. Demuestra que $\sum_t\hat k_t=0$ con el estimador [(16.5)](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#eq:mact16-bk): usa que la matriz $Z$ tiene columnas que suman cero.

**Pista.** $\hat k_t$ es proporcional a $u_{1,t}$, y $u_1=Zv_1/\sigma_1$.

**Solución.** Por construcción de $Z$, cada columna suma cero: $\mathbf 1^\top Z=0$. Entonces $\sum_tu_{1,t}=\mathbf 1^\top u_1=\mathbf 1^\top Zv_1/\sigma_1=0$, y $\sum_t\hat k_t=\sigma_1\bigl(\sum_xv_{1,x}\bigr)\sum_tu_{1,t}=0$.

**Ejercicio 16.5** ★★☆. Con la SULT y una mejora uniforme del 1 % anual desde 2028, $\ddot a_{65}$ de quien se jubila hoy es 13,930359 (sin mejora, 13,549790). ¿Cuánto más cuesta una renta anticipada de 12 000 al año el día en que empieza? ¿Y para Emilia (14,672144)?

**Pista.** La diferencia es $12\,000$ por la diferencia de factores.

**Solución.** Hoy: $12\,000\times(13{,}930359-13{,}549790)=4\,566{,}83$ dólares más (2,81 %). Para Emilia en 2058: $12\,000\times(14{,}672144-13{,}549790)=13\,468{,}25$ más (8,28 %): para quien llega más tarde, la mejora acumulada pesa casi el triple.

**Ejercicio 16.6** ★★★. Demuestra que, para un paseo con deriva observado en $k_1,\dots,k_T$, el estimador de máxima verosimilitud de $\sigma^2$ es $\frac1{T-1}\sum_t(\Delta k_t-\hat\varphi)^2$ y el insesgado divide por $T-2$. ¿Por qué `statsmodels` da 1,0631 y con $T-2$ sale 1,0731?

**Pista.** Con $n=T-1$ diferencias independientes $N(\varphi,\sigma^2)$, deriva la log-verosimilitud respecto de $\sigma^2$.

**Solución.** Con $\varphi=\hat\varphi$ y $S=\sum(\Delta k_t-\hat\varphi)^2$, la log-verosimilitud $-\frac n2\log\sigma^2-\frac S{2\sigma^2}$ se anula en $\hat\sigma^2=S/n$, con $n=T-1=54$. Como $\hat\varphi$ gasta un grado de libertad, $E[S]=(n-1)\sigma^2$ y el insesgado divide por $T-2=53$. Los dos números cumplen $1{,}0731^2\times53/54=1{,}0631^2$.

**Ejercicio 16.7** ★★★. Con $\sigma_Y^2=12{,}7094$ y una desviación de $m(\theta)$ de $0{,}0613$, calcula el número $N^\ast$ de rentistas en que el riesgo idiosincrático iguala al de tendencia, y la desviación total con $N=1\,000$ y con $N=100\,000$. Luego demuestra [(16.9)](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html#eq:mact16-var) calculando $E[\bar Y_N^2]$ en vez de usar la varianza total.

**Pista.** Para la demostración, $E[\bar Y_N^2\mid\theta]=m(\theta)^2+v(\theta)/N$.

**Solución.** $N^\ast=12{,}7094/0{,}0613^2\approx3\,400$. La desviación total $\sqrt{12{,}7094/N+0{,}0613^2}$ es 0,128 con 1 000 y 0,062 con 100 000. Demostración: $E[\bar Y_N^2\mid\theta]=v(\theta)/N+m(\theta)^2$; tomando esperanza y restando $(E[m])^2$ queda $E[v]/N+\operatorname{Var}(m)$.

**Ejercicio 16.8** ★★★. Demuestra que el error de aproximar $Z$ con $r$ componentes, $\|Z-\sum_{j\le r}\sigma_ju_jv_j^\top\|_F^2$, es $\sum_{j>r}\sigma_j^2$. Con los datos del país ($\sigma_1^2$ explica el 92,47 %, los siguientes 0,53 %, 0,47 % y 0,45 %), ¿qué porcentaje queda sin explicar con 1 y con 4 componentes?

**Pista.** Usa la ortonormalidad: $\|\sum_ja_ju_jv_j^\top\|_F^2=\sum_ja_j^2$.

**Solución.** Los términos $u_jv_j^\top$ son ortonormales en el producto de Frobenius, $\langle u_jv_j^\top,u_lv_l^\top\rangle=(u_j^\top u_l)(v_j^\top v_l)=\delta_{jl}$. Entonces $Z-\sum_{j\le r}\sigma_ju_jv_j^\top=\sum_{j>r}\sigma_ju_jv_j^\top$ tiene norma al cuadrado $\sum_{j>r}\sigma_j^2$. Quedan sin explicar $100-92{,}47=7{,}53\,\%$ con un componente y $7{,}53-0{,}53-0{,}47-0{,}45=6{,}08\,\%$ con cuatro: agregar tres componentes solo recupera 1,45 puntos.

## Con la IA

### Prompt para la IA: Explícame cómo cambia mi renta de jubilación si la mortalidad sigue mejorando

```
Voy a jubilarme dentro de [años] y quiero una renta vitalicia de [monto] al mes. Supón una tabla de asegurados y una tasa técnica del 5 %. Explícame, sin tecnicismos, qué es una tabla de período y una de cohorte, por qué la segunda da una renta más cara y cuánto sube el costo si la mortalidad mejora 1 % o 2 % al año. Separa la incertidumbre de mi propia vida de la de la tendencia y dime cuál puede cubrir una aseguradora con muchos clientes. Si usas cifras, di de dónde salen.
```

### Prompt para la IA: Revisa mi estimación de Lee-Carter

```
Te paso mi código de Lee-Carter (pégalo aquí). Revísalo como un actuario: si centré la matriz antes de la SVD, si normalicé b para que sume 1 y k para que sume 0, si traté las celdas con cero defunciones, si el intervalo de kₜ incluye la incertidumbre de la deriva y si calculé la esperanza de vida con las tasas y no con kₜ. Marca los pasos donde un error cambiaría el resultado.
```

## La idea clave

La mortalidad es una superficie en edad y año; una tabla de período corta una columna y una de cohorte una diagonal, y una renta se calcula siempre con la diagonal. Lee-Carter resume la superficie del país, $\log m_{x,t}=a_x+b_xk_t$, con un componente que explica 92,47 %: la SVD da $b_x$ y $k_t$ (demostración del mejor rango 1), $k_t$ baja con deriva $-1{,}1340$ y $\sigma=1{,}0731$ por año, y la esperanza de vida a los 65 años sube de 19,30 a 20,52 entre 2024 y 2044. CBD usa dos factores. Aplicada a la SULT, esa mejora sube el $\ddot a_{65}$ de Emilia de 13,549790 a 14,347186 y su prima única de 34 519,80 a 37 058,86. Con más rentistas desaparece el azar de cada vida, pero no el de la tendencia: la varianza del promedio tiende a la de $m(\theta)$, y a partir de unos 3 400 rentistas casi no baja.

*Una tabla fija subestima cuánto vivirá la gente; proyectarla con un índice en el tiempo convierte la longevidad en un riesgo que se mide.*

## Pruébate

### Pruébate

- **¿Qué diferencia hay entre una tabla de período y una de cohorte?**
  Respuesta: La de período toma las tasas de todas las edades de un mismo año (una columna del diagrama de Lexis); la de cohorte, las que enfrenta una misma generación año tras año (una diagonal), y para quien aún vive requiere proyectar los años futuros.
- **¿Qué representan $a_x$, $b_x$ y $k_t$ en Lee-Carter?**
  Respuesta: $a_x$ es la forma media de la mortalidad por edad, $k_t$ el índice del año y $b_x$ cuánto responde cada edad al índice.
- **¿Por qué hacen falta $\sum b_x=1$ y $\sum k_t=0$?**
  Respuesta: Porque $(a,b/c,ck)$ y $(a-bc,b,k+c)$ dan las mismas tasas; fijan escala y origen.
- **¿Por qué el primer vector singular da $b_x$ y $k_t$?**
  Respuesta: Porque $\sigma_1u_1v_1^\top$ es la matriz de rango 1 más cercana a la matriz centrada: minimizar el error equivale a maximizar $\|Zv\|^2$, cuyo máximo es $\sigma_1^2$ en $v_1$.
- **¿Por qué $k_t$ se modela como un paseo con deriva y qué dicen los intervalos?**
  Respuesta: Porque baja casi en línea recta con ruido independiente; el intervalo del 95 % mide $\pm1{,}96\sigma\sqrt h$ y se abre como la raíz del horizonte.
- **¿En qué se diferencia CBD de Lee-Carter?**
  Respuesta: Dos factores por año (nivel y pendiente del logit de $q$) en vez de un índice con un coeficiente por edad; se ajusta solo a las edades altas.
- **¿Cuánto sube la renta de Emilia por la mejora de la mortalidad?**
  Respuesta: Su $\ddot a_{65}$ pasa de 13,549790 a 14,347186 (+5,88 %) y su prima única de 34 519,80 a 37 058,86.
- **¿Qué riesgo desaparece al crecer la cartera y cuál no?**
  Respuesta: El idiosincrático, que baja como $\sigma_Y/\sqrt N$, desaparece; el de tendencia, común a todos, no: la varianza del promedio tiende a $\operatorname{Var}(m(\theta))$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Por qué la esperanza de vida de algunos países dejó de subir en años recientes y qué le hace eso a un modelo con deriva constante?
   Pista: busca «life expectancy stagnation mortality improvement slowdown».
2. ¿Cómo se calibró con datos históricos el choque permanente del 20 % de la mortalidad de Solvencia II?
   Pista: busca «Solvency II longevity shock calibration CEIOPS».
3. ¿Por qué algunas generaciones, como las nacidas en el Reino Unido entre 1925 y 1945, mejoran más que las vecinas, y cómo se modela?
   Pista: busca «cohort effect mortality improvement golden generation».
4. ¿Qué es el modelo log-bilineal de Poisson de Brouhns, Denuit y Vermunt y en qué mejora a la estimación por SVD de Lee-Carter?
   Pista: busca «Poisson log-bilinear Lee-Carter Brouhns Denuit Vermunt».

## Para saber más

### Para saber más

- [Lee-Carter model](https://en.wikipedia.org/wiki/Lee%E2%80%93Carter_model) · el modelo de este capítulo, en inglés
- [Lee y Carter (1992), «Modeling and forecasting U.S. mortality»](https://www.jstor.org/stable/2290201) · el artículo original, en el Journal of the American Statistical Association, en inglés
- [Lexis diagram](https://en.wikipedia.org/wiki/Lexis_diagram) · el plano edad-año y sus líneas de vida, en inglés
- [Singular value decomposition](https://en.wikipedia.org/wiki/Singular_value_decomposition) · la SVD y sus propiedades, en inglés
- [Eckart–Young theorem](https://en.wikipedia.org/wiki/Eckart%E2%80%93Young_theorem) · la mejor aproximación de rango r, que generaliza el teorema de la sección, en inglés
- [Longevity risk](https://en.wikipedia.org/wiki/Longevity_risk) · definición, medición y transferencia del riesgo de longevidad, en inglés
- [Human Mortality Database](https://www.mortality.org/) · datos de mortalidad de decenas de países; requiere registro gratuito, en inglés
- [World Population Prospects](https://population.un.org/wpp/) · tablas de mortalidad y proyecciones de las Naciones Unidas, sin registro, en inglés
- [Paquete StMoMo](https://cran.r-project.org/package=StMoMo) · modelos estocásticos de mortalidad en R (Lee-Carter, CBD y extensiones), en CRAN (Comprehensive R Archive Network, el repositorio de paquetes de R)
- [Guía de StMoMo](https://cran.r-project.org/web/packages/StMoMo/vignettes/StMoMoVignette.pdf) · la viñeta del paquete, con ejemplos de ajuste y proyección, en inglés
- [Paquete demography](https://cran.r-project.org/package=demography) · Lee-Carter y datos de mortalidad en R, en CRAN
- [numpy.linalg.svd](https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html) · la SVD de NumPy, en inglés
- [statsmodels ARIMA](https://www.statsmodels.org/stable/generated/statsmodels.tsa.arima.model.ARIMA.html) · el modelo con que se ajusta la deriva en la práctica, en inglés
