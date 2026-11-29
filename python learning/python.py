# STRING (Immutable)
print("STRING\n\n\n")
# Slicing
str0 = "imranul haque"
str1 = "I am a student of DIU and i am a Man"
print(str0[1 : 4])
print(str0[ : 4])
print(str0[0 :])
# Negative Index Slicing
print(str0[-3 : -1])

# String er shese ul j word ba string a ache seita diye dibe.
print(str0.endswith("ul"))

# String er prothom word er prothom letter ta capital letter kore dibe
print(str0.capitalize())

# Replace
print(str0.replace("haque", "Haque"))

# Find
print(str0.find("imranul haque"))

# Count
print(str1.count("am"))





# LIST (Mutable)
print("\n\nLIST\n\n\n")
marks = [87, 64, 33, 95, 76]
student = ["Karan", 85, "Dhaka"]

# Printnig First Index
print(student[0])

# Printing the length of a string
print(len(student))

# Changing Value Of a List
marks[0] = "Imran" # Value Change
print(marks)

# Same Work As String
print(marks[1 : 4])
print(marks[ : 4])
print(marks[0 :])



# List Method

list = [2, 1, 3]

# Append
list.append(4)
print(list)

# Sorting
list.sort()
print(list)

# Sorting For Descending
list.sort(reverse=True)
print(list)

# Reverse List
list.reverse()
print(list)

# Insert By (Idx, El)
list.insert(2, 10)
print(list)

# Remove
list.remove(1) # Remove By Value
print(list)

# Pop 
list.pop(2) # Remove By Index
print(list)

# Copy 1 Variable's Value to Another Variable's Value
list1 = [1, 2]
list = list1.copy()
print(list)






# TUPLE (immutable)
print("\n\nTUPLE\n\n")
tup = (87, 64, 33, 95, 76) # Tuple
tup1 = () # Tuple
tup2 = (1,) # Tuple
tup3 = (1, 2 + 3) # Tuple

# Tuple Can Be Printed By Index
print(tup[0])

# Type Function
print(type(tup1))
print(tup3)

# Tuple Methods

# Index
print(tup.index(33)) # By Value/Element

# Count
print(tup.count(33)) # By Value/Element




# For Input

# movie = input("Enter A Movie Name: ")
# num = int(input("Enter A Number: "))






# DICTIONARY - (Mutable)
print("\n\nDICTIONARY\n\n")
dict = {
    "name" : "Imran",
    "cgpa" : 3.90,
    "topic" : ("Math", "Eng"),
    "is_adult" : True,
    19.99 : 94.4,
    "friend" : {
        "Phy" : 90,
        "Chem" : 91,
    },
    "marks" : ["Marks", ["Math", 90], ["Eng", 95]]
}

print(dict)
print(dict["name"])
print(dict["marks"])
print(dict["marks"][1])
print(dict["friend"]["Phy"])

# Key finding -Return All Keys
# print(list(dict.keys())) # Type Casting

# To assign or add new Value
dict["name"] = "Imranul"
print(dict["name"])

# Item inding -- Returns All (Key, Val) Pairs as Tuples
print(dict.items())

# Values -- Returns All Values
print(dict.values())

# Get -- Returns The Key According To Value
print(dict.get("name"))

# Update -- Inserts The Specified Items to the Dictionary
dict1 = {"age" : 16}
dict.update(dict1)
print(dict)








# SET - (Immutable)
print("\n\nSET\n\n")
nums = {1, 2, 3, 4, "Imran"}
set2 = {1, 2, 2, 2} # Repeated el stored only once, so it resolved to {1, 2}

null_set = set()

print(nums)
print(type(nums))
print(len(nums))

# Add
nums.add("Hello")

# Remove
nums.remove("Imran")

# Clear
set2.clear() # Empties the set

# Pop
nums.pop() # Removes a Random Value

# Union
set2.union(nums) # Combine both set vals and return new

# Intersection
set.intersection(set2) # Combine common vals and return new







# LOOPS
print("\n\nLOOPS\n\n")
# 1. While
list2 = [1, 2, 3]
idx = len(list2)
i = 0

while i < idx:
    print("Hello!", list2[i])
    i += 1
    
    
# 2. For
for el in list2:
    print(el)
    

# 3. For Else
for el in list2:
    print("El-", el)
else:
    print("END")
    

# 4. Range
for el in range(5):
    print("Nums-", el)
for el in range(3, 8):
    print("Nums-", el)
for el in range(1, 12, 2):
    print(" Odd Nums-", el)
for el in range(19, 12, -2):
    print(" Odd Nums-", el)
for i in range(10):
    pass # Loop er vitor kono kaj korbe na








# FUNCTION
print("\n\nFUNCTION\n\n")
def sum(a, b):
    s = a + b
    return s
