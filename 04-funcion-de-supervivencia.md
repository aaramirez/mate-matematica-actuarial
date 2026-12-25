---
titulo: "Fundamentos de la teoría de la mortalidad: la función de supervivencia"
curso: "Matemática actuarial"
posicion: "Capítulo 04 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Fundamentos de la teoría de la mortalidad: la función de supervivencia

*Nadie sabe cuándo va a morir Emilia, pero sí se puede decir con qué probabilidad vivirá 20, 30 o 50 años más. Con la tabla de los seguros del curso (la SULT, de la Society of Actuaries), la probabilidad de que a los 35 años llegue viva a los 65 es **0,950008**, su esperanza de vida es **51,1708 años** y la edad a la que más probablemente muera, la moda, es 91,3. Este capítulo convierte la edad de muerte en una variable aleatoria, la describe con la **función de supervivencia**, la de distribución y la densidad, introduce la notación ₜpₓ y ₜqₓ, demuestra que toda la distribución sale de una sola función, la **fuerza de mortalidad** μₓ, con ₜpₓ = exp(−∫₀ᵗ μₓ₊ₛ ds), y calcula las esperanzas de vida completa y abreviada, con la paradoja de que quien llega a los 80 todavía espera vivir poco más de once años (11,10 con la SULT; 9,96 en las mujeres del país).*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los [capítulos 1 a 3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html) trataron la población como un conjunto: cuántos son, de qué edades, cuántos nacen y mueren. Desde aquí el curso mira a **una persona** y la pregunta cambia: ¿cuándo morirá? No se puede responder, pero la matemática actuarial sí puede decir con qué probabilidad le quedan 10, 30 o 50 años. Esa distribución de probabilidad es el ingrediente que, junto al valor del dinero en el tiempo del curso de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/04-fuerza-de-interes.html), da el precio de un seguro de vida o de una renta vitalicia. Se usan variables aleatorias, esperanza y densidad ([Probabilidad](https://aaramirez.github.io/mate-probabilidad/05-variables-aleatorias.html)) y derivadas e integrales; las ecuaciones diferenciales que aparecen se resuelven aquí a mano.

**Observación 4.1** (El caso de Emilia). **Emilia Tobar** (ficticia) es diseñadora y la clienta de Banco Ejemplo de «Matemática financiera». El **1 de marzo de 2028** cumple **35 años**, deja el trabajo independiente y entra al equipo de diseño de canales digitales de **Seguros Ejemplo**, la aseguradora ficticia del curso. Su pareja es Esteban Lugo (38) y su hija, Lara. En las partes 1 y 2 Emilia aparece poco: es la persona cuya vida futura se estudia con la **tabla de los seguros del curso**, la **SULT** (*Standard Ultimate Life Table*, tabla de mortalidad estándar «última» de la Society of Actuaries), con tasa técnica (*valuation interest rate*, la tasa de interés con que se valoran las obligaciones) del 5 % para los capítulos de seguros. Es una tabla de **asegurados**: la población del país del curso muere antes, y donde se comparen se dirá.

## La edad de muerte como variable aleatoria y la vida futura Tₓ

> **Imagínalo así.** Una bombilla nueva puede durar mil horas o diez mil. Pero si la bombilla ya lleva 3 000 horas encendida, cuánto le queda por delante no es lo mismo que cuánto duraba al estrenarla: ya se sabe que **sobrevivió** hasta ahí. La vida de una persona es igual. La pregunta de un seguro nunca es «¿cuánto vive un recién nacido?», sino «sabiendo que Emilia está viva hoy, a los 35, ¿cuánto le queda?». Hay que condicionar a lo que ya se sabe.

Sea $X$ la **edad de muerte** (*age at death*) de un recién nacido, medida en años: una variable aleatoria continua, positiva, que además tiene una edad máxima $\omega$ (la SULT se cierra en 121; las tablas humanas, cerca de 110 a 120) o puede crecer sin cota. Su función de distribución es $F_0(x)=P(X\le x)$ y la **función de supervivencia** (*survival function*) es lo complementario, la probabilidad de seguir vivo después de $x$:

$$
S_0(x)=P(X>x)=1-F_0(x).\tag{4.1}
$$

La SULT empieza a los 20 años, así que para ella el origen es esa edad: en este capítulo, el «nacimiento» de la tabla de los seguros es el cumpleaños 20 y $S_0(x)$ es la probabilidad de llegar a los $x$ años desde los 20. Para los juegos con un recién nacido de verdad se usa la tabla del país en 2020.

Lo que un seguro necesita no es $X$, sino lo que queda por vivir de una persona que ya tiene $x$ años:

**Definición 4.2** (vida futura). La **vida futura** (*future lifetime*) de una persona de edad $x$ es $T_x=X-x$, condicionada a que $X>x$: los años que le quedan a quien ya llegó viva a $x$. También se escribe $T(x)$.

$T_x$ es una variable aleatoria continua, no negativa; $x$ es un dato (fecha de hoy), no un parámetro aleatorio. Emilia, a los 35, tiene la vida futura $T_{35}$: si muriera a los 88,07 años, $T_{35}$ valdría 53,07.

*Diagrama: **La vida futura sobre la línea de tiempo.** Los 35 años que Emilia ya vivió no son aleatorios; $T_{35}$ es lo que viene. Tres muertes posibles con la SULT: a los 71,5 años (el percentil 10 de $T_{35}$: solo una de cada diez muertes ocurre antes), a los 88,1 (la mediana) y a los 98,4 (el percentil 90).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-1))

Hay una trampa de lenguaje. La letra $T$ de $T_x$ no tiene nada que ver con la columna $T_x$ de una tabla de mortalidad (los años-persona que faltan por vivir), que se presenta en el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html). El cap. 5 lo advierte una vez; desde ahí el contexto lo aclara: aquí $T_x$ es siempre la vida futura.

Conviene fijar el uso de «años cumplidos». Una persona «de edad $x$» ha cumplido $x$ años; $x$ puede no ser entero. El cumpleaños de Emilia es un instante, y su edad exacta es 35 a las 00:00 del 1 de marzo de 2028. Las probabilidades que siguen son de la persona de edad exacta $x$.

## Función de supervivencia, de distribución y de densidad

De $X$ pasamos a $T_x$ con un cálculo de probabilidad condicional.

**Proposición 4.3** (supervivencia de la vida futura). Para $x$ con $S_0(x)>0$ y $t\ge0$,

$$
S_x(t)=P(T_x>t)=\frac{S_0(x+t)}{S_0(x)}.\tag{4.2}
$$

**Demostración · [Proposición 4.3](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#mact04-cond).** Por definición, $T_x>t$ significa $X>x+t$ dado que $X>x$. Como $\{X>x+t\}\subset\{X>x\}$ (si se supera $x+t$, se superó $x$), $P(T_x>t)=P(X>x+t\mid X>x)=P(X>x+t)/P(X>x)=S_0(x+t)/S_0(x)$. $\blacksquare$

∎

Dividir entre $S_0(x)$ vuelve a 1 el punto de partida: quien ya llegó a $x$ está vivo con probabilidad 1. La figura siguiente lo muestra con la SULT: de los que cumplieron 20, llegan a los 35 el 99,56 % y a los 65 el 94,58 %. De los que llegaron a los 35, los que llegan a los 65 son $0{,}9458/0{,}9956=0{,}9500$, el número de Emilia.

*Diagrama: **Reescalar la supervivencia.** La curva verde es $S_0$ (supervivencia desde los 20, el origen de la SULT) y la azul, $S_{35}(t)=S_0(35+t)/S_0(35)$ dibujada contra la edad alcanzada. La segunda es la primera, a partir de los 35, dividida entre $S_0(35)=0{,}9956$, así que empieza en 1. A los 65, la azul vale $0{,}950008$ y la verde, $0{,}9458$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-2))

