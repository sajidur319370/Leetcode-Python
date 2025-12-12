class Solution:
    def makeGood(self, s: str) -> str:
        ans = []
        for c in s:
            if ans and abs(ord(c) - ord(ans[-1])) == 32:
                ans.pop()
            else:
                ans.append(c)

        return ''.join(ans)


sn = Solution()
print(sn.makeGood("leEeetcode"))
print(sn.makeGood("abBAcC"))
print(sn.makeGood("Bb"))
print(sn.makeGood("BbcdefgGg"))
