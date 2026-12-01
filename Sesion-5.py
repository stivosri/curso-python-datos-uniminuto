# #diccionarios

# televisores = {
#     "marca": "samsung",
#     "precio": 5400000,
#     "pulgadas": 50,
#     "color": "negro", 
#     "resolución": "4k"
# }

# print(televisores["marca"])
# print(televisores["precio"])
# print(televisores["pulgadas"])
# print(televisores["color"])
# print(televisores["resolución"])

# #consultar informacion get
# #conchetes

# print(televisores["previo"])
# print(televisores["disponible"])

# #parentesis
# print(televisores.get("disponible"))
# print(televisores.get("precio"))
# print(televisores.get("pulgadas"))

# #agregar información al diccionario

# televisores["disponible"] = True
# print(televisores)

# #modificar información al diccionario

# televisores["precio"] = 6000000
# print(televisores)

# #Eliminar información del diccionario

# del televisores["disponible"]
# print(televisores)

# #consultar conjuntos de datos del diccionario

# print(televirosres.keys())
# print(televirosres.values())
# print(televirosres.items())

#coleccion de registros en un diccionario

# electrodomesticos_cocina = [
#     {
#         "producto": "microhondas",
#         "marca": "LG",
#         "litros": 22,
#         "color": "plateado",
#         "disponible": True
#     },
#     {
#         "producto": "sanduchera",
#         "marca": "oster",
#         "color": "negro",
#         "disponible": True
#     }
# ]

# print(electrodomesticos_cocina[0]["marca"])
# print(electrodomesticos_cocina[1]["marca"])

# #ejemplo de diccionarios

# producto_1 = {
#     "codigo": "SE001",
#     "nombre": "lapicero",
#     "precio": 4500
# }

# producto_2 = {
#     "codigo": "SE002",
#     "nombre": "borrador",
#     "precio": 2000
# }

# inventario = [producto_1, producto_2]

# print("primer producto:", inventario[0]["nombre"])
# print("primer del segundo producto:", inventario[1]["precio"])

# inventario[0]["precio"] = 4000
# print("nuevo precio:", inventario[0]["precio"])

# #conjuntos

# canales = {"instagram", "facebook", "tiktok"}

# print(canales)

# #agregar datos a un canal

# canales.add("linkedin")

# print(canales)

# #comprobar si un elemento esta en el conjunto

# print("instagram" in canales)
# print("youtube" in canales)

# #unir conjuntos

# campania_a = {"instagram", "facebook", "tiktok"}
# campania_b = {"linkedin", "youtube", "tiktok"}

# # campania_c = campania_a | campania_b
# # print(campania_c)

# # campania_d = campania_a & campania_b
# # print(campania_d)

# campania_e = campania_a - campania_b
# print(campania_e)

