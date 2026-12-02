class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        occur = defaultdict(int)
        majority = len(nums) / 3
        result = []

        for num in nums: 
            occur[num] += 1

        for k,v in occur.items():
            if v > majority: 
                result.append(k)
        
        return result