from collections import deque
from typing import List


class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        std_dq = students
        snd_dq = deque(sandwiches)

        while snd_dq:
            top = snd_dq.popleft()
            if top in std_dq:
                std_dq.remove(top)
            else:
                break

        return len(std_dq)


sn = Solution()
print(sn.countStudents([1, 1, 0, 0], [0, 1, 0, 1]))
print(sn.countStudents([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]))
