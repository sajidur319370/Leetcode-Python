class ListNode:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next


class MyCircularQueue:

    def __init__(self, k: int):
        self.size = k
        self.left = ListNode()
        self.right = ListNode()
        self.left.next = self.right
        self.right.prev = self.left

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        else:
            temp = ListNode(value)
            temp.next = self.left.next
            self.left.next = temp
            temp.prev = self.left
            temp.next.prev = temp
            self.size -= 1
            return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        else:

            self.right.prev = self.right.prev.prev
            self.right.prev.next = self.right
            self.size += 1
            return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        else:
            return self.right.prev.val

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        else:
            return self.left.next.val

    def isEmpty(self) -> bool:
        return self.left.next == self.right

    def isFull(self) -> bool:
        return self.size == 0


mcq = MyCircularQueue(3)
print(mcq.enQueue(1))  # return True
print(mcq.enQueue(2))  # return True
print(mcq.enQueue(3))  # return True
print(mcq.enQueue(4))  # return False
print(mcq.Rear())  # return 3
print(mcq.Front())  # return 1
print(mcq.isFull())  # return True
print(mcq.deQueue())  # return True
print(mcq.enQueue(4))  # return True
print(mcq.Rear())  # return 4
