class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        j = 0
        # i meant to be the index of element we are on
        # j meant to be index of list we are writing into

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[j] = nums[i]
                j+=1
        while j < len(nums):
            nums[j] = 0
            j+=1
    