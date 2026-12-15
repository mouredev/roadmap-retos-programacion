# EJERCICIO:
# Utilizando tu lenguaje crea un conjunto de datos y realiza las siguientes
# operaciones (debes utilizar una estructura que las soporte):

def concatenar_items_de_lista(lista: list) -> None:
    """Imprime lista en consola."""
    if len(lista) == 0:
        return "∅"
    
    return ", ".join([str(i) for i in lista])

def combinar_sets(set1: set, set2: set) -> set:
    """Combina dos sets."""
    lst = sorted(list(set1) + list(set2))
    return set(lst)

lenguajes_programacion = ["Python", "Java", "C#"]
print(concatenar_items_de_lista(lenguajes_programacion))

# - Añade un elemento al final.
lenguajes_programacion.append("C++")
print(concatenar_items_de_lista(lenguajes_programacion))

# - Añade un elemento al principio.
lenguajes_programacion.insert(0, "JavaScript")
print(concatenar_items_de_lista(lenguajes_programacion))

# - Añade varios elementos en bloque al final.
lenguajes_programacion.extend(["C", "TypeScript", "Go"])
print(concatenar_items_de_lista(lenguajes_programacion))

# - Añade varios elementos en bloque en una posición concreta.
lenguajes_programacion[2:2] = ["Rust", "PHP", "Swift"]
print(concatenar_items_de_lista(lenguajes_programacion))

# - Elimina un elemento en una posición concreta.
lenguajes_programacion.pop(5)
print(concatenar_items_de_lista(lenguajes_programacion))

# - Actualiza el valor de un elemento en una posición concreta.
lenguajes_programacion[6] = "Kotlin"
print(concatenar_items_de_lista(lenguajes_programacion))
print()

# - Comprueba si un elemento está en un conjunto.
for lenguaje in ["Java", "Rust", "Kotlin"]:
    print(f"¿Está {lenguaje} en 'lenguajes_programacion?': "
          f"{lenguaje in lenguajes_programacion}")
print()

# - Elimina todo el contenido del conjunto.
lenguajes_programacion.clear()
print("Lista:", concatenar_items_de_lista(lenguajes_programacion))
print()

# DIFICULTAD EXTRA (opcional):
# Muestra ejemplos de las siguientes operaciones con conjuntos:
conjunto_a = {1, 3, 5, 7, 9, 11}
conjunto_b = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

conjunto_c = combinar_sets(conjunto_a, conjunto_b)

print("Conjunto A:", concatenar_items_de_lista(conjunto_a))
print("Conjunto B:", concatenar_items_de_lista(conjunto_b))
print()

# - Unión.
print("A ∪ B:", concatenar_items_de_lista(conjunto_c))
print("A ∪ B:", concatenar_items_de_lista(conjunto_a.union(conjunto_b)))
print()

# - Intersección.
print("A ∩ B:", concatenar_items_de_lista([x for x in conjunto_c if x in conjunto_a and x in conjunto_b]))
print("A ∩ B:", concatenar_items_de_lista(conjunto_a.intersection(conjunto_b)))
print()

# - Diferencia.
print("A \\ B:", concatenar_items_de_lista([x for x in conjunto_a if x not in conjunto_b]))
print("A \\ B:", concatenar_items_de_lista(conjunto_a.difference(conjunto_b)))
print()
print("B \\ A:", concatenar_items_de_lista([x for x in conjunto_b if x not in conjunto_a]))
print("B \\ A:", concatenar_items_de_lista(conjunto_b.difference(conjunto_a)))
print()

# - Diferencia simétrica.
print("A Δ B:", concatenar_items_de_lista([x for x in conjunto_c if (x not in [x for x in conjunto_c 
                                                                               if x in conjunto_a and x in conjunto_b]
                                                                    )
                                            ]))
print("A Δ B:", concatenar_items_de_lista(conjunto_a.symmetric_difference(conjunto_b)))
