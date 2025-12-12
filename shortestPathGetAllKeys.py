from collections import deque
from typing import List


class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:
        m = len(grid)
        n = len(grid[0])
        all_keys = 0
        start = None
        # Step 1: find start position and all keys
        for r in range(m):
            for c in range(n):
                if grid[r][c] == "@":
                    start = (r, c)
                elif "a" <= grid[r][c] <= "f":
                    all_keys = all_keys | (1 << (ord(grid[r][c]) - ord("a")))

        visited = {(start[0], start[1], 0)}  # row,column, keys
        q = deque([(start[0], start[1], 0, 0)])  # row,column, keys,steps
        direction = [(0, 1), (0, -1), (-1, 0), (1, 0)]

        while q:
            r, c, keys, steps = q.popleft()
            # Step 2: check if we collected all keys
            if keys == all_keys:
                return steps
            # Step 3: move in 4 directions
            for dr, dc in direction:
                if 0 <= dr + r < m and 0 <= dc + c < n:
                    cell = grid[dr + r][dc + c]
                    new_keys = keys
                    if cell == "#":
                        continue  # wall, skip
                    if "a" <= cell <= "f":
                        new_keys = new_keys | (1 << (ord(cell) - ord("a")))  # collect key
                    if "A" <= cell <= "F":
                        if not (keys & (1 << (ord(cell) - ord("A")))):
                            continue  # don't have key, skip
                    if (dr + r, dc + c, new_keys) not in visited:
                        visited.add((dr + r, dc + c, new_keys))
                        q.append((dr + r, dc + c, new_keys, steps + 1))
        return -1


# Time:O(M*N*2^K)
# Space:O(M*N*2^K)


sn = Solution()
print(sn.shortestPathAllKeys(["@.a..", "###.#", "b.A.B"]))  # Output: 8
print(sn.shortestPathAllKeys(["@..aA", "..B#.", "....b"]))  # Output: 6
print(sn.shortestPathAllKeys(["@Aa"]))  # Output: -1
