class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        
        if not seen:
            return 0

        longest_sequence = 0

        for n in seen:
            if n - 1 not in seen:
                current_num = n
                current_streak = 1

                while current_num + 1 in seen:
                    current_num += 1
                    current_streak += 1

                longest_sequence = max(longest_sequence, current_streak)

        return longest_sequence