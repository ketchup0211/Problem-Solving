class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # 13:23 - 13:41
        curr_sum = sum(nums[:k])
        max_val = curr_sum

        for i in range(k, len(nums)):
            curr_sum = curr_sum + nums[i] - nums[i-k]
            max_val = curr_sum if curr_sum >= max_val else max_val


        return max_val / k