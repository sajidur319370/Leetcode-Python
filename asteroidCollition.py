from typing import List


class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stk = []
        for a in asteroids:
            while stk and stk[-1] > 0 > a:
                if abs(a) >= stk[-1]:
                    stk.pop()
                if not stk or abs(a) < stk[-1]:
                    break
            else:
                stk.append(a)

        return stk


sn = Solution()
print(sn.asteroidCollision([13, 10, 6, 5, -10]))
print(sn.asteroidCollision([1, -1, -2, -2]))
print(sn.asteroidCollision([-2, -2, 1, -2]))
print(sn.asteroidCollision([5, 10, -5]))
print(sn.asteroidCollision([4, -6]))
print(sn.asteroidCollision([-2, -1, 1, 2]))
print(sn.asteroidCollision(
    [46, -36, 3, 39, 20, 0, -33, 35, 4, -26, -37, 27, -50, -23, 48, 5, -1, 29, -34, 34, 11, 22, 8, 41, -20, -10, 17, 35,
     -14, -9, 3, 12, -13, -47, 23, -39, 25, -43, -2, 26, -26, -42, -5, -4, 34, 3, 25, 20, 27, -6]))
