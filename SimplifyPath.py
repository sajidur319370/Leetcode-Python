class Solution:
    def simplifyPath(self, path: str) -> str:
        arr = path.split('/')
        stk = ['']
        for s in arr:
            if s == '..' and stk[-1] == '':
                continue
            if s == '..':
                stk.pop()
            elif s != '' and s != '.':
                stk.append(s)
        if len(stk) == 1:
            return "/"
        return "/".join(stk)


sn = Solution()
print(sn.simplifyPath("/.../a/../b/c/../d/./"))
print(sn.simplifyPath("/home//foo/"))
print(sn.simplifyPath("/home/user/Documents/../Pictures"))
print(sn.simplifyPath("/../"))
print(sn.simplifyPath("/../b/d/e"))
print(sn.simplifyPath("/.../"))
print(sn.simplifyPath("/b/"))
