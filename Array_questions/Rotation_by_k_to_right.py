class Solution:
    def RotateArr(self, k, arr):
        # reversing the whole array first
        k %= len(arr)
        i, j = 0, len(arr)-1
        while i < j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1
        
        # reversing first k positions
        i, j = 0, k-1
        while i < j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1
        
        #reversing remaining elements
        i, j = k, len(arr)-1
        while i < j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1

        return arr

s = Solution()
print(s.RotateArr(5,[1,2,3,68,4,5,0,4,5]))
        