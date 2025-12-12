from typing import List


class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        maxTriplet, maxElement, maxDiff = 0, 0, 0
        for num in nums:
            maxTriplet = max(maxTriplet, maxDiff * num)
            maxDiff = max(maxDiff, maxElement - num)
            maxElement = max(maxElement, num)
        return maxTriplet


sn = Solution()
print(sn.maximumTripletValue([12, 6, 1, 2, 7]))
