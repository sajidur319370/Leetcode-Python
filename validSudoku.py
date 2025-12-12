from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Validate 9 Rows
        for i in range(9):
            s = set()
            for j in range(9):
                digit = board[i][j]
                if digit in s:
                    return False
                elif digit != ".":
                    s.add(digit)
        # Validate 9 Cols
        for i in range(9):
            s = set()
            for j in range(9):
                digit = board[j][i]
                if digit in s:
                    return False
                elif digit != ".":
                    s.add(digit)

        # Validate 3*3 boxes
        boxes = [(0, 0), (0, 3), (0, 6), (3, 0), (3, 3), (3, 6), (6, 0), (6, 3), (6, 6)]
        for i, j in boxes:
            s = set()
            for p in range(i, i + 3):
                for q in range(j, j + 3):
                    digit = board[p][q]
                    if digit in s:
                        return False
                    elif digit != ".":
                        s.add(digit)
        return True

    # Time:O(N*2)
    # Space(N)


sn = Solution()
print(
    sn.isValidSudoku(
        [
            ["5", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
    )
)

print(
    sn.isValidSudoku(
        [
            ["8", "3", ".", ".", "7", ".", ".", ".", "."],
            ["6", ".", ".", "1", "9", "5", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", "6", "."],
            ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
            ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", "6", ".", ".", ".", ".", "2", "8", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "5"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
    )
)
