from typing import List


class Solution:
    def longestObstacleCourseAtEachPosition(self, obstacles: List[int]) -> List[int]:
        n = len(obstacles)
        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if obstacles[j] <= obstacles[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return dp


# Time:O(N*N)
# Space:O(N)

sn = Solution()
print(sn.longestObstacleCourseAtEachPosition([1, 2, 3, 2]))
print(sn.longestObstacleCourseAtEachPosition([2, 2, 1]))
print(sn.longestObstacleCourseAtEachPosition([3, 1, 5, 6, 4, 2]))
