import heapq


class SeatManager:

    def __init__(self, n: int):
        self.unres = [i for i in range(1, n + 1)]

    def reserve(self) -> int:
        res = heapq.heappop(self.unres)
        return res

    def unreserve(self, seatNumber: int) -> None:
        heapq.heappush(self.unres, seatNumber)


# Time: O(N)
# Space:O(1)

# Your SeatManager object will be instantiated and called as such:
obj = SeatManager(10)
print(obj.reserve())
print(obj.unreserve(3))
