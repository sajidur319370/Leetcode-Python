class Solution:
    def numTilings(self, n: int) -> int:
        if n < 2:
            return 1
        if n == 2:
            return 2

        dp = [0] * (n + 1)
        dp[0], dp[1], dp[2] = 1, 1, 2
        running_sum = dp[0]
        for i in range(3, n + 1):
            dp[i] = (dp[i - 1] + dp[i - 2] + 2 * running_sum) % (10 ** 9 + 7)
            running_sum += dp[i - 2]
        return dp[n]


# Time complexity: O(n)
# Space complexity: O(n)

sn = Solution()
print(sn.numTilings(0))
print(sn.numTilings(1))
print(sn.numTilings(2))
print(sn.numTilings(3))
print(sn.numTilings(4))
print(sn.numTilings(5))
print(sn.numTilings(6))
print(sn.numTilings(1000))
