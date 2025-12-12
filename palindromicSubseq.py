class Solution:
    def countSubstrings(self, s: str) -> int:
        l = len(s)
        res = 0
        for i in range(l):
            res += self.helper(s, i, i)
            res += self.helper(s, i, i + 1)
        return res

    def helper(self, s: str, left: int, right: int):
        n = len(s)
        res = 0
        while left >= 0 and right < n and s[left] == s[right]:
            res += 1
            left -= 1
            right += 1
        return res


s = Solution()

print(s.countSubstrings("aaab"))
