# Matemática actuarial

> La matemática de los seguros de personas: demografía y proyecciones de población, la mortalidad como variable aleatoria, tablas y leyes de mortalidad, seguros y rentas vitalicias, primas netas y comerciales, reservas matemáticas, seguros sobre varias vidas, graduación y proyección de la mortalidad, decrementos múltiples y modelos multiestado, financiamiento de pensiones, la medición según NIIF 17 y la proyección de carteras con escenarios económicos.

Autor: Alexander A. Ramírez M.. Licencia: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es). Sitio: https://aaramirez.github.io/mate-matematica-actuarial/

---

# Tabla de contenido

*Los 21 capítulos con sus secciones y sus laboratorios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-matematica-actuarial/temario.html.

El material de Matemática está en proceso de curado: puede tener errores.

## Parte 1 · Población

Cómo se mide, se compone y se proyecta una población humana.

### 01. Naturaleza y método de la demografía: fuentes y composición de la población

Qué es una población para el demógrafo, de dónde salen los datos y cómo se describe su estructura.

- Concepto estadístico y concepto demográfico de población
- Fuentes: censos, estadísticas vitales, encuestas y registros administrativos
- Edad y sexo: la pirámide de población, edad media y mediana, índice de masculinidad
- Errores de declaración de edad y cómo se detectan
- Estado conyugal, nivel educativo y población económicamente activa
- Historia y teorías: Malthus y la transición demográfica

**Laboratorios**

- Pirámide de población animada: mueve el año y mira la base angostarse y la cima ensancharse
- Índice de Whipple: concentra edades en los números redondos y mira cómo lo detecta
- Edad media y mediana: arrastra el tamaño de los grupos de edad y mira moverse las dos medidas y el índice de masculinidad
- Transición demográfica: mueve natalidad y mortalidad fase por fase y mira la población acelerarse y luego estabilizarse

**Prácticas**

- Descarga de las Naciones Unidas (*World Population Prospects*) la población por edad y sexo de un país y dibuja su pirámide con `matplotlib`. Qué observar: en qué generación se ve la caída de la fecundidad

**La idea clave:** La estructura por edad de una población es la huella de su historia de nacimientos, muertes y migraciones.

### 02. Componentes del crecimiento: fecundidad, mortalidad y migración

Las tasas que miden cada componente y la ecuación que los suma.

- La ecuación compensadora: nacimientos, defunciones y saldo migratorio
- Natalidad y fecundidad: tasa bruta, general y por edad
- Tasa global de fecundidad y tasas bruta y neta de reproducción
- Mortalidad: tasas brutas, específicas y estandarizadas
- Mortalidad infantil y sus componentes endógeno y exógeno
- Migración interna e internacional: medición y limitaciones

**Laboratorios**

- Estandarización directa: compara la mortalidad de dos poblaciones con estructuras de edad distintas antes y después de estandarizar
- Ecuación compensadora: ajusta nacimientos, defunciones y saldo migratorio y mira cuadrar la población del año siguiente
- Fecundidad por edad: arrastra las barras de las tasas por edad y mira la tasa global de fecundidad y la neta de reproducción
- Mortalidad infantil: reparte las muertes del primer año por edad en días y mira separarse la componente endógena de la exógena

**Prácticas**

- Calcula en `pandas` la tasa global de fecundidad a partir de tasas por edad públicas. Qué observar: qué valor separa una población que crece de una que decrece en el largo plazo

**La idea clave:** Comparar tasas brutas de poblaciones distintas engaña: hay que quitar el efecto de la estructura por edad.

### 03. Proyecciones de población

De los modelos de crecimiento simples al método de componentes y la matriz de Leslie.

- Crecimiento aritmético, geométrico y exponencial
- El modelo logístico y su capacidad de carga (la ecuación diferencial está en Ecuaciones diferenciales ordinarias)
- Proyección por componentes: cohorte por cohorte
- La matriz de Leslie y su valor propio dominante
- Hipótesis, evaluación de la información y análisis de resultados

**Laboratorios**

- Ajusta las curvas aritmética, exponencial y logística a una serie de censos y mira cuánto divergen sus proyecciones
- Matriz de Leslie: cambia fecundidad y supervivencia y mira la pirámide converger a una forma estable
- Proyección por componentes paso a paso: envejece cada cohorte cinco años, aplica la supervivencia y agrega los nacimientos
- El valor propio dominante: aplica la matriz de Leslie una y otra vez y mira el cociente entre poblaciones sucesivas converger a λ

