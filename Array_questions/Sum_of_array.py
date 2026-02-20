class Solution:
    def SUM(self, arr):
        s = 0
        for i in arr:
            s += i
        
        return s

s = Solution()
print(s.SUM([243,56]))