class Solution:
    def Rearrange(self, arr):
        arr.sort() # sort if not sorted already
        n = len(arr)
        
        # using in-place 2 values storing technique
        max_ind = n-1
        min_ind = 0
        max_element = arr[-1] + 1 # no element is greater than this.

        for i in range(n):

            if i % 2 == 0: # means even index -> max element
                arr[i] += (arr[max_ind] % max_element) * max_element
                max_ind -= 1
            else: # means odd index -> min element
                arr[i] = (arr[min_ind] % max_element) * max_element 
                min_ind += 1

        for i in range(n):
            arr[i] //= max_element

        return arr
        