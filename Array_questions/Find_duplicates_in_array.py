class Solution:

    # when no constraints
    def Duplicates_no_constraints(self, arr):
        seen = set()
        duplicates = set()

        for num in arr:
            if num in seen:
                duplicates.add(num)
            else:
                seen.add(num)

        return list(duplicates)
    
    # numbers from 1 to n and array size is also 1 to n and we can modify array
    def Duplicates_for_1_to_n(self, arr):
        duplicates = []

        for i,val in enumerate(arr):
            index = abs(arr[i] - 1)
            if arr[index] < 0:
                duplicates.append(abs(arr[i]))
            else:
                arr[index] = -arr[index]

        return duplicates
    
    # when exactly one number can repeat or duplicates more than 1 time, when numbers are in range 1 to n.
    # using the linklist's loop Tracking technique
    # Slow and Fast pointers
    def Duplicates_for_only_one_number(self, arr):
        slow = arr[0]
        fast = arr[0]

        # detect cycle
        while True:
            slow = arr[slow]
            fast = arr[arr[fast]]
            if slow == fast:
                break
        
        # now detect entrance
        # setting slow to start and start moving fast and slow one step forward, the point at which thwy meet is the entrance
        
        slow = arr[0]
        while slow != fast:

            slow = arr[slow]
            fast = arr[fast]
        
        return slow
            