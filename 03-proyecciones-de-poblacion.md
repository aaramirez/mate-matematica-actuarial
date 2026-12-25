---
titulo: "Proyecciones de población"
curso: "Matemática actuarial"
posicion: "Capítulo 03 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Proyecciones de población

*Con los censos de 1950 a 2020, la recta anuncia 21,75 millones de habitantes para 2024, la exponencial 25,23 y la logística 20,32; la población real es 20,44. Para ir más lejos hay que proyectar por componentes: la matriz de Leslie de las mujeres del país tiene un valor propio dominante de 0,977468 por período de cinco años (−0,456 % anual), así que la población sigue creciendo unos veinticinco años por inercia y después baja. El capítulo demuestra la solución logística y la convergencia a la estructura estable, y enseña a elegir hipótesis y a medir el error de una proyección. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores midieron la población del país del curso: 20 000 000 de habitantes el 1 de enero de 2020, con su pirámide, sus tasas de fecundidad y su mortalidad. Un actuario necesita mirar hacia adelante: cuántos afiliados tendrá un plan de pensiones en 2050, cuántas personas de 65 años habrá para una renta vitalicia, cuántos nacimientos para un seguro escolar. Una **proyección** (*projection*) responde «¿qué población resultaría si se cumplieran estas hipótesis?»; un **pronóstico** (*forecast*) afirma «esto es lo que habrá». La diferencia importa: lo que se calcula aquí es lo primero, y las hipótesis se eligen y se declaran.

El capítulo sube por escalones. Primero, curvas con un solo número que describen el total de habitantes. Después, el método que usan los institutos de estadística: proyectar cada grupo de edad por separado. Al final, la herramienta matemática que lo explica todo: una matriz que se aplica una y otra vez.

## Crecimiento aritmético, geométrico y exponencial

Con dos censos, cada uno de los tres modelos más simples da una proyección. Sea $P(t)$ la población $t$ años después de la fecha inicial, y $P_0=P(0)$.

**Definición 3.1** (los tres modelos de crecimiento). El crecimiento es **aritmético** (*linear growth*) si $P(t)=P_0+ct$: se suma la misma cantidad $c$ de personas cada año. Es **geométrico** (*geometric growth*) si $P(t)=P_0(1+r)^t$ para $t$ entero: se multiplica por el mismo factor $1+r$ cada año. Es **exponencial** (*exponential growth*) si $P(t)=P_0e^{\delta t}$: la población crece de manera continua con la misma tasa instantánea $\delta$.

Entre dos censos separados $T$ años, los parámetros salen despejando: $c=(P_T-P_0)/T$, $r=(P_T/P_0)^{1/T}-1$ y $\delta=\ln(P_T/P_0)/T$. Con el país, entre 2010 y 2020 ($18\,645\,085$ y $20\,000\,000$):

| período | $c$ por año | $r$ | se duplica en |
|---|---|---|---|
| 1990-2000 | $199\,827$ | $1{,}2551\,\%$ | $55{,}6$ años |
| 2000-2010 | $160\,369$ | $0{,}9034\,\%$ | $77{,}1$ años |
| 2010-2020 | $135\,492$ | $0{,}7040\,\%$ | $98{,}8$ años |

Los $\delta$ correspondientes son $0{,}012472$, $0{,}008994$ y $0{,}007015$.

*Diagrama: Los tres modelos de crecimiento desde 20 millones con una tasa del 2 % anual, en escala lineal y en escala logarítmica* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-2))

