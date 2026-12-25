---
titulo: "Generadores de escenarios económicos y model points para la proyección actuarial"
curso: "Matemática actuarial"
posicion: "Capítulo 21 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Generadores de escenarios económicos y model points para la proyección actuarial

*Casi todo el curso usó una tasa fija del 5 % (el cap. 20, una curva plana del 4 %) y un solo futuro económico. Pero Seguros Ejemplo le ofrece a Emilia Tobar algo que ninguna tasa fija describe: dejar su prima única de 34 519,80 dólares invertida en acciones durante 30 años con la garantía de que el saldo **nunca bajará de esa prima acumulada al 3 % anual**. En el escenario central la garantía vale **cero**; promediada sobre los futuros posibles vale **8 751,95 dólares**, el 25,4 % de la prima. El capítulo construye el **generador de escenarios económicos** que permite calcular ese promedio (tasa corta de Vasicek con paso exacto y acciones correlacionadas, con la semilla 2026), demuestra la **prueba de martingala** (*martingale*) que separa el mundo neutral al riesgo (*risk-neutral*, el de valorar) del mundo real (el valor descontado de la acción promedia 0,998 ± 0,013 en el primero y 2,31 en el segundo), calibra el modelo, mide el error de Monte Carlo (con 10 000 escenarios, 8 730,20 ± 99,48) y comprime una cartera de 10 000 pólizas en 100 *model points* con un error de 0,08 %, unas sesenta veces menor que el ruido de la simulación. Cierra el curso: el hilo de Emilia, de los 35 a los 65 años.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html.

El material de Matemática está en proceso de curado: puede tener errores.

Casi todo el curso calculó con una **tasa técnica** fija, el 5 % (el [cap. 20](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html) descontó con una curva plana del 4 %), y con una mortalidad fija, la SULT (*Standard Ultimate Life Table*). Para un seguro sin garantías de inversión alcanza: la prima ([cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html)) y la reserva ([cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html)) son valores esperados con una curva plana. Pero los productos de ahorro y jubilación llevan **garantías** y **opciones** que dependen de cómo se muevan las tasas y las acciones, y una curva plana las valora mal. La industria proyecta la cartera bajo miles de futuros económicos, generados por un **generador de escenarios económicos** (GEE, *economic scenario generator*, ESG), y resume la cartera en unos cientos de ***model points*** para que el cálculo quepa en un cierre. En este capítulo la mortalidad es determinística: la SULT sin mejora; el [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html) ya midió su tendencia. Lo aleatorio aquí es la economía.

**Observación 21.1** (El caso de Emilia). **Emilia Tobar** (ficticia) cumple 35 años el **1 de marzo de 2028** en Seguros Ejemplo. En el [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) pagó 34 519,80 dólares de prima única por su renta de jubilación (con la SULT sin mejora; el [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html) la sube a 37 058,86). Aquí la aseguradora le ofrece otra versión: dejar esos 34 519,80 invertidos en acciones durante 30 años con una **garantía de rendimiento mínimo** (*minimum return guarantee*): el saldo, al pagarse, **no será menor que $34\,519{,}80\cdot1{,}03^t$**. Se paga al final del año en que Emilia muere o, si vive, al final del año 30 (1-3-2058, a los 65 años), y entonces se convierte en renta. A los 30 años la garantía equivale a 83 788,62 dólares, y la probabilidad de cada pago sale de la SULT: la de cobrar en el año 30 es ${}_{29}p_{35}=0{,}955059$. ¿Cuánto vale esa garantía hoy y con qué error se calcula?

> **Imagínalo así.** Un paraguas gratis. Si el pronóstico central dice «sol todo el año», el paraguas vale cero; pero la lluvia no llega en promedio, llega algunos días, y esos días el paraguas vale mucho. Su valor es el promedio sobre todos los días posibles, no el valor del día promedio. Una garantía de inversión es ese paraguas: paga solo cuando el mercado cae.

## Por qué una sola tasa no basta: garantías, opciones del asegurado y su valor temporal

Una **garantía** (*guarantee*) obliga a la aseguradora a pagar un mínimo pase lo que pase en los mercados: una tasa mínima, un capital garantizado a los 65 años, un rescate que no baja de lo aportado. Una **opción del asegurado** (*policyholder option*) deja que el cliente decida algo que puede costarle a la aseguradora: rescatar, retirar saldo, convertirlo en renta con un factor fijado hoy. Ambas tienen la forma de una **opción financiera**: pagan $\max(G-F,0)$, lo que el mínimo $G$ supera al valor $F$ del fondo. Esa función es **convexa**.

Una opción del asegurado muy común es la **caducidad dinámica** (*dynamic lapse*): la tasa de caducidad de la cartera sube cuando el mercado rinde más que la póliza y baja cuando rinde menos. Como depende de la economía, solo se modela con escenarios, no con una tabla fija; el [cap. 17](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html) la deja para este capítulo.

**Proposición 21.2** (el promedio de una opción no es la opción del promedio). Si $\varphi$ es convexa y $X$ tiene esperanza finita, $E[\varphi(X)]\ge\varphi(E[X])$ (desigualdad de Jensen, [Probabilidad](https://aaramirez.github.io/mate-probabilidad/07-esperanza-y-momentos.html)). Con $\varphi(s)=\max(G-s,0)$: $E[\max(G-S,0)]\ge\max(G-E[S],0)$.

Por dólar de prima, el fondo vale hoy 1 y la garantía a 30 años, $1{,}03^{30}=2{,}4273$. El **escenario central**, el fondo que crece a la curva de tasas del modelo, llega a $S_{30}=2{,}9722$ y la garantía paga $\max(2{,}4273-2{,}9722,0)=0$. Pero en el 59,3 % de los escenarios simulados el fondo queda por debajo de la garantía. Sumados los 30 años de la póliza con la SULT, la garantía de Emilia vale **8 751,95 dólares**, el 25,4 % de su prima. Lo que vale en el escenario central (aquí cero) es el **valor intrínseco** (*intrinsic value*); el resto es el **valor temporal** (*time value*), el precio de la dispersión de los futuros.

*Diagrama: **La garantía de Emilia: escenario central frente a promedio.** A la izquierda, el histograma del índice de acciones dentro de 30 años en 10 000 escenarios de los que sirven para valorar (los neutrales al riesgo, sección 3): mediana 1,93, escenario central 2,97 y garantía 2,43; en rojo, el 59 % de los escenarios en que el índice no alcanza la garantía. A la derecha, el pago $(G-S_{30})^+$: cero en el escenario central, 0,50 en la mediana y 0,2546 en promedio descontado. La garantía completa vale 8 751,95 dólares.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-1))

## El generador de escenarios económicos: tasas, rendimientos de acciones e inflación con sus correlaciones

Un GEE produce, a partir de una **semilla** (*seed*), $N$ **escenarios**: trayectorias conjuntas, mes a mes, de lo que el negocio necesita: la **curva de tasas** (que da el descuento), el **rendimiento de las acciones** (el fondo del saldo), la **inflación** (productos indexados y gastos) y, según el caso, diferenciales de crédito o tipos de cambio. Cada variable tiene su modelo, y se acoplan por una matriz de **correlaciones** entre sus ruidos. Aquí se usan las dos variables que fijó el curso: la tasa corta de Vasicek y un índice de acciones con $\mu=7\,\%$, $\sigma_S=18\,\%$ y correlación $\rho=-0{,}2$ con la tasa.

El acoplamiento tiene una receta: normales **independientes** mezcladas con la factorización de Cholesky (*Cholesky factorization*) $C=LL^{\top}$, una «raíz cuadrada» de la matriz de correlaciones; si $z$ son normales independientes, $Lz$ tiene correlaciones $C$. Con dos variables:

$$
\xi_S=\rho\,z_r+\sqrt{1-\rho^2}\,z_{\perp},\qquad \operatorname{Var}(\xi_S)=\rho^2+(1-\rho^2)=1,\qquad \operatorname{Cov}(\xi_S,z_r)=\rho.\tag{21.1}
$$

Aquí $z_r$ es el incremento browniano de la tasa normalizado, $\Delta W^r/\sqrt h$, y $z_{\perp}$ es una normal independiente.

