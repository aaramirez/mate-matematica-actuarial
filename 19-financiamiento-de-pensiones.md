---
titulo: "Financiamiento de pensiones: métodos de costeo, pasivo actuarial y déficit"
curso: "Matemática actuarial"
posicion: "Capítulo 19 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Financiamiento de pensiones: métodos de costeo, pasivo actuarial y déficit

*Cuando Emilia entre a Seguros Ejemplo, el 1 de marzo de 2028, su empleador le promete una pensión: **1,5 % de su último salario por cada año de servicio**, de por vida desde los 65. Ese beneficio, que Emilia cobrará en 2058, vale hoy **54 310,47 dólares**, y la empresa tiene que decidir cuánto pone cada año para tenerlo cuando llegue el momento. Hay más de una respuesta correcta: con el método de **unidad de crédito proyectada** el costo del primer año es 1 810,35 y llega a 15 776,84 a los 64; con el de **edad de entrada normal** es un porcentaje fijo de su salario, 10,365 %, desde el primer día. Este capítulo valúa el plan completo (cien afiliados simulados), calcula su pasivo y su déficit con los dos métodos, demuestra por qué el valor de los beneficios es el mismo y solo cambia cómo se reparte entre pasado y futuro, y mira de dónde salen las ganancias y pérdidas de un año.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores pusieron precio a promesas que dependen de la vida: el [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) valuó una renta, el [cap. 9](https://aaramirez.github.io/mate-matematica-actuarial/09-primas-netas.html) la pagó con primas y el [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html) midió lo que se debe en cada momento. Un plan de pensiones de una empresa es la misma matemática con una diferencia: el beneficio no se compra a una aseguradora con una prima, sino que el **patrocinador** (*plan sponsor*, la empresa que ofrece el plan) lo paga con aportes que decide él, año a año, a un fondo. La pregunta del actuario es cuánto, y la respuesta tiene un grado de libertad que las primas no tienen: el **método de costeo**. Se usan las rentas del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html), la recurrencia del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html), los decrementos del [cap. 17](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html) y el descuento de las rentas ciertas de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/06-rentas-ciertas.html).

**Observación 19.1** (El caso de Emilia). El **1 de marzo de 2028** Emilia Tobar (ficticia) cumple 35 años, deja el trabajo independiente y entra al equipo de diseño de canales digitales de **Seguros Ejemplo**. Además de su seguro, la aseguradora, como empleador, tiene un plan de pensiones de **beneficio definido**: 1,5 % del **salario final** (*final pay*, el del último año de servicio) por año de servicio, retiro a los 65 con renta vitalicia mensual. Emilia entra con **36 000 dólares al año**; si sigue en la empresa hasta el 1 de marzo de 2058, cobrará 38 176,36 al año. El capítulo parte de ella y se pregunta cuánto vale su beneficio hoy, cuánto debe aportar la empresa cada año por ella y qué pasa con el plan entero, formado por cien afiliados simulados (semilla 2026).

## Planes de beneficio definido y de contribución definida: quién carga cada riesgo

> **Imagínalo así.** Un plan de beneficio definido es un sueldo vitalicio que alguien promete: el que promete asume lo que cueste. Uno de contribución definida es una alcancía: el empleador deposita cada mes una cantidad fija, y lo que haya al final es lo que hay. En el primero, si la gente vive más o la bolsa rinde menos, paga la empresa; en el segundo, paga el afiliado.

En un plan de **beneficio definido** (BD, *defined benefit*, DB) se promete la pensión mediante una fórmula; el costo es la incógnita. En uno de **contribución definida** (CD, *defined contribution*, DC) se promete el aporte, por ejemplo 10 % del salario, y la pensión es la que alcance la cuenta individual, que casi siempre se convierte en una renta vitalicia del [cap. 8](https://aaramirez.github.io/mate-matematica-actuarial/08-rentas-vitalicias.html) al retirarse. Entre los dos hay mezclas, como los planes de balance en efectivo (*cash balance*), que muestran el saldo como una cuenta pero garantizan un rendimiento.

*Diagrama: **Quién carga cada riesgo.** A la izquierda, el plan de beneficio definido: lo fijo es la pensión y los riesgos de inversión, de longevidad y de salarios (el salario final sube) los carga Seguros Ejemplo. A la derecha, el de contribución definida: lo fijo es el aporte y los riesgos de inversión y longevidad los carga el afiliado. Solo el primero necesita un actuario cada año.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-1))

Solo en el BD hay un problema actuarial, porque el costo no está fijado y hay que estimarlo. Hay dos preguntas distintas: cuánto **se debe hoy** por lo ya ganado (el **pasivo actuarial**, *actuarial liability*) y cuánto **hay que poner este año** (el **costo normal**, *normal cost*). La contabilidad de las empresas fija un método propio (la **NIC** (*norma internacional de contabilidad*; en inglés, *International Accounting Standard*, IAS) 19 exige la unidad de crédito proyectada para medir la obligación); el financiamiento, que es lo que se estudia aquí, admite varios.

## La fórmula del beneficio: salario final o promedio, años de servicio y escala salarial

El beneficio de Seguros Ejemplo tiene tres piezas: una **tasa de acumulación** (*accrual rate*) $\alpha=1{,}5\,\%$ por año de servicio, los años de servicio $n$ y un **salario de referencia**. Si el de referencia es el último, de un solo año, se llama de **salario final**; si es el promedio de los últimos años, de **salario promedio** (*final average pay*); si es el de toda la carrera, de **carrera promedio** (*career average*). Aquí es el del último año antes del retiro, el más sensible a la inflación y el más caro para el patrocinador.

Como el salario del retiro es futuro, hay que proyectarlo con una **escala salarial** (*salary scale*): $S_y=S_{x_0}\,(1+g)^{y-x_0}$ con $g=3\,\%$ anual, donde $S_y$ es el salario del año de edad $y$ y $x_0$ la edad de hoy. Para quien tiene edad $x$ y gana $S_x$, el **salario final** es el de los 64 años, $S^F=S_x(1+g)^{64-x}$, y la pensión anual a los 65 es

$$
B=\alpha\,n\,S^F,\qquad n=65-\text{(edad de entrada)}\ \text{si trabaja hasta el retiro}.\tag{19.1}
$$

Para Emilia: $S^F=36\,000\times1{,}03^{29}=84\,836{,}36$, $n=30$ y $B=0{,}015\times30\times84\,836{,}36=38\,176{,}36$ dólares al año (3 181,36 al mes), el 45 % de su salario final. La renta se paga por mes, de por vida y con la SULT (*Standard Ultimate Life Table*, la tabla de los seguros del curso), así que a los 65 vale $B\,\ddot a^{(12)}_{65}=38\,176{,}36\times13{,}086955=499\,612{,}34$.

*Diagrama: **El beneficio de Emilia en el tiempo.** El salario sube de 36 000 a 84 836 en 30 años, a 3 % anual; a los 65 años se convierte en una pensión de 38 176,36 al año, de por vida. El valor de esa renta a los 65 es 499 612,34, y el de todo el beneficio hoy, 54 310,47.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-2))

