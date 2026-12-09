import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="¿Dónde pongo la próxima preparatoria?", layout="wide")
st.title("¿Dónde pongo la próxima preparatoria?")

UMBRAL_KM = 5
ROJO = "#E0393E"
AZUL = "#1F6FEB"


@st.cache_data
def cargar_datos():
    localidades = pd.read_csv("localidades_yucatan.csv", encoding="utf-8")
    prepas = pd.read_csv("preparatorias_yucatan.csv", encoding="utf-8")
    localidades = localidades.dropna(subset=["lat", "lon", "km_prepa"])
    prepas = prepas.dropna(subset=["lat", "lon"])
    return localidades, prepas


localidades, prepas = cargar_datos()

lejanas = localidades[localidades["km_prepa"] > UMBRAL_KM].copy()
lejanas["color"] = ROJO
prepas_mapa = prepas.copy()
prepas_mapa["color"] = AZUL

# Tamaño del punto en metros: las localidades crecen con la cantidad de jóvenes.
lejanas["tamano"] = 300 + 60 * np.sqrt(lejanas["jovenes_15a17"].clip(lower=0))
prepas_mapa["tamano"] = 400

puntos = pd.concat(
    [lejanas[["lat", "lon", "color", "tamano"]], prepas_mapa[["lat", "lon", "color", "tamano"]]],
    ignore_index=True,
)

col1, col2, col3 = st.columns(3)
col1.metric(f"Localidades a más de {UMBRAL_KM} km", f"{len(lejanas):,}")
col2.metric("Jóvenes de 15 a 17 en ellas", f"{int(lejanas['jovenes_15a17'].sum()):,}")
col3.metric("Preparatorias", f"{len(prepas):,}")

st.markdown(
    f"🔴 Localidades a más de {UMBRAL_KM} km de una preparatoria · 🔵 Preparatorias"
)
st.map(puntos, latitude="lat", longitude="lon", color="color", size="tamano")
