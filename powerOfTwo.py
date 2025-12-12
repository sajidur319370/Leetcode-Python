class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n == 1:
            return True
        elif n % 2 or n <= 0:
            return False

        return self.isPowerOfTwo(n // 2)


sn = Solution()
print(sn.isPowerOfTwo(18))
print(sn.isPowerOfTwo(64))
print(sn.isPowerOfTwo(65))
print(sn.isPowerOfTwo(8))
