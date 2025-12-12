from collections import defaultdict, deque
from typing import List


class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        manager_list = defaultdict(list)
        for emp in range(n):
            mgr_of_emp = manager[emp]
            manager_list[mgr_of_emp].append(emp)
        q = deque([(headID, 0)])
        res = 0
        while q:
            mgr_id, time = q.popleft()
            res = max(res, time)
            for emp_id in manager_list[mgr_id]:
                q.append((emp_id, time + informTime[mgr_id]))

        return res


sn = Solution()
print(sn.numOfMinutes(6, 2, [2, 2, -1, 2, 2, 2], [0, 0, 1, 0, 0, 0]))
print(sn.numOfMinutes(15, 0, [-1, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6],
                      [1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]))
