temp = float(input("Enter temperature: "))
unit = input("Convert to (C/F/K): ").upper()

if unit == "F":
    result = (temp * 9/5) + 32
    print(f"{temp}°C = {result:.2f}°F")

elif unit == "C":
    result = (temp - 32) * 5/9
    print(f"{temp}°F = {result:.2f}°C")

elif unit == "K":
    result = temp + 273.15
    print(f"{temp}°C = {result:.2f}K")

else:
    print("Invalid Unit!")