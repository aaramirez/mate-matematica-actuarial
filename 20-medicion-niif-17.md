---
titulo: "La medición de contratos según NIIF 17 (IFRS 17): flujos de cumplimiento y margen de servicio contractual"
curso: "Matemática actuarial"
posicion: "Capítulo 20 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# La medición de contratos según NIIF 17 (IFRS 17): flujos de cumplimiento y margen de servicio contractual

*Seguros Ejemplo emite en 2028 un grupo de **1 000 temporales a 20 años** como la de Emilia, con una prima de tarifa de 160 dólares al año. La contabilidad de antes reconocía la ganancia al ritmo de las primas cobradas; **NIIF 17** (*IFRS 17*) la reconoce al ritmo del servicio prestado. Para eso mide el grupo con tres piezas: los **flujos de cumplimiento** (*fulfilment cash flows*), que son el valor actual esperado (*expected present value*) de lo que falta por cobrar y pagar (con las primas descontadas a una curva plana del 4 %, el grupo vale **−301 913,20 dólares** antes del riesgo); un **ajuste por riesgo** (*risk adjustment*, RA) de **107 965,16**, calculado con un costo de capital del 6 %; y el **margen de servicio contractual** (*contractual service margin*, CSM), que guarda los **193 948,04** de ganancia que todavía no se ha ganado y la libera año por año según la cobertura que se presta. El capítulo demuestra por qué el primer día no hay ganancia, deduce la recurrencia del CSM, sube la mortalidad a mitad de la vida del grupo para ver al CSM absorber el golpe hasta agotarse, y compara el modelo general con el enfoque simplificado de asignación de primas.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html) calculó la reserva con la tasa técnica de la tarifa y el [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html) la corrigió por los gastos. **NIIF 17** (*IFRS 17*, la norma internacional de contabilidad de los contratos de seguro) pide otra cosa: medir el pasivo con supuestos **actuales** (mortalidad y tasas de hoy), con el riesgo a la vista y con la ganancia del contrato guardada en un saldo que se va liberando. La publicó el IASB (*International Accounting Standards Board*, el consejo de normas internacionales de contabilidad) en mayo de 2017, la enmendó en junio de 2020 y rige los periodos anuales que empiezan el 1 de enero de 2023 o después (párrafo C1). Los párrafos que se citan se verificaron en el texto de la [IFRS Foundation](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/).

> **Imagínalo así.** Una constructora vende un edificio sobre planos y cobra por adelantado. Con NIIF 17 entra el dinero y se anota una deuda: «le debo el edificio». Se separan tres montos: lo que costará construirlo (flujos de cumplimiento), un colchón por si los costos se desvían (ajuste por riesgo) y la ganancia prevista, guardada en una caja cerrada (el margen de servicio contractual) que se abre solo conforme se levantan los pisos. Si ya se sabe que el edificio dará pérdida, no hay caja: la pérdida se anota hoy.

**Observación 20.1** (El caso de Emilia). Cuando **Emilia Tobar** firma su **temporal a 20 años** de 100 000 dólares en **Seguros Ejemplo** (1 de marzo de 2028, a los 35 años), para la contabilidad queda dentro de un **grupo**: la **cohorte 2028** de **1 000 temporales iguales a la suya**. El grupo usa la **SULT** ([cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html)) como mortalidad de mejor estimación y los gastos del [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html) (comisión inicial del 50 % de la prima, renovación del 5 % desde el año 2, emisión de 150 y administración de 40 al año). La prima comercial de equivalencia de ese capítulo es **135,09**; la **prima de tarifa** de la cohorte es **160,00**, con un margen de utilidad de 24,91 (el 15,6 % de la tarifa). Los flujos se descuentan con una **curva plana del 4 %**. Todo en dólares.

## Grupos de contratos, cohortes anuales y contratos onerosos

NIIF 17 no mide póliza por póliza ni la cartera entera: mide **grupos**. Primero se identifican **portafolios** (*portfolios*): contratos «sujetos a riesgos similares y administrados juntos» (párrafo 14), por ejemplo las temporales de vida individual. Después cada portafolio se divide, como mínimo, en tres grupos por rentabilidad (párrafo 16):

- los contratos **onerosos** (*onerous*) al momento de emitirse, que prometen una pérdida;
- los que no tienen una posibilidad significativa de volverse onerosos más tarde;
- el resto del portafolio.

Y cada grupo se parte por **cohortes anuales** (*annual cohorts*): no se pueden mezclar contratos emitidos con más de un año de diferencia (párrafo 22). Así la ganancia diferida pertenece a una generación y no se compensa con la de otra. Los grupos se fijan al reconocer el contrato y no se reevalúan (párrafo 24).

*Diagrama: **De la cartera a los grupos que se miden.** El portafolio de temporales de Seguros Ejemplo se divide por rentabilidad (onerosos, sin posibilidad significativa de volverse onerosos, resto) y cada grupo, por cohortes anuales. La cohorte 2028 del segundo grupo, con 1 000 temporales a 20 años y prima de tarifa de 160,00, es el caso del capítulo.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-1))

Un grupo se vuelve **oneroso** cuando los flujos de cumplimiento, junto con lo ya pagado, son una salida neta (párrafo 47). Entonces la pérdida se reconoce **de inmediato**, sin esperar. Es la asimetría central: la ganancia se difiere, la pérdida no. Con la prima comercial de 135,09 el grupo de Emilia sería oneroso a la curva del 4 %; por eso la tarifa lleva un margen.

## Flujos de cumplimiento: el valor actual esperado de los flujos con tasas de descuento de mercado

Los **flujos de cumplimiento** (*fulfilment cash flows*, FCF) tienen tres piezas (párrafo 32): las estimaciones de los flujos futuros, el ajuste por el valor del dinero en el tiempo y el **ajuste por riesgo** (*risk adjustment*, RA). Las dos primeras forman el valor actual esperado (*expected present value*, VA); la norma pide la media ponderada por probabilidad de todos los desenlaces, sin sesgo y con información actual (párrafo 33), de los flujos **dentro del límite del contrato** (*contract boundary*): las primas que el asegurado debe pagar y los siniestros y gastos que la aseguradora debe afrontar.

**Definición 20.2** (valor actual esperado de los flujos del grupo). Sea $N_k=1\,000\;{}_kp_{35}$ el número esperado de pólizas vigentes al inicio del año $k$ ($k=0,\dots,19$), $v=1/(1+r)$ con $r=4\,\%$, $G$ la prima de tarifa, $\pi_k=G\,N_k$ las primas del inicio del año $k$, $g_k$ los gastos del inicio del año $k$ (comisión, emisión y administración) y $c_k=b\,(N_k-N_{k+1})$ los siniestros esperados del año $k$, con $b=100\,000$ la suma asegurada, pagados al final de ese año. El valor actual esperado de los flujos que faltan al inicio del año $s$ es

