let temp = Number(prompt("Enter temperature:"));
let unit = prompt("Convert to (C/F/K):").toUpperCase();

let result;

if (unit == "F") {
    result = (temp * 9/5) + 32;
    console.log(`${temp}°C = ${result.toFixed(2)}°F`);
}

else if (unit == "C") {
    result = (temp - 32) * 5/9;
    console.log(`${temp}°F = ${result.toFixed(2)}°C`);
}

else if (unit == "K") {
    result = temp + 273.15;
    console.log(`${temp}°C = ${result.toFixed(2)}K`);
}

else {
    console.log("Invalid Unit!");
}