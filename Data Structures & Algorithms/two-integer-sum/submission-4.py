class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 2: 
            return [0, 1]
        
        for i in range(len(nums)): 
            diff = target - nums[i]
            remaining_list = nums[i + 1:]
            if diff in remaining_list: 
                j = remaining_list.index(diff)
                return [i,j + i + 1]
