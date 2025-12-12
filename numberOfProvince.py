from typing import List


class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:

        def dfs(state: int):
            visited[state] = True
            for adjacent_state, connected in enumerate(isConnected[state]):
                if not visited[adjacent_state] and connected:
                    dfs(adjacent_state)

        num_states = len(isConnected)
        visited = [False] * num_states
        province_count = 0
        for i in range(num_states):
            if not visited[i]:
                dfs(i)
                province_count += 1
        return province_count


s = Solution()
print(s.findCircleNum([[1, 1, 0], [1, 1, 0], [0, 0, 1]]))
print(s.findCircleNum([[1, 0, 0], [0, 1, 0], [0, 0, 1]]))