$$
\mathrm{VA}_s=\sum_{k=s}^{19}v^{\,k-s}\,(g_k-\pi_k)+\sum_{k=s}^{19}v^{\,k+1-s}\,c_k .\tag{20.1}
$$

Es negativo cuando el grupo espera cobrar más de lo que va a pagar.

El siniestro se paga al final del año en que ocurre, como desde el [cap. 7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html). Con la SULT y la tarifa de 160,00, el grupo da, **en valores actuales al 4 %**:

| concepto | miles de dólares |
|---|---|
| primas | 2 250,32 |
| siniestros | 1 051,31 |
| adquisición (comisión inicial y emisión) | 230,00 |
| mantenimiento (renovación y administración) | 667,09 |
| **flujos de cumplimiento sin ajuste por riesgo** | **−301,91** |

Son 17,18 muertes esperadas en los 20 años y un margen esperado de 301 913,20 dólares antes del riesgo.

*Diagrama: **Medición inicial de un grupo, paso a paso.** Flujos esperados, descuento a la curva, ajuste por riesgo y, según el signo del total, CSM (sin ganancia el primer día) o pérdida inmediata de contrato oneroso.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-2))

Las **tasas de descuento** deben reflejar el valor del dinero en el tiempo, las características de los flujos y la liquidez del contrato, y ser coherentes con precios observables de mercado (párrafo 36). El capítulo usa una curva plana para ver la mecánica; la de verdad se construye con instrumentos de mercado y se simula con los generadores del [cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html). Respecto del [cap. 11](https://aaramirez.github.io/mate-matematica-actuarial/11-primas-comerciales.html) hay un cambio: la tarifa se calculó al 5 %, pero la medición descuenta al 4 %, y lo que se paga (siniestros) está más lejos que lo que se cobra, de modo que el pasivo sube. Al 5 % y sin riesgo, la prima de equilibrio es exactamente 135,09; al 4 % sube a 136,62.

## El ajuste por riesgo no financiero: costo de capital, percentil y su nivel de confianza equivalente

Los flujos esperados son un promedio; el grupo real saldrá por encima o por debajo. El **ajuste por riesgo no financiero** (*risk adjustment for non-financial risk*) es la compensación que la aseguradora exigiría por cargar con esa incertidumbre en vez de tener flujos fijos de igual valor esperado (párrafo B87). Cubre el riesgo de seguro y otros no financieros, como la caducidad y los gastos (B86), refleja la diversificación y los resultados favorables y desfavorables (B88) y debe aparecer **explícito** (B90). La norma **no fija la técnica**; fija cómo debe comportarse: más riesgo si los eventos son menos frecuentes y más severos, si la duración es mayor, si la distribución es más ancha y si se sabe menos de la estimación (B91).

Tres técnicas dominan la práctica.

**Costo de capital** (*cost of capital*). Se supone un capital que la aseguradora debe mantener cada año para sostener el grupo y se le cobra una tasa por mantenerlo. El capítulo fija el capital así: **el aumento del valor actual de los flujos si la fuerza de mortalidad de lo que queda por cubrir sube 15 %**, calculado sobre los vigentes esperados de cada año. Si $K_s$ es ese capital al inicio del año $s$ y $\rho=6\,\%$ la tasa de costo de capital, el cargo del año $s$ es $\rho K_s$, pagadero al final del año, y

$$
RA_s=\sum_{k=s}^{19}v^{\,k+1-s}\,\rho\,K_k ,\qquad RA_{s+1}=(1+r)\,RA_s-\rho K_s .\tag{20.2}
$$

La segunda igualdad dice que el RA crece con el interés y se libera cada año por el cargo de ese año. Con los números del grupo el capital supuesto baja de 157 488,47 al inicio a 25 497,49 en el último año, y **$RA_0=107\,965{,}16$**, el 10,3 % del valor actual de los siniestros.

**Percentil y nivel de confianza** (*confidence level*). Se calcula la distribución del valor actual de los egresos netos del grupo y el RA es el percentil elegido menos la media. Cada póliza aporta un valor actual que depende de cuándo muere (96 263,85 si muere en el año 1; −1 361,00 si sobrevive los 20) y las 1 000 son independientes: la desviación del grupo es $\sqrt{1\,000}$ veces la de una, 260 226,83. A esa incertidumbre de proceso se suma la de **tendencia** (la mortalidad verdadera puede no ser la SULT), que no se diversifica ([cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html)): con una desviación del 5 % en el factor de mortalidad, aporta 52 555,60 y el total es **265 480,87**. Con la aproximación normal, el RA del percentil 75 % es 179 064,13 y el del 90 %, 340 227,43.

**Nivel de confianza equivalente.** La norma exige revelar el nivel de confianza usado para el RA y, si la técnica es otra, el nivel de confianza **al que equivalen** sus resultados (párrafo 119). El RA del costo de capital, 107 965,16, equivale a un percentil de $\Phi(107\,965{,}16/265\,480{,}87)=$ **65,8 %**.

*Diagrama: **El capital supuesto y el costo de capital.** A la izquierda, el capital de cada año del grupo y el RA que falta liberar. A la derecha, el RA inicial según la tasa de costo de capital (de 3 a 10 %) para choques de 10, 15 y 20 %.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-3))

*Diagrama: **El mismo RA, visto como un percentil.** Densidad normal del valor actual de los egresos netos alrededor de su media: el RA por costo de capital corresponde al percentil 65,8 %; los de los percentiles 75, 90 y 95 % serían 179, 340 y 437 miles de dólares.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-4))

> **Laboratorio interactivo: Ajuste por riesgo: compara costo de capital y percentil y mira el nivel de confianza equivalente**
>
> Con los deslizadores de la tasa de costo de capital (2 a 12 %), el choque que define el capital (5 a 30 %), el riesgo de tendencia (0 a 15 %) y el nivel de confianza del percentil (50 a 99 %), el laboratorio calcula el RA del grupo de 1 000 temporales y lo compara con el de un percentil. A la izquierda, el capital de cada año y el RA que falta liberar; a la derecha, la densidad del valor actual de los egresos con el RA por costo de capital y el del percentil como líneas verticales. La lectura da el nivel de confianza equivalente. ¿Qué pasa con ese nivel si sube el riesgo de tendencia? ¿Y si se duplica la tasa de costo de capital? ¿A qué nivel de confianza el percentil iguala al RA del caso?
>
> Grupo de 1 000 temporales a 20 años, prima 160, curva plana del 4 %. El RA por costo de capital es el valor actual del costo anual del capital: tasa × capital de cada año. El capital de un año es el aumento del valor actual de los flujos futuros si la fuerza de mortalidad sube; el riesgo de tendencia es una incertidumbre sobre ese nivel que no se diversifica. La desviación del grupo combina el azar de cada póliza (proceso) con el riesgo de tendencia, y la densidad es la normal con esa media y desviación.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-lab-1