El geométrico y el exponencial son el mismo modelo con dos lenguajes, y la relación es la de las tasas de interés ([fuerza de interés](https://aaramirez.github.io/mate-matematica-financiera/04-fuerza-de-interes.html) en Matemática financiera): coinciden en cada año entero cuando $1+r=e^\delta$, es decir, $\delta=\ln(1+r)$.

**Proposición 3.2** (tasa relativa y tiempo de duplicación). En el modelo aritmético la tasa relativa de crecimiento $P'(t)/P(t)=c/(P_0+ct)$ decrece con el tiempo; en el exponencial es constante e igual a $\delta$. La población se duplica en $P_0/c$ años en el aritmético y en $\ln 2/\delta$ años en el exponencial; el geométrico tarda $\ln2/\ln(1+r)$, lo mismo que el exponencial con $\delta=\ln(1+r)$.

**Demostración · [Proposición 3.2](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#mact03-prop-crec).** En el aritmético, $P'=c$ y $P'/P=c/(P_0+ct)$, que baja porque el denominador crece. En el exponencial, $P'=\delta P_0e^{\delta t}=\delta P$. La duplicación $P(t)=2P_0$ da $ct=P_0$ en el aritmético y $e^{\delta t}=2$, esto es $t=\ln2/\delta$, en el exponencial. En el geométrico, $(1+r)^t=2$ se resuelve tomando logaritmos: $t=\ln2/\ln(1+r)$. $\blacksquare$

∎

La tabla muestra el problema de los tres: la tasa que describen como fija no lo es. El país creció $3{,}17\,\%$ al año entre 1950 y 1960 y $0{,}70\,\%$ entre 2010 y 2020. Un modelo con una tasa constante, proyectado desde 2010, falla: el aritmético da $20\,248\,777$ para 2020 y el geométrico $20\,399\,694$, contra $20\,000\,000$ observados (2,0 % por encima el segundo).

Con muchos censos se ajusta por mínimos cuadrados. La recta ajustada a los ocho censos de 1950 a 2020 suma $219\,916$ personas por año; la exponencial, ajustada a los logaritmos, tiene $\delta=1{,}8973\,\%$ anual (tasa continua; como tasa anual compuesta, $r=1{,}9154\,\%$). Hay una sutileza: minimizar errores en logaritmos pesa más a los censos pequeños de 1950 y 1960, porque un error de 100 000 personas es relativamente mayor allí.

## El modelo logístico y su capacidad de carga (la ecuación diferencial está en Ecuaciones diferenciales ordinarias)

Malthus ([cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html)) supuso crecimiento sin freno. En 1838 el belga Verhulst propuso frenar: la tasa de crecimiento por persona baja de forma lineal con la población y se anula en un tope $K$, la **capacidad de carga** (*carrying capacity*). El **modelo logístico** (*logistic model*) es la ecuación diferencial

$$
\frac{dP}{dt}=rP\left(1-\frac PK\right),\qquad 0<P_0<K,\tag{3.1}
$$

con $r>0$ la tasa de crecimiento cuando la población es pequeña. La ecuación diferencial se estudia en [Ecuaciones diferenciales ordinarias](https://aaramirez.github.io/mate-ecuaciones-diferenciales/temario.html); aquí se necesita su solución, que se demuestra completa.

**Teorema 3.3** (solución del modelo logístico). La solución de [(3.1)](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#eq:mact03-logistica) con $P(0)=P_0$ es

$$
P(t)=\frac{K}{1+e^{b-rt}},\qquad b=\ln\!\left(\frac K{P_0}-1\right).\tag{3.2}
$$

Es creciente y tiende a $K$. Su velocidad $P'$ es máxima cuando $P=K/2$, en $t^*=b/r$, y vale $rK/4$ ahí. La curva es simétrica: $P(t^*+s)+P(t^*-s)=K$.

**Demostración · [Teorema 3.3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#mact03-teo-logistica).** La idea: la sustitución $u=1/P$ vuelve lineal la ecuación. Con $P>0$, $u'=-P'/P^2=-r/P+r/K=-ru+r/K$. Es una ecuación lineal, $u'+ru=r/K$, cuya solución es $u=1/K+Ce^{-rt}$ (se comprueba derivando: $u'=-rCe^{-rt}$ y $u'+ru=r/K$). Entonces $P=1/u=K/(1+KCe^{-rt})$. Con $P(0)=P_0$, $KC=K/P_0-1=e^b$, y queda [(3.2)](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#eq:mact03-sol). Como $e^{b-rt}\to0$ cuando $t\to\infty$, $P\to K$; y como $e^{b-rt}$ decrece, $P$ crece.

Para la velocidad, $s=P/K$ da $P'=rKs(1-s)$, una parábola en $s$ con máximo en $s=1/2$ y valor $rK/4$; $s=1/2$ equivale a $e^{b-rt}=1$, es decir, $t=t^*=b/r$. Como $P'$ crece hasta $t^*$ y decrece después, $P''$ cambia de signo ahí: es el punto de inflexión. Por último, $P(t^*+s)=K/(1+e^{-rs})$ y $P(t^*-s)=K/(1+e^{rs})$, y $\frac1{1+e^{-x}}+\frac1{1+e^{x}}=1$ para todo $x$, de donde la suma vale $K$. $\blacksquare$

∎

Con los ocho censos del país, la logística (ajustada por mínimos cuadrados no lineales) da $K=22\,325\,560$, $r=4{,}7495\,\%$ por año y un punto de inflexión hacia 1975,19, cuando la población valía $K/2=11\,162\,780$. En 2020 el país está en el 89,4 % de su capacidad. La velocidad máxima, $rK/4=265\,091$ personas por año, se acerca a la observada (280 350 por año entre 1970 y 1980). Y el ajuste es mucho mejor: el error cuadrático medio en los censos es de $83\,896$ personas, contra $515\,436$ de la recta y $1\,580\,231$ de la exponencial.

*Diagrama: Los ocho censos con las tres curvas ajustadas, prolongadas hasta 2060, y el error de cada una frente a la población observada de 2024* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-3))

*Diagrama: La logística ajustada: la curva en S con su punto de inflexión y la velocidad de crecimiento como parábola de la población* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-4))

En 2024 la población observada es $20\,438\,445$. La logística da $20\,324\,441$ ($-0{,}56\,\%$); la recta, $21\,753\,336$ ($+6{,}4\,\%$); la exponencial, $25\,232\,730$ ($+23{,}5\,\%$). Pero esa elección depende de cuándo se mira. Con los censos hasta 1980 la logística estima $K=31{,}5$ millones y proyecta $24{,}8$ millones para 2024; recién con los de 2000 la capacidad de carga se asienta:

| censos hasta | recta | exponencial | logística | $K$ |
|---|---|---|---|---|
| 1980 | $22{,}87$ | $44{,}89$ | $24{,}85$ | $31{,}51$ |
| 1990 | $23{,}33$ | $38{,}66$ | $21{,}56$ | $24{,}58$ |
| 2000 | $23{,}03$ | $32{,}91$ | $20{,}40$ | $22{,}45$ |
| 2010 | $22{,}43$ | $28{,}47$ | $20{,}21$ | $22{,}09$ |
| 2020 | $21{,}75$ | $25{,}23$ | $20{,}32$ | $22{,}33$ |

(Proyección de 2024 de cada curva y capacidad de carga $K$, en millones de personas; la observada es $20{,}44$.)

La logística acierta porque la serie ya muestra el aplanamiento, no porque «sepa» algo del futuro. Y su $K$ no es un límite de recursos: en el país, el freno viene de la transición de la fecundidad. Hay otra limitación: es monótona, nunca baja. Más adelante la matriz de Leslie anuncia que la población de las mujeres alcanzará un máximo hacia 2045 y luego disminuirá; ninguna logística puede verlo.

> **Laboratorio interactivo: Ajusta las curvas aritmética, exponencial y logística a la serie de censos y mira cuánto divergen sus proyecciones**
>
> Con el deslizador usas los censos de 1950 hasta el año elegido y ves las tres curvas con sus parámetros: lo que habría pronosticado cada una con la información de entonces. Predice cuál estará más cerca de 2024 y pulsa «Revelar». ¿Qué pasa con la capacidad de carga K cuando usas solo hasta 1980?
>
> Se ajustan por mínimos cuadrados: la recta a los totales, la exponencial a sus logaritmos y la logística con mínimos cuadrados no lineales (Levenberg-Marquardt). Con el deslizador se descartan los censos posteriores: así se ve qué habría pronosticado cada curva con la información de entonces. Totales del país al 1 de enero; 2024 = 20 438 445.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-lab-1

## Proyección por componentes: cohorte por cohorte

Una curva del total no distingue edades, y un seguro sí: el número de personas de 65 años depende de las que hoy tienen 45. El **método de los componentes** (*cohort-component method*) proyecta cada **cohorte** (*cohort*, el conjunto de personas que nacieron en la misma época) por separado. Con grupos de 5 años y pasos de 5 años, en cada período ocurren tres cosas: cada grupo envejece al siguiente y pierde a los que mueren, las mujeres en edad fértil tienen hijos que forman el nuevo grupo de 0 a 4 años, y llegan o se van migrantes.

*Diagrama: El flujo de la proyección por componentes: base, evaluación de los datos, hipótesis, los tres componentes de cada período y la población proyectada, que se vuelve la nueva base* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-1))

Hay 20 grupos: de 0-4 a 90-94 y el último, abierto, 95 y más (los caps. 1 y 2 separan 95-99 y 100 y más; para la matriz se unen). Sea $P_g(t)$ la población del grupo $g$ ($g=0$ es 0-4) al inicio del año $t$, para cada sexo. La **razón de supervivencia** (*survival ratio*) $S_g$ es la probabilidad de que quien está en el grupo $g$ esté vivo cinco años después, ya en el grupo $g+1$. Se calcula con los años vividos ${}_5L_x$ de una tabla de vida: $S_g={}_5L_{5g+5}/{}_5L_{5g}$, y para el grupo abierto $S_{19}=$ (años vividos desde los 100) / (años vividos desde los 95). La tabla se construye en el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html); aquí se usa la de 2020 del propio país, con $m_x=$ defunciones/exposición por edad simple, que da una esperanza de vida de 81,63 años para las mujeres y 76,21 para los hombres. No es la tabla de los seguros: es la de toda la población, con más mortalidad que una cartera de asegurados.

$$
P_{g+1}(t+5)=S_g\,P_g(t)\quad(g<19),\qquad P_{19}(t+5)=S_{18}P_{18}(t)+S_{19}P_{19}(t).\tag{3.3}
$$

Los **nacimientos** (*births*) salen de las mujeres. Sea $f_g$ la **tasa de fecundidad por edad** (*age-specific fertility rate*) del grupo $g$, los nacidos al año por mujer (el [cap. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html) las define: 105,13 por mil en 25-29 en 2020; la **tasa global de fecundidad** (TGF, *total fertility rate*) es $5\sum f_g=1{,}8227$). Una mujer del grupo $g$ tiene tasa $f_g$ al empezar el período y, si sobrevive, $f_{g+1}$ al terminarlo; con la media de las dos, los nacimientos de cinco años son

