from typing import List, Counter


class Solution:
    def maxLength(self, arr: List[str]) -> int:
        char_set = set()

        def overlap(charSet, s):
            char_count = Counter(charSet) + Counter(s)
            return max(char_count.values()) > 1

        def backtrack(i):
            if i == len(arr):
                return len(char_set)
            res = 0
            if not overlap(char_set, arr[i]):
                for c in arr[i]:
                    char_set.add(c)
                res = backtrack(i + 1)
                for c in arr[i]:
                    char_set.remove(c)
            return max(res, backtrack(i + 1))

        return backtrack(0)


# Time: O(2^N)
# Space: O(N)

sn = Solution()
print(sn.maxLength(arr=["un", "iq", "ue"]))
print(sn.maxLength(arr=["cha", "r", "act", "ers"]))
