/*
=========================================================
            C++ OOP (OBJECT-ORIENTED PROGRAMMING)
=========================================================

OOP (Object-Oriented Programming) হলো Programming-এর
একটি পদ্ধতি, যেখানে Program কে Class ও Object এর
মাধ্যমে সাজানো হয়।

OOP এর মূল 4টি Pillar:
    1. Encapsulation
    2. Abstraction
    3. Inheritance
    4. Polymorphism

OOP শেখার আগে:
    Class, Object, Access Modifier, Constructor ইত্যাদি
    বুঝতে হয়।

=========================================================
                    1. CLASS & OBJECT
=========================================================

CLASS:
    Class হলো একটি Blueprint / Template।
    Class এর মধ্যে Data (Variables) এবং Function রাখা যায়।

OBJECT:
    Object হলো Class থেকে তৈরি Instance।
    একটি Class থেকে একাধিক Object তৈরি করা যায়।

*/

#include <iostream>
#include <string>
using namespace std;


// CLASS -- Blueprint / Template
class Student {

public:
    // Attributes / Data Members
    string name;
    int id;

    // Method / Member Function
    void display() {
        cout << "Name: " << name << endl;
        cout << "ID: " << id << endl;
    }
};


// ========================================================
//                  2. ACCESS MODIFIERS
// ========================================================

/*

Access Modifier নির্ধারণ করে Class এর Member কোথা থেকে
Access করা যাবে।

3 Types:

    1. public:
        Class এর বাইরে থেকেও Access করা যায়।

    2. private:
        Class এর বাইরে Directly Access করা যায় না।
        Class এর Member Function ও Friend এর মাধ্যমে
        Access করা যায়।

    3. protected:
        Class এবং Derived Class এর মধ্যে Access করা যায়।
        Directly বাইরে থেকে Access করা যায় না।

IMPORTANT:
    Class এর Default Access Modifier হলো private।

    Struct এর Default Access Modifier হলো public।

*/

class AccessExample {

public:
    int a = 10; // Public -- Outside access allowed

private:
    int b = 20; // Private -- Direct outside access forbidden

protected:
    int c = 30; // Protected -- Derived class access allowed

public:
    // Public function er maddhome private/protected access
    void display() {
        cout << a << endl;
        cout << b << endl;
        cout << c << endl;
    }
};


// ========================================================
//                    3. ENCAPSULATION
// ========================================================

/*

Encapsulation হলো Data এবং Data সম্পর্কিত Function কে
একটি Class এর মধ্যে রাখা এবং Data কে Controlled Access
এর মাধ্যমে পরিচালনা করা।

Encapsulation এর মাধ্যমে Data কে Directly Modify করা
থেকে রক্ষা করা যায়।

Example:
    Bank Account এর Balance কে Private রাখা হয়।
    Deposit এবং Withdraw এর মাধ্যমে Balance পরিবর্তন হয়।

    balance = -50000;  // Direct modification allowed na

    Encapsulation:
        Data Protection + Controlled Access

*/

class BankAccount {

private:
    double balance = 1000; // Private data

public:

    // Getter -- Balance return korbe
    double getBalance() {
        return balance;
    }

    // Deposit -- Balance increase korbe
    void deposit(double amount) {

        if (amount > 0) {
            balance += amount;
        }
        else {
            cout << "Invalid Amount!" << endl;
        }
    }

    // Withdraw -- Balance decrease korbe
    void withdraw(double amount) {

        if (amount > 0 && amount <= balance) {
            balance -= amount;
        }
        else {
            cout << "Invalid Withdraw!" << endl;
        }
    }
};


// ========================================================
//                    4. GETTER & SETTER
// ========================================================

/*

GETTER:
    Getter হলো এমন Function, যা Private Data return করে।

SETTER:
    Setter হলো এমন Function, যা Private Data modify/set করে।

Getter & Setter এর মাধ্যমে Data Validation করা যায়।

*/

class Person {

private:
    int age;

public:

    // SETTER -- Age set korbe
    void setAge(int a) {

        if (a > 0) {
            age = a;
        }
        else {
            cout << "Invalid Age!" << endl;
        }
    }

