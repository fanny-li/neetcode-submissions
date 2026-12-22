class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        res = len(nums)
        l, r = 0, len(nums) - 1

        while l <= r: 
            midpt = (l + r) // 2
            if target < nums[midpt]: 
                res = midpt
                r = midpt - 1
            elif target > nums[midpt]: 
                l = midpt + 1
            else: 
                return midpt 

        return res