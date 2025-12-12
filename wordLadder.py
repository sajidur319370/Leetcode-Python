from collections import defaultdict, deque
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        nei = defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                nei[pattern].append(word)

        visit = set([beginWord])
        q = deque([beginWord])
        res = 1
        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1:]
                    for neiWord in nei[pattern]:
                        if neiWord not in visit:
                            visit.add(neiWord)
                            q.append(neiWord)
            res += 1
        return 0


# to generate adjacency list from ["hot","dot","dog","lot","log","cog"]:n
# hot ---> [ho*, h*t, *ot]:m
# *ot ----> [dot,lot]:m
# Time Complexity: n*m*m


sn = Solution()
print(sn.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]))
print(sn.ladderLength("hit", "cot", ["hot", "dot", "dog", "lot", "log", "cot"]))
