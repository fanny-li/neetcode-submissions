class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        values = defaultdict()
        
        if k == 0: 
            return False
        
        for i, num in enumerate(nums):
            if num in values and abs(values[num] - i) <= k:
                return True
            else: 
                values[num] = i
        
        return False
