class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        S = set()
        T = set()

        for i , c in enumerate(s):
            S.add((c , s.count(s[i]))) if not S.__contains__(s[i]) else ""

        for i , c in enumerate(t):
            T.add((c , t.count(t[i]))) if not T.__contains__(t[i]) else ""

        if len(s) != len(t): return False

        for pair in zip(sorted(S) , sorted(T)):
            if (pair[0][1] != pair[1][1]) or (pair[0][0] != pair[1][0]): return False

        return True