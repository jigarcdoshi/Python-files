from collections import deque
class HitCounter(object):
    
    def __init__(self):
        self.d = deque()
        self.last5minutes = 300 

    def hit(self, timestamp):
        self.d.append(timestamp)
        return self.d 
    def getHits(self, timestamp):
        i = 0 
        while self.d:
            if self.d[i] <=  timestamp - self.last5minutes:
               self.d.popleft()
            else:
                break
        return len(self.d)



# Your HitCounter object will be instantiated and called as such:
obj = HitCounter()
print(obj.hit(1))
print(obj.hit(2))
print(obj.hit(3))
print(obj.getHits(4))
print(obj.hit(300))
print(obj.getHits(300))
print(obj.getHits(301))

