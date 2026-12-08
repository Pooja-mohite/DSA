class MinStack(object):

    def __init__(self):
        """self.stack = []"""
        self.stack = []
        self.min_stack = []

    def push(self, value):
        """self.stack.append(value)"""
        self.stack.append(value)
        if len(self.min_stack) == 0:
            self.min_stack.append(value)
        else:
            if value < self.min_stack[-1]:
                self.min_stack.append(value)
            else:
                self.min_stack.append(self.min_stack[-1])

        

    def pop(self):
        """self.stack.pop()"""
        self.stack.pop()
        self.min_stack.pop()
        

    def top(self):
        """return self.stack[-1]"""
        return self.stack[-1]
        

    def getMin(self):
        """small = self.stack[0]
        for num in self.stack:
            if num < small:
                small = num
        return small"""

        return self.min_stack[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()