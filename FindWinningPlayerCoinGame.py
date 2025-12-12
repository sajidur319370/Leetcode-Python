class Solution:
    def winningPlayer(self, x: int, y: int) -> str:

        if min(x, y // 4) % 2:
            return "Alice"
        else:
            return "Bob"


sn = Solution()
print(sn.winningPlayer(4, 11))
print(sn.winningPlayer(4, 7))
print(sn.winningPlayer(4, 12))
