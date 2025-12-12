class Solution:
    def trailingZeroes(self, n: int) -> int:
        res = 0
        while n > 0:
            n //= 5
            res += n
        return res


sn = Solution()
print(sn.trailingZeroes(5))
print(sn.trailingZeroes(15))
