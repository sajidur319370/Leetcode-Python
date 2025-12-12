import heapq


class SmallestInfiniteSet:

    def __init__(self):
        self.min_pq = []
        self.nums_added = set()
        self.cur_smallest = 1

    def popSmallest(self) -> int:

        if self.min_pq:
            smallest = heapq.heappop(self.min_pq)
            self.nums_added.remove(smallest)
            return smallest
        smallest = self.cur_smallest
        self.cur_smallest += 1
        return smallest

    def addBack(self, num: int) -> None:
        if num < self.cur_smallest and num not in self.nums_added:
            heapq.heappush(self.min_pq, num)
            self.nums_added.add(num)


# Time:O(Q*logM)
# Space:O(M)

obj = SmallestInfiniteSet()
obj.addBack(2)  # Add 2 back
print(obj.popSmallest())  # 1
print(obj.popSmallest())  # 2
print(obj.popSmallest())  # 3
obj.addBack(1)  # Add 1 back
print(obj.popSmallest())  # 1
print(obj.popSmallest())  # 4
print(obj.popSmallest())  # 5
