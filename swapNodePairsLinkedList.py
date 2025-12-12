from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        slow = head
        new = fast = head.next
        temp = ListNode()
        while slow and slow.next:
            slow.next = fast.next
            fast.next = slow
            temp.next = fast
            temp = slow
            slow = slow.next
            if slow:
                fast = slow.next
        while new:
            print(new.val)
            new = new.next


head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
# head.next.next.next.next = ListNode(5)
# head.next.next.next.next.next = ListNode(6)
# # head.next.next.next.next.next.next = ListNode(7)

sn = Solution()
print(sn.swapPairs(head))
