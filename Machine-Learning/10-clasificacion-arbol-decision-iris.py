#arboles de decisión

import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

df = sns.load_dataset("iris")

#limpieza rapida de datos verificar datos nulos y dupllicados

duplicados = df.duplicated().sum()
df = df.drop_duplicates()

df.isnull().sum()

#separar las variables indendientes (x) y objetivo(y)
X = df.drop(columns=["species"]) #caracteristicas
y = df["species"] #etiquetas objetivo

# #dividir el dataset en datos de entrenamiento 70% y datos de prueba 30%
# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.3, random_state =42, stratify=y)

#60% 40%
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.6, random_state=42, stratify=y
)
print(f"Tamaño del conjunto para entrenamiento: {X_train.shape[0]} muestras")
print(f"Tamaño del conjunto de pruebas: {X_test.shape[0]} muestras")

#entrenamiento del modelo árbol de decisiones
modelo = DecisionTreeClassifier(
    criterion="gini", max_depth=3, random_state=42
)

modelo.fit(X_train, y_train)

#metras de evaluación
y_pred = modelo.predict(X_test)
exactitud = accuracy_score(y_test, y_pred)
print(f"Metrica de exactitud del modelo (Accuracy). {exactitud:.4f}")
print("reporte de clasificación")
print(classification_report(y_test, y_pred))

#matriz de confusión
matriz_conf = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(10, 7))
sns.heatmap(
    matriz_conf,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=modelo.classes_,
    yticklabels=modelo.classes_,
)
plt.title("Matriz de confusión")
plt.xlabel("Predicción")
plt.ylabel("Valor real")
plt.tight_layout()
plt.show()

#arbol de decisiones
plt.figure(figsize=(12, 8))
plot_tree(
    modelo,
    feature_names=X.columns,
    class_names=modelo.classes_,
    filled=True,
    rounded=True,
    fontsize=10,
)
plt.title("Estructura del Árbol de Decisión")
plt.show()