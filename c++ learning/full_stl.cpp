/*
===========================================================
             C++ STL (STANDARD TEMPLATE LIBRARY)
===========================================================

STL = Standard Template Library

STL হলো C++ এর একটি Library, যেখানে বিভিন্ন Ready-made
Data Structure এবং Algorithm দেওয়া থাকে।

STL ব্যবহার করে আমাদের নিজের হাতে অনেক Data Structure
তৈরি করতে হয় না।

STL এর প্রধান Components:

    1. Containers
    2. Iterators
    3. Algorithms
    4. Function Objects (Functors)

----------------------- CONTAINERS -------------------------

Container হলো এমন একটি Structure, যেখানে Data Store
ও Manage করা যায়।

STL Containers:

    1. Vector
    2. Array
    3. List
    4. Deque
    5. Stack
    6. Queue
    7. Priority Queue
    8. Set
    9. Multiset
    10. Unordered Set
    11. Map
    12. Multimap
    13. Unordered Map

----------------------- ALGORITHMS ------------------------

Algorithm হলো Data এর উপর বিভিন্ন Operation করার
Ready-made Function।

    sort()
    reverse()
    find()
    count()
    max()
    min()
    binary_search()
    accumulate()
    etc.

----------------------- ITERATORS -------------------------

Iterator হলো এমন একটি Object, যা Container এর Element
এর দিকে Point করতে পারে।

Iterator ব্যবহার করে Container এর Element Access,
Traversal ইত্যাদি করা যায়।

===========================================================
                    HEADER FILES
===========================================================

*/

#include <iostream>
#include <vector>
#include <array>
#include <list>
#include <deque>
#include <stack>
#include <queue>
#include <set>
#include <map>
#include <unordered_set>
#include <unordered_map>
#include <algorithm>
#include <numeric>
#include <string>
#include <utility>
#include <iterator>

using namespace std;


// ========================================================
//                    1. VECTOR
// ========================================================

/*

VECTOR:

    Vector হলো Dynamic Array।

    সাধারণ Array এর Size সাধারণত Fixed থাকে।

    কিন্তু Vector এর Size প্রয়োজন অনুযায়ী Increase
    অথবা Decrease করা যায়।

    Vector এর Element Index দিয়ে Access করা যায়।

    Index:
        0, 1, 2, 3, ...

    Header:
        #include <vector>

--------------------- DECLARATION -------------------------

    vector<int> v;

    Empty Vector তৈরি হয়।

--------------------- INITIALIZATION ---------------------

    vector<int> v = {1, 2, 3};

    vector<int> v(5);

    5টি Element তৈরি হবে, প্রতিটি Default Value 0।

    vector<int> v(5, 10);

    5টি Element, প্রতিটি Value 10।

--------------------- SIZE & CAPACITY --------------------

    size()      --> Element এর সংখ্যা
    capacity()  --> Allocated Storage এর Capacity
    empty()     --> Vector Empty কি না
    max_size()  --> সর্বোচ্চ সম্ভাব্য Size

--------------------- ACCESS ------------------------------

    v[0]       --> Index 0 Access
    v.at(0)    --> Index 0 Access (Bounds checking)
    v.front()  --> First Element
    v.back()   --> Last Element

--------------------- INSERTION --------------------------

    push_back() --> Last এ Element Add
    emplace_back() --> Last এ Element তৈরি/Add
    insert()    --> নির্দিষ্ট Position এ Add
    emplace()   --> নির্দিষ্ট Position এ Construct/Add

--------------------- DELETION --------------------------

    pop_back()  --> Last Element Remove
    erase()     --> নির্দিষ্ট Element Remove
    clear()     --> সব Element Remove

*/

void vectorNotes() {

    vector<int> v = {10, 20, 30};

    // ---------------- ACCESS ----------------

    cout << v[0] << endl;       // 10
    cout << v.at(1) << endl;    // 20

    cout << v.front() << endl;  // 10
    cout << v.back() << endl;   // 30

    // ---------------- SIZE -----------------

    cout << v.size() << endl;   // 3

    cout << v.empty() << endl;  // 0 (False)

    // ---------------- PUSH -----------------

    v.push_back(40); // Last এ 40 Add

    v.emplace_back(50); // Last এ 50 Add

    // ---------------- POP ------------------

    v.pop_back(); // Last Element Remove

    // ---------------- INSERT --------------

    // begin() = First Position
    // begin()+1 = Second Position

    v.insert(v.begin() + 1, 100);

    // এখন Vector:
    // 10, 100, 20, 30, 40

    // ---------------- ERASE ---------------

    v.erase(v.begin() + 1);

    // এখন Vector:
    // 10, 20, 30, 40

    // ---------------- ITERATION -----------

    for (int x : v) {
        cout << x << " ";
    }

    cout << endl;

    // ---------------- CLEAR ---------------

    // v.clear();
    // সব Element Remove করবে।
}


// ========================================================
//                2. VECTOR ITERATION
// ========================================================

/*

Vector এর Element বিভিন্নভাবে Loop করা যায়।

1. Normal For Loop
2. Range-based For Loop
3. Iterator
4. Reverse Iterator

*/

