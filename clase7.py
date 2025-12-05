# feedback
# variables estructuradas


#Listas ["Cesar",7,450.2]
# puede obtener info por posiciones [ordenadas]
#puede cambiar la info [mutables]


#tuplas ("Cesar",7,450.2) ordenadas pero no mutables
#set conjuntos {"Cesar",7,450.2} mutables pero no ordenadas , no permite elementos repetidos y simula operaciones matematicas
#se puede pasar entre estos tipos de datos

#diccionario
# ordenado por medio de keys o llave
# mutable modificado
# se escribe {}
usuario={
    "nombre" : "Cesar",
    "edad" : 28
}
print(usuario["nombre"])

# variable estructurada
personas = [
    {"nombre" : "Cesar",
    "edad" : 28},
    {"nombre" : "Xavier",
    "edad" : 28}
]

#mostrar por consola solo los nombres de las personas
print(personas)
#iterar que es trabajar con cada elemento a la vez
for persona in personas:
    print(persona['nombre'])

# Ejemplo 2####################################################################################################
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


# pedir al usuario crea un elemento a la lista de productos
id = int(input("ingrese el id: "))
nombre= input("ingrese el nombre: ")

#primero crear el diccionario al mnuevo elemento
nuevo_elemento = {
    'id': id,
    'nombre': nombre
}

#Agregar el diccionario a la lista de productos
productos.append(nuevo_elemento)
print(productos)


##########################################################################################################################
#funciones
#es una herramienta que me permite reutilizar mi codigo y hacerlo mas ordenado
#escalable
#mantenible

#sintaxis
# def saludar(argumentos):
#   codigo

def saludar():
    print("hola bienvenido")
    print("Adios")
saludar()
#funciones con atributos
def sumar(a,b): #crear la funcion
    print(f"la suma es: {a+b} ")
sumar(2,3)
sumar(10,32)

#funciones con atributos por defecto
def potencia (base, exponente = 2):
    print(base ** exponente)
potencia(2,3)
potencia(3)

# return o no
#return es para devolver un valor sea para reutilizar o mostrarlo con una herramienta


def unir_nombre(nombre,apellido):
    return nombre+ " " + apellido
nombre_completo = unir_nombre("Cesar","villacis")
print(nombre_completo + " hasta pronto")


# si se ejecuta el return, rompe el bucle o condicionales
def saludando():
    return("hola desde la funcion ")

for numero in range(5):
    print(numero)
    if numero == 3:
        saludando() 
        print("hola")   