Con $S_x$ se obtienen las otras dos funciones de $T_x$, las de siempre en probabilidad:

- la **función de distribución**, $F_x(t)=P(T_x\le t)=1-S_x(t)$, la probabilidad de morir dentro de $t$ años;
- la **densidad**, $f_x(t)=F_x'(t)=-S_x'(t)$, tal que $P(a<T_x\le b)=\int_a^bf_x(t)\,dt$.

Como $S_x(0)=1$ y $S_x(t)\to0$, $S_x$ es **decreciente** (por ser probabilidad de un evento cada vez menor); $F_x$ es creciente de 0 a 1 y $f_x\ge0$ integra 1. La densidad **no** es una probabilidad: $f_x(t)\,dt$ es la probabilidad de morir en el instante siguiente a $t$. Si se mira la densidad de $T_{35}$ en la SULT, es muy chata cerca de 0 (a los 35 morir es raro), crece hasta una **moda** de 56,3 años (muerte a los 91,3) y cae rápido, porque casi nadie pasa de los 105.

*Diagrama: **Las tres funciones de $T_{35}$.** Supervivencia, distribución y densidad de la vida futura de Emilia con la SULT. La mediana es 53,07 años, la esperanza 51,17 y la moda 56,30: la densidad se alarga hacia la izquierda, y esa asimetría deja la esperanza por debajo de la moda. La zona sombreada es $_{5|10}q_{35}=0{,}007653$, la probabilidad de morir entre 5 y 15 años después de hoy.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-3))

> **Laboratorio interactivo: Mueve la edad x y mira la densidad de Tₓ, su supervivencia y su esperanza cambiar sobre la misma tabla**
>
> Con el deslizador de la edad x (de 20 a 110 años) y el del tiempo t, el laboratorio dibuja con la fórmula de Makeham de la SULT la densidad de $T_x$ con su moda, su mediana y su esperanza, y la función de supervivencia con el área que es la esperanza, y marca $_tp_x$ y $_tq_x$ en el tiempo t. Al abrirlo muestra el caso de Emilia: x = 35 y t = 20. ¿Qué pasa con la moda de la edad de muerte al subir x? ¿A qué edad se hace casi vertical la caída de la supervivencia? ¿Quién tiene mayor esperanza de edad de muerte, quien cumple 35 o quien cumple 80?
>
> El eje horizontal es la edad alcanzada, x + t, de 20 a 121 años. La SULT es una tabla de asegurados: la población del país muere antes. Cálculo exacto con la fórmula de Makeham, sin datos pegados.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-lab-1

## La notación actuarial: ₜpₓ y ₜqₓ

Los actuarios no escriben $S_x(t)$ ni $F_x(t)$: usan una notación internacional que condensa la edad inicial y el tiempo.

**Definición 4.4** (notación actuarial). Para una persona de edad $x$ y $t,u\ge0$:

- ${}_tp_x=P(T_x>t)=S_x(t)$, la probabilidad de que **sobreviva** $t$ años más;
- ${}_tq_x=P(T_x\le t)=1-{}_tp_x$, la de que **muera** dentro de $t$ años;
- ${}_{t|u}q_x=P(t<T_x\le t+u)={}_tp_x-{}_{t+u}p_x$, la de que muera entre $t$ y $t+u$ años a partir de hoy (la **muerte diferida**, *deferred probability*).

Cuando $t=1$ se omite: $p_x={}_1p_x$ y $q_x={}_1q_x$. Si $u=1$, se escribe ${}_{t|}q_x$.

La barra vertical significa «tras esperar $t$ años». Para ${}_{t|u}q_x$ hay dos lecturas equivalentes: «vive $t$ años y luego muere dentro de $u$» y la resta de dos supervivencias. Ambas se muestran porque en los capítulos siguientes se usan las dos.

**Proposición 4.5** (regla de la cadena de la supervivencia). Para $s,t\ge0$,

$$
{}_{s+t}p_x={}_sp_x\cdot{}_tp_{x+s},\qquad{}_{t|u}q_x={}_tp_x\cdot{}_uq_{x+t}.\tag{4.3}
$$

**Demostración · [Proposición 4.5](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#mact04-cadena).** Por [(4.2)](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#eq:mact04-sx), ${}_{s+t}p_x=S_0(x+s+t)/S_0(x)$. Multiplicando y dividiendo por $S_0(x+s)$, ${}_{s+t}p_x=\dfrac{S_0(x+s)}{S_0(x)}\cdot\dfrac{S_0(x+s+t)}{S_0(x+s)}={}_sp_x\,{}_tp_{x+s}$. Para la segunda, ${}_{t|u}q_x={}_tp_x-{}_{t+u}p_x={}_tp_x\,(1-{}_up_{x+t})$, por la primera con $s=t$, $t=u$. $\blacksquare$

∎

Esta regla es la que permite a las tablas encadenar probabilidades año por año: ${}_np_x=p_x\,p_{x+1}\cdots p_{x+n-1}$. Con la SULT, la probabilidad de que Emilia llegue a los 65 se parte en dos: ${}_{30}p_{35}={}_{20}p_{35}\cdot{}_{10}p_{55}=0{,}982818\times0{,}966616=0{,}950008$. Quien sobrevive 30 años tiene que sobrevivir primero los 20 años hasta los 55 y luego los 10 siguientes **condicionado** a estar vivo a los 55.

**Ejemplo 4.6** (Emilia a los 65, 75 y 85 años). Con la SULT y $x=35$, ${}_{30}p_{35}=0{,}950008$, ${}_{40}p_{35}=0{,}855828$ y ${}_{50}p_{35}=0{,}614573$. Entonces: llega a los 75 con probabilidad $0{,}8558$ y a los 85 con $0{,}6146$. Muere entre los 65 y los 75 con ${}_{30|10}q_{35}=0{,}950008-0{,}855828=0{,}094180$, casi un 9,4 %, y entre los 75 y los 85 con $0{,}855828-0{,}614573=0{,}241255$. Y que Emilia muera antes de los 40 es ${}_5q_{35}=0{,}002195$, apenas 2 de cada 1 000.

*Diagrama: **Probabilidades sobre la línea de tiempo.** Cada flecha hacia arriba es la probabilidad de que Emilia llegue viva a esa edad (${}_tp_{35}$); cada flecha hacia abajo, la de que muera dentro de esa década. Si un pago se condiciona a que ella viva, su valor se multiplica por la altura de la flecha: es la idea de los capítulos 7 y 8.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-9))

## La fuerza de mortalidad μₓ y la relación ₜpₓ = exp(−∫ μ) (demostración)

Dar $S_0$ es dar toda la distribución, pero no es la forma más cómoda. Mirar la **velocidad** a la que se muere cuando se llega a una edad es más natural. Un velocímetro no dice cuánto se ha recorrido, sino con qué rapidez se avanza ahora: la **fuerza de mortalidad** dice con qué rapidez se muere ahora entre quienes siguen vivos, y de ella, sumando, sale todo lo demás, igual que la fuerza de interés $\delta$ determina la acumulación en [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/04-fuerza-de-interes.html).

