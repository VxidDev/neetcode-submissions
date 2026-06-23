class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        without_duplicates = set(nums)

        return len(without_duplicates) != len(nums)