from typing import List


class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        first = float('inf')
        second = float('inf')

        for num in nums:
            if num <= first:
                first = num  # smallest so far
            elif num <= second:
                second = num  # second smallest
            else:
                # num is greater than first and second
                return True
        return False


sn = Solution()
print(sn.increasingTriplet([1, 2, 3, 4, 5]))
print(sn.increasingTriplet([5, 4, 3, 2, 1]))
print(sn.increasingTriplet([2, 1, 5, 0, 4, 6]))
