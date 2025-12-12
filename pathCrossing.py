class Solution:
    def isPathCrossing(self, path: str) -> bool:
        direction = {
            "N": [0, 1],
            "S": [0, -1],
            "E": [1, 0],
            "W": [-1, 0]
        }
        visited = set()
        x, y = 0, 0
        for c in path:
            visited.add((x, y))
            dx, dy = direction[c]
            x += dx
            y += dy
            if (x, y) in visited:
                return True
        return False


sn = Solution()
print(sn.isPathCrossing("NES"))
print(sn.isPathCrossing("NESEWW"))