**Prácticas**

- Proyecta una población con una matriz de Leslie en NumPy y calcula su valor propio dominante con `numpy.linalg.eig`. Qué observar: que la tasa de crecimiento de largo plazo es ese valor propio

**La idea clave:** Proyectar por componentes es aplicar una matriz una y otra vez: a la larga, manda su valor propio dominante.

## Parte 2 · La mortalidad como variable aleatoria

La edad de muerte como una variable aleatoria con su función de supervivencia, su tabla y sus leyes.

### 04. Fundamentos de la teoría de la mortalidad: la función de supervivencia

La vida futura Tₓ, la supervivencia, la fuerza de mortalidad y la esperanza de vida.

- La edad de muerte como variable aleatoria y la vida futura Tₓ
- Función de supervivencia, de distribución y de densidad
- La notación actuarial: ₜpₓ y ₜqₓ
- La fuerza de mortalidad μₓ y la relación ₜpₓ = exp(−∫ μ) (demostración)
- Esperanza de vida completa y abreviada
- La vida futura entera Kₓ

**Laboratorios**

- Mueve la edad x y mira la densidad de Tₓ, su supervivencia y su esperanza cambiar sobre la misma tabla
- De la fuerza a la supervivencia: dibuja μₓ con el ratón y mira la exponencial de menos su integral producir ₜpₓ
- Esperanza completa y abreviada: compara el área bajo la curva de supervivencia con la suma de sus barras
- Juego de predicción: ¿cuántos años más vive en promedio quien ya cumplió 80 frente a un recién nacido? Apuesta y compruébalo

**Prácticas**

- Con SymPy, a partir de μₓ = B cˣ, obtén ₜpₓ cerrada y la esperanza de vida por integración numérica en SciPy. Qué observar: cómo cambia la esperanza al subir c

**La idea clave:** La fuerza de mortalidad determina toda la distribución de la vida futura, como la fuerza de interés determina la acumulación.

### 05. Tablas de mortalidad: construcción, edades fraccionarias y tablas selectas

La tabla como resumen de una cohorte, cómo se construye y cómo se interpola entre edades enteras.

- Las columnas: lₓ, dₓ, qₓ, Lₓ, Tₓ y eₓ
- El diagrama de Lexis: edades, años y cohortes
- Método clásico de construcción a partir de tasas centrales de mortalidad
- Edades no enteras: distribución uniforme de muertes, fuerza constante y supuesto de Balducci
- Tablas selectas y últimas

**Laboratorios**

- Diagrama de Lexis: marca un evento y mira a qué edad, año y cohorte pertenece
- Entre dos edades enteras, compara ₜpₓ bajo los tres supuestos de interpolación
- Construye la tabla: introduce las tasas centrales y mira derivarse qₓ, lₓ, dₓ, Lₓ, Tₓ y eₓ columna por columna
- Selecta y última: mueve los años transcurridos desde la selección y mira qₓ unirse a la tabla última

**Prácticas**

- Construye en `pandas` una tabla de mortalidad completa a partir de las tasas centrales mₓ de la *Human Mortality Database*. Qué observar: que la esperanza de vida al nacer coincide con la publicada

**La idea clave:** Una tabla de mortalidad es una cohorte imaginaria que vive toda su vida con las tasas de un año.

### 06. Leyes de mortalidad y teoría de la población

De Moivre, Gompertz, Makeham y Weibull, y las poblaciones estacionaria y estable.

- Las leyes de De Moivre, Gompertz, Makeham y Weibull
- Ajuste de una ley a una tabla
- El modelo general de población
- La población estacionaria: tasa central de mortalidad, tiempo vivido y edad media al morir
- La población estable y la tasa intrínseca de Lotka

**Laboratorios**

- Arrastra los parámetros de Gompertz y Makeham sobre los log qₓ de una tabla real y busca el mejor ajuste
- Población estacionaria: mira por qué su pirámide tiene la forma de la columna lₓ
- Cuatro leyes lado a lado: mueve la edad y compara μₓ y la supervivencia de De Moivre, Gompertz, Makeham y Weibull
- Población estable de Lotka: cambia la tasa intrínseca y mira la pirámide estable rejuvenecer o envejecer

