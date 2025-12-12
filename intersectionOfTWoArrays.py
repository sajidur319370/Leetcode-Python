from typing import List


class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        set_a = set(nums1)
        set_b = set(nums2)
        result = set_a.intersection(set_b)
        return list(result)


sn = Solution()
print(sn.intersection([1, 2, 2, 1], [2, 2]))
