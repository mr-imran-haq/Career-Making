amount = float(input("Enter amount: "))
currency = input("Convert USD or EUR to BDT: ").upper()

if currency == "USD":
    result = amount * 122
    print(f"{amount} USD = {result:.2f} BDT")

elif currency == "EUR":
    result = amount * 140
    print(f"{amount} EUR = {result:.2f} BDT")

else:
    print("Invalid Currency!")