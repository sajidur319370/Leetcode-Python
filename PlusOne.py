from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        last_digit = digits.pop()
        if last_digit != 9:
            digits.append(last_digit + 1)
        else:
            cnt_nine = 1
            while digits and digits[-1] == 9:
                cnt_nine += 1
                digits.pop()
            if digits:
                not_nine = digits.pop()
                digits.append(not_nine + 1)
            else:
                digits.append(1)
            digits += [0] * cnt_nine
        return digits


sn = Solution()
print(sn.plusOne([4, 3, 2, 1]))
print(sn.plusOne([1, 2, 3, 9, 9, 9]))
print(sn.plusOne([9, 9]))
