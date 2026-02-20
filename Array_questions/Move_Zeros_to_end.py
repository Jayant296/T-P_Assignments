class Solution:
    def MoveZeros(self, arr):
        # using two pointers
        
        j = 0 # position for non-zero element

        # moving all non zeros towards the left
        for i in range(len(arr)):
            if arr[i] != 0:
                arr[i], arr[j] = arr[j], arr[i]
                j += 1

        return arr


            