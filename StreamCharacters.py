from typing import List


class TrieNode:
    def __init__(self):
        self.child = {}
        self.end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word):
        cur = self.root
        for c in word:
            if c not in cur.child:
                cur.child[c] = TrieNode()
            cur = cur.child[c]
        cur.end = True

    def isSuffix(self, streamOfChar):
        cur = self.root
        for c in streamOfChar:
            if c not in cur.child:
                return False
            cur = cur.child[c]
            if cur.end:
                return True
        return False


class StreamChecker:

    def __init__(self, words: List[str]):
        self.trie = Trie()
        self.streamOfChar = []
        self.max_len = max(len(w) for w in words)

        for word in words:
            self.trie.add_word(word[::-1])

    def query(self, letter: str) -> bool:
        self.streamOfChar.append(letter)

        # Only check up to max_len chars from the end
        return self.trie.isSuffix(reversed(self.streamOfChar[-self.max_len:]))


obj = StreamChecker(["cd", "f", "kl"])
print(obj.query("c"))
print(obj.query("d"))
print(obj.query("f"))
print(obj.query("k"))
print(obj.query("l"))