*Diagrama: **El generador de escenarios por dentro.** Semilla 2026 → números uniformes (mulberry32) → normales independientes (con Box-Muller, que convierte dos uniformes en dos normales) → correlación con coeficiente −0,2 → paso exacto de Vasicek para la tasa y su integral → crecimiento de las acciones con esa integral (neutral al riesgo) o con el 7 % (mundo real) → salidas por escenario: tasa, factor de descuento, índice de acciones y curva. La calibración fija los parámetros y la medida elige el mundo.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-2))

Una regla de oficio: **el azar sale de una semilla**, para repetir y auditar el cálculo (la simulación de procesos está en [Simulación](https://aaramirez.github.io/mate-simulacion/06-simular-procesos.html), cap. 6). Aquí los uniformes salen de mulberry32 con la semilla 2026, y los laboratorios usan la misma secuencia. Los escenarios no son pronósticos: son **muestras** de un modelo.

## Un modelo de tasa corta como ejemplo: Vasicek discretizado y la curva que genera

La tasa corta $r_t$ es el interés instantáneo, el que paga hoy un depósito de un instante. El **modelo de Vasicek** (*Vasicek model*) supone que sigue un proceso de Ornstein-Uhlenbeck:

$$
dr_t=a\,(b-r_t)\,dt+\sigma\,dW_t.\tag{21.2}
$$

Es un perro atado con una cuerda elástica: $b$ es el poste (el **nivel de largo plazo**), $a$ la rigidez de la cuerda (la **velocidad de reversión**, *mean reversion*) y $\sigma$ lo que el perro se agita. (Esta $b$ es un nivel de tasa, no la suma asegurada $b$ de los capítulos anteriores.) Con $a=0{,}15$, $b=4\,\%$, $\sigma=1\,\%$ y $r_0=3\,\%$ la tasa sube sin prisa hacia el 4 % y se mueve a su alrededor con desviación estacionaria $\sigma/\sqrt{2a}=1{,}83\,\%$. Los modelos de tasas a fondo están en [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html), cap. 15; Vasicek sirve aquí porque tiene **solución exacta** y se simula sin error de discretización.

**Proposición 21.3** (el paso exacto de Vasicek). Para $h>0$, dado $r_t$, la tasa $r_{t+h}$ es normal con

$$
E[r_{t+h}\mid r_t]=b+(r_t-b)e^{-ah},\qquad \operatorname{Var}(r_{t+h}\mid r_t)=\frac{\sigma^2\bigl(1-e^{-2ah}\bigr)}{2a}.\tag{21.3}
$$

Además, $I=\int_t^{t+h}r_s\,ds$ es normal conjunta con $r_{t+h}$ y con $\Delta W=W_{t+h}-W_t$, y $I=bh+(r_t-b)\dfrac{1-e^{-ah}}{a}+\dfrac{\sigma\,\Delta W-X}{a}$, con $X=\sigma\int_t^{t+h}e^{-a(t+h-s)}dW_s$.

**Demostración · [Proposición 21.3](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#mact21-paso).** Por la regla del producto de Itô, $d\bigl(e^{at}(r_t-b)\bigr)=e^{at}\bigl[a(r_t-b)\,dt+dr_t\bigr]=\sigma e^{at}\,dW_t$. Integrando de $t$ a $t+h$ y multiplicando por $e^{-a(t+h)}$: $r_{t+h}-b=(r_t-b)e^{-ah}+X$, con $X=\sigma\int_t^{t+h}e^{-a(t+h-s)}dW_s$. La integral de una función determinista contra $dW$ es normal de media 0 y, por la isometría de Itô, de varianza $\sigma^2\int_0^he^{-2au}du=\sigma^2(1-e^{-2ah})/(2a)$. Para la integral de la tasa, de $r_s-b=(r_t-b)e^{-a(s-t)}+\sigma\int_t^se^{-a(s-u)}dW_u$ se integra en $s$ y se cambia el orden de integración: $\int_t^{t+h}r_s\,ds=bh+(r_t-b)\frac{1-e^{-ah}}{a}+\frac{\sigma}{a}\int_t^{t+h}\bigl(1-e^{-a(t+h-u)}\bigr)dW_u$, que es la expresión de $I$. Como $X$, $\Delta W$ e $I$ son integrales de funciones deterministas contra el mismo $W$, son conjuntamente normales. Por la isometría de Itô, $\operatorname{Var}(\Delta W)=h$ y $\operatorname{Cov}(X,\Delta W)=\sigma\int_0^he^{-au}du=\sigma(1-e^{-ah})/a$. $\blacksquare$

∎

$X$ y $\Delta W$ están correlacionados, con $\operatorname{Var}(\Delta W)=h$ y $\operatorname{Cov}(X,\Delta W)=\sigma(1-e^{-ah})/a$. Cada paso los simula con la Cholesky de esa matriz de covarianza de $2\times2$ y una tercera normal independiente, para la parte de las acciones que no depende de la tasa. Así la tasa y su integral tienen **exactamente** la ley del modelo, con pasos mensuales o anuales. El **factor de descuento** (*discount factor*) del escenario es $D_t=\exp(-\int_0^tr_s\,ds)$, la cuenta de ahorro al revés, y su promedio reproduce el precio de un bono cupón cero, $P(0,T)=E_Q[D_T]$, que en Vasicek tiene forma cerrada:

$$
P(0,T)=e^{A(T)-B(T)\,r_0},\quad B(T)=\frac{1-e^{-aT}}{a},\quad A(T)=\Bigl(b-\frac{\sigma^2}{2a^2}\Bigr)\bigl(B(T)-T\bigr)-\frac{\sigma^2B(T)^2}{4a}.\tag{21.4}
$$

El rendimiento a $T$ años es $y(T)=-\ln P(0,T)/T$. La **curva de hoy** sube de 3,07 % a un año a 3,63 % a 30 años y tiende a $b-\sigma^2/(2a^2)=3{,}78\,\%$, algo menos que $b$ por la convexidad.

| plazo $T$ | 1 | 2 | 5 | 10 | 20 | 30 |
|---|---|---|---|---|---|---|
| $y(T)$ hoy, % | 3,070 | 3,131 | 3,272 | 3,420 | 3,565 | 3,631 |
| $P(0,T)$ | 0,9698 | 0,9393 | 0,8491 | 0,7104 | 0,4902 | 0,3365 |

Aquí $r$ y $y(T)$ son tasas **continuas** (el dinero crece como $e^{rt}$, no como $(1+i)^t$): el 5 % efectivo anual del curso equivale a $\delta=\ln1{,}05=4{,}879\,\%$ y el 3 % efectivo, a 2,956 %.

*Diagrama: **El abanico de la tasa corta.** A la izquierda, 40 trayectorias de Vasicek con $a=0{,}15$, $b=4\,\%$, $\sigma=1\,\%$ y $r_0=3\,\%$, con la banda del 5 al 95 % (de 0,85 % a 6,70 % a los 10 años) y la media. A la derecha, la banda para tres velocidades de reversión: con $a=0{,}05$ la desviación límite es 3,16 % y la banda se abre; con $a=0{,}5$ es 1 % y la banda se estrecha pegada a $b$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-3))

Vasicek permite **tasas negativas**: a los 10 años, la probabilidad de $r<0$ es 1,69 %. Lo resuelve CIR (Cox-Ingersoll-Ross), que las prohíbe, y Hull-White, que además ajusta la curva observada.

*Diagrama: **La curva de hoy y las de dentro de 10 años.** A la izquierda, el rendimiento según el plazo: hoy sube de 3,07 % a 3,63 % (tope 3,78 %); dentro de 10 años, con la tasa corta en el percentil 5 (0,85 %) la curva va de 1,07 % a 2,31 %, y en el 95 (6,70 %), de 6,51 % a 5,34 %. A la derecha, el valor hoy de un dólar a $T$ años: 0,3365 a 30 años con Vasicek, entre una tasa efectiva anual del 3 % (0,412; 2,956 % continua) y del 5 % (0,231; 4,879 % continua).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-4))

