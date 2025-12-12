class Solution:
    def myPow(self, x: float, n: int) -> float:

        if n == 0:
            return 1.0
        if n < 0:
            n = -n
            x = 1 / x
        half = self.myPow(x, n // 2)
        if n % 2:
            return x * half * half
        else:
            return half * half


sn = Solution()
print(sn.myPow(2, 7))
print(sn.myPow(2, 13))
print(sn.myPow(2.1, 3))
print(sn.myPow(2, -200000000))
