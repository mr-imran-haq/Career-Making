let birthDate = new Date(prompt("Enter your birth date (YYYY-MM-DD): "));
let today = new Date();

let age = today.getFullYear() - birthDate.getFullYear();
let month = today.getMonth() - birthDate.getMonth();
let day = today.getDate() - birthDate.getDate();

if (day < 0) {
    month--;
    let previousMonth = new Date(today.getFullYear(), today.getMonth(), 0);
    day += previousMonth.getDate();
}

if (month < 0) {
    age--;
    month += 12;
}

console.log(`Age: ${age} years, ${month} months, ${day} days`);