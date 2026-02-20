class Solution:
    def FirstMissingPositive(self, arr):
        # as elements should be in range(1,n)
        # so placing elements at their relative indices.

        n = len(arr)
        for i in range(len(arr)):
            while 1 <= arr[i] <= n and arr[arr[i] - 1] != arr[i]: # using while because we need keep swapping the elements until they are valid numbers
                arr[arr[i] - 1], arr[i] = arr[i], arr[arr[i] - 1]
        
        for i in range(n):
            if arr[i] != i+1:
                return i + 1
        
        return n+1