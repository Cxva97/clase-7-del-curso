"""teniando la lista de diccionarios:
pida al usuario el ingrese de un codigo y borre de la lista dicho elemento.
"""
productos=[{
    "id":1,
    "nombre":"lapiz"
},
{
    "id":2,
    "nombre":"cuadernos"
    }
]

id = int(input("ingresa el id a eliminar: "))
for elemento in productos:
    if elemento ['id'] == id:
        productos.remove(elemento)
        print("elemento eliminado")
print(productos)  
##########################################################################################################################
"""
# Dado el siguiente diccionario de estudiantes:
estudiantes = {
"101": {"nombre": "Ana", "edad": 20, "carrera": "Ingeniería", "nota": 85},
"102": {"nombre": "Carlos", "edad": 22, "carrera": "Medicina", "nota": 92},
"103": {"nombre": "María", "edad": 19, "carrera": "Derecho", "nota": 78},
"104": {"nombre": "Juan", "edad": 21, "carrera": "Ingeniería", "nota": 88},
"105": {"nombre": "Laura", "edad": 20, "carrera": "Arquitectura", "nota": 95}
}
# Tareas:
# 1. Encontrar el estudiante con la nota más alta
# 2. Calcular el promedio de notas
"""
estudiantes = {
"101": {"nombre": "Ana", "edad": 20, "carrera": "Ingeniería", "nota": 85},
"102": {"nombre": "Carlos", "edad": 22, "carrera": "Medicina", "nota": 92},
"103": {"nombre": "María", "edad": 19, "carrera": "Derecho", "nota": 78},
"104": {"nombre": "Juan", "edad": 21, "carrera": "Ingeniería", "nota": 88},
"105": {"nombre": "Laura", "edad": 20, "carrera": "Arquitectura", "nota": 95}
}

nota_max = 0
nombre= ""
for alumno in estudiantes.values():  #el values agarra todos los datos de cada estudiante
    if alumno['nota'] > nota_max:
        nota_max = alumno['nota']
        nombre = alumno['nombre']
print(f"El alumno {nombre} es el mayor puntaje con {nota_max}")


numero_estudiantes = len(estudiantes)
suma_notas = 0
for alumno in estudiantes.values():
    suma_notas += alumno['nota']
    
print(f"el promedio es {suma_notas/numero_estudiantes}")

##########################################################################################################################

# Solicitar al usuario el id del objeto a actulizar
# ingresa el nuevo nombre
# ingresa la cantidad
# y actualiza
productos=[
{
"id":1,
"nombre":"lapiz",
"cantidad" : 10
},
{
"id":2,
"nombre":"cuadernos",
"cantidad" : 2
}
]

id = int(input("ingrese el numero del id a modificar: "))
for elemento in productos:
    if elemento['id'] == id:
        nuevo_nombre = input("ingrese el nuevo nombre: ")
        nueva_cantidad = int(input("ingrese la nueva cantidad: "))
        
        elemento['nombre'] = nuevo_nombre
        elemento['cantidad'] = nueva_cantidad
        print("elemento modificado")
print(productos)    