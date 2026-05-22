#include <string>
#include <iostream>
using namespace std;

bool starts(string s, string b) {
    for (int i = 0; i < b.size(); i++) {
        if (s[i] != b[i]) {
            return false;
        }
    }
    return true;
}

void solve() {
    int n;
    cin >> n;
    string s;
    cin >> s;

    if (s.size() <= 4) {
        cout << -1 << '\n';
        return;
    }

    string b(n/2-1, '(');

    if (!starts(s, b)) {
        cout << n - 2 << '\n';
    } else {
        cout << -1 << '\n';
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) solve();

    return 0;
}
