from json.encoder import INFINITY
from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        slow = head
        left_half = slow
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        prev = slow.next
        slow.next = None
        right_half = None
        while prev:
            temp = prev.next
            prev.next = right_half
            right_half = prev
            prev = temp
        max_val = -INFINITY
        while left_half and right_half:
            max_val = max(max_val, left_half.val + right_half.val)
            left_half = left_half.next
            right_half = right_half.next

        return max_val


head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)
head.next.next.next.next.next = ListNode(6)

sn = Solution()
p = sn.pairSum(head)
print(p)
