// Sync in JS
// 1. Synchronous -- Line by Line Code Execute hoye output dibe.
console.log("Hi");
console.log("Hello");
console.log("Hmm");

// 2. Asynchronous -- Kono Line a Code execute hote time lagle porer line er code a chole jay ar sei line tai age execute hoy then porer line gulou same vabe execute hoye jay but jkhn sei time neya line ta execute hoye jabe tkhn tar output dekhaya dibe.
function hello() {
    console.log("Hello!");
}
setTimeout(hello, 2000); // 2000 = 2 sec

// Ba

console.log("One");
console.log("Two");
setTimeout(() => {
    console.log("Three");
}, 4000); // Timeout
console.log("Four");

// 3. CallBack --A CallBack is a Function Passed as an Argument to another function.
function sum(a, b) {
    console.log(a+b);
}
function calculator(a, b, sumCallBack) {
    sumCallBack(a, b);
}
calculator(1, 2, sum); // CallBack Eitao Hoy

// Ba

calculator(1, 2, (a, b) => { // Eita
    console.log(a + b);
})

// Ba

function getData(dataID) {
    //2s
    setTimeout(() => {
        console.log("Data->", dataID);
    }, 2000);
}
getData(123);

// Ba

function getData(dataID, getNextData) {
    //2s
    setTimeout(() => {
        console.log("Data->", dataID);
        if (getNextData) {
            getNextData();
        }
    }, 2000);
}
getData(1, () => {
    getData(2, () => {
        getData(3, () => {
            getData(4);
        });
    }); // Ek Parameter na deyar karon eivabe deya jay na. arekta parameter a dite nileo alada ekta func baniye call korte hoy.
});

// Another Example: 
const hellow = () => {
    console.log("Hey!");
};
setTimeout(hellow, 3000); // Hello is callBack and Settimer is asynchronous.

// 4. CallBack Hell --Nested CallBack Stacked Below One Another Forming a Pyramid Structure. (Pyramid of DOOM) This style of Programming becomes Difficult to Understand & Manage.
let age = 19;
if (age >= 18) {
    if (age >=60) {
        console.log("Senior");
    }
    else {
        console.log("Middle");
    }
}
else {
    console.log("Child");
}