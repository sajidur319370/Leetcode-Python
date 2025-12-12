class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False
        for p in [2, 3, 5]:
            while n % p == 0:
                n //= p
        return n == 1


# Time:O(log n)
# Space: O(1)

sn = Solution()
print(sn.isUgly(30))
print(sn.isUgly(60))
print(sn.isUgly(80))
print(sn.isUgly(40))
print(sn.isUgly(8))
