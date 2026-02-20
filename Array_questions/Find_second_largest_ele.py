class Solution:
    def Find_second_largest(self, arr):
        max1 = max(arr[0],arr[1])
        max2 = min(arr[0],arr[1])

        for i in range(2,len(arr)):
            if arr[i] > max1:
                max2 = max1
                max1 = arr[i]
            elif arr[i] < max1:
                max2 = max(arr[i], max2)
        
        return max2

arr = [1234,466 , 87, 56]
m2 = Solution()
print(m2.Find_second_largest(arr))