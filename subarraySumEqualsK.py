from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = {0: 1}
        cur_sum = 0
        res = 0
        for n in nums:
            cur_sum += n
            dif = cur_sum - k
            res += prefix_sum.get(dif, 0)
            prefix_sum[cur_sum] = 1 + prefix_sum.get(cur_sum, 0)
        return res


# Time Complexity: O(N)
# Space Complexity: O(N)


sn = Solution()
print(sn.subarraySum([1, 1, 1], 2))
print(sn.subarraySum([1, 2, 3], 3))
