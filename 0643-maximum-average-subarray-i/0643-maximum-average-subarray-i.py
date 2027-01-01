class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        total = sum(nums[:k])
        maxSum = total

        for i in range(k, len(nums)):
            total = total + nums[i] - nums[i-k]
            maxSum = max(maxSum, total)

        return maxSum / k