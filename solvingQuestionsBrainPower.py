from typing import List


class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        n = len(questions)
        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            points, brainpower = questions[i]
            skip = dp[i + 1]
            next_idx = i + 1 + brainpower
            if next_idx < n:
                solve = points + dp[next_idx]
            else:
                solve = points
            dp[i] = max(skip, solve)
        return dp[0]


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.mostPoints([[3, 2], [4, 3], [4, 4], [2, 5]]))
print(sn.mostPoints([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]))
