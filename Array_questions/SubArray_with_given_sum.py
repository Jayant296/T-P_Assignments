class Solution:
    def SubArray_with_given_sum(self, arr, given_sum):
        # using prefix-sum with hashing
        prefix_sums = {}
        current_sum = 0

        for i in range(len(arr)):
            current_sum += arr[i]

            # if subarray is from 0 to i
            if current_sum == given_sum:
                return arr[:i+1]
            
            # if sub-array in between
            if current_sum - given_sum in prefix_sums:
                start = prefix_sums[given_sum - current_sum] + 1
                return arr[start: i+1]
            
            prefix_sums[current_sum] = i
        
        return -1

        