$$
B=5\sum_{g}M_g\,\frac{f_g+S_g f_{g+1}}{2},\tag{3.4}
$$

con $M_g$ las mujeres del grupo al inicio. De los nacidos, una proporción $a$ son niñas ($a=0{,}48824$ en 2020, la observada) y sobreviven hasta el final del período en la proporción ${}_5L_0/(5l_0)$: $0{,}9883$ para las niñas y $0{,}9859$ para los niños. Así se completa el grupo 0-4 de cada sexo.

**Ejemplo 3.4** (de 2020 a 2025). En 2020 hay $702\,096$ mujeres de 25 a 29 años. Con $S_5=0{,}99768$ llegan a $700\,465$ al grupo 30-34 en 2025. Como $f_5=0{,}10513$ y $f_6=0{,}10750$, su aporte a los nacimientos es $5\cdot702\,096\cdot\frac{0{,}10513+0{,}99768\cdot0{,}10750}{2}=372\,774$; sumando los ocho grupos de 10 a 49 años, $B=1\,288\,133$ nacimientos entre 2020 y 2024, de los cuales $628\,917$ son niñas ($621\,580$ viven en 2025) y $659\,215$ niños ($649\,891$). Con todo, la población de 2025 es de $20\,583\,918$: mujeres $10\,368\,894$ y hombres $10\,215\,024$.

El **diagrama de Lexis** (*Lexis diagram*, que el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) presenta con detalle) ordena todo esto: el eje horizontal es el año, el vertical la edad, y una cohorte avanza en diagonal, un grupo de edad por cada período.

*Diagrama: Diagrama de Lexis de la proyección: los grupos de edad contra los años, las cohortes avanzando en diagonal y los nacimientos entrando por el grupo 0-4* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-5))

**Observación 3.5** (El caso de Emilia). Emilia Tobar (ficticia, la del hilo del curso) cumple 35 años el 1 de marzo de 2028: nació el 1 de marzo de 1993. El 1 de enero de 2020 tenía 26 años y era una de las $702\,096$ mujeres del grupo 25-29. La proyección sigue a su cohorte: $700\,465$ en 2025 (30-34), $698\,490$ en 2030 (35-39) y $695\,726$ en 2035 (40-44). Su cohorte pierde menos de un 0,5 % cada cinco años: a esas edades la mortalidad casi no cuenta, y lo que cambiaría su tamaño es la migración.

La **migración** (*migration*) se suma al final: si el saldo neto es $\mu$ personas por año, entran $5\mu$ en el período, repartidas por edad según el patrón que se suponga (en el laboratorio, por igual entre los 15 y los 39 años). Con el saldo de 2020 ($-17\,456$), la población de 2025 baja a $20\,496\,638$.

¿Cómo salió la proyección? La interpolación geométrica entre 2020 y 2025 da $20\,465\,786$ para 2024, contra $20\,438\,445$ observados: un $+0{,}13\,\%$. Los nacimientos proyectados de 2020-2024, con las tasas de 2020, son $1\,288\,133$, y los reales $1\,281\,295$ ($+0{,}53\,\%$): la fecundidad siguió bajando. Con el saldo migratorio de 2020 el resultado sería $20\,396\,333$, un $0{,}2\,\%$ por debajo: la migración real tampoco fue constante.

> **Laboratorio interactivo: Proyección por componentes paso a paso: envejece cada cohorte cinco años, aplica la supervivencia y agrega los nacimientos**
>
> Avanzas un paso a la vez: primero cada grupo pasa al siguiente multiplicado por su supervivencia, después se calculan los nacimientos de las mujeres en edad fértil, y por último entran el grupo 0-4 y los migrantes. Sigues la cohorte de Emilia y ves la población total acercarse a la observada de 2024. ¿Cuántas muertes hay en un período y cuántos nacimientos?
>
> Un período de 5 años en tres pasos. Cada grupo de edad pasa al siguiente multiplicado por su probabilidad de sobrevivir S (tabla de vida de 2020 de cada sexo). Los nacimientos son B = 5 · Σ (mujeres del grupo × (tasa del grupo + S × tasa del siguiente) / 2), con 48,8 % de niñas, y sobreviven a la edad de 0-4 con 5L₀/5. La migración neta se reparte por igual entre hombres y mujeres de 15 a 39 años.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-lab-2

## La matriz de Leslie y su valor propio dominante

El método de los componentes de las mujeres es lineal: cada grupo de $t+5$ es combinación de los de $t$. Ordenado en un vector $n(t)$ de 20 entradas (las mujeres por grupo), se escribe con una matriz. La **matriz de Leslie** (*Leslie matrix*; Patrick Leslie, 1945) tiene en la primera fila la fecundidad, en la subdiagonal la supervivencia, y el último grupo abierto se queda en sí mismo:

$$
n(t+5)=L\,n(t),\qquad L=\begin{pmatrix}F_0&F_1&\cdots&F_{18}&F_{19}\\ S_0&0&\cdots&0&0\\ 0&S_1&\cdots&0&0\\ \vdots&&\ddots&&\vdots\\ 0&0&\cdots&S_{18}&S_{19}\end{pmatrix},\qquad F_g=a\,\frac{{}_5L_0}{2}\,(f_g+S_gf_{g+1}).\tag{3.5}
$$

Con $l_0=1$. Para el país, $F$ es cero antes de los 10 años y desde los 50 y alcanza $0{,}2562$ en 25-29; las $S_g$ van de $0{,}9991$ a $0{,}4690$ y $S_{19}=0{,}2081$. Dos pasos son $L^2n(t)$, y $k$ pasos, $n(t+5k)=L^kn(t)$: proyectar es **aplicar una matriz una y otra vez**. Este modelo, el de la mujer como motor de la reproducción, se llama de **dominancia femenina** (*female dominance*): los hombres se proyectan aparte, con los nacimientos que dan las mujeres.

*Diagrama: La matriz de Leslie del país, de 20 por 20, y el vector de mujeres de 2020 que se multiplica por ella para dar el de 2025* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-6))

¿A dónde va la población cuando se repite el producto? La respuesta depende de los valores propios de $L$, y manda el **valor propio dominante** (*dominant eigenvalue*), el de mayor módulo. Se busca con la ecuación característica. Sea $\pi_i=S_0\cdots S_{i-1}$ (con $\pi_0=1$) la probabilidad de llegar viva al grupo $i$ y $a_i=F_i\pi_i$. Si $F_i=0$ desde el grupo $m$ en adelante, sea

$$
\varphi(\lambda)=\sum_{i=0}^{m-1}a_i\,\lambda^{-(i+1)},\qquad\lambda>0.\tag{3.6}
$$

**Proposición 3.6** (una sola raíz positiva). La ecuación $\varphi(\lambda)=1$ tiene exactamente una raíz positiva $\lambda_1$. Si $\lambda_1>S_{19}$, es valor propio de $L$ con un vector propio $u$ de componentes positivas, $u_i=\pi_i\lambda_1^{-i}$ (hasta el grupo 18).

