#include <iostream>
#include <climits>
using namespace std;

// Reverse a Array
void reverse(int arr[], int sz) {
    int start = 0, end = sz-1;

    while (start < end) {
        swap(arr[start], arr[end]); // Swap Function
        start++;
        end--;
    }
}

// ARRAY (1st DS)
int main() {
    int marks[5]  = {99, 100, 54, 36, 88};
    double price[] = {99.00, 100.50, 50.50};
    int num[50] = {10, 11, 12};

    // Loop on ARRAY
    int sz = sizeof(marks); // byte * length -> 4 * 5 = 20
    int size = sizeof(marks) / sizeof(int); // 20 / 4 = 5 (Main Length)

    cout << sz << endl;
    cout << size << endl;

    for(int i = 0; i<size; i++) {
        cout << marks[i] << endl;
    }

    // Find Max Number
    int smallest = INT_MAX;
    
    for(int i = 0; i<size; i++) {
        if (marks[i] < smallest) {
            smallest = marks[i];
        }
    }
    cout << "Smallest: " << smallest << endl;


    // Reverse a Array
    reverse(marks, size);
    for (int i=0; i<size; i++) {
        cout << marks[i] << " ";
    }
    cout << endl;

    cout << marks[0] << endl;
    return 0;
}