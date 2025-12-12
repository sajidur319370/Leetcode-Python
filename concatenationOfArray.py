from typing import List


class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = 2 * n * [0]
        for i in range(n):
            res[i] = nums[i]
            res[i + n] = nums[i]
        return res


sn = Solution()
print(sn.getConcatenation([1, 2, 3, 4, 5, 6]))
