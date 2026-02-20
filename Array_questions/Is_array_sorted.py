class Solution:
    def IsSorted(self, arr):
        for i in range(1, len(arr)):
            if arr[i] < arr[i-1]:
                return False

        return True

s = Solution()
print(s.IsSorted([1,4,6,6,2,4]))