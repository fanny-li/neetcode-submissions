class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        l, r = 0, len(nums) - 1
        i = 0

        while i <= r: 
            curr = nums[i]
            if curr == 0: 
                nums[i] = nums[l]
                nums[l] = curr
                l += 1
                i += 1
            elif curr == 2: 
                nums[i] = nums[r]
                nums[r] = curr
                r -= 1
            else: 
                i += 1
        return nums
                