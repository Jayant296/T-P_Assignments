class Solution:
    def RemoveDuplicates(self, arr):
        elements = set()
        i= 0

        while i < len(arr):
            if arr[i] in elements:
                arr.pop(i)
            else:
                elements.add(arr[i])
                i += 1
        
        return arr