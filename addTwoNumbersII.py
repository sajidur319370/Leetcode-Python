from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def revers_list(self, head: Optional[ListNode]):
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        root1 = self.revers_list(l1)
        root2 = self.revers_list(l2)
        l3 = root3 = ListNode()
        carry = 0
        total = 0
        while root1 or root2:
            if root1 and root2:
                total = root1.val + root2.val + carry
                carry = total
                root1 = root1.next
                root2 = root2.next
            elif root1:
                total = root1.val + carry
                carry = total
                root1 = root1.next
            elif root2:
                total = root2.val + carry
                carry = total
                root2 = root2.next
            if total > 9:
                carry = total // 10
                last_digit = total - carry * 10
                root3.next = ListNode(last_digit)
            else:
                root3.next = ListNode(carry)
                carry = 0
            root3 = root3.next
        if carry:
            root3.next = ListNode(carry)
        head = self.revers_list(l3.next)
        return head


# Total Time: O(n + m)
# Space: O(1)

sn = Solution()
n1 = ListNode(7)
n1.next = ListNode(2)
n1.next.next = ListNode(4)
n1.next.next.next = ListNode(3)
n2 = ListNode(5)
n2.next = ListNode(6)
n2.next.next = ListNode(4)
print(sn.addTwoNumbers(n1, n2))
