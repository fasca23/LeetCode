---
id: goat-latin
title: 824. Козий латинский
difficulty: Easy
leetcode_url: https://leetcode.com/problems/goat-latin/description/
github_url: https://github.com/fasca23/LeetCode/tree/main/824_Goat_Latin
description: Дано предложение. Преобразовать каждое слово по правилам Goat Latin: гласная → +"ma", согласная → первая в конец +"ma", + "a" * номер слова.
screenshots: 0
---

**Подход: Разбить + преобразовать + склеить**

1. **Идея:** Разбиваем на слова. Для каждого слова: если начинается с гласной → +"ma", иначе первая буква в конец +"ma". Добавляем "a" × номер слова.
2. **Логика:** `vowels = set("aeiouAEIOU")`. Для i, word в enumerate(words, 1): если `word[0] in vowels` → `word + "ma" + "a"*i`. Иначе `word[1:] + word[0] + "ma" + "a"*i`. Склеить через пробел.
3. **Время:** O(n × m) — n слов, m букв.
4. **Память:** O(n × m) — результат.

**Ключевой момент:** Номер слова (с 1) определяет сколько "a" добавить в конец.
