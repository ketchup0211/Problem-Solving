class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        Follow up: Could you minimize the total number of operations done?
        """
        write = 0
        
        for read in range(len(nums)):
            if nums[read]:
                if read != write:
                    nums[write], nums[read] = nums[read], nums[write]
                write +=1