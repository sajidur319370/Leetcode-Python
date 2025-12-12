from typing import List


class OrderedStream:

    def __init__(self, n: int):
        self.stream = [None] * (n + 1)
        self.idx = 1

    def insert(self, idKey: int, value: str) -> List[str]:
        self.stream[idKey] = value
        chunk = []
        while self.idx < len(self.stream) and self.stream[self.idx]:
            chunk.append(self.stream[self.idx])
            self.idx += 1
        return chunk


# Your OrderedStream object will be instantiated and called as such:
obj = OrderedStream(5)
param_1 = obj.insert(3, "ccccc")
param_2 = obj.insert(1, "aaaaa")
param_3 = obj.insert(2, "bbbbb")
param_4 = obj.insert(5, "eeeee")
param_5 = obj.insert(4, "ddddd")

print(param_1)
print(param_2)
print(param_3)
print(param_4)
print(param_5)