El RA es del grupo, no de la suma de sus pólizas: depende de cuánto riesgo se diversifica.

## El margen de servicio contractual (CSM): la ganancia no devengada al inicio (demostración de que no hay ganancia el primer día)

Al medir el grupo por primera vez, los flujos de cumplimiento con el RA son $\mathrm{VA}_0+RA_0=-301\,913{,}20+107\,965{,}16=-193\,948{,}04$: el grupo espera una entrada neta. La norma no la deja anotar como ganancia: la guarda en el **margen de servicio contractual** (*contractual service margin*, CSM), la ganancia no devengada que se reconocerá conforme se preste el servicio (párrafos 38 y 43). Se define así:

**Definición 20.3** (CSM inicial). El **CSM al reconocer el grupo** es

$$
\mathrm{CSM}_0=\max\bigl(0,\;-(\mathrm{VA}_0+RA_0)\bigr).\tag{20.3}
$$

Si $\mathrm{VA}_0+RA_0>0$ el contrato es oneroso, el CSM es cero y la pérdida $\mathrm{VA}_0+RA_0$ se reconoce de inmediato (párrafo 47).

**Teorema 20.4** (no hay ganancia el primer día). Sea $L_0=\mathrm{VA}_0+RA_0+\mathrm{CSM}_0$ el pasivo del grupo al reconocerlo, antes de los flujos del primer día. Entonces $L_0=\max(0,\mathrm{VA}_0+RA_0)$. En consecuencia, el resultado de reconocer el grupo es **cero** si el grupo no es oneroso, y **una pérdida igual a $\mathrm{VA}_0+RA_0$** si lo es: nunca una ganancia.

**Demostración · [Teorema 20.4](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#mact20-dia1).** Hay dos casos. Si $\mathrm{VA}_0+RA_0\le0$, por [(20.3)](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#eq:mact20-csm0) $\mathrm{CSM}_0=-(\mathrm{VA}_0+RA_0)$ y $L_0=\mathrm{VA}_0+RA_0-(\mathrm{VA}_0+RA_0)=0$: el pasivo inicial es cero y, como el balance cuadra sin tocar el patrimonio, el resultado es cero. Si $\mathrm{VA}_0+RA_0>0$, $\mathrm{CSM}_0=0$ y $L_0=\mathrm{VA}_0+RA_0>0$: el pasivo se reconoce completo y el aumento se carga a resultados, una pérdida de $\mathrm{VA}_0+RA_0$. En ambos casos $L_0\ge0$ y el resultado es $-\max(0,\mathrm{VA}_0+RA_0)\le0$. $\blacksquare$

∎

Con los números del grupo, $L_0=0$ y el CSM inicial es **193 948,04**. Con la prima comercial de 135,09 los flujos valen +19 718,26 y el RA 107 848,66: la salida neta, 127 566,91, se reconoce **el primer día**, con CSM cero.

**Proposición 20.5** (prima de equilibrio del grupo). Con $\mathrm{VA}_0$ lineal en la prima $G$ (primas, comisiones de porcentaje fijo y vigentes son proporcionales a $G$) y el RA prácticamente independiente de ella, el grupo es oneroso si y solo si $G<G^\ast$, donde $G^\ast$ resuelve $\mathrm{VA}_0(G^\ast)+RA_0=0$. Para el grupo, $G^\ast=136{,}62$ sin RA y **144,97** con RA.

La demostración es el despeje de una ecuación lineal (ejercicio 3). Los 15,03 dólares entre 160,00 y 144,97 son los que se difieren en el CSM: el margen de la tarifa no es ganancia el día en que se firma, sino ganancia **prometida**.

*Diagrama: **Del valor actual de las primas al CSM.** Cascada en miles de dólares: primas 2 250, menos siniestros 1 051, adquisición 230 y mantenimiento 667, queda un margen de 302 antes del riesgo; el RA se lleva 108 y el CSM guarda 194.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-5))

> **Laboratorio interactivo: Medición inicial: mueve la prima, los flujos esperados y el ajuste por riesgo y mira el CSM aparecer o el contrato volverse oneroso**
>
> Con los deslizadores de la prima de tarifa (100 a 200 dólares), la mortalidad esperada (0,80 a 1,30 veces la SULT), la tasa de descuento (2 a 6 %) y el costo de capital (0 a 12 %), el laboratorio mide el grupo de 1 000 temporales. A la izquierda, la cascada desde el valor actual de las primas hasta el CSM o la pérdida; a la derecha, el CSM (en verde) o la pérdida del primer día (en rojo) según la prima, con marcas en la prima elegida y en la comercial de 135,09. Los botones ponen el caso de 160,00, la prima comercial 135,09 y la tarifa de equilibrio. ¿Con qué prima el CSM es cero? ¿Qué pasa si la mortalidad real es 10 % mayor que la SULT? ¿Cuánto vale la pérdida del primer día con 135,09?
>
> Grupo de 1 000 temporales a 20 años, de 100 000, edad 35, SULT. Gastos del cap. 11: comisión inicial del 50 % de la prima, renovación del 5 % desde el año 2, emisión 150 y administración 40 al año. Flujos de cumplimiento = valor actual de egresos menos primas, más el ajuste por riesgo (choque de capital del 15 %). Si el total es una entrada neta se vuelve CSM; si es una salida neta, es pérdida del primer día.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-lab-2

## La evolución del CSM: interés acreditado, cambios de supuestos y liberación por unidades de cobertura (demostración de la recurrencia)

Después del primer día el CSM cambia cada año por tres razones (párrafo 44):

1. **interés acreditado**: el saldo crece a la tasa fijada al reconocer el grupo (*locked-in rate*, B72(b)), aquí el 4 %;
2. **cambios en los flujos de servicio futuro**: el CSM absorbe los cambios de lo que falta (B96 a B100); no lo ajustan los de tasa y riesgo financiero ni los de siniestros ya incurridos (B97);
3. **liberación**: una parte pasa a resultados porque se prestó servicio (B119).

La liberación usa **unidades de cobertura** (*coverage units*): el CSM de fin de periodo, antes de liberar, se reparte en partes iguales entre las unidades del periodo y las que se prestarán después, y lo asignado a las del periodo va al resultado (B119). Las unidades miden el servicio que da el grupo, según el beneficio de cada contrato y su plazo esperado; para una temporal con la misma suma asegurada, se cuentan **las pólizas vigentes**: $u_k=N_k$.

**Teorema 20.6** (recurrencia del CSM). Sea $r_0$ la tasa fijada, $u_k$ las unidades de cada año, $U_s=\sum_{k\ge s}u_k$ y $\Delta_s$ el cambio de los flujos de servicio futuro, medido **al inicio del año $s$**, antes del interés (positivo si mejora). El CSM de cierre del año $s$ es

