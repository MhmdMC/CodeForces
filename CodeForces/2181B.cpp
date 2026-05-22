#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

void binary_insertion(vector<long long>& A, long long N, long long val) {
    long long left = 0;
    long long right = N - 1;
    long long mid;

    while (left <= right) {
        mid = left + (right - left) / 2;

        if (A[mid] == val) {
            left = mid;
            break;
        }
        else if (A[mid] < val) {
            left = mid + 1;
        }
        else {
            right = mid - 1;
        }
    }

    A.push_back(0);

    for (long long i = N; i > left; i--) {
        A[i] = A[i - 1];
    }

    A[left] = val;
}


void solve() {
    long long n,m,x,y;
    cin >> n;
    cin >> m;
    vector<long long> A(n+1);
    vector <long long> B(m+1);
    A[0]=B[0]=0;
    for (long long i = 1; i < n+1; i++) {
        cin >> A[i];
    }
    for( long long i=1; i < m+1; i++) {
        cin >> B[i];
    }
    sort(A.begin(), A.end());
    sort(B.begin(), B.end());
    long long t=0;
    while(A[n]!=0 && B[m]!=0) {
        if(!t) {
            x=A[n];
            y=B[m];
            if(y>x) {
                y-=x;
                B.pop_back();
                binary_insertion(B,m,y);
            }
            else {
                B.pop_back();
                m--;
            }        
        }
        else {
            x=B[m];
            y=A[n];
            if(y>x) {
                y-=x;
                A.pop_back();
                binary_insertion(A,n,y);
            }
            else {
                A.pop_back();
                n--;
            }  
        }
        t=!t;
    }
    if(A[n]==0)
        cout<<"Bob"<<"\n";
    else
        cout<<"Alice"<<"\n";
}

int main() {
    long long t;
    cin>>t;
    while(t--)
        solve();
    return 0;
}