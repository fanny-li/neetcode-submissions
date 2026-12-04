import bisect
from sortedcontainers import SortedDict

class TimeMap:

    def __init__(self):
        self.values = defaultdict(SortedDict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.values[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        
        if key not in self.values:
            return ""
        
        arr = self.values[key]
        # python built in bisect function gets the right most value that matches, if its not in the arr it returns the indx it should be in
        found = arr.bisect_right(timestamp) - 1

        if found >= 0: 
            time = arr.keys()[found]
            return arr[time]
        return ""



