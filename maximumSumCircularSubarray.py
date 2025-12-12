from typing import List


class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        max_dp = [0] * n
        min_dp = [0] * n
        max_dp[0] = nums[0]  # maximum Subarray sum
        min_dp[0] = nums[0]  # minimum Subarray sum
        for i in range(1, n):
            max_dp[i] = max(nums[i], nums[i] + max_dp[i - 1])
            min_dp[i] = min(nums[i], nums[i] + min_dp[i - 1])
        max_sum = max(max_dp)
        min_sum = min(min_dp)
        return max(max_sum, sum(nums) - min_sum) if max_sum > 0 else max_sum


# Time Complexity:O(N)
# Space Complexity:O(N)


sn = Solution()
print(sn.maxSubarraySumCircular([1, -2, 3, -2]))
print(sn.maxSubarraySumCircular([5, -3, 5]))
print(sn.maxSubarraySumCircular([-3, -2, -3]))
