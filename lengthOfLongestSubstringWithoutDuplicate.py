class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        max_len = 0
        my_set = set()
        n = len(s)
        for right in range(n):
            while s[right] in my_set:
                my_set.remove(s[left])
                left += 1

            sub_len = (right - left) + 1
            max_len = max(max_len, sub_len)
            my_set.add(s[right])

        return max_len


s = Solution()
print(s.lengthOfLongestSubstring("abcdabcabb"))
