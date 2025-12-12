import heapq
from typing import List


class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        for i, t in enumerate(tasks):
            t.append(i)
        tasks.sort(key=lambda t: t[0])
        minHeap = []
        res = []
        i = 0
        time = tasks[0][0]
        while minHeap or i < len(tasks):
            while i < len(tasks) and time >= tasks[i][0]:
                heapq.heappush(minHeap, [tasks[i][1], tasks[i][2]])
                i += 1
            if not minHeap:
                time = tasks[i][0]
            else:
                processTime, index = heapq.heappop(minHeap)
                time += processTime
                res.append(index)
        return res


# Time: O(n log n)
# Space O(n)

sn = Solution()
print(sn.getOrder(tasks=[[1, 2], [2, 4], [3, 2], [4, 1]]))
print(sn.getOrder(tasks=[[7, 10], [7, 12], [7, 5], [7, 4], [7, 2]]))