**Definición 4.7** (fuerza de mortalidad). La **fuerza de mortalidad** (*force of mortality*, *hazard rate*, *failure rate*) a la edad $x$ es

$$
\mu_x=\lim_{h\to0^+}\frac{P(x<X\le x+h\mid X>x)}{h}=\frac{f_0(x)}{S_0(x)}=-\frac{S_0'(x)}{S_0(x)}=-\frac{d}{dx}\ln S_0(x).\tag{4.4}
$$

Es una **tasa instantánea**: para $h$ pequeño, $\mu_x\,h$ es aproximadamente la probabilidad de morir en el próximo intervalo de longitud $h$ de quien está vivo a la edad $x$. Se escribe también $\mu_{x+t}$ para la fuerza de la edad $x+t$ de una persona de edad $x$.

Una tasa no es una probabilidad: se mide en «por año» y puede pasar de 1 (a los 110 años, la SULT da $\mu\approx1{,}04$ por año: no es una probabilidad de 104 %, sino una velocidad tal que casi nadie sobrevive otro año). La relación $\mu_{x+t}=f_x(t)/S_x(t)$ es la misma, para $T_x$, porque la edad $x+t$ de quien partió de $x$ tiene la misma fuerza que si hubiera partido de cero: la fuerza es propiedad de la **edad alcanzada**, no del punto de partida.

**Teorema 4.8** (supervivencia a partir de la fuerza de mortalidad). Si $\mu_y$ es continua, entonces para $x$ y $t\ge0$

$$
{}_tp_x=\exp\!\left(-\int_0^t\mu_{x+s}\,ds\right),\qquad f_x(t)={}_tp_x\,\mu_{x+t}.\tag{4.5}
$$

**Demostración · [Teorema 4.8](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#mact04-exp).** Sea $g(t)=\ln{}_tp_x=\ln S_x(t)$ para $t\ge0$; está bien definido porque ${}_tp_x>0$ mientras $S_0(x+t)>0$. Por [(4.2)](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#eq:mact04-sx), $g(t)=\ln S_0(x+t)-\ln S_0(x)$. Derivando respecto de $t$ y usando [(4.4)](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#eq:mact04-mu),

$$
g'(t)=\frac{S_0'(x+t)}{S_0(x+t)}=-\mu_{x+t}.
$$

Se integra de $0$ a $t$ con $g(0)=\ln S_x(0)=\ln1=0$: $g(t)=-\int_0^t\mu_{x+s}\,ds$, y tomando la exponencial se tiene la primera fórmula. Para la segunda, $f_x(t)=-S_x'(t)=-\dfrac{d}{dt}\,{}_tp_x$ y, como $\dfrac{d}{dt}\,{}_tp_x={}_tp_x\,g'(t)=-{}_tp_x\,\mu_{x+t}$, resulta $f_x(t)={}_tp_x\,\mu_{x+t}$. $\blacksquare$

∎

Dos consecuencias. Primero, el producto $f_x(t)\,dt={}_tp_x\cdot\mu_{x+t}\,dt$ se lee «vive $t$ años **y** muere en el siguiente instante»: es la forma de la regla de la cadena con una probabilidad instantánea al final, la misma que se descuenta en el valor actual de un seguro (cap. 7). Segundo, no cualquier función $\mu$ sirve: debe ser $\mu_y\ge0$ (para que ${}_tp_x\le1$) y $\int_0^\infty\mu_{x+s}\,ds=\infty$ (para que ${}_tp_x\to0$: todos mueren). Para tablas con edad límite se pide $\int_0^{\omega-x}\mu=\infty$.

*Diagrama: **De la fuerza a todo lo demás.** Con $\mu$ (de una ley o de una tabla), una integral, una exponencial, un complemento, un producto y otra integral se obtienen $_tp_x$, $_tq_x$, la densidad y la esperanza de vida. Los valores son los de Emilia con $t=30$.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-4))

El área que se integra es el **riesgo acumulado** (*cumulative hazard*): $\Lambda_x(t)=\int_0^t\mu_{x+s}\,ds$ y ${}_tp_x=e^{-\Lambda_x(t)}$. La figura siguiente lo dibuja: el área bajo $\mu$ entre los 35 y los 65 años es $0{,}051285$, y de ahí ${}_{30}p_{35}=e^{-0{,}051285}=0{,}950008$. Para valores pequeños, $e^{-\Lambda}\approx1-\Lambda$: la probabilidad de morir en 30 años ($0{,}049992$) es casi el área ($0{,}051285$). Si la fuerza fuera constante, $\mu_x=\mu$, la supervivencia sería ${}_tp_x=e^{-\mu t}$: exponencial, sin memoria.

*Diagrama: **El área bajo la fuerza.** Arriba, la fuerza de mortalidad de Emilia entre los 35 y los 65 años. Abajo, la supervivencia que resulta. La fuerza sube de $0{,}00038$ a $0{,}0056$ y el área bajo ella, $0{,}051285$, resta $0{,}0500$ a la supervivencia, con corrección por la exponencial.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-5))

La SULT tiene una fuerza de mortalidad con fórmula, la de Makeham, que es la de Gompertz (una fuerza que crece como una exponencial, $Bc^x$) más una constante $A$, y que el [cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html) estudia con sus parientes y el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) usa para construir la tabla:

$$
\mu_x=A+B\,c^x,\qquad A=0{,}00022,\ B=0{,}0000027,\ c=1{,}124.\tag{4.6}
$$

Aquí solo se usa como máquina de cálculo. Como $\int_0^t(A+Bc^{x+s})\,ds=At+Bc^x(c^t-1)/\ln c$, el teorema da una fórmula exacta de ${}_tp_x$:

$$
{}_tp_x=\exp\!\left(-At-\frac{B\,c^x\,(c^t-1)}{\ln c}\right).\tag{4.7}
$$

Con ella, a los 35 años $\mu_{35}=0{,}000382$ (de los cuales $A$ aporta el 58 %: los accidentes que no dependen de la edad) y la parte creciente, $Bc^x$, **duplica su valor cada** $\ln2/\ln c=5{,}93$ años. A los 65, la constante apenas pesa el 4 %. Por eso la gráfica de $\mu$ en escala logarítmica es casi una recta que arranca doblada: una cola exponencial sobre un piso.

*Diagrama: **La fuerza de mortalidad de la SULT en escala logarítmica.** La suma de una constante $A$ (línea gris) y de una exponencial $Bc^x$ (punteada, una recta en esta escala) es la curva verde. Hasta los 30 años manda el piso; desde los 50, la exponencial, que se duplica cada 5,93 años.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-6))

