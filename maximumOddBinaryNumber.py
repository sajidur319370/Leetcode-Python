class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:

        zero = []
        one = []
        for c in s:
            if c == "1":
                one.append(c)
            else:
                zero.append(c)

        one.pop()
        zero.append("1")
        result = "".join(one + zero)

        return result


sn = Solution()
print(sn.maximumOddBinaryNumber("000111001"))
print(sn.maximumOddBinaryNumber("0100111001"))
print(sn.maximumOddBinaryNumber("0010"))
