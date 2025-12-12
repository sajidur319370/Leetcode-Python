class Solution:
    def convertToBase7(self, num: int) -> str:

        if num == 0:
            return "0"

        original_num = num

        num = abs(num)
        remainders = []
        while num > 0:
            remainders.append(str(num % 7))
            num //= 7
        if original_num < 0:
            remainders.append("-")
        remainder = remainders.reverse()
        return "".join(remainders)


sn = Solution()
print(sn.convertToBase7(100))
print(sn.convertToBase7(-100))
