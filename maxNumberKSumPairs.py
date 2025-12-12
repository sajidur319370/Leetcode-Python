from typing import List


class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums.sort()
        left, right = 0, len(nums) - 1
        operations = 0

        while left < right:
            current_sum = nums[left] + nums[right]
            if current_sum == k:
                operations += 1
                left += 1
                right -= 1
            elif current_sum < k:
                left += 1
            else:
                right -= 1

        return operations


# Time: O(N*LogN) (due to sorting).
# Space: O(1) (ignoring sorting overhead).


sn = Solution()
print(sn.maxOperations(nums=[1, 2, 3, 4], k=5))
print(sn.maxOperations(nums=[3, 1, 3, 4, 3], k=6))
