class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # using binary search, we have l, m, and r
        # we can conduct to find if target is in the range between l-m, or m-r
        # we can remove the side that the target is not in 
        # but I think we need to find the pivot point first 
        l, r = 0, len(nums) - 1 # l = 0, r = 5
        
        while l < r: 
            m = (l + r) // 2
            # find the pivot
            if nums[m] > nums[r]: 
                l = m + 1 
            else: 
                r = m 
        
        pivot = l 
        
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

        res = binarySearch(0, pivot)
        if res != -1:
            return res
        
        return binarySearch(pivot, len(nums) - 1)