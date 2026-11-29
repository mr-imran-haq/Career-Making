// Package For Array's Functions
import java.util.Arrays;

// Package For Taking Input
import java.util.Scanner;

// First Program
// public class Main {
//     public static void main(String[] args) {
//         System.out.println("Hello World");
//     }
// }


// String -- (Immutable)

public class Main {
    public static void main(String[] args) {
        // Concatation
        String name1 = "Imranul";
        String name2 = " ";
        String name3 = "Haque";

        String name4 = name1 + name2 + name3;
        System.out.println(name4);

        // CharAt()
        System.out.println(name1.charAt(0));

        // Length()
        System.out.println(name1.length());

        // Replace
        String name = name1.replace("a", "A");
        System.out.println(name);

        // Substring
        System.out.println(name.substring(0, 5));





        // ARRAY
        int[] marks = new int[3];
        marks[0] = 97;
        marks[1] = 95;
        marks[2] = 99;

        int[] marks2 = new int[3];

        // Empty Arrat jonno 0 hbe initial value. Java te intial value dey, onno lang er moto address dey na
        System.out.println(marks2[0]);

        System.out.println(marks[0]);

        // Length
        System.out.println(marks.length);

        // Sort
        Arrays.sort(marks);

        // Output After Sorting
        System.out.println(marks[0]);

        // int[] marks3 = new int[3]; // Jdi Value Jana Thake Tahole,
        int[] marks3 = {97, 98, 95};

        // 1D Array Print
        System.out.println(marks3[1]);

        int[][] finalMarks = {{97, 98, 95}, {95, 95, 98}}; // 2D Array

        // 2D Array Print
        System.out.println(finalMarks[0][0]);




        // Casting
        double price = 100.00;
        double finalPrice = price + 18;
        System.out.println(finalPrice); // Not Error Because Double Has Better Bytes But Same Jinis Int Double k nite parbe na. Karon Int er futo choto but double er oita boro.

        int p = 100;
        int fp = p + (int)18.18; // Casting
        System.out.println(fp);






        // Constants
        int age = 30;
        age = 31;
        age = 32; // Mane Poriborton hoy ar last a jeita thake seita priority beshi pay. but eita constants korte,

        final float PI = 3.14F;
        // PI = 10; // Warning dicche.
        System.out.println(PI);






        // Maths
        // Max Finding
        System.out.println(Math.max(5, 6));

        // Minimum Finding
        System.out.println(Math.min(5, 6));

        // Random Value
        System.out.println(Math.random()); // 0 - 1 er vitor man dey. ar ekhane type casting o kora jay. jemon,

        System.out.println((int)(Math.random()*100));

        





        // For Taking Input
        // Scanner sc = new Scanner(System.in);
        // System.out.println("Enter Your Age: ");
        // age = sc.nextInt(); // For Int
        // System.out.println(age);

        // System.out.println("Enter Your Age: "); 
        // float age1 = sc.nextFloat(); // For Float
        // System.out.println(age1);

        // System.out.println("Enter Your Age: ");
        // String age2 = sc.next(); // Just Take Single Word
        // System.out.println(age2);

        // String age3 = sc.nextLine(); // Take Full Sentences
        // System.out.println(age3);






        // LOOPS
        // Same as C/C++ Languages






        // Try-Catch
        try {
            System.out.println(marks[5]);
        }
        catch (Exception exception) {
            // Do Something After Catching
        }
        System.out.println("Hello It'S Still Showuing After Getting Error Just Because Of Try-Catch.");
    }
}