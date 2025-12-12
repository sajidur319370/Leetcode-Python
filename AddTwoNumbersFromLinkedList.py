from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        root1 = l1
        root2 = l2
        head = root3 = ListNode()
        carry = 0
        total = 0
        while root1 or root2 or carry:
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
            elif carry:
                root3.next = ListNode(carry)
                carry = 0

            if total > 9:
                carry = total // 10
                last_digit = total - carry * 10
                root3.next = ListNode(last_digit)
            else:
                root3.next = ListNode(carry)
                carry = 0
            root3 = root3.next

        return head.next


node1 = ListNode(1)
node1.next = ListNode(2)
node1.next.next = ListNode(3)
node1.next.next.next = ListNode(4)
node1.next.next.next.next = ListNode(5)
node1.next.next.next.next.next = ListNode(6)
node1.next.next.next.next.next.next = ListNode(7)

node2 = ListNode(1)
node2.next = ListNode(2)
node2.next.next = ListNode(3)
node2.next.next.next = ListNode(4)
node2.next.next.next.next = ListNode(5)
node2.next.next.next.next.next = ListNode(6)
# node2.next.next.next.next.next.next = ListNode(7)
sn = Solution()
print(sn.addTwoNumbers(node1, node2))
