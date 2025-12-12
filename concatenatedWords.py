from typing import List


class Solution:
    def findAllConcatenatedWordsInADict(self, words: List[str]) -> List[str]:
        words_set = set(words)
        memo = {}

        def isConcatenated(word: str) -> bool:
            if word in memo:
                return memo[word]
            for i in range(1, len(word)):
                prefix = word[:i]
                suffix = word[i:]
                if (prefix in words_set and suffix in words_set) or \
                        (prefix in words_set and isConcatenated(suffix)):
                    memo[word] = True
                    return memo[word]
            memo[word] = False
            return memo[word]

        result = []
        for w in words:
            if not w:
                continue
            # Temporarily remove the word to avoid using itself
            words_set.remove(w)
            if isConcatenated(w):
                result.append(w)
            words_set.add(w)
        return result


# Time:O(N * L²)
# Space: O(N * L)

sn = Solution()
print(sn.findAllConcatenatedWordsInADict(
    ["cat", "cats", "catsdogcats", "dog", "dogcatsdog", "hippopotamuses", "rat", "ratcatdogcat"]))
print(sn.findAllConcatenatedWordsInADict(["cat", "dog", "catdog"]))
