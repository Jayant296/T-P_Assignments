class Solution:
    def RemoveElement(self, arr, element):
        i = 0
        while i < len(arr):
            if arr[i] == element:
                del arr[i]
            i += 1
            continue

        return arr