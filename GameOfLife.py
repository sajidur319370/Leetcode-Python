from typing import List


class Solution:
    def sumOfEightNeighbor(self, i, j, matrix):
        sum = 0
        m = len(matrix)
        n = len(matrix[0])
        eight = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, -1), (-1, 1), (1, -1)]
        for di, dj in eight:
            if 0 <= i + di < m and 0 <= j + dj < n:
                sum += matrix[i + di][j + dj]
        return sum

    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        d = {}
        m = len(board)
        n = len(board[0])
        for i in range(m):
            for j in range(n):
                s = self.sumOfEightNeighbor(i, j, board)
                if board[i][j] == 1:
                    if s < 2 or s > 3:
                        d[(i, j)] = 0
                else:
                    if s == 3:
                        d[(i, j)] = 1
        for key, value in d.items():
            print(key, value)
            i, j = key
            board[i][j] = value

        return board


sn = Solution()
print(sn.gameOfLife([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]))
print(sn.gameOfLife([[1, 1], [1, 0]]))
