from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        n = len(nums)
        L = 0
        nums_zero = 0
        count = 0
        max_count = 0
        for R in range(n):
            if nums[R] == 0:
                nums_zero += 1
            while nums_zero > k:
                if nums[L] == 0:
                    nums_zero -= 1
                L += 1
            count = R - L + 1
            max_count = max(count, max_count)

        return max_count


sn = Solution()
print(sn.longestOnes([1, 1, 1, 0, 0, 0, 1, 1, 1, 1], 2))