void vectorIterationNotes() {

    vector<int> v = {10, 20, 30, 40};

    // ---------------- NORMAL LOOP -----------

    for (int i = 0; i < v.size(); i++) {
        cout << v[i] << " ";
    }

    cout << endl;

    // ---------------- RANGE LOOP ----------

    for (int x : v) {
        cout << x << " ";
    }

    cout << endl;

    // ---------------- AUTO ----------------

    // auto নিজে Type Detect করে

    for (auto x : v) {
        cout << x << " ";
    }

    cout << endl;

    // ---------------- ITERATOR ------------

    // begin() = First Element
    // end() = Last Element এর পরের Position

    for (vector<int>::iterator it = v.begin();
         it != v.end(); it++) {

        cout << *it << " ";
    }

    cout << endl;

    // ---------------- AUTO ITERATOR -------

    for (auto it = v.begin(); it != v.end(); it++) {

        // *it = Iterator এর Point করা Value

        cout << *it << " ";
    }

    cout << endl;

    // ---------------- REVERSE ITERATOR ----

    // rbegin() = Last Element
    // rend() = First Element এর আগের Position

    for (auto it = v.rbegin(); it != v.rend(); it++) {

        cout << *it << " ";
    }

    cout << endl;
}


// ========================================================
//                3. VECTOR OF VECTOR
// ========================================================

/*

VECTOR OF VECTOR:

    Vector এর ভিতরে Vector রাখা যায়।

    এটি 2D Dynamic Array এর মতো কাজ করে।

    Syntax:

        vector<vector<int>> v;

*/

void vector2DNotes() {

    // 3 Rows এবং 4 Columns
    vector<vector<int>> v(3, vector<int>(4, 0));

    // সব Value Initially 0

    v[0][0] = 10;
    v[1][2] = 20;
    v[2][3] = 30;

    // Row এবং Column Access

    cout << v[1][2] << endl; // 20

    // Traversal

    for (int i = 0; i < v.size(); i++) {

        for (int j = 0; j < v[i].size(); j++) {

            cout << v[i][j] << " ";
        }

        cout << endl;
    }

    // ---------------- JAGGED VECTOR ------------

    // প্রতিটি Row এর Size Different হতে পারে

    vector<vector<int>> jagged;

    jagged.push_back({1, 2});
    jagged.push_back({3, 4, 5});
    jagged.push_back({6});

    // Row 0 = 2 Elements
    // Row 1 = 3 Elements
    // Row 2 = 1 Element
}


// ========================================================
//                    4. ARRAY
// ========================================================

/*

ARRAY:

    STL এর array হলো Fixed Size Container।

    এটি std::array এর মাধ্যমে ব্যবহার করা হয়।

    Header:
        #include <array>

    Syntax:

        array<int, 5> arr;

    এখানে 5 হলো Fixed Size।

    Vector এর Size Dynamic।
    Array এর Size Fixed।

*/

void arrayNotes() {

    array<int, 5> arr = {10, 20, 30, 40, 50};

    // Access

    cout << arr[0] << endl;

    cout << arr.at(1) << endl;

    cout << arr.front() << endl;

    cout << arr.back() << endl;

    // Size

    cout << arr.size() << endl;

    // Traversal

    for (int x : arr) {
        cout << x << " ";
    }

    cout << endl;

    // Fill

    arr.fill(100);

    // এখন সব Element 100
}


// ========================================================
//                    5. LIST
// ========================================================

/*

LIST:

    std::list হলো Doubly Linked List।

    এর Element গুলো Contiguous Memory তে থাকে না।

    Index দিয়ে Access করা যায় না।

    list[0] --> ERROR

    Front এবং Back এ Element Add/Remove করা যায়।

    Iterator এর মাধ্যমে Traversal করা যায়।

    Header:
        #include <list>

--------------------- INSERTION ---------------------------

    push_back()
    push_front()
    emplace_back()
    emplace_front()
    insert()

--------------------- DELETION ----------------------------

    pop_back()
    pop_front()
    erase()
    clear()

--------------------- OTHER METHODS -----------------------

    size()
    empty()
    front()
    back()
    reverse()
    sort()
    unique()
    remove()
    remove_if()

*/

void listNotes() {

    list<int> l = {10, 20, 30};

    // ---------------- PUSH ----------------

    l.push_front(5);

    l.push_back(40);

    // এখন:
    // 5, 10, 20, 30, 40

    // ---------------- POP -----------------

    l.pop_front();

    l.pop_back();

    // এখন:
    // 10, 20, 30

    // ---------------- ACCESS --------------

    cout << l.front() << endl; // 10

    cout << l.back() << endl;  // 30

    // l[0]; // ERROR

    // ---------------- INSERT -------------

    auto it = l.begin();

    // First Element এর Position এ Insert
    l.insert(it, 100);

    // ---------------- ERASE -------------

    it = l.begin();

    l.erase(it);

    // ---------------- REMOVE ------------

    // Value 20 থাকলে Remove
    l.remove(20);

    // ---------------- SORT -------------

    l.push_back(5);
    l.push_back(2);

    l.sort(); // Ascending Sort

    // ---------------- REVERSE ----------

    l.reverse();

    // ---------------- UNIQUE -----------

    // Consecutive Duplicate Remove

    list<int> l2 = {1, 1, 2, 2, 3, 3};

    l2.unique();

    // Result:
    // 1, 2, 3

    // unique() শুধু Consecutive Duplicate Remove করে।
}


// ========================================================
//                    6. DEQUE
// ========================================================

/*

DEQUE:

    Deque = Double Ended Queue।

    Front এবং Back উভয় দিক থেকে Insert/Delete করা যায়।

    Vector এর মতো Index Access করা যায়।

    Header:
        #include <deque>

--------------------- METHODS -----------------------------

    push_back()
    push_front()
    pop_back()
    pop_front()
    front()
    back()
    size()
    empty()
    clear()
    insert()
    erase()

*/

