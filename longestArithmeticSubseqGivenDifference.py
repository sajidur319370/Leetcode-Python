from typing import List


class Solution:
    def longestSubsequence(self, arr: List[int], difference: int) -> int:
        dp = {}
        longest = 0

        for num in arr:
            dp[num] = dp.get(num - difference, 0) + 1
            longest = max(longest, dp[num])

        return longest


# Time Complexity: O(n)
# Space Complexity: O(n)

sn = Solution()
print(sn.longestSubsequence(arr=[1, 2, 3, 4], difference=1))
print(sn.longestSubsequence(arr=[1, 3, 5, 7], difference=1))
print(sn.longestSubsequence(arr=[1, 5, 7, 8, 5, 3, 4, 2, 1], difference=-2))
