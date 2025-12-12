class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        n = len(s)
        best_length = 0
        best_sub = ""

        for i in range(n):
            lower = 0
            upper = 0
            for j in range(i, n):
                c = s[j]
                if "a" <= c <= "z":
                    lower |= 1 << (ord(c) - ord("a"))
                else:
                    upper |= 1 << (ord(c) - ord("A"))

                if lower == upper:
                    length = j - i + 1
                    if length > best_length:
                        best_length = length
                        best_sub = s[i:j + 1]
        return best_sub


# Time:	 O(n^2)
# Space: O(1)

sn = Solution()
print(sn.longestNiceSubstring(s="YazaAay"))
print(sn.longestNiceSubstring(s="Bb"))
