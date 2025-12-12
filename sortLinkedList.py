from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        left = head
        right = self.middleNode(head)
        temp = right.next
        right.next = None
        right = temp

        left = self.sortList(left)
        right = self.sortList(right)

        return self.merge(left, right)

    def middleNode(self, head):
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def merge(self, left, right):
        dummy = ListNode()
        new = dummy
        while left and right:
            if left.val < right.val:
                dummy.next = left
                left = left.next
                dummy = dummy.next
            else:
                dummy.next = right
                right = right.next
                dummy = dummy.next
        if left:
            dummy.next = left
        if right:
            dummy.next = right
        return new.next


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
# print(sn.middleNode(node).val)
print(sn.sortList(head))
while head:
    print(head.val)
    head = head.next
