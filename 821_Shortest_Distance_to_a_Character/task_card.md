---
id: shortest-distance-to-a-character
title: 821. Кратчайшее расстояние до символа
difficulty: Easy
leetcode_url: https://leetcode.com/problems/shortest-distance-to-a-character/description/
github_url: https://github.com/fasca23/LeetCode/tree/main/821_Shortest_Distance_to_a_Character
description: Дана строка s и символ c. Для каждой позиции найти расстояние до ближайшего c. Два прохода: слева направо и справа налево.
screenshots: 0
---

**Подход: Два прохода**

1. **Идея:** Первый проход слева направо: запоминаем последнюю позицию c, расстояние = i - prev. Второй проход справа налево: обновляем минимум.
2. **Логика:** `result = [inf] * n`. `prev = -inf`. Для i слева: если `s[i] == c` → `prev = i`. `result[i] = i - prev`. Аналогично справа с `prev = inf`.
3. **Время:** O(n) — два прохода.
4. **Память:** O(n) — массив результата.

**Ключевой момент:** Два прохода нужны чтобы учесть ближайший c с обеих сторон.
