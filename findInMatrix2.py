from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        min_len = min(m, n)
        i = 0
        while i < min_len:
            low_c = i
            high_c = n - 1
            while low_c <= high_c:
                mid_c = low_c + (high_c - low_c) // 2
                if matrix[i][mid_c] == target:
                    return True
                elif matrix[i][mid_c] < target:
                    low_c = mid_c + 1
                else:
                    high_c = mid_c - 1

            low_r = i
            high_r = m - 1
            while low_r <= high_r:
                mid_r = low_r + (high_r - low_r) // 2
                if matrix[mid_r][i] == target:
                    return True
                elif matrix[mid_r][i] < target:
                    low_r = mid_r + 1
                else:
                    high_r = mid_r - 1
            i += 1
        return False


sn = Solution()
print(sn.searchMatrix(
    matrix=[[1, 4, 7, 11, 15],
            [2, 5, 8, 12, 19],
            [3, 6, 9, 16, 22],
            [10, 13, 14, 17, 24],
            [18, 21, 23, 26, 30],
            [31, 31, 33, 34, 35]], target=16))
