class WordDictionary:

    def __init__(self):
        self.trie = {}

    def addWord(self, word: str) -> None:
        d = self.trie
        for c in word:
            if c not in d:
                d[c] = {}
            d = d[c]
        d["end"] = True

    def search(self, word: str) -> bool:
        def dfs(i, root):
            d = root
            for j in range(i, len(word)):
                c = word[j]
                if c == ".":
                    for key, value in d.items():
                        if key != "end" and dfs(j + 1, value):
                            return True
                    return False
                else:
                    if c not in d:
                        return False
                    d = d[c]
            return "end" in d

        return dfs(0, self.trie)


wd = WordDictionary()
print(wd.addWord("Banana"))
print(wd.addWord("Apple"))
print(wd.addWord("Orange"))
print(wd.search("Orange"))
print(wd.search("App.."))
print(wd.search("...ana"))
print(wd.trie)
