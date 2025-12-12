from typing import List


class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        remainder = {0: -1}
        total = 0
        for i, num in enumerate(nums):
            total += num
            rem = total % k
            if rem not in remainder:
                remainder[rem] = i
            elif i - remainder[rem] > 1:
                return True

        return False


# Time: O(N)
# Space:O(N)

sn = Solution()
print(sn.checkSubarraySum([2, 3, 1], 3))
