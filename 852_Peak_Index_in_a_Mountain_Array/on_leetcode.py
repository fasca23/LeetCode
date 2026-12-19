class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        left, right = 0, len(arr) - 1
        
        while left < right:
            mid = (left + right) // 2
            
            if arr[mid] < arr[mid + 1]:
                # Восходящий склон — пик правее
                left = mid + 1
            else:
                # Нисходящий склон — пик левее или равен mid
                right = mid
        
        return left
