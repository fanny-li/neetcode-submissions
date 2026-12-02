class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        occurr = defaultdict(int)
        maj = len(nums) / 2
   
        for num in nums: 
            occurr[num] += 1
        
        for k,v in occurr.items(): 
            if v > maj: 
                return k

