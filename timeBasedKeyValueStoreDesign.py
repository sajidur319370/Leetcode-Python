import bisect
from collections import defaultdict


class TimeMap:

    def __init__(self):
        self.store = defaultdict(lambda: ([], []))

    def set(self, key: str, value: str, timestamp: int) -> None:
        t_arr, val_arr = self.store[key]
        t_arr.append(timestamp)
        val_arr.append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        t_arr, val_arr = self.store[key]
        idx = bisect.bisect_right(t_arr, timestamp)
        if idx == 0:
            return ""
        return val_arr[idx - 1]


# Time: set: O(1) get: O(logM)
# Space: O(N) hashmap

tm = TimeMap()
tm.set("foo", "bar", 1)
print(tm.get("foo", 1))
print(tm.get("foo", 3))
tm.set("foo", "bar2", 4)
print(tm.get("foo", 4))
print(tm.get("foo", 5))
