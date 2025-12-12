from typing import List


class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        res = []
        nums.sort()
        l = 0
        r = len(nums) - 1

        while len(res) != len(nums):
            res.append(nums[l])
            l += 1
            if l <= r:
                res.append(nums[r])
                r -= 1
        return res


# Time:O(N)
# Space: O(N)

sn = Solution()
print(sn.rearrangeArray([1, 2, 3, 4, 5]))
