/*
 * EJERCICIO:
 * Explora el concepto de herencia según tu lenguaje. Crea un ejemplo que
 * implemente una superclase Animal y un par de subclases Perro y Gato,
 * junto con una función que sirva para imprimir el sonido que emite cada Animal.
 *
 */

class Animal {
    constructor(nombre, sonido) {
        this.nombre = nombre;
        this.sonido = sonido;
    }

    habla() {
        console.log(`${this.nombre} hace ${this.sonido}`);
    }
}

class Perro extends Animal {
    constructor(nombre) {
        super(nombre, "Guau");
    }
}

class Gato extends Animal {
    constructor(nombre) {
        super(nombre, "Miau");
    }
}

function sonido(animal) {
    animal.habla();
}

const perro1 = new Perro("Belula");
const gato1 = new Gato("Negrita");

sonido(perro1);
sonido(gato1);


/*
* DIFICULTAD EXTRA (opcional):
 * Implementa la jerarquía de una empresa de desarrollo formada por Empleados que
 * pueden ser Gerentes, Gerentes de Proyectos o Programadores.
 * Cada empleado tiene un identificador y un nombre.
 * Dependiendo de su labor, tienen propiedades y funciones exclusivas de su
 * actividad, y almacenan los empleados a su cargo.
 */

class Empleado {
    constructor(id, nombre) {
        this.id = id;
        this.nombre = nombre;
        this.empleadosACargo = [];
    }

    agregarEmpleado(empleado) {
        this.empleadosACargo.push(empleado);
    }

    mostrarEmpleados() {
        console.log(`Empleados a cargo de ${this.nombre}`);
        for (const empleado of this.empleadosACargo) {
            console.log(`- ${empleado.id}: ${empleado.nombre}`);
        }
    }
}

class Programador extends Empleado {
    constructor(id, nombre, especialidad) {
        super(id, nombre);
        this.especialidad = especialidad
    }

    solicitarTicket() {
        console.log(`${this.nombre} está solicitando un ticket`);
    }

    entregarTicket() {
        console.log(`${this.nombre}, terminó la solicitud del ticket exitósamente.`);
    }
}


class GerenteProyecto extends Empleado {
    constructor(id, nombre, proyecto) {
        super(id, nombre);
        this.proyecto = proyecto;
    }

    coordinarProyecto() {
        console.log(`${this.nombre} está coordinando el ${this.proyecto}`);
    }
}

class Gerente extends Empleado {
    constructor(id, nombre, departamento) {
        super(id, nombre);
        this.departamento = departamento;
    }

    reunionGeneral() {
        console.log(`${this.nombre} llama a reunión al área de ${this.departamento}`);
    }
}


const gerente1 = new Gerente(44, "Señor Manguera", "informática");
const gerenteProyecto1 = new GerenteProyecto(184, "Tulio Triviño", "proyecto 14");
const programador1 = new Programador(99, "Cristian", "Backend");

gerente1.agregarEmpleado(gerenteProyecto1);
gerenteProyecto1.agregarEmpleado(programador1);

programador1.solicitarTicket();
programador1.entregarTicket();

gerenteProyecto1.mostrarEmpleados();
gerente1.reunionGeneral();
gerente1.mostrarEmpleados();

gerenteProyecto1.coordinarProyecto();