> **Laboratorio interactivo: De la fuerza a la supervivencia: dibuja μₓ con el ratón y mira la exponencial de menos su integral producir ₜpₓ**
>
> Arrastra sobre la gráfica de la fuerza de mortalidad (escala logarítmica, de 35 a 115 años) para redibujarla, o usa los deslizadores que multiplican la SULT y cambian su crecimiento. El laboratorio integra la curva y dibuja la supervivencia exp(−∫ μ), con la SULT al lado, y muestra la esperanza, la mediana, el área hasta 35 + t y la probabilidad ₜpₓ para el horizonte t. Parte de la SULT: ∫ μ de 35 a 65 = 0,051285 y ₃₀p₃₅ = 0,950008. ¿Cuánto vale ₃₀p₃₅ si duplicas la fuerza? ¿Qué pasa si dibujas una fuerza que baja con la edad? ¿Qué cambia más la esperanza, subir el nivel o subir el crecimiento c?
>
> Arrastra sobre la gráfica de la izquierda para redibujar μ (escala logarítmica: cada línea horizontal es diez veces más). Si prefieres, usa los deslizadores: parten de la SULT y cambian el nivel y el crecimiento. Más allá de los 115 años se supone fuerza constante.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-lab-2

## Esperanza de vida completa y abreviada

La medida resumen más conocida de la mortalidad es la esperanza de vida. Aquí hay dos versiones, según se cuente el tiempo en continuo o en años cumplidos.

**Definición 4.9** (esperanza de vida completa y abreviada). La **esperanza de vida completa** (*complete expectation of life*) de una persona de edad $x$ es $\mathring e_x=E[T_x]$: los años que le quedan, en promedio. La **esperanza de vida abreviada** (*curtate expectation of life*) es $e_x=E[K_x]$, con $K_x=\lfloor T_x\rfloor$ la parte entera de la vida futura (la vida futura entera, de la sección siguiente): los años **cumplidos** que le quedan en promedio.

**Teorema 4.10** (la esperanza como área). Si $t^2\,{}_tp_x\to0$ cuando $t\to\infty$ (lo cual vale siempre que la vida tenga edad máxima o una cola que baje más rápido que $1/t^2$; para la esperanza basta $t\,{}_tp_x\to0$), entonces

$$
\mathring e_x=\int_0^\infty{}_tp_x\,dt,\qquad\operatorname{Var}(T_x)=2\int_0^\infty t\,{}_tp_x\,dt-\mathring e_x^{\,2}.\tag{4.8}
$$

**Demostración · [Teorema 4.10](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#mact04-e-int).** Por definición, $\mathring e_x=\int_0^\infty t\,f_x(t)\,dt$ con $f_x=-S_x'$. Se integra por partes con $u=t$ y $dv=-S_x'(t)\,dt$, esto es, $du=dt$ y $v=-S_x(t)$:

$$
\int_0^R t\,f_x(t)\,dt=\bigl[-t\,S_x(t)\bigr]_0^R+\int_0^RS_x(t)\,dt=-R\,S_x(R)+\int_0^RS_x(t)\,dt.
$$

Si $R\,S_x(R)\to0$, al hacer $R\to\infty$ queda $\mathring e_x=\int_0^\infty{}_tp_x\,dt$. La segunda fórmula se obtiene igual con $E[T_x^2]=\int_0^\infty t^2f_x(t)\,dt=\int_0^\infty2t\,S_x(t)\,dt$, por partes con $u=t^2$ (el término de borde $R^2S_x(R)$ tiende a cero por la hipótesis). $\blacksquare$

∎

Dicho en una frase: **la esperanza de vida es el área bajo la curva de supervivencia**. Para Emilia, con la SULT, $\mathring e_{35}=51{,}1708$ años, de modo que su edad esperada de muerte es $35+51{,}17=86{,}17$. La desviación estándar de $T_{35}$ es $11{,}15$ años: una media de 51 años con una dispersión de 11 años, un pronóstico de grupo muy preciso y de una sola persona muy incierto. Para sus padres, $\mathring e_{65}=22{,}7416$ y a los 80 años, $\mathring e_{80}=11{,}1033$.

Para la versión abreviada basta sumar, en lugar de integrar. Como $K_x\ge k$ equivale a $T_x\ge k$ (o sea, $P(K_x\ge k)={}_kp_x$),

$$
e_x=E[K_x]=\sum_{k=1}^\infty k\,P(K_x=k)=\sum_{k=1}^\infty P(K_x\ge k)=\sum_{k=1}^\infty{}_kp_x,\tag{4.9}
$$

la suma de las alturas de la curva de supervivencia en los años enteros: las **barras** de ancho 1 de la figura siguiente. Con la SULT, $e_{35}=50{,}6709$. Y las dos esperanzas difieren casi exactamente en un medio.

**Proposición 4.11** (la esperanza completa es la abreviada más un medio). Si las muertes dentro de cada año se reparten uniformemente (**DUM**, *uniform distribution of deaths*, distribución uniforme de muertes, que el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) estudia: ${}_{k+s}p_x$ es lineal en $s$ entre dos edades enteras), entonces $\mathring e_x=e_x+\tfrac12$.

**Demostración · [Proposición 4.11](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#mact04-medio).** Se parte la integral de [(4.8)](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#eq:mact04-e) por años: $\mathring e_x=\sum_{k=0}^\infty\int_k^{k+1}{}_tp_x\,dt$. Con ${}_tp_x$ lineal entre $k$ y $k+1$, cada integral es el área de un trapecio, $\tfrac12({}_kp_x+{}_{k+1}p_x)$. Sumando, $\mathring e_x=\tfrac12\sum_{k\ge0}{}_kp_x+\tfrac12\sum_{k\ge0}{}_{k+1}p_x=\tfrac12(1+e_x)+\tfrac12e_x=e_x+\tfrac12$, porque ${}_0p_x=1$. $\blacksquare$

∎

*Diagrama: **Dos esperanzas, un medio de diferencia.** La curva de supervivencia de Emilia con su área (la esperanza completa, 51,1708) y las barras de un año que quedan por debajo (la abreviada, 50,6709). En la ampliación se ven los triángulos que la escalera no cuenta: cada uno es la mitad de la caída de ese año, y todos juntos suman casi un medio.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-7))

En la práctica la aproximación es muy buena: con la SULT, $\mathring e_{35}-e_{35}=0{,}5000$ y $\mathring e_{65}-e_{65}=0{,}4995$. Pierde precisión cuando la mortalidad es alta (a los 90, la diferencia es $0{,}4916$), porque la curva ya no es una recta dentro de cada año; el ejercicio 7 da la corrección, $\tfrac12-\mu_x/12$.

> **Laboratorio interactivo: Esperanza completa y abreviada: compara el área bajo la curva de supervivencia con la suma de sus barras**
>
> Con el deslizador de la edad x, el ancho de las barras (1, 2, 5 o 10 años) y su altura (al final del tramo, al comienzo o el trapecio), el laboratorio dibuja la curva de supervivencia de la SULT con el área que es la esperanza completa, y encima las barras cuya suma es la abreviada, y compara las dos. Al abrirlo muestra a Emilia: ancho 1, barras al final, x = 35, e° − e = 0,5000. En otro panel muestra la diferencia contra h/2. ¿Cuánto vale la diferencia con barras al comienzo? ¿Y con trapecios? ¿Qué pasa a los 100 años?
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-lab-3

La esperanza, además, tiene una propiedad que desconcierta cuando se la ve por primera vez: **baja con la edad, pero la edad esperada de muerte sube**. Cada año vivido le quita un año a $\mathring e_x$, pero se descuenta menos de lo que se vive: a los 35, Emilia espera morir a los $86{,}17$ años; a los 65, a los $87{,}74$; a los 80, a los $91{,}10$. Quien llega a los 80 ya superó los riesgos de la juventud, y su pronóstico mejora. Hay una forma exacta de verlo: derivando $\mathring e_x=\int_x^\infty S_0(u)\,du/S_0(x)$ se obtiene $\dfrac{d}{dx}\mathring e_x=\mu_x\,\mathring e_x-1$ (ejercicio 4), que es menor que 0 mientras $\mu_x\mathring e_x<1$, pero mayor que $-1$.

