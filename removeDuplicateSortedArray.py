from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        i = 1
        j = 1

        while i < n:
            if nums[i - 1] == nums[i]:
                i += 1
            else:
                nums[j] = nums[i]
                i += 1
                j += 1
        print(nums)
        return j


sn = Solution()
print(sn.removeDuplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))
