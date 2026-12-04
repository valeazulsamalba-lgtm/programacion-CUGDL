import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns 

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_squared_error, mean_absolute_error, r2_score
)

#generar conjuntos datos aleatorios, salarios y anhos de experiencia

np.random.seed(42)
anhos_experiencia = np.random.uniform(1, 10, 100)
salario = 25000 + (anhos_experiencia * 8500) + np.random.normal(0, 5000, 100)

df_reg = pd.DataFrame({'Experiencia' : anhos_experiencia, 'Salario': salario})
df_reg.head()
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df_reg, x='Experiencia', y='Salario', color='red')

plt.title('Anhos de Experiencia vs Salario')
plt.xlabel('Anhos de Experiencia')
plt.ylabel('Salario $')
plt.grid(True)
# plt.show()

#Separar las variables en explicativa (x) y objetivo (y)
x = df_reg[['Experiencia']]
y = df_reg['Salario']

#separar el dataset para entrenamiento 80% y pruebas 20%
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

#ajustar el modelo ols
modelo_lineal = LinearRegression()
modelo_lineal.fit(x_train, y_train)

#coeficientes
print(f"Intercepto (Beta 0): ${modelo_lineal.intercept_:.2f}")
print(f"Pendientes (Beta 1): ${modelo_lineal.coef_[0]:.2f} por anhos de experiencia")

#predicciones

y_pred = modelo_lineal.predict(x_test)

#grafica de la recta

plt.figure(figsize=(7, 5))
plt.scatter(x_test, y_test, color='black', label="Datos reales (test)")
plt.plot(x_test, y_pred, color='red', linewidth=2, label="Linea de regresion")
plt.title('regresion lineal: expeeriencia vs salario')
plt.legend()
# plt.show()

#metricas de evaluacion

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"MAE: ${mae:.2f}")
print(f"RMSE: ${rmse:.2f}")
print(f"R2: ${r2:.2f}")