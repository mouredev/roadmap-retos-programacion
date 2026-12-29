/*
 * EJERCICIO:
 * Explora el concepto de manejo de excepciones según tu lenguaje.
 * Fuerza un error en tu código, captura el error, imprime dicho error
 * y evita que el programa se detenga de manera inesperada.
 * Prueba a dividir "10/0" o acceder a un índice no existente
 * de un listado para intentar provocar un error.
 *
 * 
 */

//dividir entre 0
console.log("=====EJEMPLO DIVISIÓN=====")

function division(num1, num2) {

    if (num2 === 0) {
        throw new Error("No se puede dividir entre cero");
    }
    return num1 / num2;
}

try {
    console.log(`Calculando...`);
    const resultado = division(10, 0);
    console.log(`El resultado es: ${resultado}`);
} catch (error) {
    console.error(`${error.name}: ${error.message}`);
} finally {
    console.log("Operación finalizada. chauchau");
}


// acceder a un índice no existente
console.log("=====EJEMPLO ÍNDICE=====")
const frutas = ["Sandía", "Plátano", "arándano"];

function obtenerFruta(lista, posicion) {

    if (posicion < 1 || posicion > lista.length) {
        throw new RangeError(`No existe la posición ${posicion}. Solo hay del 1 al ${lista.length}`);
    }
    return lista[posicion - 1];
}

try {
    console.log(obtenerFruta(frutas, 1));
    console.log(obtenerFruta(frutas, 3));
    console.log(obtenerFruta(frutas, 0));
} catch (error) {
    console.error(`${error.name}: ${error.message}`);
} finally {
    console.log("Operación 2 finalizada. chauchau");
}



/*
* DIFICULTAD EXTRA (opcional):
* Crea una función que sea capaz de procesar parámetros, pero que también
* pueda lanzar 3 tipos diferentes de excepciones (una de ellas tiene que
* corresponderse con un tipo de excepción creada por nosotros de manera
* personalizada, y debe ser lanzada de manera manual) en caso de error.
* - Captura todas las excepciones desde el lugar donde llamas a la función.
* - Imprime el tipo de error.
* - Imprime si no se ha producido ningún error.
* - Imprime que la ejecución ha finalizado. 
*/

class NombreVacioError extends Error {
    constructor(mensaje) {
        super(mensaje);
        this.name = "NombreVacioError";
    }
}

function procesarUsuario(nombre, edad) {
    if (typeof nombre !== "string" || nombre.trim() === "") {
        throw new NombreVacioError("El nombre no puede estar vacío.");
    }

    if (typeof edad !== "number" || Number.isNaN(edad)) {
        throw new TypeError("La edad debe ser un número");

    }

    if (edad < 1 || edad > 200) {
        throw new RangeError("la edad debe ser entre 1 y 200");
    }

    return `Usuario procesado: ${nombre} - ${edad} años`;
}

function probar(nombre, edad) {
    console.log(`--- Probando con: "${nombre}", ${edad} ---`);

    try {
        const resultado = procesarUsuario(nombre, edad);
        console.log(resultado);
        console.log("No se produjo ningún error");
    } catch (error) {
        console.error(`Tipo de error: ${error.name}`);
        console.error(`Mensaje: ${error.message}`);
    } finally {
        console.log("La ejecución ha finalizado");
    }
}

probar("Cristian", 30);
probar("", 30);
probar("Cristian", "treinta");
probar("Cristian", 201);