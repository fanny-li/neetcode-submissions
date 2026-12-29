class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            need = nums[i] * -1
            j, k = i + 1, len(nums) - 1
            while j < k: 
                pairSum = nums[j] + nums[k]
                if pairSum == need:
                    if [nums[i], nums[j], nums[k]] not in res: 
                        res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                elif pairSum < need: 
                    j += 1
                elif pairSum > need: 
                    k -= 1
        
        return res