    // GETTER -- Age return korbe
    int getAge() {
        return age;
    }
};


// ========================================================
//                    5. CONSTRUCTOR
// ========================================================

/*

CONSTRUCTOR:

Constructor হলো Class এর Special Member Function,
যা Object তৈরি হওয়ার সময় Automatically Call হয়।

Characteristics:

    1. Constructor er name Class er name er moto hobe।
    2. Constructor er kono Return Type thake na।
    3. Object create hole Automatically Call hoy।
    4. Constructor Overload kora jay।

Types of Constructor:

    1. Default Constructor
    2. Parameterized Constructor
    3. Copy Constructor

*/


// -------------------- DEFAULT CONSTRUCTOR ----------------

/*

Default Constructor:
    Je Constructor kono Parameter accept kore na,
    take Default Constructor bole।

*/

class DefaultConstructorExample {

public:

    DefaultConstructorExample() {
        cout << "Default Constructor Called!" << endl;
    }
};


// ---------------- PARAMETERIZED CONSTRUCTOR -------------

/*

Parameterized Constructor:
    Je Constructor Parameter accept kore,
    take Parameterized Constructor bole।

    Object create korar somoy value pass kora jay।

*/

class ParameterizedConstructorExample {

public:
    string name;
    int id;

    ParameterizedConstructorExample(string n, int i) {
        name = n;
        id = i;
    }

    void display() {
        cout << name << " " << id << endl;
    }
};


// ---------------- CONSTRUCTOR OVERLOADING --------------

/*

Constructor Overloading:
    Ekti Class er moddhe multiple Constructor thakte pare।

    Parameter er number ba type different hote hobe।

*/

class ConstructorOverloadingExample {

public:
    string name;
    int id;

    // Default Constructor
    ConstructorOverloadingExample() {
        name = "Unknown";
        id = 0;
    }

    // 2 Parameter Constructor
    ConstructorOverloadingExample(string n, int i) {
        name = n;
        id = i;
    }

    // 1 Parameter Constructor
    ConstructorOverloadingExample(string n) {
        name = n;
        id = 0;
    }

    void display() {
        cout << name << " " << id << endl;
    }
};


// ========================================================
//                    6. THIS POINTER
// ========================================================

/*

this POINTER:

    this হলো Special Pointer, যা Current Object কে
    নির্দেশ করে।

    Class এর Data Member এবং Parameter এর name same হলে
    this ব্যবহার করে Data Member identify করা যায়।

    this->id:
        Current Object er id

    id:
        Function er Parameter

*/

class ThisExample {

private:
    int id;

public:

    ThisExample(int id) {

        // this->id = Current object's id
        // id = Constructor parameter

        this->id = id;
    }

    void display() {
        cout << "ID: " << this->id << endl;
    }
};


// ========================================================
//                    7. DESTRUCTOR
// ========================================================

/*

DESTRUCTOR:

    Destructor হলো Special Member Function,
    যা Object এর Lifetime শেষ হলে Automatically Call হয়।

    Syntax:
        ~ClassName()

Characteristics:

    1. Class name er age ~ thake।
    2. Kono Return Type thake na।
    3. Kono Parameter thake na।
    4. Object destroy hole Automatically Call hoy।
    5. Ekti Class er ekti Destructor thake।

*/

class DestructorExample {

public:

    DestructorExample() {
        cout << "Constructor Called!" << endl;
    }

    ~DestructorExample() {
        cout << "Destructor Called!" << endl;
    }
};


// ========================================================
//                    8. INHERITANCE
// ========================================================

/*

INHERITANCE:

    Inheritance হলো এমন একটি প্রক্রিয়া,
    যেখানে একটি Class অন্য Class এর Properties ও Methods
    গ্রহণ করতে পারে।

    Code Reusability এর জন্য Inheritance ব্যবহার করা হয়।

    Parent Class:
        Base Class

    Child Class:
        Derived Class

    Syntax:

        class Child : public Parent {
        };

*/

class Animal {

public:

    void eat() {
        cout << "Animal is eating!" << endl;
    }
};

class Dog : public Animal {

public:

    void bark() {
        cout << "Dog is barking!" << endl;
    }
};


// ========================================================
//                9. TYPES OF INHERITANCE
// ========================================================

