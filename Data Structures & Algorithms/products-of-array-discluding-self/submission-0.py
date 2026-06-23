import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix: List[int] = []
        suffix: List[int] = []

        end = len(nums)

        for i, n in enumerate(nums):
            prefix.append(math.prod(nums[0 : i]))
        
        for i, n in enumerate(nums):
            suffix.append(math.prod(nums[i + 1 : end]))

        return [p[0] * p[1] for p in zip(prefix, suffix)]