**Demostración · [Proposición 3.6](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#mact03-prop-raiz).** Cada término $a_i\lambda^{-(i+1)}$ es no negativo y estrictamente decreciente en $\lambda$ si $a_i>0$, y hay al menos uno positivo: $\varphi$ es continua y estrictamente decreciente, con $\varphi\to\infty$ cuando $\lambda\to0^+$ y $\varphi\to0$ cuando $\lambda\to\infty$. Por el teorema del valor intermedio hay una raíz de $\varphi=1$, y por la monotonía, solo una. Ahora, $Lu=\lambda u$ significa, en las filas $i\ge1$ (hasta la 18), $\lambda u_i=S_{i-1}u_{i-1}$, de donde $u_i=\pi_i\lambda^{-i}u_0$, y la primera fila, $\lambda u_0=\sum F_iu_i$, da al dividir por $u_0$: $\lambda=\sum F_i\pi_i\lambda^{-i}$, es decir, $\varphi(\lambda)=1$. Recíprocamente, para $\lambda_1$ así definido las $u_i$ cumplen las filas, y la última, $(\lambda_1-S_{19})u_{19}=S_{18}u_{18}$, fija $u_{19}>0$ si $\lambda_1>S_{19}$. $\blacksquare$

∎

*Diagrama: La función φ(λ) de la ecuación de Lotka discreta: decrece y cruza el nivel 1 en un solo punto, y con más fecundidad la raíz se mueve a la derecha* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-8))

Para el país, $\lambda_1=0{,}977468$ por período de cinco años. Hay un corolario inmediato. Sea $R_0=\varphi(1)=\sum F_i\pi_i$ la **tasa neta de reproducción** (TNR, *net reproduction rate*) de la matriz.

**Corolario 3.7** (λ y la reproducción). $\lambda_1>1$ si y solo si $R_0>1$; $\lambda_1=1$ si y solo si $R_0=1$.

