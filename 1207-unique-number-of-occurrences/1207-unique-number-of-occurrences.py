class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        seen = set()

        for i in set(arr):
            freq = arr.count(i)

            if freq in seen:
                return False

            seen.add(freq)

        return True