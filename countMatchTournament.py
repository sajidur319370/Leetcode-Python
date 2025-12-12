class Solution:
    def numberOfMatches(self, n: int) -> int:
        match = 0
        if n == 2:
            return 1
        elif n % 2:
            return int((n - 1) / 2) + self.numberOfMatches(int((n - 1) / 2) + 1)
        else:
            return int(n / 2) + self.numberOfMatches(int(n / 2))


sn = Solution()
print(sn.numberOfMatches(14))
print(sn.numberOfMatches(7))
