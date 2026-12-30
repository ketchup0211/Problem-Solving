class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        start -> end : 16:03 -> 16:06
        """
        write = 0
        
        for read in range(len(nums)):
            if nums[read]:
                nums[write] = nums[read]
                write +=1
        
        nums[write:] = [0] * (len(nums) - write)
            
        