class Solution:
    def reverseWords(self, s: str) -> str:
        words_arr = s.split()
        reverse_words_arr = []
        for word in words_arr:
            reverse_words_arr.append(word[::-1])
            # reverse word = "hello" -> olleh by word[::-1]
        result = " ".join(reverse_words_arr)
        return result


sn = Solution()
print(sn.reverseWords("Let's take LeetCode contest"))
