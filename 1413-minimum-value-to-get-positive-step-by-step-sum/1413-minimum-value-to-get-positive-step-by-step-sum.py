class Solution:
    def minStartValue(self, nums: List[int]) -> int:
        current = 0
        minimum = 0

        for i in nums:
            current += i
            minimum = min(minimum, current)

        return 1 - minimum