Se hacen dos simplificaciones, que casi todos los textos de pensiones hacen al empezar: el plan paga **solo al retirarse a los 65**, así que quien muere o renuncia antes no recibe nada (los planes reales agregan beneficios por muerte, invalidez y derechos adquiridos); y los pensionados se valúan con la misma SULT que los activos. Los pagos por muerte o invalidez serían seguros de los capítulos [7](https://aaramirez.github.io/mate-matematica-actuarial/07-seguros-de-muerte.html) y [18](https://aaramirez.github.io/mate-matematica-actuarial/18-modelos-multiestado.html) con la misma estructura.

## El valor actual de los beneficios futuros con decrementos de servicio: muerte, invalidez, retiro y salida

Para pagar la pensión a los 65, Emilia tiene que llegar en servicio. Se puede salir de él por varias causas: la muerte, la invalidez, el retiro anticipado y la renuncia. Con la notación del [cap. 17](https://aaramirez.github.io/mate-matematica-actuarial/17-decrementos-multiples.html), el plan tiene una tabla de **decrementos de servicio** (*service table*) con $q^{(j)}_x$ para cada causa $j$. Aquí solo hay dos: la muerte, con la SULT, y el **retiro voluntario** o renuncia $w_x$, que vale 8 % a los 25 años o menos, baja linealmente a 1 % a los 55 y es cero desde los 55. A los 35 años, $w_{35}=0{,}08-0{,}07\cdot10/30=5{,}67\,\%$ y $q_{35}=0{,}000391$.

Si las dos causas son independientes, la probabilidad de **seguir en servicio** un año de edad $x$ es la de sobrevivir y no renunciar,

$$
p^{(\tau)}_x=(1-q_x)(1-w_x),\qquad {}_tp^{(\tau)}_x=\prod_{j=0}^{t-1}p^{(\tau)}_{x+j}.\tag{19.2}
$$

Para Emilia, ${}_{30}p^{(\tau)}_{35}=0{,}469818$: menos de la mitad llega en servicio a los 65, frente a 0,950008 si solo se muriera. La renuncia pesa mucho más que la muerte, y por eso un plan con mucha rotación cuesta menos por afiliado.

*Diagrama: **Las salidas del plan.** A la izquierda, de cada afiliado que entra a los 35, la fracción que sigue en servicio (46,98 % a los 65), la que renunció (50,34 %) y la que murió (2,68 %). A la derecha, las tasas anuales: el retiro voluntario baja de 8 % a 0 y la mortalidad es mucho menor.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-3))

**Definición 19.2** (valor actual actuarial de los beneficios). El **valor actual actuarial de los beneficios** (VB, *present value of future benefits*) de un afiliado en servicio de edad $x$, que entró a la edad $x_0$ y gana $S_x$, es el valor hoy de la renta de retiro, ponderada por la probabilidad de seguir en servicio hasta los 65:

$$
\mathrm{VB}_x={}_{65-x}p^{(\tau)}_x\;v^{65-x}\;\alpha\,(65-x_0)\,S^F\;\ddot a^{(12)}_{65}.\tag{19.3}
$$

Es un valor actual actuarial más, con tres factores que ya se conocen: la probabilidad de llegar (aquí en servicio), el descuento y la renta. Para Emilia a los 35: $\mathrm{VB}_{35}=499\,612{,}34\times1{,}05^{-30}\times0{,}469818=54\,310{,}47$ dólares. Ese es **el costo de su pensión**, en dólares de hoy. Con la mejora de mortalidad del [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html), la renta de quien se retira en 2058 sube de 13,086955 a 13,884447 años (+6,1 %) y el valor de Emilia, a 57 620,04: el supuesto de longevidad también vale dinero.

## Métodos de costeo: costo normal y pasivo actuarial

Un valor de 54 310,47 no dice cuánto aportar cada año. Para eso hay que decidir **cómo repartir** el costo entre los 30 años de servicio, y cada reparto es un método de costeo. Todos cumplen la misma regla: lo que ya se ha cargado (el pasivo actuarial) más lo que se cargará (el valor actual de los costos normales futuros) debe ser el valor de los beneficios.

**Definición 19.3** (método de costeo). Un **método de costeo** (*actuarial cost method*, *funding method*) asigna a cada año de servicio de un afiliado un **costo normal** $NC_y$ (la parte del costo del año $y$), y define el **pasivo actuarial** $AL_x$ (lo que, según el método, ya se debería tener acumulado a la edad $x$) de modo que, con $\mathrm{VCN}_x=\sum_{y=x}^{64}v^{y-x}\,{}_{y-x}p^{(\tau)}_x\,NC_y$ el valor actual de los costos normales futuros (VCN, *present value of future normal costs*),

$$
\mathrm{VB}_x=AL_x+\mathrm{VCN}_x.\tag{19.4}
$$

Hay dos grandes familias. Los métodos de **beneficio devengado** (*accrued benefit*) reconocen cada año el beneficio que se ganó en ese año; el principal es la unidad de crédito proyectada. Los de **costo nivelado** (*level cost*) reparten el costo total en cuotas parejas, como porcentaje del salario; el principal es la edad de entrada normal. Existen otros (el del agregado, el de crédito de unidad individual), pero estos dos bastan para ver la idea. Un método no cambia cuánto cuesta la pensión: cambia **en qué años** se paga.

*Diagrama: **La valuación de un plan de pensiones.** Datos y supuestos dan el salario final y la pensión; con la probabilidad de seguir en servicio y el descuento, el valor de los beneficios (54 310,47 para Emilia). El método de costeo lo reparte entre pasado y futuro y da pasivo y costo normal; el pasivo se compara con los activos y el déficit se amortiza con una renta cierta.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-4))

## Unidad de crédito proyectada: el beneficio devengado año a año (demostración de la recurrencia del pasivo)

La **unidad de crédito proyectada** (UCP, *projected unit credit*) trata cada año de servicio como la compra de una unidad de beneficio: el año $y$ compra una pensión de $\alpha S^F$ (1,5 % del salario final **proyectado**) que se paga a partir de los 65. El **costo normal** del año es el valor actual de esa unidad, y el **pasivo** es el valor actual de las unidades ya compradas, con $k=x-x_0$ años de servicio:

$$
NC_x={}_{65-x}p^{(\tau)}_x\,v^{65-x}\,\alpha\,S^F\,\ddot a^{(12)}_{65},\qquad AL_x=k\cdot NC_x.\tag{19.5}
$$

Para Emilia a los 35: $NC_{35}=1\,810{,}35$ (= $54\,310{,}47/30$, porque el beneficio total es 30 unidades iguales) y $AL_{35}=0$: no ha servido ni un día. A los 50, con 15 años de servicio y un salario de 56 086,83, $AL_{50}=105\,814{,}28$ y $NC_{50}=7\,054{,}29$.

| Edad | Salario | Pasivo UCP | Costo normal UCP | % del salario |
|---|---|---|---|---|
| 35 | 36 000,00 | 0,00 | 1 810,35 | 5,03 |
| 40 | 41 733,87 | 15 121,83 | 3 024,37 | 7,25 |
| 50 | 56 086,83 | 105 814,28 | 7 054,29 | 12,58 |
| 60 | 75 376,01 | 319 280,90 | 12 771,24 | 16,94 |
| 64 | 84 836,36 | 457 528,29 | 15 776,84 | 18,60 |
| 65 | 87 381,45 | 499 612,34 | — | — |

