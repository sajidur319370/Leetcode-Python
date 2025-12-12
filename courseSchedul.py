from collections import defaultdict
from typing import List


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        order = []
        graph = defaultdict(list)
        for a, b in prerequisites:
            graph[a].append(b)
        VISITED, VISITING, UNVISITED = 1, 2, 3
        states = [UNVISITED] * numCourses

        # True if no cycle , False if cycle
        def dfs(i):
            if states[i] == VISITING:
                return False
            elif states[i] == VISITED:
                return True
            states[i] = VISITING
            for nei in graph[i]:
                if not dfs(nei):
                    return False
            states[i] = VISITED
            order.append(i)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []

        return order


# Time: O(n)

sn = Solution()
print(sn.findOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
