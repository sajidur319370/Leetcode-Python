from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        sorted_list = ListNode()
        sorted_list.next = head
        prev, cur = head, head

        while cur:
            if cur.val >= prev.val:
                prev = cur
                cur = prev.next
                continue
            temp = sorted_list
            while cur and cur.val > temp.next.val:
                temp = temp.next
            prev.next = cur.next
            cur.next = temp.next
            temp.next = cur
            cur = prev.next

        return sorted_list.next

        # 5 -> 4 -> 3 -> 1 -> 2


head = ListNode(5)
head.next = ListNode(4)
head.next.next = ListNode(3)
head.next.next.next = ListNode(1)
head.next.next.next.next = ListNode(2)

sn = Solution()
p = sn.insertionSortList(head)
while p:
    print(p.val)
    p = p.next
