from typing import List


class Solution:
    def specialArray(self, nums: List[int]) -> int:
        nums.sort()
        res = -1
        for i in range(1, len(nums) + 1):
            count = i
            for n in nums:
                if n >= i:
                    count -= 1
            if count == 0:
                res = max(res, i)

        return res


sn = Solution()
print(sn.specialArray([0, 4, 3, 0, 4]))
print(sn.specialArray([0, 0]))
print(sn.specialArray([3, 5]))
print(sn.specialArray([0]))
