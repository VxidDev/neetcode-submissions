from collections import Counter 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        return [kv[0] for kv in Counter(nums).most_common()][0:k]