print(sum(2, 3))

# Manually Parameterized
def sum(a=1, b=2):
    s = a + b
    return s
print(sum())

# Default Value Set
def sum(a, b=2): # Default Value Must Be In 2nd Para
    s = a + b
    return s
print(sum(7))

def p():
    print("Hello")
p()







print("\n\nRECURSION\n\n")

print("Prints n to 1 Backwards By Recursive Function/Recursion")
def show(n):
    if (n==0): # Base Case
        return
    print(n)
    show(n-1)
show(5)

# Factorial
print("Factorial By Recursion")
def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * fact(n-1)
    
print(fact(5))







# File I/O
print("\n\nFILE I/O\n\n")

# Open a File Before Writing and Reading
# f = open("File_Name", "Mode") # Mode Chara dile default a Read hbe

# f = open("demo.txt", "rt")

# data = f.read()

# f.seek(0)
# data1 = f.read(10)

# f.seek(0) # Pointer ke Index 0 te niye jay 
# line1 = f.readline()

# print(line1)
# print(data1)
# print(type(data))
# print(data)

# f.close()
# f = open("sample.txt", "w")
# f.write("abc")

# f.close()

# data.replace("Python", "Java")


# Another Best WAY
# with open("demo.txt", "a") as f:
#     data = f.read()
#     print(data)


# Deleting a file
# import os
# os.remove("sample.txt")


# practice problem ta dekho imran 








print("\n\nOOP\n\n")
# OOP

class student: # Creating Class
    uni_name = "DIU"
    def __init__(self, fullName, marks): # Constructor
        print("Adding New Student in Database")
        self.name = fullName
        self.marks = marks
        
    def hello(self): # Method
        print("Hello->", self.name)
        
    def get_marks(self):
        return self.marks
    
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        avg = sum / 3
        print("Your avg mark is:", avg)

s1 = student("Imranul Haque", [99, 98, 97]) # Creating Object (Instance)
print(s1.hello(), s1.name, s1.get_marks(), s1.uni_name, s1.get_avg())

s2 = student("Toha", 80) # Creating Object (Instance)
print(s2.hello(), s2.name, s2.marks, s2.uni_name)



# Static Methods
# class Student:
#     @staticmethod # Decorator
#     def college():
#         print("DIU")
        



# Practice Problem
class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc
        
    def debit(self, amount):
        self.balance -= amount
        print("Taka.", amount, "was Debied")
        print("Total Balance = ", self.get_balance())
        
    def credit(self, amount):
        self.balance += amount
        print("Taka.", amount, "was Creadited")
        print("Total Balance = ", self.get_balance())
            
    def get_balance(self):
        return
        
acc1 = Account(10000, 123)
acc1.debit(1000)
acc1.credit(5000)

# Private
class Person:
    __name = "Imran" # Private
    
    def __Hello(self): # Private Method
        print("Hello!")
        
    def welcome(self): # To Use Private Method
        self.__Hello()
    
p1 = Person()
print(p1.welcome())

# Inheritance
class Car:
    def __init__(self, type):
        self.type = type
        
    @staticmethod
    def start():
        print("Car Started..")
        
    @staticmethod # To make this func static. that mean it will not be editable ba changeable and every one can use it in the class.
    def stop():
        print("Car Stoped..")

class Toyota(Car):
    def __init__(self, name, type):
        self.name = name
        super().__init__(type) # To take value from Parent Class
        super().start()
        
car1 = Toyota("Fortuner", "Electric")
car2 = Toyota("Prius", "Manual")

print(car1.start())
print(car1.type)


# Multi Heritance
class A:
    varA = "Welcome A"
class B:
    varB = "Welcome B"
class C(A,B):
    varC = "Welcome C"
    
c1 = C()

print(c1.varC)
print(c1.varB)
print(c1.varA)


# @ClassMethod sekho
class Person:
    name = "Im"
    
    @classmethod
    def changeName(cls, name):
        cls.name = name
        
p1 = Person()
p1.changeName("Ruhul")
print(p1.name)
print(Person.name)


# @Porperty
class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"
        
stu1 = Student(98, 97, 99)
print(stu1.percentage)



# Only Polimorphishm
class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img
        
    def showAddNum(self):
        print(self.real,"i +", self.img, "j")
        
    def showSubNum(self):
        print(self.real,"i -", self.img, "j")
        
    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)
    
    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)
    
num1 = Complex(4, 6)
num1.showAddNum()

num2 = Complex(1, 3)
num2.showAddNum()

num3 = num1 + num2
num3.showAddNum()

print("\n")

num4 = Complex(4, 6)
num4.showSubNum()

num5 = Complex(1, 3)
num5.showSubNum()

num6 = num4 - num5
num3.showSubNum()