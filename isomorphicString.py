class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        dict = {}
        for i in range(len(s)):
            if s[i] in dict:
                if dict[s[i]] != t[i]:
                    return False
            else:
                if t[i] not in dict.values():
                    dict[s[i]] = t[i]
                else:
                    return False
        return True


sn = Solution()
print(sn.isIsomorphic("egg", "add"))
print(sn.isIsomorphic("paper", "title"))
print(sn.isIsomorphic("bbbaaapq", "aaabbbba"))
