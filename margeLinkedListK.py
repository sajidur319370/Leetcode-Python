# Definition for singly-linked list.
import heapq


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


from typing import List, Optional


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        dummy = ListNode()
        current = dummy
        while heap:
            val, i, node = heapq.heappop(heap)
            current.next = node
            current = node
            node = node.next
            if node:
                heapq.heappush(heap, (node.val, i, node))
        return dummy.next


a = ListNode(1)
b = ListNode(4)
c = ListNode(5)
a.next = b
b.next = c
x = ListNode(1)
y = ListNode(3)
z = ListNode(4)
x.next = y
y.next = z
p = ListNode(2)
q = ListNode(6)
p.next = q

sn = Solution()
print(sn.mergeKLists([a, x, p]))
