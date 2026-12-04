import matplotlib.pyplot as plt 
import numpy as np
import pandas as pd 
import seaborn as sns 
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import plot_tree
from sklearn.ensemble import RandomForestClassifier

#cargar dataset
df = sns.load_dataset("iris")

#eliminar duplicados
if df.duplicated().sum() > 0:
    df = df.drop_duplicates()

#separar las variables x(caracterisicas), y(objetivo)
X = df.drop(columns=["species"]) #quita especies
y = df["species"] #se queda con especies

#dividir el dataset en entrenamiento 70% y prueba 30%
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=.3, random_state=42, stratify=y
)#stratify objetivo

#entrenamiento del modelo forest

modelo_rf = RandomForestClassifier(
    n_estimators=100, max_depth=3, random_state=42
)

modelo_rf.fit(X_train, y_train)
print("Entrenando modelo random forest")

#prediccion y evaluacion
y_predict_rf = modelo_rf.predict(X_test)

exactitud_rf = accuracy_score(y_test, y_predict_rf)
print(f"Accuracy (Exactitud del modelo:) {exactitud_rf:.4f}\n")
print("Reporte de clasificacion")
print(classification_report(y_test, y_predict_rf))

#matriz de confusion
plt.figure(figsize=(6,4))
sns.heatmap(
    confusion_matrix(y_test, y_predict_rf),
    annot=True,
    fmt="d",
    cmap="Greens",
    xticklabels=modelo_rf.classes_,
    yticklabels=modelo_rf.classes_,
)
plt.title("Matriz de confusion modelo random forest")
plt.xlabel("Prediccion")
plt.ylabel("Valores reales")
plt.tight_layout()
plt.show()

#importancia de las caracteristicas

importancia = pd.Series(
    modelo_rf.feature_importances_, index=X.columns
).sort_values(ascending=False)

plt.figure(figsize=(7,4))
sns.barplot(x=importancia.values, y=importancia.index, palette="viridis")
plt.title("Importancia de las caracteristicas en el modelado")
plt.xlabel("Importancia relativa")
plt.ylabel("Caracteristicas")
plt.tight_layout()
plt.show()

#mostrar arboles

arbol_0 = modelo_rf.estimators_[0]

plt.figure(figsize=(12, 8))
plot_tree(
    arbol_0,
    feature_names= X.columns,
    class_names=modelo_rf.classes_,
    filled=True,
    rounded=True,
    fontsize=10,
)
plt.title("Visualizacion del primer arbol generado con random forest")
plt.show()

#multiples arboles de random forest

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

for i in range(3):
    plot_tree(
        modelo_rf.estimators_[i],
        feature_names=X.columns,
        class_names=modelo_rf.classes_,
        filled=True,
        rounded=True,
        ax=axes[i],
        fontsize=8,
    )
    axes[i].set_title(f"Arbol # {i + 1}")
plt.suptitle(
    "Muestra de arboles generados en el modelo random forest",
    fontsize=16,
    fontweight="bold",
)
plt.tight_layout()
plt.show()