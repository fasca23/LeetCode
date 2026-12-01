class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        n = len(s)
        result = [float('inf')] * n
        
        # Проход слева направо
        prev = -float('inf')
        for i in range(n):
            if s[i] == c:
                prev = i
            result[i] = i - prev
        
        # Проход справа налево
        prev = float('inf')
        for i in range(n - 1, -1, -1):
            if s[i] == c:
                prev = i
            # Обновляем минимум
            result[i] = min(result[i], prev - i)
        
        return result
