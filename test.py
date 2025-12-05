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
