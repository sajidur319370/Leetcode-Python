from collections import deque


class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        n = len(s)
        q = deque([0])
        farthest = 0
        while q:
            i = q.popleft()
            start = max(i + minJump, farthest + 1)
            for j in range(start, min(i + maxJump + 1, n)):
                if j == n - 1:
                    return True
                if s[j] == "0":
                    q.append(j)
            farthest = i + maxJump
        return False


# Time :O(N)
# Space:O(N)

sn = Solution()
print(sn.canReach(s="011010", minJump=2, maxJump=3))
print(sn.canReach(s="01101110", minJump=2, maxJump=3))
