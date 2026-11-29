// Promises -- Promise is for "eventual" completion of task. It is an objec in JS. It is a solution to callback hell.
// let resolve_promise = new Promise((resolve, reject) => {
//     console.log("I'm a Promise");
//     resolve("Success!");
// })
// console.log(resolve_promise); // Ekhane 1/ PromiseType, 2/ Promise-State, 3/ Promise-Result ei 3 ta jinis thake. ar e-commerce er payment a ei option tai thake.
// let Error_promise = new Promise((resolve, reject) => {
//     console.log("I'm a Promise");
//     reject("Some Error!");
// })
// console.log(Error_promise);

// API jevabe Promise Pathay ar amra jevabe seita handle kori:-
// function getData1(dataID, getNextData) {
//     return new Promise((resolve, reject) => {
//         setTimeout(() => {
//         console.log("Data->", dataID);
//         resolve("Success! Hurrah!");
//         if (getNextData) {
//             getNextData();
//         }
//     }, 2000);
//     })
// };
// let promise = getData1(12300)
// console.log(promise);

// Promise resolve ba reject hoyar por seita niye kaj korte lage (.then() & .catch()).
// const getPromise = () => {
//     return new Promise((resolve, reject) => {
//         console.log("Hello!");
        // resolve("Success! Hurrah!");
//         reject("Error!!!!");
//     });
// };
// let promise1 = getPromise();
// promise.then((res) => {
// promise1.catch((err) => {
    // console.log("Promise Fullfilled.", res);
//     console.log("Promise Rejected!.", err);
// });

// 6. Promise Chains
// function async1() {
//     return new Promise((resolve, reject) => {
//     setTimeout(() => {
//         console.log("Data1");
//         resolve("Success! Yeah!!!");
//     }, 5000);
//     });
// }
// function async2() {
//     return new Promise((resolve, reject) => {
//     setTimeout(() => {
//         console.log("Data2");
//         resolve("Success! Yeah!!!");
//     }, 6000);
//     });
// }
// console.log("Fetching Data1.....");
// async1().then((res) => {
//     console.log(res);
//     console.log("Fetching Data2.....");
//     async2().then((res) => {
//         console.log(res);
//     });
// });

// Ba 

function getData(dataID) {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            console.log("Data:", dataID);
            resolve("Success!");
        }, 7000);
    });
}

// Promise Chaining
// getData(1).then((res) => {
//     console.log(res);
//     getData(2).then((res) => {
//         console.log(res);
//     });
// });

// Promise Chaing Part-2
console.log("Fetching Data3.....");
getData(3).then((res) => {
    console.log("Fetching Data4.....");
    return getData(4);
    }).then((res) => {
        console.log("Fetching Data5.....");
        return getData(5);
    }).then((res) => {
        console.log(res);
    });