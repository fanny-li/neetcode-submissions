class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def binarySearch(nums:List[int], target: int) -> bool:

            l, r = 0, len(nums) - 1
    
            while l <= r:

                m = l + ((r - l) // 2)

                if nums[m] > target:
                    r = m - 1
                elif nums[m] < target:
                    l = m + 1
                else:
                    return True
            return False
        
        rows = len(matrix) 
        cols = len(matrix[0]) 

        for i in range(rows): # grab number of rows
            if matrix[i][cols - 1] == target:
                return True
            elif matrix[i][cols - 1] > target:
                return binarySearch(matrix[i], target)
        
        return False
