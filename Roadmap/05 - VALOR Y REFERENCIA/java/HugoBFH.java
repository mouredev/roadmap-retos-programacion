import java.util.Arrays;
public class ValorReferencia {
  public static void cambiar(int n) {
    n = 100;
  }
  public static void cambiarArreglo(int[]arr) {
    arr[0]=99;
  }
  public static void main (String[]args) {
    //Asignacion
    
     //Por valor
    int a = 10;
    int b = a;
    a = 20;
    System.out.println(a); //20
    System.out.println(b); //10
    
     //Por referencia
    int[] arregloA = {1,2,3};
    int[] arregloB = arregloA;
    arregloA[0] = 99;
    System.out.println(arregloB[0]); //99
    
     //Caso especial
    String textoA = "Hola";
    String textoB = textoA;
    textoA = "Adios";
    System.out.println(textoA); //Adios
    System.out.println(textoB); //Hola

    //Pasar variables a funciones

     //Paso por valor
    int numeros = 5;
    cambiar(numero);
    System.out.println(numero); //5

     //Pasa por referencia
    int[] numeros = {1,2,3}
      cambiarArreglo(numeros);
    System.out.println(numeros[0]); //99
  }
}

//EXTRA
import java.util.Arrays;
public class ValorReferencia {
  public static void main(String[]args) {
    System.out.println("INTERCAMBIO POR VALOR");
    int numA = 10;
    int numB = 20;
    System.out.println("Originales: numA = " + numA + ", numB = " + numB);
    int[] nuevosValores = intercambiarPorValor(numA, numB);
    int nuevoA = nuevosValores[0];
    int nuevoB = nuevosValores[1];
    System.out.println("Nuevas: nuevoA = " + nuevoA + ", nuevoB = " + nuevoB);
    System.out.println("Originales: numA = " + numA + ", numB = " + numB + "(Se conservaron) \n");
    System.out.println("INTERCAMBIO POR REFERENCIA");
    int[] refA = {100};
    int[] refB = {200};
    System.out.println("Originales: refA[0] = " + refA[0] + "refB[0] = " + refB[0]);
    int[] nuevasRefs = intercambioPorReferencia(refA, refB);
    int nuevaRefA = nuevasRefs[0];
    int nuevaRefB = nuevasRefs[1];
    System.out.println("Nuevas: nuevaRefA = " + nuevaRefA + ", nuevaRefB = " + nuevaRefB);
    System.out.println("Originales: refA[0] = " + refA[0] + "refB[0] = " + refB[0] + "(Se conservaron)"); 
  }
  public statc int[] intercambiarPorValor(int a, int b) {
    int temp = a;
    a = b;
    b = temp;
    returtn new int[] {a, b};
  }
  public statc int[] intercambiarPorReferencia(int[] a, int[] b) {
    int temp = a[0];
    a[0] = b[0];
    b[0] = temp;
    returtn new int[] {a[0], b[0]};
  }
}
    
  
    
