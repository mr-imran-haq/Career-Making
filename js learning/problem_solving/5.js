let sub1 = Number(prompt("Enter Bangla marks:"));
let sub2 = Number(prompt("Enter English marks:"));
let sub3 = Number(prompt("Enter Math marks:"));
let sub4 = Number(prompt("Enter Physics marks:"));
let sub5 = Number(prompt("Enter Chemistry marks:"));

let total = sub1 + sub2 + sub3 + sub4 + sub5;
let average = total / 5;

let grade;

if (average >= 80) {
    grade = "A+";
}

else if (average >= 70) {
    grade = "A";
}

else if (average >= 60) {
    grade = "A-";
}

else if (average >= 50) {
    grade = "B";
}

else if (average >= 40) {
    grade = "C";
}

else if (average >= 33) {
    grade = "D";
}

else {
    grade = "F";
}

console.log("----- RESULT -----");
console.log(`Total Marks: ${total}`);
console.log(`Average: ${average.toFixed(2)}`);
console.log(`Grade: ${grade}`);