void dequeNotes() {

    deque<int> d = {10, 20, 30};

    // ---------------- ACCESS ------------

    cout << d[0] << endl;

    cout << d.at(1) << endl;

    cout << d.front() << endl;

    cout << d.back() << endl;

    // ---------------- PUSH -------------

    d.push_front(5);

    d.push_back(40);

    // ---------------- POP -------------

    d.pop_front();

    d.pop_back();

    // ---------------- INSERT ----------

    d.insert(d.begin() + 1, 100);

    // ---------------- ERASE ----------

    d.erase(d.begin() + 1);

    // ---------------- LOOP ------------

    for (int x : d) {
        cout << x << " ";
    }
}


// ========================================================
//                    7. PAIR
// ========================================================

/*

PAIR:

    Pair এর মধ্যে 2টি Value Store করা যায়।

    2 Value এর Type Different হতে পারে।

    Header:
        #include <utility>

    pair<int, int> p = {1, 2};

    p.first  --> First Value
    p.second --> Second Value

*/

void pairNotes() {

    pair<int, int> p = {10, 20};

    cout << p.first << endl;

    cout << p.second << endl;


    // Different Type

    pair<string, int> p2 = {"Imran", 101};

    cout << p2.first << endl;

    cout << p2.second << endl;


    // Nested Pair

    pair<int, pair<int, int>> p3 = {10, {20, 30}};

    cout << p3.first << endl;

    cout << p3.second.first << endl;

    cout << p3.second.second << endl;


    // Pair এর Vector

    vector<pair<int, int>> vec = {

        {1, 2},
        {3, 4},
        {5, 6}
    };

    // Traversal

    for (auto p : vec) {

        cout << p.first << " "
             << p.second << endl;
    }

    // Pair এ দুইটি Value Store করা যায়।
    // Vector<Pair> এ একাধিক Pair Store করা যায়।
}


// ========================================================
//                    8. STACK
// ========================================================

/*

STACK:

    Stack হলো LIFO Data Structure।

    LIFO = Last In First Out।

    যে Element সর্বশেষ Insert করা হয়,
    সেটি সর্বপ্রথম Remove হয়।

    Stack এর Top থেকে Access করা হয়।

    Header:
        #include <stack>

--------------------- METHODS -----------------------------

    push()     --> Element Add
    emplace()  --> Element তৈরি/Add
    pop()      --> Top Element Remove
    top()      --> Top Element Access
    size()     --> Element Count
    empty()    --> Empty কি না

    Stack এ Index Access করা যায় না।

    stack[0] --> ERROR

*/

void stackNotes() {

    stack<int> s;

    // ---------------- PUSH ----------------

    s.push(10);

    s.push(20);

    s.push(30);

    // Stack:
    // TOP --> 30
    //        20
    //        10

    // ---------------- TOP -----------------

    cout << s.top() << endl; // 30

    // ---------------- POP -----------------

    s.pop();

    // এখন TOP = 20

    cout << s.top() << endl; // 20

    // ---------------- SIZE ---------------

    cout << s.size() << endl;

    // ---------------- EMPTY --------------

    cout << s.empty() << endl;

    // ---------------- LOOP ---------------

    // Stack এ Iterator নেই।
    // Pop করে Traversal করা যায়।

    while (!s.empty()) {

        cout << s.top() << endl;

        s.pop();
    }

    // NOTE:
    // Loop এর মাধ্যমে Stack Empty হয়ে যাবে।
}


// ========================================================
//                    9. QUEUE
// ========================================================

/*

QUEUE:

    Queue হলো FIFO Data Structure।

    FIFO = First In First Out।

    যে Element প্রথম Insert করা হয়,
    সেটি প্রথম Remove হয়।

    Header:
        #include <queue>

--------------------- METHODS -----------------------------

    push()
    emplace()
    pop()
    front()
    back()
    size()
    empty()

    Queue এ Index Access করা যায় না।

*/

void queueNotes() {

    queue<int> q;

    // ---------------- PUSH ----------------

    q.push(10);

    q.push(20);

    q.push(30);

    // ---------------- FRONT --------------

    cout << q.front() << endl; // 10

    // ---------------- BACK --------------

    cout << q.back() << endl; // 30

    // ---------------- POP ---------------

    q.pop();

    // এখন Front = 20

    cout << q.front() << endl;

    // ---------------- SIZE --------------

    cout << q.size() << endl;

    // ---------------- EMPTY -------------

    cout << q.empty() << endl;

    // ---------------- LOOP -------------

    while (!q.empty()) {

        cout << q.front() << endl;

        q.pop();
    }
}


// ========================================================
//                10. PRIORITY QUEUE
// ========================================================

/*

PRIORITY QUEUE:

    Priority Queue হলো এমন Queue,
    যেখানে Highest Priority Element আগে Access হয়।

    Default Priority Queue:

        Max Heap

    অর্থাৎ বড় Value Top এ থাকে।

    Header:
        #include <queue>

--------------------- METHODS -----------------------------

    push()
    emplace()
    pop()
    top()
    size()
    empty()

*/

void priorityQueueNotes() {

    // ---------------- MAX HEAP ----------------

    priority_queue<int> pq;

    pq.push(10);

    pq.push(50);

    pq.push(20);

    pq.push(40);

    // Top = 50

    cout << pq.top() << endl;

    pq.pop();

    // এখন Top = 40

    cout << pq.top() << endl;


    // ---------------- MIN HEAP ----------------

    // ছোট Value Top এ থাকবে

    priority_queue<int, vector<int>, greater<int>> minPQ;

    minPQ.push(50);

    minPQ.push(10);

    minPQ.push(30);

    minPQ.push(20);

    // Top = 10

    cout << minPQ.top() << endl;

    minPQ.pop();

    // এখন Top = 20

    cout << minPQ.top() << endl;


    // ---------------- LOOP --------------------

    while (!minPQ.empty()) {

        cout << minPQ.top() << " ";

        minPQ.pop();
    }
}


