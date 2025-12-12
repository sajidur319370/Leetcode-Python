import random


class RandomizedSet:

    def __init__(self):
        self.d = {}
        self.nums = []

    def insert(self, val: int) -> bool:
        if val in self.d:
            return False
        else:
            self.nums.append(val)
            self.d[val] = len(self.nums) - 1
            return True

    def remove(self, val: int) -> bool:
        if val not in self.d:
            return False
        else:
            current_idx = self.d[val]
            last_element = self.nums[-1]

            self.d[last_element] = current_idx
            self.nums[current_idx] = last_element

            del self.d[val]
            self.nums.pop()

            return True

    def getRandom(self) -> int:
        return random.choice(self.nums)


c = RandomizedSet()
print(c.insert(35))
print(c.insert(44))
print(c.getRandom())
print(c.insert(57))
print(c.getRandom())
print(c.remove(23))
print(c.remove(35))
