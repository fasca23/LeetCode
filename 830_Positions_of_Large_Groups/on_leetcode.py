class Solution:
    def largeGroupPositions(self, s: str) -> list[list[int]]:
        result = []
        start = 0
        n = len(s)
        
        for i in range(1, n):
            if s[i] != s[i - 1]:
                # Серия закончилась — проверяем длину
                if i - start >= 3:
                    result.append([start, i - 1])
                start = i
        
        # Последняя серия
        if n - start >= 3:
            result.append([start, n - 1])
        
        return result