**Demostración · [Corolario 3.7](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#mact03-cor-r0).** Como $\varphi$ es estrictamente decreciente y $\varphi(\lambda_1)=1$, se tiene $\varphi(1)>1$ si y solo si $1<\lambda_1$, y $\varphi(1)=1$ si y solo si $1=\lambda_1$. $\blacksquare$

∎

Para el país $R_0=0{,}8708<1$ (el [cap. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html) da $0{,}8700$ porque supone $a=100/205=0{,}4878$, 105 niños por 100 niñas; aquí se usa la proporción observada): cada niña tendrá en promedio menos de una hija. Es la señal de que $\lambda_1<1$. La **tasa global de fecundidad de reemplazo** sale de aquí: si se multiplican todas las $F_i$ por $k$, $R_0$ se multiplica por $k$, y $\lambda_1=1$ cuando $k=1/R_0$: la TGF de reemplazo es $1{,}8227/0{,}8708=2{,}0931$ con la mortalidad de 2020 (2,095 en el cap. 2, por la misma diferencia de $a$; la cifra redonda 2,1 es una aproximación).

Falta una pregunta: ¿qué pasa con los otros valores propios? Los valores propios se estudian en [Álgebra lineal avanzada](https://aaramirez.github.io/mate-algebra-lineal-avanzada/03-valores-propios.html). Aquí basta el resultado general, que se enuncia sin demostrar.

**Teorema 3.8** (de Perron-Frobenius). Si $A$ es una matriz cuadrada con entradas no negativas y **primitiva** (*primitive*: alguna potencia $A^k$ tiene todas sus entradas positivas), su radio espectral $\rho$ es un valor propio simple y positivo con un vector propio de componentes positivas, y todos los demás valores propios cumplen $|\lambda|<\rho$.

Una matriz de Leslie con las $S_g$ positivas es primitiva si dos fecundidades consecutivas son positivas, y entonces la conclusión del teorema se prueba a mano, con lo ya visto.

**Teorema 3.9** (dominancia estricta). Si dos entradas consecutivas de la primera fila son positivas ($F_i>0$ y $F_{i+1}>0$) y $\lambda_1>S_{19}$, todo otro valor propio $\lambda$ de $L$, real o complejo, cumple $|\lambda|<\lambda_1$.

**Demostración · [Teorema 3.9](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#mact03-teo-dominancia).** Sea $\lambda\ne\lambda_1$ un valor propio con $|\lambda|\ge\lambda_1$. Entonces $\lambda\ne0$ y $\lambda\ne S_{19}$ (porque $|S_{19}|<\lambda_1$). Un vector propio $u$ tiene $u_0\ne0$: si $u_0=0$, las filas $\lambda u_i=S_{i-1}u_{i-1}$ dan $u_i=0$ hasta el grupo 18 y la última fila daría $(\lambda-S_{19})u_{19}=0$, o sea $u=0$. Las mismas cuentas de la demostración anterior, válidas con $\lambda$ complejo, dan $\varphi(\lambda)=1$ con $\varphi(\lambda)=\sum a_i\lambda^{-(i+1)}$. Entonces

$$
1=\Bigl|\sum a_i\lambda^{-(i+1)}\Bigr|\le\sum a_i|\lambda|^{-(i+1)}\le\sum a_i\lambda_1^{-(i+1)}=1.
$$

Hay igualdad en las dos desigualdades. La segunda exige $|\lambda|=\lambda_1$ (si fuera mayor, el término positivo sería estrictamente menor). La primera, de la desigualdad triangular, exige que todos los números $a_i\lambda^{-(i+1)}$ no nulos tengan el mismo argumento; para $i$ e $i+1$ con $a_i,a_{i+1}>0$ el cociente $\lambda^{-(i+1)}/\lambda^{-(i+2)}=\lambda$ debe ser real positivo, y con $|\lambda|=\lambda_1$ resulta $\lambda=\lambda_1$: contradicción. $\blacksquare$

∎

En el país, $F_2,\dots,F_9$ son positivas y hay dominancia estricta: los demás valores propios tienen módulo menor o igual que $0{,}8444$, el de un par complejo $0{,}4631\pm0{,}7061\,\mathrm i$, y el cociente $|\lambda_2|/\lambda_1$ vale $0{,}8639$.

**Teorema 3.10** (convergencia a la estructura estable). Sea $L$ diagonalizable con dominancia estricta, $u$ el vector propio de $\lambda_1$ y $w$ el vector propio por la izquierda ($w^\top L=\lambda_1w^\top$). Si $w^\top n(0)>0$, entonces $\lambda_1^{-t}\,n(t)\to c\,u$ con $c>0$, la estructura por edad $n(t)/\sum n(t)$ tiende a $u/\sum u$ (la **estructura estable**, *stable age structure*), y el cociente $\sum n(t+1)/\sum n(t)\to\lambda_1$.

**Demostración · [Teorema 3.10](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#mact03-teo-estable).** Sea $v_1=u,v_2,\dots,v_{20}$ una base de vectores propios con valores propios $\lambda_1,\lambda_2,\dots$, y $n(0)=\sum c_kv_k$. Entonces $n(t)=\sum c_k\lambda_k^{\,t}v_k$ (período a período, cada $L$ multiplica por $\lambda_k$ a su componente) y $\lambda_1^{-t}n(t)=c_1v_1+\sum_{k\ge2}c_k(\lambda_k/\lambda_1)^tv_k$. Como $|\lambda_k/\lambda_1|<1$, los términos con $k\ge2$ tienden a cero, y $\lambda_1^{-t}n(t)\to c_1u$. Multiplicando por $w^\top$ (con $w^\top v_k=0$ para $k\ge2$, porque vectores propios por izquierda y por derecha de valores propios distintos son ortogonales, y $w^\top u\ne0$, pues si no $w$ sería ortogonal a toda la base) se obtiene $c_1=w^\top n(0)/w^\top u>0$. La estructura es $n(t)/\sum n(t)=\bigl(\lambda_1^{-t}n(t)\bigr)/\sum\bigl(\lambda_1^{-t}n(t)\bigr)\to c_1u/\sum c_1u=u/\sum u$, y el cociente de totales es $\lambda_1\sum\lambda_1^{-(t+1)}n(t+1)\big/\sum\lambda_1^{-t}n(t)\to\lambda_1\,c_1\sum u\big/c_1\sum u=\lambda_1$. $\blacksquare$

∎

La condición $w^\top n(0)>0$ dice que hay alguna mujer en un grupo que todavía va a tener hijos (el vector $w$ da el **valor reproductivo**, *reproductive value*, y es cero para las edades posteriores a la fecundidad). Como $w\ge0$ (sale del teorema de Perron-Frobenius aplicado a $L^\top$), basta con que exista esa mujer. La $L$ del país no es diagonalizable (el valor propio $0$ se repite 9 veces, por las edades sin fecundidad), pero esa parte se apaga del todo en 9 períodos y los otros 11 valores propios son distintos: la conclusión vale. El ritmo de convergencia es $|\lambda_2|/\lambda_1$ por período: con $0{,}8639$, cada 10 períodos (50 años) el error que queda se multiplica por $0{,}8639^{10}\approx0{,}23$, y cada 20 períodos, por $\approx0{,}05$.

Con los números del país: el vector de mujeres de 2020 suma $10\,068\,789$; las de 2025, $10\,368\,894$ (el cociente es $1{,}02981$); las de 2030, $10\,601\,895$; el máximo, $10\,877\,729$, llega en 2045; en 2050 son $10\,826\,430$ (cociente $0{,}99528$) y en 2100, $8\,857\,142$ (cociente $0{,}97741$, casi $\lambda_1$). El total sube cuando $\lambda_1<1$ porque hay muchas mujeres jóvenes: cuando entren a la edad fértil, los nacimientos aún crecerán un tiempo. Esa es la **inercia demográfica** (*population momentum*). La estructura estable es muy distinta de la de 2020: 15,3 % de menores de 15 años (frente a 19,5 %) y 26,7 % de 65 años y más (frente a 13,1 %).

*Diagrama: El cociente de totales de períodos sucesivos converge al valor propio dominante desde tres poblaciones iniciales, y los valores propios de L en el plano complejo* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-7))

El $\lambda$ de la matriz se relaciona con la tasa continua $r$ de la ecuación de Lotka del [cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html) por $\lambda=e^{5r}$: aquí, $r=\ln(0{,}977468)/5=-0{,}456\,\%$ anual. El cap. 6 resuelve la ecuación continua con edades simples y obtiene $-4{,}59$ por mil y 26,57 % de 65 y más; la matriz quinquenal da $-4{,}56$ por mil y 26,7 %: son dos discretizaciones del mismo modelo.

> **Laboratorio interactivo: Matriz de Leslie: cambia fecundidad y supervivencia y mira la pirámide converger a una forma estable**
>
> Con los multiplicadores de fecundidad y mortalidad armas la matriz de las mujeres del país y ves, período tras período, cómo la estructura por edad se acerca a la del vector propio dominante. Predice qué pasa con λ si la fecundidad sube a la de reemplazo (TGF 2,1) y compruébalo. ¿Qué mueve más a λ, la fecundidad o la mortalidad?
>
> Mujeres del país en 2020 (10 068 789), grupos de 5 años hasta «95+». La matriz de Leslie se arma con las tasas de fecundidad de 2020 y la supervivencia de la tabla de vida de 2020. Los multiplicadores cambian la fecundidad (TGF 1,823 × k) o elevan la supervivencia de cada período a la potencia m (m < 1 es menos mortalidad). No hay migración.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-lab-3

> **Laboratorio interactivo: El valor propio dominante: aplica la matriz de Leslie una y otra vez y mira el cociente entre poblaciones sucesivas converger a λ**
>
> Partes de la población que elijas (la real, la uniforme, solo niñas, solo mujeres de 60 y más) y aplicas la matriz de 2020; el cociente de totales tiende a λ = 0,977468 con dos excepciones: la fecundidad concentrada en un solo grupo de edad, que debes predecir, y una población sin mujeres en edad fértil ni por llegar a ella («solo mujeres de 60 años y más»), que no produce nacimientos. ¿Cuántas aplicaciones hacen falta para acercarse a λ con cinco decimales?
>
> Empezando de la población que elijas, se aplica la matriz de Leslie una y otra vez: n(t+1) = L n(t). Con la matriz de 2020 el cociente de totales tiende a λ = 0,977468 sea cual sea el arranque, con tal de que haya mujeres en edad fértil o por llegar a ella. Con la fecundidad concentrada en un solo grupo (misma tasa neta de reproducción) la matriz es imprimitiva: sus seis valores propios mayores tienen el mismo módulo y el cociente no se estabiliza.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-lab-4

### Práctica (en la terminal): Proyecta las mujeres del país con una matriz de Leslie en NumPy y calcula su valor propio dominante con numpy.linalg.eig

Trabajas en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con su entorno virtual activado; si llegas directo, crea la carpeta y el entorno como dice el cap. 1. El programa arma la tabla de vida de las mujeres en 2020 con `act.poblacion()`, calcula la supervivencia quinquenal, toma las tasas de fecundidad de `act.nacimientos()`, forma la matriz de $20\times20$, halla su valor propio dominante con `numpy.linalg.eig`, proyecta 40 períodos y compara con la población observada de 2024. Todo es ficticio.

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

1. Guarda este programa como `leslie.py`.

```
"""Cap. 3: proyección de las mujeres del país con una matriz de Leslie y su valor propio dominante.
Uso: python leslie.py   (en la carpeta actuarial, con el entorno activado; escribe leslie.png)"""
import matplotlib.pyplot as plt
import numpy as np

from act import nacimientos, poblacion

G = 20  # grupos de 5 años: 0-4 ... 90-94 y 95 y más
p = poblacion()
mujeres = p[(p.anio == 2020) & (p.sexo == "mujeres")].sort_values("edad")

# 1. supervivencia quinquenal S con la tabla de vida de las mujeres en 2020
m = (mujeres.defunciones / mujeres.exposicion).to_numpy()     # tasa central de mortalidad por edad
a = np.full(101, 0.5)
a[0] = 0.3                                                     # fracción del año que vive quien muere
q = m / (1 + (1 - a) * m)
q[100] = 1.0
l = np.concatenate([[1.0], np.cumprod(1 - q)])                 # sobrevivientes, raíz 1
L = np.append(l[1:101] + a[:100] * (l[:100] - l[1:101]), l[100] / m[100])   # años-persona vividos
L5 = np.array([L[5 * g:5 * g + 5].sum() for g in range(19)] + [L[95:].sum()])
S = np.append(L5[1:] / L5[:-1], L[100] / L[95:].sum())
print(f"Esperanza de vida de las mujeres, 2020: {L.sum():.2f} años")

# 2. fecundidad por edad de la madre (2020) y proporción de niñas
n = nacimientos()
n = n[n.anio == 2020]
f = np.zeros(G)
f[3:10] = (n.nacimientos / n.mujeres).to_numpy()
cero = p[(p.anio == 2020) & (p.edad == 0)].set_index("sexo").poblacion
niñas = cero["mujeres"] / (cero["mujeres"] + cero["hombres"])
print(f"TGF {5 * f.sum():.4f}; niñas entre los nacidos {niñas:.4f}")

# 3. la matriz de Leslie: primera fila de fecundidad, subdiagonal de supervivencia
Lm = np.zeros((G, G))
Lm[0, :] = niñas * (L5[0] / 2) * (f + S * np.append(f[1:], 0))
Lm[np.arange(1, G), np.arange(G - 1)] = S[:-1]
Lm[G - 1, G - 1] = S[-1]

# 4. valor propio dominante con numpy.linalg.eig
w, v = np.linalg.eig(Lm)
k = np.argmax(w.real)
lam = w[k].real
estable = np.abs(v[:, k].real)
estable /= estable.sum()
print(f"lambda = {lam:.6f} por período de 5 años = {100 * np.log(lam) / 5:+.3f} % anual; |lambda2|/lambda = {np.sort(np.abs(w))[-2] / lam:.4f}")

# 5. proyección a partir de las mujeres de 2020
n0 = np.array([mujeres.poblacion.to_numpy()[5 * g:5 * g + 5].sum() for g in range(19)] + [mujeres.poblacion.to_numpy()[95:].sum()], float)
x = n0.copy()
total, cociente = [n0.sum()], []
for t in range(1, 41):
    y = Lm @ x
    cociente.append(y.sum() / x.sum())
    total.append(y.sum())
    x = y
    if t in (1, 6, 16, 40):
        print(f"{2020 + 5 * t}: {y.sum():,.0f} mujeres (cociente con el período anterior {cociente[-1]:.5f})")
n5 = Lm @ n0
real24 = p[(p.anio == 2024) & (p.sexo == "mujeres")].poblacion.sum()
est24 = n0.sum() * (n5.sum() / n0.sum()) ** 0.8
print(f"2024 interpolado: {est24:,.0f}; observado: {real24:,.0f}; error {100 * (est24 / real24 - 1):+.2f} %")

fig, ejes = plt.subplots(1, 2, figsize=(11, 4.2))
ejes[0].barh(range(G), 100 * n0 / n0.sum(), color="C0", alpha=0.6, label="2020")
ejes[0].plot(100 * estable, range(G), color="C2", marker="o", ms=3, label="estructura estable")
ejes[0].set_yticks(range(0, G, 2), [f"{5 * g}-{5 * g + 4}" if g < 19 else "95+" for g in range(0, G, 2)])
ejes[0].set_xlabel("% de las mujeres")
ejes[0].legend()
ejes[1].plot(range(1, 41), cociente, marker="o", ms=3)
ejes[1].axhline(lam, color="C2", ls="--", label=f"λ = {lam:.4f}")
ejes[1].set_xlabel("períodos de 5 años")
ejes[1].set_ylabel("cociente de totales")
ejes[1].legend()
plt.tight_layout()
plt.savefig("leslie.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python leslie.py

# macOS y Linux
python3 leslie.py
```

3. Multiplica `f` por 1,15 antes de armar la matriz y mira cómo cambia `lam`; después eleva `S` a la potencia 0,7.

**Qué observar:** que `lam` vale $0{,}977468$, y que el cociente de totales de la proyección termina en ese mismo número (la tasa de largo plazo es el valor propio dominante). Que la relación entre el segundo valor propio y el primero, $0{,}8639$, dice la rapidez con que se olvida la pirámide inicial. Y que, con la fecundidad 1,15 veces mayor, $\lambda$ pasa a $1{,}0002$: la fecundidad de reemplazo ($2{,}093$ en la matriz de 2020) lo lleva a $1$.

## Hipótesis, evaluación de la información y análisis de resultados

La matemática de la sección anterior es exacta; lo incierto son los datos y las hipótesis. Una proyección se hace en tres tiempos.

**Evaluar la información.** La base de la proyección es el último censo, y sus errores se arrastran. En el país, la edad declarada en 2020 atrae los dígitos 0 y 5: el índice de Whipple de las edades 23 a 62 es $156{,}0$ declarado, frente a $100{,}1$ verdadero ([cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html)). Con grupos de cinco años, el efecto parece pequeño: la población de 2025 proyectada con las edades declaradas es un $0{,}12\,\%$ menor, pero los nacimientos bajan de $1\,288\,133$ a $1\,270\,947$ ($-1{,}3\,\%$), porque las mujeres de 20-24 años quedan subestimadas en $35\,953$ y justo ahí están las tasas altas. Otras revisiones: la cobertura del censo (omisión), el registro de nacimientos (subregistro), la consistencia entre censos con la ecuación compensadora del [cap. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html) y las tasas de fecundidad que no estén en descenso.

**Elegir las hipótesis.** Cada componente lleva la suya, y lo normal es una **hipótesis media** (*medium variant*) y variantes alta y baja (*scenarios*). Para la fecundidad del país:

| TGF | $\lambda$ | anual | 2050 | 2100 |
|---|---|---|---|---|
| 1,4 | $0{,}93627$ | $-1{,}317\,\%$ | $9{,}96$ | $5{,}90$ |
| 1,823 (2020) | $0{,}97747$ | $-0{,}456\,\%$ | $10{,}83$ | $8{,}86$ |
| 2,1 (reemplazo) | $1{,}00055$ | $+0{,}011\,\%$ | $11{,}41$ | $11{,}29$ |
| 2,5 | $1{,}02994$ | $+0{,}590\,\%$ | $12{,}27$ | $15{,}59$ |

($\lambda$ por período de 5 años; tasa anual equivalente; mujeres en 2050 y en 2100, en millones.)

La mortalidad pesa menos de lo que parece para el tamaño total: elevar la supervivencia a la potencia 0,7 (mucho menos mortalidad) mueve $\lambda$ de $0{,}97747$ a $0{,}97795$. Cambia mucho, en cambio, la edad: es el tema del [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html). La migración, como se vio, mueve el nivel unos décimos de punto por año.

*Diagrama: Las mujeres del país de 2020 a 2100 bajo cuatro hipótesis de fecundidad, con su valor propio dominante y la población observada de 2024* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-10))