El costo normal **sube** cada año de 5 % a 19 % del salario porque cada año está más cerca del pago: hay menos tiempo para ganar interés y menos probabilidad de salir antes. El pasivo, año a año, sigue una recurrencia que permite calcularlo sin sumar todo el futuro.

**Teorema 19.4** (recurrencia del pasivo con unidad de crédito proyectada). Para $x=x_0,\dots,64$, con salarios que siguen la escala supuesta,

$$
\bigl(AL_x+NC_x\bigr)(1+i)=p^{(\tau)}_x\;AL_{x+1},\tag{19.6}
$$

y $AL_{65}=\alpha\,(65-x_0)\,S^F\,\ddot a^{(12)}_{65}$, el valor de la pensión completa.

**Demostración · [Teorema 19.4](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#mact19-recurrencia).** Con $t=65-x$ y $m=x-x_0$ años de servicio hoy, $AL_x+NC_x={}_tp^{(\tau)}_x\,v^t\,\alpha S^F\ddot a\,(m+1)$, el valor actual de $m+1$ unidades. A la edad $x+1$ quedan $t-1$ años y $AL_{x+1}={}_{t-1}p^{(\tau)}_{x+1}\,v^{t-1}\,\alpha S^F\ddot a\,(m+1)$: el salario final proyectado es el mismo, porque el salario del año $x$ ya sigue la escala. Como ${}_tp^{(\tau)}_x=p^{(\tau)}_x\,{}_{t-1}p^{(\tau)}_{x+1}$ y $v^t=v\,v^{t-1}$, se obtiene $AL_x+NC_x=p^{(\tau)}_x\,v\,AL_{x+1}$, que es la ecuación [(19.6)](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#eq:mact19-rec). Para $x=65$ no hay descuento ni salidas: $AL_{65}$ es el valor de las 30 unidades. $\blacksquare$

∎

La recurrencia dice que el pasivo de hoy más el beneficio devengado, **con interés**, financia a los que siguen y, de paso, a los que se fueron, porque los que se van antes de los 65 no cobran y su parte se reparte entre los que quedan (por eso se divide entre $p^{(\tau)}_x$). Es la recurrencia de Fackler del [cap. 10](https://aaramirez.github.io/mate-matematica-actuarial/10-reservas-matematicas.html) sin el término de muerte, porque el plan no paga por muerte. Con Emilia a los 50: $(105\,814{,}28+7\,054{,}29)\times1{,}05/0{,}977151=121\,283{,}20=AL_{51}$.

*Diagrama: **La recurrencia del pasivo UCP**, con los números de Emilia a los 50 años: pasivo de hoy 105 814,28, más costo normal 7 054,29, con el interés de un año 118 512,00, dividido entre la probabilidad de seguir en servicio 0,977151 da el pasivo a los 51, 121 283,20.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-5))

La recurrencia da la identidad $\mathrm{VB}_x=AL_x+\mathrm{VCN}_x$ del método.

**Proposición 19.5** (el valor de los beneficios se reparte exactamente). Con la recurrencia [(19.6)](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#eq:mact19-rec), $\mathrm{VB}_x=AL_x+\mathrm{VCN}_x$ para cada edad $x$.

**Demostración · [Proposición 19.5](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#mact19-identidad).** Se multiplica la recurrencia de la edad $y$ por $v^{y-x}\,{}_{y-x}p^{(\tau)}_x$ y se escribe $AL_y+NC_y=v\,p^{(\tau)}_y\,AL_{y+1}$: $v^{y-x}\,{}_{y-x}p^{(\tau)}_x\,NC_y=v^{y+1-x}\,{}_{y+1-x}p^{(\tau)}_x\,AL_{y+1}-v^{y-x}\,{}_{y-x}p^{(\tau)}_x\,AL_y$. Al sumar en $y=x,\dots,64$ los términos se cancelan de a pares (suma telescópica) y queda $\mathrm{VCN}_x=v^{65-x}\,{}_{65-x}p^{(\tau)}_x\,AL_{65}-AL_x$. Pero $v^{65-x}\,{}_{65-x}p^{(\tau)}_x\,AL_{65}$ es el valor actual de la pensión completa, es decir $\mathrm{VB}_x$. $\blacksquare$

∎

## Edad de entrada normal: un costo nivelado como porcentaje del salario

La **edad de entrada normal** (EEN, *entry age normal*) pregunta qué porcentaje constante del salario habría que aportar **desde el primer día** para financiar toda la pensión. Si el afiliado entra a la edad $x_0$:

$$
c=\frac{\mathrm{VB}_{x_0}}{\mathrm{VS}_{x_0}},\qquad \mathrm{VS}_{x}=\sum_{y=x}^{64}v^{y-x}\,{}_{y-x}p^{(\tau)}_x\,S_y,\tag{19.7}
$$

con $\mathrm{VS}$ el valor actual de los salarios futuros en servicio. El costo normal de cada año es $NC_y=c\,S_y$ y el pasivo es lo que falta para el valor de los beneficios: $AL_x=\mathrm{VB}_x-c\,\mathrm{VS}_x$, de modo que la identidad [(19.4)](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#eq:mact19-metodo) vale por construcción. Para Emilia, $\mathrm{VS}_{35}=523\,980{,}65$, $c=54\,310{,}47/523\,980{,}65=10{,}365\,\%$ y el costo normal del primer año es $0{,}10365\times36\,000=3\,731{,}39$, más del doble del de UCP. El porcentaje no depende del salario de entrada, solo de la edad: 6,42 % si entra a los 25, 10,36 % a los 35, 14,04 % a los 45 y 16,74 % a los 55, porque quien entra tarde tiene menos años para pagar su pensión.

**Proposición 19.6** (la edad de entrada cumple la misma recurrencia). Con $AL_x=\mathrm{VB}_x-c\,\mathrm{VS}_x$ y $NC_x=c\,S_x$, vale $(AL_x+NC_x)(1+i)=p^{(\tau)}_x\,AL_{x+1}$, y $AL_x=0$ en la entrada.

**Demostración · [Proposición 19.6](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#mact19-een-rec).** $\mathrm{VB}_x=v^{65-x}\,{}_{65-x}p^{(\tau)}_x\,B\ddot a$ y $\mathrm{VB}_x=v\,p^{(\tau)}_x\,\mathrm{VB}_{x+1}$ (mismo argumento que en la demostración anterior, con todo el beneficio). Por otro lado $\mathrm{VS}_x=S_x+v\,p^{(\tau)}_x\,\mathrm{VS}_{x+1}$ separando el primer término de la suma. Entonces $AL_x+c\,S_x=\mathrm{VB}_x-c\,\mathrm{VS}_x+c\,S_x=v\,p^{(\tau)}_x\bigl(\mathrm{VB}_{x+1}-c\,\mathrm{VS}_{x+1}\bigr)=v\,p^{(\tau)}_x\,AL_{x+1}$. En la entrada, $\mathrm{VS}_{x_0}$ y $c$ se definen para que $AL_{x_0}=\mathrm{VB}_{x_0}-c\,\mathrm{VS}_{x_0}=0$. $\blacksquare$

∎

Como las dos cumplen la recurrencia y terminan en el mismo valor a los 65 (el pasivo es la pensión completa), **el costo de la pensión es uno solo**; los métodos solo cambian el calendario.

*Diagrama: **Los costos normales.** A la izquierda, el de Emilia: con UCP empieza en 1 810 y sube hasta 15 777; con EEN, 10,365 % de un salario que sube, de 3 731 a 8 793. Se cruzan a los 46 años. A la derecha, el costo normal del plan de cien afiliados como porcentaje de la nómina (*payroll*, la suma de los salarios del plan) en los próximos 25 años: sin ingresos nuevos, UCP sube de 11,2 % a 16,7 % y EEN baja de 8,5 % a 7,4 %.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-6))

*Diagrama: **Pasado y futuro, según el método.** Cada par de barras tiene la misma altura total (el valor de los beneficios de Emilia, de 54 310 a los 35 a 473 305 a los 64). Con UCP, la parte devengada, el pasivo, crece desde 0; con EEN, el pasivo es mayor, porque reconoce antes. La parte de arriba es el valor actual de los costos normales futuros.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-7))

