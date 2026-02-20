class Solution:
    def LongestConsecutiveSequence(self, arr):
        # first we store the elements in a set.
        # for each element we check that the given element is the start of the sequence or not (i.e. arr[i]-1 in set or not).
        # then we check num + 1, num + 2, ... and maintain a maxcount.

        elements = set(arr)
        max_length = 0

        for i in arr:
            if i - 1 not in elements: 
                count = 1 
                current = i   
                    
                while current + 1 in elements:
                    count += 1
                    current += 1
                
                max_length = max(current, max_length)
        
        return max_length