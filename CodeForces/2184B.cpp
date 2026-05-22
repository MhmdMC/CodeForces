#include <iostream>
using namespace std;

void solve()
{
    long long s, k, m;
    cin >> s >> k >> m;

    long long div = m / k;
    long long mod = m % k;

    if (div % 2 == 0)
    {
        cout << max(s - mod, 0LL) << endl;
    }
    else
    {
        s = s - max(s-k, 0LL);      
        m = m - k;

        mod = m % k;
        cout << max(s - mod, 0LL) << endl;
    }
}

int main() {
    int t;
    cin >> t;
    while (t--) solve();
}