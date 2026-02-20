class Solution:
    def MaxDifference_j_greater_than_i(self, arr):
        # we'll maintain a min_element while traversing from left to right
        min_ele = arr[0]
        max_diff = float('-inf')
        
        for i in range(1, len(arr)):
            curr_diff = arr[i] - min_ele
            max_diff = max(max_diff, curr_diff)
            min_ele = min(min_ele,arr[i])
        
        return max_diff