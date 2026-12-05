
public class laura8812 {
    public static void main(String[] args) {
        // Ejemplos de operadores 

        // Aritmética
        int suma = 6 + 2;
        int resta = 5 - 1;
        int mult = 4 * 2;
        int div = 6 / 3;
        int modulo = 10 % 2; 


        // Lógicos
        boolean and = true && false; // false
        boolean or = false || false; // false
        boolean not = !true; // false

        // De comparación
        boolean igual = (5 == 5);
        boolean noIgual = (4 != 7);
        boolean mayorQue = (10 > 5);
        boolean menorQue = (3 < 9);

        // De asignación
        int x = "mundo";
        x += 5; // es igual a x = x + 5;

        // cadena
        String cadena1 = "cadena";
        String cadena2 = new String("Hola");
        boolean mismaReferencia = (cadena1 == cadena2);

        // De bits
        int a = 7;
        int b = 8;
        int resultadoAnd = a & b;
        int resultadoOr = a | b;
        int resultadoXor = a ^ b;
        int resultadoDesplazamientoDer = a << 1;
        int resultadoDesplazamientoIzq = a >> 1;

        // Condicionales
        int numero = 50;
        if (numero > 30) {
            System.out.println("El número es mayor que 30.");
        } else if (numero == 30) {
            System.out.println("El número es igual a 30.");
        } else {
            System.out.println("El número es menor que 30.");
        }
        // Excepciones (simulación de una división por cero)
        try {
            int numerador = 6;
            int divisor = 1;
            int resultado = numerador / divisor; // Lanza ArithmeticException
            System.out.println("Resultado: " + resultado);
        } catch (ArithmeticException e) {
            System.out.println("Error: no se puede dividir entre cero (" + e.getMessage() + ").");
        } finally {
            System.out.println("Este bloque se ejecuta siempre.");
        }

        // Iterativas mas RETO
        System.out.println("\nNúmeros entre 10 y 55 (pares, no 16 ni múltiplos de 3):");
        for (int i = 10; i <= 55; i++) {
            if (i % 2 == 0 && i != 16 && i % 3 != 0) {
                System.out.print(i + " ");
            }
        }
    
    }


}