Con EEN, el pasivo de Emilia a los 50 años es 141 091,86, frente a 105 814,28 con UCP; a los 64 años, 464 511,86 frente a 457 528,29. Y en cada edad, el valor de los costos futuros completa lo que falta: a los 50, $211\,628{,}57=141\,091{,}86+70\,536{,}71$ con EEN y $=105\,814{,}28+105\,814{,}28$ con UCP.

> **Laboratorio interactivo: Un afiliado de 35 años: mueve su edad y mira el costo normal y el pasivo con unidad de crédito proyectada y con edad de entrada**
>
> Elige la edad de entrada, la edad de hoy y el salario de entrada. El laboratorio dibuja el costo normal y el pasivo de cada edad con los dos métodos, marca la edad de hoy y comprueba que pasivo más valor de los costos futuros es el valor de los beneficios. Al abrirlo muestra a Emilia al entrar: valor de los beneficios 54 310,47, costo normal 1 810,35 con UCP y 3 731,39 con EEN, pasivo 0. ¿A qué edad la UCP supera a la EEN? ¿Qué pasa con el porcentaje de EEN si Emilia entra a los 50?
>
> Pensión = 1,5 % × años de servicio × salario del último año (escala 3 %). Probabilidad de seguir en servicio: (1 − q)(1 − w) por año, con q de la SULT y w el retiro voluntario (8 % a los 25, 1 % a los 55, 0 desde los 55). Renta mensual vitalicia a los 65 con 5 %: 13,086955 años. El valor de los beneficios futuros es el mismo con los dos métodos; lo que cambia es cuánto se llama «pasado».
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-lab-1

## Activos, déficit no financiado y su amortización como una renta cierta

Con el afiliado ya entendido, se valúa el plan completo: **cien afiliados simulados** con semilla 2026, de 25 a 64 años (edad media 44,45), con 14,73 años de servicio medio, salario medio de 50 868 y una nómina de 5 086 800 dólares al año. Los activos del plan son el 80 % del pasivo UCP. El resultado de sumar los cien, con los mismos supuestos que Emilia:

|  | UCP | EEN |
|---|---|---|
| Valor de los beneficios | 19 166 510,64 | 19 166 510,64 |
| Pasivo actuarial | 11 878 781,30 | 14 653 211,30 |
| Valor de los costos futuros | 7 287 729,34 | 4 513 299,34 |
| Costo normal del año | 568 484,71 (11,18 %) | 432 481,32 (8,50 %) |
| Activos | 9 503 025,04 | 9 503 025,04 |
| Déficit | 2 375 756,26 | 5 150 186,26 |
| Razón de financiamiento | 80,00 % | 64,85 % |

El **déficit no financiado** (*unfunded actuarial liability*) es el pasivo menos los activos; la **razón de financiamiento** (*funded ratio*), los activos entre el pasivo. Los mismos activos dan 80 % de cobertura con un método y 65 % con otro, así que el déficit no es un hecho, es **un resultado del método**: una cifra que solo se puede comparar con la misma base.

*Diagrama: **El plan de cien afiliados.** A la izquierda, pasivo, activos y déficit con UCP (11,88 M, 9,50 M y 2,38 M) y con EEN (14,65 M, 9,50 M y 5,15 M). A la derecha, la lectura completa: el valor de los beneficios es 19,17 M con los dos y el costo normal es 11,18 % de la nómina con UCP y 8,50 % con EEN.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-8))

Estas cifras dependen de los supuestos. Bajar la tasa de descuento de 5 % a 4 % sube el pasivo UCP un 21,2 % (de 11,88 M a 14,39 M), porque la renta de retiro se valúa con un descuento menor (su factor pasa de 13,0870 a 14,4126 años) y el tiempo que falta para cobrarla se descuenta menos; subir la escala salarial de 3 % a 5 % lo sube de 11,88 M a 14,19 M.

> **Laboratorio interactivo: Escala salarial y tasa de descuento: muévelas y mira cuánto cambia el pasivo del plan**
>
> Los deslizadores cambian la escala salarial (de 0 a 6 %) y la tasa de descuento (de 3 a 7 %); el laboratorio recalcula el pasivo de los cien afiliados con los dos métodos, con la renta de retiro recalculada con cada tasa, y dibuja el pasivo contra cada supuesto. Al abrirlo muestra los supuestos del plan (3 % y 5 %): pasivo UCP 11 878 781,30 y EEN 14 653 211,30. ¿Cuánto sube el pasivo UCP si el descuento baja un punto? ¿Y si la escala salarial pasa de 3 % a 5 %? ¿Qué supuesto pesa más?
>
> Plan de cien afiliados de Seguros Ejemplo (simulados con semilla 2026). Con cada tasa de descuento se recalcula la renta mensual vitalicia a los 65 (13,0870 años al 5 %). Una tasa de descuento más baja hace que el mismo beneficio futuro valga más hoy; una escala salarial más alta sube el salario final, que es la base del beneficio.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-lab-2

El déficit se paga con aportes extra. La manera usual es una **amortización**: se escoge un plazo de $n$ años y se paga una cuota $c$ al inicio de cada año, de modo que el valor de las cuotas, con el interés técnico, sea el déficit. Es una renta cierta anticipada de [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/09-sistemas-de-amortizacion.html):

$$
D=c\,\ddot a_{\overline{n}|}\quad\Longrightarrow\quad c=\frac{D}{\ddot a_{\overline{n}|}},\qquad \ddot a_{\overline{n}|}=\frac{1-v^n}{d}.\tag{19.8}
$$

Con el déficit UCP de 2 375 756,26 a 10 años, $\ddot a_{\overline{10}|}=8{,}107822$ y la cuota es **293 020,29** al año, el 5,76 % de la nómina; el aporte total del primer año es el costo normal más la cuota, 568 484,71 + 293 020,29 = **861 505,00**, el 16,94 % de la nómina. Con el déficit EEN, 635 212,08 de cuota y 1 067 693,40 de aporte total (20,99 %). El plazo es una decisión de política: a 5 años la cuota UCP es 522 609,35; a 15, 217 986,47; a 20, 181 558,88. Un plazo largo baja el aporte de hoy, pero se paga más intereses en total: con 10 años, 554 446,64.

*Diagrama: **Pagar el déficit.** A la izquierda, el saldo del déficit UCP con cuota nivelada de 293 020 a 10 años: baja de 2,38 M a cero, y cada año el saldo gana 5 %. A la derecha, el aporte total del primer año según el plazo: 21,4 % de la nómina a 5 años, 16,9 % a 10, 15,5 % a 15 y 14,7 % a 20.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-9))

