from typing import List, Counter


class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        res = []
        n = len(s)
        k = len(p)
        p_cnt = Counter(p)
        s_cnt = Counter(s[:k])
        if p_cnt == s_cnt:
            res.append(0)
        for i in range(k, n):
            s_cnt[s[i]] += 1
            s_cnt[s[i - k]] -= 1
            if s_cnt[s[i - k]] == 0:
                del s_cnt[s[i - k]]
            if s_cnt == p_cnt:
                res.append(i - k + 1)
        return res


# Time Complexity: O(N)
# Space Complexity:O(1)


sn = Solution()
print(sn.findAnagrams(s="cbaebabacd", p="abc"))
print(sn.findAnagrams(s="abab", p="ab"))
