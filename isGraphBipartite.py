from collections import deque
from typing import List


class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        flag = [0] * n

        def bfs(node):
            if flag[node] == 1 or flag[node] == -1:
                return True
            flag[node] = 1
            q = deque([node])
            while q:
                node = q.popleft()
                for nei in graph[node]:
                    if flag[nei] == flag[node]:
                        return False
                    elif not flag[nei]:
                        flag[nei] = -1 * flag[node]
                        q.append(nei)
            return True

        for i in range(n):
            if not bfs(i):
                return False
        return True


sn = Solution()
print(sn.isBipartite([[1, 3], [0, 2], [1, 3], [0, 2]]))
print(sn.isBipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]))
print(sn.isBipartite([[3, 4, 6], [3, 6], [3, 6], [0, 1, 2, 5], [0, 7, 8], [3], [0, 1, 2, 7], [4, 6], [4], []]))
