console.log("Hello World!"); //for printing
// Template Literals
let specialString = `This is a template literals`;
console.log(specialString);

age = 24; // variable

name = "Imran";
console.log(name);
x = null;
y = undefined;
price = 99.99;
isFollow = false; // true or false
console.log(x, y);

// js is dynamicaly typed lang. data type declare korte hoy na. JS is case sensitive.

//mdn web docs a sob data ache.

// var : variable can be re-declared and updated. a global scope variable.
//let : variable cannot be re-declared but can be updated. a block scope variable.
//const : variable cannot be re-declared or updated. a block scope variable.


// we use let and const for variable because var is old system and it is global scope variable.

let fullName = "Tony Stark";

console.log(typeof age); // age er type dekhte.

// Obj
const student = {
    fullName : "Imranul Haque",
    age : 23,
    cgpa : 3.90,
    isPass : true
};

// Obj key's value can be changed.
student["age"] += 1;

console.log(`Name : ${student.fullName} And CGPA: ${student.cgpa}`)
console.log(student);
console.log(student["fullName"]);
console.log(student.age);

// Practice For Class-1
const Product = {
    name : "Parker Jotter Standard CT Ball Pen (Black)",
    rating : 4,
    review : 7002,
    deal : "Deal of the Day",
    price : 285,
    discount : 5,
    offerPrice : 270
};

console.log(Product);

// string power
z = "abc";
z2 = "123";
z3= "345";
z4 = "890";

z5 = z + z2;
z6 = z3 + z4;

console.log(z5, z6);









// Operator and Conditional Statement
// ** as power 5**2=25
// a++, ++a, a--, --a
// same as other lang
// =, +=, -=, /=, *=, %=, **=
// ==, !=, ===(Equal to & Type), !===(not eq & Type), <, >, <=, >=  --Comparison Operator

let z7 = 5;
let z8 = "5";

console.log("a == b: ", z7==z8); // True, because system first change b to string to number then execute the step.
// But if we dont want to change Data Type then we use (=== or !===)

// &&-And, !!-Or, !-Not  --Logical Operator




// If & Else Statement
let mode = "Bright";
let color;

if(mode == "Dark") {
    color = "Black";
}
else if (mode == "Bright") {
    color = "Bright";
}
else {
    console.log("Invalid!");
}

console.log(color);

// Ternary Operators
// condition ? true output : false output
let result = age > 18 ? "Adult" : "Not Adult"; // Output gulor jaygay direct console.log use kora jay.
console.log(result);



// Switch
const expr = "Papayas";
switch (expr) {
  case "Oranges":
    console.log("Oranges are $0.59 a pound.");
    break;
  case "Mangoes":
  case "Papayas":
    console.log("Mangoes and papayas are $2.79 a pound.");
    // Expected output: "Mangoes and papayas are $2.79 a pound."
    break;
  default:
    console.log(`Sorry, we are out of ${expr}.`);
}


// One-Time Popup:
// alert("Hello Boss!");

// Input Taking From Users:
// let input = prompt("Enter Your Reply");
// console.log(input);

// Practice For Class-2








// Loops & Strings
// For
for (let i = 1; i <= 5; i++) {
    console.log(i);
} // same as other lang

// While and Do-While Loops are also same.

// (For-Of Loop) -- Use for Array and String -- iterator -> Character
let str = "Imranul Haque";
let size = 0;
for (let i of str) {
    console.log("i = ", i);
    size++;
}
console.log("String Size: ", size);

//(For-In Loop) -- Used For Objects and Arrays
for(let key in student) {
    console.log(key, " : ", student[key]);
}


// String (Immutable)
console.log(str.length);
console.log(str[0]);

z9 = str.toUpperCase();
console.log("abc".toUpperCase());
z10 = str.toLowerCase(); // Original string will not be changed.

// Trim
str1 = "      hug   hjh     "
z11 = str1.trim();
console.log(z9, z10, z11);

// Slicing
let str2 = "Hello";
console.log(str2.slice(0, 2));

// Concating
console.log(str1.concat(str2));
console.log(str1+str2);

// Replace
str3 = str2.replace("l", "e");
console.log(str3);

// Replace All
str4 = str2.replaceAll("l", "e");
console.log(str4);

//CharAt
console.log(str2.charAt(2));

// Practice For Class 3
// let name1 = prompt("Enter Your FullName!");

// let modName = name1.replaceAll(" ", "");
// let len = name1.length;

// let userName = `@${modName.toLowerCase()}${len}`;
// console.log(userName);






// Array
let heroes = ["Captain America", "Ironman", "Thor", "Doctor Strange", "Spider Man"];
heroes.push("Sang chi");
console.log([1, 2, 3].push(4));
n = heroes.length;

for(let i = 0; i < n; i++) {
    console.log(heroes[i]);
}

console.log(heroes.pop());

heroes[1] = "Black Widow";
for(let i of heroes) {
    console.log(i);
}


// toSring -- converts to string
let marks = [10, 11, 12];
console.log(marks.toString());

