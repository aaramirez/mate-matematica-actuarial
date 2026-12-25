---
titulo: "Naturaleza y método de la demografía: fuentes y composición de la población"
curso: "Matemática actuarial"
posicion: "Capítulo 01 de 21"
url: https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Naturaleza y método de la demografía: fuentes y composición de la población

*Un seguro de vida se calcula sobre personas, y antes hay que saber cuántas son y de qué edad. El país del curso (ficticio) tenía 20 000 000 de habitantes el 1 de enero de 2020, con una edad media de 36,86 años; en 1970 era de 24,41. El capítulo explica qué cuenta el demógrafo como población, de qué fuentes salen las cifras (censos, estadísticas vitales, encuestas y registros), cómo se lee una pirámide, por qué la media y la mediana de la edad no dicen lo mismo, cómo el índice de Whipple (156,0 en el censo declarado, 100,1 con las edades verdaderas) delata que la gente redondea su edad, qué dicen el estado conyugal, la educación y el trabajo, y cómo Malthus y la transición demográfica explican la forma de las pirámides.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html.

El material de Matemática está en proceso de curado: puede tener errores.

Una aseguradora promete pagar cuando muera una persona, y el precio depende de cuántas personas de cada edad hay y de cuántas mueren cada año. Esa información la producen los censos, los registros civiles y las encuestas. Este capítulo define qué es una población, de dónde sale el dato, cómo se describe su estructura y qué errores trae. Los capítulos [2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html) y [3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html) miden y proyectan su cambio, y desde el [4](https://aaramirez.github.io/mate-matematica-actuarial/04-funcion-de-supervivencia.html) el curso pasa a la duración de una vida.

Todo lo que se calcula aquí sale de un país inventado: tres regiones (Norte, Centro con La Capital y Sur), moneda el peso y **20 000 000 de habitantes el 1 de enero de 2020**. Sus tablas se simularon año a año de 1950 a 2024 y se publican con el curso; es el país de «Análisis multivariante», «Series de tiempo» y «Econometría». Salvo la práctica, que usa datos reales de las Naciones Unidas, ninguna cifra es real.

**Observación 1.1** (El caso de Emilia). Emilia Tobar, la diseñadora de «Matemática financiera», cumplirá 35 años el 1 de marzo de 2028 y entrará ese día al equipo de diseño de canales digitales de Seguros Ejemplo. Nació en 1993: en el censo de 2020 era una de las 283 644 personas de 26 años cumplidos (143 977 hombres y 139 667 mujeres). Su pareja, Esteban Lugo, tenía 29. Los dos están en el grupo de 25 a 29 años, con 1 425 138 personas (7,13 % del país). En las partes 1 y 2 el protagonista es el país; Emilia pone la pregunta del curso: ¿cuánto vivirá una persona como ella?

## Concepto estadístico y concepto demográfico de población

> **Imagínalo así.** Una bañera. Lo que hay en ella a las ocho de la noche es una **existencia**: tantos litros. Lo que entra por la llave y sale por el desagüe en una hora es un **flujo**. El nivel es una foto y la llave es una película. Una población es una bañera de personas: nacen (entran por la llave), mueren (salen por el desagüe), llegan inmigrantes y se van emigrantes.

Para un estadístico, una **población** (*population*) es el conjunto de elementos sobre los que se concluye: tornillos o pólizas. Para un demógrafo es algo más estricto: un conjunto de personas definido por un **territorio** y un **momento**, que se **renueva** por nacimientos, defunciones y migración. Las mismas personas en otra fecha son otra población.

**Definición 1.2** (población como existencia y como flujos). La **existencia** (*stock*) de una población es el número de personas que la forman en un instante fijo, por ejemplo el 1 de enero de 2020. Los **flujos** (*flows*) son los hechos de un período que la cambian: **nacimientos** e **inmigrantes** (entran), **defunciones** y **emigrantes** (salen). Una población **cerrada** (*closed population*) no tiene migración; una **abierta** (*open population*) sí.

Falta decir a quién se cuenta. La **población de hecho** (*de facto population*) es la presente en el lugar la noche del censo; la **de derecho** (*de jure population*) es la que reside allí habitualmente, esté o no de viaje. Un turista en un hotel cuenta en la de hecho, y un residente de viaje, en la de derecho. Casi todos los censos modernos cuentan a los residentes habituales (figura siguiente).

*Diagrama: La población como existencia que cambia con los flujos, y la diferencia entre la población de hecho y la de derecho* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-1))

En 2020 entraron 260 880 nacimientos, salieron 127 237 defunciones y el saldo migratorio fue de −17 456: la población pasó de 20 000 000 a 20 116 187 personas entre el 1 de enero de 2020 y el de 2021. Esa suma, la **ecuación compensadora** (*balancing equation*), es el tema del [cap. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html).

### El tiempo y la edad: cohorte y período

Una persona tiene una fecha de nacimiento $b$, una edad $a$ y una fecha de observación $t$, ligadas por $a=t-b$. Una **cohorte** o generación (*cohort*) son las personas nacidas en el mismo año: las 289 769 personas de 30 años cumplidos al 1 de enero de 2020 son la cohorte de 1989, y un año después son 288 882 con 31 años. Las 887 que faltan son las defunciones de esa generación más la emigración neta. Las tasas por edad pueden calcularse por **cohorte** (se sigue a una generación, y hay que esperarla) o por **período** (se corta un año de calendario y se mira a todas las edades). Edad, tiempo y cohorte se dibujan juntos en el **diagrama de Lexis** (*Lexis diagram*), que el [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html) presenta con sus triángulos cuando construye las tablas de mortalidad de período.

## Fuentes: censos, estadísticas vitales, encuestas y registros administrativos

Cuatro fuentes alimentan el trabajo del demógrafo y del actuario (figura siguiente); cada una cubre lo que a otra le falta.

*Diagrama: Cuadro de las cuatro fuentes de datos demográficos: qué mide cada una, cada cuánto, a quiénes cubre, para qué sirve y su punto débil* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-3))

