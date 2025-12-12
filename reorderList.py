from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            h = fast
            fast = fast.next.next
        second_head = slow.next
        slow.next = None
        prev = None
        while second_head:
            temp = second_head.next
            second_head.next = prev
            prev = second_head
            second_head = temp
        second_head = prev
        first_head = head
        while first_head and second_head:
            temp1, temp2 = first_head.next, second_head.next
            first_head.next = second_head
            second_head.next = temp1
            first_head, second_head = temp1, temp2


head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)
head.next.next.next.next.next = ListNode(6)
head.next.next.next.next.next.next = ListNode(7)

sn = Solution()
print(sn.reorderList(head))
