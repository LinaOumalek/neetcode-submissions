class MinStack:
    def __init__(self):
        self.stack = []
        self.stackmin = []
    
    def pop(self):
        self.stack.pop()
        self.stackmin.pop()
        return
    
    def top(self):
        return self.stack[-1]
    
    def push(self, val):
        if self.stackmin and val < self.stackmin[-1] or not self.stackmin:
            self.stackmin.append(val)
        else:
            self.stackmin.append(self.stackmin[-1])
        self.stack.append(val)
        return
    
    def getMin(self):
        return self.stackmin[-1]
