from typing import List


class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        if k == 1:  # If we only pick 1 student, difference is 0
            return 0

        nums.sort()
        min_diff = float('inf')

        for i in range(len(nums) - k + 1):
            diff = nums[i + k - 1] - nums[i]
            min_diff = min(min_diff, diff)

        return min_diff


# Time: O(n log n)
# Space: O(1)

sn = Solution()
print(sn.minimumDifference(nums=[9, 4, 1, 7], k=2))
