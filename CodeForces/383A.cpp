#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    long long n, k=0;
    cin >> n;
    vector<int> a(n);

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        if (!a[i])
            k++;
    }

    long long c=0;
    for (int i = 0; i < n; i++)
        if (a[i] == 1) 
            c += k;
        else
            k--;

    cout << c;
    return 0;
}