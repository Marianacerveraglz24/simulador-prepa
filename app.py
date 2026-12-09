import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="¿Dónde pongo la próxima preparatoria?", layout="wide")
st.title("¿Dónde pongo la próxima preparatoria?")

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

umbral_km = st.slider(
    "Una prepa queda lejos a partir de (km)", min_value=1, max_value=20, value=5
)

lejanas = localidades[localidades["km_prepa"] > umbral_km].copy()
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
col1.metric(
    f"Jóvenes de 15 a 17 que viven a más de {umbral_km} km",
    f"{int(lejanas['jovenes_15a17'].sum()):,}",
)
col2.metric(f"Localidades a más de {umbral_km} km", f"{len(lejanas):,}")
col3.metric("Preparatorias", f"{len(prepas):,}")

st.markdown(
    f"🔴 Localidades a más de {umbral_km} km de una preparatoria · 🔵 Preparatorias"
)
st.map(puntos, latitude="lat", longitude="lon", color="color", size="tamano")
