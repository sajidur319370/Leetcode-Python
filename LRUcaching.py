class ListNode:
    def __init__(self, key=-1, val=-1, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next


class LRUCache:
    # Last Used First out
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.d = {}
        self.left = ListNode()
        self.right = ListNode()
        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:
        if key not in self.d:
            return -1
        node = self.d[key]
        # delete node
        self.remove(node)
        # add the node right end
        self.add(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.d:
            old_node = self.d[key]
            # just remove the node not key,
            # since same key will be used for adding again in right end
            self.remove(old_node)

        node = ListNode(key=key, val=value)
        self.d[key] = node
        # add the node right end
        self.add(node)
        if len(self.d) > self.capacity:
            # Delete least recently used node
            node_to_delete = self.left.next
            self.remove(node_to_delete)
            del self.d[node_to_delete.key]

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add(self, node):
        node.prev = self.right.prev
        self.right.prev.next = node
        node.next = self.right
        self.right.prev = node


lc = LRUCache(2)
print(lc.put(1, 1))
print(lc.put(2, 2))  # cache is {1=1, 2=2}
print(lc.get(1))  # return 1
print(lc.put(3, 3))  # LRU key was 2, evicts key 2, cache is {1=1, 3=3}
print(lc.get(2))  # returns -1 (not found)
print(lc.put(4, 4))  # LRU key was 1, evicts key 1, cache is {4=4, 3=3}
print(lc.get(1))  # return -1 (not found)
print(lc.get(3))  # return 3
print(lc.get(4))  # return 4