// ========================================================
//                    11. SET
// ========================================================

/*

SET:

    Set Unique Value Store করে।

    Duplicate Value Store হয় না।

    Element Automatically Sorted থাকে।

    Default Sorting:
        Ascending

    Header:
        #include <set>

--------------------- METHODS -----------------------------

    insert()
    emplace()
    erase()
    find()
    count()
    size()
    empty()
    clear()
    lower_bound()
    upper_bound()

*/

void setNotes() {

    set<int> s;

    // ---------------- INSERT -------------

    s.insert(10);

    s.insert(20);

    s.insert(10); // Duplicate -- Insert হবে না

    s.insert(5);

    // Result:
    // 5, 10, 20

    // ---------------- SIZE --------------

    cout << s.size() << endl;

    // ---------------- FIND --------------

    // find() Element খুঁজে

    if (s.find(10) != s.end()) {

        cout << "Found!" << endl;
    }

    // ---------------- COUNT -------------

    // Set এ Value থাকলে 1
    // না থাকলে 0

    cout << s.count(20) << endl;

    // ---------------- ERASE -------------

    s.erase(10);

    // 10 Remove

    // ---------------- LOOP -------------

    for (int x : s) {

        cout << x << " ";
    }

    // ---------------- LOWER BOUND ------

    // Lower Bound:
    // >= Given Value

    auto lb = s.lower_bound(10);

    if (lb != s.end()) {
        cout << *lb << endl;
    }

    // ---------------- UPPER BOUND ------

    // Upper Bound:
    // > Given Value

    auto ub = s.upper_bound(10);

    if (ub != s.end()) {
        cout << *ub << endl;
    }

    // ---------------- CLEAR ------------

    // s.clear();
}


// ========================================================
//                    12. MULTISET
// ========================================================

/*

MULTISET:

    Set এর মতো Sorted থাকে।

    কিন্তু Duplicate Value Store করতে পারে।

    Header:
        #include <set>

*/

void multisetNotes() {

    multiset<int> ms = {10, 20, 10, 30, 10};

    // Result:
    // 10, 10, 10, 20, 30

    // ---------------- COUNT -------------

    cout << ms.count(10) << endl; // 3

    // ---------------- FIND -------------

    auto it = ms.find(10);

    // ---------------- ERASE ------------

    // erase(value) দিলে Value এর সব Occurrence Remove

    ms.erase(10);

    // সব 10 Remove হয়ে যাবে

    // ---------------- SINGLE ERASE -----

    multiset<int> ms2 = {10, 10, 10, 20};

    auto it2 = ms2.find(10);

    if (it2 != ms2.end()) {

        ms2.erase(it2); // শুধু একটি 10 Remove
    }

    // ---------------- LOOP -------------

    for (int x : ms2) {

        cout << x << " ";
    }
}


// ========================================================
//                    13. UNORDERED SET
// ========================================================

/*

UNORDERED SET:

    Unique Value Store করে।

    Duplicate Store হয় না।

    Sorted থাকে না।

    Hash Table ব্যবহার করে।

    Average:
        Insert / Search / Delete = O(1)

    Worst Case:
        O(n)

    Header:
        #include <unordered_set>

*/

void unorderedSetNotes() {

    unordered_set<int> us;

    us.insert(10);

    us.insert(20);

    us.insert(10); // Duplicate

    us.insert(5);

    // Sorted Order নিশ্চিত নয়

    // ---------------- FIND -------------

    if (us.find(20) != us.end()) {

        cout << "Found!" << endl;
    }

    // ---------------- COUNT ------------

    cout << us.count(10) << endl;

    // ---------------- ERASE ------------

    us.erase(20);

    // ---------------- LOOP -------------

    for (int x : us) {

        cout << x << " ";
    }
}


// ========================================================
//                    14. MAP
// ========================================================

/*

MAP:

    Map Key এবং Value Store করে।

    Key Unique হয়।

    Key অনুযায়ী Sorted থাকে।

    Default Sorting:
        Ascending Key

    Header:
        #include <map>

--------------------- STRUCTURE ---------------------------

    map<Key, Value>

    map<int, string>

    Key   --> int
    Value --> string

--------------------- METHODS -----------------------------

    insert()
    emplace()
    erase()
    find()
    count()
    size()
    empty()
    clear()
    operator[]
    at()

*/

void mapNotes() {

    map<int, string> m;

    // ---------------- INSERT -------------

    m[1] = "Imran";

    m[2] = "Rahim";

    m[3] = "Karim";

    // ---------------- ACCESS ------------

    cout << m[1] << endl;

    cout << m.at(2) << endl;

    // ---------------- UPDATE ------------

    m[1] = "Imranul";

    // Key 1 এর Value পরিবর্তন

    // ---------------- INSERT ------------

    m.insert({4, "Sadia"});

    // ---------------- FIND -------------

    if (m.find(3) != m.end()) {

        cout << "Found!" << endl;
    }

    // ---------------- COUNT ------------

    cout << m.count(2) << endl;

    // ---------------- ERASE ------------

    m.erase(2);

    // Key 2 Remove

    // ---------------- LOOP -------------

    // Key অনুযায়ী Sorted

    for (auto p : m) {

        cout << p.first << " "
             << p.second << endl;
    }

    // ---------------- SIZE -------------

    cout << m.size() << endl;

    // ---------------- CLEAR ------------

    // m.clear();
}


