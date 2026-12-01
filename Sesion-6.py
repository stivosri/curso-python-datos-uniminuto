#Condicional if

# cantidad_productos = 10
# if cantidad_productos >= 1:
#    print("productos disponibles")

# cantidad_productos = 3
# if cantidad_productos <= 3:
#    print("Bajo stock")

# cantidad_productos = 4
# if cantidad_productos >= 2:
#     print("stock para 1 mes")

#condicional if/else

# total_compra = 1000
# if total_compra >= 100000:
#     print("Descuento autorizado")
# else:
#     print("No aplica descuento")

#ejercicio practico

# nota_final = 2.0
# if nota_final >= 3.0:
#     print("Alcanza el criterio")
# else:
#     print("Requiere refuerzo")


#condicional if/elif/else

# cantidad = 14
# if cantidad == 0:
#     print("Agotado")
# elif cantidad <= 5:
#     print("Inventario bajo")
# else:
#     print("Disponible")


#operadores logicos and, or, not

# total_compra = 150000
# cliente_frecuente = True
# if total_compra >= 100000 and cliente_frecuente:
#     print("Descuento autorizado")
# else:
#     print("No cumple las condiciones")

# total_compra = 90000
# cliente_frecuente = True
# if total_compra >= 100000 and cliente_frecuente:
#     print("Descuento autorizado")
# else:
#     print("No cumple las condiciones")

#Brief reto

#1. Creación del diccionario:
solicitud = {
    "codigo": "adm-004",
    "tipo": "actualizacion de datos",
    "area_solicitante": "talento humano",
    "dias_pendiente": 1,
    "afecta_operacion": True,
    "estado": "pendiente"
}

#2. Consulta de datos a evaluar
estado = solicitud["estado"]
dias_pendiente = solicitud["dias_pendiente"]
afecta_operacion = solicitud["afecta_operacion"]

#3 y 4. Estructura if/elif/else y asignar resultados: clasificacion y accion
if estado == "Cerrada":                              
    clasificacion = "CERRADA"
    accion = "Registrar que no requiere nueva gestión."
elif afecta_operacion and dias_pendiente >= 2:       
    clasificacion = "URGENTE"
    accion = "Escalar al responsable para atención prioritaria."
elif afecta_operacion or dias_pendiente >= 5:       
    clasificacion = "PRIORITARIA"
    accion = "Programar atención preferente."
else:                                               
    clasificacion = "NORMAL"
    accion = "Mantener en el flujo habitual de atención."

#5. Mostrar resumen
print(f"Código: {solicitud['codigo']}")
print(f"Tipo: {solicitud['tipo']}")
print(f"Estado: {estado}")
print(f"Clasificación de atención: {clasificacion}")
print(f"Acción recomendada: {accion}")