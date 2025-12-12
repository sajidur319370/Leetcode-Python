from typing import List


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> List[List[int]]:
        """
        Do not return anything, modify matrix in-place instead.
        """
        d = set()
        m = len(matrix)
        n = len(matrix[0])
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    d.add((i, j))
        print(d)
        for r, c in d:
            for x in range(m):
                matrix[x][c] = 0
            for y in range(n):
                matrix[r][y] = 0
        return matrix


sn = Solution()
print(sn.setZeroes([[1, 1, 1], [1, 0, 1], [1, 1, 1]]))
print(sn.setZeroes([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]))
