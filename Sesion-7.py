#Ciclo for

guias = ["G001", "G002", "G003", "G004", "G005"]

# for memoria in guias:
#     print("Revisando envio:", memoria)

# #Ciclo for+range

# for consecutivo in range(2):
#     print("Revisando envio:", guias[consecutivo])

# for consecutivo in range(2, 5):
#     print("Revisando envio:", guias[consecutivo])

#Contadores

# contador = 0

# for guia in guias:
#     contador += 1
#     print("Revisando", guia)

# print("Total:", contador)

#Acumuladores

# distancias = [15, 22, 10, 18]

# distancia_total = 0

# for distancia in distancias:
#     distancia_total += distancia

# print("Distancia total:", distancia_total)

# #Contadores de envios 
# #intentos de entrega

# envios = [
#     {"estado": "entregado"},
#     {"estado": "en_ruta"},
#     {"estado": "devuelto"},
#     {"estado": "entregado"},
#     {"estado": "devuelto"},
#     {"estado": "entregado"},
# ]

# entregados = 0
# en_ruta = 0
# devueltos = 0

# for envio in envios:

#     if envio["estado"] == "entregado":
#         entregados += 1

#     elif envio["estado"] == "en_ruta":
#         en_ruta += 1

#     else:
#         devueltos += 1

# #mostrar resultados
# print("Resumen de envios")
# print("entregados:", entregados)
# print("en_ruta:", en_ruta)
# print("devueltos:", devueltos)

#Ciclo while

# guia = "G001"
# intentos = 0
# entregado = False

# while intentos < 3 and entregado == False:
#     intentos += 1

#     print("guia", guia)
#     print("intentos de entrega", intentos)

# resultado = input("se entrego el paquete? (S/N):    ").lower()

# if resultado == "s":
#     entregado = True
# else:
#     entregado = False

# if entregado:
#     print("Envio entregado")
# else:
#     print("Envio devuelto")

#Frecuencias

#Ejercicio de frecuencia de entregas de tiempo

# tiempos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
# grupo_1_3 = 0
# grupo_4_6 = 0
# grupo_7_9 = 0
# grupo_10_12 = 0

# for tiempo in tiempos:
#     if 1 <= tiempo <=3:
#         grupo_1_3 +=1
#     elif 4 <= tiempo <=6:
#         grupo_4_6 +=1
#     elif 7 <= tiempo <=9:
#         grupo_7_9 +=1
#     elif 10 <= tiempo <=12:
#             grupo_10_12 +=1

# print ("REPORTE DE TIEMPOS DE ENTREGA")
# print ("de 1 a 3 días:", grupo_1_3, "entregas")
# print ("de 4 a 6 días:", grupo_4_6, "entregas")
# print ("de 7 a 9 días:", grupo_7_9, "entregas")
# print ("de 10 a 12 días:", grupo_10_12, "entregas")

#Brief_reto sesion 7

#1. Preparacipon de datos

flota = [
    {"codigo": "V-101", "km": 320},
    {"codigo": "V-102", "km": 780},
    {"codigo": "V-103", "km": 1250},
    {"codigo": "V-104", "km": 1680},
    {"codigo": "V-105", "km": 450},
    {"codigo": "V-106", "km": 920},
    {"codigo": "V-107", "km": 1420},
    {"codigo": "V-108", "km": 1850},
    {"codigo": "V-109", "km": 610},
    {"codigo": "V-110", "km": 1100},
    {"codigo": "V-111", "km": 250},
    {"codigo": "V-112", "km": 1550},
]

#2. recorrer los registros

uso_reciente = 0
seguimiento = 0
programar_revision = 0
prioridad_alta = 0
km_total = 0

for vehiculo in flota:
    km = vehiculo["km"]

#3. Clasificar vehiculos y contar por intervalos

    if km < 500:
        categoria = "Uso reciente"
        uso_reciente = uso_reciente + 1
    elif km < 1000:
        categoria = "Seguimiento"
        seguimiento = seguimiento + 1
    elif km < 1500:
        categoria = "Programar revisión"
        programar_revision = programar_revision + 1
    elif km < 2000:
        categoria = "Prioridad alta"
        prioridad_alta = prioridad_alta + 1
    else:
        categoria = "Fuera de rango"

#4. calcular kilometraje

    km_total = km_total + km
    print(f"{vehiculo['codigo']} | {km} km | {categoria}")

#5. calcular promedio

    cantidad = len(flota)          
    promedio = km_total / cantidad

#6. Presentar reporte

print("VEHICULOS POR INTERVALO")
print(f"Uso reciente (0 a 499 km): {uso_reciente}")
print(f"Seguimiento (500 a 999 km): {seguimiento}")
print(f"Programar revisión (1000 a 1499 km): {programar_revision}")
print(f"Prioridad alta (1500 a 1999 km): {prioridad_alta}")

print("INDICADORES")
print(f"Total de vehículos: {cantidad}")
print(f"Kilometraje acumulado: {km_total} km")
print(f"Kilometraje promedio: {promedio:.2f} km")