'''=== Definición de las estructuras de control ==='''
tupla = (5,2,1,4,3)
diccionario = {"perro": "patitas", "edad": 3, "amigos": ["pulgas", "potato"]}
lista = ["manzana", "peras", "uvas"]
coleccion_set = { 2, "gato", 2, 5, 6 }

'''=== Inserción ==='''
lista.append("banana") # Añade un elemento al final de la lista.
lista.insert(1, "limon") # Inserta un elemento en el index indicado.
coleccion_set.add("perro") # Agrega un elemento al set.
diccionario['color'] = "Gris" # Añade una nueva clave con su respectivo valor al diccionario.

'''=== Borrado ==='''
lista.pop(3) # Elimina el elemento con el index indicado, Si no lo indicamos por defecto borra el último.
lista.remove("manzana") # Elimina el elemento que le pasamos.

diccionario.pop('edad') # Elimina la clave que le pasemos y retorna el valor de esa clave.
diccionario.popitem() # Elimina el ultimo elemento y retorna la clave y valor [clave, valor].
#diccionario.clear() # Elimina todos los elementos del diccionario.
del diccionario['amigos'] # Elimina la clave

coleccion_set.pop() # Elimina el ultimo elemento.
coleccion_set.remove("gato") # Elimina el elemento indicado, muestra un error si no existe el elemento.
coleccion_set.discard(6) # Elimina el elemento indicado, no muestra error si no existe el elemento.
coleccion_set.difference_update([5,7,3,4]) # elimina los elementos que coinciden.
#coleccion_set.clear() # Elimina todos los elementos.

'''=== Actualización ==='''
lista[1] = "piña" # Actualiza el valor del index indicado.
diccionario.update({'perro': "manchitas", "manchas": "rayas"}) # Actualiza la claves y añade elementos al diccionario.
diccionario['color'] = "amarillo" # Actualiza el valor de una clave.
coleccion_set.update({"mono", "rata"},[9,8]) # Actualiza todo el set añadiendo nuevos elementos, ya que set son imutables.

'''=== Ordenación ==='''
lista_ordenada = sorted(lista) # Crea una nueva lista ordenada.
lista.sort(reverse=True) # Ordena la lista y puede elegir la dirección.

tupla_ordenada = sorted(tupla) # Ordenada la tupla, pero la muta a lista.
diccionario_ordenado = dict(sorted(diccionario.items())) # sorted() crea una lista ordenada, items() rellena esa lista con tuplas de clave y valor, dict(), convierte nuevamente la lista en un diccionario.

'''=== Extra ==='''
def agenda_contactos():
    agenda = { "Rodrigo": "34111",
                "Maure": "34222",
                "Marta": "34333"}
    init_text = "=== Ingresa un número para continuar ===\n"
    print("===", "Agenda de Contactos", "===")
    print("Marca 1", "Para Buscar un contacto.")
    print("Marca 2", "Para Añadir un contacto.")
    print("Marca 3", "Para Actualizar un contacto")
    print("Marca 4", "Para Eliminar un contacto")
    print("Marca 5", "Para Mostrar la agenda de contactos")
    print("Marca 6", "Para Salir de la Agenda")
    print(init_text)

    def elegir(opcion:str):
        match opcion:
            case "1":
                print("Introduce un nombre que se encuentra en la agenda.")
                buscar(input("Nombre: "))
            case "2":
                print("Ingresa un nombre y número de teléfono.")
                add_contacto(input("Nombre: "), input("Teléfono: "))
            case "3":
                print("Ingresa un nombre y número de teléfono.")
                update_contacto(input("Nombre: "), input("Teléfono: "))
            case "4":
                print("Ingresa el nombre del contacto que quieres elminar")
                delete_contacto(input("Nombre: "))
            case "5":
                print("Tus contactos son:")
                all_contactos()        
            case "6":
                return print("Vuelve pronto, hasta luego!.")
            case _:
                print(f'{opcion} no es una opción valida, ingrese un número del 1 al 6.')
                elegir(input())                              
    
    def buscar(clave:str):
            if(clave in agenda):
                print(f'{clave} : {agenda[clave]}')
                elegir(input(init_text))  
            else:
                print(f'Usuario no encontrado')
                elegir(input(init_text))  

    def add_contacto(clave:str, numero:str):
            if(clave in agenda):
                print(f'{clave} ya se encuentra en la agenda, si quieres actualizar el teléfono marca 3')
                elegir(input(init_text))    
            elif( not numero.isdigit() ) or (len(numero) > 11 ):
                print("Error: El teléfono debe contener solo números y tener como máximo 11" " dígitos.")
                elegir(input(init_text)) 
            else:
                agenda[clave] = numero
                print(f'{clave} se ha añadido correctamente.')
                elegir(input(init_text))

    def update_contacto(clave:str, number:str):
        if(clave in agenda) and ( number.isdigit() and len(number) <= 11 ):
            agenda[clave] = number                   
            print(f'{clave} se ha actualizado correctamente.')    
            elegir(input(init_text))
        elif(len(number) > 11 ) or (not number.isdigit()):
            print("Error: El teléfono debe contener solo números y tener como máximo 11" " dígitos.")
            elegir(input(init_text))    
        else:
            print(f'{clave} no se encontra en la agenda, si quieres añadirlo marca 2')
            elegir(input(init_text))  

    def delete_contacto(clave:str):
        if clave in agenda:
            agenda.pop(clave)
            print(f'{clave} se ha eliminado de la agenda.')
            elegir(input(init_text))
        else:
            print(f'{clave} no se encontra en la agenda, si quieres añadirlo marca 2')
            elegir(input(init_text))

    def all_contactos():
        print(agenda)
        elegir(input(init_text))           


    return elegir(input()) 




'''
=== Prints ===
'''
print(type(tupla), tupla)
print("Tupla ordenada:", tuple(tupla_ordenada))
print(type(diccionario), diccionario)
print("Diccionario ordenado:", diccionario_ordenado)
print(type(lista), lista)
print("Lista ordenada:", lista_ordenada)
print(type(coleccion_set), coleccion_set)

agenda_contactos()