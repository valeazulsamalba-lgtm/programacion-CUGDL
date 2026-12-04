#Algoritmo knn

import pandas as pd 
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

iris = load_iris()
X = iris.data
y = iris.target 
target_names = iris.target_names

#dividir dataset en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y )

#prepocesamiento 
scaller = StandardScaler()
X_train_scaler = scaller.fit_transform(X_train)
X_test_scaler = scaller.transform(X_test)

#entrenamiento del modelo knn
knn_model = KNeighborsClassifier(n_neighbors=5, metric='minkowski', p=2)
knn_model.fit(X_train_scaler, y_train)

#prediccion e inferencia
y_predict_knn = knn_model.predict(X_test_scaler)

#evaluar el rendimiento del modelo
acc_knn = accuracy_score(y_test, y_predict_knn)
cm_knn = confusion_matrix(y_test, y_predict_knn)

#visualizacion de resultados
print("--Resultados del modelo KNN para clasificacion de Iris--")
print(f"Accuracy del modelo (k=5): {acc_knn:.4f}\n")
print("Matriz de confusion")
print(pd.DataFrame(cm_knn, index=target_names, columns=target_names))
print("Reporte de clasificacion")
print(classification_report(y_test, y_predict_knn, target_names=target_names))
