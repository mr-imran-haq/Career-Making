// FETCH API --The Fetch API provides an interfaces for fetching (sending/recieving) resources (It use Request and Response Objects)
// The fetch() method is used to fetch a resources(Data). (API - Application Programing Interface)

// 1. API Call
// const URL = "https://catfact.ninja/facts";
// const factPara = document.querySelector("#fact");
// const btn = document.querySelector("#btn");


// const getFacts = async () => {
//     console.log("Getting Data .....")
//     let response = await fetch(URL);
//     console.log(response); // JSON Format
//     let data = await response.json(); // Used To Make Data Readable
//     factPara.innerText =  data.data[1].fact;
// }
// btn.addEventListener("click", getFacts);

// Same Kaj With Promise Chaining
// function getFacts1() {
//     fetch(URL).then((response) => {
//         return response.json();
//     })
//     ,then((data) => {
//         console.log(data);
//         factPara.innerText = data.data[0].fact;
//     });
// }
// btn.addEventListener("click", getFacts);


// 2. HTTP Request and Response








// Project -- Currency Calculator
