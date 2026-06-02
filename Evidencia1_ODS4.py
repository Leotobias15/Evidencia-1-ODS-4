# Importar librerías necearias
import numpy as np
import streamlit as st
import pandas as pd

# Insertamos título
st.write(''' # Evidencia 1: Optimización y Modelado de Recursos Educativos
(ODS 4) ''')
# Insertamos texto con formato
st.markdown("""
Esta aplicación utiliza **Machine Learning** para estimar la tasa de finalización de educación media superior en Chile a partir de la inversión anual por estudiante, contribuyendo al análisis y toma de decisiones relacionadas con el **ODS 4: Educación de Calidad**.
""")
# Insertamos una imagen
st.image("educacion.jpg", caption="Relación entre inversión educativa por estudiante y tasa de finalización de educación media superior en Chile.")


# Definimos cómo ingresará los datos el usuario
# Usaremos un deslizador
st.sidebar.header("simulador de inversión educativa")
# Definimos los parámetros de nuestro deslizador:
  # Límite inferior: 2500
  # Límite superior: 8500
  # Valor inicial: 5000
temp_input = st.sidebar.slider("Inversión anual por estudiante (USD PPP)", 2500.0, 8500.0, 5000.0)

# Cargamos el archivo con los datos (.csv)
df =  pd.read_csv('Datos_Limpio', encoding='latin-1')
# Seleccionamos las variables
x = df[['Inversión ']]
y = df['Termino']

# Creamos y entrenamos el modelo
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
LR = LinearRegression()
LR.fit(x,y)

# Hacemos la predicción con el modelo y la inversión seleccionada por el usuario
b1 = LR.coef_
b0 = LR.intercept_
prediccion = b0 + b1[0]*temp_input

# Presentamos los resultados
st.subheader('Tasa estimada de finalización educativa en el nivel medio superior')
st.write(f'La tasa estimada de finalización es: {prediccion:.2f}%')

if prediccion < 75:
        st.success("Escenario de bajo impacto educativo.")
elif prediccion < 85:
        st.warning("Escenario de impacto educativo moderado.")
else:
        st.error("Escenario de alto impacto educativo.")
