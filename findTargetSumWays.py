from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        def backtrack(i:int,total:int) -> int:
            if i == len(nums):
                return 1 if total == target else 0
            if (i,total) in dp:
                return dp[(i,total)]

            dp[(i,total)] = backtrack(i+1,total+nums[i])+backtrack(i+1,total-nums[i])

            return dp[(i,total)]
        return backtrack(0,0)

s = Solution()
print(s.findTargetSumWays([1,1,1,1,1],3))
print(s.findTargetSumWays([3,1,1,1,1],3))