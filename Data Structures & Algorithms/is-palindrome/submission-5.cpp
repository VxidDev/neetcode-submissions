char tolower(char c) {
    if (c >= 'A' && c <= 'Z') {
        return c - 'A' + 'a';
    }
    return c;
}

class Solution {
public:
    bool isPalindrome(const string &s) {
        int end = s.length() - 1;
        unsigned char left, right;
        for (int start = 0; start < end;) {
            left = s[start];
            right = s[end];

            if (!((left >= 'A' && left <= 'Z') ||
                (left >= 'a' && left <= 'z') ||
                (left >= '0' && left <= '9'))) {
                start++;
                continue;
            }

            if (!((right >= 'A' && right <= 'Z') ||
                (right >= 'a' && right <= 'z') ||
                (right >= '0' && right <= '9'))) {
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
