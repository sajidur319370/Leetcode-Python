from typing import List


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        res_idx = 0
        total_gas = 0
        for i in range(len(gas)):
            total_gas += (gas[i] - cost[i])
            if total_gas < 0:
                res_idx = i + 1
                total_gas = 0
        return res_idx


# Time:O(N)
# Space:O(1)

sn = Solution()
print(sn.canCompleteCircuit(gas=[1, 2, 3, 4, 5], cost=[3, 4, 5, 1, 2]))
print(sn.canCompleteCircuit(gas=[2, 3, 4], cost=[3, 4, 3]))
