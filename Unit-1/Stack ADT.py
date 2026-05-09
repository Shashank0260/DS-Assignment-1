class Stack:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if self.isEmpty():
            return "Underflow"
        return self.stack.pop()

    def peek(self):
        if self.isEmpty():
            return "Empty"
        return self.stack[-1]

    def isEmpty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)


# Example
s = Stack()
s.push(10)
s.push(20)
print(s.pop())
print(s.peek())