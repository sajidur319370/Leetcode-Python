from typing import List


class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        city_map = {}
        for src, dest in paths:
            city_map[src] = dest

        for src, dest in paths:
            if not dest in city_map:
                return dest
        return " "


sn = Solution()
print(sn.destCity([["London", "New York"], ["New York", "Lima"], ["Lima", "Sao Paulo"]]))
