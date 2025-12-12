from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        each_word_len = len(words[0])
        concat_len = len(words) * each_word_len
        s_len = len(s)

        res = []
        for i in range(s_len - concat_len):
            sub_string = s[i:i + concat_len]
            sub_len = len(sub_string)
            sub_string_words = []
            for j in range(0, sub_len, each_word_len):
                sub_string_words.append(sub_string[j:j + each_word_len])
            if sorted(sub_string_words) == sorted(words):
                res.append(i)
        return res


# Time:O(N*M*logM)
# Space:O(M+N)

sn = Solution()
print(sn.findSubstring(s="barfoofoobarthefoobarman", words=["bar", "foo", "the"]))
