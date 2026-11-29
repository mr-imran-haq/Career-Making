// OOPS
class Pen {
    // Blue Print
    String color; // Properties
    String type;

    public void write() {
        System.out.println("Writing SomeThing");
    }

    public void printColor() {
        System.out.println(this.color); // This mane Class er vitorer Propertise gulor access dibe, then .color sei propertiese a chilo jonno ei function call korle value pabe jeita object a use kora hocche.
    }
}

class Student {
    String name;
    int age;

    public void printInfo() {
        System.out.println(this.name);
        System.out.println(this.age);
    }

    Student() {
        System.out.println("Non-Parameterized Manual Constructor Working..");
    }

    Student(String name, int age) {
        this.name = name;
        this.age = age;
    }

    // Copy Constructor
    Student(Student s2) {
        this.name = s2.name;
        this.age = s2.age;
    }

    // Polymorphism
    public void printName(String name) {
        System.out.println(name);
    } 

    public void printAge(int age) {
        System.out.println(age);
    }

    public void nameAge(String name, int age) {
        System.out.println(name + " " + age);
    }
}

public class oops {
    public static void main(String[] args) {
        Pen pen1 = new Pen();
        pen1.color = "Blue";
        pen1.type = "Gel"; // Properties Calling

        pen1.write(); // Method Calling

        Pen pen2 = new Pen(); // Creating New Object
        pen2.color = "Black";
        pen2.type = "BallPoint";

        pen1.printColor();
        pen2.printColor();



        // Student Class Er kaj
        Student s1 = new Student("Imran", 23);
        s1.printInfo();

        Student s2 = new Student(s1);
        s2.printInfo();

        // Polyphormism
        s1.nameAge(s1.name, s1.age);
    }
    
}