from collections import defaultdict
from typing import List


class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        dict1 = defaultdict()
        for idx, val in nums1:
            dict1[idx] = val
        for idx, val in nums2:
            if idx in dict1:
                dict1[idx] += val
            else:
                dict1[idx] = val
        sort_dict = sorted(dict1.items(), key=lambda x: x[0])
        res = []
        for idx, value in sort_dict:
            res.append([idx, value])
        return res


sn = Solution()
print(sn.mergeArrays(nums1=[[1, 2], [2, 3], [4, 5]], nums2=[[1, 4], [3, 2], [4, 1]]))
print(sn.mergeArrays(nums1=[[2, 4], [3, 6], [5, 5]], nums2=[[1, 3], [4, 3]]))