$$
\mathrm{CSM}_{s+1}=(1+r_0)\bigl[\mathrm{CSM}_s+\Delta_s\bigr]\;\frac{U_{s+1}}{U_s},\qquad
\mathrm{lib}_s=(1+r_0)\bigl[\mathrm{CSM}_s+\Delta_s\bigr]\;\frac{u_s}{U_s}.\tag{20.4}
$$

Si $\mathrm{CSM}_s+\Delta_s<0$ el CSM queda en cero y el exceso es una pérdida del año (párrafo 48). Si no hay cambios ($\Delta_s=0$ para todo $s$) y $\kappa =\mathrm{CSM}_0/U_0$ es el CSM por unidad, entonces $\mathrm{lib}_s=\kappa \,(1+r_0)^{s+1}u_s$, el CSM queda en cero al final y

$$
\sum_{s=0}^{n-1}v_0^{\,s+1}\,\mathrm{lib}_s=\mathrm{CSM}_0,\qquad v_0=\frac1{1+r_0}.\tag{20.5}
$$

**Demostración · [Teorema 20.6](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#mact20-rec).** Sea $A_s=(1+r_0)(\mathrm{CSM}_s+\Delta_s)$ el saldo con ajuste e interés, antes de liberar: el ajuste se mide al inicio del año y el interés corre sobre el saldo ya ajustado. Por B119, $A_s$ se reparte en partes iguales entre las $U_s$ unidades, de modo que cada unidad recibe $A_s/U_s$ y la del año $s$ libera $\mathrm{lib}_s=A_s\,u_s/U_s$. El saldo de cierre es lo que queda: $\mathrm{CSM}_{s+1}=A_s-\mathrm{lib}_s=A_s(1-u_s/U_s)=A_s\,U_{s+1}/U_s$, porque $U_s-u_s=U_{s+1}$. Esto es [(20.4)](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#eq:mact20-rec).

Sin cambios, $\mathrm{CSM}_{s+1}/U_{s+1}=(1+r_0)\,\mathrm{CSM}_s/U_s$: el CSM por unidad crece a la tasa $r_0$. Por inducción, $\mathrm{CSM}_s/U_s=(1+r_0)^s \kappa $ y $\mathrm{lib}_s=(1+r_0)\,\mathrm{CSM}_s\,u_s/U_s=\kappa (1+r_0)^{s+1}u_s$. En el último año $U_{n}=0$, luego $\mathrm{CSM}_n=0$. Finalmente $\sum_s v_0^{s+1}\mathrm{lib}_s=\kappa \sum_s u_s=\kappa U_0=\mathrm{CSM}_0$. $\blacksquare$

∎

Dos consecuencias. De [(20.5)](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#eq:mact20-vp): **el valor actual de lo que se libera es exactamente el CSM inicial**, con cualquier base de unidades; la base solo decide el calendario. Y un cambio $\Delta_s$ se reparte **hacia adelante, sobre las unidades que quedan**, sin corregir lo ya liberado. Con el grupo de Emilia, año 1: saldo de 193 948,04 más interés de 7 757,92 da 201 705,96; las unidades del año son 1 000 de las 19 882,11 que quedan y el año libera **10 145,10** (el 5,2 % del saldo de apertura), con un cierre de 191 560,87. En el año 10 se libera el 9,5 % del saldo de apertura, y en el 20, todo lo que queda (21 044,77).

*Diagrama: **Un año de la vida del CSM: la recurrencia.** Con los números del año 1: apertura 193 948,04, interés 7 757,92, cambio de servicio futuro 0, saldo antes de liberar 201 705,96, reparto entre 19 882,11 unidades y liberación de 10 145,10; cierre 191 560,87.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-6))

El RA se libera con su propia recurrencia, [(20.2)](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#eq:mact20-ra): cada año libera el cargo $\rho K_s$ (9 449,31 en el año 1). El resultado de servicios del año es **la liberación del CSM más la del RA** (19 594,41 en el año 1).

*Diagrama: **El CSM como depósito que se vacía.** A la izquierda, el saldo al cierre de cada año, de 193,9 mil dólares a cero. A la derecha, el resultado de servicios por año: la liberación del CSM (de 10,1 a 21,0 mil) más la del RA (de 9,4 a 1,5 mil).* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-7))

> **Laboratorio interactivo: Liberación del CSM: recorre los años de un grupo de temporales y mira el CSM consumirse según las unidades de cobertura**
>
> Con el deslizador de años transcurridos (0 a 20), la prima de tarifa y la tasa de acreción, el laboratorio muestra el saldo del CSM a la izquierda, con marca en el año elegido, y a la derecha las barras de liberación de cada año con la acumulada. Un selector cambia la base de las unidades de cobertura: pólizas vigentes esperadas, «un año = una unidad» (que ignora la mortalidad) o vigentes descontadas. El botón «Recorrer los años» los pasa uno a uno. La lectura muestra la apertura, el interés, la liberación y el cierre del año, y comprueba que el valor actual de las liberaciones es el CSM inicial. ¿Qué base libera más al principio? ¿Cambia el total liberado con la base? ¿Y el valor actual?
>
> CSM inicial del grupo (1 000 temporales a 20 años, curva del 4 %, costo de capital del 6 %). Cada año: saldo de apertura + interés = CSM antes de liberar, que se reparte en partes iguales entre las unidades de cobertura del año y las futuras; la parte del año va al resultado. Sin cambios de supuestos, el valor actual de las liberaciones, a la tasa de acreción, es siempre el CSM inicial, cualquiera que sea la base de unidades.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-lab-3

### Cambios de supuestos

Sube la mortalidad a mitad de la vida del grupo. Al inicio del año 11 (1 de marzo de 2038) la aseguradora concluye que la fuerza de mortalidad de lo que queda sube **10 %**. Los flujos de cumplimiento con RA pasan de 51 320,04 a 149 783,19; **el cambio es de 98 463,15** y corresponde a servicio futuro. Se mide en esa fecha, contra el CSM de apertura de ese año, 142 994,03, y el CSM lo absorbe: queda en 44 530,88 y, con el interés del 4 %, en 46 312,12 antes de liberar; de ahí se liberan **4 654,16** (sin el cambio habrían sido 14 938,36) y el año cierra en 41 657,96. El grupo libera en total 177 110,76 en vez de 300 012,29, pero **no se reconoce pérdida**: el resultado cambia solo por la liberación menor del CSM, porque lo que se va es ganancia futura. Con **20 %**, el cambio es 196 808,98, más que el CSM de apertura: este queda en cero y la diferencia, **53 814,95**, es **pérdida** de ese año (párrafos 44(c) y 48). El **factor que agota exactamente el CSM** es 1,14527.

*Diagrama: **Cambio de supuestos de mortalidad.** A la izquierda, el CSM al cierre de cada año sin cambio, con mortalidad futura ×1,10 (sigue positivo) y ×1,20 (se agota y hay pérdida). A la derecha, el aumento de los flujos de cumplimiento según el factor frente al CSM de apertura del año 11, 143,0 mil: se cruzan en 1,145.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-8))

