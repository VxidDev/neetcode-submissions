#include <cctype>

class Solution {
public:
    bool isPalindrome(string s) {
        int end = s.length() - 1;
        char left, right;
        for (int start = 0; start < end;) {
            left = s[start];
            right = s[end];

            if (!isalpha(static_cast<unsigned char>(left)) && !isalnum(static_cast<unsigned char>(left))) {
                cout << "Skipping (start++): " << left << '\n';
                start++;
                continue;
            }

            if (!isalpha(static_cast<unsigned char>(right)) && !isalnum(static_cast<unsigned char>(right))) {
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