/*

C++ এ 5 Types of Inheritance:

    1. Single Inheritance
    2. Multilevel Inheritance
    3. Multiple Inheritance
    4. Hierarchical Inheritance
    5. Hybrid Inheritance


-------------------- SINGLE INHERITANCE ------------------

    1 Parent --> 1 Child

    A --> B

*/

class SingleA {

public:

    void showA() {
        cout << "Single A" << endl;
    }
};

class SingleB : public SingleA {

public:

    void showB() {
        cout << "Single B" << endl;
    }
};


/*

------------------ MULTILEVEL INHERITANCE ---------------

    Parent --> Child --> Grandchild

    A --> B --> C

*/

class MultiLevelA {

public:

    void showA() {
        cout << "Multilevel A" << endl;
    }
};

class MultiLevelB : public MultiLevelA {

public:

    void showB() {
        cout << "Multilevel B" << endl;
    }
};

class MultiLevelC : public MultiLevelB {

public:

    void showC() {
        cout << "Multilevel C" << endl;
    }
};


/*

------------------ MULTIPLE INHERITANCE -----------------

    Multiple Parent --> 1 Child

    A + B --> C

*/

class MultipleA {

public:

    void showA() {
        cout << "Multiple A" << endl;
    }
};

class MultipleB {

public:

    void showB() {
        cout << "Multiple B" << endl;
    }
};

class MultipleC : public MultipleA, public MultipleB {

public:

    void showC() {
        cout << "Multiple C" << endl;
    }
};


/*

---------------- HIERARCHICAL INHERITANCE ---------------

    1 Parent --> Multiple Child

        A
       / \
      B   C

*/

class HierarchicalA {

public:

    void showA() {
        cout << "Hierarchical A" << endl;
    }
};

class HierarchicalB : public HierarchicalA {

public:

    void showB() {
        cout << "Hierarchical B" << endl;
    }
};

class HierarchicalC : public HierarchicalA {

public:

    void showC() {
        cout << "Hierarchical C" << endl;
    }
};


/*

-------------------- HYBRID INHERITANCE -----------------

    Hybrid হলো Multiple Inheritance type এর Combination।

    Example:

          A
         / \
        B   C
         \ /
          D

    D, B এবং C থেকে Inherit করে।

    B এবং C উভয়ই A থেকে Inherit করেছে।

    ফলে D এর মধ্যে A এর 2টি Copy তৈরি হতে পারে।

    obj.showA() call korle Ambiguous হতে পারে।

    এই Ambiguity দূর করতে Virtual Inheritance ব্যবহার করা যায়।

*/

class HybridA {

public:

    void showA() {
        cout << "Hybrid A" << endl;
    }
};

class HybridB : public HybridA {

public:

    void showB() {
        cout << "Hybrid B" << endl;
    }
};

class HybridC : public HybridA {

public:

    void showC() {
        cout << "Hybrid C" << endl;
    }
};

class HybridD : public HybridB, public HybridC {

public:

    void showD() {
        cout << "Hybrid D" << endl;
    }
};


// ========================================================
//              10. INHERITANCE ACCESS MODE
// ========================================================

/*

Inheritance এর 3 Types of Access Mode:

    1. Public Inheritance
    2. Protected Inheritance
    3. Private Inheritance


    Parent Member     Public     Protected    Private
    -------------------------------------------------
    Public            Public     Protected    Private
    Protected         Protected  Protected    Private
    Private           No direct  No direct    No direct

    Parent Class এর Private Member Child Class থেকে
    Directly Access করা যায় না।

*/

class AccessParent {

public:
    int x = 10;

protected:
    int y = 20;

private:
    int z = 30;
};

class AccessChild : public AccessParent {

public:

    void display() {

        cout << x << endl; // Public inherited
        cout << y << endl; // Protected inherited

        // cout << z; // ERROR -- Private Parent Member
    }
};


// ========================================================
//                    11. POLYMORPHISM
// ========================================================

/*

POLYMORPHISM:

    Polymorphism means One Name, Multiple Forms।

    একই Function / Interface বিভিন্নভাবে কাজ করতে পারে।

    Types:

        1. Compile-time Polymorphism
        2. Run-time Polymorphism


    Compile-time:
        Function Overloading
        Operator Overloading

    Run-time:
        Virtual Function এর মাধ্যমে Function Overriding

*/


