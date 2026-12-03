# #importar archivos csv y leerlo con python

# import csv
# import statistics

# with open("envios_40_registros.csv", "r", encoding= "utf-8-sig") as archivo:
#     lector = csv.DictReader(archivo)

#     for envio in lector:
#         print (envio["guia"], envio["estado"], envio["dias_registrados"])

# #leer y recorrer los archivos csv

# import csv

# with open("envios_40_registros.csv", "r", encoding= "utf-8-sig") as archivo:
#     lector = csv.DictReader(archivo)

#     for envio in lector:
#         print("Guia:", envio["guia"])
#         print("Estado:", envio["estado"])

# #calcular moda y la medioa de los tiempos de entrega de los envios

# import csv
# import statistics

# dias_registrados = []

# with open("envios_40_registros.csv", "r", encoding="utf-8-sig") as archivo:
#     lector = csv.DictReader(archivo)
#     for envio in lector:
#         dias_registrados.append(float(envio["dias_registrados"]))

#         moda = statistics.mode (dias_registrados)
#         mediana = statistics.median(dias_registrados)

#         print("La moda de los tiempos de entrega es:", moda)
#         print("La mediana de los tiempos de entrega es:", mediana)

#generar graficas con matplotlib 
 
import csv
import matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter
 
# Ubicar el archivo CSV en la misma carpeta del programa
ruta = Path(__file__).resolve().parent / "envios_40_registros.csv"
 
# Leer los datos del CSV
estados = []
 
with open(ruta, "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)
 
    for fila in lector:
        estados.append(fila["estado"].strip())
 
# Contar los estados
conteo = Counter(estados)
 
# Definir categorías
categorias = ["Entregado", "Devuelto", "En ruta"]
cantidades = [conteo[estado] for estado in categorias]
 
# Calcular porcentajes
total = sum(cantidades)
porcentajes = [(cantidad / total) * 100 for cantidad in cantidades]
 
# Crear gráfico
 
import csv
import statistics
import matplotlib.pyplot as plt
 
plt.figure(figsize=(10, 6))
 
barras = plt.bar(
    categorias,
    cantidades,
    color=["seagreen", "indianred", "cornflowerblue"],
    edgecolor="black",
    linewidth=1
)
 
# Agregar cantidades y porcentajes
for barra, cantidad, porcentaje in zip(
    barras, cantidades, porcentajes
):
    plt.text(
        barra.get_x() + barra.get_width() / 2,
        barra.get_height() + 0.3,
        f"{cantidad} pedidos\n({porcentaje:.1f}%)",
        ha="center",
        fontsize=11,
        fontweight="bold"
    )
 
# Personalizar gráfico
plt.title("Distribución de Estados de los Envíos",
          fontsize=16, fontweight="bold", pad=18)
 
plt.xlabel("Estado del pedido", fontsize=12)
plt.ylabel("Cantidad de pedidos", fontsize=12)
 
plt.ylim(0, max(cantidades) + 5)
 
plt.grid(axis="y", linestyle="--", alpha=0.4)
 
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)
 
plt.tight_layout()
plt.show()
 
# Mostrar resultados en consola
print("\nRESUMEN DE ESTADOS DE ENVÍOS")
print("----------------------------")
 
for estado, cantidad, porcentaje in zip(
    categorias, cantidades, porcentajes
):
    print(f"{estado}: {cantidad} ({porcentaje:.1f}%)")
 
print(f"Total de envíos: {total}")