El **censo de población** (*population census*) es el recuento de todas las personas de un territorio en una fecha. Según las Naciones Unidas tiene cuatro rasgos: es **individual** (se cuenta a cada persona), **universal** (todo el territorio y todos), **simultáneo** (todos a la misma fecha, el **día de referencia**) y **periódico** (en general cada diez años). Da la existencia: cuántos hay, de qué edad y sexo, dónde. Es caro y lento (la figura de abajo muestra sus etapas), pero es la base de las tasas.

*Diagrama: El censo de la planeación a la publicación: cartografía, cuestionario, personal, empadronamiento, crítica y captura, evaluación y publicación* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-2))

Un censo **omite** a algunas personas (niños pequeños, hombres jóvenes, zonas de difícil acceso) y duplica a otras. Por eso se hace una **encuesta posterior** (*post-enumeration survey*) para estimar la omisión y ajustar. Los resultados salen en **tabulados** y **microdatos** (*microdata*) anonimizados.

Las **estadísticas vitales** (*vital statistics*) cuentan los **hechos vitales** (*vital events*): nacimientos, defunciones, matrimonios, a medida que se inscriben en el **registro civil** (*civil registration*). Dan los flujos. Su problema es el **subregistro** (*under-registration*) y el registro tardío. Un actuario las usa como numerador de las tasas de mortalidad; el denominador sale del censo.

Las **encuestas de hogares** (*household surveys*) preguntan a una **muestra** de unos miles de hogares y generalizan al país. Se hacen cada mes o trimestre y dan lo que el censo no alcanza a preguntar con detalle: empleo, ingresos, salud. Los **registros administrativos** (*administrative registers*) son los datos que las instituciones guardan para otro fin: matrículas escolares, afiliados a la seguridad social, impuestos. Ya existen y se actualizan; pero solo cubren a quienes usan el servicio y cambian con la norma.

La tecnología cambió cómo se obtiene cada una: varios países hacen el censo con cuestionarios en línea y los nórdicos lo reemplazaron por un **censo basado en registros** (*register-based census*), que cruza registros administrativos sin visitar hogares. Las proyecciones de las Naciones Unidas (*World Population Prospects*, WPP) y la HMD (*Human Mortality Database*), gratuita con registro de usuario, son la referencia pública para comparar países.

> **En la práctica.** **Dónde vive esto.** Los institutos de estadística publican censos y proyecciones en portales de datos abiertos. En Python, `pandas` lee estos archivos CSV (valores separados por comas); en R hay `DemoTools` y `demography`. Los **expuestos al riesgo** (*exposure*) de una cartera, que se estudian en el [cap. 15](https://aaramirez.github.io/mate-matematica-actuarial/15-graduacion-de-tasas.html), son la versión de la aseguradora del denominador del censo: cuántas personas-año estuvieron cubiertas.

## Edad y sexo: la pirámide de población, edad media y mediana, índice de masculinidad

Edad y sexo estructuran casi todo en demografía y en seguros. La edad se mide en **años cumplidos** (*completed age*): quien tiene 26 años cumplidos tiene entre 26 y 27 exactos. Se agrupa de 5 en 5 (0-4, …, 95-99, «100 y más») y se dibuja en una **pirámide de población** (*population pyramid*): una barra por grupo, con los hombres a la izquierda y las mujeres a la derecha. Lo que se lee es la **forma**.

*Diagrama: Tres pirámides del país del curso en porcentaje de la población total: 1970, 2000 y 2020* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-5))

Las tres pirámides de arriba muestran el país en tres fechas. En 1970, con edad media de 24,41 años, la base es ancha y la cima angosta: nacían muchos niños y pocos llegaban a viejos; el 41,9 % de la población tenía menos de 15 años y el 4,8 % tenía 65 o más. En 2000 la base ya se angosta. En 2020, con 36,86 años de edad media, parece un barril: los menores de 15 son el 20,1 % y los de 65 y más el 11,8 %. Cada barra es una generación, y sus nacimientos y muertes dejan huella en la siguiente.

> **Laboratorio interactivo: Pirámide de población animada: mueve el año y mira la base angostarse y la cima ensancharse**
>
> Recorres la población del país al 1 de enero de 1950 a 2020 (cada 5 años) y 2024, con el contorno de otro año encima y, al lado, la curva de los menores de 15 y de los de 65 y más. Antes de empezar, apuesta en qué año los de 65 y más pasan del 10 %. ¿Cuándo se cruzan las dos curvas?
>
> País del curso (ficticio), población al 1 de enero por grupo quinquenal, de 1950 a 2020 cada 5 años y 2024. Cada barra es el porcentaje de toda la población: la base angosta de 2020 frente a la de 1970 es la caída de la fecundidad (cap. 2). Pulsa «Reproducir» para recorrer los años.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-lab-1

Tres cocientes resumen una pirámide. La **relación de dependencia** (*dependency ratio*) compara las edades en que se suele depender de otros con las edades de trabajar: $(P_{0\text{-}14}+P_{65+})/P_{15\text{-}64}$, por cien. En 2020 vale 46,70: por cada 100 personas de 15 a 64 años hay 29,42 menores de 15 y 17,28 de 65 y más. En 1970 era 87,65, casi toda de niños (78,56 frente a 9,10 de viejos). Hoy pesa más la de viejos, la que importa a un sistema de pensiones. El tercer cociente es la **relación de masculinidad** (*sex ratio*), hombres por cada 100 mujeres: 98,63 en 2020.

**Ejemplo 1.3** (la masculinidad cambia con la edad). Al nacer hay 104,82 hombres por cada 100 mujeres, cerca del 105 de casi todas las poblaciones humanas. De 15 a 39 años baja a 102,92; de 40 a 64, a 98,81; de 65 a 79, a 85,11; a los 80 y más, a 57,81, y a los 100 quedan 12,40. No nacen menos hombres: mueren antes. Por eso las tablas de mortalidad se hacen por sexo.

