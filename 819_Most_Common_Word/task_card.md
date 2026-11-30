---
id: most-common-word
title: 819. Самое частое слово
difficulty: Easy
leetcode_url: https://leetcode.com/problems/most-common-word/description/
github_url: https://github.com/fasca23/LeetCode/tree/main/819_Most_Common_Word
description: Дан текст и список запрещённых слов. Найти самое частое слово не из banned. Нормализация: lowercase, только буквы. Счётчик + фильтрация.
screenshots: 0
---

**Подход: Нормализация + счётчик**

1. **Идея:** Приводим текст к нижнему регистру, заменяем не-буквы на пробелы. Разбиваем на слова. Считаем частоты, исключая banned. Берём максимум.
2. **Логика:** `text = text.lower()`, `re.sub(r'[^a-z]', ' ', text)`. `words = text.split()`. `banned_set = set(banned)`. `count = Counter(w for w in words if w not in banned_set)`. Вернуть `count.most_common(1)[0][0]`.
3. **Время:** O(n + m) — обработка текста и счётчик.
4. **Память:** O(n) — счётчик.

**Ключевой момент:** Пунктуация заменяется на пробелы. Слова приводятся к нижнему регистру.
