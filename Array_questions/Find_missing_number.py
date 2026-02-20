class Solution:
    def FindMissingNumber(self, arr):
        curr_sum = sum(arr)
        n = len(arr)
        actual_sum = (n*(n+1))//2

        return actual_sum - curr_sum 