Dos números resumen la edad de toda la población. La **edad media** (*mean age*) es el promedio de las edades; la **mediana** (*median age*) deja a la mitad por debajo y a la otra mitad por encima. Con $P_x$ personas de $x$ años cumplidos, y tomando $x+\tfrac12$ como su edad exacta promedio,

$$
\bar a=\frac{\sum_{x}\bigl(x+\tfrac12\bigr)P_x}{\sum_xP_x}.\tag{1.1}
$$

La mediana $M$ es la edad donde la proporción acumulada llega a $\tfrac12$. Si solo hay grupos de edad, se interpola dentro del que cruza el 50 %: si empieza en $L$, tiene ancho $w$ y $f$ personas, y antes de él hay $F$ de un total $N$,

$$
M=L+\frac{N/2-F}{f}\,w.\tag{1.2}
$$

Es una recta: las $f$ personas se suponen repartidas parejo en el ancho $w$. En el país, la edad media pasó de 24,41 en 1970 a 36,86 en 2020 y 38,10 en 2024; la mediana, de 18,75 a 36,04 y 37,64. En 1970 la media superaba a la mediana en 5,66 años; en 2020, en 0,82.

*Diagrama: La distribución por edad simple en 1970 y en 2020, con la mediana y la media: la media queda arriba de la mediana cuando hay una cola larga de edades altas* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-6))

La media es el centro de gravedad y la mediana el punto medio, y cada una es la mejor para un tipo de error.

**Proposición 1.4** (la media y la mediana como resúmenes óptimos). Sean $a_1,\dots,a_n$ las edades de $n$ personas. La media $\bar a$ minimiza $\sum(a_i-c)^2$, y cualquier mediana minimiza $\sum|a_i-c|$.

