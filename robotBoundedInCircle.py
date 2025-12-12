class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        direction = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0
        x = 0
        y = 0

        for c in instructions:
            if c == "L":
                d = (d - 1) % 4
            elif c == "R":
                d = (d + 1) % 4
            else:
                dx, dy = direction[d]
                x = x + dx
                y = y + dy
        return (x == 0 and y == 0) or d != 0


# Time: O(n)
# Space: O(1)

sn = Solution()
print(sn.isRobotBounded("GGLLGG"))
print(sn.isRobotBounded("GG"))
print(sn.isRobotBounded("GL"))
