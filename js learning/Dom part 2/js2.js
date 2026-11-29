// 2/ innerText
let div = document.querySelector("div").innerText;
console.dir(div);
// For Setting a NEW VALUE with innerText
// console.dir(div1.innerText = "abcd"); // Value Change

// 3/ innerHTML
let div1 = document.querySelector("div");
console.dir(div1.innerHTML);
// For Setting a NEW VALUE with innerHTML
// console.dir(div1.innerHTML = "<div>inner div</div>"); // Value Change

// 4/ textContent
let heading = document.querySelector("h1");
console.dir(heading.innerText); // output = ""
console.dir(heading.textContent); // output = "Old Heading"