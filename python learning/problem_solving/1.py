num1 = float(input("Enter First Number: "))
op = input("Enter A Operator: (+, -, *, /) ")
num2 = float(input("Enter 2nd Number: "))

match op:
    case "+" :
        result = num1 + num2
        
    case "-" :
        result = num1 - num2
        
    case "*" :
        result = num1 * num2
        
    case "/" :
        if (num2 != 0):
            result = num1 / num2
            
        else:
            print("Can't Divided By Zero")
    
    case _:
        print("Invalid Operator!!")
        print("Try Again!!")
        
print(f"{num1} {op} {num2} = {result}")