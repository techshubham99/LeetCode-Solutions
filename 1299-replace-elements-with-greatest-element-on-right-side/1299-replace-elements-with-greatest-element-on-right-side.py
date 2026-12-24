class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        maximum = -1

        for i in range(len(arr) -1 , -1 ,-1):
            arr[i] , maximum = maximum, max(maximum,arr[i])

        
        return arr