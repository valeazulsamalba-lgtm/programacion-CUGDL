import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

#Generar dataset a trabajar
X, y_real = make_blobs(
    n_samples=300, 
    centers=4,
    cluster_std=0.60,
    random_state=42 
)

#Preprocesamiento: estandarizacion
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

#algoritmo
kmeans = KMeans(
    n_clusters=4,
    init="k-means++",
    n_init=10,
    max_iter=300,
    random_state=42
)

#Ejecución del modelo a los datos y predecir los cluster
etiquetas = kmeans.fit_predict(X_scaled)
centroides = kmeans.cluster_centers_

plt.figure(figsize=(9,7))
plt.scatter(X_scaled[:,0], X_scaled[:,1], c=etiquetas, cmap='BuPu', s=50, alpha=0.80)
plt.scatter(centroides[:,0], centroides[:,1], c='red', s=200, marker='x', label='centroides')
plt.title('Algoritmo K-Means')
plt.xlabel('Caracteristica 1(datos estandarizados)')
plt.ylabel('Caracteristica 2(datos estandarizados)')
plt.legend()
plt.grid(True)
plt.show()