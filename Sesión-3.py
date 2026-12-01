# #Tipos de Datos
# #1. Los enteros: se simbolizan con el comando (int)

# edad = 25
# cantidad = 0
# temperatura = -50

# #2. Los decimales: Se simbolizan con el comando (float) y se separan por punto y no por coma

# precio = 10.5
# pi = 3.1416
# peso = 25.2
# print(edad, cantidad, temperatura, precio, pi, peso)

# #3. Los boleanos: se simbolizan con el comando (bool)

# requiere_inscripcion = True
# esta_lluvioso = False
# print(requiere_inscripcion, esta_lluvioso)

# #4. Texto: Se simboliza con str

# nombre = Stiven

# #5. La función (type) no permite conocer el tipo de dato de una variable

# print(type(edad))
# print(type(precio))
# print(type(requiere_inscripcion))
# print(type(pi))

# #6. Que pasa si no convierto el tipo de dato

# print(edad + pi)
# print(edad + requiere_inscripcion)

# #Ejercicio: Registro de ventas 

# producto = input("Ingrese el nombre del producto")
# cantidad = int(input("Ingrese la cantidad vendida"))
# precio = float(input("Ingrese el precio unitario"))

# total = cantidad * precio
# print("producto:" , producto)
# print("total:", total)

#Reto (Mirar archivo descargable en one note/carpeta "Curso python uniminuto"):

actividad = input("Nombre de la activida")
cupos = int(input("Número de cupos disponibles"))
duracion_horas = float(input("Duración de la actividad"))
requiere_inscripcion = bool(input("indica si requiere inscripción True/False"))

print("actividad:", actividad)
print("cupos:", cupos)
print("duracion_horas:", duracion_horas)
print("requiere_inscripcion:", requiere_inscripcion)

print(type(actividad))
print(type(cupos))
print(type(duracion_horas))
print(type(requiere_inscripcion))