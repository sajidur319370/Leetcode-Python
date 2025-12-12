from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        check = head
        l = k
        while l != 1 and check:
            check = check.next
            l -= 1
        if not check or l != 1:
            return head

        old = head
        prev = None
        m = k
        while m != 0:
            temp = old.next
            old.next = prev
            prev = old
            old = temp
            m -= 1
        head.next = self.reverseKGroup(old, k)
        return prev


head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)
head.next.next.next.next.next = ListNode(6)
head.next.next.next.next.next.next = ListNode(7)
head.next.next.next.next.next.next.next = ListNode(8)
head.next.next.next.next.next.next.next.next = ListNode(9)
# node.next.next.next.next.next.next.next.next = ListNode(10)

sn = Solution()
p = sn.reverseKGroup(head, 4)
while p:
    print(p.val)
    p = p.next
