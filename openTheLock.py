from collections import deque
from typing import List


class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if "0000" in deadends:
            return -1

        def children(lock):
            res = []
            for i in range(4):
                digit = str((int(lock[i]) + 1) % 10)
                res.append(lock[:i] + digit + lock[i + 1:])
                digit = str((int(lock[i]) - 1 + 10) % 10)
                res.append(lock[:i] + digit + lock[i + 1:])
            return res

        q = deque()
        q.append(['0000', 0])  # [lock,moves]
        visit = set(deadends)

        while q:
            lock, moves = q.popleft()
            if lock == target:
                return moves
            for child in children(lock):
                if child not in visit:
                    visit.add(child)
                    q.append([child, moves + 1])
        return -1


sn = Solution()
print(sn.openLock(["8888"], "0009"))
print(sn.openLock(["0201", "0101", "0102", "1212", "2002"], "0202"))
print(sn.openLock(["8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"], "8888"))
print(sn.openLock(["8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"], "6666"))
