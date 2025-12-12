from collections import defaultdict
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = prerequisites
        g = defaultdict(list)
        for course, pre in courses:
            g[course].append(pre)

        UNVISITED = 0
        VISITING = 1
        VISITED = 2
        states = [UNVISITED] * numCourses

        def dfs(course):
            state = states[course]
            if state == VISITED:
                return True
            elif state == VISITING:
                return False
            states[course] = VISITING
            for pre in g[course]:
                if not dfs(pre):
                    return False
            states[course] = VISITED
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True


s = Solution()

print(s.canFinish(2, [[1, 0], [0, 1]]))
print(s.canFinish(4, [[1, 0], [1, 2], [2, 3]]))
print(s.canFinish(4, [[1, 0], [1, 2], [2, 3], [3, 1]]))