// Concat
let all = heroes + "," + marks; //return type string
console.log(all);

all1 = marks.concat(heroes); // return type array
console.log(all1);

// Unshift --add el to start idx
let val = marks.unshift(9);

// Shift -- Dlete Form Start and Return
let val2 = heroes.shift();

for(let val of marks) {
    console.log(val);
}
console.log(val2);

// Slice
console.log(heroes.slice(1, 3));

// Splice -- arr.splice(startIdx(ADD), delCount(Remove), newEl1....(replace)).
console.log(heroes.splice(1, 1, "Hydra")); //Hydra will be positioned a the starting idx you chose like = 1.
console.log(heroes);
console.log(heroes.splice(2, 2));

// Practice For Class 4








// Funtions/Methods
// Without Parameter
function myFunc() {
    console.log("Hello!");
}
myFunc();

// Using Parameter
function myFunc1(msg) {
    console.log(msg);
}
myFunc1("Fahhh!");

//(*****) ARROW FUNC
(a, b) => {
    console.log(a+b);
}

// Store a ARROW Func to Variable
const arrowSum = (a, b) => {  // let o hote pare but val change kora jabe let thakle.
    console.log(a+b);
}

arrowSum(3, 5);


// Store a ARROW Func to Variable with Non-Para
const print = () => {
    console.log("HEY!");
}

print();


// ForEach Loop in Array With Function as Para.
let arr = [1, 2, 3, 4, 5];
arr.forEach(function printVal(val) {
    console.log(val);
}) // foreach arr er vitorer prottekta element k niye ese function er val a dibe ar func prottekta arr element er upor instruction execute korbe.

//same kaj ta arrow function diye korte hole,
arr1 = ["Dhaka", "Sirajganj", "Natore", "Bagha"];
arr1.forEach((val, idx) => { // Default a "arr" parameter hshabe thake.
    console.log(val, idx);
})



//***
let nums = [10, 11, 20, 23, 30];
let callBack = (nums) => {
    console.log(nums * nums);
};

nums.forEach(callBack);


// Some More Array Methods


// MAP -- Creates a new array with the results of some operation. The value its callback returns are used to form new array

let newArr = nums.map((val) => { 
    // arr.map(callbackFunc(value, index, array))
    return val * 2;
})
console.log(newArr);

nums.map((val) => { 
    // arr.map(callbackFunc(value, index, array))
    console.log(val * 2);
})

// FILTER --Create a new array of elements that gives true for a condition/filter
//It also called,
//Conditon Function

let evenArr = nums.filter((val)=> {
    return val % 2 == 0;
})

console.log(evenArr);

let oddArr = nums.filter((val)=> {
    return val % 2 !== 0;
})

console.log(oddArr);

let Arr = nums.filter((val)=> {
    return val > 20;
})

console.log(Arr);



// Reduce --Performs some operations & reduces the array to a single value. It returns that single value.

let output = nums.reduce((res, curr) => {
    return res + curr;
})

console.log(output);

// For Largest Val
let output1 = nums.reduce((prev, curr) => {
    return prev > curr ? prev : curr;
})

console.log(output1);


// Practice For Class- 5









// DOM Part- 1
// 1/ Window Object -- The window object with lots of properties and methods. *It is a global oject with lots of properties and methods.

console.log("Hello");
window.console.log("Hello with Window and both are same");

// What is DOM -- When a web page is loaded, the browser creaes a Document Object Model (DOM) of the page

// 2/ Documnet -- To watch document in window where every html stored.
console.log(window.document);
// And to watch the data in document
console.dir(window.document) // Print the Document's Properties and Objects

// 3/ HTML & Body
// To view html's body's val and body's object
console.log(document.body);
console.dir(document.body);

// We can do it for Head, Same as Body

// 4/ (div/script)
console.dir(document.body.childNodes);
console.dir(document.body.childNodes[0]);

// 5/ Last Nodes
// To change body's background color
// document.body.style.backgroundColor = "green";

// To change Header Line
// document.body.childNodes[3].innerText = "ABCD";




// DOM Manipulation
// 1/ Selecting with ID
let button = document.getElementById("myId");
console.dir(button);

// 2/ Selecting with Class
let headings = document.getElementsByClassName("myClass");
console.dir(headings);
console.log(headings);

// 3/ Selecting with Tag
let parahs = document.getElementsByTagName("p");
console.dir(parahs);


// 4/ Query Slector For Class/ID/Tag
let firstEl = document.querySelector("#myId");
console.dir(firstEl);

// 4/ Query Slector (For All) For Class/ID/Tag
let allEl = document.querySelectorAll("p");
console.dir(allEl);

let allEl1 = document.querySelectorAll(".myClass");
console.dir(allEl);

// 5/ To Access Childnodes of a ParentNode
let allE2 = document.querySelector("div").children;
console.dir(allE2);




// Properties
// 1/ tagName -- For print that's type
console.log(firstEl.tagName);

// Or
let el = document.querySelector("p");
console.dir(el.tagName);