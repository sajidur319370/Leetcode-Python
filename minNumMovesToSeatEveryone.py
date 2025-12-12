from typing import List


class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        seats.sort()
        students.sort()
        moves = 0
        for i in range(len(seats)):
            moves += abs(seats[i] - students[i])
        return moves


sn = Solution()
print(sn.minMovesToSeat([3, 1, 5], [2, 7, 4]))
print(sn.minMovesToSeat([4, 1, 5, 9], [1, 3, 2, 6]))
print(sn.minMovesToSeat([2, 2, 6, 6], [1, 3, 2, 6]))
