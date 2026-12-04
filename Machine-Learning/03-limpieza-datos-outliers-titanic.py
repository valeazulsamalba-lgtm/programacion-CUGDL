#Limpieza de datos
import pandas as pd
import numpy as np
import seaborn as sns

df = sns.load_dataset('titanic')

#Visualizar contenido
print(df.head())
#print(df.info())
#print(df.isnull().sum())

duplicados = df.duplicated().sum()
print(duplicados)
df = df.drop_duplicates()
duplicados = df.duplicated().sum()
print(duplicados)

#Eliminar columnas irrelevantes (alive, who, adult_male, deck, embarked)
columnas_eliminar = ["deck", "alive", "who", "adult_male", "embarked", "pclass"]
df = df.drop(columns=columnas_eliminar)

print("Columnas restantes despues de eliminar:")
print(df.columns.to_list())

#trabajar con datos faltantes o imputar datos faltantes
df["age"] = df.groupby("class")["age"].transform(lambda x: x.fillna(x.median()))

print("Verificar si quedan valores nulos:")
print(df.isnull().sum())

#Quittar posibles espacios en blanco dentro de embark_town
df["embark_town"] = df["embark_town"].str.strip()

#Convertir a categoria las siguientes variables sex, class, embark_town, alone
columnas_categorias = ["sex", "class", "embark_town", "alone"]
for col in columnas_categorias:
    df[col] = df[col].astype("category")

#Convertir edad en valor entero
df["age"] = df["age"].round().astype(int)

print("Tipos de datos")
print(df.dtypes)

#Valores atipicos mediante cuartiles

Q1 = df["fare"].quantile(.25)
Q2 = df["fare"].quantile(.50)
Q3 = df["fare"].quantile(.75)

IQR =Q3-Q1

limite_superior = Q3 + 1.5 * IQR
limite_inferior = Q1 - 1.5 * IQR

print(f"Limite superior de tarifas: {limite_superior}")
print(f"Limite inferior de tarifas: {limite_inferior}")
print(f"Q1= {Q1}, Q3= {Q3}, IQR= {IQR}")

#Filtro de valores atipicos
df["fare"] = np.where(
    df["fare"]>limite_superior, limite_superior, df["fare"]
)
df["fare"] = np.where(
    df["fare"]<limite_inferior, limite_inferior, df["fare"]
)

print(f"valor maximo de tarifa austada: {df["fare"].max():.2}")

print("Resumen estadistico del dataset limpio")
print(df.describe())
print(df.info())

rangos = [0, 12, 17, 59, 100]
etiquetas = ["Niño", "Adolescente", "Adulto", "Adulto Mayor"]
df["rango_edad"] = pd.cut(df["age"], bins=rangos, labels=etiquetas, include_lowest=True)

# 1. Probabilidad / Porcentaje de supervivencia por Sexo
supervivencia_sexo = df.groupby("sex")["survived"].mean() * 100
print("--- Porcentaje de Supervivencia por Sexo ---")
print(supervivencia_sexo.round(2).astype(str) + "%")

# 2. Probabilidad / Porcentaje de supervivencia por Clase
supervivencia_clase = df.groupby("class")["survived"].mean() * 100
print("--- Porcentaje de Supervivencia por Clase ---")
print(supervivencia_clase.round(2).astype(str) + "%")

# 3. Probabilidad / Porcentaje de supervivencia por Rango de Edad
supervivencia_edad = df.groupby("rango_edad")["survived"].mean() * 100
conteo_sobrevivientes_edad = df.groupby("rango_edad")["survived"].sum()

print("--- Porcentaje de Supervivencia por Rango de Edad ---")
print(supervivencia_edad.round(2).astype(str) + "%")

print("--- Total Absoluto de Sobrevivientes por Rango de Edad ---")
print(conteo_sobrevivientes_edad)
