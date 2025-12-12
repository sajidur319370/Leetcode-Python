class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        quotient = columnNumber
        asci_num = []
        ans = ""
        while (quotient > 26):
            remainder = quotient % 26
            if remainder == 0:
                asci_num.append(26)
                quotient = quotient - 1
            else:
                asci_num.append(remainder)
            quotient //= 26
        asci_num.append(quotient)
        while asci_num:
            ans += chr(64 + asci_num.pop())
        return ans


sn = Solution()
print(sn.convertToTitle(28))
print(sn.convertToTitle(701))
print(sn.convertToTitle(26000))
