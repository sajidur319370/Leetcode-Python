import heapq
from typing import List


class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        avail = [(servers[i], i) for i in range(len(servers))]
        heapq.heapify(avail)
        unavail = []
        res = []
        t = 0
        for i in range(len(tasks)):
            t = max(t, i)
            if len(avail) == 0:
                t = unavail[0][0]
            while unavail and t >= unavail[0][0]:
                timefree, weight, index = heapq.heappop(unavail)
                heapq.heappush(avail, (weight, index))
            weight, index = heapq.heappop(avail)
            res.append(index)
            heapq.heappush(unavail, (t + tasks[i], weight, index))
        return res


# Time Complexity: O(m log n)
# Space Complexity: O(n + m)

sn = Solution()
print(sn.assignTasks(servers=[3, 3, 2], tasks=[1, 2, 3, 2, 1, 2]))
print(sn.assignTasks(servers=[5, 1, 4, 3, 2], tasks=[2, 1, 2, 4, 5, 2, 1]))