*Diagrama: **La esperanza de vida y la edad esperada de muerte.** Con la SULT, a cada edad cumplida $x$: en verde, los años por vivir $\mathring e_x$; en azul, la edad esperada de muerte $x+\mathring e_x$. La verde baja de 65,9 (a los 20) casi a cero; la azul sube de 85,9 a 86,2 (a los 35), 87,7 (a los 65) y 91,1 (a los 80).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-10))

Un cuidado más con las cifras. La SULT es una tabla de **asegurados**: personas que pasaron un examen y compraron un seguro, y que mueren menos que la población general. La tabla del país en 2020 para mujeres da $\mathring e_0=81{,}63$ al nacer y $\mathring e_{80}=9{,}96$ a los 80 años (sin selección y con los datos ficticios del curso); la SULT da $\mathring e_{80}=11{,}10$. El juego siguiente usa la del país, porque necesita un recién nacido y la SULT empieza a los 20.

> **Laboratorio interactivo: Juego de predicción: ¿cuántos años más vive en promedio quien ya cumplió 80 frente a un recién nacido? Apuesta y compruébalo**
>
> Tu apuesta es un número: los años que le quedan, en promedio, a una mujer que ya cumplió 80 en el país del curso en 2020, sabiendo que una recién nacida vive en promedio 81,63. Fíjala con el deslizador y pulsa «Revelar»: el laboratorio calcula la esperanza de vida completa e°ₓ de la tabla del país a cada edad, la compara con la de la SULT (desde los 20 años) y dibuja la edad esperada de muerte. Después puedes mirar cualquier otra edad. ¿Se parece tu apuesta a 81,63 − 80? ¿Por qué la edad esperada de muerte sube con la edad?
>
> El «recién nacido» es de la tabla del país 2020 para mujeres (los datos ficticios del curso). La SULT empieza a los 20 años, así que ahí el «recién nacido» es quien cumple 20. Primero apuesta; el gráfico aparece al revelar.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-lab-4

### Práctica (en la terminal): De μₓ = B cˣ a la supervivencia cerrada y a la esperanza de vida: SymPy y SciPy

Vas a obtener con SymPy la integral de la fuerza de mortalidad de Gompertz y la supervivencia ${}_tp_x$ cerrada, y con SciPy la esperanza de vida como la integral de ${}_tp_x$, para varios valores de $c$, y a compararla con la de la tabla SULT. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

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

1. Guarda este programa como `supervivencia.py`.

```
# Cap. 4: de la fuerza de mortalidad a la supervivencia y la esperanza de vida (SymPy y SciPy)
# Uso: python supervivencia.py   (escribe supervivencia.png)
import numpy as np
import sympy as sp
from scipy.integrate import quad
import matplotlib.pyplot as plt
import act

# 1. con SymPy: de la fuerza de Gompertz mu(x) = B c^x a la supervivencia cerrada
x, s, t = sp.symbols("x s t", positive=True)
B, k = sp.symbols("B k", positive=True)       # k = ln c, con c > 1
mu = B * sp.exp(k * (x + s))                    # B c^(x+s)
integral = sp.simplify(sp.integrate(mu, (s, 0, t)))
tp = sp.exp(-integral)
print("integral de mu de 0 a t:", integral)
print("tpx =", tp)
tpx_k = sp.lambdify((t, x, B, k), tp, "numpy")
tpx_num = lambda u, x0, B0, c0: tpx_k(u, x0, B0, np.log(c0))

# 2. con SciPy: la esperanza de vida completa es la integral de tpx
def esperanza(x0, B0, c0):
    return quad(lambda u: tpx_num(u, x0, B0, c0), 0, 150)[0]     # tpx es ~0 mucho antes de 150 años

B0 = act.B                                   # 2,7e-6, el B de la SULT
print("\nGompertz con B fijo = %.1e, x = 35" % B0)
print(" c      mu(35)      e0(35)    35 + e0")
for c0 in (1.10, 1.12, 1.124, 1.14, 1.16):
    e = esperanza(35, B0, c0)
    print(f"{c0:5.3f}  {B0 * c0 ** 35:.6f}  {e:8.4f}  {35 + e:8.2f}")

print("\nGompertz con la fuerza a los 35 fijada en la de la SULT (%.6f)" % act.mu(35))
for c0 in (1.10, 1.124, 1.14, 1.16):
    B1 = float(act.mu(35)) / c0 ** 35
    e = esperanza(35, B1, c0)
    print(f"{c0:5.3f}  e0(35) = {e:8.4f}  e0(65) = {esperanza(65, B1, c0):7.4f}")

# 3. comparación con la tabla SULT (Makeham = Gompertz + constante)
tabla = act.sult()
lx = tabla.set_index("x").lx
e_abrev = lx.loc[36:].sum() / lx.loc[35]     # suma de los kp35 (esperanza abreviada)
print("\ne abreviada de la tabla SULT a los 35:", round(e_abrev, 4), "; e0 aprox. e + 1/2 =", round(e_abrev + 0.5, 4))
e_makeham = quad(lambda u: float(act.tpx(u, 35)), 0, 121 - 35)[0]
print("e0 con Makeham exacta (integral de 0 a 86):", round(e_makeham, 4))

# 4. figura: la supervivencia de 35 años para tres valores de c (B recalibrado) y la de la SULT
u = np.linspace(0, 86, 400)
plt.figure(figsize=(7, 4))
for c0 in (1.10, 1.124, 1.16):
    B1 = float(act.mu(35)) / c0 ** 35
    plt.plot(35 + u, tpx_num(u, 35, B1, c0), label=f"Gompertz, c = {c0}")
plt.plot(35 + u, act.tpx(u, 35), "k--", label="SULT (Makeham)")
plt.xlabel("edad alcanzada"); plt.ylabel("probabilidad de seguir vivo"); plt.legend(); plt.tight_layout()
plt.savefig("supervivencia.png", dpi=130)
plt.show()
```

2. Córrelo:

```
# Windows
python supervivencia.py

# macOS y Linux
python3 supervivencia.py
```

