import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Cargar datos
data = pd.read_csv("datos_viajes_cluster.csv")

# Ver datos
print("Datos cargados:")
print(data.head())

# Seleccionar variables
X = data[["hora", "trafico", "clima", "tiempo_recorrido"]]

# Crear modelo KMeans
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X)

# Agregar cluster al dataset
data["cluster"] = kmeans.labels_

print("\nDatos con clusters:")
print(data)

# Graficar
plt.scatter(data["hora"], data["tiempo_recorrido"], c=data["cluster"])
plt.xlabel("Hora del día")
plt.ylabel("Tiempo de recorrido")
plt.title("Agrupación de viajes (K-Means)")
plt.show()
