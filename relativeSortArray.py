from typing import List, Counter


class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        cnt_arr1 = Counter(arr1)
        res = []
        for num in arr2:
            res += [num] * cnt_arr1[num]
            del cnt_arr1[num]
        extra_elm = sorted(list(cnt_arr1.elements()))
        return res + extra_elm


sn = Solution()
print(sn.relativeSortArray([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]))
