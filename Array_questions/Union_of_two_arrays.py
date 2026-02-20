class Solution:

    # when extra-space is allowed
    # T.C. = O(n+m) and S.C. = O(n+m) -> using set
    def Union1(self, arr1, arr2):
        result = set()

        for num in arr1:
            result.add(num)
        
        for num in arr2:
            result.add(num)
        
        return result
    
    # If arrays are sorted
    # use Two pointers
    # T.C. = O(nlogn + mlogm) and S.C. = O(1) -> output space(list) is not auxillary.

    def Union2(self, arr1, arr2):
        
        result = []
        i, j = 0, 0 

        while i < len(arr1) and j < len(arr2):
            if arr1[i] == arr2[j] :
                if not result and result[-1] != arr1[i]:
                    result.append(arr1[i])
                i += 1
                j += 1
            elif arr1[i] < arr2[j]:
                if not result and result[-1] != arr1[i]:
                    result.append(arr1[i])
                i += 1
            else:
                if not result and result[-1] != arr1[i]:
                    result.append(arr2[j])
                j += 1
        
        return result