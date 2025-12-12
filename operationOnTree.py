from collections import defaultdict, deque
from typing import List


class LockingTree:

    def __init__(self, parent: List[int]):
        self.parent = parent
        self.size = len(self.parent)
        self.locked = [None] * self.size
        self.children = defaultdict(list)
        for i in range(1, self.size):
            self.children[self.parent[i]].append(i)

    def lock(self, num: int, user: int) -> bool:
        if not self.locked[num]:
            self.locked[num] = user
            return True
        return False

    def unlock(self, num: int, user: int) -> bool:
        if self.locked[num] == user:
            self.locked[num] = None
            return True
        return False

    def upgrade(self, num: int, user: int) -> bool:
        ancestor = num
        while ancestor != -1:
            if self.locked[ancestor]:
                return False
            ancestor = self.parent[ancestor]
        q = deque([num])
        lock_count = 0
        while q:
            descendant = q.popleft()
            if self.locked[descendant]:
                self.locked[descendant] = None
                lock_count += 1
            q.extend(self.children[descendant])
        if lock_count > 0:
            self.locked[num] = user
            return True
        else:
            return False


# Your LockingTree object will be instantiated and called as such:
parent = [-1, 0, 0, 1, 1, 2, 2]
lt = LockingTree(parent)
print(lt.children)
print(lt.lock(2, 2))
print(lt.unlock(2, 3))
print(lt.unlock(2, 2))
print(lt.lock(4, 5))
print(lt.upgrade(0, 1))
print(lt.lock(0, 1))
