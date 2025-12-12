class Solution:
    def reverseWords(self, s: str) -> str:
        n = len(s)
        i = n - 1
        result = []

        while i >= 0:
            # skip spaces
            while i >= 0 and s[i] == ' ':
                i -= 1
            if i < 0:
                break

            # find end of word
            j = i
            while i >= 0 and s[i] != ' ':
                i -= 1

            # append word to result
            word = s[i + 1:j + 1]
            result.append(word)

        # join words with single space
        return ' '.join(result)


sn = Solution()
print(sn.reverseWords('   The    sky is blue'))
