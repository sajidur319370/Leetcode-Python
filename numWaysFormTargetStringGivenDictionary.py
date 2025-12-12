from collections import defaultdict
from typing import List


class Solution:
    def numWays(self, words: List[str], target: str) -> int:
        MOD = 10 ** 9 + 7
        word_len = len(words[0])
        target_len = len(target)
        idx_char_counter = [defaultdict(int) for _ in range(word_len)]

        for word in words:
            for idx, ch in enumerate(word):
                idx_char_counter[idx][ch] += 1

        dp = [[0] * (word_len + 1) for _ in range(target_len + 1)]
        for j in range(word_len + 1):
            dp[target_len][j] = 1

        for i in range(target_len - 1, -1, -1):
            for j in range(word_len - 1, -1, -1):
                dp[i][j] = dp[i][j + 1]

                if target[i] in idx_char_counter[j]:
                    count = idx_char_counter[j][target[i]]
                    dp[i][j] += count * dp[i + 1][j + 1]
                    dp[i][j] %= MOD

        return dp[0][0] % MOD


# Time:O(M*N)
# Space:O(M*N)

sn = Solution()
print(sn.numWays(words=["acca", "bbbb", "caca"], target="aba"))
print(sn.numWays(words=["abba", "baab"], target="bab"))
