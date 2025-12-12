from typing import List


class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        has_change = {5: 0, 10: 0, 20: 0}
        n = len(bills)
        for amount in bills:
            if amount == 5:
                has_change[5] += 1
            elif amount == 10:
                if has_change[5] > 0:
                    has_change[5] -= 1
                    has_change[10] += 1
                else:
                    return False
            else:
                if has_change[5] > 0 and has_change[10] > 0:
                    has_change[5] -= 1
                    has_change[10] -= 1
                elif has_change[5] >= 3:
                    has_change[5] -= 3
                else:
                    return False
        return True


sn = Solution()
print(sn.lemonadeChange([5, 5, 5, 10, 10, 20]))
print(sn.lemonadeChange([5, 5, 10, 10, 20]))
print(sn.lemonadeChange([5, 10, 5, 20]))