// ========================================================
//                    15. MULTIMAP
// ========================================================

/*

MULTIMAP:

    Map এর মতো Key এবং Value Store করে।

    কিন্তু Duplicate Key Allow করে।

    Key Sorted থাকে।

    operator[] সাধারণত Multimap এ ব্যবহার করা যায় না।

*/

void multimapNotes() {

    multimap<int, string> mm;

    mm.insert({1, "Imran"});

    mm.insert({1, "Rahim"});

    mm.insert({2, "Karim"});

    // Key 1 এর Multiple Value থাকতে পারে

    // ---------------- LOOP -------------

    for (auto p : mm) {

        cout << p.first << " "
             << p.second << endl;
    }

    // ---------------- FIND -------------

    auto it = mm.find(1);

    // ---------------- ERASE ------------

    // Key 1 এর সব Entry Remove

    // mm.erase(1);

    // ---------------- COUNT ------------

    cout << mm.count(1) << endl;
}


// ========================================================
//                16. UNORDERED MAP
// ========================================================

/*

UNORDERED MAP:

    Key এবং Value Store করে।

    Key Unique।

    Sorted থাকে না।

    Hash Table ব্যবহার করে।

    Average Operation:
        O(1)

    Worst Case:
        O(n)

*/

void unorderedMapNotes() {

    unordered_map<int, string> um;

    um[1] = "Imran";

    um[2] = "Rahim";

    um[3] = "Karim";

    // ---------------- ACCESS ------------

    cout << um[1] << endl;

    // ---------------- INSERT ------------

    um.insert({4, "Sadia"});

    // ---------------- FIND -------------

    if (um.find(2) != um.end()) {

        cout << "Found!" << endl;
    }

    // ---------------- ERASE ------------

    um.erase(3);

    // ---------------- LOOP -------------

    for (auto p : um) {

        cout << p.first << " "
             << p.second << endl;
    }

    // Sorted Order নিশ্চিত নয়।
}


// ========================================================
//                    17. ITERATORS
// ========================================================

/*

ITERATOR:

    Iterator হলো Container এর Element এর দিকে
    Point করা Object।

    Iterator Pointer এর মতো কাজ করে।

    *it:
        Iterator এর Point করা Value

--------------------- ITERATOR TYPES ----------------------

    begin()     --> First Element
    end()       --> Last Element এর পরের Position

    rbegin()    --> Last Element
    rend()      --> First Element এর আগের Position

    cbegin()    --> Constant Iterator
    cend()      --> Constant Iterator

    ক্রম Container অনুযায়ী Iterator এর Type/Capability
    ভিন্ন হতে পারে।

*/

void iteratorNotes() {

    vector<int> v = {10, 20, 30, 40};

    // ---------------- BEGIN & END --------

    auto it = v.begin();

    cout << *it << endl; // 10

    it++;

    cout << *it << endl; // 20

    // ---------------- ITERATOR LOOP ------

    for (auto it = v.begin(); it != v.end(); it++) {

        cout << *it << " ";
    }

    cout << endl;

    // ---------------- REVERSE ----------

    for (auto it = v.rbegin(); it != v.rend(); it++) {

        cout << *it << " ";
    }

    cout << endl;

    // ---------------- CONST ITERATOR ----

    for (auto it = v.cbegin(); it != v.cend(); it++) {

        cout << *it << " ";
    }

    // *it = 100; // cbegin iterator দিয়ে modify করা যায় না
}


// ========================================================
//                    18. SORT
// ========================================================

/*

SORT:

    sort() Element Sorting করে।

    Header:
        #include <algorithm>

    Default:
        Ascending Order

    Syntax:

        sort(begin, end);

*/

void sortNotes() {

    vector<int> v = {5, 2, 4, 1, 3};

    // ---------------- ASCENDING ---------

    sort(v.begin(), v.end());

    // Result:
    // 1, 2, 3, 4, 5

    // ---------------- DESCENDING -------

    sort(v.begin(), v.end(), greater<int>());

    // Result:
    // 5, 4, 3, 2, 1

    // ---------------- LOOP -------------

    for (int x : v) {

        cout << x << " ";
    }

    cout << endl;

    // ---------------- PARTIAL SORT -----

    vector<int> v2 = {5, 4, 3, 2, 1};

    // First 3 Element Sorted

    partial_sort(v2.begin(), v2.begin() + 3, v2.end());

    // First 3:
    // 1, 2, 3
}


// ========================================================
//                    19. REVERSE
// ========================================================

/*

REVERSE:

    reverse() Element এর Order Reverse করে।

    Syntax:

        reverse(begin, end);

*/

