class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        seen = {}
        prefixSum = [0]
        length = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                prefixSum.append(prefixSum[i] - 1)
            else:
                prefixSum.append(prefixSum[i] + 1)
            
        for i,v in enumerate(prefixSum):
            if v in seen: 
                length = max(length, i - seen[v])
            else:
                seen[v] = i 

        return length