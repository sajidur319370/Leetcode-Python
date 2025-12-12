class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        L = 0
        count = [0] * 26
        max_len = 0
        for R in range(n):
            count[ord(s[R]) - 65] += 1
            while (R - L + 1) - max(count) > k:
                count[ord(s[L]) - 65] -= 1
                L += 1
            max_len = max((R - L + 1), max_len)
        return max_len


sn = Solution()
print(sn.characterReplacement("ABAB", 2))
print(sn.characterReplacement("AABAABBC", 1))
