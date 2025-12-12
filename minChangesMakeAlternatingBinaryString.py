class Solution:
    def minOperations(self, s: str) -> int:

        # a := the number of swaps we must perform assuming we force the first
        # character in s to be '0'
        # b := the number of swaps we must perform assuming we force the first
        # character in s to be '1'
        a, b = 0, 0

        # the previous character in problems a and b
        a_char, b_char = "1", "0"

        for char in s:
            if char != a_char:
                # For problem a, the current character does not match the previous character.
                # This is good for problem a as it means a swap does not need to occur,
                # but for problem b, a swap does need to occur since it must be that
                # char == b_char.
                b += 1
            else:
                # Vice-versa of above condition.
                a += 1
            # Swap previous character
            a_char, b_char = b_char, a_char

        # return the minimum number of swaps between both problems
        min_swaps = min(a, b)
        return min_swaps


# for s =  0 1 0 0
# a = 0 , b = 0 | a_char = "1", b_char = "0" |
# -----------------------------------------------
# step-1. s[0] = 0, O != 1(a_char)
# a = 0 , b = 0+1 | a_char = "0", b_char = "1" |
# -----------------------------------------------
# step-2. s[1] = 1, 1 != 0(a_char)
# a = 0 , b = 0+1+1 | a_char = "1", b_char = "0" |
# --------------------------------------------------
# step-3. s[2] = 0, O != 1(a_char)
# a = 0 , b = 0+1+1+1 | a_char = "0", b_char = "1" |
# ---------------------------------------------------
# step-4. s[3] = 0, O == 0(a_char)
# a = 0+1 , b = 0+1+1+1 | a_char = "1", b_char = "0" |
# --------------------------------------------------
# a = 1, b=3   min(a,b) = 1 = result

sn = Solution()
print(sn.minOperations("0100"))
print(sn.minOperations("1111"))
