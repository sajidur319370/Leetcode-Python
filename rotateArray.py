class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = k % len(nums)
        a = 0
        b = len(nums) - 1
        while a <= b:
            nums[a], nums[b] = nums[b], nums[a]
            a += 1
            b -= 1
        i = 0
        j = k - 1
        while i <= j:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        m = k
        n = len(nums) - 1
        while m <= n:
            nums[m], nums[n] = nums[n], nums[m]
            m += 1
            n -= 1


sn = Solution()
print(sn.rotate([2, 3, 4], 7))
print(sn.rotate())
