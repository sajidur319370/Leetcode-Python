from collections import defaultdict
from typing import List


class Solution:
    def longestArithSeqLength(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [defaultdict(int) for _ in range(n)]
        longest = 0
        for i in range(n):
            for j in range(i):
                diff = nums[i] - nums[j]
                dp[i][diff] = dp[j].get(diff, 1) + 1
                longest = max(longest, dp[i][diff])
        return longest


# Time Complexity: O(n^2)
# Space Complexity: O(n^2)

sn = Solution()
print(sn.longestArithSeqLength(nums=[3, 6, 9, 12]))
print(sn.longestArithSeqLength(nums=[9, 4, 7, 2, 10]))
print(sn.longestArithSeqLength(nums=[20, 1, 15, 3, 10, 5, 8]))
