import re
from collections import Counter

class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        # Приводим к нижнему регистру
        paragraph = paragraph.lower()
        
        # Заменяем все не-буквы на пробелы
        paragraph = re.sub(r'[^a-z]', ' ', paragraph)
        
        # Разбиваем на слова
        words = paragraph.split()
        
        # Множество запрещённых слов
        banned_set = set(banned)
        
        # Считаем частоты, исключая запрещённые
        count = Counter(w for w in words if w not in banned_set)
        
        # Самое частое
        return count.most_common(1)[0][0]
