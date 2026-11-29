from collections import deque
class RecentCounter:

    def __init__(self):
        self.times = deque()
        self.counter = 0

    def ping(self, t: int) -> int:
        self.times.append(t)
        self.counter += 1
        while self.times[0] < t - 3000:
            self.times.popleft()
            self.counter -= 1
        return self.counter


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)