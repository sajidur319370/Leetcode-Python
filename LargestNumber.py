from functools import cmp_to_key
from typing import List


class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        for i, num in enumerate(nums):
            nums[i] = str(num)

        def compare(a, b):
            if a + b > b + a:
                return -1
            else:
                return 1

        new_nums = sorted(nums, key=cmp_to_key(compare))
        return str(int(''.join(new_nums)))


# Time: O(n log n * k)
# Space: O(n * k)

sn = Solution()
print(sn.largestNumber([1, 2, 3, 4, 5, 6, 7, 8, 9]))
