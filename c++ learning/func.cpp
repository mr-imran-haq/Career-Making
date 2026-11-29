#include<iostream>
using namespace std;

void sumN(int n, int p) {
    int sum = n + p;
    cout << "Sum = " << sum << endl;
}

void p() {
    cout << "Hello" << endl;
}

int sum(int n) {
    int sum = 0;
    for(int i=1; i<=n; i++) {
        sum += i;
    }
    return sum;
}

// Pass By Value
int sum1(int a, int b) {
    a = a + 10; // 5 + 10 = 15
    b = b + 10; // 4 + 10 = 14
    return a+b; // 15 + 14 = 29
}

int main() {
    sumN(1, 3);
    p();
    cout << (sum(5)) << endl;

    // Pass By Value
    int a = 5, b = 4;
    cout << (sum1(a, b)) << endl;
    cout << a << endl;
    cout << b << endl; // their value is not changed but pass by reference a value change hoye jay.
    return 0;
}