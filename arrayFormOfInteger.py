from typing import List


class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        stk = []
        res = []
        num1 = 0
        n = 1
        for i in range(len(num) - 1, -1, -1):
            num1 += n * num[i]
            n *= 10
        num2 = num1 + k
        while num2:
            r = num2 % 10
            num2 = num2 // 10
            stk.append(r)
        while stk:
            res.append(stk.pop())
        return res


sn = Solution()
print(sn.addToArrayForm([1, 2, 4, 5], 15))
print(sn.addToArrayForm([0], 1))
