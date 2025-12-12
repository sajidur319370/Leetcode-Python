import heapq
from typing import List


class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        if not nums1 or not nums2:
            return []
        res = []
        q = []
        for i in range(min(k, len(nums1))):
            # push k pair sum from nums1[0]+nums2[0].....nums[k]+num2[0]
            heapq.heappush(q, (nums1[i] + nums2[0], i, 0))
        while len(res) < k:
            total, i, j = heapq.heappop(q)
            u = nums1[i]
            v = nums2[j]
            res.append([u, v])
            if j + 1 < len(nums2):
                # push from nums[i]+ nums2[0]....nums[i]+nums[n]
                heapq.heappush(q, (nums1[i] + nums2[j + 1], i, j + 1))
        return res


# Time: O(k log min(n1, k))
# Space: O(min(n1, k))

sn = Solution()
print(sn.kSmallestPairs([1, 7, 11], nums2=[2, 4, 6], k=3))
print(sn.kSmallestPairs(nums1=[1, 1, 2], nums2=[1, 2, 3], k=2))
