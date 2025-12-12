from typing import List


class Solution:
    def tictactoe(self, moves: List[List[int]]) -> str:
        winnings = [{(0, 0), (0, 1), (0, 2)},
                    {(1, 0), (1, 1), (1, 2)},
                    {(2, 0), (2, 1), (2, 2)},
                    {(0, 0), (1, 0), (2, 0)},
                    {(0, 1), (1, 1), (2, 1)},
                    {(0, 2), (1, 2), (2, 2)},
                    {(0, 0), (1, 1), (2, 2)},
                    {(0, 2), (1, 1), (2, 0)}]
        A, B = set(), set()
        for i in range(len(moves)):
            if not i % 2:
                A.add((moves[i][0], moves[i][1]))
            else:
                B.add((moves[i][0], moves[i][1]))
        for win in winnings:
            if win.issubset(A):
                return "A"
            elif win.issubset(B):
                return "B"
        if len(moves) == 9:
            return "Draw"
        return "Pending"


# Overall Time Complexity: O(m)
# Space Complexity: O(m)

sn = Solution()
print(sn.tictactoe([[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]))
print(sn.tictactoe([[0, 0], [1, 1], [0, 1], [0, 2], [1, 0], [2, 0]]))
print(sn.tictactoe([[0, 0], [1, 1], [2, 0], [1, 0], [1, 2], [2, 1], [0, 1], [0, 2], [2, 2]]))