**Analizar los resultados.** Los tres cuidados de siempre: comparar con lo que ya pasó, mostrar un rango y mirar la estructura, no solo el total. Con la hipótesis media sin migración, el país pasa de $20\,000\,000$ a $21\,479\,185$ en 2040 y $21\,345\,350$ en 2050: casi estable. Pero por dentro cambia todo: los menores de 15 años bajan de $20{,}1\,\%$ a $16{,}4\,\%$ y los de 65 y más suben de $11{,}8\,\%$ a $22{,}7\,\%$; la **relación de dependencia** (*dependency ratio*: menores de 15 más mayores de 64, por cada cien de 15 a 64 años) sube de $46{,}7$ a $64{,}1$.

*Diagrama: Las pirámides del país en 2020, 2035 y 2050 por componentes: la base se angosta y la cima se ensancha* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html#03-diagrama-9))

Dos advertencias para el actuario. La primera, que el largo plazo depende casi solo de la fecundidad supuesta, como muestra el cuadro: en 2100 las cuatro hipótesis van de 5,9 a 15,6 millones de mujeres. La segunda, que las proyecciones de población son la **base de otras proyecciones**: del número de afiliados de un plan de pensiones ([cap. 19](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html)), de la mortalidad futura ([cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html)) y del tamaño de una cartera. Un error en la base se arrastra a todas.