void reverseNotes() {

    vector<int> v = {1, 2, 3, 4, 5};

    reverse(v.begin(), v.end());

    // Result:
    // 5, 4, 3, 2, 1

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    20. FIND
// ========================================================

/*

FIND:

    find() Container এর মধ্যে নির্দিষ্ট Value খুঁজে।

    Syntax:

        find(begin, end, value);

    Found হলে Iterator Return করে।

    না পাওয়া গেলে end() Return করে।

*/

void findNotes() {

    vector<int> v = {10, 20, 30, 40};

    auto it = find(v.begin(), v.end(), 30);

    if (it != v.end()) {

        cout << "Found!" << endl;

        cout << *it << endl;
    }
    else {

        cout << "Not Found!" << endl;
    }
}


// ========================================================
//                    21. COUNT
// ========================================================

/*

COUNT:

    নির্দিষ্ট Value কতবার আছে তা Count করে।

    Syntax:

        count(begin, end, value);

*/

void countNotes() {

    vector<int> v = {1, 2, 2, 3, 2, 4};

    cout << count(v.begin(), v.end(), 2) << endl;

    // Output:
    // 3
}


// ========================================================
//                    22. MIN & MAX
// ========================================================

/*

MIN:

    min(a, b) দুই Value এর মধ্যে ছোট Value Return করে।

MAX:

    max(a, b) দুই Value এর মধ্যে বড় Value Return করে।

*/

void minMaxNotes() {

    cout << min(10, 20) << endl; // 10

    cout << max(10, 20) << endl; // 20

    vector<int> v = {5, 2, 8, 1, 9};

    // Minimum Element

    cout << *min_element(v.begin(), v.end()) << endl;

    // Maximum Element

    cout << *max_element(v.begin(), v.end()) << endl;
}


// ========================================================
//                    23. ACCUMULATE
// ========================================================

/*

ACCUMULATE:

    Container এর Element Sum করতে ব্যবহার করা হয়।

    Header:
        #include <numeric>

    Syntax:

        accumulate(begin, end, initial_value);

*/

void accumulateNotes() {

    vector<int> v = {1, 2, 3, 4, 5};

    int sum = accumulate(v.begin(), v.end(), 0);

    cout << sum << endl;

    // Output:
    // 15

    // Initial Value 0
    // Sum = 1+2+3+4+5
}


// ========================================================
//                    24. BINARY SEARCH
// ========================================================

/*

BINARY SEARCH:

    Sorted Range এর মধ্যে Value আছে কি না Check করে।

    Container / Range অবশ্যই Sorted থাকতে হবে।

    Syntax:

        binary_search(begin, end, value);

    Return:
        true / false

*/

void binarySearchNotes() {

    vector<int> v = {1, 2, 3, 4, 5, 6};

    // Sorted Vector

    bool found = binary_search(v.begin(), v.end(), 4);

    cout << found << endl; // 1 (True)

    bool notFound = binary_search(v.begin(), v.end(), 10);

    cout << notFound << endl; // 0 (False)
}


// ========================================================
//                    25. LOWER & UPPER BOUND
// ========================================================

/*

LOWER_BOUND:

    Sorted Range এর মধ্যে প্রথম Element খুঁজে,
    যেটি Given Value এর সমান বা বড়।

    >= Value


UPPER_BOUND:

    Sorted Range এর মধ্যে প্রথম Element খুঁজে,
    যেটি Given Value এর চেয়ে বড়।

    > Value

*/

void boundNotes() {

    vector<int> v = {1, 2, 2, 2, 3, 4, 5};

    // ---------------- LOWER BOUND --------

    auto lb = lower_bound(v.begin(), v.end(), 2);

    // First 2 এর Position

    cout << (lb - v.begin()) << endl;

    // Index = 1

    // ---------------- UPPER BOUND --------

    auto ub = upper_bound(v.begin(), v.end(), 2);

    // 2 এর পরে প্রথম Element
    // Index = 4

    cout << (ub - v.begin()) << endl;

    // ---------------- FREQUENCY ----------

    // Sorted Range এ 2 কতবার আছে

    cout << (ub - lb) << endl;

    // Output:
    // 3
}


// ========================================================
//                    26. NEXT PERMUTATION
// ========================================================

/*

NEXT_PERMUTATION:

    Element এর Next Lexicographical Permutation তৈরি করে।

    Sorted Sequence দিয়ে শুরু করলে
    সব Permutation Generate করা যায়।

*/

void permutationNotes() {

    vector<int> v = {1, 2, 3};

    // Sequence Sorted থাকা উচিত
    // যদি সব Permutation দেখতে চান

    do {

        for (int x : v) {

            cout << x << " ";
        }

        cout << endl;

    } while (next_permutation(v.begin(), v.end()));

    // 1 2 3
    // 1 3 2
    // 2 1 3
    // 2 3 1
    // 3 1 2
    // 3 2 1
}


// ========================================================
//                    27. PREVIOUS PERMUTATION
// ========================================================

/*

PREVIOUS_PERMUTATION:

    Previous Lexicographical Permutation তৈরি করে।

*/

void previousPermutationNotes() {

    vector<int> v = {3, 2, 1};

    do {

        for (int x : v) {

            cout << x << " ";
        }

        cout << endl;

    } while (prev_permutation(v.begin(), v.end()));
}


// ========================================================
//                    28. SWAP
// ========================================================

/*

SWAP:

    দুটি Value Swap করে।

    Syntax:

        swap(a, b);

*/

void swapNotes() {

    int a = 10;
    int b = 20;

    swap(a, b);

    cout << a << endl; // 20

    cout << b << endl; // 10
}


// ========================================================
//                    29. PAIR SORTING
// ========================================================

/*

PAIR SORTING:

    Pair এর Vector Sort করলে Default এ:

        First অনুযায়ী Ascending
        First same হলে Second অনুযায়ী Ascending

*/

void pairSortingNotes() {

    vector<pair<int, int>> v = {

        {2, 3},
        {1, 5},
        {2, 1},
        {1, 2}
    };

    sort(v.begin(), v.end());

    // Result:
    // {1,2}
    // {1,5}
    // {2,1}
    // {2,3}

    for (auto p : v) {

        cout << p.first << " "
             << p.second << endl;
    }
}


// ========================================================
//                    30. CUSTOM COMPARATOR
// ========================================================

/*

CUSTOM COMPARATOR:

    নিজের মতো Sorting Rule তৈরি করতে Comparator ব্যবহার হয়।

    Comparator Function সাধারণত bool Return করে।

    sort() এ Comparator Pass করা যায়।

*/

bool compareDescending(int a, int b) {

    // a বড় হলে আগে রাখবে

    return a > b;
}

void comparatorNotes() {

    vector<int> v = {1, 5, 3, 2, 4};

    sort(v.begin(), v.end(), compareDescending);

    // Result:
    // 5, 4, 3, 2, 1

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    31. LAMBDA
// ========================================================

/*

LAMBDA:

    Lambda হলো Anonymous Function।

    Function এর Name ছাড়াই Function তৈরি করা যায়।

    Syntax:

        [](parameters) {
            statements;
        }

    sort() এর মধ্যে Lambda ব্যবহার করা যায়।

*/

void lambdaNotes() {

    vector<int> v = {5, 1, 4, 2, 3};

    // Ascending Sorting

    sort(v.begin(), v.end(), [](int a, int b) {

        return a < b;
    });

    // Descending Sorting

    sort(v.begin(), v.end(), [](int a, int b) {

        return a > b;
    });

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    32. REMOVE
// ========================================================

/*

REMOVE:

    remove() নির্দিষ্ট Value কে Range এর Logical End
    এর দিকে সরিয়ে দেয়।

    কিন্তু Container এর Size নিজে কমায় না।

    Vector এর ক্ষেত্রে Remove এর পরে erase() ব্যবহার
    করে Element Permanently Remove করা হয়।

    এই Pattern কে Erase-Remove Idiom বলা হয়।

*/

void removeNotes() {

    vector<int> v = {1, 2, 3, 2, 4, 2, 5};

    // ---------------- REMOVE -------------

    auto it = remove(v.begin(), v.end(), 2);

    // Remove 2 কে Logical End এর দিকে সরায়

    // ---------------- ERASE -------------

    v.erase(it, v.end());

    // এখন:
    // 1, 3, 4, 5

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    33. UNIQUE
// ========================================================

/*

UNIQUE:

    Consecutive Duplicate Element Remove করার জন্য
    Logical End তৈরি করে।

    Container এর Size নিজে কমায় না।

    তাই erase() ব্যবহার করতে হয়।

    Duplicate Remove করার আগে sort() করলে
    সব Duplicate একসঙ্গে চলে আসে।

*/

void uniqueNotes() {

    vector<int> v = {1, 2, 2, 3, 3, 3, 4, 4};

    // ---------------- SORT -------------

    sort(v.begin(), v.end());

    // ---------------- UNIQUE ----------

    auto it = unique(v.begin(), v.end());

    // ---------------- ERASE ----------

    v.erase(it, v.end());

    // Result:
    // 1, 2, 3, 4

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    34. FILL
// ========================================================

/*

FILL:

    Container এর Range এর সব Element নির্দিষ্ট Value
    দিয়ে Fill করে।

    Syntax:

        fill(begin, end, value);

*/

void fillNotes() {

    vector<int> v(5);

    fill(v.begin(), v.end(), 10);

    // Result:
    // 10, 10, 10, 10, 10

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    35. IOTA
// ========================================================

/*

IOTA:

    Consecutive Value দিয়ে Range Fill করে।

    Header:
        #include <numeric>

*/

void iotaNotes() {

    vector<int> v(5);

    // 1 থেকে শুরু

    iota(v.begin(), v.end(), 1);

    // Result:
    // 1, 2, 3, 4, 5

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    36. ROTATE
// ========================================================

/*

ROTATE:

    Element এর Range Rotate করে।

    Syntax:

        rotate(begin, middle, end);

    Middle Position এর Element First এ আসে।

*/

void rotateNotes() {

    vector<int> v = {1, 2, 3, 4, 5};

    // 3 এর Position থেকে Rotate

    rotate(v.begin(), v.begin() + 2, v.end());

    // Result:
    // 3, 4, 5, 1, 2

    for (int x : v) {

        cout << x << " ";
    }
}


// ========================================================
//                    37. SHUFFLE
// ========================================================

/*

SHUFFLE:

    Randomভাবে Element Shuffle করে।

    Modern C++ এ Random Engine ব্যবহার করা উচিত।

    Header:
        #include <random>

    এই Example এর জন্য আলাদাভাবে <random> Include
    করতে হবে।

*/

// Shuffle Example আলাদাভাবে:
//
// #include <random>
//
// void shuffleExample() {
//
//     vector<int> v = {1, 2, 3, 4, 5};
//
//     random_device rd;
//
//     mt19937 gen(rd());
//
//     shuffle(v.begin(), v.end(), gen);
//
//     for (int x : v) {
//
//         cout << x << " ";
//     }
// }


// ========================================================
//                    38. GCD & LCM
// ========================================================

/*

GCD:

    Greatest Common Divisor।

    দুটি Number এর সবচেয়ে বড় Common Divisor।

LCM:

    Least Common Multiple।

    দুটি Number এর সবচেয়ে ছোট Common Multiple।

    Modern C++17 এ gcd() এবং lcm() ব্যবহার করা যায়।

    Header:
        #include <numeric>

*/

void gcdLcmNotes() {

    // C++17

    // cout << gcd(12, 18) << endl; // 6

    // cout << lcm(12, 18) << endl; // 36

    // এই Code ব্যবহার করতে C++17 Compile করতে হবে।
}


// ========================================================
//                    39. EMPLACE
// ========================================================

/*

EMPLACE:

    emplace() Container এর ভিতরে সরাসরি Element
    Construct করতে পারে।

    push_back():
        Existing Object Insert করে।

    emplace_back():
        Element এর Constructor Arguments দিয়ে
        Container এর ভিতরে Object Construct করে।

    emplace() এর কাজ Container অনুযায়ী ভিন্ন।

*/

void emplaceNotes() {

    vector<int> v;

    v.push_back(10);

    v.emplace_back(20);

    // Vector:
    // 10, 20

    list<int> l;

    l.emplace_front(10);

    l.emplace_back(20);

    // List:
    // 10, 20
}


// ========================================================
//                    40. SWAP CONTAINER
// ========================================================

/*

CONTAINER SWAP:

    দুটি Container এর Data Exchange করে।

*/

void containerSwapNotes() {

    vector<int> v1 = {1, 2, 3};

    vector<int> v2 = {4, 5, 6};

    v1.swap(v2);

    // v1 = 4, 5, 6
    // v2 = 1, 2, 3
}


// ========================================================
//                    41. COMPLEXITY
// ========================================================

/*

IMPORTANT TIME COMPLEXITY:

---------------- VECTOR ----------------

    Access by Index:
        O(1)

    push_back:
        Amortized O(1)

    Insert/Delete Middle:
        O(n)

    Search:
        O(n)


---------------- LIST -------------------

    Access by Index:
        Not Available

    Insert/Delete at Known Iterator:
        O(1)

    Search:
        O(n)


---------------- DEQUE ------------------

    Access by Index:
        O(1)

    Push Front / Back:
        O(1)

    Search:
        O(n)


---------------- STACK ------------------

    push:
        O(1)

    pop:
        O(1)

    top:
        O(1)


---------------- QUEUE ------------------

    push:
        O(1)

    pop:
        O(1)

    front:
        O(1)


---------------- PRIORITY QUEUE ----------

    push:
        O(log n)

    pop:
        O(log n)

    top:
        O(1)


---------------- SET / MAP ----------------

    Insert:
        O(log n)

    Search:
        O(log n)

    Delete:
        O(log n)


---------------- UNORDERED SET / MAP -----

    Average Insert:
        O(1)

    Average Search:
        O(1)

    Average Delete:
        O(1)

    Worst Case:
        O(n)


---------------- SORT --------------------

    sort():
        O(n log n)


---------------- BINARY SEARCH ------------

    Sorted Range:
        O(log n) Comparisons


---------------- FIND --------------------

    সাধারণ Range:
        O(n)


===========================================================
                    MAIN FUNCTION
===========================================================

*/

int main() {

    // STL এর প্রতিটি Topic এর Example আলাদা Function এ
    // রাখা হয়েছে, যাতে একসঙ্গে Compile করা যায়।
    //
    // Note:
    // চাইলে যেকোনো Function Uncomment করে Run করতে পারেন।
    //
    // একসঙ্গে সব Function Call করলে অনেক Output হবে।
    // তাই Practice করার সময় একটি একটি করে Call করুন।

    // vectorNotes();
    // vectorIterationNotes();
    // vector2DNotes();
    // arrayNotes();
    // listNotes();
    // dequeNotes();
    // pairNotes();
    // stackNotes();
    // queueNotes();
    // priorityQueueNotes();
    // setNotes();
    // multisetNotes();
    // unorderedSetNotes();
    // mapNotes();
    // multimapNotes();
    // unorderedMapNotes();
    // iteratorNotes();
    // sortNotes();
    // reverseNotes();
    // findNotes();
    // countNotes();
    // minMaxNotes();
    // accumulateNotes();
    // binarySearchNotes();
    // boundNotes();
    // permutationNotes();
    // previousPermutationNotes();
    // swapNotes();
    // pairSortingNotes();
    // comparatorNotes();
    // lambdaNotes();
    // removeNotes();
    // uniqueNotes();
    // fillNotes();
    // iotaNotes();
    // rotateNotes();
    // gcdLcmNotes();
    // emplaceNotes();
    // containerSwapNotes();

    return 0;
}


/*
===========================================================
                    QUICK REVISION
===========================================================

VECTOR:
    Dynamic Array

ARRAY:
    Fixed Size Array Container

LIST:
    Doubly Linked List

DEQUE:
    Double Ended Queue

PAIR:
    2 Value Store করে

STACK:
    LIFO

QUEUE:
    FIFO

PRIORITY QUEUE:
    Highest Priority Element আগে

SET:
    Unique + Sorted

MULTISET:
    Duplicate + Sorted

UNORDERED SET:
    Unique + Unsorted + Hash Table

MAP:
    Key-Value + Unique Key + Sorted

MULTIMAP:
    Duplicate Key + Sorted

UNORDERED MAP:
    Key-Value + Unique Key + Unsorted

ITERATOR:
    Container Element Access/Traversal

SORT:
    Sorting

REVERSE:
    Reverse Order

FIND:
    Value Search

COUNT:
    Value Frequency Count

MIN / MAX:
    Minimum / Maximum

ACCUMULATE:
    Sum

BINARY SEARCH:
    Sorted Range এ Search

LOWER BOUND:
    >= Value এর First Position

UPPER BOUND:
    > Value এর First Position

NEXT PERMUTATION:
    Next Permutation

PREVIOUS PERMUTATION:
    Previous Permutation

REMOVE:
    Logical Removal

ERASE:
    Container থেকে Element Remove

UNIQUE:
    Consecutive Duplicate Remove

FILL:
    Range Fill

IOTA:
    Consecutive Value Fill

ROTATE:
    Range Rotate

EMPLACE:
    Direct Construction

===========================================================
*/