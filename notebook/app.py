import streamlit as st
import pandas as pd
import plotly.express as px

# Leer el archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Encabezado
st.header("Cuadro de mandos de vehículos")

# Botón para mostrar histograma
if st.button("Mostrar histograma"):
    fig = px.histogram(car_data, x="odometer")
    st.write("Histograma de kilometraje de los vehículos")
    st.plotly_chart(fig)

# Botón para mostrar gráfico de dispersión
if st.button("Mostrar gráfico de dispersión"):
    fig = px.scatter(car_data, x="odometer", y="price")
    st.write("Gráfico de dispersión: precio vs kilometraje")
    st.plotly_chart(fig)