**Prácticas**

- Ajusta la ley de Makeham a una tabla pública con `scipy.optimize.curve_fit`. Qué observar: en qué edades el ajuste falla y por qué

**La idea clave:** Una ley de mortalidad comprime una tabla entera en dos o tres parámetros.

## Parte 3 · Seguros y rentas sobre una vida

Pagos que dependen de la vida o de la muerte de una persona: su valor, su prima y su reserva.

### 07. Primas únicas de los seguros de muerte y de vida

El valor actual actuarial como esperanza de un valor actual aleatorio, seguro por seguro.

- Elementos económicos del seguro y los procesos actuariales (la teoría de la utilidad está en Teoría del riesgo)
- La variable Z: valor actual del pago y su esperanza
- Seguro temporal, vitalicio, dotal puro y mixto
- Seguros diferidos, de capital variable y de desgravamen hipotecario
- Pago en el momento de la muerte: Ā y la relación Ā = (i/δ) A bajo distribución uniforme
- Funciones conmutativas D, N, C y M
- Varianza del valor actual: el momento ²A
- Relaciones entre seguros de muerte y de vida, y seguros educacionales

**Laboratorios**

- Elige el tipo de seguro y mira la distribución de Z, su media y su desviación estándar
- Mueve la tasa de interés y mira cuánto baja la prima única de un vitalicio frente a un temporal
- Funciones conmutativas: arma Mₓ y Dₓ desde la tabla y mira la prima única salir como un cociente
- Discreto frente a continuo: compara A y Ā en una gráfica y comprueba la relación i/δ bajo distribución uniforme de muertes
- Una cartera simulada: con semilla, simula mil asegurados y mira el promedio de Z acercarse a la prima única

**Prácticas**

- Calcula Aₓ para todas las edades con una expresión vectorizada en NumPy y compárala con `lifecontingencies::Axn` en R. Qué observar: que coinciden y cómo crece Aₓ con la edad

**La idea clave:** El valor de un seguro es la esperanza del valor actual de un pago cuyo momento es aleatorio.

### 08. Rentas vitalicias

Pagos mientras la persona vive: anticipadas, vencidas, fraccionadas, continuas, garantizadas y completas.

- La renta vitalicia como renta cierta de duración aleatoria
- äₓ y aₓ, temporales y diferidas
- La identidad A = 1 − d ä (demostración)
- Rentas fraccionadas y la aproximación de Woolhouse
- Rentas continuas
- Rentas garantizadas y rentas con términos ciertos
- Rentas completas

**Laboratorios**

- Mueve la edad de jubilación y mira el valor de la renta y el capital que hace falta para comprarla
- A = 1 − d ä: mueve la tasa y la edad y mira las dos piezas sumar siempre uno
- Woolhouse: cambia m y compara la renta fraccionada exacta con la aproximación
- Renta garantizada: agrega años ciertos y mira cuánto encarecen la renta según la edad

**Prácticas**

- Compara en Python el valor exacto de una renta mensual con la aproximación de Woolhouse de dos y tres términos. Qué observar: el tamaño del error a distintas edades

**La idea clave:** Una renta vitalicia y un seguro de muerte son las dos caras de la misma variable: A = 1 − d ä.

### 09. Prima natural, prima nivelada y la pérdida del asegurador

El principio de equivalencia, las primas anuales y la variable pérdida con su riesgo.

- Prima natural y prima nivelada: por qué se cobra de más al principio
- El principio de equivalencia
- Primas anuales: vida entera, pago limitado, mixto, capital diferido y término fijo
- Primas fraccionadas, continuas y variables
- La pérdida del asegurador L y su varianza
- Riesgo medio lineal, cuadrático y máximo
- La máxima pérdida probable y la prima por percentil

**Laboratorios**

- Prima natural frente a nivelada: mira el excedente de los primeros años y quién lo financia después
- Distribución de la pérdida L de un vitalicio: mueve la prima y mira la probabilidad de pérdida
- Principio de equivalencia en una balanza: ajusta la prima hasta igualar el valor actual de primas y de beneficios
- Prima por percentil: elige la probabilidad de pérdida aceptable y mira la prima subir sobre la de equivalencia

**Prácticas**