> **Laboratorio interactivo: Generador de escenarios: mueve la reversión, el nivel y la volatilidad del modelo de tasas y mira el abanico de trayectorias y de curvas**
>
> Tres deslizadores (velocidad de reversión $a$ de 0,02 a 0,6; nivel de largo plazo $b$ de 1 a 8 %; volatilidad $\sigma$ de 0,2 a 3 %) y un botón de semilla. El laboratorio simula 40 trayectorias con el paso exacto y dibuja el abanico, con la banda del 5 al 95 %, y la curva de rendimientos de hoy junto con la de dentro de 10 años (mediana y banda). La lectura da el rendimiento a 1, 10 y 30 años, el tope, la desviación de la tasa a los 10 años y la probabilidad de tasa negativa. Arranca con el caso del curso: 3,0699 %, 3,4197 %, 3,6310 % y tope 3,7778 %. ¿Qué pasa con el ancho del abanico a 30 años si $a$ baja a 0,05? ¿Cuánto debe valer $\sigma$ para que la probabilidad de tasa negativa a los 10 años pase del 10 %? ¿Por qué la curva de hoy sube desde el 3 % hacia el tope?
>
> Vasicek: dr = a (b − r) dt + σ dW, con la tasa de hoy r_0 = 3 %. Cada trayectoria se simula con el paso exacto (no con Euler): r_t+h es normal con media b + (r_t − b) e^−ah y varianza σ² (1 − e^−2ah) / (2a). La curva sale de P(0, T) = exp(A(T) − B(T) r_0) y el tope, de b − σ² / (2a²). A los 10 años la curva depende de la tasa corta de ese día.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-lab-1

## Neutral al riesgo frente a mundo real: para qué sirve cada uno y la prueba de martingala (demostración)

Un mismo modelo tiene dos versiones. En el **mundo real** (medida $P$, *real-world measure*) los parámetros reflejan lo que se espera que pase: las acciones rinden $\mu=7\,\%$ y la tasa tiene su nivel histórico, aquí $b_P=5\,\%$. En el **mundo neutral al riesgo** (medida $Q$, *risk-neutral measure*) los parámetros reproducen los precios de mercado: **todo activo rinde, en promedio, la tasa sin riesgo $r_t$**, y la tasa tiene el nivel $b=4\,\%$ que implica la curva. Las liga el **precio de mercado del riesgo** $\lambda$ (el cambio de medida de Girsanov): $b_P=b+\lambda\sigma/a$, que con $\lambda=0{,}15$ da 5 %. Ninguna es «la verdadera».

|  | neutral al riesgo ($Q$) | mundo real ($P$) |
|---|---|---|
| Para qué sirve | **valorar**: cuánto cobrar o reservar por una garantía | **planear**: qué esperar y qué tan malo puede ser |
| Las acciones rinden | $r_t$ | $\mu=7\,\%$ |
| Descuento | con la tasa del escenario | con la tasa del escenario |
| Usos típicos | precio de garantías, reservas coherentes con el mercado | utilidades proyectadas, capital a un año, inversiones, ALM (*asset-liability management*) |

La razón: un precio no puede ofrecer ganancia sin riesgo, así que, bajo la medida $Q$ (la que existe cuando no hay arbitraje), el valor descontado de un activo cotizado no puede crecer en promedio; bajo $P$ sí crece, con la prima de riesgo. Lo que dependa del activo se valora con el promedio bajo $Q$. La prueba matemática es la **martingala**.

**Teorema 21.4** (prueba de martingala). Sea $D_t=\exp\bigl(-\int_0^tr_s\,ds\bigr)$ el factor de descuento y $S_t$ el índice de acciones con, bajo $Q$, $dS_t=r_tS_t\,dt+\sigma_SS_t\,dW^S_t$, donde $W^S$ es un movimiento browniano estándar (correlacionado con el de la tasa). Entonces

$$
D_tS_t=S_0\exp\Bigl(\sigma_SW^S_t-\tfrac12\sigma_S^2t\Bigr),\qquad E_Q\bigl[D_tS_t\mid\mathcal F_s\bigr]=D_sS_s\quad(s\le t).\tag{21.5}
$$

En particular $E_Q[D_tS_t]=S_0$.

**Demostración · [Teorema 21.4](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#mact21-martingala).** Por la fórmula de Itô, $d\ln S_t=(r_t-\tfrac12\sigma_S^2)\,dt+\sigma_S\,dW^S_t$, de modo que $\ln S_t=\ln S_0+\int_0^tr_s\,ds-\tfrac12\sigma_S^2t+\sigma_SW^S_t$. Como $\ln D_t=-\int_0^tr_s\,ds$, al sumar **la integral de la tasa se cancela** y queda $\ln(D_tS_t)=\ln S_0-\tfrac12\sigma_S^2t+\sigma_SW^S_t$, que es la primera igualdad. Para $s\le t$, $D_tS_t=D_sS_s\exp\bigl(\sigma_S(W^S_t-W^S_s)-\tfrac12\sigma_S^2(t-s)\bigr)$, y el incremento $W^S_t-W^S_s$ es independiente de $\mathcal F_s$ y normal $N(0,t-s)$. Con la función generadora de momentos de una normal, $E[e^{uZ}]=e^{u^2v/2}$ si $Z\sim N(0,v)$, tomando $u=\sigma_S$ y $v=t-s$ se tiene $E\bigl[\exp(\sigma_S(W^S_t-W^S_s))\bigr]=e^{\sigma_S^2(t-s)/2}$, que cancela exactamente el factor $e^{-\sigma_S^2(t-s)/2}$. Luego $E_Q[D_tS_t\mid\mathcal F_s]=D_sS_s$. $\blacksquare$

∎

**Observación 21.5** (la correlación no importa para la martingala). La tasa y su correlación $\rho=-0{,}2$ con las acciones **desaparecen** de la demostración; importan para el valor de la opción, no para la martingala. Esta es una prueba de **consistencia del generador**: si el promedio de $D_tS_t$ se aparta de $S_0$ más que el error de Monte Carlo, el programa está mal. En el esquema discreto vale exacta, porque cada paso multiplica por $\exp(\sigma_S\xi-\tfrac12\sigma_S^2h)$ con $\xi$ normal estándar, de esperanza 1. En el mundo real, $D_tS_t=S_0\exp\bigl(\int_0^t(\mu-r_s)ds+\sigma_SW^S_t-\tfrac12\sigma_S^2t\bigr)$ y su promedio **crece** a ritmo de la prima de riesgo $\mu-r$.

Con 10 000 escenarios y semilla 2026 los promedios de $D_tS_t$ son:

| año $t$ | $Q$ (neutral) | $P$ (mundo real) |
|---|---|---|
| 5 | 1,0069 ± 0,0043 | 1,2011 ± 0,0052 |
| 10 | 1,0020 ± 0,0061 | 1,3834 ± 0,0089 |
| 20 | 1,0021 ± 0,0096 | 1,8035 ± 0,0195 |
| 30 | 0,9980 ± 0,0126 | 2,3061 ± 0,0332 |

(± es el error estándar.) En $Q$ todos están a menos de 2 errores de 1; en $P$, el de 30 años está a 39. Con 100 000 escenarios, $E_Q[D_{30}]=0{,}33650\pm0{,}00033$, frente al bono exacto 0,33645.

*Diagrama: **La prueba de martingala.** Promedio de $D_tS_t$ sobre 10 000 escenarios, año por año, con banda de dos errores estándar. En el mundo neutral al riesgo (verde) se queda en 1; en el mundo real (azul) sube hasta 2,31 a los 30 años, porque la acción rinde 7 % y el dinero menos. A la derecha, la tabla de valores y el uso de cada mundo.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-5))

