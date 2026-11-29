// OBJCT - ORIENTED PROGRAMMIN
// 1. Creating a Prototype
// --It's a DICT type
const employee = {
    calcTax1() {
        console.log("Tax Rate Is 10%!"); // 1
    },                                     // These 1, 2 are same. just diferent syntex.
    calcTax2 : function () {
        console.log("Tax Rate Is 10%!"); // 2
    }
};

// 1st Employee
const karanArjun = { // OBJECT
    salary : 50000,
    calcTax1() {
        console.log("Tax Rate Is 20%!"); // (*If object and prototype have same method, object's method will be used)
    },
};
// 2nd Employee
const karanArjun1 = { // OBJECT
    salary : 50000,
};
// 3rd Employee
const karanArjun2 = { // OBJECT
    salary : 50000,
};
// 4th Employee
const karanArjun3 = { // OBJECT
    salary : 50000,
};
// 5th Employee
const karanArjun4 = { // OBJECT
    salary : 50000,
};

// 1st Employee
karanArjun.__proto__ = employee; //We Can Set Prototype using __proto__ 

console.log(karanArjun);

// 2nd Employee
karanArjun1.__proto__ = employee;
console.log(karanArjun);

// 3rd Employee
karanArjun2.__proto__ = employee;
console.log(karanArjun);

// 4th Employee
karanArjun3.__proto__ = employee;
console.log(karanArjun);

// 5th Employee
karanArjun4.__proto__ = employee;
console.log(karanArjun);







// 2. Class in JS
class ToyotaCar {
    constructor(brand, milage) { // constructor
        this.brand = brand;
        this.milage = milage
        console.log("Creating New Object!");
    }
    start() { // method 1
        console.log("Car Start");
    }
    stop() { //method 2
        console.log("Car Stop");
    }
    // setBrand(brand) { // Properties if there is no constructore.
    //     this.brand = brand;
    // }
}

let fortuner = new ToyotaCar("Fortuner", 10); // Obj Creating & Properties Call
let marcedes = new ToyotaCar("Marcedes", 12); //OBJ Creating & Properties Call

fortuner.start(); // Func call
marcedes.stop();

console.log(fortuner);
console.log(marcedes);

marcedes.brand = "MArcedes"; // Value Changing
console.log(marcedes); // After Changing





// 3. Inheritance is JS
class Parent {
    hello() {
        console.log("Hello!");
    }
}
class Child extends Parent {

}

let obj = new Child();
obj.hello();


// 4. Super Key
class Person {
    constructor(name) {
        console.log("It is now in Parent Constructor, Then it will go to  child Constructor Now.")
        this.spiecies = "Homo Sephians";
        this.name = name;
    }
    eat() {
        console.log("Eat");
    }
}

class Engineer extends Person {
    constructor(name) {
        console.log("First it Enter in Child Constructor But for Super Key it will go to Parent Constructor.")

        super(name); // To invoke parent class constructor & if it not contains the child constructor's args then the args will be undefined.
        console.log("Now It is in Childe constructor.")
    }
    work() {
        super.eat(); // Amra parent class er func direct child class a access korte pari na tai amder super class use kore diclare korte hoy.
        console.log("Work");
        console.log("Solve Problems, Build Something!");
    }
}
let engObj = new Engineer("Imran");
console.log(engObj);
engObj.work();