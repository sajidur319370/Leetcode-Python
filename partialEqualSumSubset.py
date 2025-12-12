from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        target = sum(nums) // 2
        dp = set()
        dp.add(0)
        for i in range(len(nums) - 1, -1, -1):
            nextDp = set()
            for num in dp:
                if num + nums[i] == target:
                    return True
                nextDp.add(num + nums[i])
                nextDp.add(num)
            dp = nextDp
        return True if target in dp else False


s = Solution()
print(s.canPartition([2, 3, 4, 5]))
print(s.canPartition([1, 2, 3, 5, 9]))
