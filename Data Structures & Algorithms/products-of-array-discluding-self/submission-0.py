class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = [None] * len(nums)
        postfix = [None] * len(nums)
        output = [None] * len(nums)

        prefix[0] = nums[0]
        postfix[-1] = nums[-1]

        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i]
        
        for i in range(len(nums) - 2, -1, -1):
            postfix[i] = postfix[i + 1] * nums[i]
        
        for i in range(len(nums)):
            if (i == 0): 
                output[i] = postfix[i + 1]
            elif (i == len(nums) - 1):
                output[i] = prefix[i - 1]
            else:
                output[i] = prefix[i - 1] * postfix[i + 1]
        
        return output