class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        start -> end : 16:03 -> 16:05
        """
        read = write = 0

        while read < len(nums):
            if nums[read]:
                nums[write] = nums[read]
                write +=1
            read +=1
        
        for i in range(write, len(nums)):
            nums[i] = 0
            
        