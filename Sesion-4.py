# #Consultar Cadenas de texto
# #Se identifica cual es el numero de posición de cada letra con el siguiente algoritmo:

# producto = "monitor"
# print(producto [0]) 
# print(producto [1])
# print(producto [2])
# print(producto [3])
# print(producto [4])
# print(producto [5])
# print(producto [6])

# #f strings construir mensjaes con variables

# print(f"El producto es: {producto}")

# #Indexación (posiciones) de caracteres positivo y negativos

# print(producto [6])
# print(producto [-1])
# print(producto [0])

# #extraer partes de una cadena de texto

# print(producto [0:3])
# print(producto [2:-3])

# #Longitud de una cadena de texto

# producto = "memoria ram 16gb"
# longitud = len(producto)
# print("La longitud de la cadena de texto es:", longitud)

# #metodos de cadenas de texto
# #convertir a mayuscula

# producto = "memoria ram 16gb"
# print(producto.upper())

# #convertir a minuscula

# producto = "PRUEBA MINUSCULA 16GB"
# print(producto.lower())

# #Capitalizar la primera letra de la cadena de texto (poner la primera en mayusucla)

# producto = "memoria ram 16gb"
# print(producto.capitalize())

# #Reemplazar un caracter por otro

# producto = "memoria ram 16gb"
# print(producto.replace("a", "e"))

# #agregar una letra la final de la cadena de texto

# producto = "memoria ram 16gb"
# print(producto + " s ")

# #eliminar espacios en blanco al inicio y al final de la cadena de texto

# producto = "memoria ram 16gb"
# print(producto.strip())

# #Limpiar base de datos

# nombre = "JUAN CAARLOS LOPEZ"
# print(f"El nombre del cliente es:" {nombre.strip().title()})

# #ejercicio

# nombres = ["  MARIA GOMEZ  ",
#            "juan perez",
#            " ANA LOPEZ "
# ]

# #consulta el primer nombre
# print(nombres[0])

# #Limpia el primer nombre
# print(nombres[0].strip())

# #convierte a formato titulo

# print(nombres[0].strip().title())
# print(nombres[1].strip().title())
# print(nombres[2].strip().title())

# #Listas

# lista = ["monitar", "teclado", "mouse", "pendrive"]
# print(lista)

# #Operaciones con listas

# #Agregar un elemento al final de la lista

# lista.append("impresora")
# print(lista)

# #agregar un elmento en una posición especifica

# lista.insert(1, "disco duro")
# print(lista)

# #Eliminar un elemento de la lista

# lista.remove("pendrive")
# print(lista)

# #eliminar un elemento de la lista por posición

# del lista[2]
# print(lista)

# #ordenar una lista

# lista.sort()
# print(lista)

# #ordenar una lista en reversa

# lista.sort(reverse=True)
# print(lista)

# #Unir dos listas

# lista2 = ["teclado inalambrico", "mouse inalambrico", "pendrive externo"]
# lista3 = lista + lista2
# print(lista3)

# #convertir una cadena de texto en una lista

# cadena = "monitor, teclado, mouse, pendrive"
# lista4 = cadena.split(", ")
# print(lista4)

# #contar elementos de una lista

# print(len(lista4))

#Ejercicio practico

#Crear lista

# calificaciones = [1, 2, 3, 4, 5]
# print(calificaciones)

# #consulta un elemento
# print(calificaciones[4])

# #modificar uno
# calificaciones[2] = 1.8
# print(calificaciones)

# #agregar un elemento

# calificaciones.append(2.5)
# print(calificaciones)

# #eliminar un elemento

# calificaciones.remove(1)
# print(calificaciones)

#Tuplas

ubicaciones_geograficas = ("latitud", "longitud", "altitud")
print(ubicaciones_geograficas)

coordenadas = (19.234242, 20.2324324)
print(coordenadas)

estadistica_media = (10, 20, 30, 40, 50)
print(estadistica_media)

datos_personales = ("cedula", "nombre", "apellido", "edad")
print(datos_personales)