class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # 13:23 - 13:41
        curr_sum = sum(nums[:k])
        max_val = curr_sum

        for i in range(k, len(nums)):
            curr_sum += nums[i] - nums[i-k]
            max_val = max(curr_sum, max_val)


        return max_val / k