// ========================================================
//                12. FUNCTION OVERLOADING
// ========================================================

/*

Function Overloading:

    একই Class এ একই Function Name ব্যবহার করে
    একাধিক Function তৈরি করা যায়।

    কিন্তু Parameter এর Number অথবা Type different হতে হবে।

    শুধু Return Type পরিবর্তন করে Overloading করা যায় না।

*/

class Calculator {

public:

    // 2 Integer Parameter
    int add(int a, int b) {
        return a + b;
    }

    // 3 Integer Parameter
    int add(int a, int b, int c) {
        return a + b + c;
    }

    // 2 Double Parameter
    double add(double a, double b) {
        return a + b;
    }
};


// ========================================================
//                13. OPERATOR OVERLOADING
// ========================================================

/*

Operator Overloading:

    User-defined Class এর Object এর জন্য Operator এর
    আচরণ define করা যায়।

    Example:

        n1 + n2

    2 Integer এর ক্ষেত্রে + যোগ করে।

    কিন্তু Object এর ক্ষেত্রে + কী করবে,
    তা Operator Overloading দিয়ে define করা যায়।

*/

class Number {

public:
    int value;

    Number(int v) {
        value = v;
    }

    // + Operator Overloading
    Number operator+(Number obj) {

        Number temp(0);

        temp.value = value + obj.value;

        return temp;
    }
};


// ========================================================
//                14. FUNCTION OVERRIDING
// ========================================================

/*

Function Overriding:

    Parent Class এর Function Child Class এ আবার
    Define করা হয়।

    একই Function Name ও Compatible Parameter Signature
    ব্যবহার করা হয়।

    Run-time Polymorphism এর জন্য Virtual Function
    ব্যবহার করা হয়।

*/

class OverrideParent {

public:

    void sound() {
        cout << "Parent Sound!" << endl;
    }
};

class OverrideChild : public OverrideParent {

public:

    // Parent er sound() function override
    void sound() {
        cout << "Child Sound!" << endl;
    }
};


// ========================================================
//                    15. VIRTUAL FUNCTION
// ========================================================

/*

VIRTUAL FUNCTION:

    Virtual Function হলো Parent Class এর Function,
    যা Child Class এ Override করা যায়।

    Base Pointer / Reference এর মাধ্যমে Call করলে
    Run-time এ Actual Object অনুযায়ী Function Call হয়।

    virtual keyword Run-time Polymorphism enable করে।

    override keyword Compiler কে জানায় যে
    Child Class এ Base Virtual Function Override হচ্ছে।

*/

class VirtualAnimal {

public:

    virtual void sound() {
        cout << "Animal Sound!" << endl;
    }

    // Polymorphic Base Class er Destructor
    // virtual rakha important
    virtual ~VirtualAnimal() = default;
};

class VirtualDog : public VirtualAnimal {

public:

    void sound() override {
        cout << "Dog Barks!" << endl;
    }
};

class VirtualCat : public VirtualAnimal {

public:

    void sound() override {
        cout << "Cat Meows!" << endl;
    }
};


// ========================================================
//        16. ABSTRACT CLASS & PURE VIRTUAL FUNCTION
// ========================================================

/*

PURE VIRTUAL FUNCTION:

    Base Class এর Virtual Function কে = 0 দিয়ে Declare
    করলে Pure Virtual Function হয়।

    Syntax:

        virtual void functionName() = 0;


ABSTRACT CLASS:

    যে Class এর অন্তত একটি Pure Virtual Function আছে,
    তাকে Abstract Class বলে।

    Abstract Class এর Direct Object তৈরি করা যায় না।

    Derived Class এ Pure Virtual Function Implement
    না করলে Derived Class ও Abstract থাকবে।

*/

class Shape {

public:

    virtual void draw() = 0; // Pure Virtual Function

    virtual ~Shape() = default;
};

class Circle : public Shape {

public:

    void draw() override {
        cout << "Drawing Circle!" << endl;
    }
};

class Rectangle : public Shape {

public:

