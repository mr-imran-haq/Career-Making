// EVENT
// 1. Event Handling using ID
let btn1 = document.querySelector("#btn1");
btn1.onclick = () => {
    console.log("Handler");
    let a = 25; // Emni ekta diye test korlam
    a++;
    console.log(a);
}

// Event Handling using PROPERTY
let div = document.querySelector("div");
div.onmouseover = () => {
    console.log("You Are Hovering");
}

// 2. Event Object/Function -- It is special object that has details about the event.
// All event handlers have access to the Event Object's properties and methods
let btn2 = document.querySelector("#btn2");
btn2.ondblclick = (evnt) => {
    console.log(evnt);
    console.log(evnt.type);
    console.log(evnt.target);
    console.log(evnt.clientX, evnt.clientY);
}

// Event Listeners (BEST WAY Between this Above 3. The BEST is because we can use same cmd for MULTIPLE EVENT)
let btn3 = document.querySelector("#btn3");
btn3.addEventListener("click", () => { // Event- 1
    let i = 1;
    console.log(`Button Was Clicked ${i} Times`);
})
const handler = () => { // Event- 2
    let i = 2;
    console.log(`Button Was Clicked ${i} Times`);
}

btn3.addEventListener("click", handler);

btn3.addEventListener("click", (evnt) => { // Event- 2
    let i = 3;
    console.log(`Button Was Clicked ${i} Times`);
    console.log(evnt);
    console.log(evnt.type);
})
// Same Lines but Many Events, That's Why We wil use it al the time



// Remove Event Listener
btn3.removeEventListener("click", handler); // Eita use korte sei func k ekta varriable a nite hbe. (33 Line Dekho)



// Problem Class - 8
let mode = document.querySelector("#btn4");
let currentMode = "Light";

mode.addEventListener("click", () => {
    if (currentMode === "Light") {
        currentMode = "Dark";
        document.querySelector("body").style.backgroundColor= "black";
    }
    else {
        currentMode = "Light";
        document.querySelector("body").style.backgroundColor= "white";
    }

    console.log(currentMode);
})

// Same Work But In Different Way
let mode1 = document.querySelector("#btn5");
let currentMode1 = "Light";
let body = document.querySelector("body");

mode1.addEventListener("click", () => {
    if (currentMode1 === "Light") {
        currentMode1 = "Dark";
        body.classList.add("dark");
        body.classList.remove("light");
    }
    else {
        currentMode1 = "Light";
        body.classList.add("light");
        body.classList.remove("dark");
    }

    console.log(currentMode1);
})