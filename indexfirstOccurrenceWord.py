class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        m = len(haystack)
        n = len(needle)
        i = 0
        while i < m:
            k = i
            j = 0
            while k < m and j < n and haystack[k] == needle[j]:
                print(k, j)
                k += 1
                j += 1
            if j == n:
                return k - j
            i += 1
        return -1


sn = Solution()
print(sn.strStr(haystack="adbutsad", needle="sad"))
