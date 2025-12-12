from typing import List


class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        cnt = 0

        for k in range(n - 1, 1, -1):
            i, j = 0, k - 1
            while i < j:
                if nums[i] + nums[j] > nums[k]:
                    cnt += (j - i)
                    j -= 1
                else:
                    i += 1
        return cnt


# Time:O(N^2)
# Space:O(1)

sn = Solution()
print(sn.triangleNumber([2, 2, 3, 4]))
print(sn.triangleNumber([4, 2, 3, 4]))
