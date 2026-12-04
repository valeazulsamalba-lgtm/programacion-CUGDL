import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns 

ruta= "WB_KNOMAD.csv"
df_datos = pd.read_csv(ruta)

# print(df_datos)
# print(df_datos.head())
# print(df_datos.shape)
# print(df_datos.info)
# print(df_datos.describe())
# print(df_datos.isnull().sum())
# print(df_datos["TIME_PERIOD"].value_counts())
# print(df_datos["AGG_METHOD_LABEL"].value_counts())

# 09092026

df_datos_nuevo= df_datos.iloc[2:].reset_index(drop=True)
df_datos_nuevo.to_csv("wb_nuevo.csv", index=False)
# print(df_datos_nuevo.head())

#grafica dispersion
plt.scatter(df_datos_nuevo["TIME_PERIOD"], df_datos_nuevo["OBS_VALUE"])
plt.xlabel("Año")
plt.ylabel("Valor observado")
plt.yscale('log')
plt.title("Dispersion de valores por año")
# plt.show()

# print(df_datos_nuevo.info)
# print(df_datos_nuevo.columns)  #nombre de las variables
# print(df_datos_nuevo.dtypes)  #tipo de datos de cada columna
# print(df_datos_nuevo.duplicated().sum())  #ver cantidad de duplicados
# duplicados=df_datos_nuevo[df_datos_nuevo.duplicated()]  #obtener nombre duplicados
# print(duplicados)  #mostrar los duplicados
# df_datos_nuevo.drop_duplicates() #eliminar duplicados


