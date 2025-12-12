from typing import List


class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        res = []
        line = []
        line_length = 0

        i = 0
        while i < len(words):
            if line_length + len(line) + len(words[i]) > maxWidth:
                total_spaces = maxWidth - line_length
                spaces = total_spaces // max(1, len(line) - 1)
                rem_spaces = total_spaces % max(1, len(line) - 1)

                for j in range(max(1, len(line) - 1)):
                    line[j] += " " * spaces
                    if rem_spaces:
                        line[j] += " "
                        rem_spaces -= 1

                res.append("".join(line))
                line = []
                line_length = 0

            line.append(words[i])
            line_length += len(words[i])
            i += 1

        last_line = " ".join(line)
        trail_space = maxWidth - len(last_line)
        last_line += " " * trail_space
        res.append(last_line)
        return res


# Time = O(N)
# Space = O(N)


sn = Solution()
print(sn.fullJustify(words=["This", "is", "an", "example", "of", "text", "justification."], maxWidth=16))
print(sn.fullJustify(["What", "must", "be", "acknowledgment", "shall", "be"], maxWidth=16))
print(sn.fullJustify(
    ["Science", "is", "what", "we", "understand", "well", "enough", "to", "explain", "to", "a", "computer.", "Art",
     "is", "everything", "else", "we", "do"], maxWidth=20))
