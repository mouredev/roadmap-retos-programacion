/*
 * EJERCICIO:
 * - Crea ejemplos utilizando todos los tipos de operadores de tu lenguaje:
 *   Aritméticos, lógicos, de comparación, asignación, identidad, pertenencia, bits...
 *   (Ten en cuenta que cada lenguaje puede poseer unos diferentes)
 * - Utilizando las operaciones con operadores que tú quieras, crea ejemplos
 *   que representen todos los tipos de estructuras de control que existan
 *   en tu lenguaje:
 *   Condicionales, iterativas, excepciones...
 * - Debes hacer print por consola del resultado de todos los ejemplos.
 *
 * DIFICULTAD EXTRA (opcional):
 * Crea un programa que imprima por consola todos los números comprendidos
 * entre 10 y 55 (incluidos), pares, y que no son ni el 16 ni múltiplos de 3.
 *
 */

class Program
{
    private static void Main()
    {
        //Operador aritmetico
        int modulo = 10%2;
        Console.WriteLine(modulo);

        //Operador lógico
        bool  isTrue = false && true;
        Console.WriteLine(modulo);

        //Operador de comparación
        bool numeroMayor = 5 > 3;
        Console.WriteLine(numeroMayor);

        //Operador de asignación
        int numero = 5;
        numero += 5;
        Console.WriteLine(numero);

        //Operador Incremental
        int valor = 10;
        Console.WriteLine(valor++);

        //Operador Ternario
        string saludo = 3 > 1 ? "Hola 3" : "Hola 1";
        Console.WriteLine(saludo);

        //Fusión nula
        string? entrada = null;
        var nombre = entrada ?? "Invitado";
        Console.WriteLine(nombre);

        //Ejercicio Extra
        int i = 10;
        while (i <= 55)
        {
            if (i % 2 == 0 && i != 16 && i%3 != 0)
            {
                Console.WriteLine(i);
            }

            i++;
        }
    }
}