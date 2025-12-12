from typing import List


class Solution:
    def isSuffixAndPrefix(self, a, b) -> bool:
        n = len(a)
        m = len(b)
        if n > m:
            return False
        elif b[:n] == b[-n:] == a:
            return True
        else:
            return False

    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        res = 0
        N = len(words)
        for i in range(N - 1):
            for j in range(i + 1, N):
                word_i, word_j = words[i], words[j]
                if self.isSuffixAndPrefix(word_i, word_j):
                    res += 1
        return res


sn = Solution()
print(sn.countPrefixSuffixPairs(["a", "aba", "ababa", "aa"]))
print(sn.countPrefixSuffixPairs(["pa", "papa", "ma", "mama"]))
print(sn.countPrefixSuffixPairs(["abab", "ab"]))
