class Solution:
    def RotateLeft(self, arr, k):
        # reversing whole array
        k = k % len(arr)
        i, j = 0, len(arr)-1
        while i < j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1
        
        # reversing k positions from right
        i = len(arr) - k 
        j = len(arr)-1
        while i < j :
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1
        
        # reversing from left
        i = 0
        j = len(arr) - k - 1
        while i < j :
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1

        return arr 
