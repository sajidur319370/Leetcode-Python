class Solution:
    def judgeCircle(self, moves: str) -> bool:
        direction_map = {
            "U": 1,
            "D": -1,
            "R": 1,
            "L": -1
        }
        dx, dy = 0, 0
        for d in moves:
            if d in ["L", "R"]:
                dx += direction_map[d]
            if d in ["U", "D"]:
                dy += direction_map[d]
        return dx == 0 and dy == 0


# Time: O(n)
# Space: O(1)

sn = Solution()
print(sn.judgeCircle(moves="UD"))
print(sn.judgeCircle(moves="LL"))
