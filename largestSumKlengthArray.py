from typing import List


class Solution:
    def maxSubsequence(self, nums: List[int], k: int) -> List[int]:
        indices = list(range(len(nums)))

        indices.sort(key=lambda i: nums[i])
        k_largest_indices = indices[-k:]
        sorted_largest_indices = sorted(k_largest_indices)
        largest_array = [nums[i] for i in sorted_largest_indices]
        return largest_array


sn = Solution()
print(sn.maxSubsequence([3, 4, 7, 3, 8, 5, 9], 4))
