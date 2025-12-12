from collections import defaultdict, Counter


class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        counterS = defaultdict(int)
        counterT = Counter(target)
        for c in s:
            if c in target:
                counterS[c] += 1
        if any(c not in counterS for c in target):
            return 0
        else:
            minCount = float("inf")
            for c in target:
                if counterS[c] // counterT[c] < minCount:
                    minCount = counterS[c] // counterT[c]
            return minCount


sn = Solution()
print(sn.rearrangeCharacters("ilovecodingonleetcode", "code"))
print(sn.rearrangeCharacters("abcba", "abc"))
print(sn.rearrangeCharacters("abcba", "abcd"))
print(sn.rearrangeCharacters("abcabc", "abc"))
