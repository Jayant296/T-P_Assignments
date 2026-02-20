class Solution:
    def SortArray(self, arr):
        # using Dutch National Flag algo
        # taking three pointers 
        # low, high and mid
        low, mid = 0, 0 # keeping low and mid and start and high at end.
        high = len(arr) - 1

        # we check, if mid is 0 then we swap it with low and increase both mid and low, as at low there could only be 0 or 1 not 2 
        while mid <= high: 
            if arr[mid] == 0: # if mid is 0 then we swap it with low and increase both mid and low, as at low there could only be 0 or 1 not 2 
                arr[mid], arr[low] = arr[low], arr[mid]
                mid += 1
                low += 1
            elif arr[mid] == 1: # if mid is 1 move forward
                mid += 1
            else: # mid is 2 then swap with high at change only high, as at high there could be anything so we cant increase mid as it would need to be processed further.
                arr[mid], arr[high] = arr[high], arr[mid]
                high -= 1
        
        return arr
