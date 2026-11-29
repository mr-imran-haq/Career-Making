// Async-Await -- Async Function Always returens a promise(await pauses the eexecution of its surrounding async function until the promise is settled)

// BASIC (
// 1. Async
async function hello() {
    console.log("Hello");
}
console.log(hello());

// 2. Await
function api() {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            console.log("Weather Data");
            resolve(200);
        }, 2000);
    });
}
async function getWeatherData() {
    await api(); // 1st call
    await api(); // 2nd call
}
console.log(getWeatherData());
// )

// Async-Await
function getData(dataID) {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            console.log("Data:", dataID);
            resolve("Success!");
        }, 5000);
    });
}
async function getAllData() {
    console.log("Fetching Data 1....");
    await getData(1);
    console.log("Fetching Data 2....");
    await getData(2);
    console.log("Fetching Data 3....");
    await getData(3);
}
console.log(getAllData());




// IIFE
// (async function () {
//     console.log("Fetching Data 1....");
//     await getData(1);
//     console.log("Fetching Data 2....");
//     await getData(2);
//     console.log("Fetching Data 3....");
//     await getData(3);
// })