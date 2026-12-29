from collections import deque

class RecentCounter:
    def __init__(self):
        self.queue = deque()
    
    def ping(self, t: int) -> int:
        self.queue.append(t)
        
        # Удаляем вызовы старше 3000 мс
        while self.queue[0] < t - 3000:
            self.queue.popleft()
        
        return len(self.queue)
