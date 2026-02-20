class Solution:
    
    # when no extra-space
    # T.C. = (nlogn) and space = O(1)
    def IsEqual1(self, arr1, arr2):
        if len(arr1) != len(arr2):
            return False

        arr1.sort()
        arr2.sort()

        for i in range(len(arr1)):
            if arr1[i] != arr2[i]:
                return False
        
        return True
    
    # when extra-space allowed
    # T.C. = O(n) and space = O(n)
    def IsEqual2(self, arr1, arr2):
        if len(arr1) != len(arr2) :
            return  False
        
        elements = {}
        for num in arr1:
            if num in elements:
                elements[num] += 1
            else:
                elements[num] = 1
        
        for num in arr2:
            if num not in elements or elements[num] == 0:
                return False
            elements[num] -= 1
        
        return True

