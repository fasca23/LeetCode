class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        for row in image:
            left, right = 0, len(row) - 1
            
            while left < right:
                # Меняем местами И инвертируем одновременно
                row[left], row[right] = 1 - row[right], 1 - row[left]
                left += 1
                right -= 1
            
            # Нечётная длина — центральный элемент инвертируем
            if left == right:
                row[left] = 1 - row[left]
        
        return image
