import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="INPC México", layout="wide")


@st.cache_data
def cargar():
    df = pd.read_parquet("data/clean/inpc_limpio.parquet")
    df["fecha"] = pd.to_datetime(df["fecha"])
    return df


df = cargar()

st.title("Inflación en México: INPC")
st.caption("Fuente: INEGI. Índice nacional de precios al consumidor mensual, base 2ª quincena de julio 2018.")

conceptos = sorted(df["concepto"].unique())
seleccion = st.sidebar.multiselect("Conceptos", conceptos, default=["INPC general"])
medida = st.sidebar.radio("Medida", ["Variación anual (%)", "Variación mensual (%)", "Índice"])
columnas = {
    "Variación anual (%)": "var_anual_pct",
    "Variación mensual (%)": "var_mensual_pct",
    "Índice": "indice",
}
columna = columnas[medida]

fecha_min = df["fecha"].min().date()
fecha_max = df["fecha"].max().date()
rango = st.sidebar.slider(
    "Periodo",
    min_value=fecha_min,
    max_value=fecha_max,
    value=(fecha_min, fecha_max),
    format="YYYY-MM",
)

ultimo = df[df["concepto"] == "INPC general"].sort_values("fecha").iloc[-1]
st.subheader(f"Último dato disponible: {ultimo['fecha']:%Y-%m}")
c1, c2, c3 = st.columns(3)
c1.metric("Inflación anual", f"{ultimo['var_anual_pct']:.2f} %")
c2.metric("Variación mensual", f"{ultimo['var_mensual_pct']:.2f} %")
c3.metric("Índice INPC", f"{ultimo['indice']:.3f}")

if not seleccion:
    st.info("Elige al menos un concepto en la barra lateral.")
    st.stop()

datos = df[
    df["concepto"].isin(seleccion)
    & df["fecha"].between(pd.Timestamp(rango[0]), pd.Timestamp(rango[1]))
].dropna(subset=[columna])

grafica = (
    alt.Chart(datos)
    .mark_line()
    .encode(
        x=alt.X("fecha:T", title="Fecha"),
        y=alt.Y(f"{columna}:Q", title=medida, scale=alt.Scale(zero=False)),
        color=alt.Color("concepto:N", title="Concepto", scale=alt.Scale(scheme="category10")),
        tooltip=["fecha:T", "concepto:N", alt.Tooltip(f"{columna}:Q", title=medida, format=".3f")],
    )
    .properties(height=450)
    .interactive()
)
st.altair_chart(grafica, use_container_width=True)

with st.expander("Ver datos"):
    st.dataframe(datos.sort_values(["concepto", "fecha"], ascending=[True, False]), use_container_width=True)

