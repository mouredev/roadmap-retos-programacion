/*
Ejercicio
*/

class Animal{

    constructor(name){
        this.name = name;
    }

    sound(){
    } 
}


class Dog extends Animal{

    sound(){
        console.log("Guau!")
    }
}

class Cat extends Animal{

    sound(){
        console.log("Miau!")
    }
}


function consoleSounds(animal){
    animal.sound();
}

let myDog = new Dog("Caramelo");
consoleSounds(myDog);
let myCat = new Cat("Bonny");
consoleSounds(myCat);


/*
Extra
*/

class Employee{

    constructor(id, name){
        this.id = id;
        this.name = name;
        this.employees = [];
    };

    add(employee){
        this.employees.push(employee);
    };

    consoleEmployees(){
        for(let employee of this.employees){
            console.log(`Empleado: ${employee.name}`);
        };
    };
};

class Manager extends Employee{
    
    coordinateProjects(){
        console.log(`${this.name} esta coordinando todos los proyectos de la empresa`);
    };
};

class ProjectManager extends Employee{

    constructor(id, name, project){
        super(id, name);
        this.project = project;
    };

    coordinateProject(){
        console.log(`${this.name} esta coordinando su proyecto`);
    };
};

class Programmer extends Employee{

    constructor(id, name, language){
        super(id, name);
        this.language = language;
    };

    code(){
        console.log(`${this.name} esta programando en ${this.language}`);
    };

    add(employee){
        console.log(`Un programador no tiene empleados a su cargo. ${employee.name} no se añadira.`);
    };
};

let manager = new Manager(1, "Emanuel");
let myProjectManager = new ProjectManager(2, "David", "Proyecto 1");
let myProjectManager2 = new ProjectManager(3, "Aristizabal", "Proyecto 2");
let myProgrammer = new Programmer(4, "Gongora", "Swift");
let myProgrammer2 = new Programmer(5, "Juan", "Cobol");
let myProgrammer3 = new Programmer(6, "Santiago", "Dart");
let myProgrammer4 = new Programmer(7, "Gonzalo", "Python");

manager.add(myProjectManager);
manager.add(myProjectManager2);

myProjectManager.add(myProgrammer);
myProjectManager.add(myProgrammer2);
myProjectManager2.add(myProgrammer3);
myProjectManager2.add(myProgrammer4);

myProgrammer.add(myProgrammer2);

myProgrammer.code();
myProjectManager.coordinateProject();
manager.coordinateProjects();

manager.consoleEmployees();
myProgrammer.consoleEmployees();
myProjectManager.consoleEmployees();
