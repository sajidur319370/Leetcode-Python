class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        for l in range(1, n // 2 + 1):
            if n % l == 0:  # must evenly divide
                if s[:l] * (n // l) == s:
                    return True
        return False


# Time:O(N^2)
# Space:O(1)

sn = Solution()
# print(sn.repeatedSubstringPattern("abab"))
print(sn.repeatedSubstringPattern("abcabcabcabc"))