No todo cambio toca el CSM. Si la **tasa de descuento actual** baja del 4 al 3 % ese año, sin cambio de mortalidad, el pasivo sube 21 105,76 pero **el CSM no se ajusta**: va al resultado financiero (B97(a)).

> **Laboratorio interactivo: Cambio de supuestos: sube la mortalidad a mitad de la vida del grupo y mira el CSM absorber el cambio hasta agotarse**
>
> Antes de mover nada, escribe hasta qué aumento de la fuerza de mortalidad futura crees que el CSM lo absorbe, y pulsa «Comprobar». Con el deslizador del factor (1,00 a 1,50), el año en que ocurre el cambio y la tasa de descuento actual, el laboratorio recalcula el grupo: a la izquierda, el CSM al cierre de cada año sin cambio y con él, con una marca de pérdida si se agota; a la derecha, el aumento de flujos frente al CSM de apertura y el cruce, que se muestra solo después de comprobar. La lectura da el cambio de los flujos, el CSM que queda o la pérdida, y el efecto de la tasa. ¿Cuánto aguanta el CSM si el cambio ocurre en el año 3? ¿Y en el 18? ¿Qué le pasa al CSM si solo baja la tasa?
>
> El cambio de la fuerza de mortalidad futura mueve los flujos de cumplimiento del servicio futuro (siniestros más altos, menos primas por menos vigentes, otro ajuste por riesgo). Eso ajusta el CSM, medido a la tasa fijada al inicio, mientras alcance; el exceso es pérdida. Un cambio de la tasa de descuento actual no toca el CSM: va al resultado financiero.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-lab-4

### Práctica (en la terminal): Programa en Python la medición de un grupo de temporales según el modelo general y mira la recurrencia del CSM

Vas a calcular con la SULT los flujos de cumplimiento del grupo de 1 000 temporales de Emilia, el ajuste por riesgo con costo de capital y la recurrencia del CSM a lo largo de sus 20 años, y después subir la mortalidad al inicio del año 11. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado y `act.py` descargado (si ya lo hiciste, sáltate las dos últimas líneas).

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

1. Guarda este programa como `niif17.py`.

```
# Cap. 20: medición NIIF 17 de un grupo de temporales (modelo general): flujos de cumplimiento, ajuste por riesgo y CSM
# Uso: python niif17.py   (escribe csm_niif17.csv y csm_niif17.png)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from act import tpx

x, n, N0, S, r = 35, 20, 1000, 100_000, 0.04              # edad, plazo, pólizas, suma asegurada, curva plana
G, com0, comr, emi, adm = 160.0, 0.50, 0.05, 150.0, 40.0   # prima de tarifa y gastos del curso
coc, choque = 0.06, 0.15                                    # costo de capital y capital supuesto (choque de mortalidad)
v = 1 / (1 + r)

def vigentes(factor=1.0, desde=None):
    """pólizas vigentes esperadas al inicio de cada año k = 0..n; si hay `desde`, la fuerza de mortalidad se multiplica por `factor` a partir de ese año"""
    k = np.arange(n + 1)
    N = N0 * tpx(k, x)
    if desde is not None:
        for j in range(desde + 1, n + 1):
            N[j] = N[desde] * (tpx(j, x) / tpx(desde, x)) ** factor
    return N

def flujos_cumplimiento(s, N):
    """valor al inicio del año s de lo que falta: gastos y siniestros menos primas, de los vigentes esperados N"""
    t = np.arange(s, n)
    prima = G * N[t]
    gastos = adm * N[t] + comr * G * N[t] * (t > 0) + (com0 * G + emi) * N[0] * (t == 0)
    sinies = S * (N[t] - N[t + 1])                                  # pagados al final del año t
    return float(np.sum(v ** (t - s) * (gastos - prima)) + np.sum(v ** (t - s + 1) * sinies))

def ajuste_por_riesgo(N):
    """RA al inicio de cada año: valor actual del costo de capital; el capital del año s es el aumento de los flujos si la mortalidad sube 15 %"""
    cap, ra = np.zeros(n), np.zeros(n + 1)
    for s in range(n):
        Ns = N.copy()
        Ns[s + 1:] = N[s] * (N[s + 1:] / N[s]) ** (1 + choque)
        cap[s] = max(0.0, flujos_cumplimiento(s, Ns) - flujos_cumplimiento(s, N))
    for s in range(n - 1, -1, -1):
        ra[s] = (coc * cap[s] + ra[s + 1]) * v
    return cap, ra

N = vigentes()
fcf0 = flujos_cumplimiento(0, N)
capital, ra = ajuste_por_riesgo(N)
csm0 = max(0.0, -(fcf0 + ra[0]))
print(f"flujos de cumplimiento sin RA {fcf0:,.2f}   RA {ra[0]:,.2f}   CSM inicial {csm0:,.2f}")

# recurrencia del CSM: interés, liberación por unidades de cobertura (pólizas vigentes esperadas al inicio de cada año)
csm, filas = csm0, []
for s in range(n):
    antes = csm * (1 + r)
    lib = antes * N[s] / N[s:n].sum()
    filas.append({"año": s + 1, "csm_inicial": csm, "interes": csm * r, "liberacion_csm": lib, "csm_final": antes - lib,
                  "liberacion_ra": coc * capital[s]})
    csm = antes - lib
tab = pd.DataFrame(filas)
pd.set_option("display.width", 160)
print(tab.round(2).iloc[[0, 1, 9, 18, 19]].to_string(index=False))
tot_csm, tot_ra = tab.liberacion_csm.sum(), tab.liberacion_ra.sum()
vp = float(np.sum(v ** np.arange(1, n + 1) * (tab.liberacion_csm + tab.liberacion_ra)))
print(f"\nsuma de liberaciones: CSM {tot_csm:,.2f} + RA {tot_ra:,.2f} = {tot_csm + tot_ra:,.2f}")
print(f"valor actual de las liberaciones {vp:,.2f}   CSM inicial + RA inicial {csm0 + ra[0]:,.2f}")
int_csm, int_ra = tab.interes.sum(), tot_ra - ra[0]          # el RA también crece con el interés hasta liberarse
print(f"intereses acreditados: al CSM {int_csm:,.2f} y al RA {int_ra:,.2f}")
print(f"margen antes del riesgo + intereses = {-fcf0 + int_csm + int_ra:,.2f}, igual a la suma de las liberaciones {tot_csm + tot_ra:,.2f}")

# la fuerza de mortalidad futura sube al inicio del año 11 (s = 10): el ajuste se mide en esa fecha, contra el CSM de apertura
# (la recurrencia es CSM_{s+1} = (CSM_s + Δ_s)(1 + r) − liberación)
s = 10
disponible = tab.csm_final[s - 1]
for f in (1.10, 1.20):
    Nf = vigentes(f, s)
    _, raf = ajuste_por_riesgo(Nf)
    aumento = (flujos_cumplimiento(s, Nf) + raf[s]) - (flujos_cumplimiento(s, N) + ra[s])
    print(f"mortalidad x{f}: aumento de los flujos de cumplimiento {aumento:,.2f}; CSM de apertura {disponible:,.2f}; "
          + (f"queda CSM {disponible - aumento:,.2f}" if aumento < disponible else f"CSM agotado y pérdida {aumento - disponible:,.2f}"))

tab.to_csv("csm_niif17.csv", index=False)
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot(np.arange(0, n + 1), [csm0] + list(tab.csm_final))
ax[0].set_xlabel("año"); ax[0].set_ylabel("saldo del CSM (dólares)")
ax[1].bar(tab["año"], tab.liberacion_csm, label="CSM"); ax[1].bar(tab["año"], tab.liberacion_ra, bottom=tab.liberacion_csm, label="RA")
ax[1].set_xlabel("año"); ax[1].set_ylabel("liberación (dólares)"); ax[1].legend()
plt.tight_layout()
plt.savefig("csm_niif17.png", dpi=150)
plt.show()
```

