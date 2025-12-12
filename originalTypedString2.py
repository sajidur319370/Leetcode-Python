class Solution:
    def possibleStringCount(self, word: str, k: int) -> int:
        MOD = 10**9 + 7
        n = len(word)
        groups = []
        res = 1
        cnt = 1
        for i in range(1, n):
            if word[i] == word[i - 1]:
                cnt += 1
            else:
                groups.append(cnt)
                res = (res * cnt) % MOD
                cnt = 1
        groups.append(cnt)
        res = (res * cnt) % MOD
        if k <= len(
            groups
        ):  # if k <= len(groups) k = 1 or 2  len=2->groups:[a,b] -> aaabbb
            return res
        # if k > len(groups) k = 3  len=2->groups:[a,b] -> aaabbb
        dp = [[0] * k for _ in range(len(groups) + 1)]
        dp[0][0] = 1
        for i in range(1, len(groups) + 1):
            pref = [0] * k
            pref[0] = dp[i - 1][0]
            for idx in range(1, k):
                pref[idx] = pref[idx - 1] + dp[i - 1][idx]
            for j in range(1, k):
                left = j - 1 - groups[i - 1]
                pre_sum = pref[j - 1]
                if left >= 0:
                    pre_sum -= pref[left]
                dp[i][j] = pre_sum

        return (res - sum(dp[-1])) % MOD


sn = Solution()
print(sn.possibleStringCount("aabbccdd", 7))
print(
    sn.possibleStringCount(
        "wwwwwwwbbbbssssssssvvoooooooqqqqqqqqqvvvvvooooooocccccppppkkkkkkjnddddddbbb",
        50,
    )
)
