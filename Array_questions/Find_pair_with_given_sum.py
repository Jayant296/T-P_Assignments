class Solution:
    def PairSum(self, arr, Sum):
        elements = {}

        for i, val in enumerate(arr):
            complement = Sum - val

            if complement in elements:
                return (elements[complement], i)

            elements[val] = i

        return -1

    