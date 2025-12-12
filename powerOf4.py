class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n == 1:
            return True
        elif n % 4 or n <= 0:
            return False
        else:
            return self.isPowerOfFour(n // 4)


sn = Solution()

print(sn.isPowerOfFour(1))
print(sn.isPowerOfFour(2))
print(sn.isPowerOfFour(4))
print(sn.isPowerOfFour(6))
print(sn.isPowerOfFour(16))
