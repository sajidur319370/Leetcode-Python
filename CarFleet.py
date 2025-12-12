from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stk = []
        pairs = [[p, s] for p, s in zip(position, speed)]

        for p, s in sorted(pairs)[::-1]:
            t = (target - p) / s
            stk.append(t)
            if len(stk) >= 2 and stk[-1] <= stk[-2]:
                stk.pop()

        return len(stk)


# Time:O(N Log N)
# Space: O(N)

sn = Solution()
print(sn.carFleet(target=12, position=[10, 8, 0, 5, 3], speed=[2, 4, 1, 1, 3]))
