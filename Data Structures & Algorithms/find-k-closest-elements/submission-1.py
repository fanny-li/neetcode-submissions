class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        # use sliding window of size k
        # if the next number if closer to x than the first number of the window, shrink the window from left and take the next number 
        # keep going until the end of the array, or until we pass x..
        i = 0 # 1
        for j in range(k, len(arr)): # 4
            d1 = abs(x - arr[i]) # d1 = 9
            d2 = abs(x - arr[j]) # d2 = 5

            if d2 < d1: 
                i = j - k + 1 # i = 4 - 4 + 1

            
        
        return arr[i: i + k]