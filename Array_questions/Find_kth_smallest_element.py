class Solution:
    def kthSmallest(self, arr, k):
        # using quicksort idea 
        # only process the half which contains the ans 

        def QuickSort(low, high):
            pivot = arr[high]
            pos = low - 1
            for i in range(low, high):
                if arr[i] <= pivot:
                    pos += 1
                    arr[pos], arr[i] = arr[i], arr[pos]
            
            pos += 1
            arr[pos], arr[high] = arr[high], arr[pos]

            return pos
        
        def QuickSelect(low, high):
            if low <= high:
                pi = QuickSort(low,high)

                if pi == k-1:
                    return arr[pi]
                if pi < k-1:
                    return QuickSelect(low,pi-1)
                if pi > k-1:
                    return QuickSelect(pi+1, high)
        
        return QuickSelect(0, len(arr)-1)

