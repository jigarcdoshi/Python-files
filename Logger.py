from collections import defaultdict
class Logger(object):
    
    def __init__(self):
        self.d = defaultdict(int)
        

    def shouldPrintMessage(self, timestamp, message):
        if message not in self.d or timestamp-self.d[message] >= 10:
            self.d[message] = timestamp
            return True
        else:
            return False
        

# Your Logger object will be instantiated and called as such:
obj = Logger()
print(obj.shouldPrintMessage(1,"foo"))
print(obj.shouldPrintMessage(2,"bar"))
print(obj.shouldPrintMessage(3,"foo"))
print(obj.shouldPrintMessage(8,"bar"))
print(obj.shouldPrintMessage(10,"foo"))
print(obj.shouldPrintMessage(11,"foo"))

