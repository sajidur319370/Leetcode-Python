class Solution:
    def totalMoney(self, n: int) -> int:
        nth_money = {1: 1, 2: 3, 3: 6, 4: 10, 5: 15, 6: 21, 7: 28}
        if n < 7:
            return nth_money[n]
        quotient = n // 7
        remainder = n % 7
        if remainder:
            return int(28 * quotient + 7 * quotient * (quotient - 1) / 2) + remainder * quotient + nth_money[remainder]
        else:
            return int(28 * quotient + 7 * quotient * (quotient - 1) / 2)


sn = Solution()
print(sn.totalMoney(14))
print(sn.totalMoney(20))
print(sn.totalMoney(21))
print(sn.totalMoney(28))
