class Solution:
    def LeaderElements(self, arr):
        result = []
        leader = float('-inf')

        for i in range(len(arr)-1,-1,-1):
            if arr[i] > leader:
                result.append(arr[i])
                leader = arr[i]
            
        return result[::-1]

