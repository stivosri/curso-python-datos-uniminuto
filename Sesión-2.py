#sesión 2
#prueba sesión 2
# print("Hola mundo")

# # Programa de bienvenida
# print("Bienvenido al programa de bienvenida")

# # Preguntar al usuario su nombre
# nombre = input("Por favor ingrese su nombre")
# print("Su nombre es: ", nombre)

# # concatenar el nombre con un mensaje
# mensaje = "Hola, " + nombre + " Bienvenido al programa"
# print(mensaje)

# #Variables
# edad = input("Por favor ingrese su edad: ")
# print("Su edad es: ", edad)

# #expresiones y combinar valores
# edad = int(edad)
# edad = edad // 2
# print("Su edad es: ", edad)


#Ejercio: Tienda de productos para cocina
nombre = input("Por favor ingrese su nombre")
producto = input("Ingrese el nombre del producto")
cantidad = input("Ingrese la cantidad de la venta")
cantidad = int(cantidad)
precio_unitario = input("Ingresa el precio unitario")
precio_unitario = int(precio_unitario)
valor_total = precio_unitario * cantidad
mensaje = "Hola, " + nombre + " El producto, " + producto + "tiene un valor total de: " + str(valor_total)
print(mensaje)