from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return head
        l = 0
        check = head
        while check:
            check = check.next
            l += 1
        k = k % l
        if not k:
            return head
        reverse_head = head
        prev = None
        while reverse_head:
            temp = reverse_head.next
            reverse_head.next = prev
            prev = reverse_head
            reverse_head = temp
        rotate_nodes_head = None
        while k != 0:
            temp = prev.next
            prev.next = rotate_nodes_head
            rotate_nodes_head = prev
            prev = temp
            k -= 1
        rotate_nodes_tail = rotate_nodes_head
        while rotate_nodes_tail.next:
            rotate_nodes_tail = rotate_nodes_tail.next
        rest_nodes_head = None
        while prev:
            temp = prev.next
            prev.next = rest_nodes_head
            rest_nodes_head = prev
            prev = temp
        rotate_nodes_tail.next = rest_nodes_head
        while rotate_nodes_head:
            print(rotate_nodes_head.val)
            rotate_nodes_head = rotate_nodes_head.next
        return rotate_nodes_head


head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)
head.next.next.next.next.next = ListNode(6)
head.next.next.next.next.next.next = ListNode(7)
head.next.next.next.next.next.next.next = ListNode(8)
head.next.next.next.next.next.next.next.next = ListNode(9)
head.next.next.next.next.next.next.next.next.next = ListNode(10)

tail = None
sn = Solution()
print(sn.rotateRight(head, 3))
print(sn.rotateRight(tail, 3))
