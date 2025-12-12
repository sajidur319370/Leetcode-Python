from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        i = 1
        j = 1
        count = 1

        while i < n:
            if nums[i - 1] == nums[i]:
                count += 1
            else:
                count = 1
            if count <= 2:
                nums[j] = nums[i]
                j += 1
            i += 1

        print(nums)
        return j


sn = Solution()
print(sn.removeDuplicates([0, 0, 1, 1, 1, 1, 2, 3, 3]))
