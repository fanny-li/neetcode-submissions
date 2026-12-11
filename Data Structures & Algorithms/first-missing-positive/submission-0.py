class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        # for every number that's <= 0, we can replace it with a number we don

        for i, a in enumerate(nums):
            if a <= 0: 
                nums[i] = 0
        
        # since we are looking for the smallest positive integer, the largest possible answer is len(nums) + 1 and smallest possible answer is 1
        # if this array was sorted, and each value in the array is present, then at that index, it will have the number
        # we can traverse through the array, and mark that we have saw a number by setting that number as an index to negative. for example, [3, 1, 2]. On first iteration, 3 is present. If this array was sorted, it would be in index 2. So we mark the value in index 2 as negative to indicate we have seen that number. 

        for i in range(len(nums)):
            mark = abs(nums[i])
            if 1 <= mark <= len(nums):
                if nums[mark - 1] > 0: # only care if the number is in the range of the list indexes
                    nums[mark - 1] *= -1
                elif nums[mark - 1] == 0: 
                    nums[mark - 1] = -1 * (len(nums)  + 1)

        
        # traverse through array again. If the value at the index is not negative, this means we did not find that value somewhere in the array 

        for i in range(1, len(nums) + 1):
            if nums[i - 1] >= 0: 
                return i
        
        return len(nums) + 1