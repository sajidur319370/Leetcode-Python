from typing import List


class Solution:
    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        pre_all = []
        for pile in piles:
            pre = [0]
            for coins in pile:
                pre.append(pre[-1] + coins)
            pre_all.append(pre)

        dp = [0] * (k + 1)
        for pre in pre_all:
            new_dp = [0] * (k + 1)
            for coins_taken in range(k + 1):
                for i in range(min(len(pre) - 1, coins_taken) + 1):
                    new_dp[coins_taken] = max(
                        new_dp[coins_taken],
                        dp[coins_taken - i] + pre[i],
                    )
            dp = new_dp
        return dp[k]


# Time: O(n * k * m) where m = average pile length
# Space: O(k)


# Time: O(n * k * m) where m = average pile length
# Space: O(k)


sn = Solution()
print(sn.maxValueOfCoins(piles=[[1, 100, 3], [7, 8, 9]], k=2))
print(sn.maxValueOfCoins(piles=[[100], [100], [100], [100], [100], [100], [1, 1, 1, 1, 1, 1, 700]], k=7))