**Demostración · [Proposición 1.4](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#mact01-media-mediana).** Para la media, $\sum(a_i-c)^2=\sum(a_i-\bar a)^2+n(\bar a-c)^2$, porque el término cruzado $2(\bar a-c)\sum(a_i-\bar a)$ vale cero; el segundo sumando se anula solo si $c=\bar a$. Para la mediana, $g(c)=\sum|a_i-c|$ es lineal por tramos, y su pendiente en $c$ es (número de edades menores que $c$) menos (número de las mayores). Mientras haya menos de la mitad de las edades por debajo de $c$, la pendiente es negativa y $g$ baja al mover $c$ a la derecha; cuando hay más de la mitad por debajo, es positiva. El mínimo está donde cambia el signo: la mediana. $\blacksquare$

∎

> **Laboratorio interactivo: Edad media y mediana: arrastra el tamaño de los grupos de edad y mira moverse las dos medidas y el índice de masculinidad**
>
> Parte del país en 2020: media 36,86, mediana 36,04, masculinidad 98,63. Arrastras las barras de la pirámide (con el ratón o el dedo), o usas el selector, y ves cambiar las tres medidas y la curva acumulada donde cruza el 50 %. Antes de pulsar «Triplicar a los de 80 y más», apuesta cuál de las dos medidas se mueve más.
>
> Arrastra una barra de la pirámide (con el ratón o el dedo) para cambiar el tamaño de ese grupo de edad y sexo, o usa el selector y el deslizador. Cada grupo conserva su forma interna por edades simples (país 2020, ficticio); la media usa edades x + ½ y la mediana se interpola dentro de la edad donde la acumulada cruza el 50 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-lab-2

| año | habitantes | menores de 15 | 65 y más | dependencia | masculinidad | edad media | mediana |
|---|---|---|---|---|---|---|---|
| 1970 | 9 685 529 | 41,9 % | 4,8 % | 87,65 | 96,69 | 24,41 | 18,75 |
| 2020 | 20 000 000 | 20,1 % | 11,8 % | 46,70 | 98,63 | 36,86 | 36,04 |
| 2024 | 20 438 445 | 19,2 % | 13,5 % | 48,38 | 98,60 | 38,10 | 37,64 |

### Práctica (en la terminal): Crea la carpeta de prácticas del curso, instala las bibliotecas y dibuja la pirámide de un país real junto a la del país del curso

Todas las prácticas usan la carpeta `actuarial` y su entorno virtual. Aquí la creas, instalas las bibliotecas, bajas `act.py` con los datos del curso y descargas la población por edad y sexo de las Naciones Unidas (WPP), sin registro. Solo lee y dibuja. **Todo es ficticio, salvo estos datos.** La HMD pide registro gratuito y el curso no depende de ella.

```
# Windows
cd $HOME
mkdir actuarial
cd actuarial
python -m venv .venv
.venv\Scripts\activate

# macOS y Linux
cd ~
mkdir actuarial
cd actuarial
python3 -m venv .venv
source .venv/bin/activate
```

1. Instala las bibliotecas (una sola vez).

```
pip install numpy scipy pandas matplotlib sympy statsmodels scikit-learn
```

2. Descarga el módulo con los datos ficticios del curso. `act.py` lee las tablas del sitio del curso si no están junto a él.

```
# Windows
curl.exe -O https://aaramirez.github.io/mate-matematica-actuarial/datos/act.py

# macOS y Linux
curl -O https://aaramirez.github.io/mate-matematica-actuarial/datos/act.py
```

3. Guarda este programa como `piramide.py`.

```
"""Cap. 1: la pirámide de un país real (World Population Prospects de las Naciones Unidas) frente a la del país del curso.
Uso: python piramide.py   (en la carpeta actuarial, con el entorno activado; escribe piramide.png)"""
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from act import poblacion

PAIS, ANIO = "Colombia", 2023                  # cambia por otro país de la columna Location de la tabla
URL = ("https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/"
       "WPP2024_PopulationByAge5GroupSex_Medium.csv.gz")
ARCHIVO = Path("wpp2024_edad5.csv.gz")

if not ARCHIVO.exists():
    print("Descargando la tabla de las Naciones Unidas (unos 30 MB)...")
    pet = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pet, timeout=180) as r:
        ARCHIVO.write_bytes(r.read())
d = pd.read_csv(ARCHIVO, usecols=["Location", "Time", "AgeGrp", "AgeGrpStart", "PopMale", "PopFemale"])
q = d[(d.Location == PAIS) & (d.Time == ANIO)].sort_values("AgeGrpStart")
h, m = q.PopMale.values * 1000, q.PopFemale.values * 1000        # la tabla viene en miles de personas
etq = q.AgeGrp.tolist()

# el país del curso, 2020: la misma estructura con grupos de 5 años (el último es 100 y más)
p = poblacion()
p = p[p.anio == 2020]
hc = np.array([p[(p.sexo == "hombres") & (p.edad // 5 == g)].poblacion.sum() for g in range(20)] + [p[(p.sexo == "hombres") & (p.edad == 100)].poblacion.sum()], float)
mc = np.array([p[(p.sexo == "mujeres") & (p.edad // 5 == g)].poblacion.sum() for g in range(20)] + [p[(p.sexo == "mujeres") & (p.edad == 100)].poblacion.sum()], float)

def resumen(nombre, h, m):
    t = h.sum() + m.sum()
    marca = np.arange(len(h)) * 5 + 2.5
    media = ((h + m) * marca).sum() / t
    print(f"{nombre}: {t/1e6:.2f} millones; menores de 15 {100*(h[:3].sum()+m[:3].sum())/t:.1f} %; 65 y más {100*(h[13:].sum()+m[13:].sum())/t:.1f} %; "
          f"masculinidad {100*h.sum()/m.sum():.1f}; edad media aproximada {media:.1f}")
    return t

tp, tc = resumen(f"{PAIS} {ANIO}", h, m), resumen("país del curso 2020", hc, mc)

fig, ejes = plt.subplots(1, 2, figsize=(10, 5.4), sharey=True)
for ax, (hh, mm, tot, tit) in zip(ejes, ((h, m, tp, f"{PAIS}, {ANIO} (Naciones Unidas)"), (hc, mc, tc, "País del curso, 2020 (ficticio)"))):
    y = np.arange(len(hh))
    ax.barh(y, -100 * hh / tot, color="#3b5bdb", label="hombres")
    ax.barh(y, 100 * mm / tot, color="#7b3fc4", label="mujeres")
    ax.set_title(tit)
    ax.set_xlim(-9, 9)
    ax.set_xticks(range(-8, 9, 2), [abs(v) for v in range(-8, 9, 2)])
    ax.set_xlabel("% de la población total")
    ax.axvline(0, color="gray", lw=0.8)
ejes[0].set_yticks(range(len(etq)), etq, fontsize=7)
ejes[0].legend(loc="upper left")
plt.tight_layout()
plt.savefig("piramide.png", dpi=120)
plt.show()

# ¿en qué generación se ve la caída de la fecundidad? cada grupo frente al de 25-29 años, el más numeroso
g = (h + m) / tp * 100
k = int(np.argmax(g))
print(f"\nEl grupo más numeroso de {PAIS} es el de {etq[k]} años ({g[k]:.1f} % de la población).")
for i in range(7):
    print(f"  {etq[i]:>6} años: {g[i]:.1f} % de la población ({100*(g[i]/g[k]-1):+.0f} % frente al grupo más numeroso)")
```

4. Córrelo.

```
# Windows
python piramide.py

# macOS y Linux
python3 piramide.py
```

**Qué observar:** que la tabla trae miles de personas (por eso el script multiplica por 1 000); que en Colombia en 2023 los menores de 15 son el 20,6 % y los de 65 y más el 9,4 %, frente al 20,1 % y 11,8 % del país del curso; y que la caída de la fecundidad se lee en la base: el grupo más numeroso es el de 25 a 29 años (8,8 %) y los de 0 a 4 y de 5 a 9 (6,8 % y 6,7 %) son un 23 % y un 24 % menos. Cambia `PAIS` y compara.

## Errores de declaración de edad y cómo se detectan

Quien no recuerda su fecha de nacimiento tiende a decir un número «redondo»: 30 y no 29 o 31. Es la **preferencia por dígitos** (*digit preference*) o **atracción de edades** (*age heaping*): los múltiplos de 5 acumulan más personas de las que les tocan y las edades vecinas quedan huecas. Hay otros errores: adultos mayores que exageran su edad y omisión desigual por edad. Se detectan mirando la pirámide (los dientes de sierra delatan atracción), comparando con otra fuente y calculando un índice.

En el país del curso, el censo de 2020 declaró 429 404 personas de 25 años, pero la población verdadera de esa edad es de 282 431; a los 24 declararon 236 443 y deberían ser 281 480; a los 30, 463 762 contra 289 769 (figura siguiente).

*Diagrama: Población declarada por edad simple en el censo 2020 de 20 a 65 años, con la verdadera encima: las edades terminadas en 0 y 5 sobresalen* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-7))

El índice más usado es el de **Whipple** (*Whipple's index*, del estadístico George Whipple). Toma las 40 edades de 23 a 62 años, suma las ocho terminadas en 0 o 5 (25, 30, …, 60) y compara esa suma con la quinta parte del total. Si $S$ es la población de las ocho edades y $P$ la de las 40,

$$
W=100\cdot\frac{S}{P/5}=500\,\frac{S}{P}.\tag{1.3}
$$

La figura siguiente muestra el cálculo y la escala con que las Naciones Unidas califican los datos: menos de 105, muy precisos; de 105 a 110, relativamente precisos; de 110 a 125, aproximados; de 125 a 175, burdos; más de 175, muy burdos.

*Diagrama: El índice de Whipple en tres pasos y su escala de lectura, con los valores del país del curso: 100,1 verdadero, 156,0 declarado y 500 con atracción total* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-8))

**Proposición 1.5** (el índice de Whipple vale 100 sin atracción y 500 con atracción total). Si la población es la misma en cada una de las 40 edades de 23 a 62 años, $W=100$. Si todas las personas declaran una edad terminada en 0 o en 5, $W=500$. En general, $0\le W\le500$.

