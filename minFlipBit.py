class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        a_bin_32 = f"{a:032b}"
        b_bin_32 = f"{b:032b}"
        c_bin_32 = f"{c:032b}"
        a_arr = list(a_bin_32)
        b_arr = list(b_bin_32)
        c_arr = list(c_bin_32)
        cnt = 0
        for i in range(len(a_arr) - 1, -1, -1):
            if c_arr[i] == '1':
                if a_arr[i] == '0' and b_arr[i] == '0':
                    cnt += 1
            else:
                if a_arr[i] == '1' and b_arr[i] == '1':
                    cnt += 2
                elif a_arr[i] == '1' and b_arr[i] == '0':
                    cnt += 1
                elif a_arr[i] == '0' and b_arr[i] == '1':
                    cnt += 1

        return cnt


sn = Solution()
print(sn.minFlips(2, 6, 5))
print(sn.minFlips(2, 4, 7))
