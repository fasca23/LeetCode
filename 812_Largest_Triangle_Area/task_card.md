---
id: largest-triangle-area
title: 812. Наибольшая площадь треугольника
difficulty: Easy
leetcode_url: https://leetcode.com/problems/largest-triangle-area/description/
github_url: https://github.com/fasca23/LeetCode/tree/main/812_Largest_Triangle_Area
description: Даны точки на плоскости. Найти максимальную площадь треугольника из трёх точек. Формула Гаусса ( shoelace): 0.5 * |x1(y2-y3) + x2(y3-y1) + x3(y1-y2)|. Перебор всех троек.
screenshots: 0
---

**Подход: Перебор всех троек + формула площади**

1. **Идея:** Перебираем все комбинации из 3 точек. Считаем площадь по формуле. Берём максимум.
2. **Логика:** `for i in range(n): for j in range(i+1, n): for k in range(j+1, n): area = 0.5 * abs(...)`. Обновляем max.
3. **Время:** O(n³) — все тройки.
4. **Память:** O(1).

**Ключевой момент:** Формула Гаусса (shoelace) даёт площадь треугольника по координатам. `0.5 * |x1(y2-y3) + x2(y3-y1) + x3(y1-y2)|`.
