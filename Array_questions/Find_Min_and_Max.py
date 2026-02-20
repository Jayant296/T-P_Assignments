class Solution:

    def MIN(self,arr):
        mini = float('inf')
        for i in arr:
            mini = min(i,mini)

        return mini
    
    def MAX(self, arr):
        maxi = float('-inf')
        for i in arr:
            maxi = max(i,maxi)

        return maxi
    
a = Solution()
arr = [1,2,3,4,5]
print(a.MAX(arr))
print(a.MIN(arr))