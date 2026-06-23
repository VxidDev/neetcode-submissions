#include <cctype>

class Solution {
public:
    bool isPalindrome(string s) {
        int end = s.length() - 1;
        unsigned char left, right;
        for (int start = 0; start < end;) {
            left = s[start];
            right = s[end];

            if (!isalpha(left) && !isalnum(left)) {
                cout << "Skipping (start++): " << left << '\n';
                start++;
                continue;
            }

            if (!isalpha(right) && !isalnum(right)) {
                cout << "Skipping (end--): " << right << '\n';
                end--;
                continue;
            }

            if (tolower(left) != tolower(right)) return false;

            start++;
            end--; 
        }

        return true;
    }
};