    void draw() override {
        cout << "Drawing Rectangle!" << endl;
    }
};


// ========================================================
//                    17. STATIC MEMBER
// ========================================================

/*

STATIC MEMBER VARIABLE:

    Static Variable হলো Class এর Shared Variable।

    সাধারণ Member Variable প্রতিটি Object এর জন্য
    আলাদা থাকে।

    Static Variable সকল Object এর মধ্যে Shared থাকে।

    Static Variable Class এর বাইরে Define করতে হয়
    (traditional definition approach)।

*/

class StaticExample {

public:

    static int count;

    StaticExample() {
        count++;
    }
};

// Class er baire Static Variable Define
int StaticExample::count = 0;


// ========================================================
//                18. STATIC MEMBER FUNCTION
// ========================================================

/*

STATIC MEMBER FUNCTION:

    Static Function কোনো নির্দিষ্ট Object এর সঙ্গে
    যুক্ত নয়, Class এর সঙ্গে যুক্ত।

    Object ছাড়াই Class Name দিয়ে Call করা যায়।

    Syntax:

        ClassName::functionName();

    Static Function সরাসরি Non-static Member Access
    করতে পারে না, কারণ নির্দিষ্ট Object থাকে না।

*/

class StaticFunctionExample {

public:

    static int count;

    StaticFunctionExample() {
        count++;
    }

    static void showCount() {
        cout << "Total Object: " << count << endl;
    }
};

int StaticFunctionExample::count = 0;


// ========================================================
//                    19. FRIEND FUNCTION
// ========================================================

/*

FRIEND FUNCTION:

    Friend Function Class এর Member Function নয়।

    কিন্তু Friend Keyword এর মাধ্যমে Class এর Private ও
    Protected Member Access করার Permission পায়।

*/

class FriendExample {

private:
    int id = 101;

    // Friend Function Declaration
    friend void showFriend(FriendExample obj);
};

// Friend Function -- Class er Member Function na
void showFriend(FriendExample obj) {

    // Private Member Access
    cout << "Friend ID: " << obj.id << endl;
}


// ========================================================
//                    20. COPY CONSTRUCTOR
// ========================================================

/*

COPY CONSTRUCTOR:

    Copy Constructor হলো এমন Constructor,
    যা একই Class এর অন্য Object থেকে নতুন Object তৈরি করে।

    Syntax:

        ClassName(const ClassName &obj);

    const ব্যবহার করলে Original Object পরিবর্তন করা যায় না।

    Reference ব্যবহার করলে অপ্রয়োজনীয় Object Copy তৈরি হয় না।

*/

class CopyExample {

public:
    int id;

    CopyExample(int i) {
        id = i;
    }

    // Copy Constructor
    CopyExample(const CopyExample &obj) {
        id = obj.id;
    }
};


// ========================================================
//                    21. NAMESPACE
// ========================================================

/*

NAMESPACE:

    Namespace Name Conflict এড়ানোর জন্য ব্যবহার করা হয়।

    একই Namespace এর মধ্যে একই নামের Identifier থাকতে পারে।

    Scope Resolution Operator (::) দিয়ে Namespace এর
    Member Access করা যায়।

*/

namespace First {

    void display() {
        cout << "First Namespace!" << endl;
    }
}

namespace Second {

    void display() {
        cout << "Second Namespace!" << endl;
    }
}


// ========================================================
//                    22. STRUCT VS CLASS
// ========================================================

/*

STRUCT VS CLASS:

    C++ এ Struct এবং Class অনেকটাই একইভাবে কাজ করে।

    মূল পার্থক্য হলো Default Access Modifier।

    Struct:
        Default Public

    Class:
        Default Private

    দুটোতেই:
        Constructor
        Member Function
        Inheritance
        Encapsulation
        Access Modifier
        ব্যবহার করা যায়।

*/

struct StructureExample {

    int x = 10; // Default Public
};

class ClassExample {

    int x = 20; // Default Private
};


// ========================================================
//                    MAIN FUNCTION
// ========================================================

