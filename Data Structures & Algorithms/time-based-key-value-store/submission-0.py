class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key] = self.timemap.get(key, []) # don't forget self. before
        self. timemap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timemap:
            return ""
        l = 0
        r = len(self.timemap[key]) - 1
        best = ""
        while l <= r: # <= because there might be no answer
            mid = (l + r) // 2
            if self.timemap[key][mid][1] < timestamp: 
                best = self.timemap[key][mid][0]
                l = mid + 1
            elif self.timemap[key][mid][1] > timestamp:
                r = mid - 1
            else:
                return self.timemap[key][mid][0]
        return best
        
