class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        cnt = 0
        while left != right:
            left >>= 1
            right >>= 1
            cnt += 1
        return left << cnt


# Time Complexity: O(log(max(left,right)))
# Space Complexity: O(1)


sn = Solution()
print(sn.rangeBitwiseAnd(left=5, right=7))
print(sn.rangeBitwiseAnd(left=1, right=2147483647))
print(sn.rangeBitwiseAnd(left=21474836, right=2147483647))