> **Laboratorio interactivo: Prueba de martingala: genera escenarios neutrales al riesgo y mira el promedio descontado de una acción quedarse en su precio de hoy; cambia a mundo real y mira romperse**
>
> Antes de cambiar de mundo, apuesta (hay un selector). Un deslizador fija el número de escenarios (200 a 20 000), un botón cambia de semilla y otro pasa al mundo real. El laboratorio dibuja el promedio de $D_tS_t$ año por año con su banda de dos errores estándar, y debajo, el descuento promedio frente al precio exacto del bono. La lectura da el valor a los 30 años y a cuántos errores estándar está de 1. Arranca con 10 000 escenarios neutrales: 0,9980 ± 0,0126. ¿Con cuántos escenarios el error estándar a 30 años baja de 0,01? ¿A cuántos errores de 1 queda el mundo real con 200 escenarios? ¿Por qué en el mundo real el descuento ya no coincide con el precio del bono?
>
> Se simulan N escenarios de la tasa de Vasicek y de la acción (μ = 7 %, σ = 18 %, correlación −0,2). D_t = exp(−∫ r) es el descuento del escenario y S_t el índice de la acción con S_0 = 1. Neutral al riesgo: la acción crece a la tasa corta y D_tS_t promedia 1. Mundo real: la acción crece a μ = 7 % y la tasa tiene el nivel de largo plazo de mundo real, b = 5 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-lab-2

## Calibración: a precios de mercado o a la historia

**Calibrar** (*calibrate*) es elegir los parámetros. Para **valorar** (medida $Q$), el modelo reproduce los precios de mercado: la curva de tasas y las volatilidades implícitas de opciones, lo que se llama valoración **coherente con el mercado** (*market-consistent*). Para **planear** (medida $P$), se estiman con la **historia**, con juicio sobre cuánto del pasado se repite.

Estimar Vasicek con la historia es una regresión: con pasos $h$, la solución exacta da $r_{k+1}=\alpha+\beta\,r_k+\varepsilon_k$, con $\beta=e^{-ah}$, $\alpha=b(1-\beta)$ y $\operatorname{Var}(\varepsilon)=\sigma^2(1-\beta^2)/(2a)$. De los mínimos cuadrados salen $\hat a=-\ln\hat\beta/h$ y $\hat b=\hat\alpha/(1-\hat\beta)$. Con 300 historias simuladas de 40 años de datos mensuales en el mundo real ($a=0{,}15$, $b_P=5\,\%$, $\sigma=1\,\%$):

| parámetro | verdadero | percentil 5 | mediana | percentil 95 |
|---|---|---|---|---|
| $a$ | 0,15 | 0,0999 | 0,2375 | 0,5786 |
| $b$ | 5 % | 3,21 % | 4,82 % | 6,65 % |
| $\sigma$ | 1 % | 0,95 % | 1,00 % | 1,05 % |

La volatilidad se estima bien; el nivel, con un margen de más de 3 puntos; y la reversión, mal y con **sesgo hacia arriba** (la media de las 300 estimaciones es 0,274): en una muestra finita la tasa parece volver más rápido de lo que vuelve. Calibrar al mercado también tiene su trampa: **la curva fija el nivel y la forma, no la reversión**. Se ajustó la curva de hoy en seis plazos con otros valores de $a$, buscando $b$ y $\sigma$:

| reversión $a$ | nivel $b$ | volatilidad $\sigma$ | error máximo de la curva | garantía de Emilia |
|---|---|---|---|---|
| 0,15 (curso) | 4,00 % | 1,000 % | exacta | 8 751,95 |
| 0,10 | 4,46 % | 1,176 % | 0,19 pb | 9 132,43 (+4,3 %) |
| 0,05 | 5,61 % | 1,062 % | 1,44 pb | 9 731,73 (+11,2 %) |

Las tres reproducen la curva con menos de 1,5 puntos básicos (pb) de error y la garantía cambia hasta 11 %. Fijar la reversión pide precios que dependan de ella, como opciones sobre tasas: los *caps* (un tope a la tasa variable, que paga cuando la tasa lo supera) y las *swaptions* (el derecho a cambiar tasa variable por fija).

*Diagrama: **Calibrar a la historia o al mercado.** Arriba, la velocidad de reversión $\hat a$ y el nivel $\hat b$ estimados con 300 historias simuladas de 40 años: $a$ se estima mal (mediana 0,24 con verdadero 0,15) y $b$ cae entre 3,2 y 6,7 %; el nivel del mercado, 4 %, queda a la izquierda del de mundo real, 5 %. Abajo, tres calibraciones de la misma curva y el valor de la garantía de Emilia que da cada una.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-6))

## El valor de una garantía como promedio sobre escenarios y su error de Monte Carlo

Con el generador listo, el valor de la garantía de Emilia es la esperanza, bajo $Q$, de su pago descontado. Cada escenario $j$ produce un pago

$$
X_j=P_0\sum_{t=1}^{30}w_t\,D^{(j)}_t\bigl[(1+g)^t-S^{(j)}_t\bigr]^{+},\qquad w_t={}_{t-1}p_{35}-{}_tp_{35}\ (t<30),\quad w_{30}={}_{29}p_{35},\tag{21.6}
$$

con $P_0=34\,519{,}80$, $g=3\,\%$ y los pesos $w_t$ de la SULT (la probabilidad de que el saldo se pague al final del año $t$). El valor es $G=E_Q[X]$ y su estimador, $\hat G=\frac1N\sum_jX_j$. Con semilla 2026 y $N=10\,000$:

$$
\hat G=8\,730{,}20,\qquad \widehat{\mathrm{EE}}=\frac{s}{\sqrt N}=99{,}48,\qquad \text{intervalo de 95 \%: } [8\,535{,}21;\ 8\,925{,}18].\tag{21.7}
$$

Esta garantía es una opción con $S_t$ lognormal bajo la medida del bono a $t$ años, y por eso existe el valor **exacto** (la fórmula de Black, con varianza $\sigma_S^2t+\sigma_r^2\!\int_0^tB^2+2\rho\sigma_S\sigma_r\!\int_0^tB$): **8 751,95 dólares**. La estimación está a 0,22 errores estándar: el azar. Casi todo viene del año 30, que aporta 8 394,27 (95,9 %): tiene el 95,5 % del peso de la SULT y la opción más valiosa.

**Teorema 21.6** (el error de Monte Carlo es $\sigma/\sqrt N$). Sean $X_1,\dots,X_N$ independientes, con la misma esperanza $G$ y varianza $\sigma^2<\infty$. Entonces $\hat G=\bar X$ es insesgado, $\operatorname{Var}(\hat G)=\sigma^2/N$ y, por el teorema central del límite, $\sqrt N(\hat G-G)/\sigma\to N(0,1)$; con $\sigma$ estimada por $s$, $\hat G\pm1{,}96\,s/\sqrt N$ cubre a $G$ con probabilidad cercana a 95 %.

