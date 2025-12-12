from collections import deque
from typing import List


class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        n = len(rooms)
        visited = [False] * n
        q = deque([key for key in rooms[0]])
        visited[0] = True
        while q:
            key = q.popleft()
            if not visited[key]:
                visited[key] = True
                q.extend(rooms[key])
        return all(visited)


sn = Solution()
print(sn.canVisitAllRooms([[1], [2], [3], []]))
print(sn.canVisitAllRooms([[1, 3], [3, 0, 1], [2], [0]]))
