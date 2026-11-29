#include <iostream>
#include <vector> // STL (Standard Template Library)
using namespace std;

// Vector (Dynamic)--Size Fixed Na
int main() {
    // vector<int> vec; // 0 - initial value
    // vector<int> vec(3, 0); // 3 ta 0 dibe value te

    // vector<int> vec = {1, 2, 3, 4, 5};
    // vector<char> character = {'a', 'b', 'c'};
    // // '' - char & "" - string

    // cout << vec[0] << endl;

    // // Loop In Vector
    // // For Else Loop
    // for(int i : vec) {
    //     cout << i << " "; // i means value, Not INDEX;
    // }
    // cout << endl;

    // for(char val : character) {
    //     cout << val << endl;
    // }




    // Vector Functions
    vector<int> vec1 = {};

    // Size
    cout << (vec1.size()) << endl;

    // Push_Back
    vec1.push_back(20);
    vec1.push_back(21);
    vec1.push_back(19);
    vec1.push_back(16);
    vec1.push_back(22);

    // Front
    cout << vec1.front() << endl;

    // Back
    cout << vec1.back() << endl;

    // At
    cout << vec1.at(2) << endl;

    // Pop_Back
    vec1.pop_back();

    // Capacity
    cout << vec1.capacity() << endl; // Vec a Capacity kivabe kaj kore lekha ache note a

    for(int i : vec1) {
        cout << i << " ";
    }

    cout << endl;
    return 0;
}