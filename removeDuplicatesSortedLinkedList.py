from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        check = head
        duplicate = set()
        while check and check.next:
            if check.val == check.next.val:
                duplicate.add(check.val)
            check = check.next
        new_head = l = ListNode()
        prev = head
        while prev:
            if prev.val not in duplicate:
                l.next = ListNode(prev.val)
                l = l.next
            prev = prev.next
        return new_head.next


head = ListNode(1)
head.next = ListNode(1)
head.next.next = ListNode(1)
head.next.next.next = ListNode(2)
head.next.next.next.next = ListNode(2)
head.next.next.next.next.next = ListNode(2)
head.next.next.next.next.next.next = ListNode(3)
head.next.next.next.next.next.next.next = ListNode(4)
head.next.next.next.next.next.next.next.next = ListNode(5)
head.next.next.next.next.next.next.next.next.next = ListNode(6)
head.next.next.next.next.next.next.next.next.next.next = ListNode(6)
head.next.next.next.next.next.next.next.next.next.next.next = ListNode(6)

sn = Solution()
p = sn.deleteDuplicates(head)
# print(sn.deleteDuplicates(head))
while p:
    print(p.val)
    p = p.next
