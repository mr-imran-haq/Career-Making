#include <iostream>
#include <vector>
#include <list>
#include <deque>
#include <string>
#include <stack>
#include <set>
#include <map>
using namespace std;

int main() {
    // DOUBLY LINKED LIST -- l[0] this type of op isn't accessable.
    list<int> l = {1, 2, 3};

    // ager sob method use korai jabe plus sthe nicher gulao hbe.

    // Push_Front & Push_Back
    l.push_front(5);
    l.push_back(6);

    // Pop_Back & Pop_Front
    l.pop_back();
    l.pop_front();





    // DEQUE
    deque<int> d = {1, 2, 3};
    cout << d[0] << endl;

    // Ager sob method usable





    // PAIR -- Ekhane Include korte hoy na
    pair<int, int> p = {1, 2};
    pair<char, int> p2 = {'a', 3};
    pair<string, pair<int, int>> p3 = {"b", {1, 2}};

    cout << p.first << endl;
    cout << p.second << endl;
    cout << p2.first << endl;
    cout << p2.second << endl;
    cout << p3.first << endl;
    cout << p3.second.second << endl;








    // Pair In Vector
    vector<pair<int, int>> vec5 = {{1, 2}, {3, 4}, {5, 6}};

    // Push_Back & Emplace_Back
    vec5.push_back({4, 5}); // Push_Back use korle {} use korte hoy but Emplace_Back a use korte hoy na.
    vec5.emplace_back(8, 9); // Eita auto bujhe jay j pair korte hbe.


    // LOOP 
    for(pair<int, int> p : vec5) { // LOOP er vitor p Declare na kore AUTO p diyeo use kora jay.
        cout << p.first << " " << p.second << endl;
    }









    // STACK -- LIFO
    // Method - (push, emplace, top, pop, size, empty, swap)



    // QUEUE -- (FIFO)
    // Method Sob STACK er guloi just extra FRONT ache.










    // MAP
    map<string, int> m;
    // m[key] = value; // VALUE CHANGE/INSERT POSSIBLE
    

    return 0;
}