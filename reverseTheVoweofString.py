class Solution:
    def reverseVowels(self, s: str) -> str:
        vowel = ["A", "E", "I", "O", "U", "a", "e", "i", "o", "u"]
        r = list(s)
        n = len(r)
        i = 0
        j = n - 1

        while i < j:
            if r[i] in vowel and r[j] in vowel:
                r[i], r[j] = r[j], r[i]
                i += 1
                j -= 1
            if r[i] not in vowel:
                i += 1
            if r[j] not in vowel:
                j -= 1

        return "".join(r)


sn = Solution()
print(sn.reverseVowels("IceCreAm"))
print(sn.reverseVowels("LeetCode"))
