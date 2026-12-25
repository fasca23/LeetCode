class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        left, right = 0, len(nums) - 1
        
        while left < right:
            if nums[left] % 2 == 0:
                # Чётный слева — на своём месте
                left += 1
            elif nums[right] % 2 == 1:
                # Нечётный справа — на своём месте
                right -= 1
            else:
                # Слева нечётный, справа чётный — меняем
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1
        
        return nums
