from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.times = defaultdict(list)
        self.vals = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append(timestamp)
        self.vals[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        timelist = self.times.get(key)
        if not timelist:
            return ""
        low, high, res = 0, len(timelist) - 1, ""

        while low <= high:
            mid = (low + high)//2
            if timelist[mid] <= timestamp:
                res = self.vals[key][mid]
                low = mid + 1
            else:
                high = mid - 1
        return res
