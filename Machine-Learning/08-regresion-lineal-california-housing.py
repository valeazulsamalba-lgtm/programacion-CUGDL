import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


housing = fetch_california_housing(as_frame=True)
df = housing.frame
df_muestra = df.sample(n=2000, random_state=42)

print(df_muestra.head())
print(df_muestra.info())

plt.figure(figsize=(7, 5))
plt.scatter(df_muestra['MedInc'], df_muestra['MedHouseVal'], color='blue', alpha=0.3, label='Datos reales')
plt.title('Ingreso medio vs Valor de la vivienda')
plt.xlabel('Ingreso Medio (MedInc)')
plt.ylabel('Valor de la vivienda (MedHouseVal)')
plt.grid(True)
plt.legend()
plt.show()

x = df_muestra[['MedInc']]
y = df_muestra[['MedHouseVal']]

modelo_lineal = LinearRegression()
modelo_lineal.fit(x, y)

print(f"Intercepto (Beta 0): {modelo_lineal.intercept_[0]:.4f}")
print(f"Coeficiente (Beta 1): {modelo_lineal.coef_[0][0]:.4f}")

y_pred = modelo_lineal.predict(x)

plt.figure(figsize=(7, 5))
plt.scatter(x, y, color='black', alpha=0.4, label='Datos reales')
plt.plot(x, y_pred, color='red', linewidth=2, label='Línea de regresión')
plt.title('Regresión Lineal: Ingreso Medio vs Valor de la Vivienda')
plt.xlabel('Ingreso Medio (MedInc)')
plt.ylabel('Valor de la vivienda (MedHouseVal)')
plt.legend()
plt.grid(True)
plt.show()

mse = mean_squared_error(y, y_pred)
mae = mean_absolute_error(y, y_pred)
r2 = r2_score(y, y_pred)

print(f"MSE: {mse:.4f}")
print(f"MAE: {mae:.4f}")
print(f"R2: {r2:.4f}")