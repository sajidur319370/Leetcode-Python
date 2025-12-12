from typing import List


class Node:
    def __init__(self):
        self.children = {}
        self.count = 0


class Trie:
    def __init__(self):
        self.root = Node()

    def add(self, w):
        cur = self.root
        for c1, c2 in zip(w, reversed(w)):
            if (c1, c2) not in cur.children:
                cur.children[(c1, c2)] = Node()
            cur = cur.children[(c1, c2)]
            cur.count += 1

    def count(self, w):
        cur = self.root
        for c1, c2 in zip(w, reversed(w)):
            if (c1, c2) not in cur.children:
                return 0
            cur = cur.children[(c1, c2)]
        return cur.count


class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        res = 0
        root = Trie()
        for w in reversed(words):
            res += root.count(w)
            root.add(w)
        return res


sn = Solution()
print(sn.countPrefixSuffixPairs(["a", "aba", "ababa", "aa"]))
print(sn.countPrefixSuffixPairs(["pa", "papa", "ma", "mama"]))
print(sn.countPrefixSuffixPairs(["abab", "ab"]))
