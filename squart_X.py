class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
        res = 0
        l = 0
        r = x // 2
        while l <= r:
            m = l + ((r - l) // 2)
            if m * m < x:
                l += 1
                res = m
            elif m * m > x:
                r -= 1
            else:
                return m
        return res


sn = Solution()
print(sn.mySqrt(0))
print(sn.mySqrt(1))
print(sn.mySqrt(2))
print(sn.mySqrt(3))
print(sn.mySqrt(4))
print(sn.mySqrt(17))
print(sn.mySqrt(2147395599))
