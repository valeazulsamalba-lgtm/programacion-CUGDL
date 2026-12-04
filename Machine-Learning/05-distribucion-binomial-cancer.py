import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
import seaborn as sns
from scipy import stats

data_cancer = load_breast_cancer()
df_cancer = pd.DataFrame(data_cancer, columns = data_cancer.feature_names)

#agregar columna para target
df_cancer['target'] = data_cancer.target
df_cancer['diagnostico'] = df_cancer['target'].map({0: 'Maligno', 1:'Benigno'})

#print(df_cancer.head())

print("Conteo de diagnosticos en la poblacion base: ")
print(df_cancer['diagnostico'].value_counts())

#definir evento de interes
p_maligno = (df_cancer['diagnostico'] == 'Maligno').mean()

#Deinir numero de muestras
n_pacientes = 15

print(f"Probabilidad base de tumor maligno (p): {p_maligno:.4f} ({p_maligno*100:.2f}%)")
print(f"Numero de ensayos por muestra (n): {n_pacientes}")

#Variables de k (de 0 a 15 pacientes malignos en el grupo)
k_valores = np.arange(0, n_pacientes + 1)

#Calcular probabilidades

p_binomial = stats.binom.pmf(k_valores, n=n_pacientes, p=p_maligno)

#Generar grafica de distribucion
sns.set_theme(style = 'darkgrid') #le cambia el color del fondo
plt.figure(figsize=(9,5))
plt.stem(k_valores, p_binomial, basefmt=" ")
plt.title(f"Distribucion binomial pacientes con tumor maligno en una muestra de n = {n_pacientes}")
plt.xlabel("Numero de pacientes con Tumor Maligno (k)")
plt.ylabel("Probabilidad P(X = k)")
plt.xticks(k_valores)
plt.show()

#probabilidad A P(X = 5)
p_exacto_5 = stats.binom.pmf(5, n = n_pacientes, p = p_maligno)
print(f"P(Exactamente 5 malignos) = {p_exacto_5:.4} ({p_exacto_5 * 100:.2f}%)")

#Probabilidad B P(X <= 3)
p_maximo_3 = stats.binom.cdf(3, n=n_pacientes, p=p_maligno)
print(f"P(Maximo 3 malignos) = {p_maximo_3:.4} ({p_maximo_3 * 100:.2f}%)")


#Probabilidad C P(X >= 8)
p_al_menos_8 = stats.binom.sf(7, n = n_pacientes, p = p_maligno)
print(f"P(Al menos 8 sean malignos) = {p_al_menos_8:.4} ({p_al_menos_8 * 100:.2}%)")

#Media teorica valor esperado (media) = n*p
media_teorica = stats.binom.mean(n = n_pacientes, p = p_maligno)
print(f"En promedio, esperamos encontrar {media_teorica:.2f} pacientes con tumor maligno por cada {n_pacientes} analizados")

#Desviacion estandar teorica
str_teorica = stats.binom.std(n = n_pacientes, p = p_maligno)
print(f"Desviacion estandar esperada: {str_teorica:.2f} pacientes.")