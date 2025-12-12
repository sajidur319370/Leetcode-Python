from typing import List


class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:

        i = 0
        ans = []
        while i < len(nums):
            start = nums[i]
            while i < len(nums) - 1 and nums[i] + 1 == nums[i + 1]:
                i += 1

            if start != nums[i]:
                ans.append(str(start) + "->" + str(nums[i]))
            else:
                ans.append(str(start))

            i += 1
        return ans


s = Solution()
print(s.summaryRanges([0, 1, 2, 4, 5, 6, 8, 9]))