**Demostración · [Proposición 1.5](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#mact01-whipple).** Sea $P_a$ la población declarada de edad $a$, $P=\sum_{a=23}^{62}P_a$ y $S=\sum_{a\in\{25,30,\dots,60\}}P_a$. Si $P_a=c$ para toda edad, $P=40c$ y $S=8c$ (en el rango hay cuatro edades terminadas en 0, que son 30, 40, 50 y 60, y cuatro terminadas en 5, que son 25, 35, 45 y 55), de donde $W=500\cdot8c/40c=100$. Si todos declaran una edad terminada en 0 o 5, ninguna persona aparece en las otras 32 edades, así que todas las de las 40 edades están en las ocho: $S=P$ y $W=500$. Como $S$ es una parte de $P$, $0\le S\le P$ y $0\le W\le500$. $\blacksquare$

∎

«Sin atracción» no es lo mismo que «población uniforme»: en el país hay algo más de gente a los 40 años que a los 62, así que con las edades verdaderas el índice da 100,1 y no 100. Con las declaradas da **156,0**, un dato «burdo». La parte de las personas de 23 a 62 años con edad en 0 o 5 es $W/500$: el 31,2 % con la declarada contra el 20,0 % de la verdadera.

El índice mide solo la preferencia por los dígitos 0 y 5: no dice hacia dónde van los errores ni otras preferencias, para lo que existen índices como el de Myers. Y el redondeo casi no mueve la edad media (36,8579 declarada contra 36,8555 verdadera, porque unos suben y otros bajan) pero sí la mediana, que baja de 36,04 a 35,85.

> **Laboratorio interactivo: Índice de Whipple: concentra edades en los números redondos y mira cómo lo detecta**
>
> Con la población verdadera del censo 2020, un deslizador fija qué fracción α de las personas redondea su edad al múltiplo de 5 más cercano, y el laboratorio recalcula las barras y el índice. Puedes pasar a una muestra de 5 000 o de 500 personas (con semilla) y ver el ruido del azar, o ver el censo declarado de verdad. Antes de comprobar, apuesta qué índice da α = 0,25.
>
> Censo 2020 del país (ficticio) por edad simple. Con atracción α, cada persona cuya edad no termina en 0 ni en 5 la declara, con probabilidad α, como el múltiplo de 5 más cercano (1 y 2 bajan, 3 y 4 suben). El índice usa las edades de 23 a 62: W = 500·S/P, con S la población de las ocho edades terminadas en 0 o 5 y P la población de las 40 edades. Con una muestra, el azar usa la semilla indicada.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-lab-3

Con el laboratorio sale un resultado: el índice crece en línea recta con α, $W=W_0+\alpha(500-W_0)$ con $W_0=100{,}1$, y el censo declarado equivale a $\alpha\approx0{,}14$. El ejercicio 7 de este capítulo lo demuestra. Si el dato ya está torcido, se puede **suavizar** (*smoothing*) promediando cada edad con sus vecinas; son métodos de un curso de demografía.

## Estado conyugal, nivel educativo y población económicamente activa

Estas tablas **no** están en los datos del censo ficticio: el capítulo las fija con un script, pequeñas y verosímiles, y las aplica a la población verdadera de 2020 de 15 años y más (7 882 918 hombres y 8 105 785 mujeres).

El **estado conyugal** (*marital status*) clasifica en solteros, en unión (casados o unión libre), separados o divorciados, y viudos. Importa a un seguro porque dos personas unidas son un riesgo conjunto (capítulos [12](https://aaramirez.github.io/mate-matematica-actuarial/12-grupos-de-vidas.html) y [14](https://aaramirez.github.io/mate-matematica-actuarial/14-rentas-reversibles.html)) y porque la viudez origina las rentas reversibles. En el país son solteros el 31,5 % de los hombres y el 25,9 % de las mujeres de 15 años y más; son viudos el 4,1 % y el 14,4 %. A los 70 a 74 años son viudos el 17,5 % de los hombres y el 51,0 % de las mujeres; a los 80 y más, el 43,0 % y el 76,0 %. Hay 1 164 179 viudas por cada 320 527 viudos, 3,63 a uno: ellas viven más y se unen con hombres algo mayores.

*Diagrama: Estado conyugal por grupo de edad, de hombres y mujeres, y tasa de participación en la población económicamente activa por edad* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-9))

Una medida clásica resume el calendario de las uniones: la **edad media a la primera unión** (*singulate mean age at marriage*, SMAM, de Hajnal), con la proporción de solteros por grupo de edad y la hipótesis de que quien no se ha unido a los 50 años ya no lo hará.

**Proposición 1.6** (la edad media a la primera unión (SMAM)). Sea $s_g$ la proporción de solteros en cada uno de los siete grupos de 15-19 a 45-49 años y $s_{50}$ la de los 50 años (el promedio de 45-49 y 50-54). Si todos son solteros antes de los 15, la edad media a la primera unión de quienes se unen antes de los 50 es

$$
\mathrm{SMAM}=\frac{15+5\sum_{g}s_g-50\,s_{50}}{1-s_{50}}.\tag{1.4}
$$

**Demostración · [Proposición 1.6](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#mact01-smam).** Sea $T$ la edad a la primera unión ($T=\infty$ si no hay) y $S(a)=P(T>a)$ la proporción de solteros a la edad $a$. Los años que se pasan solteros antes de los 50 son $\min(T,50)$, con valor esperado $\int_0^{50}S(a)\,da$. Antes de los 15, $S=1$ y aporta 15; cada grupo de 5 años aporta $5\,s_g$ si $s_g$ es el promedio de $S$ en el grupo. Luego $E[\min(T,50)]=15+5\sum_gs_g$. Por otra parte, $E[\min(T,50)]=(1-s_{50})\,E[T\mid T\le50]+50\,s_{50}$: quienes se unen antes de los 50 pasan solteros $E[T\mid T\le50]=\mathrm{SMAM}$ años en promedio, y los que no se unen, 50. Al igualar y despejar sale la fórmula. $\blacksquare$

∎

Con la tabla del país, la SMAM es de **28,58 años** para los hombres y de **25,74** para las mujeres: tres años de diferencia que el seguro de dos vidas tiene en cuenta.

El **nivel educativo** (*educational attainment*) se pregunta desde los 25 años. En el país, el 19,5 % de esas personas tiene educación superior, el 26,2 % media superior, el 25,7 % secundaria, el 17,5 % primaria y el 11,2 % menos que eso. La estructura por edad muestra la expansión educativa (tabla): entre los 25 y 34 años tienen educación superior el 30 % de los hombres y el 35 % de las mujeres; entre los de 65 y más, el 7 % y el 5 %. Importa porque, a igual edad, la mortalidad es menor entre quienes estudiaron más, y quien contrata un seguro suele ser más educado y sano que el promedio: la **selección** del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html).

| edad | sin estudios o primaria incompleta | primaria | secundaria | media superior | superior |
|---|---|---|---|---|---|
| 25-34, hombres | 3 % | 7 % | 25 % | 35 % | 30 % |
| 25-34, mujeres | 2 % | 6 % | 22 % | 35 % | 35 % |
| 65 y más, hombres | 26 % | 33 % | 22 % | 12 % | 7 % |
| 65 y más, mujeres | 32 % | 34 % | 20 % | 9 % | 5 % |

La **población económicamente activa** (PEA, *economically active population*) son las personas en edad de trabajar que tienen empleo (**ocupadas**) o lo buscan (**desocupadas**); el resto son **inactivas** (estudian, cuidan un hogar, están jubiladas). La **PET** (*working-age population*, población en edad de trabajar) son las personas de 15 años y más. Con ellas se arman las tasas

$$
\text{participación}=\frac{\text{PEA}}{\text{PET}},\qquad \text{desocupación}=\frac{\text{desocupadas}}{\text{PEA}},\qquad \text{ocupación}=\frac{\text{ocupadas}}{\text{PET}}.\tag{1.5}
$$

Con las tablas del curso, la PET es de 15 988 703 personas (79,94 % del país), la PEA de 9 873 340 y la participación de **61,75 %**: 76,97 % de los hombres y 46,95 % de las mujeres, que son el 38,55 % de la PEA. Hay 610 177 desocupadas (6,18 % de la PEA). La curva por edad (la figura de arriba) es una colina: llega a 97 % en los hombres y 67 % en las mujeres entre los 35 y 44 años, y cae desde los 55 por el retiro. Para un actuario, la PEA son los **cotizantes** (*contributors*) que sostienen un sistema de pensiones (cap. [19](https://aaramirez.github.io/mate-matematica-actuarial/19-financiamiento-de-pensiones.html)).

## Historia y teorías: Malthus y la transición demográfica

La demografía empieza con el recuento: John Graunt analizó en 1662 las defunciones de Londres y Edmond Halley construyó en 1693 una tabla de vida con los registros de Breslau, semilla de las tablas del [cap. 5](https://aaramirez.github.io/mate-matematica-actuarial/05-tablas-de-mortalidad.html). Pero la pregunta que la hizo famosa fue otra: ¿puede una población crecer sin límite?

**Thomas Malthus** (*An Essay on the Principle of Population*, 1798) contestó que no. Sin frenos, la población crece en **progresión geométrica** y se duplica cada 25 años: 1, 2, 4, 8, 16. Los alimentos crecen, en el mejor caso, en **progresión aritmética**: 1, 2, 3, 4, 5. Más pronto que tarde hay más bocas que alimentos, y la población se frena por la miseria y la enfermedad (frenos «positivos») o por decisiones como retrasar el matrimonio (frenos «preventivos»). La figura siguiente dibuja las dos curvas.

*Diagrama: A la izquierda, las dos progresiones de Malthus; a la derecha, la transición demográfica del país del curso, con natalidad, mortalidad y la brecha del crecimiento natural* ([ver el diagrama](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-diagrama-10))

**Proposición 1.7** (una progresión geométrica supera a cualquier aritmética). Sean $P(t)=P_0(1+r)^t$ con $r>0$ y $A(t)=P_0+ct$ con $c>0$. Existe un $t^\*$ tal que $P(t)>A(t)$ para todo entero $t>t^\*$.

**Demostración · [Proposición 1.7](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#mact01-malthus).** Para $t\ge2$ entero, el binomio con todos sus términos positivos da $(1+r)^t\ge1+tr+\tfrac{t(t-1)}2r^2$. Entonces

$$
P(t)-A(t)\ge P_0\Bigl(tr+\tfrac{t(t-1)}2r^2\Bigr)-ct=t\Bigl[P_0r-c+P_0\tfrac{(t-1)}2r^2\Bigr].
$$

El corchete crece con $t$ y es positivo cuando $t-1>2(c-P_0r)/(P_0r^2)$; basta tomar $t^\*=\max\{1,\;1+2(c-P_0r)/(P_0r^2)\}$. $\blacksquare$

∎

El ritmo de Malthus equivale a una tasa de crecimiento de $2^{1/25}-1=2{,}811\,\%$ anual. Para la transición hace falta la fórmula de la población cerrada.

**Proposición 1.8** (el crecimiento de una población cerrada es la integral de la brecha). En una población cerrada con $B(t)$ nacimientos y $D(t)$ defunciones por unidad de tiempo, sean $b=B/P$ y $d=D/P$ las tasas por habitante. Entonces

$$
P(T)=P(0)\,\exp\!\Bigl(\int_0^T\bigl(b(t)-d(t)\bigr)\,dt\Bigr).\tag{1.6}
$$

**Demostración · [Proposición 1.8](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#mact01-brecha).** En una población cerrada, $P'(t)=B(t)-D(t)=\bigl(b(t)-d(t)\bigr)P(t)$. Como $P>0$, $\dfrac{d}{dt}\ln P(t)=P'/P=b(t)-d(t)$, y al integrar de 0 a $T$, $\ln P(T)-\ln P(0)=\int_0^T(b-d)\,dt$. Al exponenciar sale la fórmula. $\blacksquare$

∎

Si la brecha es constante, la integral vale $rT$ y la población crece de forma exponencial, con su tiempo de duplicación: el [cap. 3](https://aaramirez.github.io/mate-matematica-actuarial/03-proyecciones-de-poblacion.html) lo demuestra.

Malthus no vio que la tecnología multiplicaría los alimentos ni que las familias, al enriquecerse, tendrían menos hijos. En el país, en 1950 la natalidad era de 45,6 por mil y la mortalidad de 9,6: una brecha de 36,0 por mil, 3,6 % al año, que de mantenerse multiplicaría la población por 2,7 en 28 años. Pero la brecha se cerró: la natalidad bajó a 13,04 por mil en 2020; la mortalidad llegó a un mínimo de 4,96 en 1993 y desde entonces sube (6,38 en 2020 con los años-persona y 6,78 en 2024) porque la población envejece. Con la población al 1 de enero como denominador de las dos tasas (13,04 y 6,36), la brecha de 2020 es de 6,68 por mil, el crecimiento natural del [cap. 2](https://aaramirez.github.io/mate-matematica-actuarial/02-componentes-del-crecimiento.html). La población no se duplicó cada 25 años: se multiplicó por 3,78 en 70 años.

Ese camino es la **transición demográfica** (*demographic transition*): el paso de natalidad y mortalidad altas a ambas bajas, formulado en el siglo XX a partir de Landry, Thompson (1929) y Notestein (1945). Suele describirse en cuatro fases. **Fase 1**: natalidad y mortalidad altas y casi iguales; la población casi no crece. **Fase 2**: la mortalidad baja primero (higiene, vacunas, alimentos) y la natalidad sigue alta: la brecha crece y la población se acelera. **Fase 3**: la natalidad baja (educación, urbanización, anticoncepción) y la brecha se cierra. **Fase 4**: ambas son bajas y la población se estabiliza. Cada fase deja su pirámide: base ancha, base que se angosta, barril.

> **Laboratorio interactivo: Transición demográfica: mueve natalidad y mortalidad fase por fase y mira la población acelerarse y luego estabilizarse**
>
> Un modelo de población cerrada: la mortalidad empieza a caer en el año 60 y la natalidad, tras un rezago que tú eliges; cuatro deslizadores fijan sus niveles inicial y final. Ves las dos tasas con la brecha sombreada y las cuatro fases, y la población en el tiempo. Antes de revelar, apuesta cuánto mayor es la población final con 50 años de rezago que si las dos tasas cayeran a la vez. También puedes ver las curvas reales del país del curso.
>
> Modelo: cada tasa baja de su nivel inicial al final con una curva logística de 40 años de duración; la mortalidad empieza a caer en el año 60 y la natalidad lo hace después del rezago. Sin migración, la población cambia con el crecimiento natural, (natalidad − mortalidad)/1 000 por año, y se parte de 1 (un millón de habitantes). En «el país del curso» las curvas son las reales de 1950 a 2024.
>
> Se usa en la página: https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#01-lab-4

## Ejercicios

**Ejercicio 1.1** ★☆☆. En 2020 el país tenía 4 011 297 menores de 15 años, 13 632 971 personas de 15 a 64 y 2 355 732 de 65 y más. Calcula las relaciones de dependencia de jóvenes, de viejos y total.

**Pista.** Divide cada grupo dependiente entre la población de 15 a 64 y multiplica por 100.

**Solución.** Jóvenes: $4\,011\,297/13\,632\,971=0{,}2942$, o sea 29,42. Viejos: $2\,355\,732/13\,632\,971=0{,}1728$, 17,28. Total: 46,70. Casi 17 de las 47 dependientes son mayores.

**Ejercicio 1.2** ★☆☆. De 1 000 000 de personas de 23 a 62 años de un censo, 300 000 declaran una edad terminada en 0 o 5. Calcula el índice de Whipple y clasifícalo.

**Pista.** Usa $W=500\,S/P$.

**Solución.** $W=500\cdot300\,000/1\,000\,000=150$, entre 125 y 175: un dato «burdo». El 30 % cae en los dígitos 0 y 5, cuando sin preferencia sería el 20 %.

**Ejercicio 1.3** ★★☆. La proporción de solteros por grupo de 15-19 a 45-49 años es 0,95; 0,70; 0,45; 0,28; 0,19; 0,14 y 0,12, y a los 50 años es 0,10. Calcula la edad media a la primera unión.

**Pista.** Usa [(1.4)](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#eq:mact01-smam): suma las siete proporciones.

**Solución.** $\sum s_g=2{,}83$ y $\mathrm{SMAM}=(15+5\cdot2{,}83-50\cdot0{,}10)/(1-0{,}10)=24{,}15/0{,}9=26{,}83$ años.

**Ejercicio 1.4** ★★☆. Con $W_0=100$ y una fracción $\alpha$ de personas que redondea (ejercicio 7), calcula $W$ para $\alpha=0{,}3$ y el $\alpha$ con que el dato pasa a «muy burdo» ($W>175$).

**Pista.** $W=100+400\alpha$.

**Solución.** Con $\alpha=0{,}3$, $W=220$, «muy burdo». Para pasar de 175 hace falta $\alpha>75/400=0{,}1875$: basta que algo menos de una de cada cinco personas redondee.

**Ejercicio 1.5** ★★☆. Una población cerrada tiene natalidad constante de 45 por mil y mortalidad que baja linealmente de 35 a 10 por mil en 50 años. ¿Por cuánto se multiplica en esos 50 años?

**Pista.** Aplica [(1.6)](https://aaramirez.github.io/mate-matematica-actuarial/01-demografia.html#eq:mact01-brecha): la integral de una recta es su media por la longitud.

**Solución.** La brecha pasa de 10 a 35 por mil, con media 22,5 por mil; la integral es $0{,}0225\cdot50=1{,}125$ y $P(50)/P(0)=e^{1{,}125}=3{,}08$: la población se triplica solo por la caída de la mortalidad.

**Ejercicio 1.6** ★★★. Demuestra que la relación de masculinidad de toda la población es un promedio ponderado de las de cada edad, con pesos proporcionales al número de mujeres. Compruébalo con menores de 15 años (104,34, con 1 963 004 mujeres) y de 15 y más (97,25, con 8 105 785 mujeres): debe dar 98,63.

**Pista.** Escribe $h_x=r_x\,m_x$ con $r_x=h_x/m_x$ y suma.

**Solución.** La masculinidad total es $\dfrac{\sum h_x}{\sum m_x}=\dfrac{\sum r_xm_x}{\sum m_x}=\sum_x r_xw_x$ con $w_x=m_x/\sum m_x$, que suman 1. Con dos grupos, los pesos son $0{,}1950$ y $0{,}8050$, y $0{,}1950\cdot104{,}34+0{,}8050\cdot97{,}25=98{,}63$.

**Ejercicio 1.7** ★★★. Sea $P_a$ la población de edad $a$, con índice $W_0$. Cada persona cuya edad no termina en 0 ni en 5 se declara, con probabilidad $\alpha$, en el múltiplo de 5 más cercano (los dígitos 1 y 2 bajan, 3 y 4 suben). Demuestra que $W(\alpha)=W_0+\alpha(500-W_0)$.

**Pista.** Comprueba que nadie cruza los bordes del rango 23 a 62, de modo que $P$ no cambia, y calcula cuánto crece $S$.

**Solución.** Las edades 21 y 22 van a 20 y las 63 y 64 a 65, fuera del rango; 23 y 24 suben a 25 y 61 y 62 bajan a 60, dentro. Nadie entra ni sale del rango, así que $P$ no cambia. Cada persona del rango que no estaba en las ocho edades terminadas en 0 o 5 llega a una de ellas con probabilidad $\alpha$, de modo que $S'=S+\alpha(P-S)$ y $W'=500S'/P=500S/P+\alpha\,500(1-S/P)=W_0+\alpha(500-W_0)$. $\blacksquare$

## Con la IA

### Prompt para la IA: Revisa mi lectura de una pirámide

```
Te paso la pirámide de población de un país (grupos de 5 años por sexo, año y fuente) y mi interpretación. Dime si mis conclusiones sobre natalidad, mortalidad y migración se siguen de la forma, qué dientes de sierra podrían ser errores de edad y qué otra fuente ayudaría a verificar.
```

### Prompt para la IA: Explícame la edad media a la primera unión con números

```
Calcula paso a paso la edad media a la primera unión de Hajnal con la proporción de solteros por grupo quinquenal y explica por qué se resta $50\,s_{50}$ y se divide entre $1-s_{50}$.
```

## La idea clave

Una población es una existencia que cambia con los flujos de nacimientos, defunciones y migración; se cuenta con censos, registro civil, encuestas y registros, y se describe por edad y sexo. El país pasó de 24,41 a 36,86 años de edad media entre 1970 y 2020. La media y la mediana responden a errores distintos, la masculinidad baja con la edad, y el índice de Whipple, $W=500\,S/P$, vale 100 sin preferencia por los dígitos 0 y 5 y 500 con atracción total: el censo declarado da 156,0 y el verdadero 100,1. Una población cerrada crece como $\exp\!\int(b-d)\,dt$: si la mortalidad cae antes que la natalidad, la brecha multiplica la población.

*La estructura por edad de una población es la huella de su historia de nacimientos, muertes y migraciones.*

## Pruébate

### Pruébate

- **¿Qué diferencia hay entre una existencia y un flujo?**
  Respuesta: La existencia es el número de personas en un instante; los flujos son los hechos de un período.
- **¿Qué cuatro rasgos definen un censo?**
  Respuesta: Individual, universal, simultáneo y periódico.
- **¿Por qué la media de la edad supera a la mediana en una población joven?**
  Respuesta: La cola de edades altas jala la media (cuenta el valor de cada edad) y no la mediana (solo cuenta de qué lado quedan).
- **¿Cuánto vale el índice de Whipple sin atracción y con atracción total?**
  Respuesta: 100 y 500.
- **¿Qué dice $P(T)=P(0)e^{\int(b-d)}$ sobre la transición?**
  Respuesta: Que la población se multiplica por la exponencial de la brecha acumulada: cuanto más tarda la natalidad en seguir a la mortalidad, mayor el salto.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se estima la omisión de un censo con una encuesta posterior (captura-recaptura) y qué supone?
   Pista: busca «dual system estimation census post-enumeration survey».
2. ¿Qué es el índice de Myers y qué ventaja tiene sobre el de Whipple?
   Pista: busca «Myers blended index digit preference».
3. ¿Cómo se suavizan las edades declaradas con los métodos de Karup-King y de Carrier-Farrag?
   Pista: busca «Karup-King interpolation demography».
4. ¿Qué es la segunda transición demográfica?
   Pista: busca «second demographic transition Lesthaeghe van de Kaa».
5. ¿Qué horas de trabajo, qué ventana de búsqueda y qué disponibilidad exige la OIT (*International Labour Organization*, Organización Internacional del Trabajo) para contar a alguien como ocupado o desocupado?
   Pista: busca «ILO labour force survey one hour reference week job search four weeks».

## Para saber más

### Para saber más

- [World Population Prospects](https://population.un.org/wpp/) · estimaciones de las Naciones Unidas
- [Whipple's index](https://en.wikipedia.org/wiki/Whipple%27s_index) · el índice y su escala
- [Population pyramid](https://en.wikipedia.org/wiki/Population_pyramid) · sus formas típicas
- [Lexis diagram](https://en.wikipedia.org/wiki/Lexis_diagram) · el diagrama de Lexis
- [Transición demográfica](https://es.wikipedia.org/wiki/Transici%C3%B3n_demogr%C3%A1fica) · las fases, en español
- [An Essay on the Principle of Population](https://www.gutenberg.org/ebooks/4239) · el ensayo de Malthus, de dominio público
- [IPUMS (Integrated Public Use Microdata Series) International](https://international.ipums.org/international/) · microdatos de censos, con registro gratuito
- [Human Mortality Database](https://www.mortality.org/) · tablas de mortalidad, con registro gratuito
- [Organización Internacional del Trabajo](https://www.ilo.org/) · definiciones y estadísticas de empleo
