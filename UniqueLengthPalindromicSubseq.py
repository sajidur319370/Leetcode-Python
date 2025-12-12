from collections import Counter


class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        left = set()
        right = Counter(s)
        res = set()

        for i in range(len(s)):
            right[s[i]] -= 1
            if right[s[i]] == 0:
                right.pop(s[i])
            for j in range(26):
                c = chr(ord("a") + j)
                if c in left and c in right:
                    res.add((s[i], c))
            left.add(s[i])
        print(res)
        return len(res)


# Time:O(N)
# Space:O(1)

sn = Solution()
print(sn.countPalindromicSubsequence(s="aabca"))
print(sn.countPalindromicSubsequence(s="bbcbaba"))
