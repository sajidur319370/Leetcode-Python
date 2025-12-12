from typing import List


class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True
        else:
            for i in range(n - 1):
                if (nums[i] % 2 and nums[i + 1] % 2) \
                        or (not nums[i] % 2 and not nums[i + 1] % 2):
                    return False
        return True


sn = Solution()
print(sn.isArraySpecial([1]))
print(sn.isArraySpecial([2, 1, 4]))
print(sn.isArraySpecial([4, 3, 1, 6]))
