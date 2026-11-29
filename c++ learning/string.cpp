#include<iostream>
#include<cstring>
using namespace std;

int main() {
    char strin[100];
    char strin1[100];
    string strin2;

    cin.getline(strin, 100);
    cin.getline(strin1, 100);
    getline(cin, strin2, '.');

    cout << strin << endl;
    cout << strlen(strin1) << endl;

    for (int i = 0; strin[i] != '\0'; i++) {
        cout << strin[i] << endl;
    }

    // Concatenation
    char stri[200];

    strcpy(stri, strin);  // strin copy করলাম stri-তে
    strcat(stri, " ");    // Space যোগ করলাম
    strcat(stri, strin1);// strin1 যোগ করলাম

    cout << stri << endl;
    cout << strin2.length() << endl;

    // For Else Loop
    for (char ch : strin2) {
        cout << ch << endl;
    }

    // Swap
    // swap(str[str++], str[end--]);

    // Reverse For String
    // reverse(str.begin(), str.end());

    return 0;
}