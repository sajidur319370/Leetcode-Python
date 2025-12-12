from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        res = nums[0]
        currentMax , currentMin = 1,1

        for i in nums:
            if i == 0:
                currentMax, currentMin = 1,1
                continue

            tempMax = currentMax*i
            tempMin = currentMin*i
            currentMax = max(tempMax,tempMin,i)
            currentMin = min(tempMax,tempMin,i)

            res = max(res,currentMax)
        return res


s = Solution()
print(s.maxProduct([1,2,-3,4,0,-5]))
print(s.maxProduct([-2,0,-1]))
print(s.maxProduct([-2]))