from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return None

        slow = head
        fast = head

        start = True
        while fast and fast.next and (start or fast != slow):
            slow = slow.next
            fast = fast.next.next
            start = False

        if not fast:
            return None

        check = head
        while fast and check != fast:
            check = check.next
            fast = fast.next

        return fast


head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)
head.next.next.next.next.next = head.next

sn = Solution()
p = sn.detectCycle(head)
print(p)
