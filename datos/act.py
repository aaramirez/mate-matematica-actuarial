"""Los datos del curso «Matemática actuarial» (https://aaramirez.github.io/mate-matematica-actuarial/).

Todo es ficticio salvo la tabla de los seguros, que es la ley de Makeham de la Standard Ultimate Life Table (SULT)
de la Society of Actuaries: mu(x) = A + B c^x con A = 0,00022, B = 0,0000027 y c = 1,124, tasa técnica 5 %.

Uso:
    from act import sult, poblacion, nacimientos, censo2020, infantil2020, regiones2020, experiencia
    t = sult()            # DataFrame por edad 20-120: lx, qx, px, ...
    p = poblacion()       # país del curso, 1950-2024, edad 0-100 (100 = 100 y más), por sexo

Las tablas del país se leen del CSV que esté junto a este archivo o, si no está, del sitio del curso.
"""
from math import log
from pathlib import Path

import numpy as np
import pandas as pd

URL = "https://aaramirez.github.io/mate-matematica-actuarial/datos/"
AQUI = Path(__file__).resolve().parent

# ---------------- la tabla de los seguros: SULT (Makeham) ----------------
A, B, C = 0.00022, 2.7e-6, 1.124
I_TECNICO = 0.05
EDAD_MIN, EDAD_MAX = 20, 120
L20 = 100_000


def mu(x):
    """Fuerza de mortalidad de Makeham de la SULT."""
    return A + B * np.power(C, x)


def tpx(t, x):
    """Probabilidad de que (x) sobreviva t años (exacta, ley de Makeham)."""
    return np.exp(-A * t - B * np.power(C, x) * (np.power(C, t) - 1) / log(C))


def sult(selecta=False):
    """Tabla por edad entera 20-120 con lx, dx, qx, px y mu. selecta=True agrega q[x], q[x]+1 (período selecto de 2
    años de la SULT: q[x]+j = 0,9^(2-j) q(x+j))."""
    x = np.arange(EDAD_MIN, EDAD_MAX + 1)
    lx = L20 * tpx(x - EDAD_MIN, EDAD_MIN)
    px = tpx(1, x)
    px[-1] = 0.0
    qx = 1 - px
    df = pd.DataFrame({"x": x, "lx": lx, "dx": lx * qx, "qx": qx, "px": px, "mu": mu(x)})
    if selecta:
        df["q_sel0"] = 0.9 ** 2 * qx
        df["q_sel1"] = 0.9 * np.append(qx[1:], 1.0)
    return df


def _leer(nombre):
    local = AQUI / f"{nombre}.csv"
    return pd.read_csv(local if local.exists() else URL + f"{nombre}.csv")


def poblacion():
    """País del curso, 1950-2024: anio, edad (0-100; 100 = 100 y más), sexo, poblacion (al 1 de enero),
    exposicion (años-persona del año) y defunciones."""
    return _leer("poblacion")


def nacimientos():
    """Nacimientos por grupo quinquenal de edad de la madre (15-19 a 45-49) y mujeres de ese grupo, 1950-2024."""
    return _leer("nacimientos")


def censo2020():
    """Censo 2020 por edad simple y sexo: la población verdadera y la declarada (con atracción de los dígitos 0 y 5)."""
    return _leer("censo2020")


def infantil2020():
    """Defunciones de menores de un año en 2020 por mes de edad (1 a 12)."""
    return _leer("infantil2020")


def regiones2020():
    """Norte y Sur en 2020: población y defunciones por edad simple y sexo (para estandarizar)."""
    return _leer("regiones2020")


def experiencia():
    """Experiencia de la cartera de vida individual de Seguros Ejemplo, 2019-2023: edad (30-90), exposición central
    (años-persona) y defunciones."""
    return _leer("experiencia")