- Simula en NumPy la pérdida de mil pólizas iguales con muertes generadas de una tabla. Qué observar: que la media de L tiende a cero con la prima de equivalencia y cuánto se dispersa

**La idea clave:** La prima neta hace que la pérdida esperada sea cero; el riesgo está en su varianza.

### 10. Reservas matemáticas

Prospectiva, retrospectiva y por recurrencia, la ecuación de Thiele y el teorema de Lidstone.

- Concepto: la reserva como pérdida esperada futura
- Métodos prospectivo y retrospectivo y su equivalencia (demostración)
- La recurrencia de Fackler, prima de ahorro y prima de riesgo
- Reserva negativa: cuándo aparece y qué significa
- Reservas en períodos fraccionarios y reservas de balance
- Reservas continuas: la ecuación diferencial de Thiele
- Variación de la reserva y el teorema de Lidstone
- Seguros y rentas con devolución de la reserva o de las primas

**Laboratorios**

- Mira la reserva de un mixto, de un vitalicio y de un temporal crecer o volver a cero a lo largo de la póliza
- Thiele en vivo: resuelve la ecuación diferencial hacia atrás y compárala con la fórmula prospectiva
- Fackler paso a paso: separa cada prima en ahorro y riesgo y mira la reserva avanzar un año
- Contraejemplo: con una cobertura creciente, mira cuándo aparece una reserva negativa y qué la produce

**Prácticas**

- Resuelve la ecuación de Thiele con `scipy.integrate.solve_ivp` para un vitalicio con ley de Makeham. Qué observar: que coincide con la reserva prospectiva y que la reserva final es la suma asegurada

**La idea clave:** La reserva crece con la prima de ahorro y se consume con la prima de riesgo: Thiele lo escribe como una ecuación diferencial.

### 11. Primas comerciales, valores garantizados y reservas modificadas

Los gastos y recargos, lo que se devuelve al cancelar y cómo se ajusta la reserva por los gastos iniciales.

- Gastos de adquisición, de administración y de cobranza
- Prima comercial y recargo comercial
- Valores de rescate, seguro saldado y seguro prorrogado
- Reservas modificadas: el método de Zillmer y el de los comisionados
- Lo que suele regular la ley de seguros: comisiones, rescates y reservas
- Pruebas de suficiencia de primas

**Laboratorios**

- Mueve los gastos iniciales y mira la reserva zillmerizada volverse negativa en los primeros años
- Cancela una póliza en el año que elijas y compara rescate, saldado y prorrogado
- Recargos: mueve los gastos de adquisición, de administración y de cobranza y mira la prima comercial armarse sobre la neta
- Zillmer frente a comisionados: compara las dos reservas modificadas año a año sobre la misma póliza

**Prácticas**

- Calcula en Python la prima comercial de un mixto con tres tipos de gasto y compárala con la prima neta. Qué observar: qué parte del recargo pesa más según el plazo

**La idea clave:** La prima comercial es la prima de equivalencia de un flujo que incluye los gastos.

## Parte 4 · Varias vidas

Seguros y rentas que dependen de la supervivencia de dos o más personas y del orden en que mueren.

### 12. Grupos al primer y al último fallecimiento

El estado conjunto y el del último sobreviviente, sus seguros, rentas, primas y reservas.

- Vidas independientes y la tabla de mortalidad de varias vidas
- El estado de vida conjunta: supervivencia y fuerza de mortalidad
- El estado del último sobreviviente y su relación con el conjunto
- La variable Z para grupos, su densidad, posición y dispersión
- Grupos intermedios: al menos k de n vivos y la fórmula de Schuette-Nesbitt
- Gompertz y Makeham: reemplazar un grupo por una sola vida equivalente (demostración)
- Funciones conmutativas, primas anuales y reservas de grupos

**Laboratorios**

- Una pareja de 60 y 65 años: mira las supervivencias individual, conjunta y del último sobreviviente en la misma gráfica
- Con Gompertz, mueve las edades y mira la edad equivalente de una sola vida
- Schuette-Nesbitt: elige k y n y mira armarse con la fórmula la probabilidad de que al menos k sigan vivos
- Conjunto y último sobreviviente: mueve las edades y comprueba que sus primas únicas suman lo mismo que las de las dos vidas por separado

**Prácticas**

