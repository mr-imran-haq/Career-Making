sub1 = float(input("Enter Bangla marks: "))
sub2 = float(input("Enter English marks: "))
sub3 = float(input("Enter Math marks: "))
sub4 = float(input("Enter Physics marks: "))
sub5 = float(input("Enter Chemistry marks: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
average = total / 5

if average >= 80:
    grade = "A+"

elif average >= 70:
    grade = "A"

elif average >= 60:
    grade = "A-"

elif average >= 50:
    grade = "B"

elif average >= 40:
    grade = "C"

elif average >= 33:
    grade = "D"

else:
    grade = "F"

print("\n----- RESULT -----")
print(f"Total Marks: {total}")
print(f"Average: {average:.2f}")
print(f"Grade: {grade}")