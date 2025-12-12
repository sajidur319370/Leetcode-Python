from typing import List


class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int | float:
        ratio_index_map = {}
        res = 0
        for w, h in rectangles:
            ratio = float(w / h)
            if ratio in ratio_index_map:
                ratio_index_map[ratio] += 1
            else:
                ratio_index_map[ratio] = 1
        for key, val in ratio_index_map.items():
            if val >= 2:
                res += int((val * (val - 1)) / 2)

        return res


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.interchangeableRectangles([[4, 8], [3, 6], [10, 20], [15, 30]]))
print(sn.interchangeableRectangles([[4, 5], [7, 8]]))
print(sn.interchangeableRectangles([[1, 7], [2, 8], [8, 8], [2, 5], [2, 8], [7, 4]]))
print(sn.interchangeableRectangles([[4, 2], [1, 3], [4, 1], [4, 2], [2, 4], [1, 1], [1, 1]]))