**Demostración · [Teorema 21.6](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#mact21-ee).** $E[\hat G]=\frac1N\sum E[X_j]=G$. Por independencia, las covarianzas entre sumandos son cero y $\operatorname{Var}(\hat G)=\frac1{N^2}\sum\operatorname{Var}(X_j)=\frac{N\sigma^2}{N^2}=\frac{\sigma^2}N$. El teorema central del límite da la convergencia a la normal estándar de $\sqrt N(\hat G-G)/\sigma$, y como $s\to\sigma$ casi seguramente (ley de los grandes números), el reemplazo de $\sigma$ por $s$ no cambia el límite (lema de Slutsky). $\blacksquare$

∎

**El error baja como $1/\sqrt N$**: cada cifra decimal más cuesta cien veces más escenarios. Aquí $s=9\,948$ supera al valor mismo (8 752), porque la garantía paga mucho en pocos escenarios. Para que el intervalo de 95 % mida ±1 % del valor hacen falta unos **49 635 escenarios**; para un error estándar de 1 %, 12 921.

| escenarios $N$ | valor | error estándar | error relativo |
|---|---|---|---|
| 100 | 7 172,76 | 857,77 | 11,96 % |
| 1 000 | 8 572,94 | 312,74 | 3,65 % |
| 10 000 | 8 730,20 | 99,48 | 1,14 % |
| 100 000 | 8 718,66 | 31,41 | 0,36 % |

La varianza se reduce sin más escenarios con **variables antitéticas** (*antithetic variables*: cada escenario se pareja con su opuesto) y **de control** (*control variates*: se corrige con una cantidad cuyo promedio se conoce) ([Simulación](https://aaramirez.github.io/mate-simulacion/09-reduccion-de-varianza.html)); aquí el propio fondo sirve de control, porque su valor descontado esperado se conoce.

Valor exacto de la garantía de Emilia según la tasa mínima: 0 %, 1 220,95; 2 %, 4 832,59; **3 %, 8 751,95**; 4 %, 14 993,59; 5 %, 24 446,43, el 71 % de la prima. Según la volatilidad de las acciones: 10 %, 4 304,12; **18 %, 8 751,95**; 25 %, 12 566,50.

*Diagrama: **La estimación se estabiliza.** A la izquierda, el valor estimado de la garantía de Emilia según el número de escenarios (de 10 a 100 000, escala logarítmica), con su intervalo de 95 %, que se angosta alrededor del valor exacto, 8 751,95. A la derecha, el error estándar, en escala logarítmica, sigue la recta de pendiente −½: cien veces más escenarios, diez veces menos error.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-7))

> **Laboratorio interactivo: Garantía de rendimiento mínimo: sube el número de escenarios y mira el valor estabilizarse y su intervalo angostarse**
>
> Tres deslizadores: escenarios (10 a 20 000), tasa mínima (0 a 5 %) y volatilidad de las acciones (5 a 40 %). El laboratorio recalcula el pago de la garantía de Emilia en cada escenario, dibuja la estimación acumulada con su banda de 95 % y el valor exacto de la fórmula, y el histograma de lo que paga la garantía por escenario. La lectura da el valor, el error estándar, el intervalo y cuántos escenarios hacen falta para ±1 %. Arranca con el caso de Emilia: 8 730,20 ± 99,48 frente a 8 751,95 exacto. ¿Qué pasa con el valor exacto si la tasa mínima baja de 3 % a 2 %? ¿Con cuántos escenarios el intervalo de 95 % mide menos de ±5 % del valor? ¿Cuánto vale la garantía con $g=0$ (y por qué no es cero)?
>
> Garantía de Emilia: prima única 34 519,80 invertida en las acciones; el saldo, en la muerte o al final de los 30 años, nunca baja de 34 519,80 · (1 + g)^t. Cada escenario paga Σ_t w_t D_t (G_t − F_t)^+, con w_t la probabilidad (SULT) de que el saldo se pague en el año t. El valor exacto es la fórmula de Black con Vasicek, y sirve para ver si la estimación cae donde debe.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-lab-3

## *Model points*: agrupar pólizas por similitud y el error de compresión

Valorar la garantía de una póliza con 10 000 escenarios cuesta centésimas de segundo; una cartera de 10 000 pólizas cuesta $10\,000\times N$ proyecciones de 5 a 45 años cada una, y un cierre trimestral las repite con distintos supuestos. La solución de los motores de proyección es el ***model point*** (*punto modelo*): una póliza **representativa** de un grupo de parecidas, con la prima (o la suma, o el saldo) de todo el grupo. Se proyectan 100 model points en lugar de 10 000 pólizas, y el cálculo baja cien veces.

Para ver cuánto error cuesta, se simuló con la semilla 2026 una cartera de 10 000 pólizas de ahorro-renta como la de Emilia: entrada de 25 a 55 años, retiro a los 60, 62, 65, 67 o 70 (50 % a los 65), prima total de 240 622 300 dólares (mediana 20 284) y tasa mínima de 2 a 4 % (media 3 %). Con 500 escenarios mensuales, el valor completo de la garantía de la cartera es **58 635 311** dólares, el 24,4 % de la prima, con **error de Monte Carlo de 4,60 %** (±2 698 836). Se agrupó con **k-medias** (*k-means*, [Análisis multivariante](https://aaramirez.github.io/mate-multivariante/09-conglomerados.html)) ponderadas por prima sobre edad, plazo hasta el retiro y tasa garantizada estandarizados. Cada model point lleva la prima total del grupo y los demás rasgos como promedios ponderados por prima, así que **la prima total se conserva exactamente**.

| grupos $k$ | valor con model points | error de compresión |
|---|---|---|
| 10 | 58 880 743 | +0,4186 % |
| 30 | 58 663 023 | +0,0473 % |
| 100 | 58 589 640 | −0,0779 % |
| 300 | 58 640 082 | +0,0081 % |
| 1 000 | 58 619 047 | −0,0277 % |

Con 100 grupos el error de compresión es 0,078 %, **unas 59 veces menor que el de Monte Carlo**, con cien veces menos proyecciones. Se mide con los **mismos escenarios** en ambas carteras; si no, el ruido de Monte Carlo taparía lo medido. El error no baja de forma monótona con $k$ (k-medias converge a un óptimo local), pero es de **segundo orden**: sustituir un grupo por su promedio cambia el valor en algo como $\tfrac12f''\operatorname{Var}_{\text{grupo}}$. Y **los rasgos importan más que $k$**: agrupando solo por edad y plazo, el error con 100 grupos sube a −3,87 %, porque tasas de 2 % y de 4 % caen juntas y la garantía, convexa en $g$, vale más que lo que dice el promedio (ejercicio 5). Si se quitan rasgos (en el laboratorio, la tasa o el plazo), hay combinaciones sin pólizas: los grupos vacíos se descartan y quedan, por ejemplo, 99 *model points* efectivos y no 100.

*Diagrama: **La proyección con escenarios y *model points*.** La cartera de 10 000 pólizas se agrupa en 100 model points que conservan la prima total; el generador produce 500 escenarios neutrales al riesgo; el motor proyecta cada model point en cada escenario con la mortalidad de la SULT y descuenta con el factor del escenario. De los resultados salen el valor (promedio), el error de Monte Carlo (desviación sobre la raíz de $N$) y el capital (un percentil). Abajo, la comparación que decide cuántos grupos usar: 0,08 % frente a 4,6 %.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-8))

*Diagrama: **Diez model points sobre la cartera y el error según $k$.** A la izquierda, 700 pólizas de la cartera según edad y años hasta el retiro y los 10 model points de k-medias, con área proporcional a la prima. A la derecha, en escala logarítmica, el error de compresión: 0,42, 0,05, 0,08, 0,008 y 0,03 % con 10, 30, 100, 300 y 1 000 grupos, muy por debajo del error de Monte Carlo (4,60 %); en rojo, el error de 3,7 y 3,9 % si se agrupa sin la tasa garantizada.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-9))

> **Laboratorio interactivo: *Model points*: comprime diez mil pólizas en 10, 100 o 1000 grupos y mira el error en la reserva y el tiempo de cálculo**
>
> Antes de comprimir, apuesta (selector). Un deslizador elige $k$ (10, 30, 100, 300 o 1 000) y tres casillas dicen por qué rasgos se agrupa: edad, plazo y tasa garantizada. El laboratorio calcula la cartera completa (10 000 pólizas, 500 escenarios) y la comprimida con k-medias, y dibuja el mapa de la cartera con los model points y el error de compresión frente a la línea del error de Monte Carlo. La lectura da ambos valores, el error y los tiempos medidos en el navegador, y avisa cuando quedan menos grupos que los pedidos. Arranca con 100 grupos: 58 589 640 con error de −0,0779 % frente a 4,60 % de Monte Carlo. ¿Con cuántos grupos el error baja de 0,05 %? ¿Qué pasa con el error si se quita la tasa garantizada de los rasgos? ¿Y si se agrupa solo por edad?
>
> Cartera simulada de 10 000 pólizas de ahorro-renta con garantía (semilla 2026): edad de 25 a 55 años, retiro a los 60, 62, 65, 67 o 70, prima mediana de unos 20 000 y tasa garantizada de 2 a 4 %. Cada *model point* es el promedio, ponderado por prima, de su grupo (k-medias sobre los rasgos estandarizados) y conserva la prima total. El valor de cada póliza es el de la garantía de Emilia, proyectado sobre los mismos 500 escenarios mensuales: el error de compresión se mide sin ruido de Monte Carlo.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-lab-4

### Práctica (en la terminal): Genera mil escenarios de Vasicek, valora una renta con tasa mínima garantizada y comprime una cartera en model points con k-medias

