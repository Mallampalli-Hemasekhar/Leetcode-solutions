class MyStack(object):

    def __init__(self):
        self.stack=[]

    def push(self, x):
        self.stack.append(x)
        for i in range(len(self.stack)-1):
            self.stack.append(self.stack.pop(0))
        

    def pop(self):
        return (self.stack.pop(0))
        

    def top(self):
        return self.stack[0]
        

    def empty(self):
        return len(self.stack)==0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()