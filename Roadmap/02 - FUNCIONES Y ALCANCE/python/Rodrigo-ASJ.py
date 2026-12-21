def sinParametros(): 
    print('función simple, sin parametros')

def conParametros(param1:int = 0, param2:int = 0):
    try:
        sumatoria = (param1 + param2)
        if sumatoria > 0 :
            print(f'la sumatoria final es: "{sumatoria}"')
        else:
            print('El valor por defecto es: 0')
    except(TypeError):
        print(f'TypeError: Tienes que introducir parametros numericos')
    
def conRetorno():
    return "Pytho es un lenguaje divertido"

def funcionRecursiva(param:int):
    valor = param - 1
    if valor <= 0: 
        return f'El valor final es {valor}'
    print(f'funcionRecursiva({valor})')
    return funcionRecursiva(valor)

def funSection():
    valor = 13
    def printValue(number):
        return print(f'función dentro de una función con parametro, valor: {number}')
    return printValue(valor)

ejemplo_de_local_global = "valor declarado globalmente 1"
def localYGlobal():
    ejemplo_de_local_global = "valor declarado localmente"
    return ejemplo_de_local_global
ejemplo_de_local_global = "valor declarado globalmente 2"   

def extra(param1:str, param2:str) -> int:
    count = 0    
    for number in range(101):
        if number > 0:
            if (number % 3 == 0) and (number % 5 == 0):
                print(param1, param2)
            elif (number % 5 == 0):
                print(param2)
            elif (number % 3 == 0):
                print(param1)
            else:
                count+= 1     
                print(number)
    return count

'''=============================
=== Ejecución de las funciones. ===
==============================='''

sinParametros() # Función sin parametros y sin retorno. 

conParametros() # Función sin parametros, pero con valores por defecto.
conParametros(2,2) # Función con parametros tipados.
conParametros('hola','amigos') # Función con control de errores (try/except).

print(conRetorno()) # Funcion devuelve/retorna un valor.

print(funcionRecursiva(5)) # Función recursiva que se llama a si misma, hasta cumplir una condición de salida.

funSection() # Definir y ejecutar una función dentro de una función.

print(f'funciones creadas en el lenguaje, por ejemplo len("funcion"): {len("funcion")}') #Dos ejemplos de funciones built-in dentro de Python son print(), para mostra por terminal un valor y len() para contar la longitud del elemento que se le pasa.

print(ejemplo_de_local_global,"/",localYGlobal()) # Variable declarada de forma global y local.

print(extra("Hola","Mundo"))