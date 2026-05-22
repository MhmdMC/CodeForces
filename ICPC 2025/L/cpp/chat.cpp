#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

struct Point {
    int start, end;
};

int str_to_int(string start_str)
{
    return 60*( (start_str[0]-'0')*10 + (start_str[1]-'0') )
        + (start_str[3]-'0')*10 + (start_str[4]-'0');
}

int main() {
    vector<Point> customers, barbers;
    Point customer;
    string start_str;
    int start_time, end_time, i;
    int nb_test_cases, nb_customers, nb_barbers;
    bool flag;

    cin >> nb_test_cases;

    while (nb_test_cases > 0) {
        nb_test_cases--;
        cin >> nb_customers >> nb_barbers;
        for (i = 0; i < nb_customers; i++) {
            cin >> start_str >> end_time;
            start_time = str_to_int(start_str);
            customer.start = start_time;
            customer.end = end_time;
            if (start_time + end_time - 1 <= str_to_int("24:00"))
                customers.push_back(customer);
        }
        
        sort(customers.begin(), customers.end(), [](const Point &a, const Point &b) {
            if (a.start != b.start) 
                return a.start < b.start;
            return a.end > b.end;
        });

        barbers = vector<Point>(nb_barbers, {0, 0});

    for (auto &customer : customers) {
        flag = false;
        for (auto &b : barbers) {
            if (b.start + b.end - 1 <= customer.start) {
                b.start = customer.start;
                b.end = customer.end;
                flag = true;
                break;
            }
        }
        if (!flag) {
            cout << "No\n";
            break;
        }
    }
    if (flag)
        cout << "Yes\n";
    customers.clear();
    }

    return 0;
}
