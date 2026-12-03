class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        index = 0

        l, r = 0, len(nums) - 1

        while l < r: 
            m = (l + r) // 2

            if nums[m] < nums[r]:
                r = m
            else: 
                l = m + 1
        
        def binarySearch(l: int, r: int) -> int: 
            while l <= r: 
                m = (l + r) // 2

                if nums[m] > target: 
                    r = m - 1
                elif nums[m] < target: 
                    l = m + 1
                else: 
                    return m
            return -1
        
        res = binarySearch(0, l - 1)
        if res != -1:
            return res
        
        return binarySearch(l, len(nums) - 1)
        