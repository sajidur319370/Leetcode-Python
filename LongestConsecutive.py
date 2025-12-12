from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        num_set = set(nums)
        for num in num_set:
            if num - 1 not in num_set:
                next_num = num + 1
                longest = 1
                while next_num in num_set:
                    next_num += 1
                    longest += 1
                max_length = max(max_length, longest)
        return max_length


s = Solution()
print(s.longestConsecutive([1, 45, 3, 7, 2, 89, 4]))
