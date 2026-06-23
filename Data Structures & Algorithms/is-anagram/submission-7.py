from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = sorted(Counter(s).items())
        t_freq = sorted(Counter(t).items())
        
        if (len(s_freq) != len(t_freq)):
            return False

        for pair in zip(s_freq, t_freq):
            if pair[0][0] != pair[1][0]:
                return False 

            if pair[0][1] != pair[1][1]:
                return False

        return True
