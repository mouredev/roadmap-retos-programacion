/*
 * EJERCICIO:
 * - Crea ejemplos de funciones básicas que representen las diferentes
 *   posibilidades del lenguaje:
 *   Sin parámetros ni retorno, con uno o varios parámetros, con retorno...
 * - Comprueba si puedes crear funciones dentro de funciones.
 * - Utiliza algún ejemplo de funciones ya creadas en el lenguaje.
 * - Pon a prueba el concepto de variable LOCAL y GLOBAL.
 * - Debes hacer print por consola del resultado de todos los ejemplos.
 *   (y tener en cuenta que cada lenguaje puede poseer más o menos posibilidades)
 *
 * DIFICULTAD EXTRA (opcional):
 * Crea una función que reciba dos parámetros de tipo cadena de texto y retorne un número.
 * - La función imprime todos los números del 1 al 100. Teniendo en cuenta que:
 *   - Si el número es múltiplo de 3, muestra la cadena de texto del primer parámetro.
 *   - Si el número es múltiplo de 5, muestra la cadena de texto del segundo parámetro.
 *   - Si el número es múltiplo de 3 y de 5, muestra las dos cadenas de texto concatenadas.
 *   - La función retorna el número de veces que se ha impreso el número en lugar de los textos.
 *
 * Presta especial atención a la sintaxis que debes utilizar en cada uno de los casos.
 * Cada lenguaje sigue una convenciones que debes de respetar para que el código se entienda.
 */

// 1.  función básica, sin retorno
function imprimirError() {
  console.error("Ha ocurrido un error en la aplicación.");
}
console.log("Esto es una función normal declarada: ", imprimirError);

// 2. Arrow function
const arrowFunction = () => {
  console.log("Esto es una arrow function");
};
console.log("Esto es una arrow function: ", arrowFunction);

// 3.
const anonymusFunction = () => {
  console.log("Esto es una función anónima");
};

console.log("Función anónima: ", anonymusFunction);

(() => {
  console.log("Esto es una función: IIFE");
})();
// 2. función con retorno
function suma(numero1, numero2) {
  return numero1 + numero2;
}

// 3. Comprobación de funciones dentro de funciones

function funcionPrincipal() {
  console.log("Esto es la función principal");
  // Función iife
  (() => {
    console.log("Esto es una función secundaria");
  })();
}
funcionPrincipal();

// 4 Función ya creada por el lenguaje.

const NUMEROS = [1, 2, 3, 4, 5, 6, 7, 8, 9];

const PARES = NUMEROS.map((numero) => {
  return numero * 2;
});

console.log(PARES);

// 5 diferencias entre variable global y variable local

// Esto es una variable global:
const VARIABLE_GLOBAL = "Esto es una variable global";
try {
  function myFn() {
    const VARIALE_LOCAL = "Esto es una variable local";
    console.log(
      `Las variables globales las podemos utilizar en cualquier parte del ámbito léxico: ${VARIABLE_GLOBAL}`,
    );
    return "Ejemplo de función que utiliza una variable global";
  }
  console.log(myFn());
  console.log(VARIABLE_LOCAL);
} catch (error) {
  console.log(
    "Este error ocurre porque estamos intentando acceder a una variable local fuera del ámbito léxico:\n",
    error.message,
  );
}
