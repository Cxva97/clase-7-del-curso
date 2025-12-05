#crear una funcion para operacion numerica +-* con las posibles condicionales que existan
# mostrar las operaciones con los numeros ingresados por consola
# pedir los numeros
# mostrar las operaciones

def sumar(a,b):
    print (f"La suma es: {a+b}")
def restar(a,b):
    print (f"La resta es: {a-b}")   
def multiplicar(a,b):
    print (f"La multiplicacion es: {a*b}")
def division(a,b):
    if b==0 and b == 0:
        print("no se puede dividir para 0")
    elif b == 0:    
        print("no se divide para 0")
    else:    
        print (f"La division es es: {a/b}") 


num1= int(input("ingrese el numero 1: "))  
num2= int(input("ingrese el numero 2: "))     
sumar(num1,num2)
restar(num1,num2)
multiplicar(num1,num2)
division(num1,num2)
  