from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        a = headA
        b = headB

        while a != b:
            if a:
                a = a.next
            else:
                a = headB
            if b:
                b = b.next
            else:
                b = headA

        return a


a = ListNode(5)
b = ListNode(6)
c = ListNode(1)
d = ListNode(8)
e = ListNode(4)
f = ListNode(5)
# Linking nodes
a.next = b
b.next = c
c.next = d
d.next = e
e.next = f

# Creating nodes
x = ListNode(4)
y = ListNode(1)
z = ListNode(8)
u = ListNode(4)
v = ListNode(5)

# Linking nodes
x.next = y
y.next = z
z.next = u
u.next = v

# Creating nodes
p = ListNode(2)
q = ListNode(6)
r = ListNode(4)

# Linking nodes
p.next = q
q.next = r

# Creating nodes
m = ListNode(1)
n = ListNode(5)
# Linking nodes
m.next = n

sn = Solution()
print(sn.getIntersectionNode(x, a))
# print(sn.getIntersectionNode(p, m))
