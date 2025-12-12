from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        odd, even = 0, 0
        for num in nums:
            odd_index_sum = max(even - num, odd)
            even_index_sum = max(odd + num, even)
            odd = odd_index_sum
            even = even_index_sum
        return even


s = Solution()
print(s.maxAlternatingSum([4, 2, 5, 3]))