**Qué observar:** que SymPy da la integral $B\,(e^{k(t+x)}-e^{kx})/k$ y de ahí ${}_tp_x=\exp\bigl(-B\,c^x(c^t-1)/\ln c\bigr)$, la misma fórmula de [(4.7)](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#eq:mact04-tpx-makeham) sin la constante $A$; que con $B=2{,}7\cdot10^{-6}$ fijo la esperanza a los 35 baja de $68{,}88$ años (con $c=1{,}10$) a $53{,}91$ ($1{,}12$), $51{,}47$ ($1{,}124$), $43{,}05$ ($1{,}14$) y $34{,}79$ ($1{,}16$): subir $c$ acelera el crecimiento de la fuerza y acorta la vida; que con la fuerza a los 35 fijada en la de la SULT ($0{,}000382$) la esperanza a los 65 cae mucho más (de $24{,}22$ con $c=1{,}10$ a $9{,}60$ con $1{,}16$), porque con más crecimiento la fuerza de los 65 años es mucho mayor; y que la tabla SULT da $e_{35}=50{,}6709$, que más $\tfrac12$ es $51{,}1709$, y la integral exacta $51{,}1708$. Un Gompertz puro con los $B$ y $c$ de la SULT da $51{,}47$ (no $51{,}17$): al quitarle la constante $A$ de los accidentes, vive $0{,}3$ años más.

## La vida futura entera Kₓ

Los seguros de vida suelen pagar al final del año o del mes de la muerte, y las primas se pagan por años: lo que importa es **cuántos años completos** vive la persona.

**Definición 4.12** (vida futura entera). La **vida futura entera** (*curtate future lifetime*) es $K_x=\lfloor T_x\rfloor$, el mayor entero menor o igual que $T_x$: los años **cumplidos** que le quedan a una persona de edad $x$. Es una variable aleatoria discreta con soporte $0,1,2,\dots$ y $T_x=K_x+U_x$, donde $U_x=T_x-K_x\in[0,1)$ es la fracción del año de la muerte.

Su distribución sale de la supervivencia: $K_x=k$ si y solo si $k\le T_x<k+1$, es decir, la persona llega viva a $x+k$ y muere dentro del año siguiente. Por la regla de la cadena,

$$
P(K_x=k)={}_kp_x-{}_{k+1}p_x={}_kp_x\,q_{x+k}={}_{k|}q_x,\qquad P(K_x\ge k)={}_kp_x.\tag{4.10}
$$

(La tabla del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) reunirá estas probabilidades en la columna $d_x$.) Con la SULT, la probabilidad de que Emilia muera durante el primer año es $P(K_{35}=0)=q_{35}=0{,}000391$, y la distribución llega a su máximo de $0{,}0426$ en $k=56$, es decir, muriendo a los 91 años cumplidos: coincide con la moda de $T_{35}$, $56{,}3$. La esperanza de $K_{35}$ es $e_{35}=50{,}6709$ y su varianza, $124{,}31$, casi igual a la de $T_{35}$ ($124{,}23$): $K$ y la fracción $U$ no son independientes (su correlación es ligeramente negativa), y las dos varianzas casi coinciden.

*Diagrama: **Del tiempo continuo al entero.** A la izquierda, la escalera $K=\lfloor T\rfloor$ y el resto $U=T-K$ entre 0 y 1: $K$ «redondea hacia abajo» $T$. A la derecha, las barras de $P(K_{35}=k)$ para $k$ de 0 a 85, con la densidad de $T_{35}$ en verde encima: cada barra es la integral de la densidad en un año.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#04-diagrama-8))

La relación $T=K+U$ resume lo que sigue. Si las muertes dentro del año son uniformes, $U$ es uniforme en $[0,1)$ e independiente de $K$: $E[U]=\tfrac12$ (de ahí $\mathring e=e+\tfrac12$, otra vez) y $\operatorname{Var}(U)=\tfrac1{12}$. En general no son exactamente así, pero basta: el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) estudia qué supuestos se pueden hacer sobre $U$ y cuánto cambian los resultados. Y una regla práctica para lo que viene: un seguro que paga al final del año de la muerte paga en el instante $K_x+1$, así que su valor actual es $v^{K_x+1}$ ([cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html)); uno que paga al instante de la muerte paga en $T_x$, con valor actual $v^{T_x}$. Las dos se calculan con las probabilidades de este capítulo.

## Ejercicios

**Ejercicio 4.1** ★☆☆. Una población tiene fuerza de mortalidad constante $\mu=0{,}02$ por año. Calcula ${}_{10}p_x$, la probabilidad de que una persona viva más de 30 años, la mediana de $T_x$ y $\mathring e_x$.

**Pista.** Con $\mu$ constante, ${}_tp_x=e^{-\mu t}$. La mediana resuelve ${}_tp_x=\tfrac12$ y $\mathring e_x=\int_0^\infty e^{-\mu t}dt$.

**Solución.** ${}_{10}p_x=e^{-0{,}2}=0{,}818731$; $P(T_x>30)=e^{-0{,}6}=0{,}548812$; mediana $=\ln2/0{,}02=34{,}66$ años; $\mathring e_x=1/\mu=50$ años. La esperanza (50) supera a la mediana (34,66): la exponencial es muy asimétrica.

**Ejercicio 4.2** ★☆☆. Con la SULT, ${}_{20}p_{35}=0{,}982818$ y ${}_{30}p_{35}=0{,}950008$. Calcula la probabilidad de que Emilia muera entre los 55 y los 65 años, la de que una persona de 55 años llegue a los 65 y la de que muera en esos 10 años.

**Pista.** Para la primera, ${}_{20|10}q_{35}={}_{20}p_{35}-{}_{30}p_{35}$. Para la segunda, la regla de la cadena: ${}_{30}p_{35}={}_{20}p_{35}\,{}_{10}p_{55}$.

**Solución.** ${}_{20|10}q_{35}=0{,}982818-0{,}950008=0{,}032810$. De ${}_{10}p_{55}={}_{30}p_{35}/{}_{20}p_{35}=0{,}950008/0{,}982818=0{,}966616$ (el valor directo con la fórmula de Makeham coincide) y ${}_{10}q_{55}=0{,}033384$. La primera es una probabilidad **conjunta** (vive hasta 55 y luego muere); la tercera, **condicional** a estar vivo a los 55: por eso es mayor.

**Ejercicio 4.3** ★☆☆. Los padres de Emilia: Ramón tiene 65 años. Con la SULT, $\mathring e_{65}=22{,}7416$. Estima sin sumar su esperanza abreviada $e_{65}$ y la edad a la que se espera que muera.

