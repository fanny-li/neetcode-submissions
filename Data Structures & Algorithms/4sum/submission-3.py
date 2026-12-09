class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort() 
        res = []

        for i, a in enumerate(nums):
            if i > 0 and nums[i] == nums[i - 1]: 
                continue
            for j, b in enumerate(nums[i+1:], start=i+1):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                l, r = j + 1, len(nums) - 1

                while l < r:
                    pSum = a + b + nums[l] + nums[r]
                    if pSum == target: 
                        res.append([a, b, nums[l], nums[r]])
                        l += 1
                        r -= 1
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
                        while l < r and nums[r] == nums[r + 1]:
                            r -= 1
                    elif pSum < target: 
                        l += 1
                    elif pSum > target: 
                        r -= 1
        
        return res
                