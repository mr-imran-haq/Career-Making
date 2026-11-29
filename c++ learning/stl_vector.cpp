#include <iostream>
#include <vector>
using namespace std;

int main() {

    // CONTAINER
    vector<int>vec = {1, 2};
    vector<int>vec2(vec);
    cout << vec2[0] << endl;

    // Erase -- to delete an element by position/iterator
    vec.erase(vec.begin() + 1); // Begin for 1st element and +1 means 2nd element
    vec.erase(vec.begin(), vec.end());

    // Insert -- Insert Element By Value And Position
    vec.insert(2, 2); // (Val, Idx)

    // Clear -- To delete all Element
    // vec.clear();

    // Empty -- to check that is there any element or not. it will return in TRUE / FALSE
    vec.empty();










    // ITERATOR
    vec.begin; // Vec er vitorer 1st element er address dey.
    vec.end; // Last element er address dey.

    vector<int>::iterator it; // :: manae scope banacchi j it namer iterator tar type hbe vector int. eivabe iterator create kore.
    // Iterator Loop
    for(it = vec.begin(); it != vec.end(); it++) {
        cout << *(it) << endl; // Forward Traversal
    }


    // vector<int>::reverse_iterator it;
    for(auto it = vec.rbegin(); it != vec.rend(); it++) { // Auto use korle ITERATOR er jonno extra j declare/define kora lagche seita lekha lagbe na.
        cout << *(it) << endl;
    }

    return 0;
}