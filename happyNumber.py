class Solution:
    def isHappy(self, n: int) -> bool:
        h_dict = {}
        res = n
        while res != 1:
            d = list(str(res))
            total = 0
            for c in d:
                total += int(c) * int(c)
            res = total
            if total not in h_dict:
                h_dict[total] = 1
            else:
                return False
        return True


sn = Solution()
print(sn.isHappy(7))
print(sn.isHappy(1))
print(sn.isHappy(2))
print(sn.isHappy(4))
print(sn.isHappy(5))
print(sn.isHappy(6))
print(sn.isHappy(49))
print(sn.isHappy(97))
print(sn.isHappy(61))
