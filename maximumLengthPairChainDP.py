from typing import List


class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        pairs.sort(key=lambda x: x[1])
        n = len(pairs)
        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if pairs[j][1] < pairs[i][0]:
                    dp[i] = max(dp[i], 1 + dp[j])
        return max(dp)


# DP
# Time:O(N*N)
# Space(N)


sn = Solution()
print(sn.findLongestChain(pairs=[[1, 2], [2, 3], [3, 4]]))
print(sn.findLongestChain(pairs=[[1, 2], [7, 8], [4, 5]]))