- Calcula en R con `lifecontingencies` la renta conjunta y la de último sobreviviente de una pareja. Qué observar: que su suma es la suma de las dos rentas individuales

**La idea clave:** El último sobreviviente se obtiene de las vidas individuales y de la conjunta por inclusión y exclusión.

### 13. Contingencias simples y compuestas

Seguros que pagan solo si las muertes ocurren en cierto orden.

- Contingencia simple: probabilidad de que x muera antes que y
- Contingencias simples de grado n y con término cierto
- Cálculo con las leyes de Gompertz y Makeham
- Contingencias compuestas: un orden de varias muertes
- Seguros sobre contingencias: primas únicas, anuales y reservas

**Laboratorios**

- Mueve las edades de dos personas y mira la probabilidad de que cada una muera primero
- Contingencia compuesta: elige un orden de tres muertes y mira su probabilidad junto a una simulación con semilla
- Término cierto: limita la contingencia a n años y mira cómo cambia la probabilidad
- Seguro sobre una contingencia: mueve la tasa y mira la prima única de pagar solo si x muere antes que y

**Prácticas**

- Estima por simulación en NumPy la probabilidad de que x muera antes que y en n años y compárala con la integral calculada con SciPy. Qué observar: el error de la simulación según el número de réplicas

**La idea clave:** Una contingencia es una integral de la densidad de una vida por la supervivencia de la otra.

### 14. Rentas reversibles

Rentas que empiezan a pagarse a una persona cuando otra muere, como una pensión de sobreviviente.

- La función básica: aₓ|ᵧ = aᵧ − aₓᵧ
- La renta reversible como seguro de muerte
- Rentas reversibles con términos ciertos
- Rentas reversibles sujetas a contingencias simples y compuestas
- Primas anuales y reservas

**Laboratorios**

- Pensión de sobreviviente: mueve las edades de los cónyuges y mira el costo de la renta reversible
- aₓ|ᵧ = aᵧ − aₓᵧ en barras: mira la renta reversible como la renta de y menos la renta conjunta
- Renta reversible como seguro de muerte: compara el costo de la renta con el de un seguro sobre x que compra una renta para y
- Reserva de la renta reversible: avanza el tiempo y mira saltar la reserva cuando muere x

**Prácticas**

- Calcula una renta reversible en Python con la fórmula básica y por simulación de las dos vidas. Qué observar: que coinciden y cuánto pesa la diferencia de edad

**La idea clave:** Una renta reversible es la renta del beneficiario menos la parte que se paga mientras ambos viven.

## Parte 5 · Mortalidad con datos y modelos de varios estados

De las tasas observadas a una tabla suave, de la tabla de hoy a la del futuro, y de vivo o muerto a varios estados y causas de salida.

### 15. Graduación de tasas brutas de mortalidad

Cómo pasar de tasas observadas, ruidosas y con huecos, a una tabla suave que sigue respetando los datos.

- Tasas brutas: muertes, exposición central e inicial, y por qué saltan de una edad a otra
- Las muertes como variable de Poisson o binomial: el estimador de máxima verosimilitud de μₓ y su varianza (demostración)
- Graduar es equilibrar ajuste y suavidad: el criterio de Whittaker-Henderson
- La solución de Whittaker-Henderson como sistema lineal: (W + λ KᵀK) y = W x (demostración)
- Graduación paramétrica: Gompertz-Makeham y las fórmulas GM(r, s) ajustadas por máxima verosimilitud
- Splines y modelos aditivos como graduación (la interpolación por splines está en Análisis numérico, cap. 7)
- Pruebas de bondad: chi cuadrado, desviaciones estandarizadas, signos, rachas y desviaciones acumuladas
- La graduación respecto de una tabla estándar: ajustar un múltiplo o un desplazamiento de edad

**Laboratorios**

- Whittaker-Henderson: mueve λ y el orden de las diferencias y mira la curva pasar de copiar el ruido a volverse una recta
- Tasas brutas con poca exposición: reduce el tamaño de la cartera simulada y mira crecer las bandas de confianza de cada qₓ
- Gompertz-Makeham por máxima verosimilitud: arrastra los parámetros, mira la log-verosimilitud y compárala con el óptimo
- Pruebas de bondad: elige una graduación y mira las desviaciones estandarizadas, sus signos y sus rachas; encuentra la que pasa todas
- Contraejemplo: una graduación con chi cuadrado excelente que falla la prueba de rachas porque queda siempre por debajo en las edades altas

