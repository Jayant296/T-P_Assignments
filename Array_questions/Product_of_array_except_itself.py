class Solution:
    def ProductExceptItself(self, arr):
        result = [1 for _ in range(len(arr))]

        # Treverse from left 
        product = 1
        for i in range(len(arr)):
            result[i] = product
            product *= arr[i]
        
        # Traverse from right 
        product = 1
        for i in range(len(arr)-1, -1, -1):
            result[i] *= product
            product *= arr[i]
        
        return result