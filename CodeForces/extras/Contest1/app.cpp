#include <iostream>
#include <vector>
#include <unordered_set>
using namespace std;

string flip_fast(const string &s, const vector<int> &indices) {
    int n = s.size();
    int k = indices.size();
    unordered_set<int> indices_set(indices.begin(), indices.end());
    string result;
    result.reserve(n);
    for (int i = 0; i < n; ++i) {
        int pos = i + 1;
        int flips = k;
        if (indices_set.count(pos))
            flips = k - 1;
        if (flips % 2 == 0) {
            result.push_back(s[i]);
        } else {
            result.push_back(s[i] == '1' ? '0' : '1');
        }
    }
    return result;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    while (t--) {
        int n;
        cin >> n;
        string s;
        cin >> s;

        vector<int> ones, zeros;
        for (int i = 0; i < n; ++i) {
            if (s[i] == '1')
                ones.push_back(i + 1);
            else
                zeros.push_back(i + 1);
        }

        if (ones.empty()) {
            cout << 0 << '\n';
            continue;
        }

        vector<int> indices;
        if (ones.size() % 2 == 0) {
            indices = ones;
        } else {
            if (zeros.empty()) {
                cout << -1 << '\n';
                continue;
            }
            indices = zeros;
        }

        string final_str = flip_fast(s, indices);
        bool all_zero = true;
        for (char c : final_str) {
            if (c != '0') {
                all_zero = false;
                break;
            }
        }
        if (all_zero) {
            cout << indices.size() << '\n';
            for (size_t i = 0; i < indices.size(); ++i) {
                cout << indices[i] << (i + 1 < indices.size() ? ' ' : '\n');
            }
        } else {
            cout << -1 << '\n';
        }
    }
    return 0;
}
