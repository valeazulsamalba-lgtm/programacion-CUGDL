import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


df_titanic = sns.load_dataset("titanic")

df_titanic['supervivencia'] = df_titanic['survived'].map({0: 'No Sobrevivio', 1: 'Sobrevivio'})

print("Conteo de supervivencia en la poblacion base:")
print(df_titanic['supervivencia'].value_counts())

# Definir evento de interes: Probabilidad de haber sobrevivido
p_sobrevivir = (df_titanic['supervivencia'] == 'Sobrevivio').mean()

# Definir numero de muestras (pasajeros elegidos al azar)
n_pasajeros = 15

print(f"\nProbabilidad base de sobrevivir (p): {p_sobrevivir:.4f} ({p_sobrevivir*100:.2f}%)")
print(f"Numero de ensayos por muestra (n): {n_pasajeros}")

# Variables de k (de 0 a 15 pasajeros sobrevivientes en el grupo)
k_valores = np.arange(0, n_pasajeros + 1)

# Calcular probabilidades
p_binomial = stats.binom.pmf(k_valores, n=n_pasajeros, p=p_sobrevivir)

# Generar grafica de distribucion
sns.set_theme(style='darkgrid')
plt.figure(figsize=(9, 5))
plt.stem(k_valores, p_binomial, basefmt=" ")
plt.title(f"Distribución binomial de pasajeros sobrevivientes en una muestra de n = {n_pasajeros}")
plt.xlabel("Número de pasajeros sobrevivientes (k)")
plt.ylabel("Probabilidad P(X = k)")
plt.xticks(k_valores)


# Probabilidad A: P(X = 5)
p_exacto_5 = stats.binom.pmf(5, n=n_pasajeros, p=p_sobrevivir)
print(f"\nP(Exactamente 5 sobrevivientes) = {p_exacto_5:.4f} ({p_exacto_5 * 100:.2f}%)")

# Probabilidad B: P(X <= 3)
p_maximo_3 = stats.binom.cdf(3, n=n_pasajeros, p=p_sobrevivir)
print(f"P(Maximo 3 sobrevivientes) = {p_maximo_3:.4f} ({p_maximo_3 * 100:.2f}%)")

# Probabilidad C: P(X >= 8)
p_al_menos_8 = stats.binom.sf(7, n=n_pasajeros, p=p_sobrevivir)
print(f"P(Al menos 8 sobrevivientes) = {p_al_menos_8:.4f} ({p_al_menos_8 * 100:.2f}%)")

# Media teorica (valor esperado) = n * p
media_teorica = stats.binom.mean(n=n_pasajeros, p=p_sobrevivir)
print(f"\nEn promedio, esperamos encontrar {media_teorica:.2f} sobrevivientes por cada {n_pasajeros} pasajeros analizados.")

# Desviacion estandar teorica
std_teorica = stats.binom.std(n=n_pasajeros, p=p_sobrevivir)
print(f"Desviación estándar esperada: {std_teorica:.2f} pasajeros.")

plt.show()