int main() {

    // ----------------------------------------------------
    // 1. CLASS & OBJECT
    // ----------------------------------------------------

    Student s1;

    s1.name = "Imran";
    s1.id = 101;

    s1.display();


    // ----------------------------------------------------
    // 2. ACCESS MODIFIER
    // ----------------------------------------------------

    AccessExample accessObj;

    cout << accessObj.a << endl; // Public

    // accessObj.b; // ERROR -- Private
    // accessObj.c; // ERROR -- Protected

    accessObj.display();


    // ----------------------------------------------------
    // 3. ENCAPSULATION
    // ----------------------------------------------------

    BankAccount account;

    cout << "Initial Balance: "
         << account.getBalance() << endl;

    account.deposit(500);

    cout << "After Deposit: "
         << account.getBalance() << endl;

    account.withdraw(300);

    cout << "After Withdraw: "
         << account.getBalance() << endl;


    // ----------------------------------------------------
    // 4. GETTER & SETTER
    // ----------------------------------------------------

    Person person;

    person.setAge(21);

    cout << "Age: "
         << person.getAge() << endl;


    // ----------------------------------------------------
    // 5. CONSTRUCTOR
    // ----------------------------------------------------

    // Default Constructor
    DefaultConstructorExample dc;


    // Parameterized Constructor
    ParameterizedConstructorExample pc("Imran", 101);

    pc.display();


    // Constructor Overloading
    ConstructorOverloadingExample co1;
    ConstructorOverloadingExample co2("Imran", 101);
    ConstructorOverloadingExample co3("Rahim");

    co1.display();
    co2.display();
    co3.display();


    // ----------------------------------------------------
    // 6. THIS POINTER
    // ----------------------------------------------------

    ThisExample thisObj(101);

    thisObj.display();


    // ----------------------------------------------------
    // 7. DESTRUCTOR
    // ----------------------------------------------------

    // Destructor automatically call hobe
    // Object er Lifetime shesh hole

    DestructorExample desObj;


    // ----------------------------------------------------
    // 8. INHERITANCE
    // ----------------------------------------------------

    Dog dog;

    dog.eat();  // Parent Function
    dog.bark(); // Child Function


    // ----------------------------------------------------
    // 9. TYPES OF INHERITANCE
    // ----------------------------------------------------

    // SINGLE INHERITANCE

    SingleB singleObj;

    singleObj.showA();
    singleObj.showB();


    // MULTILEVEL INHERITANCE

    MultiLevelC multiLevelObj;

    multiLevelObj.showA();
    multiLevelObj.showB();
    multiLevelObj.showC();


    // MULTIPLE INHERITANCE

    MultipleC multipleObj;

    multipleObj.showA();
    multipleObj.showB();
    multipleObj.showC();


    // HIERARCHICAL INHERITANCE

    HierarchicalB hObj1;
    HierarchicalC hObj2;

    hObj1.showA();
    hObj1.showB();

    hObj2.showA();
    hObj2.showC();


    // HYBRID INHERITANCE

    HybridD hybridObj;

    hybridObj.showB();
    hybridObj.showC();
    hybridObj.showD();

    // hybridObj.showA(); // Ambiguous


    // ----------------------------------------------------
    // 10. INHERITANCE ACCESS MODE
    // ----------------------------------------------------

    AccessChild accessChildObj;

    cout << accessChildObj.x << endl; // Public

    // cout << accessChildObj.y; // Protected

    accessChildObj.display();


    // ----------------------------------------------------
    // 12. FUNCTION OVERLOADING
    // ----------------------------------------------------

    Calculator calculator;

    cout << calculator.add(10, 20) << endl;
    cout << calculator.add(10, 20, 30) << endl;
    cout << calculator.add(10.5, 20.5) << endl;


    // ----------------------------------------------------
    // 13. OPERATOR OVERLOADING
    // ----------------------------------------------------

    Number n1(10);
    Number n2(20);

    Number n3 = n1 + n2;

    cout << "Sum: " << n3.value << endl;


    // ----------------------------------------------------
    // 14. FUNCTION OVERRIDING
    // ----------------------------------------------------

    OverrideParent parentObj;
    OverrideChild childObj;

    parentObj.sound();
    childObj.sound();


    // ----------------------------------------------------
    // 15. VIRTUAL FUNCTION
    // ----------------------------------------------------

    VirtualAnimal* vPtr;

    VirtualDog vDog;
    VirtualCat vCat;

    // Pointer Dog Object ke point korche
    vPtr = &vDog;
    vPtr->sound(); // Dog Barks!

    // Pointer Cat Object ke point korche
    vPtr = &vCat;
    vPtr->sound(); // Cat Meows!


    // ----------------------------------------------------
    // 16. ABSTRACT CLASS
    // ----------------------------------------------------

    // Shape shape; // ERROR -- Abstract Class

    Shape* shapePtr;

    Circle circle;
    Rectangle rectangle;

    shapePtr = &circle;
    shapePtr->draw();

    shapePtr = &rectangle;
    shapePtr->draw();


    // ----------------------------------------------------
    // 17. STATIC MEMBER
    // ----------------------------------------------------

    StaticExample st1;
    StaticExample st2;
    StaticExample st3;

    cout << "Static Count: "
         << StaticExample::count << endl;


    // ----------------------------------------------------
    // 18. STATIC MEMBER FUNCTION
    // ----------------------------------------------------

    StaticFunctionExample sf1;
    StaticFunctionExample sf2;
    StaticFunctionExample sf3;

    // Object charai Static Function Call
    StaticFunctionExample::showCount();


    // ----------------------------------------------------
    // 19. FRIEND FUNCTION
    // ----------------------------------------------------

    FriendExample friendObj;

    showFriend(friendObj);


    // ----------------------------------------------------
    // 20. COPY CONSTRUCTOR
    // ----------------------------------------------------

    CopyExample copy1(101);

    // Copy Constructor Call
    CopyExample copy2(copy1);

    cout << copy1.id << endl;
    cout << copy2.id << endl;


    // ----------------------------------------------------
    // 21. NAMESPACE
    // ----------------------------------------------------

    First::display();
    Second::display();


    // ----------------------------------------------------
    // 22. STRUCT VS CLASS
    // ----------------------------------------------------

    StructureExample structObj;

    cout << structObj.x << endl; // Public access


    ClassExample classObj;

    // classObj.x; // ERROR -- Private


    return 0;
}


