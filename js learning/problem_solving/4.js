let amount = Number(prompt("Enter amount:"));
let currency = prompt("Convert USD or EUR to BDT:").toUpperCase();

let result;

if (currency == "USD") {
    result = amount * 122;
    console.log(`${amount} USD = ${result.toFixed(2)} BDT`);
}

else if (currency == "EUR") {
    result = amount * 140;
    console.log(`${amount} EUR = ${result.toFixed(2)} BDT`);
}

else {
    console.log("Invalid Currency!");
}