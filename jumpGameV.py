from collections import defaultdict
from typing import List


class Solution:

    def maxJumps(self, arr: List[int], d: int) -> int:
        N = len(arr)
        graph = defaultdict(set)
        memo = {}
        for i in range(N):
            for j in range(i + 1, N):
                if arr[i] > arr[j] and abs(i - j) <= d:
                    graph[i].add(j)
                else:
                    break
            for j in range(i - 1, -1, -1):
                if arr[i] > arr[j] and abs(i - j) <= d:
                    graph[i].add(j)
                else:
                    break

        def dfs(i, N):
            if i == N:
                return 0
            if i in memo:
                return memo[i]
            path = 1
            for j in graph[i]:
                path = max(path, 1 + dfs(j, N))
            memo[i] = path
            return path

        res = 0
        for i in range(N):
            res = max(res, dfs(i, N))
        return res


# Time:O(N*d)
# Space:O(N*d)


sn = Solution()
print(sn.maxJumps(arr=[6, 4, 14, 6, 8, 13, 9, 7, 10, 6, 12], d=2))
print(sn.maxJumps(arr=[7, 6, 5, 4, 3, 2, 1], d=1))
print(sn.maxJumps(arr=[3, 3, 3, 3, 3], d=3))