> **En la práctica.** Las proyecciones oficiales de las Naciones Unidas (*World Population Prospects*) y de los institutos de estadística usan el método de los componentes por edad y sexo; el de las Naciones Unidas es probabilístico y simula miles de trayectorias (paquete `bayesPop` de R). Para las matrices hay `popdemo` en R. Una aseguradora usa la proyección para dimensionar un negocio de rentas o de salud, y un plan de pensiones, para su valuación.

## Ejercicios

**Ejercicio 3.1** ★☆☆. Con los censos de 2010 ($18\,645\,085$) y 2020 ($20\,000\,000$) calcula $c$, $r$ y $\delta$, y proyecta 2030 con el modelo aritmético y con el geométrico. ¿En cuántos años se duplicaría la población con $r$?

**Pista.** $c=(P_T-P_0)/T$, $r=(P_T/P_0)^{1/T}-1$; el geométrico proyecta $P_{2030}=P_{2020}(1+r)^{10}$.

**Solución.** $c=135\,492$ por año; $r=0{,}7040\,\%$; $\delta=\ln(20\,000\,000/18\,645\,085)/10=0{,}007015$. Para 2030: aritmético $20\,000\,000+1\,354\,920=21\,354\,920$; geométrico $20\,000\,000\cdot1{,}0726\,70=21\,453\,375$. Se duplicaría en $\ln2/\ln(1{,}00704)=98{,}8$ años.

**Ejercicio 3.2** ★☆☆. Una población de 20 millones crece al 2 % anual con el modelo geométrico. ¿En cuántos años se duplica? ¿En cuántos con el modelo aritmético que suma el 2 % de $P_0$ cada año?

**Pista.** Usa la proposición sobre la duplicación: $\ln2/\ln(1+r)$ y $P_0/c$.

**Solución.** Geométrico: $\ln2/\ln1{,}02=35{,}00$ años. Aritmético: $c=0{,}02P_0$ y $P_0/c=50$ años. La diferencia (15 años) crece cuanto más se alarga el horizonte.

**Ejercicio 3.3** ★★☆. Con $K=22\,325\,560$, $b=1{,}19655$ y $r=0{,}47495$ por década (el tiempo $t$ en décadas desde 1950, como en el ajuste), calcula la población que da la logística en 1990 y compárala con el censo ($15\,043\,125$). Calcula también en qué año la población pasa del 10 % al 90 % de $K$ y cuánto tarda.

**Pista.** En décadas, $t=4$ para 1990 y $P=K/(1+e^{b-0{,}47495\,t})$. De $10\,\%$ a $90\,\%$ de $K$ cambia $b-rt$ de $\ln9$ a $-\ln9$.

**Solución.** $b-0{,}47495\cdot4=1{,}19655-1{,}8998=-0{,}70325$ y $P=K/(1+e^{-0{,}70325})=22\,325\,560/1{,}494974=14\,933\,744$: 109 381 personas menos (0,7 %). La población pasa del 10 % al 90 % de $K$ hacia 1929 y 2021,5 (años $1950+10(b\mp\ln9)/r$), un paso que dura $2\ln9/r=2\cdot2{,}1972/0{,}047495=92{,}5$ años.

**Ejercicio 3.4** ★☆☆. Con $f_6=0{,}1075$, $f_7=0{,}0593$, $S_6=0{,}99718$ y $725\,566$ mujeres de 30-34 años en 2020, calcula su aporte a los nacimientos de los cinco años siguientes con la fórmula de $B$.

**Pista.** $5\cdot M_6\cdot(f_6+S_6f_7)/2$.

**Solución.** $5\cdot725\,566\cdot(0{,}1075+0{,}99718\cdot0{,}0593)/2=5\cdot725\,566\cdot0{,}083317=302\,261$ nacimientos, un 23,5 % de los $1\,288\,133$ de todo el período.

**Ejercicio 3.5** ★★☆. Sea $L$ con $F=(0;\,1{,}2;\,1{,}2)$ y $S=(0{,}8;\,0{,}6)$ (tres grupos). Muestra que $\lambda=1{,}2$ es valor propio, calcula su estructura estable y $R_0$, y proyecta el total desde $n(0)=(100;\,0;\,0)$ durante 3 períodos.

**Pista.** La ecuación es $\lambda^3=F_1S_0\lambda+F_2S_0S_1$, es decir, $\lambda^3=0{,}96\lambda+0{,}576$. El vector propio es $(1,\;S_0/\lambda,\;S_0S_1/\lambda^2)$.

**Solución.** $1{,}2^3=1{,}728=0{,}96\cdot1{,}2+0{,}576$. El vector es $(1;\,2/3;\,1/3)$ y la estructura estable $(1/2;\,1/3;\,1/6)$. $R_0=0{,}96+0{,}576=1{,}536>1$, consistente con $\lambda>1$. La proyección: $n(1)=(0;\,80;\,0)$, $n(2)=(96;\,0;\,48)$ con total $144$, y $n(3)=(57{,}6;\,76{,}8;\,0)$ con total $134{,}4$. Los cocientes, $0{,}8;\,1{,}8;\,0{,}933;\,1{,}371;\,1{,}15;\,1{,}2;\,1{,}217$, se acercan a $1{,}2$ oscilando, porque los otros valores propios, de módulo $0{,}693$, tardan en apagarse.

**Ejercicio 3.6** ★★☆. Demuestra que si todas las $F_i$ se multiplican por $k>0$, el valor propio dominante $\lambda_1(k)$ es creciente en $k$ y vale $1$ cuando $k=1/R_0$. Calcula la TGF de reemplazo con $R_0=0{,}8708$ y TGF $1{,}8227$.

**Pista.** La ecuación es $k\,\varphi(\lambda)=1$; $\varphi$ es decreciente.

**Solución.** La ecuación característica es $k\varphi(\lambda)=1$, esto es, $\varphi(\lambda)=1/k$; $\varphi$ es estrictamente decreciente, así que $\lambda_1(k)=\varphi^{-1}(1/k)$ crece cuando $1/k$ baja. Y $\lambda_1=1$ cuando $\varphi(1)=R_0=1/k$. La TGF de reemplazo es $1{,}8227/0{,}8708=2{,}0931$.

**Ejercicio 3.7** ★★★. Ajusta la exponencial a los $n$ censos con mínimos cuadrados en logaritmos: demuestra que $\hat\delta=\sum(t_i-\bar t)\ln P_i\big/\sum(t_i-\bar t)^2$ y que $\hat P_0=\exp(\overline{\ln P}-\hat\delta\bar t)$. Comprueba que con los ocho censos ($t$ en décadas) $\hat\delta=0{,}18973$ por década. ¿Por qué $\hat P_0=6\,197\,686$ no coincide con el censo de 1950?

