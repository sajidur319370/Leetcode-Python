from collections import defaultdict


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return t

        count_t = defaultdict(int)
        window_s = defaultdict(int)

        for c in t:
            count_t[c] += 1

        have = 0
        need = len(count_t)
        res = [-1, -1]
        res_len = float('inf')
        l = 0

        for r in range(len(s)):
            c = s[r]
            window_s[c] += 1

            if c in count_t and window_s[c] == count_t[c]:
                have += 1

            while have == need:
                if r - l + 1 < res_len:
                    res = [l, r]
                    res_len = r - l + 1

                window_s[s[l]] -= 1

                if s[l] in count_t and window_s[s[l]] < count_t[s[l]]:
                    have -= 1

                l += 1
                
        l, r = res
        return s[l:r + 1] if res_len != float('inf') else ""


sn = Solution()
print(sn.minWindow(s="ADOBECODEBANC", t="ABC"))
print(sn.minWindow(s="a", t="aa"))
print(sn.minWindow(s="aa", t="a"))
