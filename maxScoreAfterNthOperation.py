from collections import defaultdict
from math import gcd
from typing import List


class Solution:
    def maxScore(self, nums: List[int]) -> int:
        dp = defaultdict(int)

        def dfs(mask, op):
            if mask in dp:
                return dp[mask]
            for i in range(len(nums) - 1):
                for j in range(i + 1, len(nums)):
                    if (1 << i) & mask or (1 << j) & mask:
                        continue
                    newMask = (1 << i) | (1 << j) | mask
                    score = op * gcd(nums[i], nums[j])
                    dp[mask] = max(dp[mask], score + dfs(newMask, op + 1))
            return dp[mask]

        return dfs(0, 1)


# Time: O((2n)^2 * 2^(2n))
# Space: O(2^(2n))

sn = Solution()
print(sn.maxScore(nums=[1, 2]))
print(sn.maxScore(nums=[3, 4, 6, 8]))
print(sn.maxScore(nums=[1, 2, 3, 4, 5, 6]))