/*

=========================================================
                    QUICK REVISION
=========================================================

CLASS:
    Blueprint / Template

OBJECT:
    Class er Instance

ACCESS MODIFIER:
    public, private, protected

ENCAPSULATION:
    Data + Function together
    Controlled Access

GETTER:
    Private Data Return kore

SETTER:
    Private Data Modify kore

CONSTRUCTOR:
    Object Create hole Automatically Call hoy

DEFAULT CONSTRUCTOR:
    Kono Parameter nei

PARAMETERIZED CONSTRUCTOR:
    Parameter accept kore

CONSTRUCTOR OVERLOADING:
    Multiple Constructor

THIS POINTER:
    Current Object ke point kore

DESTRUCTOR:
    Object Lifetime shesh hole Call hoy

INHERITANCE:
    Parent Class er Member Child Class e reuse kora

SINGLE:
    1 Parent --> 1 Child

MULTILEVEL:
    Parent --> Child --> Grandchild

MULTIPLE:
    Multiple Parent --> 1 Child

HIERARCHICAL:
    1 Parent --> Multiple Child

HYBRID:
    Multiple Inheritance Type er Combination

FUNCTION OVERLOADING:
    Same Function Name, Different Parameters

OPERATOR OVERLOADING:
    Operator er behavior User-defined Object er jonno
    define kora

FUNCTION OVERRIDING:
    Child Class Parent Function er Implementation
    abar define kore

VIRTUAL FUNCTION:
    Run-time Polymorphism

ABSTRACT CLASS:
    At least 1 Pure Virtual Function thake

PURE VIRTUAL FUNCTION:
    virtual void function() = 0;

STATIC MEMBER:
    Sob Object er moddhe Shared

STATIC FUNCTION:
    Class Name diye Call kora jay

FRIEND FUNCTION:
    Class er Member na
    Private/Protected Access korte pare

COPY CONSTRUCTOR:
    Existing Object theke New Object create kore

NAMESPACE:
    Name Conflict avoid kore

STRUCT:
    Default Public

CLASS:
    Default Private

=========================================================
*/