from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        t = m * n
        L = 0
        R = t - 1
        while L <= R:
            middle = (L + R) // 2
            i = middle // n
            j = middle % n
            mid_element = matrix[i][j]
            if mid_element < target:
                L = middle + 1
            elif mid_element > target:
                R = middle - 1
            else:
                return True
        return False


s = Solution()
print(s.searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3))
print(s.searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13))
