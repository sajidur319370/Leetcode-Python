from collections import defaultdict


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.freq = 1
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = Node(0, 0)  # dummy head
        self.tail = Node(0, 0)  # dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add_node_right(self, node):
        node.prev = self.tail.prev
        node.next = self.tail
        node.prev.next = node
        self.tail.prev = node
        self.size += 1

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def remove_left_node(self):
        if self.size == 0:
            return None
        node = self.head.next
        self.remove_node(node)
        return node


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.min_freq = 0
        self.key_node = {}  # key -> Node
        self.freq_list = defaultdict(DoublyLinkedList)  # freq -> List

    def _update(self, node):
        self.freq_list[node.freq].remove_node(node)
        if node.freq == self.min_freq and self.freq_list[node.freq].size == 0:
            self.min_freq += 1
        node.freq += 1
        self.freq_list[node.freq].add_node_right(node)

    def get(self, key: int) -> int:
        if key not in self.key_node:
            return -1
        node = self.key_node[key]
        self._update(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.key_node:
            node = self.key_node[key]
            node.value = value
            self._update(node)
            return

        if self.size == self.capacity:
            # Evict LFU + LRU node
            lfu_list = self.freq_list[self.min_freq]
            removed = lfu_list.remove_left_node()
            if removed:
                del self.key_node[removed.key]
                self.size -= 1

        new_node = Node(key, value)
        self.key_node[key] = new_node
        self.freq_list[1].add_node_right(new_node)
        self.min_freq = 1
        self.size += 1


# Time:O(1)
# Space:O(N)

lfu = LFUCache(2)
print(lfu.put(1, 1))  # cache=[1,_], cnt(1)=1
print(lfu.put(2, 2))  # cache=[2,1], cnt(2)=1, cnt(1)=1
print(lfu.get(1))  # return 1 cache=[1,2], cnt(2)=1, cnt(1)=2
print(lfu.put(3, 3))  # 2 is the LFU key because cnt(2)=1 is the smallest, invalidate 2. cache=[3,1], cnt(3)=1, cnt(1)=2
print(lfu.get(2))  # return -1 (not found)
print(lfu.get(3))  # return 3 cache=[3,1], cnt(3)=2, cnt(1)=2
print(lfu.put(4, 4))  # Both 1 and 3 have the same cnt, but 1 is LRU, invalidate 1. cache=[4,3], cnt(4)=1, cnt(3)=2
print(lfu.get(1))  # return -1 (not found)
print(lfu.get(3))  # return 3 cache=[3,4], cnt(4)=1, cnt(3)=3
print(lfu.get(4))  # return 4 cache=[4,3], cnt(4)=2, cnt(3)=3