**Pista.** Usa $\mathring e_x\approx e_x+\tfrac12$ (proposición [Proposición 4.11](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#mact04-medio)). La edad esperada de muerte es $x+\mathring e_x$.

**Solución.** $e_{65}\approx22{,}7416-0{,}5=22{,}2416$ (el valor exacto es $22{,}2421$, la aproximación se equivoca en 0,0005). Se espera que muera a los $65+22{,}74=87{,}74$ años.

**Ejercicio 4.4** ★★☆. Demuestra que $\mathring e_x=\dfrac{1}{S_0(x)}\int_x^\infty S_0(u)\,du$ y deduce que $\dfrac{d}{dx}\mathring e_x=\mu_x\,\mathring e_x-1$. Comprueba el signo con la SULT a los 35, 65 y 80 años.

**Pista.** Cambia de variable $u=x+t$ en $\int_0^\infty{}_tp_x\,dt$ con [(4.2)](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#eq:mact04-sx). Deriva el cociente: la derivada de $-\ln S_0$ es $\mu$.

**Solución.** Por [(4.2)](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#eq:mact04-sx), $\mathring e_x=\int_0^\infty\dfrac{S_0(x+t)}{S_0(x)}dt=\dfrac{1}{S_0(x)}\int_x^\infty S_0(u)\,du$. Sea $I(x)=\int_x^\infty S_0$; entonces $I'(x)=-S_0(x)$ y $\dfrac{d}{dx}\mathring e_x=\dfrac{-S_0(x)\,S_0(x)-I(x)\,S_0'(x)}{S_0(x)^2}=-1+\dfrac{I(x)}{S_0(x)}\cdot\dfrac{-S_0'(x)}{S_0(x)}=-1+\mu_x\mathring e_x$. Con la SULT: $-0{,}9805$ a los 35 ($0{,}000382\cdot51{,}17-1$), $-0{,}8725$ a los 65 y $-0{,}6523$ a los 80: siempre mayor que $-1$, así que $x+\mathring e_x$ crece.

**Ejercicio 4.5** ★★☆. Una ley muy simple: $S_0(x)=1-x/100$ para $0\le x\le100$ (De Moivre, [cap. 6](https://aaramirez.github.io/mate-matematica-actuarial/06-leyes-de-mortalidad-y-poblacion.html)). Para $x=35$, halla $\mu_{35}$, ${}_{10}p_{35}$, $\mathring e_{35}$ y $\operatorname{Var}(T_{35})$.

**Pista.** $S_x(t)=S_0(x+t)/S_0(x)=1-t/(100-x)$ para $0\le t\le100-x$, una recta. $\mu_x=-S_0'(x)/S_0(x)$.

**Solución.** $\mu_{35}=\dfrac{1/100}{1-0{,}35}=\dfrac1{65}=0{,}015385$; ${}_{10}p_{35}=1-10/65=0{,}846154$; $\mathring e_{35}=\int_0^{65}(1-t/65)\,dt=32{,}5$ años; $T_{35}$ es uniforme en $(0,65)$, así que $\operatorname{Var}=65^2/12=352{,}08$. Obsérvese que $\mu$ **crece** (con la edad restante tiende a infinito) y que $\mathring e$ es exactamente la mitad del tiempo máximo.

**Ejercicio 4.6** ★★☆. Con la SULT, ${}_{50}p_{35}=0{,}614573$. Calcula la probabilidad de que Emilia muera entre los 65 y los 85 años, y la de que Ramón (65) llegue a los 85. ¿Por qué no son iguales ${}_{20}p_{65}$ y ${}_{50}p_{35}$?

**Pista.** Para Ramón, ${}_{20}p_{65}={}_{50}p_{35}/{}_{30}p_{35}$: la probabilidad de llegar a los 85 **sabiendo** que se llegó a los 65.

**Solución.** ${}_{30|20}q_{35}=0{,}950008-0{,}614573=0{,}335435$. Ramón: ${}_{20}p_{65}=0{,}614573/0{,}950008=0{,}646913$. Son distintas porque ${}_{50}p_{35}$ exige además sobrevivir de los 35 a los 65, que tiene probabilidad $0{,}95$; ${}_{20}p_{65}$ parte de que ya se llegó. ${}_{50}p_{35}={}_{30}p_{35}\cdot{}_{20}p_{65}$, y $0{,}950008\times0{,}646913=0{,}614573$.

**Ejercicio 4.7** ★★★. Con la fórmula de Euler-Maclaurin, $\sum_{k=0}^\infty g(k)=\int_0^\infty g\,dt+\tfrac12g(0)-\tfrac1{12}g'(0)+\cdots$ para $g$ suave y que decae, aplicada a $g(t)={}_tp_x$, demuestra que $\mathring e_x\approx e_x+\tfrac12-\mu_x/12$. Comprueba con la SULT a los 35 y 80 años.

**Pista.** $g(0)=1$, $g'(0)=-\mu_x$ (por [Teorema 4.8](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html#mact04-exp)) y $\sum_{k=0}^\infty{}_kp_x=1+e_x$.

**Solución.** Despejando la integral: $\mathring e_x=\sum_{k\ge0}{}_kp_x-\tfrac12+\tfrac1{12}g'(0)=(1+e_x)-\tfrac12-\tfrac{\mu_x}{12}=e_x+\tfrac12-\tfrac{\mu_x}{12}$. A los 35: $\tfrac12-0{,}000382/12=0{,}499968$ (el exacto, $0{,}49997$). A los 80: $\tfrac12-0{,}031313/12=0{,}4974$, que coincide con $\mathring e_{80}-e_{80}=11{,}1033-10{,}6059=0{,}4974$. La corrección explica por qué la diferencia cae por debajo de $\tfrac12$ cuando $\mu$ crece, y confirma que la DUM es una buena aproximación.

**Ejercicio 4.8** ★★★. Con Python y la semilla 2026 simula 20 000 vidas futuras de 35 años con la SULT, por el método de la inversa: se sortea $U$ uniforme y se busca $t$ tal que ${}_tp_{35}=U$ (basta interpolar sobre una rejilla fina). Estima $\mathring e_{35}$, la mediana y la fracción que muere antes de 30 años, y compara con los valores exactos.

**Pista.** Usa `np.random.default_rng(2026)`, `act.tpx(t, 35)` sobre `np.linspace(0, 86, 20001)` y `np.interp(-u, -st, tt)`, porque `np.interp` pide el eje creciente y la supervivencia decrece.

**Solución.** En esa simulación sale una media de $51{,}11$ (exacto $51{,}1708$), una mediana de $53{,}04$ (exacto $53{,}07$) y $5{,}1\,\%$ muertos antes de los 30 años (exacto $4{,}9992\,\%$). El error de la media, $\sigma/\sqrt N=11{,}15/\sqrt{20\,000}=0{,}079$, es del orden de lo que se ve. Por eso, para valores precisos, el curso calcula con la fórmula y no con simulación.

**Ejercicio 4.9** ★★☆. Con la SULT calcula $P(K_{35}=29)$, $P(K_{35}\ge30)$ y $P(K_{35}\le29)$. Con la tabla del país 2020 (mujeres: `act.poblacion()`) estima $q_{80}$ y $\mathring e_{80}$ con $q=m/(1+m/2)$ y compáralos con la SULT.

**Pista.** $P(K=29)={}_{29}p_{35}-{}_{30}p_{35}$ y $P(K\ge30)={}_{30}p_{35}$. Para el país, $m_x$ es defunciones entre exposición.

**Solución.** $P(K_{35}=29)=0{,}005050$; $P(K_{35}\ge30)=0{,}950008$; $P(K_{35}\le29)=0{,}049992$. Para las mujeres del país en 2020, $q_{80}=0{,}042980$ y $\mathring e_{80}=9{,}96$ años, frente a $q_{80}=0{,}032658$ y $\mathring e_{80}=11{,}10$ de la SULT: la población general muere más que los asegurados.

## Con la IA

### Prompt para la IA: Revisa mi cálculo de una probabilidad de supervivencia

```
Te paso la fuerza de mortalidad de una persona de edad x como fórmula o tabla, el horizonte t y mi cálculo de ₜpₓ, ₜqₓ y de la esperanza de vida. Dime, en orden: si usé bien la relación ₜpₓ = exp(−∫ μ) y la regla de la cadena (si partí la supervivencia en dos tramos, el segundo debe estar condicionado a estar vivo al final del primero); si confundí la fuerza de mortalidad μ con la probabilidad q; si la esperanza completa y la abreviada difieren en casi un medio y, si no, por qué; y si la distribución que usé es de asegurados o de la población general. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame la fuerza de mortalidad con una analogía y dos números

```
Con la SULT, la fuerza de mortalidad de Emilia es μ₃₅ = 0,000382 por año y la probabilidad de morir en el año, q₃₅ = 0,000391. Explica en tres líneas, sin fórmulas, por qué son casi iguales pero no son lo mismo, y qué ocurre a los 100 años, donde μ = 0,32 y q = 0,29. Termina con una pregunta para que yo verifique si entendí.
```

## La idea clave

Una persona es una variable aleatoria: su edad de muerte $X$ tiene una función de supervivencia $S_0$, y lo que le queda a quien ya tiene $x$ años, $T_x$, tiene la supervivencia ${}_tp_x=S_0(x+t)/S_0(x)$, que cumple la regla de la cadena ${}_{s+t}p_x={}_sp_x\,{}_tp_{x+s}$. Todo se resume en la **fuerza de mortalidad** $\mu_x=-\tfrac{d}{dx}\ln S_0(x)$: ${}_tp_x=\exp(-\int_0^t\mu_{x+s}ds)$ y la densidad es $f_x(t)={}_tp_x\,\mu_{x+t}$. La esperanza de vida completa es el área bajo la supervivencia, $\mathring e_x=\int_0^\infty{}_tp_x\,dt$, y la abreviada es la suma de sus barras de un año; difieren en casi $\tfrac12$ ($0{,}49997$ para Emilia a los 35, con la SULT). Con ella, Emilia llega a los 65 con probabilidad $0{,}950008$, espera vivir $51{,}1708$ años y la edad esperada de muerte **sube** con la edad ($86{,}17$ a los 35, $91{,}10$ a los 80). La vida entera $K_x=\lfloor T_x\rfloor$ cuenta los años cumplidos, con $P(K_x=k)={}_kp_x\,q_{x+k}$ y $E[K_x]=e_x$.

*La fuerza de mortalidad determina toda la distribución de la vida futura, como la fuerza de interés determina la acumulación.*

## Pruébate

### Pruébate

- **¿Qué significa ${}_tp_x$ y cuánto vale ${}_0p_x$?**
  Respuesta: La probabilidad de que una persona de edad $x$ viva al menos $t$ años más; ${}_0p_x=1$, porque quien está vivo hoy lo está en el instante cero.
- **¿Qué relación hay entre ${}_{s+t}p_x$, ${}_sp_x$ y ${}_tp_{x+s}$?**
  Respuesta: ${}_{s+t}p_x={}_sp_x\,{}_tp_{x+s}$: sobrevivir $s+t$ años es sobrevivir $s$ y luego $t$ más, con la segunda probabilidad condicionada a la edad $x+s$.
- **¿Cuál es la diferencia entre la fuerza de mortalidad $\mu_x$ y la probabilidad $q_x$?**
  Respuesta: $\mu_x$ es una tasa instantánea (por año), que puede pasar de 1; $q_x$ es la probabilidad de morir dentro del año. Son casi iguales si la mortalidad es baja: $\mu_{35}=0{,}000382$ y $q_{35}=0{,}000391$.
- **¿Cómo se obtiene la supervivencia a partir de la fuerza de mortalidad?**
  Respuesta: ${}_tp_x=\exp(-\int_0^t\mu_{x+s}\,ds)$: la exponencial de menos el riesgo acumulado.
- **¿Por qué la esperanza de vida es el área bajo la curva de supervivencia?**
  Respuesta: Porque integrando por partes $\int t f(t)\,dt$ con $f=-S'$ queda $\int S(t)\,dt$, siempre que $tS(t)\to0$.
- **¿Por qué $\mathring e_x\approx e_x+\tfrac12$?**
  Respuesta: Porque la integral de la supervivencia por años es una suma de trapecios si las muertes son uniformes en el año, y los trapecios dan la suma de las barras más medio año.
- **¿Por qué la edad esperada de muerte sube con la edad aunque la esperanza baje?**
  Respuesta: Porque quien llega a una edad superó los riesgos de las anteriores: cada año vivido resta un año de $\mathring e_x$ pero la derivada $\mu_x\mathring e_x-1$ es mayor que $-1$.
- **¿Qué cuenta $K_x$ y cuánto vale $E[K_x]$?**
  Respuesta: Los años cumplidos que le quedan a una persona de edad $x$; $E[K_x]=e_x=\sum_{k\ge1}{}_kp_x$, la esperanza abreviada.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la función de riesgo en el análisis de supervivencia médico y cómo se estima la función de supervivencia con datos censurados (Kaplan-Meier)?
   Pista: busca «Kaplan-Meier estimator» y mira la función `KaplanMeierFitter` de la biblioteca `lifelines`.
2. ¿Por qué la fuerza de mortalidad humana deja de crecer exponencialmente por encima de los 105 años (la meseta de la mortalidad), y qué ley la reproduce?
   Pista: busca «mortality plateau oldest old» y la ley logística de Kannisto.
3. ¿Qué es la fragilidad (*frailty*) y por qué la fuerza de mortalidad de una población crece más despacio que la de cada individuo?
   Pista: busca «frailty model heterogeneity Vaupel».
4. ¿En qué se diferencia la esperanza de vida de período de la de cohorte, y cuál se publica en las estadísticas oficiales?
   Pista: busca «period vs cohort life expectancy» y mira la definición de las Naciones Unidas.
5. ¿Qué se entiende por «compresión de la mortalidad» y cómo se refleja en la forma de la curva de supervivencia?
   Pista: busca «rectangularization of survival curve» y «Fries compression of morbidity».

## Para saber más

### Para saber más

- [Survival function](https://en.wikipedia.org/wiki/Survival_function) · la función de supervivencia, la de distribución y su relación, en inglés
- [Failure rate](https://en.wikipedia.org/wiki/Failure_rate) · la función de riesgo (fuerza de mortalidad) y la relación con la supervivencia, en inglés
- [Life expectancy](https://en.wikipedia.org/wiki/Life_expectancy) · la esperanza de vida, en inglés
- [Esperanza de vida](https://es.wikipedia.org/wiki/Esperanza_de_vida) · el concepto y las cifras por país, en español
- [Gompertz–Makeham law of mortality](https://en.wikipedia.org/wiki/Gompertz%E2%80%93Makeham_law_of_mortality) · la ley que usa la SULT (se estudia en el [cap. 6](06-leyes-de-mortalidad-y-poblacion.html)), en inglés
- [Euler–Maclaurin formula](https://en.wikipedia.org/wiki/Euler%E2%80%93Maclaurin_formula) · la fórmula del ejercicio 7, en inglés
- [Tablas de mortalidad de la Society of Actuaries](https://mort.soa.org/) · el repositorio público de tablas, con la SULT, en inglés
- [Human Mortality Database](https://www.mortality.org/) · tablas de mortalidad de decenas de países (pide registro gratuito)
- [World Population Prospects](https://population.un.org/wpp/) · las tablas de mortalidad de las Naciones Unidas, de acceso libre
- [Kaplan–Meier estimator](https://en.wikipedia.org/wiki/Kaplan%E2%80%93Meier_estimator) · estimar la supervivencia con datos incompletos, en inglés
- [lifelines](https://lifelines.readthedocs.io/) · biblioteca de Python para análisis de supervivencia, con ejemplos, en inglés
- [SymPy: integrales](https://docs.sympy.org/latest/modules/integrals/integrals.html) · la función integrate de la práctica
- [SciPy: integrate.quad](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html) · la integración numérica de la práctica
- [Dickson, Hardy y Waters: Actuarial Mathematics for Life Contingent Risks](https://openlibrary.org/works/OL20746120W) · Cambridge University Press, cap. 2: el tratamiento de la supervivencia y la fuerza de mortalidad de este capítulo
- [Bowers y otros: Actuarial Mathematics](https://openlibrary.org/works/OL19618854W) · Society of Actuaries, cap. 3: el modelo de supervivencia y la esperanza de vida
