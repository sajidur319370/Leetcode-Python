from typing import List


class Solution:
    def arraySign(self, nums: List[int]) -> int:
        def signFunc(x):
            if x < 0:
                return -1
            elif x > 0:
                return 1
            else:
                return 0

        res = 1

        for i in range(len(nums)):
            if nums[i] == 0:
                return 0
            res *= signFunc(nums[i])

        return res


sn = Solution()
print(sn.arraySign([-1, 1, -1, 1, -1]))
print(sn.arraySign([1, 5, 0, 2, -3]))
print(sn.arraySign([-1, -2, -3, -4, 3, 2, 1]))
