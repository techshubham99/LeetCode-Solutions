class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        current = 0
        highest = 0

        for i in gain:
            current = current + i
            highest = max(highest, current)

        return highest