> **Laboratorio interactivo: Amortización del déficit: elige el plazo y mira el aporte extra año a año y el déficit bajar**
>
> Elige el plazo (de 1 a 30 años), el método (UCP o EEN) y si la cuota es nivelada o crece 3 % al año como la nómina. El laboratorio dibuja el aporte de cada año (costo normal más cuota) y el saldo del déficit, y calcula el costo total en intereses. Al abrirlo muestra el plan con déficit UCP a 10 años y cuota nivelada: 293 020,29 al año, aporte de 861 505,00 el primer año. ¿Cuánto más se paga en total si el plazo es de 20 años? ¿Qué pasa con la primera cuota si crece 3 % al año?
>
> El déficit es el pasivo menos los activos. Se amortiza como una renta cierta anticipada: cuota = déficit / ä n| al 5 %. Si la cuota crece 3 % al año, la primera es menor y la última, mayor. Para ver solo el efecto del plazo, el costo normal se deja constante en el de hoy.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-lab-3

Una consecuencia de la ecuación [(19.8)](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#eq:mact19-amort) se ve con la recurrencia del saldo: si el plan cumple todos los supuestos y paga costo normal más cuota, el déficit al final del año es $(D-c)(1+i)$, el saldo que dice la tabla de amortización, y no hay sorpresas. Las sorpresas se llaman ganancias y pérdidas.

### Práctica (en la terminal): Programa en Python la valuación de un plan de beneficio definido con cien afiliados simulados, por unidad de crédito proyectada y por edad de entrada normal

Vas a simular cien afiliados con `np.random.default_rng(2026)`, calcular el valor de los beneficios, el pasivo y el costo normal con los dos métodos, comprobar que pasivo más valor de los costos futuros da lo mismo con los dos y amortizar el déficit a 10 años. Trabaja en la carpeta `actuarial` del [cap. 1](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html), con el entorno activado. Solo repites la activación y la descarga de `act.py`:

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

1. Guarda este programa como `valuacion.py`.

```
# Cap. 19: valuación de un plan de beneficio definido con cien afiliados simulados, por unidad de crédito proyectada y por edad de entrada normal (NumPy)
# Uso: python valuacion.py   (escribe valuacion.png y afiliados.csv)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import act

I, G, TASA, RET = 0.05, 0.03, 0.015, 65          # descuento, escala salarial, 1,5 % por año de servicio, edad de retiro
V = 1 / (1 + I)

def q(x):                                        # muerte en el año de edad x (SULT)
    return float(1 - act.tpx(1, x))

def w(x):                                        # retiro voluntario: 8 % a los 25, baja a 1 % a los 55, 0 desde los 55
    return 0.0 if x >= 55 else 0.08 - 0.07 * (max(x, 25) - 25) / 30

def p_serv(x):                                   # seguir en servicio un año: no morir y no renunciar
    return (1 - q(x)) * (1 - w(x))

def tp(x, t):                                    # seguir en servicio t años
    return float(np.prod([p_serv(x + j) for j in range(t)])) if t > 0 else 1.0

t = np.arange(12 * 60) / 12                      # renta mensual vitalicia a los 65, por 1 al año
AR = float((act.tpx(t, RET) * V ** t).sum() / 12)
print(f"ä(12) a los 65 = {AR:.6f}")

def salario_final(x, s):                         # salario del último año (edad 64) con la escala
    return s * (1 + G) ** (RET - 1 - x)

def vabf(x, ent, s):                             # valor de los beneficios futuros
    return tp(x, RET - x) * V ** (RET - x) * TASA * (RET - ent) * salario_final(x, s) * AR

def pasivo_ucp(x, ent, s):                       # beneficio devengado: años de servicio hasta hoy
    return tp(x, RET - x) * V ** (RET - x) * TASA * (x - ent) * salario_final(x, s) * AR

def costo_ucp(x, ent, s):                        # beneficio que se devenga este año
    return tp(x, RET - x) * V ** (RET - x) * TASA * salario_final(x, s) * AR

def vasal(x, s):                                 # valor actual de los salarios futuros
    return sum(V ** (y - x) * tp(x, y - x) * s * (1 + G) ** (y - x) for y in range(x, RET))

def tasa_een(ent):                               # costo normal EEN: porcentaje del salario desde la entrada
    return vabf(ent, ent, 1.0) / vasal(ent, 1.0)

def pasivo_een(x, ent, s):
    return vabf(x, ent, s) - tasa_een(ent) * vasal(x, s)

# 1. Emilia entra a los 35 con 36 000
x, e, s = 35, 35, 36_000
print(f"Emilia: valor de los beneficios {vabf(x, e, s):,.2f}; costo normal UCP {costo_ucp(x, e, s):,.2f}; "
      f"EEN {tasa_een(e) * s:,.2f} ({tasa_een(e):.4%} del salario)")

# 2. cien afiliados simulados (edad, año de entrada, salario)
rng = np.random.default_rng(2026)
edad = rng.integers(25, 65, size=100)
entrada = np.array([int(rng.integers(22, min(int(a), 40) + 1)) for a in edad])
salario = np.round(24_000 * (1 + G) ** (edad - 22) * np.exp(0.20 * rng.standard_normal(100)) / 100) * 100
pd.DataFrame({"edad": edad, "entrada": entrada, "salario": salario.astype(int)}, index=range(1, 101)).to_csv("afiliados.csv", index_label="id")
print(f"edad media {edad.mean():.2f}; salario medio {salario.mean():,.0f}; nómina {salario.sum():,.0f}")

# 3. valuación del plan
T = pd.DataFrame({"vabf": [vabf(int(a), int(b), c) for a, b, c in zip(edad, entrada, salario)],
                  "al_ucp": [pasivo_ucp(int(a), int(b), c) for a, b, c in zip(edad, entrada, salario)],
                  "nc_ucp": [costo_ucp(int(a), int(b), c) for a, b, c in zip(edad, entrada, salario)],
                  "al_een": [pasivo_een(int(a), int(b), c) for a, b, c in zip(edad, entrada, salario)],
                  "nc_een": [tasa_een(int(b)) * c for b, c in zip(entrada, salario)]})
tot = T.sum()
nomina = salario.sum()
print(f"\nvalor de los beneficios futuros: {tot.vabf:,.2f}")
print(f"UCP: pasivo {tot.al_ucp:,.2f}; costo normal {tot.nc_ucp:,.2f} ({tot.nc_ucp / nomina:.2%} de la nómina)")
print(f"EEN: pasivo {tot.al_een:,.2f}; costo normal {tot.nc_een:,.2f} ({tot.nc_een / nomina:.2%} de la nómina)")

# 4. el valor de los beneficios es el mismo: pasivo + valor actual de los costos normales futuros
def vacf(x, ent, s, costo):
    return sum(V ** (y - x) * tp(x, y - x) * costo(y, ent, s * (1 + G) ** (y - x)) for y in range(x, RET))

vf_ucp = sum(vacf(int(a), int(b), c, costo_ucp) for a, b, c in zip(edad, entrada, salario))
vf_een = sum(vacf(int(a), int(b), c, lambda y, ent, sa: tasa_een(ent) * sa) for a, b, c in zip(edad, entrada, salario))
print(f"\nUCP: pasivo + costos futuros = {tot.al_ucp + vf_ucp:,.2f}")
print(f"EEN: pasivo + costos futuros = {tot.al_een + vf_een:,.2f}")

# 5. activos, déficit y amortización a 10 años
activos = 0.8 * tot.al_ucp
n = 10
renta = (1 - V ** n) / (I / (1 + I))
for nombre, pasivo in (("UCP", tot.al_ucp), ("EEN", tot.al_een)):
    deficit = pasivo - activos
    print(f"\n{nombre}: déficit {deficit:,.2f} (razón de financiamiento {activos / pasivo:.2%}); cuota a {n} años {deficit / renta:,.2f}")

plt.figure(figsize=(7, 4))
orden = np.argsort(edad)
plt.plot(edad[orden], T.al_ucp.values[orden].cumsum() / 1e6, label="UCP (acumulado por edad)")
plt.plot(edad[orden], T.al_een.values[orden].cumsum() / 1e6, label="EEN (acumulado por edad)")
plt.xlabel("edad del afiliado"); plt.ylabel("pasivo acumulado (US$ millones)"); plt.legend(); plt.tight_layout()
plt.savefig("valuacion.png", dpi=130)
plt.show()
```

2. Córrelo:

```
# Windows
python valuacion.py

# macOS y Linux
python3 valuacion.py
```

**Qué observar:** que la renta mensual a los 65 sale 13,086955 y que Emilia tiene un valor de beneficios de 54 310,47, con costo normal 1 810,35 por UCP y 3 731,39 por EEN (10,3650 % del salario); que los cien afiliados tienen edad media 44,45 y una nómina de 5 086 800; que el valor de los beneficios del plan es **19 166 510,64** y que pasivo más valor de los costos futuros da **exactamente ese valor** con los dos métodos, aunque el pasivo es 11 878 781,30 con UCP y 14 653 211,30 con EEN: el costo de la pensión es uno solo y solo cambia cómo se reparte entre pasado y futuro; y que con activos de 9 503 025,04 el déficit es 2 375 756,26 (razón 80,00 %) con UCP y 5 150 186,26 (64,85 %) con EEN, con cuotas a 10 años de 293 020,29 y 635 212,08.

## Ganancias y pérdidas actuariales: separar el efecto de cada supuesto

Los supuestos nunca se cumplen del todo. Un año después de la valuación, el actuario compara **lo esperado con lo que pasó**. Si el plan cumplió todo, el pasivo al final del año es $(AL+NC)(1+i)$ por la recurrencia, los activos son $(A+C)(1+i)$ con $C$ el aporte, y el déficit esperado es el saldo de la tabla de amortización. Cualquier diferencia es una **ganancia o pérdida actuarial** (*actuarial gain or loss*), y se reparte por causa cambiando **un supuesto a la vez**, en orden: la mortalidad (más o menos gente llega a los 65), los salarios (el salario final real distinto del proyectado) y los activos (rendimiento distinto del 5 %).

Con el plan de cien afiliados, aportes de 861 505,00 a inicio de año y déficit UCP a 10 años, lo esperado al final del año es un pasivo de 13 069 629,31, activos de 10 882 756,54 y un déficit de **2 186 872,77**. Cada supuesto, por separado, da:

| Si pasa esto | Efecto en el déficit |
|---|---|
| Mortalidad 1,2 veces la esperada | ganancia de 6 848,72 |
| Salarios suben 5 % en vez de 3 % | pérdida de 253 779,21 |
| Rendimiento de 2 % en vez de 5 % | pérdida de 310 935,90 |
| Rendimiento de 8 % | ganancia de 310 935,90 |

La mortalidad es una **ganancia** porque en este plan quien muere antes de los 65 no cobra: el patrocinador deja de deber. En una renta ya pagada, la longevidad es una pérdida (el [cap. 16](https://aaramirez.github.io/mate-matematica-actuarial/16-proyeccion-de-mortalidad.html)). Los salarios y el rendimiento pesan entre 37 y 45 veces más que la mortalidad en un año.

*Diagrama: **Cascada de un mal año**: mortalidad 0,8 veces la esperada, salarios +5 % y rendimiento de 2 %. El déficit esperado de 2 186 872,77 pasa a 2 758 569,58: la mortalidad aporta una pérdida de 6 848,72, los salarios 253 912,19 y los activos 310 935,90, para un total de 571 696,81.* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-diagrama-10))

> **Laboratorio interactivo: Análisis de ganancias y pérdidas: cambia la mortalidad, los salarios y el rendimiento del año y mira de dónde salió la diferencia**
>
> Tres deslizadores cambian la mortalidad real (0,5 a 1,5 veces la esperada), el aumento de salarios (0 a 8 %) y el rendimiento de los activos (−5 % a 12 %). El laboratorio calcula el déficit real al final del año y lo descompone en el efecto de cada fuente, con barras de pérdida y de ganancia. Al abrirlo muestra un año que cumple los supuestos: ninguna ganancia ni pérdida y déficit de 2 186 872,77. ¿Qué rendimiento anula una pérdida de salarios de 253 779,21? ¿Cuánto pesa la mortalidad comparada con las otras dos?
>
> Un año del plan con el pasivo UCP: se aporta al inicio el costo normal más la cuota del déficit a 10 años. Pérdida o ganancia de cada fuente = diferencia entre lo real y lo esperado, calculada cambiando un supuesto a la vez en este orden: mortalidad, salarios, activos. Quien muere antes de los 65 no cobra: una mortalidad más alta es una ganancia.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-lab-4

Hay una cuarta fuente, que no es un supuesto sino la **composición del grupo**. El método de unidad de crédito promete un costo que depende de la edad media de los afiliados. Si en un plan cerrado, sin gente joven que entre, nadie reemplaza a quienes se retiran, el costo normal como porcentaje de la nómina sube año tras año: 11,18 % hoy, 12,73 % en 5 años, 14,07 % en 10 y 16,68 % en 25, mientras que el de edad de entrada va de 8,50 % a 8,34 % en 10 años y a 7,42 % en 25. Con tres ingresos nuevos por año a los 25 años, el UCP sube más despacio, hasta un máximo de 12,35 % hacia el año 13, y luego baja. Un plan que **envejece** ve subir el costo del método devengado sin que ningún supuesto falle, y por eso un directivo que mira solo el costo del año puede llevarse una sorpresa que el método nivelado habría avisado desde el principio.

> **Laboratorio interactivo: Contraejemplo: con una población que envejece, mira el costo de unidad de crédito subir año tras año mientras el de edad de entrada se queda**
>
> Antes de ver nada, elige qué crees que pasará con el costo normal de cada método dentro de 10 años si no entra nadie al plan; luego pulsa «Comprobar». El laboratorio proyecta la esperanza de los cien afiliados, con retiro a los 65, y dibuja el costo normal de los dos métodos como porcentaje de la nómina y la edad media de los activos; puedes agregar ingresos nuevos de 25 años. Con cero ingresos y 10 años, UCP sube de 11,18 % a 14,07 % y EEN baja de 8,50 % a 8,34 %. ¿Cuántos ingresos nuevos al año hacen falta para que el costo UCP del año 10 no pase del de hoy?
>
> Proyección de la esperanza matemática de los cien afiliados: en cada año se quedan los que sobreviven y no renuncian, los que cumplen 65 se retiran (dejan de generar costo normal) y los salarios crecen 3 %. Los ingresos nuevos entran a los 25 años con 24 000 (hoy; crece 3 % al año). Los supuestos no cambian: lo único que cambia es quién queda en el plan.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#19-lab-5

> **En la práctica.** **Dónde vive esto.** La valuación anual de un plan de beneficio definido la hace un actuario con un sistema que carga el censo de afiliados (edad, entrada, salario, estado), los supuestos (tabla de mortalidad, escala salarial, tasa de descuento, tablas de retiro y renuncia) y el método de costeo, y entrega el costo normal, el pasivo, las ganancias y pérdidas y las proyecciones a 20 o 30 años. Los hacen las plataformas de modelación actuarial de las aseguradoras y las firmas de consultoría de pensiones, y los reportes siguen las normas profesionales (por ejemplo, la ASOP (*Actuarial Standard of Practice*, norma de práctica actuarial) n.º 4, de la *Actuarial Standards Board* de Estados Unidos) y contables (la NIC 19). En cada cierre, el director financiero de la empresa recibe el costo normal y el déficit, y el comité del plan decide el plazo de amortización.

## Ejercicios

**Ejercicio 19.1** ★☆☆. Calcula el salario final y la pensión anual y mensual de un afiliado que entra a los 35 con 36 000 y trabaja hasta los 65, con escala de 3 %.

**Pista.** El salario final es el de los 64 años: $36\,000\times1{,}03^{29}$. La pensión es 1,5 % por 30 años de ese salario.

**Solución.** $S^F=36\,000\times1{,}03^{29}=84\,836{,}36$. $B=0{,}015\times30\times84\,836{,}36=38\,176{,}36$ al año, es decir 3 181,36 al mes: 45 % del salario final.

**Ejercicio 19.2** ★☆☆. La renta de retiro vale 499 612,34 a los 65, $v^{30}=0{,}231377$ y ${}_{30}p^{(\tau)}_{35}=0{,}469818$. Calcula el valor de los beneficios de Emilia a los 35 y compáralo con el costo normal UCP del primer año, 1 810,35.

**Pista.** Multiplica los tres factores y divide entre 30 años de servicio.

**Solución.** $499\,612{,}34\times0{,}231377\times0{,}469818\approx54\,310{,}5$ (con más decimales, 54 310,47). Dividido entre 30 da 1 810,35: el costo normal UCP de la entrada es una treintava parte del valor de los beneficios.

**Ejercicio 19.3** ★☆☆. Comprueba la recurrencia del pasivo UCP de Emilia a los 50 años: $AL_{50}=105\,814{,}28$, $NC_{50}=7\,054{,}29$, $p^{(\tau)}_{50}=0{,}977151$. Calcula $AL_{51}$.

**Pista.** $AL_{51}=(AL_{50}+NC_{50})(1+i)/p^{(\tau)}_{50}$.

**Solución.** $(105\,814{,}28+7\,054{,}29)=112\,868{,}57$; por 1,05 da 118 512,00; dividido entre 0,977151 es 121 283,20.

**Ejercicio 19.4** ★★☆. Demuestra que en la edad de entrada el costo normal UCP es $\mathrm{VB}_{x_0}/(65-x_0)$, y verifícalo con Emilia.

**Pista.** El beneficio total es $65-x_0$ unidades iguales de $\alpha S^F$.

**Solución.** En la entrada, $\mathrm{VB}_{x_0}={}_{65-x_0}p\,v^{65-x_0}\alpha(65-x_0)S^F\ddot a=(65-x_0)\,NC_{x_0}$ por la ecuación [(19.5)](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html#eq:mact19-ucp). Con Emilia, $54\,310{,}47/30=1\,810{,}35$. $\blacksquare$

**Ejercicio 19.5** ★★☆. Con $\mathrm{VS}_{35}=523\,980{,}65$ calcula el porcentaje EEN de Emilia y su costo normal de los primeros dos años (salarios 36 000 y 37 080). ¿Cuánto es el costo del primer año con UCP como porcentaje de ese costo?

**Pista.** $c=\mathrm{VB}_{35}/\mathrm{VS}_{35}$ y $NC_y=c\,S_y$.

**Solución.** $c=54\,310{,}47/523\,980{,}65=10{,}365\,\%$. Costo normal: $0{,}10365\times36\,000=3\,731{,}39$ y $0{,}10365\times37\,080=3\,843{,}33$. El de UCP, 1 810,35, es el 48,5 % del de EEN el primer año.

**Ejercicio 19.6** ★★☆. Un déficit de 2 375 756,26 se amortiza en 10 cuotas anuales niveladas al inicio de cada año, al 5 %. Calcula la cuota, el total de intereses pagados y el saldo al inicio del año 2.

**Pista.** $\ddot a_{\overline{10}|}=(1-v^{10})/d=8{,}107822$. El saldo del año 2 es $(D-c)(1+i)$.

**Solución.** $c=2\,375\,756{,}26/8{,}107822=293\,020{,}29$. Total pagado $2\,930\,202{,}90$, intereses $554\,446{,}64$. Saldo: $(2\,375\,756{,}26-293\,020{,}29)\times1{,}05=2\,186\,872{,}77$, el déficit esperado del capítulo.

**Ejercicio 19.7** ★★★. Demuestra que, si se cumplen todos los supuestos y el plan aporta el costo normal más la cuota de amortización a inicio de año, el déficit al final del año es $(D-c)(1+i)$.

**Pista.** Resta el pasivo esperado, $(AL+NC)(1+i)$, de los activos, $(A+NC+c)(1+i)$.

**Solución.** $AL_1-A_1=(AL+NC)(1+i)-(A+NC+c)(1+i)=(AL-A-c)(1+i)=(D-c)(1+i)$, con $D=AL-A$. El costo normal se cancela: el plan financia cada año su devengado y deja el déficit a la amortización. $\blacksquare$

**Ejercicio 19.8** ★★☆. Con el plan de cien afiliados, el pasivo UCP al 5 % es 11 878 781,30 y con 4 % es 14 394 275,23. ¿Cuánto sube, en porcentaje? Explica por qué sube más de lo que bajó el 1 % del descuento.

**Pista.** Piensa en la renta de retiro y en los años que faltan hasta los 65.

**Solución.** $14\,394\,275{,}23/11\,878\,781{,}30-1=21{,}2\,\%$. El pasivo es el valor de una renta de unos 13 años, que llega entre 1 y 40 años después: el factor de descuento afecta a la renta ($\ddot a^{(12)}_{65}$ pasa de 13,0870 a 14,4126) y al tiempo que falta hasta los 65. Las dos cosas se multiplican.

**Ejercicio 19.9** ★★★. Demuestra que el porcentaje EEN $c$ de un afiliado no depende de su salario de entrada, y que por eso el costo normal EEN de un grupo es $\sum c_j S_j$, un promedio de los $c_j$ ponderado por salarios.

**Pista.** Mira cómo entra el salario $S_{x_0}$ en $\mathrm{VB}_{x_0}$ y en $\mathrm{VS}_{x_0}$.

**Solución.** Por la fórmula del beneficio, $\mathrm{VB}_{x_0}$ es proporcional a $S^F=S_{x_0}(1+g)^{64-x_0}$, luego a $S_{x_0}$; $\mathrm{VS}_{x_0}=\sum v^{y-x_0}\,{}_{y-x_0}p^{(\tau)}\,S_{x_0}(1+g)^{y-x_0}$ también es proporcional a $S_{x_0}$. El cociente $c$ no depende de él. Con $c_j$ de cada afiliado, el costo normal del grupo es $\sum_jc_jS_j=\bigl(\sum_jS_j\bigr)\cdot\bar c$ con $\bar c=\sum_jc_jS_j/\sum_jS_j$. $\blacksquare$

## Con la IA

### Prompt para la IA: Revisa la valuación de mi plan de pensiones

```
Te paso la fórmula del beneficio, los supuestos (tabla de mortalidad, escala salarial, tasa de descuento, retiro voluntario), el método de costeo y mis cifras: valor de los beneficios, pasivo, costo normal y déficit. Dime, en orden: si usé como salario el del último año y proyectado hasta el retiro; si la probabilidad de seguir en servicio multiplica sobrevivir y no renunciar; si pasivo más valor de los costos futuros da el valor de los beneficios; si la recurrencia del pasivo se cumple en dos edades; y si la cuota del déficit usa una renta anticipada. Si falta un dato, dime cuál.
```

### Prompt para la IA: Explícame por qué dos métodos dan pasivos distintos con una analogía

```
Con un plan de beneficio definido, el valor de los beneficios de un afiliado es 54 310,47 a los 35 años. Con unidad de crédito proyectada su pasivo a los 50 años es 105 814,28 y con edad de entrada normal es 141 091,86. Explícame en tres líneas, sin fórmulas, por qué el costo de la pensión es el mismo y los pasivos no. Termina con una pregunta para que yo compruebe si entendí.
```

## La idea clave

Un plan de **beneficio definido** promete la pensión (aquí 1,5 % del salario final por año de servicio, a los 65, con renta mensual) y el patrocinador carga los riesgos; su costo se estima con el **valor actual de los beneficios**, $\mathrm{VB}_x={}_{65-x}p^{(\tau)}_x\,v^{65-x}\,B\,\ddot a^{(12)}_{65}$, con la probabilidad de seguir en servicio $(1-q)(1-w)$ (para Emilia, 0,469818 y 54 310,47). Un **método de costeo** lo reparte entre pasado y futuro con $\mathrm{VB}_x=AL_x+\mathrm{VCN}_x$: la **unidad de crédito proyectada** devenga cada año una unidad (costo creciente, de 1 810 a 15 777 para Emilia, y recurrencia $(AL+NC)(1+i)=p^{(\tau)}AL_{x+1}$) y la **edad de entrada normal** nivela un porcentaje del salario (10,365 %, con pasivo mayor). En el plan de cien afiliados el valor de los beneficios es 19 166 510,64 con los dos; el pasivo, 11,88 M o 14,65 M; el déficit con activos de 9,50 M, 2,38 M o 5,15 M, que se amortiza como una renta cierta (293 020,29 al año a 10 años). Cada año, lo esperado se compara con lo real y se reparte la diferencia entre mortalidad, salarios y rendimiento; un plan que envejece ve subir el costo devengado sin que ningún supuesto falle.

*El costo de una pensión es uno solo; los métodos de costeo solo deciden en qué años se paga.*

## Pruébate

### Pruébate

- **¿Quién carga el riesgo de inversión en un plan BD y en uno CD?**
  Respuesta: En el BD, el patrocinador; en el CD, el afiliado.
- **¿Por qué se multiplican $(1-q)(1-w)$ para seguir en servicio?**
  Respuesta: Porque hay que sobrevivir y no renunciar; si las dos causas son independientes, las probabilidades de no salir por cada una se multiplican.
- **¿Qué es el costo normal y qué es el pasivo actuarial?**
  Respuesta: El costo normal es lo que se asigna al año; el pasivo, lo que según el método ya debería estar acumulado.
- **¿Qué dice la identidad $\mathrm{VB}=AL+\mathrm{VCN}$?**
  Respuesta: Que el valor de los beneficios es el pasivo más el valor de los costos normales futuros, con cualquier método.
- **¿Por qué sube el costo normal UCP cada año?**
  Respuesta: Porque cada año está más cerca del pago y hay menos tiempo y menos salidas que lo abaraten.
- **¿Por qué el costo EEN es un porcentaje fijo del salario?**
  Respuesta: Porque se calcula para toda la carrera desde la entrada: $c=\mathrm{VB}/\mathrm{VS}$ nivela el costo.
- **¿Qué es el déficit y cómo se amortiza?**
  Respuesta: El pasivo menos los activos; con una renta cierta anticipada de $n$ años, con cuota $c=D/\ddot a_{\overline{n}|}$.
- **¿Por qué la mortalidad alta es una ganancia en este plan?**
  Respuesta: Porque quien muere antes de los 65 no cobra, y el patrocinador deja de deber esa pensión.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el método del agregado (*aggregate cost*) y en qué se diferencia de la edad de entrada normal?
   Pista: busca «aggregate cost method pension actuarial».
2. ¿Cómo se valúa un plan de balance en efectivo (*cash balance*) y qué riesgo conserva el patrocinador?
   Pista: busca «cash balance plan hybrid pension».
3. ¿Cómo se fija la tasa de descuento de una obligación por pensiones en los estados financieros?
   Pista: busca «IAS 19 discount rate high quality corporate bonds».
4. ¿Qué pasa con la fórmula del beneficio si la pensión se indexa a la inflación cada año?
   Pista: busca «cost of living adjustment pension valuation».
5. ¿Qué es un fondo de garantía de pensiones y qué cubre si un plan quiebra?
   Pista: busca «pension benefit guaranty corporation».

## Para saber más

### Para saber más

- [Pension](https://en.wikipedia.org/wiki/Pension) · qué es una pensión y los tipos de plan, en inglés
- [Defined benefit pension plan](https://en.wikipedia.org/wiki/Defined_benefit_pension_plan) · el plan de beneficio definido, en inglés
- [Defined contribution plan](https://en.wikipedia.org/wiki/Defined_contribution_plan) · el plan de contribución definida, en inglés
- [Actuarial present value](https://en.wikipedia.org/wiki/Actuarial_present_value) · el valor actual actuarial, en inglés
- [IAS 19 Employee Benefits](https://www.ifrs.org/issued-standards/list-of-standards/ias-19-employee-benefits/) · la norma contable que exige la unidad de crédito proyectada, en inglés
- [Actuarial Standards Board: ASOP 4](https://www.actuarialstandardsboard.org/asops/measuring-pension-obligations-and-determining-pension-plan-costs-or-contributions/) · la norma profesional de Estados Unidos para medir obligaciones y costos de pensiones, en inglés
- [Anderson: Pension Mathematics for Actuaries](https://openlibrary.org/works/OL3100581W) · el texto clásico de los métodos de costeo
- [Winklevoss: Pension Mathematics with Numerical Illustrations](https://pensionresearchcouncil.wharton.upenn.edu/publications/books/pension-mathematics-with-numerical-illustrations-second-edition/) · University of Pennsylvania Press: la matemática de las pensiones con ejemplos numéricos
- [Bowers y otros: Actuarial Mathematics](https://openlibrary.org/works/OL19618854W) · Society of Actuaries: los planes de pensiones como una aplicación de los decrementos múltiples
