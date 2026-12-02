# EJERCICIO:
# Utilizando tu lenguaje, emplea 3 mecanismos diferentes para imprimir
# números del 1 al 10 mediante iteración.

for n in range(1, 11):
    print(n)
print()

numero = 1
while numero <= 10:
    print(numero)
    numero += 1
print()

def conteo(n=10, actual=1):
    print(actual)
    if actual < n:
        conteo(n, actual+1)

conteo()
print()

# DIFICULTAD EXTRA (opcional):
# Escribe el mayor número de mecanismos que posea tu lenguaje
# para iterar valores. ¿Eres capaz de utilizar 5? ¿Y 10?

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for n in numeros:
    print(n)
print()

for n in [x for x in range(1, 10 + 1)]:
    print(n)
print()

dct = {"numeros": numeros}
for n in dct["numeros"]:
    print(n)
print()

set_ = set([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
for n in set_:
    print(n)
print()

tuple_ = tuple([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
for n in tuple_:
    print(n)
print()

list_of_list_of_numbers = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10]]
for n in [y for x in list_of_list_of_numbers for y in x]:
    print(n)
print()

claves = ["uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez"]
diccionario_numeros = dict([(x, y) for x, y in zip(claves, numeros)])
for key in diccionario_numeros.keys():
    print(diccionario_numeros[key])
print()

for value in diccionario_numeros.values():
    print(value)
print()

for key, value in diccionario_numeros.items():
    print(f"{key}:", value)
print()

numeros_3 = [1, 3, 5, 7, 9, 11, 2, 4, 6, 8, 10, 13, 15, 17, 19, 12, 14, 15, -1, -2, -3]
for n in sorted([x for x in numeros_3 if x >= 0 and x <= 10]):
    print(n)
print()