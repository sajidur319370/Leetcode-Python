class FreqStack:

    def __init__(self):
        self.freq = {}
        self.group = {}
        self.maxFreq = 0

    def push(self, val: int) -> None:
        val_freq = 1 + self.freq.get(val, 0)
        self.freq[val] = val_freq

        if val_freq > self.maxFreq:
            self.maxFreq = val_freq
            self.group[val_freq] = []

        self.group[val_freq].append(val)

    def pop(self) -> int:
        val = self.group[self.maxFreq].pop()
        self.freq[val] -= 1

        if not self.group[self.maxFreq]:
            self.maxFreq -= 1
        return val


# Time: push O(1), pop O(1)
# Space: O(n)


# Your FreqStack object will be instantiated and called as such:
obj = FreqStack()
obj.push(5)
obj.push(7)
obj.push(5)
obj.push(7)
obj.push(8)
obj.push(5)
print(obj.pop())
print(obj.pop())