2. Córrelo:

```
python niif17.py
```

**Qué observar:** que los flujos de cumplimiento sin riesgo valen −301 913,20, el RA 107 965,16 y el CSM inicial 193 948,04; que **la suma de las liberaciones del CSM (300 012,29) y del RA (149 744,84) es la ganancia total esperada**, 449 757,13: el margen de 301 913,20 más los intereses acreditados, 106 064,24 al CSM y 41 779,68 al RA (que también crece con el interés hasta liberarse); que el valor actual de esas liberaciones es exactamente 301 913,20; y que con mortalidad ×1,10 el CSM de apertura de 142 994,03 queda en 44 530,88 mientras que con ×1,20 se agota y la pérdida es 53 814,95.

## El enfoque de comisión variable para contratos con participación directa

Algunos contratos prometen el valor de un fondo: el asegurado participa en un grupo de activos identificado. Si la aseguradora espera pagarle una parte sustancial de los rendimientos y la mayor parte de sus pagos varía con el fondo, hay **participación directa** (*direct participation*, B101; el método se llama *variable fee approach*): un contrato de servicios de inversión por el que la aseguradora cobra una **comisión variable** (*variable fee*, B104).

**Definición 20.7** (comisión variable). La obligación de la aseguradora es neta de (a) el pago al asegurado de un monto igual al valor razonable de los elementos subyacentes y (b) la **comisión variable**, que es la parte de la aseguradora en el valor razonable de los elementos subyacentes menos los flujos de cumplimiento que no varían con ellos (B104).

Los cambios en la parte de la aseguradora en el valor del fondo y en los flujos no variables **que corresponden a servicio futuro** ajustan el CSM (párrafo 45, B112 y B113); en el modelo general irían al resultado financiero. Ejemplo con números ficticios: fondo de 10 millones de dólares, comisión del 1,5 % anual del fondo durante cinco años, gastos fijos de 30 000 al año (al 4 %), RA de 25 000 y rendimiento esperado del 5 %. El valor actual de la comisión es 727 834,98, el de los gastos 133 554,67 y el **CSM inicial 569 280,31**. Si el fondo cae 10 % el primer año en vez de subir 5 %, el valor actual de las comisiones futuras baja de 606 726,73 a 520 051,48: **−86 675,25**, que **reduce el CSM** en vez de pasar por el resultado.

*Diagrama: **Participación directa: el fondo manda y el CSM absorbe.** El asegurado recibe el valor del fondo menos la comisión; la aseguradora, la comisión variable. Al inicio, CSM de 569 280; si el fondo cae 10 %, el valor actual de las comisiones futuras cae 86 675 y lo recibe el CSM.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-9))

El resultado de servicios de un contrato así se parece a un ingreso por comisión y no sigue al mercado. Medir el valor de las garantías con simulación es el tema del [cap. 21](https://aaramirez.github.io/mate-matematica-actuarial/21-escenarios-economicos-y-model-points.html).

> **En la práctica.** **Dónde vive esto.** Un sistema de NIIF 17 combina un motor de proyección (*actuarial projection software*, software de proyección actuarial del mercado: MG-ALFA y RAFM, de Milliman; AXIS, de Moody's; Prophet, de FIS, *Fidelity National Information Services*) con un motor contable que mantiene por grupo el CSM, el RA y los flujos de cumplimiento y genera los asientos de cada cierre. Son ejemplos públicos del mercado.

## El enfoque de asignación de primas como simplificación para coberturas cortas

Para coberturas cortas hay una simplificación opcional: el **enfoque de asignación de primas** (*premium allocation approach*, PAA). Puede aplicarse si el periodo de cobertura de cada contrato es de un año o menos, o si la aseguradora espera razonablemente que el pasivo de cobertura restante no difiera de forma material del del modelo general (párrafo 53); el segundo criterio falla si se espera variabilidad significativa de los flujos (párrafo 54).

El **pasivo por cobertura restante** (*liability for remaining coverage*, LRC) empieza como la prima recibida menos los flujos de adquisición pagados y cada periodo se mueve con las primas, la amortización de la adquisición y el ingreso reconocido (párrafo 55). El **ingreso** es la parte de las primas esperadas que corresponde al periodo: por el paso del tiempo o, si el riesgo se libera con otro patrón, según el momento esperado de los egresos (B126). No se descuenta si la prima se paga dentro de un año del servicio (párrafo 56). Si el grupo es oneroso se reconoce la pérdida (57 y 58).

Con un grupo de 1 000 temporales **de un año**, prima de 66,00 por póliza y gasto de adquisición de 12,00 al inicio, mantenimiento de 0,50 por póliza vigente cada mes y siniestros esperados de 39 124,62 (0,3912 muertes), el modelo general da flujos de cumplimiento de 44 171,54, RA de 186,42 y **CSM de 9 642,03**; el pasivo inicial, tanto en el modelo general como en el PAA, es de 54 000. La prima de equilibrio de este grupo es 56,36. Al año:

|  | modelo general | PAA |
|---|---|---|
| resultado de servicios | 10 038,98 | 8 876,45 |
| gasto financiero | 1 162,53 | no hay |
| **resultado neto** | **8 876,45** | **8 876,45** |

Los dos reconocen la misma ganancia total; el modelo general la reparte entre resultado de servicios y gasto financiero y el PAA no descuenta. Con siniestros estacionales (patrón de 0,6) la diferencia está en el ingreso: el modelo general lo reparte según los egresos, de 3 703 a 7 611 por mes, y el PAA por el paso del tiempo, 5 500; al cierre del mes 3 el pasivo es 37 170,85 frente a 40 500,00.

*Diagrama: **Modelo general frente a asignación de primas.** Con siniestros estacionales, el pasivo por cobertura restante y el ingreso mensual del modelo general siguen el patrón de egresos; el PAA, por el paso del tiempo, baja en línea recta y reparte 5 500 por mes.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-diagrama-10))

