from typing import List


class Solution:
    def minCost(self, n: int, cuts: List[int]) -> int:
        dp = {}

        def dfs(l, r):
            if r - l == 1:
                return 0
            if (l, r) in dp:
                return dp[(l, r)]
            cost = float("inf")
            for c in cuts:
                if l < c < r:
                    cost = min(cost, (r - l) + dfs(l, c) + dfs(c, r))
            if cost == float("inf"):
                cost = 0
            dp[(l, r)] = cost
            return cost

        return dfs(0, n)


# Time	O(m³)
# Space	O(m²)

sn = Solution()
print(sn.minCost(n=7, cuts=[1, 3, 4, 5]))
print(sn.minCost(n=9, cuts=[5, 6, 1, 4, 2]))
