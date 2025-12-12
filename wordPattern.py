class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        pattern_dict = {}
        words = s.split()
        if len(pattern) != len(words):
            return False
        for i in range(len(pattern)):
            if pattern[i] in pattern_dict:
                if pattern_dict[pattern[i]] != words[i]:
                    return False
            else:
                if words[i] not in pattern_dict.values():
                    pattern_dict[pattern[i]] = words[i]
                else:
                    return False
        return True


sn = Solution()
print(sn.wordPattern("abba", "dog cat cat dog"))
print(sn.wordPattern("abba", "dog cat cat fish"))
