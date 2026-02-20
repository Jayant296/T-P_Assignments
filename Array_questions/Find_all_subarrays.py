class Solution:
    def SubArrays(self, arr):
        result = []
        
        for i in range(len(arr)):
            curr_arr = []
            for j in range(i,len(arr)):
                curr_arr.append(arr[j])
                result.append(curr_arr[:])

        return result