**Prácticas**

- En Python con NumPy y SciPy (o en R a mano), gradúa las tasas brutas de un país de la *Human Mortality Database* por Whittaker-Henderson y por Gompertz-Makeham, y aplica la prueba chi cuadrado y la de signos. Qué observar: en qué edades las dos graduaciones se separan y cuál pasa las pruebas

**La idea clave:** Graduar es pagar un poco de ajuste a cambio de suavidad, y las pruebas de bondad dicen si el precio fue justo.

### 16. Proyección de mortalidad y riesgo de longevidad

La mortalidad baja año tras año: cómo se proyecta con Lee-Carter y sus parientes, y cuánto cuesta equivocarse.

- Tablas de período y de cohorte: la superficie de mortalidad sobre el diagrama de Lexis
- Factores de mejora de mortalidad y las escalas de mejora
- El modelo de Lee-Carter: log mₓ,ₜ = aₓ + bₓ kₜ y sus restricciones de identificación
- Estimación por descomposición en valores singulares: por qué el primer vector singular da bₓ y kₜ (demostración; la SVD está en Álgebra lineal avanzada, cap. 12)
- El índice kₜ como paseo aleatorio con deriva: pronóstico e intervalos (ARIMA está en Series de tiempo, cap. 7)
- Cairns-Blake-Dowd a nivel de idea: dos factores, el logit de qₓ lineal en la edad
- Riesgo de longevidad: la renta vitalicia con mortalidad proyectada y la sensibilidad de la reserva a la mejora
- Riesgo de tendencia y riesgo idiosincrático: cuál se diversifica con más vidas y cuál no (demostración)

**Laboratorios**

- Superficie de mortalidad: recorre años y edades sobre el diagrama de Lexis y sigue una cohorte en diagonal
- Lee-Carter por SVD: descompón una matriz de log-tasas y mira aₓ, bₓ y kₜ; cambia el número de componentes y mira el error
- Abanico de kₜ: mueve la deriva y la volatilidad del paseo aleatorio y mira abrirse el intervalo de pronóstico y de la esperanza de vida a los 65
- Renta con mejora: aplica una mejora anual de la mortalidad y mira cuánto sube äₓ a cada edad de jubilación
- Diversificación: aumenta el número de rentistas y mira el riesgo idiosincrático desaparecer mientras el de tendencia se queda

**Prácticas**

- Ajusta Lee-Carter y CBD en R con `StMoMo` (o Lee-Carter en Python con `numpy.linalg.svd` y `statsmodels`) a un país de la *Human Mortality Database* y pronostica veinte años. Qué observar: cuánto difieren los dos modelos en la renta vitalicia a los 65

**La idea clave:** Una tabla fija subestima cuánto vivirá la gente; proyectarla con un índice en el tiempo convierte la longevidad en un riesgo que se mide.

### 17. Tablas de decrementos múltiples: muerte, invalidez y caída de cartera

Cuando una póliza o un afiliado puede salir por varias causas que compiten entre sí.

- Causas de salida que compiten: la vida futura y la causa como pareja aleatoria (T, J)
- La tabla de decrementos múltiples: l⁽τ⁾ₓ, d⁽ʲ⁾ₓ, q⁽ʲ⁾ₓ y la fuerza total como suma de fuerzas (demostración)
- Tablas de decremento único asociadas y sus probabilidades absolutas
- Pasar de tablas simples a la múltiple y al revés: distribución uniforme y fuerzas constantes (demostración)
- La caída de cartera (*lapse*) como decremento: tasas de caducidad por duración
- Seguros con beneficio según la causa: muerte accidental, invalidez y rescate
- Primas y reservas con decrementos múltiples

**Laboratorios**

- Tres salidas en competencia: mueve las fuerzas de muerte, invalidez y caducidad y mira repartirse la cohorte en el tiempo
- De simple a múltiple: elige el supuesto (uniforme o fuerza constante) y compara las probabilidades absolutas que resultan
- Caducidad y prima: sube la tasa de caída de los primeros años y mira qué pasa con la prima de un temporal y con la ganancia del asegurador
- Contraejemplo: suma sin cuidado las q de decremento único y mira la probabilidad total pasar de uno a edades altas

**Prácticas**

