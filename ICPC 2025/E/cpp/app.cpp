#include <iostream>
#include <chrono>

using namespace std;

// This correctly solves the "Great XOR" problem logic: (a ^ x) > x
long long count_great_xor(long long x) {
    long long count = 0;
    long long bit_val = 1; // Start with 2^0
    
    long long temp_x = x;
    while (temp_x > 0) {
        // If the bit at this position is 0, we add its power-of-2 value.
        // This is the "trick" to find all 'a' where (a ^ x) > x.
        if (!(temp_x & 1)) {
            count += bit_val;
        }
        temp_x >>= 1;       // Move to next bit
        bit_val <<= 1;      // Equivalent to 1LL << next_position
    }
    return count;
}

int main() {
    // 1. FAST I/O: This is the most important fix for the 24s delay
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int t = 100000;              // 10^5 test cases
    long long x = 10000000000LL; // 10^10

    auto start = chrono::high_resolution_clock::now();

    for(int i = 0; i < t; i++) {
        // 2. LOGIC FIX: Use bit counting, and use "\n" instead of endl
        cout << count_great_xor(x) << "\n";
    }

    auto end = chrono::high_resolution_clock::now();
    chrono::duration<double> elapsed = end - start;

    // Use cerr for the timer so it doesn't get mixed into your output
    cerr << "\nTotal time: " << elapsed.count() << " seconds" << endl;

    return 0;
}