from collections import defaultdict
from typing import List


class DetectSquares:

    def __init__(self):
        self.points_count_map = defaultdict(int)
        self.all_points = []

    def add(self, point: List[int]) -> None:
        self.all_points.append(point)
        self.points_count_map[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        px, py = point
        res = 0
        for x, y in self.all_points:
            if x == px or y == py or abs(px - x) != abs(py - y):
                continue
            res += self.points_count_map[(px, y)] * self.points_count_map[(x, py)]
        return res


# Your DetectSquares object will be instantiated and called as such:
obj = DetectSquares()
obj.add([3, 10])
obj.add([11, 2])
obj.add([3, 2])
print(obj.count([11, 10]))
print(obj.count([14, 8]))
