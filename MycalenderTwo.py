from collections import defaultdict

class MyCalendarTwo(object):
    
    def __init__(self):
        self.overlap = []
        self.calendar = []

    def book(self, start, end):
        for s, e in self.overlap:
            if start < e and end > s:
                return False
        for s, e in self.calendar:
            if start < e and end > s:
                self.overlap.append(max(start, s), min(end, e))
        self.calendar.append((start, end))
        return True