> **Laboratorio interactivo: Asignación de primas frente a modelo general: en una cobertura de un año, compara el pasivo y la ganancia mes a mes**
>
> Con los deslizadores de la prima anual (40 a 90), la estacionalidad de los siniestros (0 a 0,9), el gasto de adquisición (0 a 30) y la tasa de descuento (0 a 8 %), el laboratorio mide un grupo de 1 000 temporales de un año de las dos maneras. A la izquierda, el pasivo por cobertura restante mes a mes en cada enfoque; a la derecha, el resultado de cada mes, con el del modelo general antes y después del gasto financiero. Un selector reparte el ingreso del PAA por el paso del tiempo o por el patrón de egresos. Los botones ponen el caso de 66,00, un patrón estacional y una prima de 45 que vuelve oneroso al grupo. ¿Cuándo difieren más los dos pasivos? ¿Se igualan los resultados totales? ¿Qué pasa con la pérdida si la prima es 45?
>
> Grupo de 1 000 temporales de un año de 100 000, edad 35. La prima y la adquisición se pagan al inicio; el mantenimiento (0,50 por póliza vigente) y los siniestros, al final de cada mes. En el modelo general el ajuste por riesgo usa el choque de capital del 15 % y el costo de capital del 6 %. En el enfoque de asignación de primas el pasivo inicial es la prima menos la adquisición y no se descuenta, porque todo se liquida en menos de un año.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#20-lab-5

## Del balance al estado de resultados: ingreso del seguro, gasto y resultado financiero (la solvencia está en Teoría del riesgo, cap. 12 y 20)

Lo medido va al balance: el pasivo de un grupo es la suma de flujos de cumplimiento y CSM, y los portafolios que resultan activos y los que resultan pasivos se presentan por separado (párrafo 78). Los **cambios** del pasivo se reparten en el estado de resultados en dos bloques (párrafo 80): el **resultado de servicios de seguro** (*insurance service result*), con **ingreso del seguro** (*insurance revenue*) y **gastos de servicio** (*insurance service expenses*), y el **resultado financiero del seguro** (*insurance finance income or expenses*), que recoge el efecto del tiempo y del riesgo financiero (párrafo 87).

El **ingreso del seguro** muestra la prestación de servicio al monto que la aseguradora espera cobrar a cambio (párrafo 83). En el modelo general es la suma de (B121 y B124): los siniestros y gastos esperados del periodo, la liberación del RA, la liberación del CSM y la parte de las primas que corresponde a recuperar los gastos de adquisición, que se asigna **por el paso del tiempo** (B125) y se registra igual como gasto, por lo que **no cambia el resultado**. Con el grupo de Emilia, la adquisición de 230 000 se asigna 11 500 por año:

| año | ingreso del seguro | gastos de servicio | resultado de servicios |
|---|---|---|---|
| 1 | 110 219,03 | 90 624,62 | 19 594,41 |
| 2 | 120 734,17 | 100 713,25 | 20 020,92 |
| 5 | 129 944,65 | 108 667,30 | 21 277,35 |
| 10 | 153 083,92 | 129 992,06 | 23 091,85 |
| 15 | 192 019,20 | 168 068,54 | 23 950,65 |
| 20 | 258 300,43 | 235 725,81 | 22 574,62 |
| **total** | **3 344 266,59** | **2 894 509,47** | **449 757,13** |

| año | gasto financiero | pasivo al cierre |
|---|---|---|
| 1 | −4 400,00 | −173 119,03 |
| 2 | −2 446,51 | −124 862,31 |
| 5 | 3 216,14 | 13 093,18 |
| 10 | 11 081,39 | 194 314,07 |
| 15 | 14 347,50 | 240 095,55 |
| 20 | 7 674,62 | 0,00 |
| **total** | **163 128,91** |  |

El gasto financiero del año $s$ es $r\,(L_s+C_s)$: el interés sobre el pasivo después de los flujos de caja del inicio, $C_s$. Un pasivo negativo es un activo: el primer año la aseguradora pagó 230 000 de adquisición y cobró 160 000, y el grupo es una cuenta por cobrar de las primas futuras que cubrirá esa inversión. Hacia el año 5 pasa a ser pasivo.

Dos mensajes. **El ingreso no es la prima cobrada**: crece con los siniestros esperados (de 110 a 258 mil) y el resultado de servicios, parejo (de 19,6 a 23,9 mil), es la liberación del CSM y del RA; los 449 757,13 totales quedan fijados el primer día salvo que cambien los supuestos. Y **el pasivo** no es la reserva del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html): son flujos descontados con supuestos actuales más el CSM.

La **solvencia** (el capital que exige el supervisor) es otra pregunta: la responde [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html), capítulos 12 y 20.

## Ejercicios

**Ejercicio 20.1** ★☆☆. Con los valores actuales de la tabla de flujos (primas 2 250 316,50; siniestros 1 051 308,34; adquisición 230 000,00; mantenimiento 667 094,95) calcula los flujos de cumplimiento sin riesgo y el CSM inicial con $RA_0=107\,965{,}16$.

**Pista.** Egresos menos primas; el CSM es el negativo del total, si es positivo.

**Solución.** Egresos: $1\,051\,308{,}34+230\,000+667\,094{,}95=1\,948\,403{,}29$; menos primas: $-301\,913{,}21$ (por redondeo, $-301\,913{,}20$). Con el RA, $-193\,948{,}04$, de modo que $\mathrm{CSM}_0=193\,948{,}04$ y el pasivo inicial es cero.

**Ejercicio 20.2** ★☆☆. Con la prima comercial de 135,09 los flujos de cumplimiento sin riesgo son +19 718,26 y el RA 107 848,66. ¿Qué reconoce la aseguradora el primer día? ¿Cuánto es el CSM?

**Pista.** Suma los dos montos y mira el signo.

**Solución.** El total es $+127\,566{,}91$, una salida neta: el grupo es oneroso (párrafo 47). Se reconoce una **pérdida de 127 566,91** el primer día y el CSM es **cero**.

**Ejercicio 20.3** ★★☆. Demuestra que $\mathrm{VA}_0(G)$ es lineal en $G$ y deduce una fórmula para la prima $G^\ast$ que da $\mathrm{VA}_0+RA_0=0$, suponiendo el RA fijo. Úsala para ver que, con RA, $G^\ast$ es un poco menos de 145.

**Pista.** Escribe $\mathrm{VA}_0=\mathrm{VA}(\text{siniestros})+\mathrm{VA}(\text{gastos fijos})-G\,\bigl[\sum v^kN_k-\gamma_0N_0-\gamma_r\sum_{k\ge1}v^kN_k\bigr]$.

