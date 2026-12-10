class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
          return len(set(arr)) == len(set(arr.count(i) for i in set(arr)))