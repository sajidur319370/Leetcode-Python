from collections import deque, defaultdict
from typing import List


class Solution:
    def minJumps(self, arr: List[int]) -> int:
        n = len(arr)
        if n == 1: return 0
        d = defaultdict(list)
        for i, val in enumerate(arr):
            d[val].append(i)
        q = deque([0])
        jump = 0
        while q:
            jump += 1
            q_len = len(q)
            for i in range(q_len):
                current_index = q.popleft()
                if current_index - 1 > 0 and arr[current_index - 1] in d:
                    q.append(current_index - 1)
                if current_index + 1 < n and arr[current_index + 1] in d:
                    if current_index + 1 == n - 1:
                        return jump
                    q.append(current_index + 1)
                for j in d[arr[current_index]]:
                    if j == n - 1:
                        return jump
                    if j != current_index:
                        q.append(j)
                del d[arr[current_index]]


# Time Complexity: O(n)
# Space Complexity: O(n)

sn = Solution()
print(sn.minJumps(arr=[100, -23, -23, 404, 100, 23, 23, 23, 3, 404]))