- Construye en `pandas` una tabla de decrementos múltiples con muerte y caducidad a partir de una tabla pública y una curva de caídas supuesta, y calcula la prima de un temporal con rescate. Qué observar: cuánto cambia la prima al ignorar la caducidad

**La idea clave:** Las causas de salida compiten: las fuerzas se suman, las probabilidades no.

### 18. Modelos multiestado: morbilidad, invalidez y las ecuaciones de Thiele y Kolmogorov

Sano, inválido, muerto y caducado como estados de una cadena de Markov, con sus primas y sus reservas.

- Del modelo vivo-muerto a varios estados: grafos de transición
- La cadena de Markov a tiempo continuo no homogénea: fuerzas de transición μᵢⱼ(x) (la teoría está en Procesos estocásticos, cap. 9)
- Las ecuaciones de Kolmogorov hacia adelante y su solución numérica (demostración)
- El modelo sano-inválido-muerto con y sin recuperación
- Valores actuariales de beneficios por estado: rentas de invalidez y seguros de cuidado de largo plazo
- Reservas por estado y las ecuaciones de Thiele para varios estados (demostración)
- La caducidad como un estado más y la selección que deja en la cartera
- Estimación de las fuerzas de transición con datos: exposición por estado y máxima verosimilitud

**Laboratorios**

- Grafo de estados: activa o desactiva la recuperación y mira las probabilidades de cada estado en el tiempo
- Kolmogorov paso a paso: reduce el paso de Euler y mira converger las probabilidades a la solución exacta
- Renta de invalidez: mueve la fuerza de invalidez y la de recuperación y mira el valor del beneficio y la prima
- Thiele en varios estados: mira la reserva del sano y la del inválido; provoca una transición y mira saltar la reserva
- Simulación de trayectorias: con semilla, simula mil vidas en la cadena y compara las frecuencias con las ecuaciones

**Prácticas**

- Resuelve en Python las ecuaciones de Kolmogorov del modelo sano-inválido-muerto con `scipy.integrate.solve_ivp` (o en R con `deSolve`) y calcula la prima de una renta de invalidez. Qué observar: cuánto sube la prima si se elimina la recuperación

**La idea clave:** Con varios estados, cada uno tiene su reserva, y Thiele dice cómo cambia cada una y cuánto salta en cada transición.

## Parte 6 · Pensiones, contabilidad y proyección de carteras

La matemática de los capítulos anteriores aplicada a un plan de pensiones, a los estados financieros y a la proyección de una cartera entera.

### 19. Financiamiento de pensiones: métodos de costeo, pasivo actuarial y déficit

Cuánto aportar cada año a un plan de beneficio definido, cuánto se debe hoy y cómo se paga un déficit.

- Planes de beneficio definido y de contribución definida: quién carga cada riesgo
- La fórmula del beneficio: salario final o promedio, años de servicio y escala salarial
- El valor actual de los beneficios futuros con decrementos de servicio: muerte, invalidez, retiro y salida
- Métodos de costeo: costo normal y pasivo actuarial
- Unidad de crédito proyectada: el beneficio devengado año a año (demostración de la recurrencia del pasivo)
- Edad de entrada normal: un costo nivelado como porcentaje del salario
- Activos, déficit no financiado y su amortización como una renta cierta
- Ganancias y pérdidas actuariales: separar el efecto de cada supuesto

**Laboratorios**

- Un afiliado de 35 años: mueve su edad y mira el costo normal y el pasivo con unidad de crédito proyectada y con edad de entrada
- Escala salarial y tasa de descuento: muévelas y mira cuánto cambia el pasivo del plan
- Amortización del déficit: elige el plazo y mira el aporte extra año a año y el déficit bajar
- Análisis de ganancias y pérdidas: cambia la mortalidad, los salarios y el rendimiento del año y mira de dónde salió la diferencia
- Contraejemplo: con una población que envejece, mira el costo de unidad de crédito subir año tras año mientras el de edad de entrada se queda

**Prácticas**

- Programa en Python (o R) la valuación de un plan de beneficio definido con cien afiliados simulados por los métodos de unidad de crédito proyectada y edad de entrada. Qué observar: que el valor de los beneficios futuros es el mismo y solo cambia cómo se reparte entre pasado y futuro

