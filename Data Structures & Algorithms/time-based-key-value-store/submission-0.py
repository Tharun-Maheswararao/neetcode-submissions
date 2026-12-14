class TimeMap:

    def __init__(self):
        self.data_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.data_map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data_map:
            return ""
        
        entries = self.data_map[key]
        left = 0
        right = len(self.data_map[key]) - 1

        while left <= right:
            mid = (left + right) // 2

            if entries[mid][0] <= timestamp:
                left = mid + 1
            else:
                right = mid - 1
        
        if right >= 0:
            return entries[right][1]
        else:
            return ""