**Pista.** Minimiza $\sum(\ln P_i-\ln P_0-\delta t_i)^2$ derivando en $\ln P_0$ y en $\delta$.

**Solución.** Con $c=\ln P_0$, las condiciones $\sum(\ln P_i-c-\delta t_i)=0$ y $\sum t_i(\ln P_i-c-\delta t_i)=0$ dan $c=\overline{\ln P}-\delta\bar t$ y, al sustituir, la fórmula de $\hat\delta$ (la pendiente de la regresión simple). Con $\overline{\ln P}=16{,}30372$, $\bar t=3{,}5$ y $\sum(t-\bar t)^2=42$, resulta $\hat\delta=0{,}18973$ por década y $\hat P_0=e^{16{,}30372-0{,}18973\cdot3{,}5}=6\,197\,686$. No coincide con 5 287 000 porque la recta se ajusta a todos los puntos: el censo de 1950 queda $14{,}7\,\%$ por debajo del ajuste.

**Ejercicio 3.8** ★★★. Sea $L=\begin{pmatrix}0&0&2\\0{,}5&0&0\\0&0{,}5&0\end{pmatrix}$. Calcula sus valores propios y muestra que $n(t)$ desde $(100;\,0;\,0)$ no converge a una estructura estable. ¿Qué falla del teorema de dominancia?

**Pista.** La ecuación es $\lambda^3=F_2S_0S_1=0{,}5$; aplica $L$ a mano seis veces.

**Solución.** $\lambda^3=2\cdot0{,}5\cdot0{,}5=0{,}5$: las tres raíces cúbicas de $0{,}5$ tienen el mismo módulo, $0{,}7937$. Desde $(100;\,0;\,0)$ las poblaciones son $(0;\,50;\,0)$, $(0;\,0;\,25)$, $(50;\,0;\,0)$, $(0;\,25;\,0)$, $(0;\,0;\,12{,}5)$, $(25;\,0;\,0)$: totales $100,\,50,\,25,\,50,\,25,\,12{,}5,\,25$, con cociente $0{,}5;\,0{,}5;\,2$ que se repite. Falla la hipótesis de dos $F_i$ consecutivas positivas: solo hay una, la matriz no es primitiva y no hay valor propio estrictamente dominante.

## Con la IA

### Prompt para la IA: Audita mi proyección

```
Te paso las hipótesis de una proyección por componentes (fecundidad, mortalidad y migración, con sus fuentes), la población base por edad y sexo, y los resultados de 2030 y 2050. Dime, en este orden: qué datos de la base podrían estar mal medidos (edades redondeadas, omisión, subregistro) y cómo comprobarlo; qué hipótesis mueve más el total y cuál mueve más la estructura por edad; si la proyección es consistente con el último dato observado que no usé en el ajuste; y qué rango de variantes mostrarías. No me des una cifra única como si fuera un pronóstico.
```

## La idea clave

Un total de población se puede describir con una curva (aritmética, exponencial, logística), pero ninguna sabe de edades ni baja nunca. El método de los componentes proyecta cada cohorte: la hace envejecer con su supervivencia, calcula los nacimientos con la fecundidad de las mujeres y agrega la migración. Para las mujeres, eso es multiplicar por una matriz de Leslie, y $n(t+5k)=L^kn(t)$. La ecuación $\varphi(\lambda)=1$ tiene una sola raíz positiva $\lambda_1$, estrictamente dominante si hay dos edades fértiles consecutivas, y la población tiende a una estructura estable que crece o decrece a razón $\lambda_1$. En el país, $\lambda_1=0{,}977468$ por cinco años: crece unos veinticinco años por inercia y luego baja. Con una tasa neta de reproducción de $0{,}8708$, el largo plazo depende sobre todo de la fecundidad que se suponga.

*Proyectar por componentes es aplicar una matriz una y otra vez: a la larga, manda su valor propio dominante.*

## Pruébate

### Pruébate

- **¿Qué distingue una proyección de un pronóstico?**
  Respuesta: La proyección dice qué resultaría si se cumplieran las hipótesis declaradas; el pronóstico afirma lo que va a ocurrir.
- **¿Cuándo coinciden el crecimiento geométrico y el exponencial?**
  Respuesta: En los años enteros, con $1+r=e^\delta$, esto es $\delta=\ln(1+r)$.
- **¿Qué valor tiene la velocidad máxima de la logística y en qué punto ocurre?**
  Respuesta: $rK/4$, cuando la población vale $K/2$ (el punto de inflexión).
- **¿Qué paso de la proyección por componentes usa la fecundidad?**
  Respuesta: El cálculo de los nacimientos del período, con las mujeres en edad fértil; no interviene en el envejecimiento de las cohortes.
- **¿Qué dice $\varphi(\lambda)=1$?**
  Respuesta: Que el valor propio dominante de una matriz de Leslie es la única raíz positiva de la ecuación de Lotka discreta.
- **¿Por qué la población de las mujeres del país sigue creciendo si $\lambda_1<1$?**
  Respuesta: Porque la estructura de 2020 es joven: la inercia demográfica; el efecto de los demás valores propios dura mientras no se apaguen.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se proyecta la población de un municipio pequeño con el método de la razón de cohorte y cambio (*cohort-change ratio*)?
   Pista: busca «cohort change ratio method small area population projection».
2. ¿Qué es el problema de los dos sexos en las proyecciones y cómo se resuelve cuando los nacimientos dependen de hombres y mujeres a la vez?
   Pista: busca «two-sex problem demography».
3. ¿Qué forma tiene el perfil de migración por edad de Rogers y Castro y por qué se usa para repartir un saldo migratorio?
   Pista: busca «Rogers-Castro migration age schedule».
4. ¿Qué es la «migración de reemplazo» (*replacement migration*) y cuántos migrantes harían falta para mantener constante una población?
   Pista: busca «replacement migration United Nations 2000».
5. ¿Qué es una matriz de Lefkovitch y cuándo conviene clasificar por etapas de vida en vez de por edad?
   Pista: busca «Lefkovitch matrix stage-structured».

## Para saber más

### Para saber más

- [Leslie matrix (Wikipedia)](https://en.wikipedia.org/wiki/Leslie_matrix) · la matriz, su valor propio dominante y su historia, en inglés
- [Perron-Frobenius theorem (Wikipedia)](https://en.wikipedia.org/wiki/Perron%E2%80%93Frobenius_theorem) · el teorema general del que la dominancia estricta de la matriz de Leslie es un caso
- [Logistic function (Wikipedia)](https://en.wikipedia.org/wiki/Logistic_function) · la curva logística, sus propiedades y sus usos, en inglés
- [Lexis diagram (Wikipedia)](https://en.wikipedia.org/wiki/Lexis_diagram) · el diagrama de edad contra año con que se sigue a las cohortes
- [Population momentum (Wikipedia)](https://en.wikipedia.org/wiki/Population_momentum) · la inercia que hace crecer una población con fecundidad bajo el reemplazo
- [World Population Prospects (Naciones Unidas)](https://population.un.org/wpp/) · las proyecciones oficiales por país, con datos y documentación del método
- [popdemo: modelos demográficos con matrices de proyección (paquete de R)](https://cran.r-project.org/package=popdemo) · paquete de R para matrices de Leslie y de Lefkovitch
