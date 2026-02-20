class Solution:
    def RevArray(self,arr):
        i, j = 0, len(arr)-1
        while i < j:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
            j -= 1

        return arr
    
a = Solution()
print(a.RevArray([1,2,3,4,5]))