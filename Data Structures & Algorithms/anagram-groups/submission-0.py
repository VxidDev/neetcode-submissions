from collections import Counter 

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets: dict[str, List[str]] = {}
        

        for s in strs:
            key = ''.join(sorted(s))

            if key in buckets:
                buckets[key].append(s)
                continue

            buckets[key] = [s]

        return list(buckets.values()) 