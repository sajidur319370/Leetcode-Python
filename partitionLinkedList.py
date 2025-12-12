from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:

        check = head
        lower = ListNode()
        higher = ListNode()
        l = lower
        h = higher
        while check:
            temp = check.next
            check.next = None
            if check.val < x:
                lower.next = check
                lower = lower.next
            else:
                higher.next = check
                higher = higher.next
            check = temp
        lower.next = h.next
        return l.next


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
# print(sn.partition(node, 20))
h = sn.partition(head, 20)
while h:
    print(h.val)
    h = h.next
