from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        check = head
        odd_idx_node = ListNode()
        even_idx_node = ListNode()
        o = odd_idx_node
        e = even_idx_node
        i = 0
        while check:
            temp = check.next
            check.next = None
            if i % 2:
                odd_idx_node.next = check
                odd_idx_node = odd_idx_node.next
            else:
                even_idx_node.next = check
                even_idx_node = even_idx_node.next
            check = temp
            i += 1

        even_idx_node.next = o.next
        return e.next


head = ListNode(15)
head.next = ListNode(21)
head.next.next = ListNode(13)
head.next.next.next = ListNode(42)
head.next.next.next.next = ListNode(15)
head.next.next.next.next.next = ListNode(67)
head.next.next.next.next.next.next = ListNode(27)
head.next.next.next.next.next.next.next = ListNode(18)
head.next.next.next.next.next.next.next.next = ListNode(39)
head.next.next.next.next.next.next.next.next.next = ListNode(10)

sn = Solution()
h = sn.oddEvenList(head)
while h:
    print(h.val)
    h = h.next
