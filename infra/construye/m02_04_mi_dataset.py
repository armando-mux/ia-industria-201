"""Constrúyelo tú (M02-04): tu propio dataset de la línea.

Lo construyes paso a paso: en cada PASO del lab te dan un bloque de código.
Pégalo debajo del comentario de ese paso, guarda y ejecuta desde infra/:

    docker compose --profile lab run --rm --no-deps --entrypoint python lab -W ignore /construye/m02_04_mi_dataset.py
"""
import sqlite3

import pandas as pd

# --- PASO 1: leer las dos bases (ya está hecho) ------------------------------
def leer(base, consulta):
    with sqlite3.connect(f"file:/data/{base}?mode=ro", uri=True) as con:   # solo lectura
        return pd.read_sql_query(consulta, con)

lecturas = leer("historial.sqlite", "SELECT pieza_id, ts, temperatura_c, vibracion_mm_s, corriente_a FROM lecturas")
inspecciones = leer("calidad.sqlite", "SELECT pieza_id, ts_pieza, defecto FROM inspecciones")
print(f"histórico: {len(lecturas)} registros   calidad: {len(inspecciones)} inspecciones")

# --- PASO 2: unir solo por identificador ---------------------------------------
por_id = lecturas.merge(inspecciones, on="pieza_id")
inspecciones_por_id = inspecciones.groupby("pieza_id").size()
print(f"unión por pieza_id: {len(por_id)} filas")
print(f"identificadores con más de una inspección: {int((inspecciones_por_id > 1).sum())}")

# Un identificador que calidad ha marcado unas veces como buena y otras como defectuosa
resultados = inspecciones.groupby("pieza_id")["defecto"].nunique()
ejemplo = resultados[resultados < 1].index[0]
print(ejemplo)
filas = por_id[por_id["pieza_id"] == ejemplo][["pieza_id", "ts", "ts_pieza", "defecto"]]
print(f"{ejemplo}: {len(filas)} filas en la unión; las primeras:")
print(filas.head(6).to_string(index=False))

# --- PASO 4: unir por identificador y hora -------------------------------------
# (pega aquí el bloque del paso 4)

# --- PASO 5: guardar el dataset ------------------------------------------------
# (pega aquí el bloque del paso 5)
