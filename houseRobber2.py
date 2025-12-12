from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def robSub(self,arr):
            prev, current = 0, 0
            for value in arr:
                temp = max(current,prev+value)
                prev =current
                current = temp
            return current
        return max(robSub(nums[1:]),robSub(nums[:-1]))




s = Solution()
print(s.rob([1,2,3,1]))
print(s.rob([1,3,1]))
print(s.rob([1,2,3]))