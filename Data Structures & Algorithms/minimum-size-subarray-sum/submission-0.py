class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        window = float("inf")
        currSum = 0

        for r in range(len(nums)):
            currSum += nums[r]
            while currSum >= target: 
                window = min(r - l + 1 , window)
                currSum -= nums[l]
                l += 1
        
        return 0 if window == float("inf") else window
            