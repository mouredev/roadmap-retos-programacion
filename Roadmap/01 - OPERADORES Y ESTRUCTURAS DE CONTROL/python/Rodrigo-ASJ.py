# Operadores #
def arimeticos(param1: int, param2: int):
    # se utilizan para realizar operaciones matemáticas básicas 
    # como suma, resta, multiplicación, división, módulo y potencia
    print("=====","Operadores Artiméticos:","=====")
    print(f'Suma: {param1} + {param2} = {param1 + param2}')
    print(f'Subtracción: {param1} - {param2} = {param1 - param2}')
    print(f'Multiplicación: {param1} * {param2} = {param1 * param2}')
    print(f'División: {param1} / {param2} = {param1 / param2}')
    print(f'División entera: {param1} // {param2} = {param1 // param2}')
    print(f'Módulo: {param1} % {param2} = {param1 % param2}')
    print(f'Potencia: {param1} ** {param2} = {param1 ** param2}')

def logicos(param1: bool, param2: bool):
    # se utilizan para combinar expresiones booleanas y devolver un resultado booleano 
    # (True o False)
    print("=====","Operadores Lógicos:","=====")
    print(f'AND: {param1} and {param2} = {param1 and param2}')
    print(f'OR: {param1} or {param2} = {param1 or param2}')
    print(f'NOT: not {param1} and {param2} = {not param1} and {not param2}')

def comparacion(param1: int, param2: int):
    # se utilizan para comparar valores y devolver un resultado booleano 
    # (True o False)
    print("=====","Operadores de Comparación:", "=====")
    print(f'Igualdad: {param1} == {param2} es {param1 == param2}')
    print(f'Desigualdad: {param1} != {param2} es {param1 != param2}')
    print(f'Mayor que: {param1} > {param2} es {param1 > param2}')
    print(f'Menor que: {param1} < {param2} es {param1 < param2}')
    print(f'Mayor o igual: {param1} >= {param2} es {param1 >= param2}')
    print(f'Menor o igual: {param1} <= {param2} es {param1 <= param2}')   

def asignacion(param1: int, param2: int):
    # se utilizan para asignar valores a las variables y realizar operaciones matemáticas
    print("=====", "Operadores de Asignación:", "=====")
    print("Valor inicial:", param1)
    param1 += param2
    print(f"Después de += {param2}: {param1}")
    param1 -= param2
    print(f"Después de -= {param2}: {param1}")
    param1 *= param2 
    print(f"Después de *= {param2}: {param1}")
    param1 **= param2
    print(f"Después de **= {param2}: {param1}")
    param1 /= param2
    print(f"Después de /= {param2}: {param1}")
    param1 //= param2
    print(f"Después de //= {param2}: {param1}")
    param1 %= param2
    print(f"Después de %= {param2}: {param1}")

def identidad(param1: int, param2: int):
    # se utilizan para comprobar si dos variables apuntan exactamente al mismo objeto en la memoria 
    print("=====", "Operadores de Identidad:", "=====")
    print(f'is: {param1} is {param2} es {param1 is param2}')
    print(f'is not: {param1} is not {param2} es {param1 is not param2}')

def pertenencia(param1: str, param2: list):
    # se utilizan para comprobar si un valor se encuentra dentro de una secuencia 
    # (como una lista, tupla o cadena de texto)
    print("=====", "Operadores de Pertenencia:", "=====")
    print(f'in: {param1} in {param2} es {param1 in param2}')
    print(f'not in: {param1} not in {param2} es {param1 not in param2}')

def bit(param1: int, param2: int):
    # se utilizan para realizar operaciones a nivel de bits en números enteros
    print("=====", "Operadores de Bit:", "=====")
    print(f'AND: {param1} & {param2} = {param1 & param2}')
    print(f'OR: {param1} | {param2} = {param1 | param2}')
    print(f'XOR: {param1} ^ {param2} = {param1 ^ param2}')
    print(f'NOT: ~{param1} = {~param1}')
    print(f'Desplazamiento a la izquierda: {param1} << 2 = {param1 << 2}')
    print(f'Desplazamiento a la derecha: {param1} >> 2 = {param1 >> 2}')

# Estructuras de control #
def condicionales( param1: int, param2: int, param3: int):
    # se utilizan para tomar decisiones en función de una condición
    print(f'=====', "Estructuras de Control:", "=====")
    numbers = [param1, param2, param3]
    for number in numbers:
        if number > 0:
            print(f"{number} es positivo")
        elif number < 0:
            print(f"{number} es negativo")
        else:
            print(f"{number} es cero")

def match_condicional(param1: str):       
    # se utiliza para comparar un valor con varios patrones posibles 
    # y ejecutar un bloque de código en función del patrón que coincida
    print(f'=====', "Estructuras de Control:", "=====")
    print(f"Valor a comparar: {param1}")    
    match param1:
        case "Python":
            print("El lenguaje es Python")
        case "Java":
            print("El lenguaje es Java")
        case _:
            print("El lenguaje no es Python ni Java")

def iterativas(param1: int, param2: list):
    # se utilizan para repetir un bloque de código mientras se cumpla una condición
    print(f'=====', "Estructuras de Control:", "=====")
    print(f"Iterando desde 0 hasta {param1}")
    # Repetir un número exacto de veces
    for i in range(param1):
        print(f"Valor: {i}")
    # Recorrer una lista
    for item in param2:
        print(f"Elemento de la lista: {item}")
    # Repetir mientras se cumpla una condición
    while param1 > 0:
        print(f"Valor del bucle while actual de param1: {param1}")
        param1 -= 1          

def excepciones( param1: int, param2: int):
    # se utilizan para manejar errores y excepciones que puedan ocurrir durante la ejecución del programa
    print(f'=====', "Estructuras de Control:", "=====")
    try:
        resultado = param1 / param2
        print(f"Resultado de {param1} / {param2} = {resultado}")
    except ZeroDivisionError:
        print("Error: No se puede dividir por cero")
    except Exception as e:
        # Captura cualquier el error inesperado y lo guarda en la variable 'e'
        print(f"Error inesperado: {e}")
    finally:
        print("Finalizó el manejo de excepciones")  


# Llamada a las funciones #
arimeticos(13, 7)    
logicos(True, False)
comparacion(13, 7)
asignacion(2,3)
identidad(2,2)
pertenencia('a', ['ana', 'bryan', 'crom'])
bit(5, 3)

condicionales(10, -5, 0)
match_condicional("Python")
iterativas(10, ['ana', 'bryan', 'crom'])
excepciones(10, 0)
excepciones(10, 2)
excepciones(10, "2")



"""
    DIFICULTAD EXTRA (opcional):
"""
def print_numbers_10_55():
    #imprime por consola todos los números comprendidos
    # entre 10 y 55, ambos incluidos
    # pares, que no son el 16, ni producto de 3.
    print(f'=====', "Dificultad Extra:", "=====")
    for i in range(10,56):
        if (i % 2 == 0) and (i != 16) and (i % 3 != 0):
            print(i)

print_numbers_10_55()