Vas a generar 1 000 escenarios, comprobar la martingala en los dos mundos, valorar la garantía de Emilia con su intervalo de 95 % y comprimir una cartera de 10 000 pólizas en 10, 100 y 1 000 *model points* con `KMeans`. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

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

1. Guarda este programa como `escenarios.py`. Usa el esquema mensual habitual (tasa exacta en cada paso; descuento y acciones con la tasa del inicio del mes), así que da lo mismo que el generador del capítulo dentro del error de Monte Carlo, aunque no las mismas cifras.

```
# Cap. 21: escenarios de Vasicek, garantía de una renta con tasa mínima y model points (NumPy, SciPy y scikit-learn)
# Uso: python escenarios.py   (escribe escenarios.png)
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from sklearn.cluster import KMeans
import act

rng = np.random.default_rng(2026)
a, b, s_r, r0 = 0.15, 0.04, 0.01, 0.03            # Vasicek (medida neutral al riesgo)
mu_s, s_s, rho = 0.07, 0.18, -0.2                  # acciones
g, prima = 0.03, 34519.80                          # tasa mínima garantizada y prima única de Emilia
N, h = 1000, 1 / 12
pasos = 540                                         # 45 años, mensual (el plazo más largo de la cartera)

def escenarios(N, medida="Q", b=b):
    """Tasa corta con el paso exacto de Vasicek; descuento y acciones con la tasa del inicio de cada mes."""
    e1 = np.exp(-a * h)
    sd = s_r * np.sqrt((1 - np.exp(-2 * a * h)) / (2 * a))
    r = np.empty((N, pasos + 1)); r[:, 0] = r0
    lnD = np.zeros((N, pasos + 1)); lnS = np.zeros((N, pasos + 1))
    for k in range(pasos):
        z1, z2 = rng.standard_normal(N), rng.standard_normal(N)
        deriva = r[:, k] if medida == "Q" else mu_s
        lnD[:, k + 1] = lnD[:, k] - r[:, k] * h
        lnS[:, k + 1] = lnS[:, k] + (deriva - 0.5 * s_s ** 2) * h + s_s * np.sqrt(h) * (rho * z1 + np.sqrt(1 - rho ** 2) * z2)
        r[:, k + 1] = b + (r[:, k] - b) * e1 + sd * z1
    return r, np.exp(lnD), np.exp(lnS)

def bono(T):
    """P(0, T) de Vasicek, en forma cerrada."""
    B = (1 - np.exp(-a * T)) / a
    return np.exp((b - s_r ** 2 / (2 * a ** 2)) * (B - T) - s_r ** 2 * B ** 2 / (4 * a) - B * r0)

# 1. la prueba de martingala: neutral al riesgo y mundo real (b = 5 %)
r, D, S = escenarios(N, "Q")
rP, DP, SP = escenarios(N, "P", b=0.05)
print("Tasa corta a 10 años: media %.4f, desviación %.4f" % (r[:, 120].mean(), r[:, 120].std()))
for t in (10, 30):
    m, mp = D[:, 12 * t] * S[:, 12 * t], DP[:, 12 * t] * SP[:, 12 * t]
    print("t = %2d  Q: E[D S] = %.4f ± %.4f   P: E[D S] = %.4f ± %.4f   E[D] = %.4f (exacto %.4f)" % (
        t, m.mean(), m.std(ddof=1) / np.sqrt(N), mp.mean(), mp.std(ddof=1) / np.sqrt(N), D[:, 12 * t].mean(), bono(t)))

# 2. la garantía de Emilia: el saldo, en la muerte o a los 30 años, nunca baja de prima · 1,03^t
x0, n = 35, 30
k = np.arange(1, n + 1)
w = act.tpx(k - 1, x0) - act.tpx(k, x0)
w[-1] = act.tpx(n - 1, x0)                          # el último año paga a todos los que llegan vivos a su inicio
G = prima * (1 + g) ** k
pago = prima * ((np.maximum((1 + g) ** k - S[:, 12 * k], 0) * D[:, 12 * k]) @ w)
print("\nGarantía de Emilia con %d escenarios: %.2f ± %.2f (intervalo de 95 %%: %.2f a %.2f)" % (
    N, pago.mean(), pago.std(ddof=1) / np.sqrt(N), pago.mean() - 1.96 * pago.std(ddof=1) / np.sqrt(N), pago.mean() + 1.96 * pago.std(ddof=1) / np.sqrt(N)))

def put_exacto(t):
    """Valor exacto de E[D_t ((1+g)^t - S_t)^+] por unidad de prima: Black con la medida del bono a t años."""
    B = (1 - np.exp(-a * t)) / a
    v = s_s ** 2 * t + s_r ** 2 * (t - 2 * B + (1 - np.exp(-2 * a * t)) / (2 * a)) / a ** 2 + 2 * rho * s_s * s_r * (t - B) / a
    P = bono(t); K = (1 + g) ** t; sv = np.sqrt(v)
    d1 = (np.log(1 / (P * K)) + v / 2) / sv
    return P * (K * norm.cdf(-(d1 - sv)) - norm.cdf(-d1) / P)

exacto = prima * float(put_exacto(k) @ w)
print("Valor exacto (Black con Vasicek): %.2f" % exacto)

# 3. una cartera de 10 000 pólizas de ahorro-renta con garantía, y su compresión en model points
n_pol = 10000
edad = rng.integers(25, 55, n_pol)
retiro = rng.choice([60, 62, 65, 67, 70], n_pol, p=[0.10, 0.15, 0.50, 0.15, 0.10])
plazo = retiro - edad
prim = np.round(np.exp(np.log(20000) + 0.6 * rng.standard_normal(n_pol)))
tasa = rng.integers(20, 41, n_pol) / 1000
print("\nCartera: prima total %.0f, plazo medio %.1f años, tasa garantizada media %.4f" % (prim.sum(), plazo.mean(), tasa.mean()))

def valuar(edad, plazo, prim, tasa):
    """Valor de la garantía en cada escenario (total de la cartera) y por póliza."""
    tot, por = np.zeros(N), np.zeros(len(prim))
    for i in range(len(prim)):
        kk = np.arange(1, plazo[i] + 1)
        ww = act.tpx(kk - 1, edad[i]) - act.tpx(kk, edad[i])
        ww[-1] = act.tpx(plazo[i] - 1, edad[i])
        v = prim[i] * ((np.maximum((1 + tasa[i]) ** kk - S[:, 12 * kk], 0) * D[:, 12 * kk]) @ ww)
        tot += v
        por[i] = v.mean()
    return tot, por

completa, _ = valuar(edad, plazo, prim, tasa)
ee = completa.std(ddof=1) / np.sqrt(N)
print("Valor completo de la garantía: %.0f ± %.0f (error de Monte Carlo %.2f %%)" % (completa.mean(), ee, 100 * ee / completa.mean()))
rasgos = np.column_stack([edad, plazo, tasa])
rasgos = (rasgos - rasgos.mean(0)) / rasgos.std(0)
print("\n   k    error de compresión")
errores = {}
for kg in (10, 100, 1000):
    km = KMeans(n_clusters=kg, n_init=1, random_state=2026).fit(rasgos, sample_weight=prim)
    e, p_, t_, g_, pr_ = [], [], [], [], []
    for c in range(kg):
        m = km.labels_ == c
        if not m.any():
            continue
        wt = prim[m]
        e.append(int(round(np.average(edad[m], weights=wt)))); p_.append(int(round(np.average(plazo[m], weights=wt))))
        g_.append(np.average(tasa[m], weights=wt)); pr_.append(wt.sum())
    comp, _ = valuar(np.array(e), np.array(p_), np.array(pr_), np.array(g_))
    errores[kg] = 100 * (comp.mean() / completa.mean() - 1)
    print("%5d    %+.3f %%   (prima conservada: %.0f)" % (kg, errores[kg], sum(pr_)))
print("Error de Monte Carlo con %d escenarios: %.2f %%" % (N, 100 * ee / completa.mean()))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(np.arange(0, 31), D[:, :361:12].mean(0), label="promedio simulado de D")
ax[0].plot(np.arange(0, 31), bono(np.arange(0, 31)), "--", label="P(0, t) exacto")
ax[0].set(title="Descuento: simulado frente a exacto", xlabel="años"); ax[0].legend()
ax[1].bar([str(q) for q in errores], [abs(v) for v in errores.values()])
ax[1].axhline(100 * ee / completa.mean(), color="tab:red", ls="--", label="error de Monte Carlo")
ax[1].set(title="Error de compresión (%)", xlabel="model points", yscale="log"); ax[1].legend()
plt.tight_layout()
plt.savefig("escenarios.png", dpi=130)
plt.show()
```

