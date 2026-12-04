import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.datasets import load_iris

#cargar dataset
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species']= pd.Categorical.from_codes(iris.target, iris.target_names)

print("Encabezado del dataset")
print(df.head())

# #seleccionar una variable aleatoria
# variable = df['sepal length (cm)']

# #estimacion de parametros a trabajar (media y desviacion estandar)
# mu, sigma = variable.mean(), variable.std()

# #generar puntos para evaluar
# x = np.linspace(variable.min() - 1, variable.max() + 1, 100)
# pdf_teorica = stats.norm.pdf(x, loc=mu, scale=sigma)
# print(sigma, mu)

# p_menor_5 = stats.norm.cdf(5.0, loc=mu, scale=sigma)
# p_mayor_6_2 = stats.norm.cdf(6.2, loc=mu, scale=sigma)
# p_5_1_x_6_5 = stats.norm.cdf(6.5, loc=mu, scale=sigma) - stats.norm.cdf(5.1, loc=mu, scale=sigma)

# print(f"P(X<5.0cm) = {p_menor_5:.4f} ({p_menor_5 * 100:.2f}%)")
# print(f"P(X > 6.2 cm) = {p_mayor_6_2:.4f} ({p_mayor_6_2 * 100:.2f}%)")
# print(f"P(5.1 < X < 6.5) = {p_5_1_x_6_5:.4f} ({p_5_1_x_6_5 * 100:.2f}%)")

# # generar el grafico
# plt.figure(figsize=(8, 4))
# sns.histplot(variable, kde=True, stat="density", color="skyblue", label="Datos reales")
# plt.plot(x, pdf_teorica, 'r--', lw=2, label="normal teorica")
# plt.title("distribucion normal sepal length vs distribucion ajustada")
# plt.xlabel("sepal length (cm)")
# plt.ylabel("densidad de probabilidad")
# plt.legend()
# plt.show()

#variable 2

# variable = df['sepal width (cm)']
# mu, sigma = variable.mean(), variable.std()
# x = np.linspace(variable.min() - 1, variable.max() + 1, 100)
# pdf_teorica = stats.norm.pdf(x, loc=mu, scale=sigma)
# print(sigma, mu)

# p_menor_3_0_5 = stats.norm.cdf(3.05, loc=mu, scale=sigma)
# p_mayor_3_5 = 1 - stats.norm.cdf(3.5, loc=mu, scale=sigma)
# p_3_1x_3_7 = stats.norm.cdf(3.7, loc=mu, scale=sigma) - stats.norm.cdf(3.1, loc=mu, scale=sigma)

# print(f"P(X<3.05cm) = {p_menor_3_0_5:.4f} ({p_menor_3_0_5 * 100:.2f}%)")
# print(f"P(X > 3.5 cm) = {p_mayor_3_5:.4f} ({p_mayor_3_5 * 100:.2f}%)")
# print(f"P(3.1 < X < 3.7) = {p_3_1x_3_7:.4f} ({p_3_1x_3_7 * 100:.2f}%)")

# plt.figure(figsize=(8, 4))
# sns.histplot(variable, kde=True, stat="density", color="skyblue", label="Datos reales")
# plt.plot(x, pdf_teorica, 'r--', lw=2, label="normal teorica")
# plt.title("distribucion normal sepalo width vs distribucion ajustada")
# plt.xlabel("sepal width (cm)")
# plt.ylabel("densidad de probabilidad")
# plt.legend()
# plt.show()

#variable 3
# variable = df['petal length (cm)']
# mu, sigma = variable.mean(), variable.std()
# x = np.linspace(variable.min() - 1, variable.max() + 1, 100)
# pdf_teorica = stats.norm.pdf(x, loc=mu, scale=sigma)
# print(mu)

# p_menor_3 = stats.norm.cdf(3.0, loc=mu, scale=sigma)
# p_mayor_5 = 1 - stats.norm.cdf(5, loc=mu, scale=sigma)
# p_2_0x_4_5 = stats.norm.cdf(4.5, loc=mu, scale=sigma) - stats.norm.cdf(2.0, loc=mu, scale=sigma)

# print(f"P(X<3.0cm) = {p_menor_3:.4f} ({p_menor_3 * 100:.2f}%)")
# print(f"P(X > 5 cm) = {p_mayor_5:.4f} ({p_mayor_5 * 100:.2f}%)")
# print(f"P(2.0 < X < 4.5) = {p_2_0x_4_5:.4f} ({p_2_0x_4_5 * 100:.2f}%)")

# plt.figure(figsize=(8, 4))
# sns.histplot(variable, kde=True, stat="density", color="skyblue", label="Datos reales")
# plt.plot(x, pdf_teorica, 'r--', lw=2, label="normal teorica")
# plt.title("distribucion normal petal length vs distribucion ajustada")
# plt.xlabel("petal length (cm)")
# plt.ylabel("densidad de probabilidad")
# plt.legend()
# plt.show()

#variable 4
variable = df['petal width (cm)']
mu, sigma = variable.mean(), variable.std()
x = np.linspace(variable.min() - 1, variable.max() + 1, 100)
pdf_teorica = stats.norm.pdf(x, loc=mu, scale=sigma)

print(mu)

p_menor_1 = stats.norm.cdf(1.0, loc=mu, scale=sigma)
p_mayor_1_5 = 1 - stats.norm.cdf(1.5, loc=mu, scale=sigma)
p_0_5x_1_8 = stats.norm.cdf(1.8, loc=mu, scale=sigma) - stats.norm.cdf(0.5, loc=mu, scale=sigma)

print(f"P(X<1.0cm) = {p_menor_1:.4f} ({p_menor_1 * 100:.2f}%)")
print(f"P(X > 1.5 cm) = {p_mayor_1_5:.4f} ({p_mayor_1_5 * 100:.2f}%)")
print(f"P(0.5 < X < 1.8) = {p_0_5x_1_8:.4f} ({p_0_5x_1_8 * 100:.2f}%)")

# plt.figure(figsize=(8, 4))
# sns.histplot(variable, kde=True, stat="density", color="skyblue", label="Datos reales")
# plt.plot(x, pdf_teorica, 'r--', lw=2, label="normal teorica")
# plt.title("distribucion normal petal width vs distribucion ajustada")
# plt.xlabel("petal width (cm)")
# plt.ylabel("densidad de probabilidad")
# plt.legend()
# plt.show()