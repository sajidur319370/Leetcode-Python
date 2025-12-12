from collections import deque
from typing import List


class Solution:
    def canReach(self, arr: List[int], start: int) -> bool:
        q = deque([start])
        while q:
            current_index = q.popleft()
            if arr[current_index] == 0:
                return True
            jump_distance = arr[current_index]
            arr[current_index] = -1
            if current_index + jump_distance < len(arr) and arr[current_index + jump_distance] >= 0:
                q.append(current_index + jump_distance)
            if current_index - jump_distance >= 0 and arr[current_index - jump_distance] >= 0:
                q.append(current_index - jump_distance)
        return False


sn = Solution()
print(sn.canReach(arr=[4, 2, 3, 0, 3, 1, 2], start=5))
print(sn.canReach(arr=[3, 0, 2, 1, 2], start=2))
