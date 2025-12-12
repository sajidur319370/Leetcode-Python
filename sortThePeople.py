from typing import List


class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        name_height = list(zip(names, heights))
        sorted_arr = sorted(name_height, key=lambda x: x[1], reverse=True)
        sorted_people = []
        for name, age in sorted_arr:
            sorted_people.append(name)
        return sorted_people


sn = Solution()
print(sn.sortPeople(["Alice", "Bob", "Bob"], [155, 185, 150]))
