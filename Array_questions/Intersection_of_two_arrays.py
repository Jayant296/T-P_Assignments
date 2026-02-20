class Solution:

    # when you extra space is allowed
    def Intersection1(self, arr1, arr2):
        seen = set()
        result = []

        for num in arr1:
            seen.add(num)

        for num in arr2:
            if num in seen:
                result.append(num)
                seen.pop(num) # to remove the duplicates
        
        return result
    
    # when no extra-space
    def Intersection2(self, arr1, arr2):
        arr1.sort()
        arr2.sort()
        result = []

        # using two pointers
        
        i, j = 0, 0
        while i < len(arr1) and j < len(arr2):
            if arr1[i] == arr2[j]:
                if not result or result[-1] != arr1[i]:
                    result.append(arr1[i])

                i += 1
                j += 1
            elif arr1[i] < arr2[j]:
                i += 1
            else:
                j += 1
        
        return result
    
    # when already sorted 
    # use only two pointers => T.C. = O(n + m)