from typing import List


class Solution:
    def check(self, nums: List[int]) -> bool:
        min_found = 0
        if nums[0] < nums[-1]:
            return nums == sorted(nums)
        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                min_found += 1
            if min_found > 1:
                return False
        return True


sn = Solution()
print(sn.check([3, 4, 5, 1, 2]))
print(sn.check([1, 2, 3, 4]))
print(sn.check([6, 10, 6]))
print(sn.check([6, 10, 1, 6]))
print(sn.check([10, 1, 10]))
print(sn.check([10, 1, 9, 10]))

print(sn.check([6, 1, 10, 6]))
print(sn.check([10, 9, 1, 10]))
print(sn.check([3, 4, 1, 2, 5]))
print(sn.check([10, 1, 9, 2, 10]))
