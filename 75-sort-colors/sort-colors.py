class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero = nums.count(0)
        ones = nums.count(1)
        twos = nums.count(2)

        nums[:zero] = [0] * zero
        nums[zero: zero + ones] = [1] * ones
        nums[ones + zero : ]= [2] * twos
        