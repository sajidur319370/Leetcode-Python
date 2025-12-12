class Solution:
    def splitString(self, s: str) -> bool:
        def backtrack(index, prev):
            if index == len(s):
                return True
            for j in range(index, len(s)):
                cur = int(s[index:j + 1])
                if prev == cur + 1 and backtrack(j + 1, cur):
                    return True
            return False

        for i in range(len(s) - 1):
            val = int(s[:i + 1])
            if backtrack(i + 1, val):
                return True
        return False


# Time Complexity: O(N^2 · 2^N)
# Space Complexity: O(N)

sn = Solution()
print(sn.splitString(s="1234"))
print(sn.splitString(s="4321"))
print(sn.splitString(s="4342"))
