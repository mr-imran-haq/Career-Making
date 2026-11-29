// ATTRIBUTES
// 1. getAttribute --To find a div/class/id/p/etc's attrbute names
let div = document.querySelector("div");
console.log(div);

let id = div.getAttribute("id");
console.log(id);

let name = div.getAttribute("name");
console.log(name);

// We can do that this way too.
let p = document.querySelector("p");
console.log(p.getAttribute("class"));



// 2. setAttribute --To SET a div/class/id/p/etc's attrbute names
let p1 = document.querySelector("p");
console.log(p1.setAttribute("class", "newClass")); // it changes in inspect's element not Console.



// 3. Style -- To Set Nodes a STYLE
// let div1 = document.querySelector("div");
// console.log(div1.style);

// // For Change VALUE
// div1.style.backgroundColor = "green"
// div1.style.fontSize = "26px"




// INSERT ELEMENTS
// 1. node.append(el)
// Normal Way
let newbtn = document.createElement("button");

newbtn.innerText = "Click Me!";
console.log(newbtn); // It will never be shown in web. BUT

// To create a Button in WEB's BOX
// let div2 = document.querySelector("div");
// div2.append(newbtn);

// 2. node.prepend(el) -- ei button ta just ekdom parameter er samne boshbe.
// div2.prepend(newbtn);

// 3. node.before(el) -- ei button ta just ekdom sobar samne boshbe.
// div2.before(newbtn);

// 3. node.after(el) -- ei button ta just ekdom div cmplt hoyar por div er shese boshbe.
// div2.after(newbtn);


// Eivabe sob khetre edit kora jay.
// let newHeading = document.createAttribute("h1");
// newHeading.innerHTMl = "<i>Hi, I am New!</i>";

// document.querySelector("body").prepend(newHeading);



// Delete Elements
// let para = document.querySelector("p");
// para.remove();

// newheading.remove();
