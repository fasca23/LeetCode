class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        n = len(nums)
        even, odd = 0, 1
        
        while even < n and odd < n:
            if nums[even] % 2 == 0:
                # Чётный на чётном индексе — правильно
                even += 2
            elif nums[odd] % 2 == 1:
                # Нечётный на нечётном индексе — правильно
                odd += 2
            else:
                # Чётный индекс содержит нечётное, нечётный — чётное
                nums[even], nums[odd] = nums[odd], nums[even]
                even += 2
                odd += 2
        
        return nums
