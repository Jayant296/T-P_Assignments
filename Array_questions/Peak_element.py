class Solution:
    def PeakElement(self, arr):
        # using binary seach
        low = 0
        high = len(arr) -1

        while low < high:

            mid = (low + high) // 2
            if arr[mid] < arr[mid+1]:
                low = mid +1
            else:
                high = mid
        
        return arr[low]