2. Córrelo (tarda cerca de un minuto):

```
python escenarios.py
```

**Qué observar:** la tasa a 10 años tiene media 0,0382 y desviación 0,0179; el promedio de $D\cdot S$ queda cerca de 1 en el mundo neutral (0,9888 ± 0,0188 a los 10 años) y sube en el real (1,4499); el descuento a 30 años, 0,3358, coincide con el bono exacto, 0,3365. La garantía de Emilia sale 8 631,48 ± 308,51, con el exacto, 8 751,95, dentro del intervalo de 95 %. La cartera tiene 238 302 896 de prima y valor completo 58 559 083, con error de Monte Carlo de 3,05 %; el error de compresión es −0,249 %, −0,075 % y −0,041 % con 10, 100 y 1 000 grupos.

## Simulaciones anidadas y por qué se aproximan

El capital de una aseguradora (el percentil 99,5 % de la pérdida en un año, como en Solvencia II, *Solvency II*, el régimen europeo de solvencia) pide el valor de la garantía **dentro de un año**, que depende de lo que pase en ese año. Eso exige dos niveles: trayectorias **externas** de mundo real hasta el año 1 y, desde el final de cada una, trayectorias **internas** neutrales al riesgo hasta el fin de la póliza que valoran la garantía en ese punto. Es una **simulación anidada** (*nested simulation*), y su costo es un producto: 5 000 externas por 20 internas son 100 000 trayectorias; con 1 000 internas, 5 millones.

Lo peor es el ruido: cada valor interno es el promedio de pocos escenarios y su error **ensancha la cola** de los externos. Para Emilia al año 1 (36 años, quedan 29), con 5 000 externas y 20 internas el error cuadrático medio por escenario externo es 2 203 dólares (26 % del valor medio) y el capital de un año (percentil 99,5 menos la media) sale **7 961**, contra **4 829** del valor exacto (la fórmula de Black sirve también aquí): 65 % de más. Por eso se **aproxima**. En la **regresión de mínimos cuadrados de Monte Carlo** (*least-squares Monte Carlo*, LSMC) se simula una sola interna por externa y se **ajusta una función** del estado a un año ($\ln S_1$ y $r_1$) a esos valores ruidosos con un polinomio, que promedia el ruido a lo largo de toda la nube. Con 100 000 externas y una interna cada una, un polinomio de grado 3 da error cuadrático medio de **115 dólares** y capital de **5 218** (8 % sobre el exacto), con las mismas 100 000 trayectorias.

*Diagrama: **Simulaciones anidadas.** A la izquierda, el esquema: trayectorias externas de mundo real hasta el año 1 y, de cada una, trayectorias internas neutrales al riesgo hasta el fin de la póliza (5 000 × 20 = 100 000). A la derecha, el valor de la garantía de Emilia al año 1 según el índice de acciones: la estimación anidada con 20 internas (puntos dispersos) se abre mucho; la regresión de mínimos cuadrados (puntos sobre la nube exacta) la sigue de cerca. Capital de un año: 4 829 exacto, 7 961 anidado y 5 218 por mínimos cuadrados.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#21-diagrama-10))

Validar una aproximación pide **un caso con respuesta exacta** (aquí, Black).

> **En la práctica.** **Dónde vive esto.** Los GEE comerciales se contratan como componente de las plataformas de proyección: el de Moody's Analytics y el GEMS (*Economic Scenario Generator*) de Conning son ejemplos públicos, con modelos desde Vasicek, Hull-White y CIR hasta el de Wilkie, de inflación y acciones. Los motores de proyección actuarial comerciales (Prophet y otros, ejemplos del mercado) toman la cartera como lista de *model points* y los escenarios como tabla de tasas y rendimientos por escenario y mes, y reparten el cálculo en una red de servidores. En código abierto bastan NumPy, SciPy y scikit-learn, y QuantLib trae Vasicek y Hull-White. Más en [Core de seguros](https://aaramirez.github.io/core-de-seguros/temario.html) y [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html).

## Ejercicios

**Ejercicio 21.1** ★☆☆. Con $r_0=3\,\%$, $a=0{,}15$, $b=4\,\%$, $\sigma=1\,\%$ y $h=1$, calcula la media y la desviación de la tasa a un año.

