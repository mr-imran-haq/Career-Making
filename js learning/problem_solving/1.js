let a = Number(prompt("Enter First Number: "));
let op = prompt("Enter Operator (+, -, *, /)");
let b = Number(prompt("Enter Second Number: "));

let result;

switch (op) {
    case "+":
        result = a + b;
        break;

    case "-":
        result = a - b;
        break;

    case "*":
        result = a * b;
        break;

    case "/":
        if (b != 0) {
            result = a / b;
        } else {
            result = "Can't Divide By Zero";
        }
        break;

    default:
        result = "Invalid Operator!!";
}

console.log(`${num1} ${op} ${num2} = ${result}`);