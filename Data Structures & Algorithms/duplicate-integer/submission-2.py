class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        Nums = set(nums)

        if len(Nums) != len(nums): return True

        return False