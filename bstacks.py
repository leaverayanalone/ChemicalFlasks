class BoundedStack:
    
    def __init__(self, capacity = 4):
        self.stack = []
        self.capacity = capacity
        
    def push(self, item):
        if len(self.stack) < self.capacity :
            self.stack.append(item)
        else:
            print("Cannot push into a full stack")
            
    def pop(self):
        if self.isEmpty():
            print("Cannot pop from an empty stack.")
            return None
        return self.stack.pop()
    
    def isEmpty(self):
        return len(self.stack) == 0
    
    def isFull(self):
        return len(self.stack) == self.capacity
    def size(self):
        return len(self.stack)    
    
    def __str__(self):
        stackAsString = ''
        for item in self.stack:
            stackAsString += item + ' '
        return stackAsString
    
    