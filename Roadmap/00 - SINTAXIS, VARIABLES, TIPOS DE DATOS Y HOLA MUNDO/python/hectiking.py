# Sitio web oficial: https://www.python.org

# --- Formas de crear comentarios en Python ---
# 1) Comentario de una sola línea con almohadilla (#)

"""
2) Bloque de varias líneas con comillas triples dobles.
En Python esto es técnicamente un string (docstring si está al inicio
de un módulo o función), pero se usa habitualmente como comentario.
"""

'''
3) Igual que el anterior, pero con comillas triples simples.
'''

# --- Variable y constante ---
# Variable: su valor puede cambiar.
nombre_lenguaje = "Python"

# Python no tiene constantes reales; se usa MAYÚSCULAS por convención.
AUTOR = "Guido van Rossum"

# --- Tipos de datos primitivos ---
cadena: str = "Hola"
entero: int = 42
flotante: float = 3.1416
booleano: bool = True
complejo: complex = 1 + 2j
nulo = None  # NoneType: ausencia de valor

# --- Salida por terminal ---
print(f"¡Hola, {nombre_lenguaje}!")
