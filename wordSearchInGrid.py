from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        w = len(word)
        if m == 1 and n == 1:
            return board[0][0] == word

        def backtrack(position, index):
            i, j = position
            if index == w:
                return True
            if board[i][j] != word[index]:
                return False
            char = board[i][j]
            board[i][j] = "#"
            for i_off, j_off in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                r, c = i + i_off, j + j_off
                if 0 <= r < m and 0 <= c < n:
                    if backtrack((r, c), index + 1):
                        return True
            board[i][j] = char
            return False

        for i in range(m):
            for j in range(n):
                if backtrack((i, j), 0):
                    return True
        return False


# Time Complexity:O(M∗N∗4*W)

sn = Solution()
print(
    sn.exist(
        [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"
    )
)
