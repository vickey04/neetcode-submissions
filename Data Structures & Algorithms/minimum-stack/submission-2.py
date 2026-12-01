# One stack
class MinStack:

    def __init__(self):
        self.stack = []
        self.minVal = float("Inf")

    def push(self, val: int) -> None:
        if not self.stack:
            self.minVal = val
        diff = val - self.minVal
        self.stack.append(diff)
        if diff < 0:
            self.minVal = val

    def pop(self) -> None:
        pop = self.stack.pop()
        if pop < 0:
            self.minVal = self.minVal - pop
        
    def top(self) -> int:
        return max(0, self.stack[-1]) + self.minVal

    def getMin(self) -> int:
        return self.minVal
