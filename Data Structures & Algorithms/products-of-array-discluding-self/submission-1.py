class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        postfix = 1
        output = [1] * len(nums)

        # traverse left to right - prefix
        for i in range(len(nums)):
            output[i] = prefix
            prefix *= nums[i]
        
        # traverse right to left but multiply the output - postfix
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= postfix
            postfix *= nums[i]

        return output