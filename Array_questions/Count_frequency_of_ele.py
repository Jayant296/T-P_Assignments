class Solution:
    def FindFrequency(self, arr):
        freq = dict()
        for i in arr:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        return freq

f = Solution()
print(f.FindFrequency([1,2,23,4,5,6,6,7]))