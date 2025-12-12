from typing import List


class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total_length = sum(matchsticks)
        side_length = total_length // 4
        if side_length != (total_length / 4):
            return False
        side = [0] * 4
        matchsticks.sort(reverse=True)

        def backtrack(i):
            if i == len(matchsticks):
                return True
            for j in range(4):
                if side[j] + matchsticks[i] <= side_length:
                    side[j] += matchsticks[i]
                    if backtrack(i + 1):
                        return True
                    side[j] -= matchsticks[i]
            return False

        return backtrack(0)


# Time:O(4^N)
# Space:O(N)

sn = Solution()
print(sn.makesquare([1, 1, 2, 2, 2]))
print(sn.makesquare([3, 3, 3, 3, 4]))
