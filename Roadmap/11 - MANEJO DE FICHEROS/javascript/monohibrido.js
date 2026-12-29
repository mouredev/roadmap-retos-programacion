/*
* IMPORTANTE: Sólo debes subir el fichero de código como parte del ejercicio.
* 
* EJERCICIO:
* Desarrolla un programa capaz de crear un archivo que se llame como
* tu usuario de GitHub y tenga la extensión .txt.
* Añade varias líneas en ese fichero:
* - Tu nombre.
* - Edad.
* - Lenguaje de programación favorito.
* Imprime el contenido.
* Borra el fichero.
*
* 
*/

import fs from "node:fs/promises";
const archivo = "monohibrido.txt";

async function main() {
    try {
        await fs.writeFile(archivo, "Cristian\n32\nJavascript\n");
        console.log("¡Documento creado exitosamente!");

        const datos = await fs.readFile(archivo, "utf8");
        console.log(`Los datos son:\n${datos}`);
    } catch (err) {
        console.error("Algo falló:", err.message);
    } finally {
        await fs.rm(archivo, { force: true });
        console.log("¡Fichero eliminado con éxito!");
    }
}


/* DIFICULTAD EXTRA (opcional):
* Desarrolla un programa de gestión de ventas que almacena sus datos en un 
* archivo .txt.
* - Cada producto se guarda en una línea del archivo de la siguiente manera:
*   [nombre_producto], [cantidad_vendida], [precio].
* - Siguiendo ese formato, y mediante terminal, debe permitir añadir, consultar,
*   actualizar, eliminar productos y salir.
* - También debe poseer opciones para calcular la venta total y por producto.
* - La opción salir borra el .txt.
*/
import readline from "node:readline/promises";
import { stdin as input, stdout as output } from "node:process";

const rl = readline.createInterface({ input, output });
const ARCHIVO_VENTAS = "ventas.txt";

class Producto {
    constructor(nombre_producto, cantidad_vendida, precio) {
        this.nombre_producto = nombre_producto;
        this.cantidad_vendida = cantidad_vendida;
        this.precio = precio;
    }
}


async function leerProductos() {
    try {
        const texto = await fs.readFile(ARCHIVO_VENTAS, "utf8");

        return texto
            .split("\n")
            .filter((linea) => linea.trim() !== "")
            .map((linea) => {
                const [nombre, cantidad, precio] = linea
                    .split(",")
                    .map((parte) => parte.trim());

                return new Producto(nombre, Number(cantidad), Number(precio));
            });
    } catch (err) {
        if (err.code === "ENOENT") return [];
        throw err;
    }
}

async function guardarProductos(lista) {
    const texto = lista
        .map((p) => `${p.nombre_producto}, ${p.cantidad_vendida}, ${p.precio}`)
        .join("\n");

    await fs.writeFile(ARCHIVO_VENTAS, texto + "\n");
}

async function agregarProducto() {
    const nombre = (await rl.question("Nombre producto: ")).trim();
    const cantidad = Number(await rl.question("N° productos vendidos: "));
    const precio = Number(await rl.question("Precio producto: "));

    const lista = await leerProductos();
    lista.push(new Producto(nombre, cantidad, precio));
    await guardarProductos(lista);

    console.log(`"${nombre}" guardado en ${ARCHIVO_VENTAS}.`);
}

async function listarProductos() {
    const lista = await leerProductos();

    if (lista.length === 0) {
        console.log("No hay productos todavía.");
        return;
    }

    console.log("\n--- Productos ---");
    lista.forEach((p, i) => {
        console.log(`${i + 1}. ${p.nombre_producto} | vendidos: ${p.cantidad_vendida} | precio: $${p.precio}`);
    });
}

async function eliminarProducto() {
    const nombre = (await rl.question("Nombre del producto a eliminar: ")).trim();
    const lista = await leerProductos();

    const nuevaLista = lista.filter(
        (p) => p.nombre_producto.toLowerCase() !== nombre.toLowerCase()
    );

    if (nuevaLista.length === lista.length) {
        console.log(`No encontré ${nombre}`);
        return;
    }

    await guardarProductos(nuevaLista);
    console.log(`"${nombre}" Eliminado.`);
}

async function actualizarProducto() {
    const nombre = (await rl.question("Nombre del producto a actualizar: ")).trim();
    const lista = await leerProductos();

    const posicion = lista.findIndex(
        (p) => p.nombre_producto.toLowerCase() === nombre.toLowerCase()
    );


    if (posicion === -1) {
        console.log(`No se encuentra el nombre ${nombre}`);
        return;
    }
    const producto = lista[posicion];

    console.log(`Producto encontrado: ${producto.nombre_producto}, ${producto.cantidad_vendida}, ${producto.precio}`);
    const nuevoNombre = (await rl.question("Nuevo nombre: ")).trim();
    const nuevoCantVend = Number((await rl.question("Nueva cant. vendidos: ")).trim());
    const nuevoPrecio = Number((await rl.question("Nuevo precio: ")).trim());

    producto.nombre_producto = nuevoNombre;
    producto.cantidad_vendida = nuevoCantVend;
    producto.precio = nuevoPrecio;

    await guardarProductos(lista);
    console.log(`Producto actualizado: ${producto.nombre_producto}, ${producto.cantidad_vendida}, ${producto.precio}`);

}

async function ventasProducto() {
    const nombre = (await rl.question("Nombre del producto a consultar las ventas: ")).trim();
    const lista = await leerProductos();

    const posicion = lista.findIndex(
        (p) => p.nombre_producto.toLowerCase() === nombre.toLowerCase()
    );

    if (posicion === -1) {
        console.log(`No se encuentra el nombre ${nombre}`);
        return;
    }
    const producto = lista[posicion];

    const ventaProductoTotal = producto.precio * producto.cantidad_vendida;

    console.log(`Producto encontrado: ${producto.nombre_producto}, ${producto.cantidad_vendida}, ${producto.precio}`);
    console.log(`Ventas de ${producto.nombre_producto}: ${ventaProductoTotal}`);

}


async function ventasTotales() {

    const lista = await leerProductos();
    if (lista.length === 0) {
        console.log("La lista está vacía");
        return;
    }

    const sumaTotalProductos = lista.reduce((acumulado, producto) => acumulado + (producto.precio * producto.cantidad_vendida), 0);
    console.log(`Suma total de los productos: ${sumaTotalProductos}`);
}

async function menuPrincipal() {
    const menu = await rl.question(`
    =========== Menú Principal ===========
    1. Añadir producto.
    2. Consultar productos.
    3. Actualizar producto.
    4. Eliminar producto.
    5. Ventas por producto.
    6. Ventas totales
    7. Salir.
    Elige una opción: `);

    return menu.trim();
}

await main();

let opcion = "";

while (opcion !== "7") {
    opcion = await menuPrincipal();

    switch (opcion) {
        case "1":
            await agregarProducto();
            break;
        case "2":
            await listarProductos();
            break;
        case "3":
            console.log("Opción 3: Actualizar");
            await actualizarProducto();
            break;
        case "4":
            console.log("Opción 4: Eliminar");
            await eliminarProducto();
            break;
        case "5":
            console.log("Ventas por producto");
            await ventasProducto();
            break;
        case "6":
            console.log("Ventas totales");
            await ventasTotales();
            break;
        case "7":
            await fs.rm(ARCHIVO_VENTAS, { force: true });
            console.log(`${ARCHIVO_VENTAS} eliminado, Hasta luego!`);
            break;
        default:
            console.log("Debes ingresar un número del menú");
    }
}


rl.close();