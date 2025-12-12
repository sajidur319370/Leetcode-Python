from typing import List


class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])
        position = {}
        for i in range(m):
            for j in range(n):
                position[matrix[i][j]] = (i, j)
        print(position)
        lucky = []

        for i in range(m):
            arr = sorted(matrix[i])
            x, y = position[arr[0]]
            column_max = 0
            for j in range(m):
                column_max = max(column_max, matrix[j][y])
            if matrix[x][y] == column_max:
                lucky.append(matrix[x][y])
        return lucky


sn = Solution()
print(sn.luckyNumbers([[3, 7, 8], [9, 11, 13], [15, 16, 17]]))
print(sn.luckyNumbers([[3, 6], [7, 1], [5, 2], [4, 8]]))
print(sn.luckyNumbers([[7, 8], [1, 2]]))
print(sn.luckyNumbers([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]))