**La idea clave:** El costo de una pensión es uno solo; los métodos de costeo solo deciden en qué años se paga.

### 20. La medición de contratos según NIIF 17 (IFRS 17): flujos de cumplimiento y margen de servicio contractual

La matemática detrás de la norma: cómo se mide un grupo de contratos y cómo se libera su ganancia en el tiempo.

- Grupos de contratos, cohortes anuales y contratos onerosos
- Flujos de cumplimiento: el valor actual esperado de los flujos con tasas de descuento de mercado
- El ajuste por riesgo no financiero: costo de capital, percentil y su nivel de confianza equivalente
- El margen de servicio contractual (CSM): la ganancia no devengada al inicio (demostración de que no hay ganancia el primer día)
- La evolución del CSM: interés acreditado, cambios de supuestos y liberación por unidades de cobertura (demostración de la recurrencia)
- El enfoque de comisión variable para contratos con participación directa
- El enfoque de asignación de primas como simplificación para coberturas cortas
- Del balance al estado de resultados: ingreso del seguro, gasto y resultado financiero (la solvencia está en Teoría del riesgo, cap. 12 y 20)

**Laboratorios**

- Medición inicial: mueve la prima, los flujos esperados y el ajuste por riesgo y mira el CSM aparecer o el contrato volverse oneroso
- Liberación del CSM: recorre los años de un grupo de temporales y mira el CSM consumirse según las unidades de cobertura
- Cambio de supuestos: sube la mortalidad a mitad de la vida del grupo y mira el CSM absorber el cambio hasta agotarse
- Ajuste por riesgo: compara costo de capital y percentil y mira el nivel de confianza equivalente
- Asignación de primas frente a modelo general: en una cobertura de un año, compara el pasivo y la ganancia mes a mes

**Prácticas**

- Programa en Python (o R) la medición de un grupo de seguros temporales según el modelo general: flujos de cumplimiento, ajuste por riesgo con costo de capital y la recurrencia del CSM durante su vida. Qué observar: que la suma de las liberaciones del CSM y del ajuste por riesgo es la ganancia total esperada

**La idea clave:** NIIF 17 no cambia cuánto gana un contrato, sino cuándo se reconoce: el CSM guarda la ganancia y la libera a medida que se presta el servicio.

### 21. Generadores de escenarios económicos y *model points* para la proyección actuarial

Cómo se proyecta una cartera entera bajo miles de futuros económicos posibles sin que el cálculo tarde una semana.

- Por qué una sola tasa no basta: garantías, opciones del asegurado y su valor temporal
- El generador de escenarios económicos: tasas, rendimientos de acciones e inflación con sus correlaciones
- Un modelo de tasa corta como ejemplo: Vasicek discretizado y la curva que genera (los modelos de tasas a fondo están en Finanzas cuantitativas, cap. 15)
- Neutral al riesgo frente a mundo real: para qué sirve cada uno y la prueba de martingala (demostración)
- Calibración: a precios de mercado o a la historia
- El valor de una garantía como promedio sobre escenarios y su error de Monte Carlo (la simulación está en Simulación, cap. 6)
- *Model points*: agrupar pólizas por similitud y el error de compresión (los conglomerados están en Análisis multivariante, cap. 9)
- Simulaciones anidadas y por qué se aproximan

**Laboratorios**

- Generador de escenarios: mueve la reversión, el nivel y la volatilidad del modelo de tasas y mira el abanico de trayectorias y de curvas
- Prueba de martingala: genera escenarios neutrales al riesgo y mira el promedio descontado de una acción quedarse en su precio de hoy; cambia a mundo real y mira romperse
- Garantía de rendimiento mínimo: sube el número de escenarios y mira el valor estabilizarse y su intervalo angostarse
- *Model points*: comprime diez mil pólizas en 10, 100 o 1000 grupos y mira el error en la reserva y el tiempo de cálculo

**Prácticas**

- En Python con NumPy (o en R), genera mil escenarios de tasas con Vasicek, valora una renta con tasa garantizada sobre ellos y comprime una cartera simulada en *model points* con k-medias de `scikit-learn`. Qué observar: cuánto error introduce la compresión frente al error de Monte Carlo

**La idea clave:** Un escenario neutral al riesgo sirve para valorar y uno de mundo real para planear; los *model points* hacen que cualquiera de los dos quepa en el tiempo de un cierre.
