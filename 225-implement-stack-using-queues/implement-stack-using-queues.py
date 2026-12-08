class MyStack(object):

    def __init__(self):
        """self.q1 = deque()
        self.q2 = deque()"""

        self.q = deque()
        
    def push(self, x):
        
        """self.q2.append(x)
        while len(self.q1) > 0:
            self.q2.append(self.q1.popleft())
        self.q1, self.q2 = self.q2, self.q1"""

        self.q.append(x)
        for i in range(len(self.q)-1):
            old_num = self.q.popleft()
            self.q.append(old_num)

    def pop(self):
        
        """return self.q1.popleft()"""
        return self.q.popleft()

    def top(self):
       
        """return self.q1[0]"""
        return self.q[0]

    def empty(self):

        """return len(self.q1) == 0"""
        return len(self.q) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()