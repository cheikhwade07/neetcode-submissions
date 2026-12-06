class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store.setdefault(key,[]).append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        #timsestamps are stricly increasing 
        #0, 1 , 3 ,4 
        def binary_search(key,timestamp):
            if key not in self.store:
                return ""
            keys = self.store[key]
            l = 0 
            r = len(keys) - 1
            while l < r:
                middle = (l+r+1)//2
                times,val = keys[middle]
                if times == timestamp:
                    return val
                elif times > timestamp:
                    r = middle - 1
                elif times < timestamp:
                    l = middle 
            if keys[l][0] <= timestamp:
                return keys[l][1]
            return ""
            
        
        return binary_search(key,timestamp)
        
