using System;
using System.Collections;
using System.Collections.Generic;

namespace Jmarcosrose {
    class Program {
        public static void Main(string[] args) {
            
            Console.WriteLine("=====  Estructuras (Collecciones)  =====");
            Console.WriteLine("");
            //En arrays no hay métodos o propiedades para agregar o eliminar elementos.
            Console.WriteLine(":::::  Arrays  :::::");
            int[] myArray = new int[] {3,5,1,4,2};

            foreach(var element in myArray)
            {
                Console.Write(element + " ");
            }
            Console.WriteLine(" ");
            //Solo para ordenar.
            Console.WriteLine("Ordenacion del arreglo"); 

            myArray.Sort(myArray);

            foreach(var element in myArray)
            {
                Console.Write(element + " ");
            }
            Console.WriteLine(" ");
            Console.WriteLine("Actualiacion del arreglo");

            myArray[1] = 10;

            foreach(var element in myArray)
            {
                Console.Write(element + " ");
            }
            Console.WriteLine(" ");

            //Listas
            Console.WriteLine(":::::  Listas  :::::");
            List<int> myList = new List<int>
            {1,2,3,4,5};

            foreach(var element in myList)
            {
                Console.Write(element + " ");
            }
            Console.WriteLine(" ");

            //No se puede ordenar la lista.
            Console.WriteLine("Agregar y eliminar elementos de la lista"); 

            myList.Add(6);
            myList.Remove(2);

            foreach(var element in myList)
            {
                Console.Write(element + " ");
            }
            
            Console.WriteLine(":::::  Conjuntos en tabla  :::::");
            Hashtable myTable = new Hashtable();
            myTable.Add(1, "Primero");
            myTable.Add(2, "Segundo");
            myTable.Add(3, "Tercero");
            myTable.Add(4, "Cuarto");
            myTable.Add(5, "Quinto");

            foreach(var element in myTable.Values)
            //Imprime los elementos tipo LIFO.
            {
                Console.WriteLine(element + " ");
            }
            Console.WriteLine(" ");

            //No se puede ordenar la Tabla, solo permite agregar y eliminar
            //elementos.
            Console.WriteLine("Agregar y eliminar elementos de la tabla"); 

            myTable.Add(6, "Sexto");
            myTable.Remove(2);

            foreach(var element in myTable.Values)
            {
                Console.WriteLine(element + " ");
            }
            
            Console.WriteLine(":::::  Conjuntos  :::::");

            HashSet<int> myItem = new HashSet<int>
            {1,2,3,4,5,1,4}; //Valores repetidos que no se imprimen.

            foreach(var element in myItem)
            {
                Console.Write(element + " " + "\n");
            }
            Console.WriteLine(" ");

            //Pertenecia, inserción y eliminación.
            Console.WriteLine("Pertenencia");
            Console.WriteLine("Preguntamos si el elemento 8 existe en la lista");
            bool item = myItem.Contains(8); //Da como resultado False.
            Console.WriteLine(item);
            Console.WriteLine("Agregar y eliminar elementos");

            myItem.Add(6);
            myItem.Remove(2);

            foreach(var element in myItem)
            {
                Console.Write(element + " " + "\n");
            }

            Console.WriteLine(" ");
            //Tuplas.
            Console.WriteLine(":::::  Tuplas  :::::");

            (string name, int age) person;

            person = ("John", 25);

            Console.WriteLine($"Name: {person.name} Age: {person.age}");
            Console.WriteLine(" ");
            //Diccionarios.
            Console.WriteLine(":::::  Diccionarios  :::::");

            Dictionary<string, int> myDictionary = new Dictionary<string, int>
            {
                {"John", 25},
                {"Ann", 23},
                {"Mike", 30},
                {"Maria", 27}
            };
            foreach(var element in myDictionary)
            {
                Console.WriteLine(element);
            }
            Console.WriteLine("Agregar y eliminar elementos");

            myDictionary.Add("Rose", 22);
            myDictionary.Remove("Ann");

            foreach (var element in myDictionary)
            {
                Console.WriteLine(element);
            }

            int number = myDictionary.Count;
            Console.WriteLine("Number of elements: " + number);
            Console.WriteLine(" ");
            //Pilas.
            Console.WriteLine(":::::  Pilas  :::::");
            Stack<int> myStack = new Stack<int>();
            myStack.Push(1);
            myStack.Push(2);
            myStack.Push(3);
            myStack.Push(4);
            myStack.Push(5);
            //Las pilas ordenan en estilo LIFO.
            foreach(var element in myStack)
            Console.Write(element + " ");
            Console.WriteLine(" ");
            //Agregar y eliminar elementos.
            myStack.Push(6);          

            Console.WriteLine("Agregar elementos");
            foreach(var element in myStack)
            Console.Write(element + " ");

            Console.WriteLine("Eliminar elementos");
            myStack.Pop();
            foreach(var element in myStack)
            Console.Write(element + " ");

            Console.WriteLine(" ");
            Console.WriteLine("Pertenencia");
            Console.WriteLine("Preguntamos si el elemento 5 existe en la lista");
            bool article = myStack.Contains(5); //Da como resultado True.
            Console.WriteLine(article);
            Console.WriteLine(" ");
            //Colas.
            Console.WriteLine(":::::  Pilas  :::::");
            Queue<int> myQueue = new Queue<int>();
            myQueue.Enqueue(1);
            myQueue.Enqueue(2);
            myQueue.Enqueue(3);
            myQueue.Enqueue(4);
            myQueue.Enqueue(5);

            foreach(var element in myQueue)
            {
                Console.Write(element + " ");
            }
            Console.WriteLine(" ");

            Console.WriteLine("Eliminar elementos de la fila");
            myQueue.Dequeue();
            foreach(var element in myQueue)
            {
                Console.Write(element + " ");
            }
            Console.WriteLine(" ");

            Console.WriteLine("Devolver el numero de elementos en la fila");
            Console.WriteLine(myQueue.Count);
            Console.WriteLine("Pertenencia");
            Console.WriteLine("Preguntamos si el elemento 7 existe en la lista");
            Console.WriteLine(myQueue.Contains(7)); //Otra forma de pedir Contains y devuelve False.
            Console.WriteLine(" ");
            //Reto extra.
            myAgend();

        }
        static void myAgend()
        {
            Dictionary<string, double> myAgend = new Dictionary<string, double>();
            myAgend.Add("Daniel", 2213458958);
            myAgend.Add("Annette", 5185874122);
            myAgend.Add("Juan", 4183994126);
            
            int opcion;
            double max = 9999999999;
            do
            {
                Console.WriteLine("===  Menu de la agenda  ===");
                Console.WriteLine("1. Agregar miembro");
                Console.WriteLine("2. Actualizar miembro");
                Console.WriteLine("3. Eliminar miembro");
                Console.WriteLine("4. Ver listado");
                Console.WriteLine("5. Salir");

                Console.WriteLine("Ingresa la opcion: ");                
                if (!int.TryParse(Console.ReadLine(), out opcion))
                {
                    Console.WriteLine("::: Opcion No valida!!! :::");
                    continue;
                }
                
                switch(opcion)
                {
                    case 1:
                        Console.WriteLine("Ingresa el nombre: ");
                        string nameAd = Console.ReadLine() ?? "";
                        Console.WriteLine("Ingresa el telefono: ");                        
                        if (!double.TryParse(Console.ReadLine(), out double telAd) || telAd > max)
                        {
                            Console.Write("Telefono invalido. No debe ser mayor a 10 digitos");
                            return;
                        } 
                        if (myAgend.ContainsKey(nameAd))
                        {
                            Console.WriteLine("Ese nombre ya existe!");
                            continue;
                        }
                        else
                        {
                            myAgend.Add(nameAd, telAd);
                            Console.WriteLine("Nombre y numero ingresado correctamente");
                        }                     
                
                    break;
                    case 2:
                        Console.WriteLine("Ingresa el nombre: ");
                        string nameAc = Console.ReadLine() ?? "";
                        Console.WriteLine("Ingresa el telefono: ");
                        if (!double.TryParse(Console.ReadLine(), out double telAc) || telAc > max)
                        {
                            Console.Write("Telefono invalido. Debe ser numero y no mayor a 10 digitos");
                            return;
                        } 
                        myAgend[nameAc] = telAc;
                        Console.WriteLine("Nombre o numero actualizado correctamente");
                    break;
                    case 3:
                        Console.WriteLine("Ingresa un nombre: ");
                        string nameEl = Console.ReadLine() ?? "";
                        myAgend.Remove(nameEl);
                        Console.WriteLine("Nombre eliminado correctamente!!!");
                    break;
                    case 4:
                        foreach(var members in myAgend)
                        {
                            Console.WriteLine(members);    
                        }
                        break;
                    case 5:
                        Console.WriteLine("Agenda finalizada!!!");
                        break;
                    default:
                        Console.WriteLine(":::Opcion incorrecta!!!:::");
                        //return;
                        break;
                }
            }while(opcion != 5);
        }
    }
}