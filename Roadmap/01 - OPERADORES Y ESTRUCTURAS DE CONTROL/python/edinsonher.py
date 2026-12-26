
#Operadores aritméticos
a = 9
b = 3
print("Suma: ", a + b)
print("Resta: ", a - b)
print("Multiplicación: ", a * b)
print("División: ", a / b)
print("División entera: ", a // b)
print("Módulo: ", a % b)
print("Exponenciación: ", a ** b)
print("Raíz cuadrada: ", a ** (1/2))
print("Raíz cúbica: ", a ** (1/3))

#Operadores de comparación
a = 9
b = 3
print(f"Igual: {a == b}")
print(f"Distinto: {a != b}")
print(f"Mayor que: {a > b}")
print(f"Menor que: {a < b}")
print(f"Mayor o igual: {a >= b}")
print(f"Menor o igual: {a <= b}")

#Operadores de asignación
x = 9
x += 3
print("Asignación con suma: ", x)
x = 9
x -= 3
print("Asignación con resta: ", x)
x = 9
x *= 3
print("Asignación con multiplicación: ", x)
x = 9
x /= 3
print("Asignación con división: ", x)
x = 9
x //= 3
print("Asignación con división entera: ", x)
x = 12
x %= 5
print("Asignación con módulo: ", x)
x = 9
x **= 3
print("Asignación con exponenciación: ", x)


#Operadores identidad
a = 9
b = 3
print(f"Es el mismo objeto: {a is b}")
print(f"NO es el mismo objeto: {a is not b}")

#Operadores de pertenencia
print(f"Pertenece: {9 in [1, 2, 3, 4, 5, 6, 7, 8, 9]}")
print(f"No pertenece: {9 not in [1, 2, 3, 4, 5, 6, 7, 8]}") 

#Operadores bits
print(f"AND: {9 & 3}")
print(f"OR: {9 | 3}")
print(f"XOR: {9 ^ 3}")
print(f"NOT: {~9}")
print(f"Desplazamiento a la izquierda: {9 << 3}")
print(f"Desplazamiento a la derecha: {9 >> 3}")

#Operadores lógicos
print(f"AND: {9 > 3 and 9 < 3}")    
print(f"OR: {9 > 3 or 9 < 3}")
print(f"NOT: {not 9 > 3}")
print(f"NOT: {not 9 < 3}")

#Estructuras de control
#Condicionales

if 9 > 3:
    print("9 es mayor que 3")   
elif 9 < 3:
    print("9 es menor que 3")
else:
    print("9 es igual a 3")

#Iterativas / bucles
#Bucle while y bucle for
while 9 > 3:
    print("9 es mayor que 3")
    break
for i in range(3):
    print("Iteración: ", i) 

#excepciones
while True:
    try:
       a = int(input("Ingrese un numero:"))
       b = int(input("Ingrese otro numero: "))
       resultado = a * b
       print(resultado)
       break
    except:
       print("Error: Ingrese un numero valido, no se puede multiplicar un numero por una letra")       
    finally:
       print("Gracias por usar el programa")

# DIFICULTAD EXTRA  
for i in range(10,56):
    if i % 2 == 0 and i != 16 and i % 3 != 0:
        print(i)
