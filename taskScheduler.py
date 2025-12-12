from collections import Counter, deque
import heapq
from typing import List


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        max_pq = [-c for c in count.values()]
        heapq.heapify(max_pq)
        time = 0
        q = deque()
        while max_pq or q:
            time += 1
            if max_pq:
                c = 1 + heapq.heappop(max_pq)
                if c != 0:
                    q.append([c, time + n])
            if q and q[0][1] == time:
                heapq.heappush(max_pq, q.popleft()[0])
        return time


s = Solution()
print(s.leastInterval(["A", "A", "A", "B", "B", "B"], 3))
