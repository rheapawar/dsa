import heapq
class MinStack:

    def __init__(self):
        self.minstack = []

    def push(self, value: int) -> None:
        if not self.minstack:
            self.minstack.append([value, value])
        else:
            currmin = min(value, self.minstack[-1][1])
            self.minstack.append([value, currmin])

    def pop(self) -> None:
        self.minstack.pop()

    def top(self) -> int:
        return self.minstack[-1][0]

    def getMin(self) -> int:
        return self.minstack[-1][-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()