**Solución.** Las primas son $GN_k$ y las comisiones, $\gamma_0GN_0$ y $\gamma_rGN_k$: todo proporcional a $G$, y lo demás no depende de $G$. Entonces $\mathrm{VA}_0(G)=B-G\,D$ con $D=\sum_kv^kN_k-\gamma_0N_0-\gamma_r\sum_{k\ge1}v^kN_k$ y $B$ los egresos que no dependen de $G$. La condición $B-G^\ast D+RA_0=0$ da $G^\ast=(B+RA_0)/D$. Con los números, $G^\ast=144{,}97$ ($136{,}62$ sin RA).

**Ejercicio 20.4** ★★☆. Calcula la liberación del CSM del año 1 con $\mathrm{CSM}_0=193\,948{,}04$, $r_0=4\,\%$, 1 000 unidades en el año 1 y 19 882,11 unidades en total. ¿Qué liberaría con «un año, una unidad»?

**Pista.** Usa [(20.4)](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#eq:mact20-rec). En la base por años cada año vale una unidad: $u_s=1$ y $U_0=20$.

**Solución.** $\mathrm{lib}_0=193\,948{,}04\cdot1{,}04\cdot1\,000/19\,882{,}11=10\,145{,}10$. Con una unidad por año: $193\,948{,}04\cdot1{,}04/20=10\,085{,}30$; la base por años libera menos al principio porque no ve que habrá menos pólizas vigentes más adelante.

**Ejercicio 20.5** ★★☆. Demuestra que, sin cambios de supuestos, el valor actual de las liberaciones del CSM a la tasa $r_0$ es $\mathrm{CSM}_0$ con **cualquier** definición de unidades $u_k>0$.

**Pista.** La demostración del teorema [Teorema 20.6](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#mact20-rec) no usa nada de las $u_k$ salvo que son positivas.

**Solución.** Es el último paso del teorema: $\mathrm{lib}_s=\kappa (1+r_0)^{s+1}u_s$, con $\kappa =\mathrm{CSM}_0/U_0$, así que $\sum_sv_0^{s+1}\mathrm{lib}_s=\kappa \sum_su_s=\kappa U_0=\mathrm{CSM}_0$ para cualquier $u_s$. Cambiar las unidades cambia el calendario de liberación, no el valor actual.

**Ejercicio 20.6** ★★★. Al inicio del año 11 la mortalidad futura sube 10 %: el CSM de apertura es 142 994,03 y el cambio de los flujos es 98 463,15. Calcula el CSM tras el cambio y usa la recurrencia para decir cuánto se libera ese año si las unidades de los años 11 a 20 suman 9 898,44 y las del año 11 son 994,75.

**Pista.** El ajuste entra como $\Delta_s=-98\,463{,}15$ en [(20.4)](https://aaramirez.github.io/mate-matematica-actuarial/20-medicion-niif-17.html#eq:mact20-rec), antes del interés.

**Solución.** El CSM tras el cambio es $142\,994{,}03-98\,463{,}15=44\,530{,}88$ y, con el interés del 4 %, el saldo antes de liberar es $44\,530{,}88\cdot1{,}04=46\,312{,}12$. Como $u_{10}/U_{10}=994{,}75/9\,898{,}44=10{,}05\,\%$, se libera $46\,312{,}12\cdot0{,}1005=4\,654{,}16$ y el cierre es $41\,657{,}96$. Es la misma fracción de siempre aplicada a un saldo menor: el cambio se reparte hacia adelante y no corrige lo ya liberado.

## Con la IA

### Prompt para la IA: Revisa mi medición inicial de un grupo

```
Te paso un grupo de contratos de vida (plazo, suma asegurada, prima, gastos, mortalidad y curva) y mi cálculo de flujos de cumplimiento, ajuste por riesgo y CSM. Dime si descuento cada flujo en su fecha, si los signos son correctos y qué reconozco el primer día si el total es una salida neta.
```

## La idea clave

NIIF 17 mide un grupo como flujos de cumplimiento más ajuste por riesgo más CSM, $\mathrm{CSM}_0=\max(0,-(\mathrm{VA}_0+RA_0))$: **no hay ganancia el primer día** y la pérdida se reconoce de inmediato. Cada año el CSM crece con la tasa fijada, absorbe los cambios del servicio futuro y libera una parte según las unidades de cobertura. Con el grupo de Emilia, el CSM de 193 948,04 se libera en 20 años; si la mortalidad futura sube 10 % lo absorbe (queda 44 530,88 antes del interés), pero con 20 % se agota y deja una pérdida de 53 814,95. Para coberturas de un año el PAA da el mismo resultado total con menos cálculo.

*NIIF 17 no cambia cuánto gana un contrato, sino cuándo se reconoce: el CSM guarda la ganancia y la libera a medida que se presta el servicio.*

## Pruébate

### Pruébate

- **¿Por qué NIIF 17 mide grupos y no pólizas?**
  Respuesta: Porque la ganancia diferida (CSM) y las pérdidas se reconocen por grupos de riesgo y rentabilidad semejantes y de una cohorte anual.
- **¿Qué incluyen los flujos de cumplimiento?**
  Respuesta: El valor actual esperado de los flujos futuros dentro del límite del contrato, descontados a tasas actuales, más el ajuste por riesgo no financiero.
- **¿Por qué no hay ganancia el primer día?**
  Respuesta: Porque el CSM es el negativo del total de los flujos de cumplimiento y el pasivo inicial es cero; si el total es una salida neta, la pérdida se reconoce de inmediato.
- **¿Cómo se libera el CSM cada año?**
  Respuesta: Se reparte el saldo con interés en partes iguales entre las unidades de cobertura del año y las futuras, y la parte del año va a resultados.
- **¿Qué cambios de supuestos ajustan el CSM y cuáles no?**
  Respuesta: Lo ajustan los cambios del servicio futuro (mortalidad, gastos), a la tasa fijada; no, los de la tasa de descuento ni los siniestros ya incurridos.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se aplicó NIIF 17 por primera vez a los contratos ya vigentes en 2023 (el enfoque retrospectivo completo, el retrospectivo modificado y el del valor razonable)?
   Pista: busca «IFRS 17 transition approaches full retrospective modified fair value».
2. ¿Cómo se construye la curva de descuento (enfoque *bottom-up* frente a *top-down*) y qué es la prima de iliquidez?
   Pista: busca «IFRS 17 discount rate bottom-up top-down illiquidity premium».
3. ¿Qué concluyó el Consejo de Normas en su revisión posterior a la implementación (*post-implementation review*) de NIIF 17?
   Pista: busca «IFRS 17 post-implementation review IASB».

## Para saber más

### Para saber más

- [IFRS 17 Insurance Contracts](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) · la norma y su material de apoyo, en inglés
- [Texto de IFRS 17](https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs17.html) · la norma completa, en inglés
- [Ejemplos ilustrativos de IFRS 17](https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs17-ie.html) · los ejemplos numéricos del IASB, en inglés