**Pista.** Usa [(21.3)](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#eq:mact21-paso); $e^{-0{,}15}=0{,}860708$ y $e^{-0{,}3}=0{,}740818$.

**Solución.** Media: $0{,}04+(0{,}03-0{,}04)\cdot0{,}860708=0{,}031393$. Varianza: $0{,}01^2(1-0{,}740818)/0{,}3=8{,}6394\cdot10^{-5}$, desviación 0,009295: normal con media 3,139 % y desviación 0,930 %.

**Ejercicio 21.2** ★★☆. Demuestra que la prueba de martingala vale para toda correlación $\rho\in[-1,1]$ entre acciones y tasa, y que $\xi_S=\rho z_r+\sqrt{1-\rho^2}\,z_\perp$ tiene varianza 1 y correlación $\rho$ con $z_r$.

**Pista.** En la demostración solo se usó que $W^S$ es un browniano estándar. Para $\xi_S$, usa la independencia de $z_r$ y $z_\perp$.

**Solución.** En [Teorema 21.4](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#mact21-martingala) la tasa solo aparece en $\int r_s\,ds$, que se cancela entre $\ln S_t$ y $\ln D_t$; queda $\sigma_SW^S_t-\tfrac12\sigma_S^2t$, que depende solo de que $W^S$ sea browniano estándar. Y $W^S=\rho W^r+\sqrt{1-\rho^2}\,W^{\perp}$ lo es para todo $\rho$: combinación de brownianos independientes con varianza $(\rho^2+1-\rho^2)t=t$. Además $\operatorname{Var}(\xi_S)=\rho^2+(1-\rho^2)=1$ y $\operatorname{Cov}(\xi_S,z_r)=\rho$.

**Ejercicio 21.3** ★★★. (a) Demuestra que el valor de la garantía de una póliza es proporcional a su prima $P_0$. (b) Demuestra que, a edad y plazo fijos, es **convexa** en $g$, y concluye que agrupar pólizas con $g=2\,\%$ y $g=4\,\%$ en una de $g=3\,\%$ **subvalora**. (c) Con los valores exactos de Emilia (4 832,59 con $g=2\,\%$; 14 993,59 con $4\,\%$; 8 751,95 con $3\,\%$), calcula el error.

**Pista.** (a) Saca $P_0$ como factor en [(21.6)](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#eq:mact21-pago). (b) $g\mapsto(1+g)^t$ y $u\mapsto(u-S)^+$ son convexas y crecientes; usa Jensen.

**Solución.** (a) Cada término de [(21.6)](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html#eq:mact21-pago) es $P_0\,w_t\,D_t\bigl[(1+g)^t-S_t\bigr]^+$ y $w_t$, $D_t$, $S_t$ no dependen de $P_0$ ($S_0=1$): el valor es $P_0\,v(x,n,g)$. (b) La composición de $u\mapsto(u-S)^+$ (convexa y creciente) con $g\mapsto(1+g)^t$ (convexa) es convexa; el valor es una suma con pesos positivos de promedios de funciones convexas, y por Jensen $v\bigl(\tfrac{g_1+g_2}2\bigr)\le\tfrac12\bigl(v(g_1)+v(g_2)\bigr)$. (c) El promedio es $(4\,832{,}59+14\,993{,}59)/2=9\,913{,}09$ y la póliza con $g=3\,\%$ vale 8 751,95: subvalora 11,7 %.

**Ejercicio 21.4** ★★☆. En el mundo neutral el promedio de $D_{30}S_{30}$ fue 0,9980 (error estándar 0,0126) y en el real, 2,3061 (0,0332). ¿A cuántos errores de 1 está cada uno?

**Pista.** $z=(\text{promedio}-1)/\text{EE}$.

**Solución.** Neutral: $z=-0{,}16$, azar. Real: $z=39{,}3$: no es ruido, porque $D_tS_t$ no es martingala bajo $P$.

**Ejercicio 21.5** ★★☆. La desviación por escenario del pago de la garantía es $s=9\,948{,}06$. ¿Cuántos escenarios dan un error estándar de 50 dólares?

**Pista.** $N=(s/\text{EE})^2$.

**Solución.** $N=(9\,948{,}06/50)^2=39\,586$.

**Ejercicio 21.6** ★★★. Demuestra que $s^2=\frac1{N-1}\sum_j(X_j-\bar X)^2$ es insesgado para $\sigma^2$ si los $X_j$ son independientes con varianza $\sigma^2$.

**Pista.** $\sum_j(X_j-\bar X)^2=\sum_j(X_j-G)^2-N(\bar X-G)^2$.

**Solución.** Con $G=E[X_j]$: $E\sum_j(X_j-G)^2=N\sigma^2$ y $E[N(\bar X-G)^2]=N\cdot\sigma^2/N=\sigma^2$. Luego $E\sum_j(X_j-\bar X)^2=(N-1)\sigma^2$ y $E[s^2]=\sigma^2$.

## Con la IA

### Prompt para la IA: Revisa mi generador de escenarios

```
Te paso el código de un generador con una tasa de Vasicek y un índice de acciones (pégalo aquí). Revísalo como validador de modelos: dime si la tasa usa el paso exacto o Euler; si el descuento y la deriva de las acciones usan la misma tasa, de modo que $E[D_tS_t]=S_0$ se cumpla en la medida neutral al riesgo; si la semilla repite el resultado; y qué pruebas faltan.
```

### Prompt para la IA: Explícame mi garantía y cuánto cuesta calcularla

```
Tengo una póliza de ahorro con garantía de [tasa] anual durante [años] años, invertida en [fondo]. Explícame con una analogía por qué su valor no es el del escenario central, qué simular y con qué medida, y cuántos escenarios necesito para ±1 %. No inventes cifras: dime qué datos pedir a inversiones y a reservas.
```

## La idea clave

Una sola tasa mide el valor intrínseco de una garantía; su valor temporal está en la dispersión de los futuros y se calcula como el **promedio descontado** del pago sobre miles de escenarios. Con la medida neutral al riesgo, donde el valor descontado de todo activo es una **martingala**, se **valora**; con el mundo real se **planea**. El error de Monte Carlo baja como $1/\sqrt N$, la curva de mercado no fija la reversión, y los *model points* hacen que cartera y escenarios quepan en un cierre: con 100 grupos, un error de 0,08 %, unas 60 veces menor que el ruido de 500 escenarios. La garantía de Emilia vale 8 751,95 dólares: 8 730,20 ± 99,48 con 10 000 escenarios.

*Un escenario neutral al riesgo sirve para valorar y uno de mundo real para planear; los* model points *hacen que cualquiera de los dos quepa en el tiempo de un cierre.*

**Observación 21.7** (Cierre del curso: Emilia, de los 35 a los 65 años). El 1 de marzo de 2028 Emilia Tobar, de 35 años, entró a Seguros Ejemplo con una tabla de mortalidad por delante: la SULT le daba 51,17 años de vida esperada y 0,950008 de probabilidad de llegar a los 65. Con esa tabla y el 5 % el curso le puso precio a cada pieza de su vida financiera: la **temporal** de 100 000 dólares por 72,15 al año, su **reserva** de 309,51 a los diez años, la **vida conjunta** con Esteban Lugo, la **renta de jubilación** de 1 000 al mes, que con la SULT sin mejora cuesta 157 043,47 el día en que empieza, la experiencia de la cartera frente a la SULT (A/E 1,0303), las salidas por caducidad e invalidez y la forma en que la norma contable de las Normas Internacionales de Información Financiera (NIIF, *IFRS* en inglés) reconoce la ganancia de su contrato. Este capítulo agregó que el **futuro económico** es una incertidumbre tan seria como la muerte: la misma prima de 34 519,80 dólares, invertida con un piso del 3 %, carga una garantía de **8 751,95 dólares** que solo se ve al mirar miles de futuros. Varios capítulos cambiaron un número por una distribución: el país de Emilia crece y envejece ([caps. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html) y [3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html)); con la mejora de la mortalidad del [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html), su $\ddot a_{65}$ en 2058 es 14,347186 y el capital de su renta, 166 613,37; y el beneficio del plan de pensiones del [cap. 19](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html) se convierte en una pensión de 38 176,36 al año. Lo que vale una promesa es el promedio de todos los días posibles, y la matemática actuarial permite escribirlo, calcularlo y auditarlo. En marzo de 2058, cuando Emilia cobre por primera vez, será porque alguien hizo bien esas cuentas.

## Pruébate

### Pruébate

- **¿Por qué el valor de una garantía no es su valor en el escenario central?**
  Respuesta: Su pago es convexo en el fondo y, por Jensen, el promedio supera al pago en el promedio; la diferencia es el valor temporal.
- **¿Qué enuncia la prueba de martingala?**
  Respuesta: Que bajo la medida neutral al riesgo $E[D_tS_t\mid\mathcal F_s]=D_sS_s$; comprueba la consistencia del generador.
- **¿Para qué sirve cada mundo?**
  Respuesta: El neutral al riesgo, para valorar; el real, para planear.
- **¿Por qué no basta calibrar a la curva?**
  Respuesta: Fija nivel y forma, no la reversión: la garantía cambia hasta 11 % con curvas igual de bien ajustadas.
- **¿Cómo baja el error de Monte Carlo?**
  Respuesta: Como $\sigma/\sqrt N$: diez veces menos error cuesta cien veces más escenarios.
- **¿Por qué cuesta tanto la simulación anidada?**
  Respuesta: Cuesta externas por internas y el ruido de pocas internas exagera la cola; se aproxima con mínimos cuadrados de Monte Carlo.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se estima con datos el precio de mercado del riesgo $\lambda$ de un modelo de tasas?
   Pista: busca «market price of risk estimation Vasicek term premium».
2. ¿Qué dice la condición de Feller del modelo CIR y qué pasa con la tasa si no se cumple?
   Pista: busca «CIR model Feller condition 2ab sigma squared boundary zero».
3. ¿Qué son las secuencias de Sobol y por qué convergen más rápido que $1/\sqrt N$?
   Pista: busca «quasi-Monte Carlo Sobol sequences convergence rate».
4. ¿Qué es una cartera replicante en seguros y cómo se construye?
   Pista: busca «replicating portfolio life insurance liabilities».
5. ¿Cómo extrapola Solvencia II la curva de tasas más allá del último plazo líquido?
   Pista: busca «Smith-Wilson extrapolation ultimate forward rate».
6. ¿Qué sesgo tiene el esquema de Euler al simular Vasicek con pasos largos, frente al paso exacto?
   Pista: busca «Euler-Maruyama Ornstein-Uhlenbeck discretization bias weak error».

## Para saber más

### Para saber más

- [Vasicek model](https://en.wikipedia.org/wiki/Vasicek_model) · el modelo de tasa corta del capítulo, con la fórmula del bono, en inglés
- [Risk-neutral measure](https://en.wikipedia.org/wiki/Risk-neutral_measure) · la medida neutral al riesgo y la valoración sin arbitraje, en inglés
- [Girsanov theorem](https://en.wikipedia.org/wiki/Girsanov_theorem) · el cambio de medida entre los dos mundos, en inglés
- [Método de Montecarlo](https://es.wikipedia.org/wiki/M%C3%A9todo_de_Montecarlo) · la idea general y el error 1/\sqrt N, en español
- [KMeans en scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html) · la implementación de la práctica, con sample_weight, en inglés
- [IFRS 17 Insurance Contracts](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) · la norma de contratos de seguro y sus contratos con participación directa, en inglés
