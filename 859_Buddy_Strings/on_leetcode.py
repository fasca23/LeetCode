class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        
        # Случай 1: строки уже равны
        if s == goal:
            # Нужен повторяющийся символ для обмена
            return len(set(s)) < len(s)
        
        # Случай 2: строки разные — ищем ровно две позиции различий
        diffs = []
        for i in range(len(s)):
            if s[i] != goal[i]:
                diffs.append(i)
                if len(diffs) > 2:
                    return False
        
        # Должно быть ровно две позиции, и символы должны быть переставлены
        return (len(diffs) == 2 and 
                s[diffs[0]] == goal[diffs[1]] and 
                s[diffs[1]] == goal[diffs[0]])
