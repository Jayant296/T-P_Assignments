class Solution:
    def MaxSumSubArray(self, arr):
        # using kadane's algo
        curr_sum = arr[0]
        max_sum = arr[0]
        temp_start = 0
        start, end = 0, 0
        
        for i in range(1, len(arr)):
            
            if curr_sum + arr[i] < arr[i]: # if adding new element makes it worst then start fresh.
                curr_sum = arr[i]
                temp_start = i
            else:
                curr_sum += arr[i]

            # update max
            if curr_sum > max_sum:
                max_sum = curr_sum
                start = temp_start
                end = i
            
        return (start,end)



            
