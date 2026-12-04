class MyQueue(object):
    
    def __init__(self):
        self.s1 = []
        

    def push(self, x):
        if not len(self.s1):
            self.s1.append(x)
        else:
            s2 = []
            s3 = []
            while len(self.s1):
                s2.append(self.s1.pop())
            self.s1.append(x)
            while len(s2):
                self.s1.append(s2.pop())
        print(self.s1)

    def pop(self):
        """
        Removes the element from in front of queue and returns that element.
        :rtype: int
        """
        return self.s1.pop()

    def peek(self):
        """
        Get the front element.
        :rtype: int
        """
        return self.s1[-1]        

    def empty(self):
        """
        Returns whether the queue is empty.
        :rtype: bool
        """
        return (not len(self.s1))


# Your MyQueue object will be instantiated and called as such:
obj = MyQueue()
obj.push(1)
obj.push(2)
obj.push(3)
print(obj.peek())
print(obj.pop())
print(obj.empty())
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()