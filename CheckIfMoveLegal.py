from typing import List


class Solution:
    def checkMove(
            self, board: List[List[str]], rMove: int, cMove: int, color: str
    ) -> bool:
        ROWS = len(board)
        COLS = len(board[0])
        direction = [
            [1, 0],
            [0, 1],
            [-1, 0],
            [0, -1],
            [1, 1],
            [-1, -1],
            [-1, 1],
            [1, -1],
        ]
        board[rMove][cMove] = color

        def isLegal(row, col, color, dir):
            r, c = dir
            row += r
            col += c
            length = 1
            while 0 <= row < ROWS and 0 <= col < COLS:
                length += 1
                if board[row][col] == ".":
                    return False
                if board[row][col] == color:
                    return length >= 3
                row += r
                col += c
            return False

        for d in direction:
            if isLegal(rMove, cMove, color, d):
                return True
        return False


# Time Complexity: O(max(R, C)) = O(max(8, 8)) = O(8) = O(1)
# Space Complexity: O(1)

sn = Solution()
print(sn.checkMove(board=[[".", ".", ".", "B", ".", ".", ".", "."], [".", ".", ".", "W", ".", ".", ".", "."],
                          [".", ".", ".", "W", ".", ".", ".", "."], [".", ".", ".", "W", ".", ".", ".", "."],
                          ["W", "B", "B", ".", "W", "W", "W", "B"], [".", ".", ".", "B", ".", ".", ".", "."],
                          [".", ".", ".", "B", ".", ".", ".", "."], [".", ".", ".", "W", ".", ".", ".", "."]], rMove=4,
                   cMove=3, color="B"))

print(sn.checkMove([[".", ".", "W", ".", "B", "W", "W", "B"], ["B", "W", ".", "W", ".", "W", "B", "B"],
                    [".", "W", "B", "W", "W", ".", "W", "W"], ["W", "W", ".", "W", ".", ".", "B", "B"],
                    ["B", "W", "B", "B", "W", "W", "B", "."], ["W", ".", "W", ".", ".", "B", "W", "W"],
                    ["B", ".", "B", "B", ".", ".", "B", "B"], [".", "W", ".", "W", ".", "W", ".", "W"]], 5, 4, "W"))
