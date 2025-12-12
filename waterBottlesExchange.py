class Solution:
    def numWaterBottles(self, numBottles: int, numExchange: int) -> int:
        sum_drink = 0
        while numBottles >= numExchange:
            sum_drink += numExchange
            numBottles -= (numExchange - 1)
        return sum_drink + numBottles


sn = Solution()
print(sn.numWaterBottles(9, 3))
print(sn.numWaterBottles(15, 4))
